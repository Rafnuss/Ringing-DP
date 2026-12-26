"""Write translations/euring_2020/species.csv: EURING species codes to Avibase concepts.

The codes come from the species table in the `euring` Python package (`pip install euring`),
the Avibase concepts from the integrated eBird/Clements checklist and, for concepts that the checklist
lacks, such as a species before a split, from Avibase itself. Every code for a bird gets a concept; when
none has the same meaning, it is the narrowest wider one found, with match `broad`.

- same name: `exact`, or `close` when the taxon of the checklist is wider;
- other genus or rank for the same birds (GENERA and RENAMED below, reviewed by hand): `close`;
- "sensu lato": the checklist's slash or lumped species with the same members: `close`;
- hybrids: `exact`, or `broad` when the code also tells the sex of the parents;
- AVIBASE and REVIEWED below, chosen by hand, for the codes that these rules do not cover;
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
    "Phoeniculus castaneiceps": "Rhinopomastus castaneiceps", "Neochen jubata": "Oressochen jubatus",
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

# EURING code -> concept that Avibase has and the checklist lacks: (id, name in Avibase, match).
# The page of a concept is https://avibase.bsc-eoc.org/species.jsp?avibaseid=<id>.
AVIBASE = {
    # Species before a split
    "00460": ("92BC2670", "Puffinus [puffinus, yelkouan, opisthomelas, auricularis, newelli or gavia]", "broad"),
    "00480": ("CA23ED8D", "Puffinus [assimilis, baroli or boydi, incl. myrtae]", "close"),
    "01070": ("8261A45D", "Butorides [striata, atricapilla or virescens, excl. sundevalli]", "broad"),
    "03290": ("FC3D07C6", "Lagopus [lagopus or scotica]", "exact"),
    "05920": ("0B1D7616", "Larus [argentatus, cachinnans, michahellis, heuglini, vegae, mongolicus]", "close"),
    "08380": ("0562A30F", "Merops [orientalis, viridissimus or cyanophrys]", "exact"),
    "08390": ("D646439D", "Merops [superciliosus or persicus]", "exact"),
    "09900": ("47DA0258", "Ptyonoprogne [fuligula, rufigula or obsoleta]", "close"),
    "10580": ("ACCC4E9B", "Cistothorus [platensis or stellaris]", "exact"),
    "10650": ("46A74E57", "Troglodytes [aedon, brunneicollis, martinicensis, musculus, beani or cobbi]", "close"),
    "11390": ("F5463F0D", "Saxicola [rubicola, torquatus, sibilla, albofasciatus, maurus or stejnegeri]", "exact"),
    "12610": ("58CA338C", "Curruca [sarda or balearica]", "exact"),
    "12700": ("DE4E75A5", "Curruca [nana or deserti]", "exact"),
    "16370": ("C757AC22", "Fringilla [teydea or polatzeki]", "exact"),
    "16440": ("AF2174DF", "Carduelis [citrinella or corsicana]", "exact"),
    "18630": ("F70A6892", "Emberiza [striolata or sahari]", "exact"),
    "18640": ("49691092", "Emberiza [tahapisi or goslingi]", "exact"),
    "19150": ("6F121A11", "Icterus [dominicensis, portoricensis, melanopsis or northropi]", "exact"),
    "27060": ("235DAAFD", "Geothlypis [aequinoctialis, auricularis, velata or chiriquensis]", "exact"),
    "27210": ("D639DF0C", "Momotus [momota, coeruliceps or subrufescens]", "close"),
    "34760": ("133CB240", "Salpornis [spilonota or salvadori]", "exact"),
    # Genera
    "02089": ("D3CCA078", "Somateria sp.", "exact"),
    "02399": ("177D4FBB", "Milvus sp.", "exact"),
    "03699": ("019D423F", "Perdix sp.", "exact"),
    "11129": ("4AB7C14F", "Luscinia sp.", "exact"),
    "13169": ("C5AF54C8", "Regulus sp.", "exact"),
    "15249": ("6938F4A4", "Lanius sp.", "exact"),
    "16389": ("D40D34FD", "Fringilla sp.", "exact"),
    "18819": ("869B5DF7", "Emberiza sp.", "exact"),
    # Subspecies that the checklist does not recognise
    "01843": ("6272A003", "Anas crecca nimia", "exact"),
    "03702": ("BD3B3524", "Coturnix coturnix confisa", "exact"),
    "09621": ("D9103D6C", "Melanocorypha bimaculata bimaculata", "exact"),
    "10192": ("11C01435", "Motacilla cinerea canariensis", "exact"),
    # Hybrids
    "90161": ("7814EC49", "Chloris chloris x Spinus spinus", "exact"),
    "90250": ("5BAEE518", "Anatinae hybrid", "broad"),
    "90251": ("5BAEE518", "Anatinae hybrid", "broad"),
    "90252": ("5BAEE518", "Anatinae hybrid", "broad"),
    "90300": ("739169F7", "Acrocephalus [palustris x scirpaceus]", "exact"),
    "90301": ("739169F7", "Acrocephalus [palustris x scirpaceus]", "broad"),
    "90302": ("739169F7", "Acrocephalus [palustris x scirpaceus]", "broad"),
    "90400": ("60184EA9", "Dendrocopos [leucotos x major]", "exact"),
    "90510": ("ABFAADAA", "Hirundo rustica x Cecropis daurica", "exact"),
    "90511": ("ABFAADAA", "Hirundo rustica x Cecropis daurica", "broad"),
    "90512": ("ABFAADAA", "Hirundo rustica x Cecropis daurica", "broad"),
    "90710": ("5BAEE518", "Anatinae hybrid", "broad"),
    "90780": ("5BAEE518", "Anatinae hybrid", "broad"),
}
# EURING code -> (name in the checklist, match).
REVIEWED = {
    "00000": ("Aves sp.", "exact"),
    "00021": ("Gavia stellata", "close"),
    "00022": ("Gavia stellata", "broad"),
    "00210": ("Macronectes giganteus/halli", "exact"),
    "00260": ("Pterodroma sp.", "broad"),
    "00499": ("Procellariidae sp. (shearwater sp.)", "broad"),
    "00580": ("Hydrobates sp. (Band-rumped complex)", "close"),
    "00919": ("Pelecanus sp.", "exact"),
    "01569": ("Anatidae (goose sp.)", "exact"),
    "01573": ("Aves sp.", "broad"),
    "02239": ("Mergellus/Lophodytes/Mergus sp.", "exact"),
    "02749": ("Lophospiza/Aerospiza/Tachyspiza/Accipiter/Astur sp.", "close"),
    "02919": ("Buteo sp.", "close"),
    "03009": ("Accipitriformes/Falconiformes sp.", "exact"),
    "04169": ("Porzana/Zapornia sp.", "exact"),
    "04409": ("Gruidae sp.", "broad"),
    "04839": ("Charadrius/Thinornis/Anarhynchus sp.", "close"),
    "05128": ("Calidris alpina", "broad"),
    "05659": ("Charadriiformes sp. (shorebird sp.)", "exact"),
    "05699": ("Stercorarius sp. (skua sp.)", "broad"),
    "05709": ("Stercorarius sp.", "exact"),
    "06409": ("Alcidae sp.", "broad"),
    "06410": ("Brachyramphus/Synthliboramphus sp.", "broad"),
    "06429": ("Brachyramphus/Synthliboramphus sp.", "broad"),
    "06829": ("Columbidae sp.", "close"),
    "07719": ("Strigiformes sp.", "broad"),
    "09622": ("Melanocorypha bimaculata", "broad"),
    "10140": ("Anthus spinoletta/petrosus", "exact"),
    "11970": ("Turdus atrogularis/ruficollis", "exact"),
    "12399": ("Helopsaltes/Locustella sp.", "exact"),
    "12609": ("Iduna/Hippolais/Acrocephalus sp.", "broad"),
    "12981": ("Phylloscopus proregulus", "close"),
    "13369": ("Muscicapidae sp.", "exact"),
    "13430": ("Ficedula albicilla/parva", "exact"),
    "13481": ("Ficedula albicollis", "close"),
    "14623": ("Cyanistes caeruleus x cyanus", "close"),
    "15140": ("Lanius phoenicuroides/isabellinus", "exact"),
    "15151": ("Lanius collurio", "close"),
    "16630": ("Acanthis flammea flammea/rostrata/cabaret", "exact"),
    "16633": ("Acanthis flammea flammea/rostrata", "exact"),
    "16640": ("Acanthis flammea hornemanni/exilipes", "exact"),
    "16649": ("Fringillidae sp.", "broad"),
    "17950": ("Arremon sp. (torquatus complex)", "exact"),
    "18340": ("Passerella iliaca", "exact"),
    "20900": ("Acrocephalus scirpaceus [baeticatus Group]", "close"),
    "24995": ("Aves sp.", "broad"),
    "24997": ("Aves sp.", "broad"),
    "24998": ("Aves sp.", "broad"),
    "26580": ("Curruca curruca minula/margelanica", "exact"),
    "27741": ("Pachyptila turtur", "broad"),
    "27742": ("Pachyptila turtur", "broad"),
    "31280": ("Cisticola aberrans [emini Group]", "close"),
    "35160": ("Thamnolaea cinnamomeiventris [cinnamomeiventris Group]", "close"),
    "90050": ("Anas platyrhynchos", "broad"),
    "90051": ("Anas platyrhynchos", "broad"),
    "90052": ("Anas platyrhynchos", "broad"),
    "90060": ("Falco sp.", "broad"),
    "90120": ("Acrocephalus sp.", "broad"),
    "90121": ("Acrocephalus sp.", "broad"),
    "90122": ("Acrocephalus sp.", "broad"),
    "90130": ("Ficedula sp.", "broad"),
    "90160": ("Fringillidae sp.", "broad"),
    "90170": ("Hippolais sp.", "broad"),
    "90171": ("Hippolais sp.", "broad"),
    "90172": ("Hippolais sp.", "broad"),
    "90340": ("Acrocephalus sp.", "broad"),
    "90360": ("Paridae sp.", "broad"),
    "90370": ("Acanthis flammea", "broad"),
    "90380": ("Sylvia/Curruca sp.", "broad"),
    "90410": ("Paridae sp.", "broad"),
    "90670": ("Anatidae (goose sp.)", "broad"),
    "90700": ("Acrocephalus sp.", "broad"),
    "90810": ("Schoeniclus sp.", "broad"),
    "90820": ("Oenanthe sp.", "broad"),
    "90830": ("Macronectes giganteus/halli", "broad"),
    "99931": ("Anatidae (duck sp.)", "exact"),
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
    if unknown := sorted({*GENERA.values(), *RENAMED.values(), *(n for n, _ in REVIEWED.values())}
                         - set(checklist.ids)):
        parser.error("Not in the checklist, review GENERA, RENAMED and REVIEWED: " + ", ".join(unknown))

    entries = {e["code"]: e for e in TABLE}
    results = {code: REVIEWED.get(code) or translate(e, checklist) for code, e in entries.items()}
    with TARGET.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(["code", "avibase_id", "match", "note"])
        for code, entry in sorted(entries.items()):
            name, match = results[code]
            comments = [entry["name"].strip()]
            if code in AVIBASE:
                avibase_id, name, match = AVIBASE[code]
                if name != entry["name"]:
                    comments.append(f"{name} in Avibase")
                writer.writerow([code, f"avibase-{avibase_id}", match, "; ".join(comments)])
                continue
            replaced = re.search(r"\b[Uu]se (?:code )?(\d{4,5})(?! or|\d)(?! to)", entry["notes"] or "")
            if not name and replaced and re.search(r"obsolete|no longer", entry["name"] + entry["notes"], re.I):
                new = replaced[1].zfill(5)
                if new in AVIBASE:
                    avibase_id = f"avibase-{AVIBASE[new][0]}"
                    comments.append(f"replaced by {new} {entries[new]['name']}")
                    writer.writerow([code, avibase_id, "close", "; ".join(comments)])
                    continue
                if new in results and results[new][0]:
                    name, match = results[new][0], "close"
                    comments.append(f"replaced by {new} {entries[new]['name']}")
            if not name:
                match = "none"
            elif name != entry["name"] and (match != "exact" or code in REVIEWED):
                comments.append(f"{name} in Clements")
            elif match == "close":
                comments.append("narrower than the Clements taxon")
            if match == "broad" and entry["notes"] and code not in REVIEWED:
                comments.append(entry["notes"])
            writer.writerow([code, checklist.ids[name] if name else "", match, "; ".join(comments)])


if __name__ == "__main__":
    main()
