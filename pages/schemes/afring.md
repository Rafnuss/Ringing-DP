---
title: AFRING (SAFRING and RSEA)
permalink: /schemes/afring/
---

Reference notes on how ringing data are recorded and exchanged in sub-Saharan Africa. The code values below are copied from the scheme documents listed under [Sources](#sources) (accessed 2026-12-17). Anything not confirmed in a document is marked *unverified*.

## RSEA in Ringing DP {#scheme-rsea}

<div class="scheme-overview" data-scheme="rsea"><p class="small text-muted">This overview needs JavaScript.</p></div>

## SAFRING in Ringing DP {#scheme-safring}

<div class="scheme-overview" data-scheme="safring"><p class="small text-muted">This overview needs JavaScript.</p></div>


## Overview and governance

| | |
|---|---|
| **AFRING** | African Bird Ringing Scheme initiative, set up in 2004 with a grant from the Dutch government and supported by AEWA since 2005. Its aim is a ringing network, a central database and common standards for Africa. The Animal Demography Unit (SAFRING) at the University of Cape Town is the implementing agency. |
| **ringing.africa** | Web portal launched in 2025, hosted at the University of Cape Town (FitzPatrick Institute). It is the shared front end of SAFRING, the Ringing Scheme of Eastern Africa (RSEA) and AFRING: ringer login and data upload, species list, recent records, ring look-up, "I found a ring" form, manuals, ring sales. SAFRING has its own entry point (`safring.ringing.africa`) on the same system. |
| **SAFRING** | South African Bird Ringing Unit, UCT. Administers ringing in southern Africa (since 1948) and, through AFRING, in many other African countries: issues rings, keeps the ringer register, curates all records. In 2025 primary data came from 134 ringers in 9 African countries, plus recapture or resighting data from 8 more. |
| **RSEA** | Ringing Scheme of Eastern Africa, started in the early 1960s and listed among Nature Kenya's working groups. It issues rings, curates data and follows up recoveries in East Africa, and works with SAFRING to curate African data jointly under AFRING. Its 2016 Excel template is based on the SAFRING one; records are "uploaded to the AFRING website or sent to RSEA". |
| **Other users** | SAFRING describes itself as administering ringing in southern Africa "and most of the rest of Africa". Which countries use AFRING rings without a national scheme is *unverified*. The upload sheet has a Country column, so one database holds several countries and schemes. |

Ringing year: 1 July to 30 June for both SAFRING and RSEA. All outstanding data are due by 30 June.

## Submission format and tools

There is no published exchange format. Ringers fill in an Excel template and upload it on the portal ("My Data" → "Data Upload"; login with the SAFRING or ADU number). Three versions are documented:

| Version | Where | Columns (in order) |
|---|---|---|
| SAFRING electronic schedule, manual §9.3 (2001) | [Ringing manual ch. 9](https://www.ringing.africa/resources/manuals/ring-manual-09.pdf) | Ring, Code, Date, Species, Ringer, Age, Sex, Marking, Condition, Coords, Locality, Province, YrR, Mass, Wing, Moult, Colour rings, Sent |
| SAFRING "Excel Rings program", Version 1, 21 June 2002, as distributed in 2022 | [Safring-form-for-data-upload.xls](https://birds4africa.org/wp-content/uploads/2022/11/Safring-form-for-data-upload.xls) (sheets Introduction, Methods, Species, Lookups, Rings) | Ring, Code, Date, Species, Name, Ringer, Age, Sex, Mark, Cond, Coords, Locality, Prov, Country, Mass, Wing, Head, Culmen, Tail, Tarsus, Moult, Brood, Colour rings, Sent, Notes, Ring_time, Trainee |
| RSEA Electronic Ring Schedule, March 2016 (current file name `Ring eSchedule template RSEA_Ver_23.01.xls`) | column lists of template versions are not published (see [issues]({{ '/issues/#rsea-e-schedule' | relative_url }})) | Scheme, Code, Ring, SpeciesNo, Name, Age, Sex, Wing, Head, Tarsus, TM, Mass, (Fat), Bill, BM, Tail, Primary Moult, Secondaries, Tertials, Tail Moult, Body Moult, Brood, RingedBy, AFRING_No, Notes, Plumage, Mark, Cond, Colour rings, Date, Locality, Country, Coords, Latitude, Longitude, Sent |

The 2002 SAFRING workbook's Introduction still describes `YrR` and a Colour column, but its Rings sheet has `Country`, `Ring_time` and `Trainee` instead of `YrR`. The portal "How to" page asks for a trainee's name in a "secondary ringer" column. So the live upload sheet is probably newer than any of these. *Unverified*: the column list of the current portal upload sheet, which needs a login.

No mobile data-entry app was found. *BirdRing* (App Store) is a colour-ring reading app for European projects and has nothing to do with AFRING.

## Record model

- **One flat row per encounter of a ring.** There is no session or effort table. Date, place and ringer are repeated on every row. Net hours or effort are not collected.
- **Ring stock is part of the data.** Ringers type in all ring numbers when the rings arrive (code `0` in RSEA and later SAFRING), and lost rings get code `L`. Ring series can then be checked for completeness.
- **The `Code` column gives the kind of encounter** (table below). SAFRING 2001 accepts all recaptures; until then only recaptures after more than one year were sent (Schedule 2/3 forms). Recoveries go in the same sheet as recaptures, with details (state of the bird, cause of death) in Notes or in a separate report.
- **Foreign rings** are looked up on the portal (`ring_info.php?ring=…&project=FOREIGN`). The RSEA `Scheme` column has values such as `FOREIGN_SVS`.
- **Identity of a bird** = ring number (prefix + number, no spaces, hyphens or dots). There is no separate bird identifier.

## Fields

SAFRING 2002 workbook (Rings sheet), with the RSEA equivalent. "Req." follows the Methods sheet: "Ring number to Province are compulsory"; Mass, Wing and Moult are encouraged; Colour rings is compulsory when colour rings were used.

| Field | Format | Req. | Meaning | RSEA |
|---|---|---|---|---|
| Ring | text, e.g. `BC23001` | yes | full ring number, no hyphens or blanks | Ring |
| Code | code | yes | kind of record | Code |
| Date | `dd/MM/yyyy` (RSEA: `yyyy-mm-dd`) | yes | date of encounter | Date |
| Species | integer | yes | SAFRING/AFRING species number | SpeciesNo |
| Name | lookup | – | English name, filled by formula | Name |
| Ringer | integer | yes | ringer number of the ring holder | AFRING_No |
| Trainee | text | – | person who handled the bird, if a trainee | RingedBy (initials, any handler) |
| Age, Sex | code | yes | see tables | Age, Sex |
| Mark, Cond | code | yes | other marks; condition | Mark, Cond |
| Coords | `DDMMS DDMME` | yes | minute square, truncated | Coords (rounded up north of the equator) |
| Locality | text, ≤ 25 chars | yes | one name per minute square | Locality |
| Prov | code | yes | SA province (upper case) or country (lower case) | Country (lower-case ISO-like) |
| Country | text | – | country name | – |
| – | – | – | – | Latitude, Longitude (optional decimal degrees) |
| Mass | g | encouraged | also for birds of several kg | Mass |
| Wing | mm | encouraged | flattened maximum chord | Wing |
| Head, Culmen, Tail, Tarsus | mm | – | Culmen: bill; Tarsus: ESF method recommended in manual | Head, Bill + BM, Tail, Tarsus + TM |
| Moult | string | encouraged | primary scores P1–P10 | Primary Moult (+ Secondaries, Tertials, Tail Moult, Body Moult) |
| Brood | code | – | brood patch | Brood |
| Colour rings | text | if used | colour combination | Colour rings |
| Notes | text | – | e.g. resighting, recovery details | Notes, Plumage |
| Ring_time | number, e.g. `6.15` | – | time of ringing | – |
| Sent | date | never sent | ringer's own flag | Sent |
| YrR | year | 2001 only | ringing year (1 July–30 June) | – |

## Code tables

### Encounter (`Code`)

| Code | SAFRING 2001 manual | SAFRING 2002 workbook | RSEA 2016 |
|---|---|---|---|
| `0` | – | ring issued | ring issued |
| `1` | newly ringed bird | ring on bird / release | new ring on bird / release |
| `2` | recapture / control / resighting | retrap, resighting | retrap, resighting |
| `4` | resighting record | – | – |
| `L` | lost ring | lost ring | lost or destroyed ring |
| `S` | – | sick | sick |
| `X` | ring recovery | recovery | recovery (> 2 km or dead) |

The manual's `4` (resighting) is missing from the 2002 workbook, which has `0` and `S` instead. *Unverified*: which list the portal validates against today. RSEA's distance rule for `X` (more than 2 km from the ringing site, or dead) is not in the SAFRING documents.

### Age

| Code | SAFRING (manual / workbook) | RSEA |
|---|---|---|
| 0 | unknown | unknown / unageable |
| 1 | pullus / nestling | pullus |
| 2 | juvenile (free-flying, under parental care) | juvenile (> 90 % juvenile plumage) |
| 3 | immature | immature (> 10 % adult plumage) |
| 4 | adult | full adult |
| 5 | 0–½ year (workbook: 0–6 months) | – |
| 6 | ½–1 year (7–12 months) | – |
| 7 | 1–2 years | – |
| 8 | 2–3 years | – |
| 9 | older (3+ years) | – |
| 10–19 | – | sub-adult; distinct immature plumages 1–9 |

Two scales share one column in SAFRING: 0–4 are plumage classes, 5–9 are age in years. See the [crosswalk]({{ '/crosswalk/#ages-why-there-is-no-translation-table' | relative_url }}) for EURING.

### Sex

`0` unknown, `1` male, `2` female, `3` male? (probable), `4` female? (probable). The same in SAFRING and RSEA.

### Condition (`Cond`)

| Code | SAFRING manual 2001 | SAFRING workbook 2002 | RSEA |
|---|---|---|---|
| 0 | no other code required | good | good |
| 5 | – | kept for experiment before release | kept for experiment before release |
| 6 | rehabilitated | rehabilitated | rehabilitated |
| 7 | artificially reared | artificially reared | captive-bred |
| 8 | released away from place of capture | released away from capture place | released away from capture place |
| 9 | oiled and cleaned | oiled and cleaned | oiled and cleaned |
| 10 | – | – | blood sample taken |

No code says whether the bird was alive or dead, or how a recovered bird died. Those go in Notes.

### Marks (`Mark`)

`0` metal only, `1` colour rings, `2` wing tag, `3` nasal saddle, `4` collar, `5` harness, `6` dyes, `7` dyes and colour rings, `8` radio / transponder, `9` satellite. SAFRING only: `10` "Canadian" (colour ring with inscription). There are no codes for geolocators or GPS loggers, nor for whether a mark was added, present or removed.

Colour-ring notation:

| | Format | Example |
|---|---|---|
| SAFRING | left leg top→bottom, comma, right leg top→bottom; `/` between rings; `M` or `metal` | `white/blue, red/M` |
| RSEA | left leg, `#`, right leg; `*` = knee; `x` = no ring | `x*red, light green # orange flag (AF)*metal` |

### Biometrics and methods

| Item | SAFRING | RSEA |
|---|---|---|
| Wing | flattened maximum chord, mm | same |
| Mass | g, 0.2 g (< 50 g), 0.5 g (< 100 g), 1 g above | g |
| Tarsus | ESF method (foot bent 90°) recommended; no method column | `TM` 1–4 (1 = folded knee to folded foot, standard in East Africa) |
| Bill | "Culmen", no method column | `BM` 1–5 (tip to feathering / skull / nostril distal / nostril proximal / gape) |
| Fat | Kaiser 0–8 described in manual, no column | no column |

### Moult

- Primaries: one digit per feather, P1 (innermost) → P10, each `0` old, `1` missing or in pin, `2`–`4` growing (thirds), `5` new. Nine digits when P10 is reduced or absent (SAFRING example `555554310`). The SAFRING manual also uses `8` (full-grown, age uncertain) and `X` (absent P10) (*unverified* in the 2002 workbook).
- RSEA adds secondaries, tertials, tail (or `9` = moulting, not scored) and body moult (three digits 0–3 for head, upperparts, underparts).
- Store as text: Excel drops leading zeros (`'0000000000`).

### Brood patch

SAFRING: a `Brood` column with no code list in the workbook (*unverified*). RSEA: `0` none, `1` possible, `2` definite.

### Coordinates and precision

| | SAFRING | RSEA |
|---|---|---|
| Format | `2345S 1828E` (degrees + minutes, one space) | same; optional `Latitude`/`Longitude` in decimal degrees |
| Rounding | truncate to the minute ("23°45.596S → 2345S") | latitude rounded *up* north of the equator, truncated south; longitude truncated |
| Precision | 1 arc-minute square (about 1.85 × 1.85 km at the equator) | same |
| Gazetteer | one locality name per minute square | same |

The 2002 example row writes `3338S1825E` with no space, against its own instructions. The portal's recent-records table shows both forms.

### Dates

Single day only. There is no date-precision code and no time zone. SAFRING `Ring_time` is a decimal number (e.g. `6.15`); RSEA has no time column.

### Species numbers

- **SAFRING numbers** started as the "old Roberts" numbers (*Roberts Birds of Southern Africa*, before the 1985 renumbering). Species outside southern Africa got new numbers from SAFRING. The 2002 workbook lists 2,676 rows, numbers 0–99999, with English, Latin and Afrikaans names, and says "DO NOT use the new Roberts numbers".
- **AFRING numbers** extend the same list to all of Africa. The RSEA template's Species sheet has 2,639 rows.
- **Portal list** ([ringing.africa/species](https://www.ringing.africa/species)): columns Ref, Common name, Taxonomic name, Ring size, Ringed, Retrapped, Recovered. Split taxa get new numbers (e.g. Woolly-necked Stork `77` retired → `14836` African, `14837` Asian; Intermediate Egret → `14788`, `14798`, `14799`). The old number is kept and marked `[x]` ("species that have been split"). Some rows are labelled "(pre-split)". There is no version number, no date and no download.
- The same number can name different taxa in different lists. `3036` is *Pycnonotus barbatus* (Common Bulbul) in the RSEA 2016 template, but "Dark-capped (Black-eyed) Bulbul, *Pycnonotus [barbatus] tricolor*" in the 2002 SAFRING workbook and "Dark-capped Bulbul [x], *P. tricolor*" on the portal. So RSEA and SAFRING had already reused the number differently before the portal split it. Ringing DP therefore keeps taxa, not scheme numbers (see the [design]({{ '/design/' | relative_url }})).

## SAFRING data on GBIF

[SAFRING: Historical Bird Ringing Records (2005-2009)](https://www.gbif.org/dataset/b4ae1720-1431-49ee-bfeb-8146fc42b1a3), DOI [10.15468/jclwaz](https://doi.org/10.15468/jclwaz), published by SANBI from its IPT (`ipt.sanbi.org.za`, resource `safring`), CC BY 4.0. The dataset metadata give a temporal coverage of 1948-01-01 to 2009-09-08. Checked through the GBIF API on 2026-12-17:

| Aspect | Value |
|---|---|
| Dataset type | Occurrence core, no extensions, no Event core |
| Records | 2,162,753 |
| `basisOfRecord` | `HumanObservation` (all) |
| `occurrenceID` / `identifier` | `urn:catalog:ADU:SAFRING:<ring>:<record id>` |
| `catalogNumber` | `<ring>-<yyyy-mm-dd>-<n>`, e.g. `669849-2002-09-12-1` |
| `institutionCode` / `collectionCode` | `UCT-ADU` / `SAFRING` |
| Taxon | `scientificName`, `kingdom`, `phylum`, `class` (verbatim `Vertebrata`), `order` (verbatim `Aves`), `family`, `genus`, `specificEpithet`, `taxonRank`. No SAFRING number. |
| Place | `decimalLatitude`/`decimalLongitude` = the minute-square code converted to decimal degrees, i.e. the corner of the square, not its centre (`3403S1825E` → −34.05, 18.4167), `geodeticDatum` WGS84, `locality` = name + minute-square code, `stateProvince`, `country`, `continent`, `locationRemarks` = "Spatial precision: 1 minute". No `coordinateUncertaintyInMeters`. |
| Bird | `sex` (male/female), `lifeStage` (adult 1,430,678; nestling 228,372; juvenile 122,500; immature 120,993; about 260,000 empty), `establishmentMeans` = Wild |
| Other | `recordedBy` = ringer name, `samplingProtocol` = "Ringing methods - various", `informationWithheld` = "Biometric data (mass, wing length, moult etc)", `modified` |
| Missing | `organismID` (the ring), `eventID`, encounter type (new / retrap / recovery), age in years, marks, condition, biometrics |

Observations:

- In every record sampled (n = 300), `eventDate` equals `modified` and differs from the date inside `catalogNumber`, which looks like the ringing date. All `year` values are 2005–2009, although the metadata start in 1948. `eventDate` therefore seems to be the date the record was entered or processed, not the date of capture (*unverified*, but consistent across the sample).
- Retraps and recoveries cannot be told apart from new ringings. A ring's history can only be rebuilt by parsing the ring out of `occurrenceID`.

Other African ringing data on GBIF are small project datasets, not scheme exports. Examples are A Rocha Kenya 2019 (Sampling-event core, `eventID` = session, `occurrenceID` = ring + record) and National Museums of Kenya Arabuko-Sokoke (Sampling-event core). The Budongo, Uganda dataset puts the encounter type in `recordNumber` (`Ring: A88996-retrap`).

## Retraps and recoveries

- **Retrap** (code `2`): the ringer's own or another ringer's ring caught again, any distance. SAFRING formerly separated "recapture" (own ring) and "control" (someone else's ring), but they now share code `2`. Before the electronic schedule, Schedule 2 was used for retraps after 12 months or after a full migration cycle. It repeated the original ringing date and coordinates on the retrap form.
- **Resighting**: SAFRING manual code `4` with the colour combination in an extra column. In the 2002 workbook and RSEA it is code `2` with a note.
- **Recovery** (code `X`): found dead, or reported by the public. The public use the portal's "I found a ring" form. Condition of the body and cause of death are free text.
- **Ring history** is assembled centrally by ring number. The portal shows Ringed / Retrapped / Recovered totals per species.

## Design notes for a scheme-neutral package

| Topic | AFRING practice | Implication |
|---|---|---|
| Encounter type | one code mixing record type (new / retrap / recovery), observation method (resighting) and ring stock (`0`, `L`) | split into: encounter type (first marking / recapture / resighting / recovery), alive-dead status, and a separate ring-stock table |
| Age | plumage classes and age-in-years share one column (SAFRING); RSEA plumage-only | store the original code + scheme, and map to EURING age and to `dwc:lifeStage` separately; never translate digits |
| Condition | mixes treatment, origin and release | map to EURING *Manipulated*; record alive/dead separately |
| Marks | one integer; no action (added / present / removed), no device type for loggers | record each mark as a row (type, colour, code, leg, position, action), as NZ FALCON does |
| Place | minute square, scheme-specific rounding | keep `verbatimCoordinates`, publish the centre of the square with `coordinateUncertaintyInMeters` ≈ 1,300 m (half-diagonal of a 1′ square at the equator), or the corner with ≈ 2,600 m (full diagonal) |
| Species | versioned numbers reused across splits | always carry `scientificName` and the list version; treat the number as a scheme-local code |
| Sessions | none | allow captures without a session; derive sessions from date + locality where needed |
| Time | optional, decimal hours, no time zone | ISO time with offset |
| GBIF | Occurrence core, one row per encounter, ring hidden in IDs | publish with `organismID` = scheme + ring, `eventID` = session, encounter type in `occurrenceRemarks` or an extension, biometrics as MeasurementOrFact |

What is lost when AFRING records are mapped to EURING: the probable-sex codes (`3`, `4` → EURING sex mentioned only), plumage ages 2, 3, 10–19, body-moult and secondary/tertial/tail moult strings, colour-ring combinations, RSEA condition `5`, `10`, and the `0`/`L` ring-stock records.

## Sources

Accessed 2026-12-17.

- AFRING portal home, species list, resources: <https://www.ringing.africa/>, <https://www.ringing.africa/species>, <https://www.ringing.africa/other>
- SAFRING portal and "Becoming a ringer": <https://safring.ringing.africa/>, <https://safring.ringing.africa/howto>
- SAFRING Bird Ringing Manual (de Beer et al. 2001), chapter 9 *Ringing administration*: <https://www.ringing.africa/resources/manuals/ring-manual-09.pdf> (listed at <https://safring.ringing.africa/media/manuals>)
- SAFRING Excel Rings program, Version 1 (21 June 2002), via Birds4Africa ringing resources: <https://birds4africa.org/wp-content/uploads/2022/11/Safring-form-for-data-upload.xls>, <https://birds4africa.org/bird-ringing/ringing-resources/>
- RSEA Electronic Ring Schedule, March 2016 (Introduction and Lookups sheets), from the Ngulia workbooks: <https://github.com/A-Rocha-Kenya/ngulia-dataset>
- FitzPatrick Institute, SAFRING 2025 report: <https://science.uct.ac.za/node/139210>
- Nature Kenya working groups (RSEA): <https://naturekenya.org/?p=384>
- GBIF dataset and API: <https://www.gbif.org/dataset/b4ae1720-1431-49ee-bfeb-8146fc42b1a3>, <https://api.gbif.org/v1/occurrence/search?datasetKey=b4ae1720-1431-49ee-bfeb-8146fc42b1a3>
- Kenyan ringing datasets on GBIF: <https://www.gbif.org/dataset/9cabc8a4-884e-45ff-92c2-84d4c9c7d368>, <https://www.gbif.org/dataset/2d9bd0c1-98d1-476b-bd4d-22b472908eff>, <https://www.gbif.org/dataset/06ac3ea6-8205-4c7e-b840-ebe5c0a14472>
- BirdRing app (not related to AFRING): <https://apps.apple.com/us/app/birdring/id1439768064>
