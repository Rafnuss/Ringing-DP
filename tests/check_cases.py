"""Check that every case of cases.csv triggers exactly the expected rules.

A case edits cells of full_package. `row` counts the header as 1, so an edit of row 1 renames a
column. Table `package` removes a property of datapackage.json. `expected` is empty for a valid case.
"""
import csv
import json
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import groupby
from pathlib import Path
from tempfile import TemporaryDirectory

TESTS = Path(__file__).resolve().parent
sys.path.insert(0, str(TESTS.parent / "scripts"))
from validate_package import RULES, SCHEMAS, validate_package

BASE = {p.stem: list(csv.reader(p.open(newline="", encoding="utf-8"))) for p in (TESTS / "full_package").glob("*.csv")}
MANIFEST = json.loads((TESTS / "full_package" / "datapackage.json").read_text())


def run_case(edits):
    manifest = dict(MANIFEST)
    tables = {name: [list(row) for row in rows] for name, rows in BASE.items()}
    for edit in edits:
        if edit["table"] == "package":
            del manifest[edit["field"]]
        else:
            tables[edit["table"]][int(edit["row"]) - 1][BASE[edit["table"]][0].index(edit["field"])] = edit["value"]
    with TemporaryDirectory() as folder:
        path = Path(folder) / "datapackage.json"
        path.write_text(json.dumps(manifest))
        for name, rows in tables.items():
            with (path.parent / f"{name}.csv").open("w", newline="", encoding="utf-8") as fh:
                csv.writer(fh).writerows(rows)
        return sorted({p["rule"] for p in validate_package(path)})


def main():
    with (TESTS / "cases.csv").open(newline="", encoding="utf-8") as fh:
        cases = {name: list(edits) for name, edits in groupby(csv.DictReader(fh), key=lambda edit: edit["case"])}

    errors = []
    for name, rows in BASE.items():
        records = [dict(zip(rows[0], row)) for row in rows[1:]]
        unfilled = [f["name"] for f in SCHEMAS[name]["fields"] if not any(r.get(f["name"]) for r in records)]
        errors += [f"full_package: {name}.{field} is never filled" for field in unfilled]
    for rule in RULES:
        known = {f["name"] for table in rule["tables"].split(",") if table in SCHEMAS for f in SCHEMAS[table]["fields"]}
        unknown = set(filter(None, rule["fields"].split(","))) - known
        errors += [f"{rule['id']}: unknown column {field}" for field in sorted(unknown)]
    with ProcessPoolExecutor(max_workers=4) as pool:
        results = pool.map(run_case, [[], *cases.values()])
    if problems := next(results):
        errors.append(f"full_package: {problems}")
    for (name, edits), found in zip(cases.items(), results):
        expected = sorted(filter(None, edits[0]["expected"].split(",")))
        if found != expected:
            errors.append(f"{name}: expected {expected}, found {found}")
    untested = {r["id"] for r in RULES} - {e["expected"] for edits in cases.values() for e in edits}
    errors += [f"rule without a case: {rule}" for rule in sorted(untested)]

    for error in errors:
        print(f"✕ {error}")
    if errors:
        sys.exit(1)
    print(f"✔︎ {len(cases)} cases trigger exactly the expected rules")


if __name__ == "__main__":
    main()
