"""Copy the vocabularies into the table schemas.

Each field with a `vocabulary` property gets the values of
`vocabularies/<vocabulary>.csv`:

- a single-value field gets `categories` (value + label) and an `enum` constraint;
- a field with `"multiple": true` (comma-separated values) gets a `pattern` constraint.

The vocabulary CSVs are the source; run this after changing one, then commit
both. The tests fail when the schemas and the vocabularies disagree.

    python scripts/sync_vocabularies.py
"""
import csv
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from format_json import dump  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SCHEMAS = ["sites", "sessions", "captures", "taxa", "nets", "ringers"]


def read_vocabulary(name):
    with open(ROOT / "vocabularies" / f"{name}.csv", newline="") as fh:
        return list(csv.DictReader(fh))


def multiple_pattern(values):
    one = "|".join(re.escape(v) for v in values)
    return f"^({one})(,({one}))*$"


def synced(schema):
    for field in schema["fields"]:
        name = field.get("vocabulary")
        if not name:
            continue
        rows = read_vocabulary(name)
        values = [r["value"] for r in rows]
        constraints = field.setdefault("constraints", {})
        if field.get("multiple"):
            constraints["pattern"] = multiple_pattern(values)
            field.pop("categories", None)
        else:
            constraints["enum"] = values
            field["categories"] = [{"value": r["value"], "label": r["label"]} for r in rows]
    return schema


def main():
    for name in SCHEMAS:
        path = ROOT / f"{name}-table-schema.json"
        schema = synced(json.loads(path.read_text()))
        path.write_text(dump(schema) + "\n")
    print("schemas synced with vocabularies")


if __name__ == "__main__":
    main()
