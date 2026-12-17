"""Write a table schema as indented JSON, keeping small objects on one line.

Category items and the `euring` / `safring` mapping objects stay on one line
each, so that a code list reads like a table in the diff.

    python scripts/format_json.py captures-table-schema.json
"""
import json
import sys
from pathlib import Path

INLINE_KEYS = {"euring", "safring", "constraints"}


def dump(value, indent=0, inline=False):
    pad = "  " * indent
    if inline or not isinstance(value, (dict, list)):
        text = json.dumps(value, ensure_ascii=False)
        if isinstance(value, dict) and value:
            text = "{ " + text[1:-1] + " }"
        return text
    if isinstance(value, list):
        if not value:
            return "[]"
        if all(not isinstance(v, (dict, list)) for v in value):
            return json.dumps(value, ensure_ascii=False)
        items = [pad + "  " + dump(v, indent + 1) for v in value]
        return "[\n" + ",\n".join(items) + "\n" + pad + "]"
    lines = []
    for key, val in value.items():
        one_line = key in INLINE_KEYS and isinstance(val, dict) and len(json.dumps(val)) < 100
        if key == "categories":
            text = "[\n" + ",\n".join(
                pad + "    " + dump(v, inline=True) for v in val
            ) + "\n" + pad + "  ]"
        else:
            text = dump(val, indent + 1, inline=one_line)
        lines.append(f'{pad}  {json.dumps(key)}: {text}')
    return "{\n" + ",\n".join(lines) + "\n" + pad + "}"


if __name__ == "__main__":
    for name in sys.argv[1:]:
        path = Path(name)
        data = json.loads(path.read_text())
        path.write_text(dump(data) + "\n")
