"""Check a local CSV package against the Ringing DP version in this checkout.

The table schemas give the rules of single columns, `rules.csv` the rules across columns and tables.
"""
import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

import duckdb
from frictionless import Package
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
with (ROOT / "rules.csv").open(encoding="utf-8") as fh:
    RULES = list(csv.DictReader(fh))
SCHEMAS = {p.name.split("-")[0]: json.loads(p.read_text()) for p in ROOT.glob("*-table-schema.json")}
SQL_TYPES = {"integer": "BIGINT", "number": "DOUBLE", "boolean": "BOOLEAN"}
# Errors in single cells. Any other error means the file cannot be read reliably.
CELL_ERRORS = {"type-error", "constraint-error", "unique-error", "primary-key", "foreign-key"}


COLUMNS = ["level", "rule", "table", "row", "id", "fields", "values", "message"]
EXAMPLES = 3


def problem(rule, table, message, row=None, level="error", id=None, fields="", values=""):
    return dict(zip(COLUMNS, (level, rule, table, row, id, fields, values, message)))


def read_records(file):
    """The records of a CSV file as text, by row number. The header is row 1."""
    with file.open(newline="", encoding="utf-8-sig") as fh:
        return dict(enumerate(csv.DictReader(fh), 2))


def cells(record, fields):
    """The filled cells among `fields`, as text such as `bill 104.7, head 68.2`."""
    return ", ".join(f"{field} {record[field]}" for field in fields.split(",") if record.get(field))


def cell_message(error):
    """Say what is wrong with a cell without repeating it, so that equal errors are listed together."""
    field = getattr(error, "field_name", None)
    if not field:
        return error.note
    if error.type == "constraint-error" and error.note.startswith('constraint "enum"'):
        return f"{field}: not a value of its vocabulary"
    return f"{field}: {error.note}"


def cell_problem(table, error):
    field = getattr(error, "field_name", None) or ""
    values = f"{field} {error.cell}" if field and error.cell else ""
    return problem("schema", table, cell_message(error), getattr(error, "row_number", None), fields=field, values=values)


def check_inline_schema(name, inline):
    """An inline schema may add fields but not change the standard ones."""
    schema = SCHEMAS[name]
    declared = {f["name"]: f for f in inline["fields"]}
    for key in ("primaryKey", "foreignKeys", "fieldsMatch", "missingValues"):
        if inline.get(key) != schema.get(key):
            yield problem("inline-schema", name, f"retain the standard {key}")
    if len(declared) != len(inline["fields"]):
        yield problem("inline-schema", name, "duplicate inline fields")
    for field in schema["fields"]:
        inline_field = declared.get(field["name"], {})
        if any(inline_field.get(k) != field.get(k) for k in ("name", "type", "format", "constraints", "links_to")):
            yield problem("inline-schema", name, f"{field['name']}: retain the standard type, format, constraints and links")


def load_tables(descriptor, files):
    """One DuckDB table per standard table, with all standard columns.

    The table `columns` lists the standard columns of each table and any extra ones in its file. Absent tables are empty. Absent columns and values that break their column's type or pattern are null; `unreadable` lists the columns of the latter in each row. `row` is the
    record number in the file, counting the header as 1.
    """
    db = duckdb.connect()
    db.execute("CREATE TABLE package AS SELECT ?::VARCHAR AS descriptor", [json.dumps(descriptor)])
    db.execute('CREATE TABLE columns ("table" VARCHAR, name VARCHAR)')
    for name, schema in SCHEMAS.items():
        header = []
        if name in files:
            with files[name].open(newline="", encoding="utf-8-sig") as fh:
                header = next(csv.reader(fh))
            db.read_csv(
                str(files[name]), header=True, auto_detect=False, delimiter=",", quotechar='"', escapechar='"',
                columns={column: "VARCHAR" for column in header},
            ).create("source")
        names = dict.fromkeys([f["name"] for f in schema["fields"]] + header)
        db.executemany("INSERT INTO columns VALUES (?, ?)", [[name, column] for column in names])
        columns = []
        unreadable = []
        for f in schema["fields"]:
            value = f["name"] if f["name"] in header else "NULL"
            if pattern := f.get("constraints", {}).get("pattern"):
                value = f"CASE WHEN regexp_full_match({value}, '{pattern}') THEN {value} END"
            value = f"TRY_CAST({value} AS {SQL_TYPES.get(f['type'], 'VARCHAR')})"
            columns.append(f"{value} AS {f['name']}")
            if f["name"] in header:
                unreadable.append(f"CASE WHEN {f['name']} IS NOT NULL AND {value} IS NULL THEN '{f['name']}' END")
        columns.append(f"[{', '.join(unreadable)}]::VARCHAR[] AS unreadable")
        source = "source" if header else "(SELECT 1) WHERE false"
        db.execute(f"CREATE TABLE {name} AS SELECT row_number() OVER () + 1 AS row, {', '.join(columns)} FROM {source}")
        db.execute("DROP TABLE IF EXISTS source")
    return db


def check_links(db, files):
    """Check the `links_to` properties of the schemas."""
    for name in files:
        for field in SCHEMAS[name]["fields"]:
            link = field.get("links_to")
            if link and (link["resource"] in files or link.get("required")):
                values = f"unnest(string_split({field['name']}, ','))" if link.get("multiple") else field["name"]
                missing = db.execute(
                    f"SELECT row, value FROM (SELECT row, {values} AS value FROM {name}) "
                    f"WHERE value IS NOT NULL AND value NOT IN (SELECT {link['field']} FROM {link['resource']}) ORDER BY row"
                ).fetchall()
                for row, value in missing:
                    yield problem(
                        "link", name, f"{field['name']}: missing from {link['resource']}", row,
                        fields=field["name"], values=f"{field['name']} {value}",
                    )


def check_rules(db, tables, records):
    """Run `rules.csv`. Each query returns the rows that break the rule.

    A query can also return `fields`, the columns at fault in this row, instead of those of the rule, and `detail`,
    a text to compare the values with.
    """
    for rule in RULES:
        for table in rule["tables"].split(","):
            if table in tables:
                result = db.execute(rule["sql"].replace("{table}", table) + " ORDER BY row")
                names = [column[0] for column in result.description]
                for hit in (dict(zip(names, values)) for values in result.fetchall()):
                    fields = hit.get("fields") or rule["fields"]
                    values = cells(records.get(table, {}).get(hit["row"], {}), fields)
                    if hit.get("detail"):
                        values += f" ({hit['detail']})"
                    yield problem(rule["id"], table, rule["message"], hit["row"], rule["level"], fields=fields, values=values)


def validate_package(path):
    """List the problems of a package, as dictionaries with the keys `COLUMNS`."""
    descriptor = json.loads(path.read_text(encoding="utf-8"))
    profile = json.loads((ROOT / "ringing-dp-profile.json").read_text())
    validator = Draft202012Validator(profile["allOf"][1])
    problems = [problem("profile", "package", f"{e.json_path}: {e.message}") for e in validator.iter_errors(descriptor)]
    if problems:
        return problems

    names = [r["name"] for r in descriptor["resources"]]
    if len(names) != len(set(names)):
        problems.append(problem("profile", "package", "duplicate resource names"))
    files = {}
    resources = []
    notes = []
    for resource in descriptor["resources"]:
        name = resource["name"]
        if name not in SCHEMAS:
            continue
        schema = resource["schema"]
        if isinstance(schema, dict):
            problems.extend(check_inline_schema(name, schema))
        elif schema.rsplit("/", 1)[0].replace("/refs/tags/", "/") != descriptor["$schema"].rsplit("/", 1)[0].replace("/refs/tags/", "/"):
            problems.append(problem("profile", name, "use the same version as the package profile"))
        file = path.parent / resource["path"]
        if file.suffix != ".csv" or not file.is_file():
            problems.append(problem("file", name, f"expected a local CSV at {file}"))
            continue
        with file.open(newline="", encoding="utf-8-sig") as fh:
            header = next(csv.reader(fh), [])
        for field in SCHEMAS[name]["fields"]:
            if field.get("constraints", {}).get("required") and field["name"] not in header:
                problems.append(problem("schema", name, f"missing required column {field['name']}"))
        described = {f["name"] for f in (schema if isinstance(schema, dict) else SCHEMAS[name])["fields"]}
        for column in header:
            if column not in described:
                notes.append(problem("extra-column", name, f"describe the extra column {column} in an inline schema", level="note"))
        files[name] = file
        resources.append(dict(name=name, path=resource["path"], schema=SCHEMAS[name]))
    if problems:
        return problems

    report = Package({"resources": resources}, basepath=str(path.parent)).validate()
    cell_errors = [(task.name, e) for task in report.tasks for e in task.errors]
    problems = notes + [cell_problem(name, e) for name, e in cell_errors]
    problems += [problem("schema", "package", e.message) for e in report.errors]
    if report.errors or any(e.type not in CELL_ERRORS for _, e in cell_errors):
        return problems

    db = load_tables(descriptor, files)
    records = {name: read_records(file) for name, file in files.items()}
    problems.extend(check_links(db, files))
    problems.extend(check_rules(db, {"package", *files}, records))
    for p in problems:
        if p["row"] and p["table"] in records:
            p["id"] = records[p["table"]].get(p["row"], {}).get(SCHEMAS[p["table"]]["fields"][0]["name"])
    return problems


def count(n, noun):
    return f"{n:,} {noun}{'' if n == 1 else 's'}"


def print_problems(problems, notes=False):
    """Print a summary, then one line per check with its number of problems and some examples.

    Errors come first, and the checks with the most problems. Notes are only counted, unless `notes` is true.
    """
    levels = {level: {} for level in ("error", "warning", "note")}
    for p in problems:
        levels[p["level"]].setdefault((p["rule"], p["message"]), []).append(p)
    summary = [
        f"{count(sum(map(len, checks.values())), level)} in {count(len(checks), 'check')}"
        for level, checks in levels.items() if checks
    ]
    if summary:
        print(", ".join(summary) + ("" if notes or not levels["note"] else " (list the notes with --notes)"))
    for level, checks in levels.items():
        if not checks or (level == "note" and not notes):
            continue
        print(f"\n{level.upper()}S")
        for (rule, message), found in sorted(checks.items(), key=lambda check: -len(check[1])):
            tables = ", ".join(dict.fromkeys(p["table"] for p in found))
            print(f"{len(found):>7,}  {message} [{rule}, {tables}]")
            fields = Counter(p["fields"] for p in found)
            if len(fields) > 1:
                print("         " + ", ".join(f"{field} {n:,}" for field, n in fields.most_common()))
            for p in [p for p in found if p["row"]][:EXAMPLES]:
                print(f"           {p['id'] or 'no identifier'} (row {p['row']})" + (f": {p['values']}" if p["values"] else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("package", type=Path, help="path of datapackage.json")
    parser.add_argument("--csv", type=Path, help="write every problem to this CSV file")
    parser.add_argument("--notes", action="store_true", help="also list the notes")
    args = parser.parse_args()
    problems = validate_package(args.package.resolve())
    print_problems(problems, args.notes)
    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, COLUMNS)
            writer.writeheader()
            writer.writerows(problems)
        print(f"\nAll {count(len(problems), 'problem')}: {args.csv}")
    if any(p["level"] == "error" for p in problems):
        sys.exit("Ringing DP checks failed")
    print("Ringing DP checks passed")
