"""Check a local CSV package against the Ringing DP draft in this checkout."""
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

from frictionless import Package
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCORE_LIMITS = {
    ("fat_score", "fat_scale"): {"kaiser_1993": 8, "maps": 7, "ngulia": 4},
    ("muscle_score", "muscle_scale"): {"euring": 3},
    ("brood_patch", "brood_patch_scale"): {"rsea": 2, "maps": 5},
}


def row_errors(table, row, indexes):
    """Check relationships that cannot be expressed by individual column constraints."""
    for prefix in {"sites": ("",), "reports": ("",), "nets": ("start_", "end_")}.get(table, ()):
        if bool(row.get(prefix + "latitude")) != bool(row.get(prefix + "longitude")):
            yield f"give {prefix}latitude and {prefix}longitude together"
    if table in ("sites", "reports") and row.get("coordinate_uncertainty") and not row.get("latitude"):
        yield "coordinate_uncertainty requires a point"
    if table == "sites":
        if not (row.get("latitude") or row.get("geometry")):
            yield "supply a point or geometry"
        if row.get("geometry"):
            if json.loads(row["geometry"]).get("type") not in ("Polygon", "MultiPolygon"):
                yield "geometry must be a Polygon or MultiPolygon"
            if row.get("coordinate_uncertainty"):
                yield "omit coordinate_uncertainty with geometry"
    if table == "reports":
        if not any(row.get(k) for k in ("site_id", "latitude", "country_code", "locality")):
            yield "give a site, coordinates, locality or country"
        if row.get("site_id") and (row.get("latitude") or row.get("locality")):
            yield "use site_id instead of coordinates or locality"
    if table == "nets" and row.get("end_latitude") and row.get("end_longitude"):
        if not (row.get("start_latitude") and row.get("start_longitude")):
            yield "give the first pole before the second"
        elif all(float(row["start_" + axis]) == float(row["end_" + axis]) for axis in ("latitude", "longitude")):
            yield "net poles must be distinct"
    if table == "sessions":
        if row.get("visit_period") and row.get("protocol") not in ("constant_effort", "maps"):
            yield "visit_period requires constant_effort or maps"
        if row.get("net_ids"):
            ids = row["net_ids"].split(",")
            nets = [indexes["nets"][key] for key in ids]
            if len(ids) != len(set(ids)):
                yield "duplicate net in net_ids"
            if any(net["site_id"] != row["site_id"] for net in nets):
                yield "net belongs to another site"
            if row.get("net_count"):
                yield "omit net_count with net_ids"
            if row.get("net_length") and all(n.get("length") or n.get("end_latitude") for n in nets):
                yield "omit net_length when all lengths can be derived"
    if table == "captures":
        if row.get("net_id") and "nets" in indexes:
            session = indexes["sessions"][row["session_id"]]
            if indexes["nets"][row["net_id"]]["site_id"] != session["site_id"]:
                yield "capture net belongs to another site"
        for (score, scale), limits in SCORE_LIMITS.items():
            if row.get(score):
                if not row.get(scale):
                    yield f"{score} requires {scale}"
                elif row[scale] in limits and float(row[score]) > limits[row[scale]]:
                    yield f"{score} exceeds the {row[scale]} scale"
    if table in ("captures", "reports"):
        if any(row.get("verbatim_" + key) for key in ("age", "sex", "marks", "condition", "encounter")) and not row.get("code_system"):
            yield "verbatim codes require code_system"
        if row.get("calendar_year_exact") and not row.get("calendar_year"):
            yield "calendar_year_exact requires calendar_year"
        if row.get("age_years_min") and row.get("age_years_max") and float(row["age_years_min"]) > float(row["age_years_max"]):
            yield "age_years_min exceeds age_years_max"

    if table not in ("captures", "reports", "sessions"):
        return
    dates = [row.get("start_datetime"), row.get("end_datetime")] if table == "sessions" else (row.get("datetime") or "").split("/")
    try:
        for date in filter(None, dates):
            # A year or month is valid in reports. Pad only for the calendar check.
            if len(date) == 4:
                date += "-01"
            if len(date) == 7:
                date += "-01"
            datetime.fromisoformat(date.replace("Z", "+00:00"))
    except ValueError:
        yield "invalid calendar date"
        return
    if len(dates) == 2 and all(dates):
        start, end = dates
        if "T" in start and "T" in end:
            reversed_dates = datetime.fromisoformat(start.replace("Z", "+00:00")) > datetime.fromisoformat(end.replace("Z", "+00:00"))
        else:
            precision = min(len(start), len(end), 10)
            reversed_dates = start[:precision] > end[:precision]
        if reversed_dates:
            yield "end precedes start"


def validate_package(path):
    descriptor = json.loads(path.read_text())
    profile = json.loads((ROOT / "ringing-dp-profile.json").read_text())
    validator = Draft202012Validator(profile["allOf"][1])
    errors = [f"{e.json_path}: {e.message}" for e in validator.iter_errors(descriptor)]
    if errors:
        return errors

    standard = {p.name.split("-")[0] for p in ROOT.glob("*-table-schema.json")}
    resources = {}
    indexes = {}
    names = [r["name"] for r in descriptor["resources"]]
    if len(names) != len(set(names)):
        errors.append("duplicate resource names")
    for resource in descriptor["resources"]:
        name = resource["name"]
        if name not in standard:
            continue
        schema = json.loads((ROOT / f"{name}-table-schema.json").read_text())
        fields = {f["name"]: f for f in schema["fields"]}
        inline = resource["schema"]
        if isinstance(inline, dict):
            declared = {f["name"]: f for f in inline["fields"]}
            for key in ("primaryKey", "foreignKeys", "fieldsMatch", "missingValues"):
                if inline.get(key) != schema.get(key):
                    errors.append(f"{name}: retain the standard {key}")
            if len(declared) != len(inline["fields"]):
                errors.append(f"{name}: duplicate inline fields")
            for key, field in fields.items():
                if key not in declared or any(declared[key].get(k) != field.get(k) for k in ("type", "format", "constraints", "links_to")):
                    errors.append(f"{name}.{key}: retain the standard inline type, format, constraints and links")
        elif inline.rsplit("/", 1)[0].replace("/refs/tags/", "/") != descriptor["$schema"].rsplit("/", 1)[0].replace("/refs/tags/", "/"):
            errors.append(f"{name}: use the same version as the package profile")
        file = path.parent / resource["path"]
        if file.suffix != ".csv" or not file.is_file():
            errors.append(f"{name}: expected a local CSV at {file}")
            continue
        with file.open(newline="", encoding="utf-8-sig") as fh:
            reader = csv.DictReader(fh)
            for key, field in fields.items():
                if field.get("constraints", {}).get("required") and key not in (reader.fieldnames or []):
                    errors.append(f"{name}: missing required column {key}")
            if name in ("sites", "nets", "sessions", "ringers", "taxa"):
                key = schema["primaryKey"][0]
                indexes[name] = {r.get(key): r for r in reader}
        resources[name] = dict(name=name, path=resource["path"], schema=schema)
    if errors:
        return errors

    report = Package({"resources": list(resources.values())}, basepath=str(path.parent)).validate()
    if not report.valid:
        return [f"{task.name}: {e.message}" for task in report.tasks for e in task.errors] + [e.message for e in report.errors]

    for name, resource in resources.items():
        links = {f["name"]: f["links_to"] for f in resource["schema"]["fields"] if "links_to" in f}
        with (path.parent / resource["path"]).open(newline="", encoding="utf-8-sig") as fh:
            for number, row in enumerate(csv.DictReader(fh), 2):
                where = f"{name} row {number}"
                missing = []
                for key, link in links.items():
                    target = link["resource"]
                    if row.get(key) and (target in indexes or link.get("required")):
                        values = row[key].split(",") if link.get("multiple") else [row[key]]
                        missing.extend(f"{where}: {key} {v} missing from {target}" for v in values if v not in indexes.get(target, {}))
                errors.extend(missing)
                if not missing:
                    errors.extend(f"{where}: {msg}" for msg in row_errors(name, row, indexes))
    return errors


if __name__ == "__main__":
    errors = validate_package(Path(sys.argv[1]).resolve())
    if errors:
        sys.exit("\n".join(errors))
    print("Ringing DP checks passed")
