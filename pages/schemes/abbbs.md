---
title: Australia (ABBBS)
permalink: /schemes/abbbs/
---

Reference notes on the Australian Bird and Bat Banding Scheme. Codes are copied from the scheme documents listed under [Sources](#sources) (accessed 2026-12-17). Anything not confirmed in a document is marked *unverified*.

* Contents
{:toc}

## ABBBS in Ringing DP {#scheme-abbbs}

<div class="scheme-overview" data-scheme="abbbs"><p class="small text-muted">This overview needs JavaScript.</p></div>


## Overview and governance

| | |
|---|---|
| **Operator** | Australian Bird and Bat Banding Scheme (ABBBS), Department of Climate Change, Energy, the Environment and Water (DCCEEW), Canberra. |
| **History** | National bird banding started in 1953 (CSIRO) and bat banding in 1960. Both moved to the Australian National Parks & Wildlife Service in 1984 and merged into the ABBBS. |
| **Scope** | Birds and bats, Australia and its external territories, including the Australian Antarctic Territory. More than 2 million records since 1953. |
| **Banders** | Authorised banders with a numbered authority (A-class banders supervise projects). Corporate banding groups have authority numbers such as `8001`. |
| **Projects** | Every record belongs to a registered project with a clear research objective, supervised by an A-class bander. Projects report each year by 30 June. |
| **Manual** | *Australian Bird Banders Manual* (ABBM), the reference for all authorised codes. It is being revised chapter by chapter into "technical reference documents". The full code lists are not online (see below). |
| **Bands** | Metal bands: 3-digit size prefix + 5-digit serial (`012-34567`, stored `01234567`); bat bands have a 2-digit prefix; kingfisher K-bands are written with letters (`K012345`). About 40 band types in aluminium (AM), alloy (AY), incoloy (IN) and stainless steel (SS); Monel (ML) is no longer issued. Colour bands, engraved leg flags, wing tags and neck collars need a separate colour-marking approval. Flags on migratory shorebirds follow the EAAFP flagging protocol. |

## Submission format and tools

- **CODD** (*Capture Of Disk Data*), the format the ABBBS Oracle database accepts. It is described in *Data Preparation Guidelines for Banders* (CODD Version 1.8, November 2015).
- **Template:** `abbbs-data-submission-template.csv`, a header row only:
  `Band number,Retrap,Species,Age,How aged,Sex,How sexed,Date,Locode,Time,Method ,Status,Bander,Project No`
- **ABBBS Secure Client Portal:** a Data Validation Service (online for up to about 500 records, otherwise by email report) and a Data Submission Service (comma- or tab-delimited, spreadsheet, or Avetech exports). A "Data despatch summary" comes back by email.
- **Rules:** 14 fields in a fixed order, all present even when blank. Upper case. Leading zeros optional except in time. Additional information goes in field 15 onwards, with the code as the column header.
- **Fields 15+:** the ABBBS asks for these and adds them by hand:
  - `CB` / `LF`: colour-band or leg-flag details;
  - `RW`: this band was replaced with band …;
  - `RE`: this band replaces band …;
  - `OB`: this animal also carries band ….

  Other extra data (morphometrics etc.) are "curated but not computerised".
- **Foreign bands:** recoveries of foreign bands go on a data sheet or by email, not through CODD.
- **Sites (Locodes):** each site is registered in advance on the *ABBBS Location Code Request* sheet. Its columns are Authority number, Project number, Locode (≤ 6 characters), Code name (≤ 40 characters), Location, State, Latitude and Longitude in degrees-minutes-seconds, and Elevation (m).
- **Public reports:** an online form (metal band ID or colour marks, read top to bottom per leg, species, exact or approximate date, location as GPS or description, photos).
- **Supplementary sheets:** moult recording sheet (Type 1) and a plumage and soft-parts description sheet (PDF/DOCX). These are not part of CODD.

## Record model

- **One row per encounter of a band**, banding and recovery in the same file. The `Retrap` field is blank for a banding record and carries a code for every later encounter.
- **Site and project are references**, not repeated fields. Locode and project number point to registered records holding coordinates and project metadata. There is no session or effort table in CODD. A 1985 *Banders Diary* form (weather, number of nets, net times) was planned (*unverified* whether it exists in the current database).
- **Status says what happened to the bird and the band** at the end of the encounter (alive / dead × band left / removed / replaced), so it is required for every row, banding included (`13` = released alive with band).
- **Method of encounter** is required for every row and covers capture methods and how dead birds were found.
- **Band events without a bird** use species `0`, age and sex `U`, method `44` (band lost) or `45` (band destroyed or damaged) and status `00`.
- **Retrap** = the bander's own band (`R`, or `S` for the same day); **control** = another bander's band (`C`); **recovery** = dead bird (`D`). Recoveries from the public are processed by the ABBBS office.

## Fields (CODD v1.8)

| # | Field | Format | Required | Meaning |
|---|---|---|---|---|
| 1 | Band number | text, `12345678` or `123-45678`, `K012345` | yes | Australian band number; the dash is stripped |
| 2 | Retrap | code | blank for banding; required otherwise | type of re-encounter |
| 3 | Species | integer, `0`, `1000` or `NONE` | yes | CAVS number (Census of Australian Vertebrate Species, formerly RAOU number) |
| 4 | Age | code | no (blank = unknown) | age or minimum age |
| 5 | How aged | up to 2 codes | if age given | criteria used |
| 6 | Sex | `M`, `F`, `U` | no (blank = unknown) | sex |
| 7 | How sexed | up to 2 codes | if sex given | criteria used |
| 8 | Date | `DDMMYYYY` or `DD/MM/YYYY` | yes | date released after banding, or recaptured / recovered |
| 9 | Locode | 1–2 character site code, or co-op site number + code (`8504MG`) | yes | registered location |
| 10 | Time | `HHMMTZ`, e.g. `0600ED` | no | time of release or recovery, with time zone |
| 11 | Method | 2-digit code | yes | method of encounter |
| 12 | Status | 2-digit code | yes | last known fate of bird and band |
| 13 | Bander | authority number | yes | holder of the band (banding) or reporting bander (recovery) |
| 14 | Project No | 1–2 digit or co-op 6 digit | yes | registered project |
| 15+ | `CB`, `LF`, `RW`, `RE`, `OB`, others | free | requested | colour marks, band replacements, extra data |

## Code tables

### Encounter (`Retrap`)

| Code | Meaning |
|---|---|
| blank | banding record |
| `R` | retrap of your own band |
| `S` | same-day recovery of your own band |
| `C` | control: recovery of someone else's band |
| `D` | recovery of a dead bird carrying your band |

### Age

| Code | Meaning (CODD examples) |
|---|---|
| `P` | pullus |
| `1` | first year or immature |
| `1+` | at least 1 year old |
| `2` | in the second year of life |
| `U` or blank | unknown |

The full list (e.g. `2+`, `3`, `3+`, runner, juvenile) is in the ABBM and is *unverified* here. Published studies use `2+` for "second year or older". Before 1984 the schedule used `P` pullus, `R` runner, `J` juvenile, `I` immature, `A` adult, `F/F` free-flying; "new" age codes were introduced on 30 June 1984.

### How aged / how sexed

| Code | Field | Meaning |
|---|---|---|
| `P` | both | plumage |
| `O` | both | other characteristics (aged: abdomen, gape flange, palate) |
| `K` | aged | known age (retrap of a bird of known banding age) |
| `B` | sexed | brood patch |
| `M` | sexed (and in `PM` for aged) | listed in the CODD summary table without a definition; probably measurements (*unverified*) |
| `U` or blank | both | unknown |

Two codes can be combined (`PO`, `BP`, `PM`).

### Sex

`M` male, `F` female, `U` unknown. There is no "probable" code.

### Method of encounter (field 11)

Confirmed numeric codes (CODD and band-size list): `03` trapped in a mist-net, `08` trapped by hand or with hand-held net, `25` found sick or injured, `44` band lost, `45` band destroyed or defective. Others appear in examples: `01` (a recovery example, read as "probably trapped, device unspecified") and `4` (a co-op site example).

Wording of other method codes, as exported to GBIF (numeric codes *unverified*):
- trapped by hand or with handheld net; hand caught at roost or nest; hand caught at nest; probably trapped, device unknown;
- band number read in field (bird not trapped); readable band/flag sighted in field, number on standard band inferred; band number/colour marking sighted on bird on nest; colour marker/transmitter/geolocator found not on bird (band no. inferred);
- found beachwashed or floating in sea or freshwater; found dead, cause unknown; found dead in/near a nest or burrow (pulli and adults) or roost (bats); found dead, injured or exhausted after a storm; found sick or injured; exhausted; carcass being eaten by scavenging birds or animals;
- caught on longline; trapped because tangled in fishing gear; collided with a moving ship/boat; taken/attacked by a wild bird; injured or killed by human (not for food); shot (reason unknown); taken for scientific study (not banding);
- band only found; leg (or wing) and band only found; band found on bird, no further data on method of encounter; method not covered by code.

Method therefore merges the EURING fields *Catching Method*, *Circumstances* and part of *Condition*.

### Status (field 12)

Confirmed numeric codes: `13` released alive with the band, `05` dead and band removed, `10` rehabilitation attempted but bird died, band left on, `00` status of bird and band unknown (used for lost, defective or destroyed bands).

Wording of other status codes, as exported to GBIF (numeric codes *unverified*):
- alive: released alive with the band; alive in the wild with the band; released alive and the band was replaced due to wear; released alive carrying 2 or more bands; released alive and the band was removed; rehabilitated and released alive with the band; alive in captivity with band;
- dead: dead and band removed; dead and band left on; dead, status of band unknown; skeleton/dried-out corpse, band removed or status unknown; partially decomposed, band removed or status unknown; rehabilitation attempted but died, band removed or status unknown; mercy killed and band removed;
- unknown: status of bird unknown and band removed or left on; status of bird and band unknown.

Status combines EURING *Condition* (alive / dead, freshness) with *Metal Ring Information* (ring left, removed, replaced, added).

### Marks

The core record has no mark field. Colour bands and leg flags go in `CB`/`LF` columns after field 14, in no fixed notation (*unverified*). The public form asks for colours "reading from the top colour down" per leg. Second bands go in `OB`, replacements in `RW`/`RE`. Transmitters and geolocators appear only in method wording, not as marks.

### Biometrics, moult, fat, brood patch

Not part of CODD. Measurements, moult and fat scores are accepted as extra columns or on paper sheets (moult recording sheet Type 1), but not entered into the database. There are no method codes.

### Coordinates and precision

- No coordinates in the encounter record, only the Locode.
- A Locode is registered with latitude and longitude in degrees, minutes, seconds, elevation and state.
- No precision field in CODD. The Antarctic export on GBIF gives `coordinateUncertaintyInMeters` = 500 for every record.
- Public reports give GPS coordinates or a description; their precision is not recorded (*unverified*).

### Date and time precision

Full date required (`DDMMYYYY`); no code for partial dates. Time is optional, `HHMM` plus an Australian time-zone code:

| Code | Zone |
|---|---|
| `ES` | Eastern Standard |
| `ED` | Eastern Daylight |
| `CS` | Central Standard |
| `CD` | Central Daylight |
| `WS` | Western Standard |

### Species codes

CAVS numbers (Census of Australian Vertebrate Species, formerly RAOU numbers), from the *Recommended Band Size List* (No. 25, May 2018). Taxonomy follows Christidis & Boles (2008), Schodde & Mason (1999), ACAP and the Australian Faunal Directory; "the ABBBS makes no taxonomic decisions". Special values:

| Code | Use |
|---|---|
| `0` | lost, destroyed or defective band |
| `1000` | recovered bird, species unknown |
| `NONE` | hybrids and species without a number; explain in writing |

## ABBBS data on GBIF / ALA

Only one subset is published: [ABBBS Bird Banding records from the Australian Antarctic Territory and Heard Island](https://www.gbif.org/dataset/95ddbdfa-f762-11e1-a439-00145eb45e9a) (Australian Antarctic Data Centre, ALA data resource `dr159`, DOI [10.15468/eqauxe](https://doi.org/10.15468/eqauxe), CC BY 4.0, 13,628 records, 1954–2008). It holds banding and recovery records linked to the region, including recoveries elsewhere.

| Aspect | Value (DwC-A from `data.aad.gov.au/ipt`, resource `aat_abbbs`) |
|---|---|
| Core | Occurrence, no extensions |
| IDs | `occurrenceID` = `urn:catalog:AADC:ABBBS:AAD-ABBBS-<n>`, `catalogNumber` = `AAD-ABBBS-<n>` |
| Terms | `modified`, `institutionCode` (AADC), `collectionCode` (ABBBS), `basisOfRecord` (HumanObservation), `informationWithheld` ("collector identities withheld"), `recordedBy` (organisation), `individualCount`, `sex` (`U`/`M`/`F`), `lifeStage` (empty in all records), `occurrenceStatus`, `eventDate`, `year`/`month`/`day`, `fieldNotes`, `waterBody`, `country`, `locality`, `decimalLatitude`/`decimalLongitude`, `coordinateUncertaintyInMeters` (500 everywhere), `scientificNameID` (WoRMS), taxonomy |
| Encounter | in `fieldNotes`: "Bird banded on this day" (12,906) or "Bird was recovered on this day" (722), then the text of method and status, distance from banding (km) and time since banding (months) |
| Band | `fieldNotes` says "The band identifier is the Collector Number", but the archive has no `recordNumber` column. The band number is missing, so banding and recovery records cannot be linked. |

No national ABBBS dataset is on GBIF or ALA. Data are available through the scheme's online species search or on request.

## Design notes for a scheme-neutral package

| Topic | ABBBS practice | Implication |
|---|---|---|
| Encounter type | `Retrap` separates own retrap / same-day / control / dead recovery | a scheme-neutral encounter type plus "same ringer?" can be derived; same-day retraps should be kept but flagged |
| Fate | `Status` = bird state × band action | store alive/dead (`dwc:vitality`-like) and band action (added / present / removed / replaced) as two fields |
| Method | one list for capture method, sighting and finding circumstances | needs separate catching method and circumstances fields to map to EURING |
| Age | age-in-years classes with `+` (minimum age), plus "how aged" | supports EURING-like calendar ages; keep `age_method`; `1` ≠ EURING `1` (pullus) |
| Sex | no probable sex; "how sexed" | keep a sex-method field |
| Location | registered site code only | a separate **sites** table (id, coordinates, precision, elevation, state) is the natural fit; sessions can point to it |
| Biometrics | outside the core | treat as an optional measurements table (long format) rather than fixed columns |
| Marks | free-text extra columns | a separate marks table would carry flags and colour bands in a structured way |
| Project | required on every record | a dataset-level or record-level `project_id` should exist |
| Species | CAVS numbers, special codes `0`, `1000`, `NONE` | scientific name must be carried; species-unknown and band-only records need explicit values |
| GBIF | only an Antarctic subset; band number dropped | publish `organismID` = stable `bird_id`, encounter type and fate as structured values |

What is lost when ABBBS records are mapped to EURING: the time-zone code (unless converted to UTC), own-band versus control (EURING has no such field; it follows from the ringer), "how aged/how sexed" (no EURING field), band replacement and co-op site project structure. ABBBS records lack moult, biometrics and coordinates in the core file, so EURING fields for those stay empty unless taken from the Locode register.

## Sources

Accessed 2026-12-17.

- DCCEEW, Bird and bat banding: <https://www.dcceew.gov.au/science-research/bird-bat-banding>
- DCCEEW, Bander resources (data upload, templates, portal guides): <https://www.dcceew.gov.au/science-research/bird-bat-banding/becoming-bander/running-a-project>
- CODD Version 1.8, *Data Preparation Guidelines for Banders* (November 2015): <https://www.dcceew.gov.au/sites/default/files/documents/bander-guidelines-2015.pdf> (page: <https://www.dcceew.gov.au/science-research/bird-bat-banding/publications/guidelines-banders-2015>)
- ABBBS data submission template (CSV): <https://www.dcceew.gov.au/sites/default/files/documents/abbbs-data-submission-template.csv>
- ABBBS Location Code Request (XLSX): <https://www.dcceew.gov.au/sites/default/files/documents/abbbs-location-code-request.xlsx>
- Portal quick-reference cards, Data validation and Data submission: <https://www.dcceew.gov.au/sites/default/files/documents/portal-qrc-data-validation.pdf>, <https://www.dcceew.gov.au/sites/default/files/documents/portal-qrc-data-submission.pdf>
- ABBBS Recommended Band Size List No. 25 (May 2018): <https://www.dcceew.gov.au/sites/default/files/documents/band-size-list-may-2018.pdf>
- Bird and bat bands (band design, colour marking): <https://www.dcceew.gov.au/science-research/bird-bat-banding/band-design>
- Online reporting form: <https://www.dcceew.gov.au/science-research/bird-bat-banding/reporting-form>
- Search the ABBBS database: <https://www.dcceew.gov.au/science-research/bird-bat-banding/search-abbbs-database>
- GBIF dataset and DwC-A: <https://www.gbif.org/dataset/95ddbdfa-f762-11e1-a439-00145eb45e9a>, <https://data.aad.gov.au/ipt/archive.do?r=aat_abbbs>
- Pre-1984 age codes and the 1984 code change: WA Department of Parks and Wildlife, Research Materials Consolidation Reports on wader banding, 1970s–1980s (scanned): <https://library.dbca.wa.gov.au/static/FullTextFiles/217081.pdf>, <https://library.dbca.wa.gov.au/static/FullTextFiles/217079.pdf>
- Use of `2+` in published analyses: Debus et al., *Corella* 43: 81–88 (2019): <https://absa.asn.au/wp-content/uploads/2019/05/11_FINAL_V43_Pg81-88_FalconBandRecovery_Debus_V3.pdf>
