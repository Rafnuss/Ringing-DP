# This script validates that the Ringing DP standard itself is valid (regarding JSON and Frictionless definitions)

import csv
import sys
import json
import re
from pathlib import Path
from typing import Dict, List, Optional
from frictionless import Package, Schema
from jsonschema import Draft202012Validator

THIS_SCRIPT_PATH = Path(__file__).parent
REPOSITORY_ROOT_PATH = THIS_SCRIPT_PATH / ".."
PROFILE_PATH = REPOSITORY_ROOT_PATH / "ringing-dp-profile.json"
EXAMPLE_PACKAGE_PATH = REPOSITORY_ROOT_PATH / "example" / "datapackage.json"
TABLE_SCHEMA_PATHS = [
    REPOSITORY_ROOT_PATH / "sites-table-schema.json",
    REPOSITORY_ROOT_PATH / "sessions-table-schema.json",
    REPOSITORY_ROOT_PATH / "captures-table-schema.json",
    REPOSITORY_ROOT_PATH / "reports-table-schema.json",
    REPOSITORY_ROOT_PATH / "taxa-table-schema.json",
    REPOSITORY_ROOT_PATH / "nets-table-schema.json",
    REPOSITORY_ROOT_PATH / "ringers-table-schema.json",
]
VOCABULARIES_PATH = REPOSITORY_ROOT_PATH / "vocabularies"
TRANSLATIONS_PATH = REPOSITORY_ROOT_PATH / "translations"
CODE_SOURCES_PATH = REPOSITORY_ROOT_PATH / "_data" / "code_sources.json"
CODE_LISTS_PATH = REPOSITORY_ROOT_PATH / "_data" / "code_lists"
MATCH_VALUES = {"exact", "close", "broad", "related", "none"}

EXPECTED_SCHEMA_RESOURCES = {"sites", "sessions", "captures", "reports", "taxa", "nets", "ringers"}
OPTIONAL_RESOURCES = {"reports", "taxa", "nets", "ringers"}

def load_json(filepath: Path) -> Optional[dict]:
    with open(filepath) as file:
        try:
            return json.load(file)
        except json.decoder.JSONDecodeError:
            return None


def validate_schema(file_path: Path) -> bool:
    report = Schema.validate_descriptor(descriptor=file_path)
    return report.valid


def get_schema_metadata_error_messages(file_path: Path) -> List[str]:
    """Return a list of error messages for the table schema at file_path

    Undefined behavior if the table schema is valid
    """
    report = Schema.validate_descriptor(descriptor=file_path)
    return [err.message for err in report.errors]


def _listify_fields(fields) -> List[str]:
    if isinstance(fields, str):
        return [fields]
    if isinstance(fields, list):
        return [field for field in fields if isinstance(field, str)]
    return []


def _get_schema_fields(descriptor: dict) -> set:
    fields = descriptor.get("fields", [])
    return {
        field.get("name")
        for field in fields
        if isinstance(field, dict) and isinstance(field.get("name"), str)
    }


def check_schema_coherence(schema_descriptors: Dict[Path, dict]) -> bool:
    encountered_errors = False
    resource_to_paths: Dict[str, List[Path]] = {}

    # 1) filename <-> schema name consistency
    for schema_path, descriptor in schema_descriptors.items():
        schema_name = descriptor.get("name")
        expected_name = schema_path.name.replace("-table-schema.json", "")

        if not isinstance(schema_name, str):
            print(f"✕ {schema_path.name}: missing or non-string `name`")
            encountered_errors = True
            continue

        resource_to_paths.setdefault(schema_name, []).append(schema_path)

        if schema_name != expected_name:
            print(
                f"✕ {schema_path.name}: schema `name` is `{schema_name}` but expected `{expected_name}`"
            )
            encountered_errors = True

    # 2) expected resources exist exactly once
    observed_resources = set(resource_to_paths.keys())
    missing_resources = sorted(EXPECTED_SCHEMA_RESOURCES - observed_resources)
    unexpected_resources = sorted(observed_resources - EXPECTED_SCHEMA_RESOURCES)

    for resource in missing_resources:
        print(f"✕ schema resources: missing expected resource `{resource}`")
        encountered_errors = True

    for resource in unexpected_resources:
        print(f"✕ schema resources: unexpected resource `{resource}`")
        encountered_errors = True

    for resource, paths in sorted(resource_to_paths.items()):
        if len(paths) > 1:
            path_list = ", ".join(path.name for path in paths)
            print(
                f"✕ schema resources: resource `{resource}` is defined more than once ({path_list})"
            )
            encountered_errors = True

    # 3) foreign keys reference existing resources and target fields
    fields_by_resource: Dict[str, set] = {}
    for resource, paths in resource_to_paths.items():
        if len(paths) == 1:
            fields_by_resource[resource] = _get_schema_fields(schema_descriptors[paths[0]])

    for schema_path, descriptor in schema_descriptors.items():
        foreign_keys = descriptor.get("foreignKeys", [])
        if not isinstance(foreign_keys, list):
            continue

        for foreign_key in foreign_keys:
            if not isinstance(foreign_key, dict):
                continue

            reference = foreign_key.get("reference", {})
            if not isinstance(reference, dict):
                print(f"✕ {schema_path.name}: malformed foreign key reference")
                encountered_errors = True
                continue

            target_resource = reference.get("resource")
            target_fields = _listify_fields(reference.get("fields"))

            if not isinstance(target_resource, str):
                print(f"✕ {schema_path.name}: foreign key reference missing `resource`")
                encountered_errors = True
                continue

            if target_resource not in resource_to_paths:
                print(
                    f"✕ {schema_path.name}: foreign key references unknown resource `{target_resource}`"
                )
                encountered_errors = True
                continue

            target_resource_fields = fields_by_resource.get(target_resource, set())
            missing_target_fields = [
                field for field in target_fields if field not in target_resource_fields
            ]

            if missing_target_fields:
                fields_str = ", ".join(missing_target_fields)
                print(
                    f"✕ {schema_path.name}: foreign key references missing field(s) in `{target_resource}`: {fields_str}"
                )
                encountered_errors = True

    return not encountered_errors


FIELDS_MATCH_VALUES = {"exact", "equal", "subset", "superset", "partial"}


def _is_array_of_strings(value) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def check_v2_spellings(schema_descriptors: Dict[Path, dict]) -> bool:
    """Check the table schemas use the Data Package v2 spelling of their keys.

    The published `tableschema.json` profile is more permissive than the
    standard on both counts, so these are checked here rather than left to
    `Schema.validate_descriptor()`:

    - `fieldsMatch` `MUST` be a string. The profile types it as an array, which
      is an error being fixed in v2.1
      (frictionlessdata/datapackage#965).
    - `primaryKey` and foreign key fields "should now always be an array of
      strings, not a string". The profile still allows the v1 string form.
    """
    encountered_errors = False

    for schema_path, descriptor in schema_descriptors.items():
        name = schema_path.name

        fields_match = descriptor.get("fieldsMatch")
        if fields_match is not None:
            if not isinstance(fields_match, str):
                print(
                    f"✕ {name}: `fieldsMatch` must be a string, got "
                    f"{type(fields_match).__name__} `{fields_match}`"
                )
                encountered_errors = True
            elif fields_match not in FIELDS_MATCH_VALUES:
                print(f"✕ {name}: unknown `fieldsMatch` value `{fields_match}`")
                encountered_errors = True

        primary_key = descriptor.get("primaryKey")
        if primary_key is not None and not _is_array_of_strings(primary_key):
            print(
                f"✕ {name}: `primaryKey` must be an array of strings, got `{primary_key}`"
            )
            encountered_errors = True

        for index, foreign_key in enumerate(descriptor.get("foreignKeys", [])):
            if not isinstance(foreign_key, dict):
                continue

            reference = foreign_key.get("reference")
            candidates = [("fields", foreign_key.get("fields"))]
            if isinstance(reference, dict):
                candidates.append(("reference.fields", reference.get("fields")))

            for label, fields in candidates:
                if not _is_array_of_strings(fields):
                    print(
                        f"✕ {name}: `foreignKeys[{index}].{label}` must be an array "
                        f"of strings, got `{fields}`"
                    )
                    encountered_errors = True

    return not encountered_errors


def check_categories(schema_descriptors: Dict[Path, dict]) -> bool:
    """Check `categories` and the `enum` constraint stay in step.

    The standard says the values of a field "`MUST` exactly match one of the
    values in `categories`" and that an `enum` alongside it `MUST` be a subset.
    Both are declared here because no implementation enforces `categories` yet:
    frictionless-py 5.19 accepts a value outside `categories` without an error,
    so dropping `enum` would silently drop the validation.

    Keeping both means they can drift, which is what this checks.
    """
    encountered_errors = False

    for schema_path, descriptor in schema_descriptors.items():
        for field in descriptor.get("fields", []):
            if not isinstance(field, dict):
                continue

            categories = field.get("categories")
            enum = field.get("constraints", {}).get("enum")
            location = f"{schema_path.name}: `{field.get('name')}`"

            if categories is None:
                if enum is not None:
                    print(f"✕ {location}: has an `enum` constraint but no `categories`")
                    encountered_errors = True
                continue

            values = [
                category.get("value") if isinstance(category, dict) else category
                for category in categories
            ]

            if len(values) != len(set(map(str, values))):
                print(f"✕ {location}: `categories` values are not unique")
                encountered_errors = True

            example = field.get("example")
            if example is not None and str(example) not in {str(v) for v in values}:
                print(
                    f"✕ {location}: `example` {example!r} is not one of its `categories`"
                )
                encountered_errors = True

            if enum is None:
                print(f"✕ {location}: has `categories` but no `enum` constraint")
                encountered_errors = True
            elif list(enum) != values:
                print(
                    f"✕ {location}: `enum` and `categories` differ\n"
                    f"\t   enum: {list(enum)}\n"
                    f"\t   categories: {values}"
                )
                encountered_errors = True

    return not encountered_errors


def check_vocabularies(schema_descriptors: Dict[Path, dict]) -> bool:
    """Check the schemas carry exactly the values of their vocabulary CSV files.

    `scripts/sync_vocabularies.py` copies the vocabularies into the schemas;
    this fails when it was not run after a change, or when a schema names a
    vocabulary that does not exist.
    """
    sys.path.insert(0, str(REPOSITORY_ROOT_PATH / "scripts"))
    from sync_vocabularies import synced  # noqa: E402

    encountered_errors = False
    used = set()
    for schema_path, descriptor in schema_descriptors.items():
        for field in descriptor.get("fields", []):
            name = field.get("vocabulary")
            if not name:
                continue
            used.add(name)
            if not (VOCABULARIES_PATH / f"{name}.csv").exists():
                print(f"✕ {schema_path.name}: `{field['name']}` names missing vocabulary `{name}`")
                encountered_errors = True
                continue
            with open(VOCABULARIES_PATH / f"{name}.csv", newline="") as fh:
                known = {r["value"] for r in csv.DictReader(fh)}
            unknown = sorted(set(field.get("vocabulary_subset", [])) - known)
            if unknown:
                print(f"✕ {schema_path.name}: `{field['name']}` has `vocabulary_subset` values not in `{name}`: {unknown}")
                encountered_errors = True
        if encountered_errors:
            continue
        if synced(json.loads(json.dumps(descriptor))) != descriptor:
            print(f"✕ {schema_path.name}: out of step with vocabularies/; run scripts/sync_vocabularies.py")
            encountered_errors = True

    for path in sorted(VOCABULARIES_PATH.glob("*.csv")):
        with open(path, newline="") as fh:
            rows = list(csv.DictReader(fh))
        values = [r["value"] for r in rows]
        if list(rows[0].keys()) != ["value", "label", "definition"]:
            print(f"✕ vocabularies/{path.name}: columns must be value, label, definition")
            encountered_errors = True
        if len(values) != len(set(values)) or not all(re.fullmatch(r"[a-z0-9_]+", v) for v in values):
            print(f"✕ vocabularies/{path.name}: values must be unique snake_case words")
            encountered_errors = True
        if path.stem not in used and path.stem != "code_system":
            print(f"✕ vocabularies/{path.name}: not used by any schema field")
            encountered_errors = True
    return not encountered_errors


def check_translations(schema_descriptors: Dict[Path, dict]) -> bool:
    """Check every translation table against the schemas.

    `translations/<code_system>/<concept>.csv` has the columns `code`, one or
    more Ringing DP field names (of `captures` or `reports`), `match` and `note`. Each value must be valid
    for its field: in the vocabulary, or matching the field's type and
    constraints.
    """
    # A translated value goes to `captures` or to `reports`; both share their
    # coded fields, and `reports` allows every value of a vocabulary.
    fields = {}
    for table in ("captures", "reports"):
        for descriptor in schema_descriptors.values():
            if descriptor.get("name") == table:
                fields.update({f["name"]: f for f in descriptor["fields"]})
    with open(VOCABULARIES_PATH / "code_system.csv", newline="") as fh:
        code_systems = {r["value"] for r in csv.DictReader(fh)}

    encountered_errors = False
    for folder in sorted(p for p in TRANSLATIONS_PATH.iterdir() if p.is_dir()):
        if folder.name not in code_systems:
            print(f"✕ translations/{folder.name}: not a value of vocabularies/code_system.csv")
            encountered_errors = True
        for path in sorted(folder.glob("*.csv")):
            where = f"translations/{folder.name}/{path.name}"
            with open(path, newline="") as fh:
                reader = csv.DictReader(fh)
                columns = reader.fieldnames
                rows = list(reader)
            if columns[0] != "code" or columns[-2:] != ["match", "note"] or len(columns) < 4:
                print(f"✕ {where}: columns must be code, <fields…>, match, note")
                encountered_errors = True
                continue
            codes = [r["code"] for r in rows]
            if len(codes) != len(set(codes)):
                print(f"✕ {where}: codes are not unique")
                encountered_errors = True
            for column in columns[1:-2]:
                field = fields.get(column)
                if field is None:
                    print(f"✕ {where}: `{column}` is not a field of captures or reports")
                    encountered_errors = True
                    continue
                for row in rows:
                    value = row[column]
                    if value == "":
                        continue
                    constraints = field.get("constraints", {})
                    ok = True
                    if "enum" in constraints:
                        ok = value in constraints["enum"]
                    elif "pattern" in constraints:
                        ok = re.fullmatch(constraints["pattern"], value) is not None
                    elif field["type"] == "boolean":
                        ok = value in {"true", "false"}
                    elif field["type"] in {"integer", "number"}:
                        ok = re.fullmatch(r"\d+(\.\d+)?", value) is not None
                    if not ok:
                        print(f"✕ {where}: code `{row['code']}`: `{value}` is not a valid `{column}`")
                        encountered_errors = True
            for row in rows:
                if row["match"] not in MATCH_VALUES:
                    print(f"✕ {where}: code `{row['code']}`: unknown match `{row['match']}`")
                    encountered_errors = True
    return not encountered_errors


CODE_LIST_COLUMNS = {"code", "label", "definition", "note", "status", "proposed_by"}


def check_translations_against_code_lists() -> bool:
    """Check the translation tables against the schemes' own code lists.

    `_data/code_sources.json` names, for a code system, the repository that
    defines its codes and, optionally, the documents whose codes it covers (all
    documents when none are named). For every translation table of that code
    system, the codes must be exactly the codes of those documents (accepted or
    deprecated) in the matching list: a code
    added or retired there must be translated or removed here.
    Run scripts/fetch_code_lists.py first.
    """
    sources = load_json(CODE_SOURCES_PATH)
    encountered_errors = False
    for system, source in sources["code_systems"].items():
        folder = CODE_LISTS_PATH / source["repository"] / "codes"
        if not folder.is_dir():
            print(f"✕ {folder.relative_to(REPOSITORY_ROOT_PATH)} is missing: run python scripts/fetch_code_lists.py")
            return False
        for path in sorted((TRANSLATIONS_PATH / system).glob("*.csv")):
            where = f"translations/{system}/{path.name}"
            code_list = folder / path.name
            if not code_list.exists():
                print(f"✕ {where}: no list `{path.stem}` in {source['repository']}-codes")
                encountered_errors = True
                continue
            with open(code_list, newline="") as fh:
                rows = list(csv.DictReader(fh))
            documents = source.get("documents") or [c for c in rows[0] if c not in CODE_LIST_COLUMNS]
            defined = {r["code"] for r in rows if r["status"] != "proposed" and any(r[d] for d in documents)}
            with open(path, newline="") as fh:
                translated = {r["code"] for r in csv.DictReader(fh)}
            for code in sorted(defined - translated):
                print(f"✕ {where}: code `{code}` of {system} has no translation")
                encountered_errors = True
            for code in sorted(translated - defined):
                print(f"✕ {where}: code `{code}` is not in {system} ({source['repository']}-codes)")
                encountered_errors = True
    return not encountered_errors


def check_links_to(schema_descriptors: Dict[Path, dict]) -> bool:
    """`links_to` (a link into an optional table, which Frictionless cannot declare
    as a foreign key) must name an optional resource and one of its fields."""
    fields_of = {d.get("name"): _get_schema_fields(d) for d in schema_descriptors.values()}
    ok = True
    for descriptor in schema_descriptors.values():
        for field in descriptor.get("fields", []):
            link = field.get("links_to")
            if link is None:
                continue
            resource, target = link.get("resource"), link.get("field")
            if resource not in OPTIONAL_RESOURCES or target not in fields_of.get(resource, set()):
                print(f"✕ {descriptor['name']}.{field['name']}: `links_to` {link} is not a field of an optional table")
                ok = False
    return ok


def check_links(package_dir: Path, descriptor: dict) -> List[str]:
    """Values of `links_to` fields must exist in the linked table, when that table is present.
    A linked field may hold several values separated by commas (`sessions.net_ids`)."""
    by_name = {r["name"]: r for r in descriptor["resources"]}

    def read_column(resource, column):
        with open(package_dir / resource["path"], newline="") as fh:
            return [row.get(column, "") for row in csv.DictReader(fh)]

    def values(resource, column):
        return [v.strip() for cell in read_column(resource, column) for v in cell.split(",") if v.strip()]

    errors = []
    for resource in descriptor["resources"]:
        schema = resource.get("schema")
        if not isinstance(schema, dict):
            continue
        for field in schema.get("fields", []):
            link = field.get("links_to")
            if not link or link["resource"] not in by_name:
                continue
            known = set(read_column(by_name[link["resource"]], link["field"]))
            missing = sorted({v for v in values(resource, field["name"]) if v not in known})
            if missing:
                errors.append(
                    f"{resource['name']}.{field['name']}: {len(missing)} value(s) not in "
                    f"{link['resource']}.{link['field']}, e.g. {missing[:5]}"
                )
    return errors


def check_example_package(profile: dict) -> bool:
    """Validate example/datapackage.json against the Ringing DP profile.

    Only the Ringing DP specific half of the profile (`allOf[1]`) is applied,
    so the check stays offline and deterministic; the other half is a `$ref` to
    the Data Package profile on datapackage.org.
    """
    encountered_errors = False

    descriptor = load_json(EXAMPLE_PACKAGE_PATH)
    if descriptor is None:
        print("✕ valid JSON")
        return False
    print("✔︎ valid JSON")

    validator = Draft202012Validator(profile["allOf"][1])
    errors = sorted(validator.iter_errors(descriptor), key=lambda err: list(err.path))
    if errors:
        print("✕ conforms to the Ringing DP profile, errors:")
        for err in errors:
            location = "/".join(str(part) for part in err.path) or "<root>"
            print(f"\t - {location}: {err.message}")
        encountered_errors = True
    else:
        print("✔︎ conforms to the Ringing DP profile")

    # Every referenced file and table schema must exist in this repository, which
    # catches typos while the version in the URL is not tagged yet.
    for resource in descriptor.get("resources", []):
        path = resource.get("path")
        if isinstance(path, str) and not (EXAMPLE_PACKAGE_PATH.parent / path).exists():
            print(f"✕ resource `{resource.get('name')}`: missing file `{path}`")
            encountered_errors = True

        schema = resource.get("schema")
        if isinstance(schema, str):
            schema_file = REPOSITORY_ROOT_PATH / re.sub(r"^.*/", "", schema)
            if not schema_file.exists():
                print(
                    f"✕ resource `{resource.get('name')}`: `schema` points at "
                    f"`{schema_file.name}`, which does not exist in this repository"
                )
                encountered_errors = True

    if not encountered_errors:
        print("✔︎ resource files and table schemas exist")

    return not encountered_errors


def check_example_data() -> bool:
    """Validate the example CSV files against the table schemas of this repository.

    The `schema` URLs in example/datapackage.json point to a tagged version, so
    they are replaced by the local files: the example is checked against the
    schemas as they are now, including the foreign keys between resources.
    """
    descriptor = load_json(EXAMPLE_PACKAGE_PATH)
    for resource in descriptor["resources"]:
        if isinstance(resource.get("schema"), str):
            local = REPOSITORY_ROOT_PATH / re.sub(r"^.*/", "", resource["schema"])
            resource["schema"] = load_json(local)
    descriptor.pop("$schema", None)
    package = Package(descriptor, basepath=str(EXAMPLE_PACKAGE_PATH.parent))
    report = package.validate()
    link_errors = check_links(EXAMPLE_PACKAGE_PATH.parent, descriptor)
    for err in link_errors:
        print(f"✕ {err}")
    if link_errors:
        return False
    if report.valid:
        print("✔︎ example data conform to the table schemas")
        return True
    print("✕ example data conform to the table schemas, errors:")
    for task in report.tasks:
        for err in task.errors[:20]:
            print(f"\t - {task.name}: {err.message}")
    return False


PAGES_PATH = REPOSITORY_ROOT_PATH / "pages"
# Pages that may name fields that no longer exist (the history of the format).
PAGES_WITH_OLD_FIELDS = {"changelog.md"}


def check_page_field_references(schema_descriptors: Dict[Path, dict]) -> bool:
    """Every `table.field` written in backticks on a website page must exist.

    The mapping tables of the pages (exports, GBIF, design) name fields this way,
    so a renamed or removed field cannot linger in the documentation.
    """
    fields = {}
    for path, descriptor in schema_descriptors.items():
        fields[descriptor["name"]] = {f["name"] for f in descriptor.get("fields", [])}
    pattern = re.compile(r"`(" + "|".join(sorted(fields)) + r")\.([a-z_0-9]+)`")
    errors = []
    for page in sorted(PAGES_PATH.rglob("*.md")) + [REPOSITORY_ROOT_PATH / "README.md"]:
        if page.name in PAGES_WITH_OLD_FIELDS:
            continue
        for number, line in enumerate(page.read_text().splitlines(), start=1):
            for table, field in pattern.findall(line):
                if field != "csv" and field not in fields[table]:
                    errors.append(f"{page.relative_to(REPOSITORY_ROOT_PATH)}:{number}: `{table}.{field}` is not a field of {table}")
    for err in errors:
        print(f"✕ {err}")
    return not errors


def check_dwc_properties(schema_descriptors: Dict[Path, dict]) -> bool:
    """`dwc_rule` explains how a field is written to its `dwc` term, so it needs one.

    Both are drawn into the GBIF mapping tables of the website (_includes/dwc-mapping.html).
    """
    errors = []
    for path, descriptor in schema_descriptors.items():
        for field in descriptor.get("fields", []):
            for key in ("dwc", "dwc_rule"):
                if key in field and (not isinstance(field[key], str) or not field[key].strip()):
                    errors.append(f"{path.name}: {field['name']}.{key} must be a non-empty string")
            if "dwc_rule" in field and "dwc" not in field:
                errors.append(f"{path.name}: {field['name']} has `dwc_rule` but no `dwc`")
    for err in errors:
        print(f"✕ {err}")
    return not errors


if __name__ == "__main__":
    encountered_errors = False
    schema_descriptors: Dict[Path, dict] = {}

    print(PROFILE_PATH.name)
    profile_json = load_json(PROFILE_PATH)
    if profile_json is not None:
        print("✔︎ valid JSON")
    else:
        print("✕ valid JSON")
        encountered_errors = True

    for table_schema in TABLE_SCHEMA_PATHS:
        print(f"\n{table_schema.name}")

        schema_json = load_json(table_schema)
        if schema_json is not None:
            schema_descriptors[table_schema] = schema_json
            print("✔︎ valid JSON")
            if validate_schema(table_schema):
                print("✔︎ valid Table Schema")
            else:
                print("✕ valid Table Schema, errors:")
                for err in get_schema_metadata_error_messages(table_schema):
                    print(f"\t - {err}")
                encountered_errors = True
        else:
            print("✕ valid JSON")
            encountered_errors = True

    print("\nSchema coherence")
    if check_schema_coherence(schema_descriptors):
        print("✔︎ schema coherence checks passed")
    else:
        encountered_errors = True

    print("\nLinks to optional tables")
    if check_links_to(schema_descriptors):
        print("✔︎ `links_to` properties name a field of an optional table")
    else:
        encountered_errors = True

    print("\nData Package v2 spellings")
    if check_v2_spellings(schema_descriptors):
        print("✔︎ table schemas use the v2 spelling of `fieldsMatch` and keys")
    else:
        encountered_errors = True

    print("\nCategories")
    if check_categories(schema_descriptors):
        print("✔︎ `categories` and `enum` agree")
    else:
        encountered_errors = True

    print("\nVocabularies")
    if check_vocabularies(schema_descriptors):
        print("✔︎ schemas and vocabularies agree")
    else:
        encountered_errors = True

    print("\nDarwin Core")
    if check_dwc_properties(schema_descriptors):
        print("✔︎ `dwc` and `dwc_rule` properties are well formed")
    else:
        encountered_errors = True

    print("\nPages")
    if check_page_field_references(schema_descriptors):
        print("✔︎ fields named as `table.field` on the pages exist")
    else:
        encountered_errors = True

    print("\nTranslations")
    if check_translations(schema_descriptors):
        print("✔︎ translation tables give valid Ringing DP values")
    else:
        encountered_errors = True
    if check_translations_against_code_lists():
        print("✔︎ translation tables cover exactly the codes of the scheme code lists")
    else:
        encountered_errors = True

    print(f"\n{EXAMPLE_PACKAGE_PATH.parent.name}/{EXAMPLE_PACKAGE_PATH.name}")
    if profile_json is None or not check_example_package(profile_json):
        encountered_errors = True
    elif not check_example_data():
        encountered_errors = True

    if encountered_errors:
        print("Errors were encountered")
        sys.exit(1)
    else:
        print("\nAll good!")
        sys.exit(0)
