"""Write translations/euring_2020/species.csv: EURING species codes to Avibase concepts.

The codes come from the species table in the `euring` Python package (`pip install euring`),
the Avibase concepts from the integrated eBird/Clements checklist. A code gets a concept only when the
checklist has one with the same meaning; the others keep an empty `avibase_id`, so a bird is
never given a taxon that nobody named.

- same name: `exact`, or `close` when the taxon of the checklist is wider;
- other genus or rank for the same birds (GENERA and RENAMED below, reviewed by hand): `close`;
- "sensu lato": the checklist's slash or lumped species with the same members: `close`;
- hybrids: `exact`, or `broad` when the code also tells the sex of the parents;
- obsolete codes: the concept of the code that replaces them: `close`.

`note` starts with the EURING name; a comment follows after a semicolon.

    python scripts/build_euring_species.py --checklist ebird_clements_2026_integrated_checklist.csv
"""
import argparse
import csv
import re
from pathlib import Path

from euring.data.code_table_species import TABLE

TARGET = Path(__file__).resolve().parent.parent / "translations" / "euring_2020" / "species.csv"

# EURING name -> name in the checklist: the same species in another genus.
GENERA = {
    "Emberiza siemsseni": "Schoeniclus siemsseni", "Emberiza variabilis": "Schoeniclus variabilis",
    "Emberiza spodocephala": "Schoeniclus spodocephalus", "Emberiza sulphurata": "Schoeniclus sulphuratus",
    "Emberiza elegans": "Schoeniclus elegans", "Emberiza chrysophrys": "Schoeniclus chrysophrys",
    "Emberiza tristrami": "Schoeniclus tristrami", "Emberiza rustica": "Schoeniclus rusticus",
    "Emberiza pusilla": "Schoeniclus pusillus", "Emberiza rutila": "Schoeniclus rutilus",
    "Emberiza aureola": "Schoeniclus aureolus", "Emberiza schoeniclus": "Schoeniclus schoeniclus",
    "Emberiza schoeniclus schoeniclus": "Schoeniclus schoeniclus schoeniclus",
    "Emberiza schoeniclus witherbyi": "Schoeniclus schoeniclus witherbyi",
    "Emberiza schoeniclus lusitanica": "Schoeniclus schoeniclus lusitanicus",
    "Emberiza pallasi": "Schoeniclus pallasi", "Emberiza yessoensis": "Schoeniclus yessoensis",
    "Emberiza bruniceps": "Melophus bruniceps", "Emberiza melanocephala": "Melophus melanocephalus",
    "Emberiza lathami": "Melophus lathami", "Emberiza striolata": "Fringillaria striolata",
    "Emberiza tahapisi": "Fringillaria tahapisi", "Emberiza goslingi": "Fringillaria goslingi",
    "Emberiza affinis": "Fringillaria affinis", "Emberiza cabanisi": "Fringillaria cabanisi",
    "Emberiza flaviventris": "Fringillaria flaviventris", "Emberiza sahari": "Fringillaria sahari",
    "Charadrius dubius": "Thinornis dubius", "Charadrius placidus": "Thinornis placidus",
    "Charadrius forbesi": "Thinornis forbesi", "Charadrius tricollaris": "Thinornis tricollaris",
    "Troglodytes troglodytes": "Nannus troglodytes", "Pardaliparus venustulus": "Periparus venustulus",
    "Telophorus cruentus": "Rhodophoneus cruentus", "Basileuterus lachrymosus": "Euthlypis lachrymosa",
    "Platysteira castanea": "Dyaphorophyia castanea", "Lanius corvinus": "Corvinella corvina",
    "Ploceus superciliosus": "Plocepasser superciliosus", "Columba larvata": "Aplopelia larvata",
    "Phoeniculus castaneiceps": "Rhinopomastus castaneiceps",
}
# EURING name -> name in the checklist: the same birds at another rank or under another label.
RENAMED = {
    "Anas carolinensis": "Anas crecca carolinensis",
    "Milvus aegyptius": "Milvus migrans aegyptius/parasitus",
    "Thalasseus acuflavidus": "Thalasseus sandvicensis acuflavidus",
    "Leucocarbo nivalis": "Leucocarbo atriceps nivalis",
    "Leucocarbo georgianus": "Leucocarbo atriceps georgianus",
    "Taeniopygia castanotis": "Taeniopygia guttata castanotis",
    "Camaroptera brevicaudata": "Camaroptera brachyura [brevicaudata Group]",
    "Apus sladeniae": "Apus barbatus sladeniae",
    "Campethera cailliautii": "Campethera maculosa [cailliautii Group]",
    "Strix mauritanica": "Strix aluco mauritanica",
    "Erithacus rubecula superbus": "Erithacus superbus superbus",
    "Erithacus rubecula marionae": "Erithacus superbus marionae",
    "Anser anser var. domestica": "Anser anser (Domestic type)",
    "Anas platyrhynchos var. domestica": "Anas platyrhynchos (Domestic type)",
    "Columba livia var. domestica": "Columba livia (Feral Pigeon)",
    "Streptopelia roseogrisea var. risoria": "Streptopelia roseogrisea (Domestic type)",
    "Uria sp.": "Uria lomvia/aalge",
    "Larus argentatus/cachinnans/michahellis": "Larus cachinnans/argentatus/michahellis",
}


def parents(name):
    """The parents of a hybrid, as full names: `Larus argentatus x hyperboreus` gives two Larus."""
    names = []
    for part in re.sub(r"\s*[(\[].*?[)\]]", "", name).split(" x "):
        words = part.split()
        names.append(" ".join(words if words[0][0].isupper() or not names else [names[0].split()[0], *words]))
    return frozenset(names)


def members(name):
    """The species of a slash: `Larus cachinnans/argentatus` gives two Larus."""
    genus, names = "", set()
    for part in name.split("/"):
        words = part.split()
        if words[0][0].isupper():
            genus = words.pop(0)
        names.add(" ".join([genus, *words]))
    return frozenset(names)


def named(note, word):
    """The binomials after `Includes` or `Excludes` in a EURING note."""
    found = re.search(rf"\b{word}\b(.*?)(?=\b(?:In|Ex)cludes?\b|\bbut\b|$)", note, re.I)
    text = found[1].replace("Pterdoroma", "Pterodroma") if found else ""
    return set(re.findall(r"\b([A-Z][a-z]+ [a-z]{4,})", text))


class Checklist:
    def __init__(self, path):
        with path.open(encoding="utf-8-sig", newline="") as fh:
            rows = [r for r in csv.DictReader(fh) if r["taxon concept ID"] and r["scientific name"]]
        self.ids = {}
        self.hybrids, self.slashes, self.species = {}, {}, set()
        for r in rows:
            name, category = r["scientific name"], r["category"]
            self.ids.setdefault(name, "avibase-" + r["taxon concept ID"].removeprefix("avibase-").upper())
            if category == "hybrid":
                self.hybrids.setdefault(parents(name), name)
            elif category == "slash":
                self.slashes.setdefault(members(name), name)
            elif category == "species":
                self.species.add(name)

    def lumps(self, species, other):
        """Whether the checklist has `other`, a species for EURING, within `species`."""
        epithet = other.split()[1]
        return other not in self.species and any(
            n.startswith(species + " ") and epithet in re.split(r"[\s/\[\]]", n) for n in self.ids)


def translate(entry, checklist):
    """(name in the checklist, match) of one EURING entry; no name when the checklist has no such concept."""
    name, note = entry["name"], entry["notes"] or ""
    if name in GENERA:
        return GENERA[name], "close"
    if name in RENAMED:
        return RENAMED[name], "close"
    if " x " in name:
        full = re.sub(r"\b[A-Z]\. (\w+)$", rf"{name.split()[0]} \1", name)
        hybrid = checklist.hybrids.get(parents(full))
        sexed = re.search(r"\bmale\b", note, re.I)
        return hybrid, "broad" if sexed else "exact"
    if re.search(r"sensu lato|s\. lato", name):
        words = re.sub(r"\s*(sensu lato|s\. lato).*", "", name).split()
        included = named(note, "Includes")
        if len(words) != 2 or not included:
            return None, "none"
        species = " ".join(words)
        slash = checklist.slashes.get(frozenset({species, *included}))
        if slash:
            return slash, "close"
        if species in checklist.species and all(checklist.lumps(species, other) for other in included):
            return species, "close"
        return None, "none"
    if name in checklist.ids:
        differs = any(checklist.lumps(name, other) for other in named(note, "Excludes"))
        return name, "close" if differs else "exact"
    return None, "none"


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--checklist", required=True, type=Path, help="Integrated eBird/Clements CSV")
    checklist = Checklist(parser.parse_args().checklist)
    if unknown := sorted({*GENERA.values(), *RENAMED.values()} - set(checklist.ids)):
        parser.error("Not in the checklist, review GENERA and RENAMED: " + ", ".join(unknown))

    entries = {e["code"]: e for e in TABLE}
    results = {code: translate(e, checklist) for code, e in entries.items()}
    with TARGET.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["code", "avibase_id", "match", "note"])
        for code, entry in sorted(entries.items()):
            name, match = results[code]
            comments = [entry["name"].strip()]
            replaced = re.search(r"\b[Uu]se (?:code )?(\d{4,5})(?! or|\d)(?! to)", entry["notes"] or "")
            if not name and replaced and re.search(r"obsolete|no longer", entry["name"] + entry["notes"], re.I):
                new = replaced[1].zfill(5)
                if new in results and results[new][0]:
                    name, match = results[new][0], "close"
                    comments.append(f"replaced by {new} {entries[new]['name']}")
            if not name:
                match = "none"
            elif name != entry["name"] and match != "exact":
                comments.append(f"{name} in Clements")
            elif match == "close":
                comments.append("narrower than the Clements taxon")
            if match == "broad":
                comments.append(entry["notes"])
            writer.writerow([code, checklist.ids[name] if name else "", match, "; ".join(comments)])


if __name__ == "__main__":
    main()
