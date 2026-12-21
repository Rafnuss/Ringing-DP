"""Generate a Ringing DP taxa CSV from encounter CSVs and a local checklist."""

import argparse
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

AVIBASE_ID = re.compile(r"^avibase-[0-9A-F]{8}$")
RANKS = {"species", "subspecies", "genus", "family", "hybrid", "spuh"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checklist", required=True, type=Path, help="Integrated eBird/Clements CSV")
    parser.add_argument("--checklist-version", required=True, help='For example "eBird/Clements v2025"')
    parser.add_argument("encounters", nargs="+", type=Path, help="Capture and report CSV paths")
    args = parser.parse_args()

    ids = set()
    for path in args.encounters:
        with path.open(encoding="utf-8-sig", newline="") as file:
            for row in csv.DictReader(file):
                if row.get("avibase_id"):
                    ids.add(row["avibase_id"])
    invalid = sorted(id_ for id_ in ids if not AVIBASE_ID.fullmatch(id_))
    if invalid:
        parser.error("Invalid Ringing DP Avibase IDs: " + ", ".join(invalid))

    matches = defaultdict(set)
    with args.checklist.open(encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        columns = {re.sub(r"[^a-z0-9]+", "_", key.lower()).strip("_"): key for key in reader.fieldnames}
        required = {"taxon_concept_id", "scientific_name", "english_name", "category"}
        if missing := required - columns.keys():
            parser.error("Checklist is missing columns: " + ", ".join(sorted(missing)))
        for row in reader:
            id_ = "avibase-" + row[columns["taxon_concept_id"]].strip().removeprefix("avibase-").upper()
            if id_ in ids:
                rank = row[columns["category"]].strip().lower()
                matches[id_].add((
                    row[columns["scientific_name"]].strip(),
                    row[columns["english_name"]].strip(),
                    rank if rank in RANKS else "",
                ))

    unresolved = sorted(id_ for id_ in ids if not matches[id_] or any(not row[0] for row in matches[id_]))
    ambiguous = sorted(id_ for id_ in ids if len(matches[id_]) > 1)
    if unresolved or ambiguous:
        problems = []
        if unresolved:
            problems.append("No named match: " + ", ".join(unresolved))
        if ambiguous:
            problems.append("Multiple checklist entries disagree: " + ", ".join(ambiguous))
        parser.error(". ".join(problems))

    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(["avibase_id", "scientific_name", "vernacular_name", "taxon_rank", "checklist"])
    for id_ in sorted(ids):
        writer.writerow([id_, *next(iter(matches[id_])), args.checklist_version])


if __name__ == "__main__":
    main()
