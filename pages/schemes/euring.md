---
title: EURING
permalink: /schemes/euring/
---

Reference notes on the **EURING Exchange Code 2020**, the format European ringing schemes use to exchange encounter records and to submit them to the EURING Data Bank. This page lists facts (fields, lengths, codes) and the design points that matter for a scheme-neutral Ringing DP. It does not replace the manual: for definitions and coding rules, see the [sources](#sources).

## EURING in Ringing DP {#scheme-euring}

<div class="scheme-overview" data-scheme="euring"><p class="small text-muted">This overview needs JavaScript.</p></div>


{:.alert .alert-info}
The official site [euring.org](https://euring.org) was down for server maintenance when this page was written (17 December 2026), so the 2020 manual could not be read directly. Field order, lengths and code lists come from the code tables in the [`euring` Python package](https://github.com/observation/euring) (version 26.4), which follows *EURING Exchange Code 2020 v202 (13 Nov 2024)*. Field definitions and rules come from the *EURING Exchange Code 2000+* manual (v116.1, 28 Nov 2016). 2020 builds on 2000+, and EURING states that 2000+ records stay valid under 2020. Anything that could not be checked against a EURING document is marked **unverified**.

## 1. Overview

**Governance.** EURING, the European Union for Bird Ringing, was founded in 1963. It coordinates the national ringing schemes of Europe and maintains the exchange code. The EURING scheme table has 163 rows, 49 of them flagged as current EURING schemes. A code can appear on more than one row: `NAW` is listed once for the USA and once for Canada. The other rows are extinct schemes or non-European schemes, such as `AAC` Australia (Canberra), `NAW` USA and Canada (Washington, presumably the North American Bird Banding Program), `FPP` South Africa (SAFRING), `GPN` Kenya (Nairobi) and `GHL` Ghana. Non-European schemes get a code so their rings can be named in European records. They do not use the exchange code themselves.

**Versions.**

| Version | Year | Shape | Notes |
|---|---|---|---|
| EURING Code Manual | 1966 | punch card | adapted from a 1963 Dutch punch-card code; numeric place codes; coordinates to 0.1° |
| Code Manual New EURING | 1979 | fixed width | one record held **both** the ringing and the recovery of a bird |
| Exchange code 2000 | 1999–2000 | fixed width, 94 characters | **one record per encounter**; space reserved for biometrics |
| Exchange code 2000+ | 2010 (manual v116.1, 2016; v117, 2018) | pipe-delimited, 60 fields | biometric fields defined; 3 free-text fields for exchanging recoveries between schemes; EDB accepts all ringing records, not only birds with a later encounter |
| Exchange code 2020 | 2020 (manual v2.01; v202 dated 13 Nov 2024 per the `euring` package) | pipe-delimited, 64 fields | adds decimal `Latitude`/`Longitude`, metre-level coordinate accuracy codes, `Current Place Code`, `More Other Marks` |

The *EURING Code Identifier* field (§3, field 30) records the version a record was first coded in, so that converted 1966 records can be recognised.

**Purpose.** The code has two uses:
1. Exchanging recoveries between schemes: the scheme that receives a report of a foreign ring sends the encounter to the ringing scheme in this format. The protocol is in chapter 7 of the 2000+ manual.
2. Submitting data to the **EURING Data Bank (EDB)**.

**EURING Data Bank.** Founded in 1977 and first run by the Netherlands Institute of Ecology. It moved to the British Trust for Ornithology (Thetford, UK) in the mid-2000s; sources give both 2005 and 2006. Its size:
- more than 10 million encounter records according to du Feu et al. (2016);
- about 25.9 million encounter records and 2.9 million biometric records in the March 2023 holdings table (seen in search-engine excerpts only; the PDF could not be opened).

How data get in and out:
- Schemes resubmit their **whole** data set once a year, and the EDB replaces the previous copy.
- Each scheme submits only birds carrying its own rings, including their encounters abroad. This avoids duplicates.
- Analysts apply to the EDB. Each scheme whose data are requested must agree, a modest charge is made, the kind of analysis must be stated, and publications must be sent back to the EDB.
- The EDB is **not open data**. It was used for the CMS Eurasian–African Bird Migration Atlas ([migrationatlas.org](https://migrationatlas.org), 2022), which combines it with Movebank tracking data.

**EURING data on GBIF.** No GBIF dataset is published by EURING or contains the EDB (GBIF API search for "EURING", 17 Dec 2026). Several schemes publish their own data on GBIF, each with its own mapping:

| Dataset | Records | How EURING is mapped |
|---|---|---|
| [Vogeltrekstation (NL) – biometrics of ringed birds](https://www.gbif.org/dataset/6efaa343-80d2-4581-866a-eaa27bf5e352) | 3.85 M | Occurrence core; `organismID` = bird; wing and mass in the MeasurementOrFact extension (`measurementType` `wing.length`, `mass`) |
| [ICNF Portugal – Ringing or Bird Recapture](https://www.gbif.org/dataset/8ea87d00-f94e-4221-8f2f-2e9150132361) | 0.43 M | `organismID` = dot-padded ring number (`L....81395`); the raw EURING 2000+ codes are kept in `dynamicProperties` (JSON); condition and circumstances in `occurrenceRemarks`; ages reduced to juvenile/adult in `lifeStage` |
| [Aranzadi Ringing Scheme (ES)](https://www.gbif.org/dataset/52f2051b-c47e-403a-8e32-04b2f2273c20) | 0.51 M (aggregated) | catching method in `samplingProtocol` (e.g. `[Z] unknown.`); condition, circumstances and a recovery flag in `dynamicProperties` |
| [Historical Ringing Data of Birds with Polish Rings](https://www.gbif.org/dataset/1066dc76-6416-477a-a953-aec2bcd8de6b) | 1.63 M | not inspected |
| [Vogeltrekstation – historical nestling ringing](https://www.gbif.org/dataset/dad6253c-be06-4626-9b95-d48823137ced) | 0.16 M | Occurrence core, EURING 2000+ source |

All five use an **Occurrence core**, `basisOfRecord` = `HumanObservation`, and no Event core. Fields with no Darwin Core term are packed into `dynamicProperties` or `occurrenceRemarks` in a different way in each dataset.

**New formats.** No official EURING plan for a JSON, Darwin Core or database-schema successor to the 2020 code was found. The `euring` Python package offers JSON export, but that is a third-party tool. The 2000+ manual mentions a hoped-for online system for ringing totals. **Unverified** whether EURING has newer plans, because the site was offline.

**Data entry.** Schemes run their own systems and export to EURING; the code is not meant for data entry. Examples: BTO DemOn for Britain and Ireland, and the national online portals of other schemes. They are not described here.

## 2. Record model

- **One record = one encounter of one bird**: the first marking or any later recapture, resighting or recovery (dead or alive). This has been so since the 2000 code. In 1979 one record held the ringing and the recovery together.
- **Individual key** = `Ringing Scheme` + `Identification Number`. The scheme is three letters: two for the country, one for the centre.
  - The number is always the **first** ring the bird received. Re-ringed birds keep it.
  - A bird first marked without a metal ring gets a scheme-assigned pseudo number, recommended as `NMR` + 7 digits. If a metal ring is added later, `Primary Identification Method` becomes `A0` on all its records.
  - The ring number is stored in its padded 10-character form (see [ring number](#ring-number)).
- **Telling a ringing record from a later one.** There is no "encounter type" field. A ringing record is recognised from a combination of fields:
  - `Metal Ring Information` 1–3 (ring added);
  - `Circumstances` 20 (all ringer captures, including retraps);
  - the three derived fields filled with hyphens (`-----|---|-----`). The EDB treats this as the simple way to recognise a ringing record.
- **Reported vs concluded.** Species, sex and age each have two fields: as *mentioned* by the person who handled or reported the bird, and as *concluded* by the scheme. Species concluded must be the same on every record of a bird. Age concluded can be lowered by the scheme when two encounters disagree.
- **Not in the code:**
  - sessions, visits, effort, net lengths and net hours, weather;
  - ringer, finder or observer identity (finder details travel only in the free-text `Remarks` during recovery exchange);
  - site identifiers other than the administrative `Place Code`;
  - colour-ring combinations: `Other Marks Information` says only that a mark is present, added or removed, and the EDB does not store colour-mark details;
  - photos, samples (blood or feathers) as linked entities;
  - secondary, tertial, tail or body moult beyond the single `Moult` letter;
  - feather wear (except the state of the longest primary);
  - ring size or ring series, and ring issue or loss accounting (except species `99999`, ring lost or destroyed);
  - records of non-captured birds without a ring;
  - a unique record identifier: `Reference` is used only during exchange between schemes and is not stored in the EDB.
- **Not stored in the EDB even though they are in the code:** `Place Name`, `Remarks`, `Reference`.

## 3. Fields

Types:
- **A** alphabetic: upper-case letters and some punctuation, never commas;
- **AN** alphanumeric: upper-case letters, digits and the signs `+ - / * .`;
- **I** integer: digits only, often with leading zeros;
- **N** numeric: decimal point allowed;
- **T** text: anything except `|` and control characters.

**Required**: fields 1–33 must always hold a code, even if it means "unknown". From field 34 (Wing Length) on, an empty field means "not recorded".

**Formats**: *2000 cols* is the column range in the fixed-width 2000 record. In 2000+ and 2020 the fields are in the same order, separated by `|` (ASCII 124). *Since*: the first version with the field.

| # | Field | Type, length | 2000 cols | Since | Meaning |
|---|---|---|---|---|---|
| 1 | Ringing Scheme | A 3 | 1–3 | 2000 | scheme that issued the ring; country (2) + centre (1); `..X` = private or extinct scheme of that country |
| 2 | Primary Identification Method | AN 2 | 4–5 | 2000 | mark that identifies the bird for life (`A0` metal ring) |
| 3 | Identification Number (ring) | AN 10 | 6–15 | 2000 | first ring number, dot-padded; `-` for unreadable characters |
| 4 | Verification of the Metal Ring | I 1 | 16 | 2000 | ring seen by the scheme; always `0` on the ringing record |
| 5 | Metal Ring Information | I 1 | 17 | 2000 | ring added, present, changed or removed at this encounter |
| 6 | Other Marks Information | A 2 | 18–19 | 2000 | type of other mark + its state (or `ZZ` none) |
| 7 | Species Mentioned | I 5 | 20–24 | 2000 | species as reported |
| 8 | Species Concluded | I 5 | 25–29 | 2000 | species as concluded by the scheme; the same on all records of a bird |
| 9 | Manipulated | A 1 | 30 | 2000 | handling or treatment of the bird (one code, priority order) |
| 10 | Moved Before Encounter | I 1 | 31 | 2000 | bird or ring moved before the encounter was reported |
| 11 | Catching Method | A 1 | 32 | 2000 | trap or net type; `-` = not caught |
| 12 | Catching Lures | A 1 | 33 | 2000 | lure used; `-` = not caught |
| 13 | Sex Mentioned | A 1 | 34 | 2000 | `U M F` as reported |
| 14 | Sex Concluded | A 1 | 35 | 2000 | as concluded by the scheme |
| 15 | Age Mentioned | AN 1 | 36 | 2000 | calendar-year age class from plumage, as reported |
| 16 | Age Concluded | AN 1 | 37 | 2000 | as concluded by the scheme |
| 17 | Status | A 1 | 38 | 2000 | breeding, roosting, passage, etc.; `-` for pulli |
| 18 | Brood Size | I 2 | 39–40 | 2000 | chicks alive in the nest (+50 if more than one female); `--` not a nestling |
| 19 | Pullus Age | I 2 | 41–42 | 2000 | days; `--` not a pullus, `99` not recorded |
| 20 | Accuracy of Pullus Age | AN 1 | 43 | 2000 | ± days |
| 21 | Date | I 8 | 44–51 | 2000 | `ddmmyyyy`; always a real (best-estimate) date |
| 22 | Accuracy of Date | I 1 | 52 | 2000 | ± class |
| 23 | Time | AN 4 | 53–56 | 2000 | `hhmm` local time; `hh--` hour only; `----` unknown |
| 24 | Place Code | AN 4 | 57–60 | 2000 | country (2) + subdivision (2); `--` subdivision unknown |
| 25 | Geographical Co-ordinates | AN 15 | 61–75 | 2000 | `±DDMMSS±DDDMMSS`, WGS 84; 15 dots when `Latitude`/`Longitude` are used (2020) |
| 26 | Accuracy of Co-ordinates | AN 1 | 76 | 2000 (letters 2020) | radius class |
| 27 | Condition | I 1 | 77 | 2000 | alive or dead, healthy or not, and fate |
| 28 | Circumstances | I 2 | 78–79 | 2000 | how the bird or ring came to be encountered |
| 29 | Circumstances Presumed | I 1 | 80 | 2000 | `0` certain / `1` presumed |
| 30 | EURING Code Identifier | I 1 | 81 | 2000 | code version the record was first coded in |
| 31 | Derived Data – Distance | I ≤5 | 82–86 | 2000 | km from the ringing place; `-----` on the ringing record |
| 32 | Derived Data – Direction | I 3 | 87–89 | 2000 | degrees 000–359 from the ringing place; `---` on the ringing record |
| 33 | Derived Data – Elapsed Time | I ≤5 | 90–94 | 2000 | days since ringing; `-----` on the ringing record |
| 34 | Wing Length | N | – | 2000+ | mm, maximum chord (Svensson 1992); precision 0.5 |
| 35 | Third Primary | N | – | 2000+ | mm, length of the third primary counted from the outside (Berthold & Friedrich 1979); precision 0.5 |
| 36 | State of Wing Point | A 1 | – | 2000+ | state of the longest primary |
| 37 | Mass | N | – | 2000+ | g, precision 0.1 |
| 38 | Moult | A 1 | – | 2000+ | overall moult state |
| 39 | Plumage Code | AN 1 | – | 2000+ | plumage type, or wader summer/winter scale |
| 40 | Hind Claw | N | – | 2000+ | mm, 0.1 |
| 41 | Bill Length | N | – | 2000+ | mm, 0.1; requires Bill Method |
| 42 | Bill Method | A 1 | – | 2000+ | reference point of the bill measurement |
| 43 | Total Head Length | N | – | 2000+ | mm, 0.1 (BTO Ringers' Manual) |
| 44 | Tarsus | N | – | 2000+ | mm, 0.1; requires Tarsus Method |
| 45 | Tarsus Method | A 1 | – | 2000+ | |
| 46 | Tail Length | N | – | 2000+ | mm, 0.1 |
| 47 | Tail Difference | N | – | 2000+ | mm, longest − shortest rectrix, sign ignored |
| 48 | Fat Score | I 1 | – | 2000+ | 0–8; requires Fat Score Method |
| 49 | Fat Score Method | A 1 | – | 2000+ | |
| 50 | Pectoral Muscle Score | I 1 | – | 2000+ | 0–3 |
| 51 | Brood Patch | AN 1 | – | 2000+ | 0–5 or `P` |
| 52 | Primary Score | I ≤2 | – | 2000+ | sum of the 10 primary scores (0–50) |
| 53 | Primary Moult | AN 10 | – | 2000+ | one character per primary, inner to outer |
| 54 | Old Greater Coverts | AN 1 | – | 2000+ | number retained after post-juvenile moult; `A` = 10 |
| 55 | Alula | see [issues](#problems-and-inconsistencies) | – | 2000+ | old/new state of the alula feathers |
| 56 | Carpal Covert | I 1 | – | 2000+ | `0` old / `1` new |
| 57 | Sexing Method | A 1 | – | 2000+ | |
| 58 | Place Name | T | – | 2000+ | free text, widest level first; not stored in the EDB |
| 59 | Remarks | T | – | 2000+ | free text (e.g. colour-ring code, finder details); not stored in the EDB |
| 60 | Reference | T | – | 2000+ | scheme code + the scheme's own record reference; for exchange only; not stored in the EDB |
| 61 | Latitude | N, signed | – | 2020 | decimal degrees, at most 4 decimals (`euring` package rule; **unverified** in the manual) |
| 62 | Longitude | N, signed | – | 2020 | decimal degrees, at most 4 decimals |
| 63 | Current Place Code | AN 4 | – | 2020 | presumably the present-day place code when field 24 holds an old one (**unverified**) |
| 64 | More Other Marks | A | – | 2020 | presumably further mark codes when a bird carries several (**unverified**) |

Example 2000+ record from the manual (fields 1–60):

```
ESA|A0|Z.....6408|1|4|ZZ|12430|12430|N|0|Z|U|U|U|0|0|U|--|--|-|11082006|0|----|ES14|+420500-0044500|0||0|99|0|4|00280|241|00097|63.5||U|10|U|U|||||||||3|E||0|||||||||
```

The manual's own example is malformed:
- it has 61 fields instead of 60;
- an empty field after *Accuracy of Co-ordinates* shifts every value from field 27 on (e.g. `99` lands in *Circumstances Presumed*, `10` in *Moult*);
- in the text around it, the date is quoted as `16042011` instead of `11082006`.

## 4. Codes

### Ring number {#ring-number}
Ten characters. Shorter numbers are padded with dots inserted **left of the rightmost block of digits**:

| Ring | Coded |
|---|---|
| `12345` | `.....12345` |
| `A1234` | `A.....1234` |
| `1A2345` | `1A....2345` |
| `12345X` | `....12345X` |
| `F234Z567` | `F234Z..567` |

Other rules:
- Leading zeros only if they are printed on the ring.
- Unreadable characters are coded `-`.
- The number may not end with a dot.

### Primary identification method
`A0` metal ring · `B0` colour/numbered leg ring · `C0` neck ring · `D0` wing tag · `E0` radio tag · `F0` satellite tag · `G0` transponder · `H0` nasal mark · `K0` GPS logger · `L0` geolocator · `R0` stamped flight feather · `T0` paint or bleach. If a metal ring is present, the code is always `A0`.

### Metal ring information
| Code | Meaning |
|---|---|
| `0` | no metal ring |
| `1` | ring added, position unknown |
| `2` | ring added, on tarsus |
| `3` | ring added, above tarsus |
| `4` | ring already present |
| `5` | ring changed |
| `6` | ring removed, bird released alive |
| `7` | ring added although one was already present |
| `9` | no information (2020 only, per the `euring` package; not in 2000+ v116.1) |

### Verification of the metal ring
`0` not verified · `1` verified by the scheme · `9` unknown.

### Other marks information (two characters)
- **First character, type of mark.** Permanent: `B` leg ring or flag, `C` neck ring, `D` wing tag, `E` radio tag, `F` satellite tag, `G` transponder, `H` nasal mark, `K` GPS logger, `L` geolocator. Temporary: `R` stamped flight feathers, `S` tape on ring, `T` dye or paint.
- **Second character, state of the mark.** `B` added, `C` already present, `D` removed, `E` changed, `-` unknown.
- **Special values.** `MM` more than one mark, `OM` other marks, `OP` other permanent marks, `OT` other temporary marks, `ZZ` no other marks (or none known).

### Species
Five digits:
- the first four digits identify the species, in the sequence of Voous (1977), *List of Recent Holarctic Bird Species*;
- the fifth digit is `0` for the species, `1`–`8` for a subspecies, and `9` for a genus or group (e.g. `12069` *Turdus* sp., `06009` Laridae sp.).

Other values:
- `00000` unknown species;
- `90000`+ hybrids (`24998` hybrid or intermediate, unspecified);
- `99999` ring lost or destroyed;
- `50000`–`64999` bats and sea mammals; `65000`–`69999` reserved for scheme use.

The current list has about 3,600 codes (3,615 rows in the `euring` package). The file it was built from is named `EURING_SpeciesCodes_IOC15_1.csv`, which suggests that names follow IOC 15.1. **Unverified**: whether EURING officially follows IOC; the 2000+ manual says names follow Voous and Vaurie.

The number does **not** encode taxonomy. It is a position in a 1977 sequence:
- when a taxon is split, the number keeps the old concept, with a note (e.g. `10370` *Pycnonotus barbatus* "includes *P. dodsoni*, *P. somaliensis* and *P. tricolor*");
- new species get unused numbers;
- some codes are marked obsolete.

Species codes for birds outside the list are requested by email to the EDB.

### Manipulated (one code; use the first that applies)
`H` hand-reared · `K` fledging provoked · `C` captive > 24 h (date = release) · `F` transported > 10 km **from** the coordinates · `T` transported > 10 km **to** the coordinates · `M` manipulated (injection, biopsy, tag…) · `R` ringing accident · `E` euthanised · `P` poor condition when caught · `N` normal · `U` unknown.

### Moved before the encounter
`0` not moved · `2` moved unintentionally (by man or another agency, e.g. a vehicle or a predator) · `4` moved intentionally by man · `6` moved by water · `9` unknown.

### Catching method
`-` not caught (found, shot, field reading) · `A` trap triggered by the ringer · `B` trap triggered by the bird · `C` cannon or rocket net · `D` dazzling · `F` caught in flight other than by mist net · `G` underwater net · `H` by hand · `L` clap net · `M` mist net · `N` on nest · `O` other · `P` phut net · `R` round-up of flightless birds · `S` bal-chatri or snare · `T` Helgoland trap or duck decoy · `U` Dutch plover net · `V` roosting in a cavity · `W` walk-in trap · `Z` unknown.

### Catching lures
`-` not caught · `U` unknown · `A` food · `B` water · `C` light · `D` live decoy · `E` artificial decoy · `F` playback of the same species · `G` playback of another species · `H` mechanical whistle · `M` more than one lure · `N` no lure. In 2000+, `F` and `G` said "tape recorder".

### Sex and sexing method
- **Sex**: `U` unknown · `M` male · `F` female, given as *mentioned* and *concluded*.
- **Sexing method**: `A` activity or behaviour (incl. song) · `B` brood patch · `C` cloacal protuberance · `D` DNA · `E` internal examination of the cloaca · `L` laparoscopy · `P` absolute plumage difference · `S` size or brightness · `T` post-mortem · `U` unknown.

### Age (calendar years, judged from plumage)

| Code | Meaning |
|---|---|
| `0` | not recorded |
| `1` | pullus |
| `2` | full-grown, age unknown |
| `3` | 1st calendar year |
| `4` | after 1st calendar year |
| `5` | 2nd calendar year |
| `6` | after 2nd calendar year |
| `7` | 3rd calendar year |
| `8` | after 3rd calendar year |
| `9` | 4th calendar year |
| `A` | after 4th calendar year |
| `B`… | 5th, 6th… calendar year (the `euring` package continues to `Z` = 29th) |

How the codes work:
- Odd codes mean the year of hatching is known; even codes mean "at least".
- Every bird moves up by 2 on 1 January.
- The age is a statement about plumage only. Ringers and schemes must not compute an age from the ringing date; the analyst does that.

### Status (full-grown birds)
`-` pullus · `U` unknown · `N` nesting or breeding · `R` roosting assemblage · `K` in colony · `M` moulting assemblage · `T` moulting · `L` local, not breeding · `W` wintering · `P` on passage · `S` at sea.

### Brood size, pullus age
- **Brood size**: `--` not a nestling; `00` unknown; `01`–`49` chicks alive in the nest from one female; `50` + n chicks from more than one female (`51`–`98`); `99` unknown, more than one female.
- **Pullus age**: `--` not a pullus; `00`–`98` days; `99` not recorded.
- **Accuracy of pullus age**: `-` not a pullus; `0`–`9` ± days; `U` unknown.

### Date, time and accuracy
- **Date**: `ddmmyyyy`. Always a best-estimate real date, never hyphens.
- **Accuracy of date**: `0` exact · `1` ±1 day · `2` ±3 days · `3` ±1 week · `4` ±2 weeks · `5` ±6 weeks · `6` ±3 months · `7` ±6 months · `8` some years · `9` see the note below.
- **Time**: local 24-hour clock, `hh--` for the hour only, `----` unknown. There is no time zone and no daylight-saving flag.

Note on accuracy code `9`: in 2000+ it means that the date is a proxy (ring issue date, report date, or a bird long dead). The 2020 table in the `euring` package says "accuracy unknown". **Unverified** which wording the 2020 manual uses.

### Place code
Four characters: two letters for the country, then two characters for the subdivision. `--` means the subdivision is unknown. `00` is either a real subdivision or "no subdivisions defined", so it is ambiguous.

The codes are EURING's own. They are **not** ISO 3166: Kenya is `GP00`, Switzerland `HE`, and Spain `ES` with `ES00` = Álava. Boundaries follow the Times Atlas (1999). Old codes are kept with a "now …" note. The table has 2,072 codes, of which 1,454 are current.

### Coordinates and their accuracy
- **`Geographical Co-ordinates`**: `±DDMMSS±DDDMMSS`, WGS 84 (e.g. `+515706+0054513`). Each scheme keeps its own rounding or truncation convention.
- **`Latitude` / `Longitude`** (2020): signed decimal degrees.
- **Accuracy of co-ordinates**: a radius, with two scales.

| Numeric (all versions) | Letter (2020 only) |
|---|---|
| `0` given coordinates (the 2020 tables add "radius 1 km") | `A` 1 m · `B` 5 m · `C` 10 m · `D` 50 m · `E` 100 m · `F` 500 m |
| `1` 5 km · `2` 10 km · `3` 20 km · `4` 50 km | `G` 1 km · `H` 5 km · `I` 10 km · `J` 50 km |
| `5` 100 km · `6` 500 km · `7` 1000 km · `8` reserved | `K` 100 km · `L` 500 km · `M` 1000 km |
| `9` somewhere in the Place Code area | `Z` somewhere in the Place Code area |

### Condition
| Code | Meaning |
|---|---|
| `0` | unknown |
| `1` | dead, time of death unknown |
| `2` | freshly dead (about a week or less) |
| `3` | dead for more than about a week |
| `4` | sick or injured, released |
| `5` | sick or injured, not released or fate unknown |
| `6` | healthy, taken into captivity |
| `7` | healthy, released |
| `8` | healthy, released **by a ringer** |
| `9` | healthy, fate unknown |

### Circumstances (two digits) and circumstances presumed

The first digit groups the codes:

| First digit | Group |
|---|---|
| 0 | found, unknown cause |
| 1 | shot |
| 2 | taken intentionally by other means, **including all captures by ringers** |
| 3 | pollution |
| 4 | accidental human cause |
| 5 | disease |
| 6 | predation |
| 7 | other natural causes |
| 8 | identified by a mark other than the metal ring |
| 9 | special |

The codes:

`00` Found; `01` Bird found; `02` Ring only found; `03` Leg & ring only found; `06` Found on ship; `07` Attracted to domestic animals; `08` Ringing casualty; `09` Ring caused recovery; `10` Shot; `11` Found shot; `12` Crop protection – shot; `13` Nature conservation – shot; `14` Public safety – shot; `15` Shot for plumage/skin/science; `16` Shot because of ring; `19` Hunted; `20` Intentionally taken (incl. ringer captures and retraps); `21` Caged; `22` Crop protection; `23` Nature conservation; `24` Public safety; `25` Scientific investigation; `26` Taken because of ring; `27` At nestbox/artificial site; `28` Metal ring read in field; `29` Colour mark record; `30` Oil victim; `31` Discarded human materials; `32` Human artefact; `33` Nets to protect crops; `34` Trap set for other species; `35` Electrocuted; `36` Radioactivity; `37` Poisoned: poison identified; `38` Poisoned: poison not identified; `40` Road casualty; `41` Railway casualty; `42` Aircraft casualty; `43` Hit wires; `44` Hit glass; `45` Hit man-made structure; `46` Entered building; `47` Dazzled by lights; `48` Active human enterprise; `49` Artificial water container; `50` Injured; `51` Malformation; `52` Fungal infection; `53` Viral infection; `54` Bacterial infection; `55` Endoparasites; `56` Botulism; `57` Red tide; `58` Sick; `59` Veterinary report available; `60` Taken by animal; `61` Taken by cat; `62` Taken by domestic animal; `63` Taken by wild mammal; `64` Taken by owl or raptor (identified); `65` Taken by predatory bird; `66` Taken by bird; `67` Taken by a conspecific; `68` Taken by reptile, amphibian or fish; `69` Taken by invertebrate; `70` Drowned; `71` Tangled in natural object; `72` In natural hole; `73` Collision with natural object; `74` Cold weather; `75` Hot weather; `76` Poor condition; `77` Iced in; `78` Violent weather; `80` Identified by other means; `81` Identified from leg ring(s); `82` Neck ring(s); `83` Wing tags; `84` Radio tracking; `85` Satellite tracking; `86` Transponder; `87` Nasal tags; `88` Stamped flight feathers; `89` Body painting; `91` Found dead at a wind turbine (added 2012); `99` Unknown.

Codes `04`, `05`, `17`, `18`, `39` and `79` are unused.

**Circumstances presumed**: `0` certain · `1` presumed (e.g. `43` + `1` = found under wires).

### EURING code identifier
`0` 1966 code · `1` 1979, translated from 1966 · `2` 1979 · `3` translated, route uncertain · `4` 2000/2000+ · `5` translated from 2000/2000+ · `6` 2020. Codes `5` and `6` are new in 2020.

### Biometrics and moult
- **Wing length**: maximum chord. There is no field for the method (flattened or natural chord).
- **Third primary**: length of the third primary from the outside, the Berthold "Federlänge" (P8 when primaries are numbered from the inside).
- **State of wing point**: `U` unknown · `A` abraded · `B` broken · `G` growing · `M` missing · `V` very abraded. An empty field means the wing is normal.
- **Bill method**: `C` tip to cere · `F` tip to feathers · `N` tip to nostril · `S` tip to skull.
- **Tarsus method**: `M` maximum (folded foot, BTO) · `S` minimum (Svensson 1992) · `T` tarsus and toe.
- **Fat score method**: `B` BTO Biometrics Working Group (0–8) · `E` ESF (0–8; Bairlein 1995) · `P` Operation Baltic (0–8). The manual gives a conversion table between the three. Kaiser (1993) is cited in the bibliography but has no method code. The ESF 0–8 scale is described as following Kaiser (1993) in the ESF manual (**unverified** here).
- **Pectoral muscle**: `0` sternum sharp, muscle depressed · `1` sternum easy to distinguish · `2` sternum discernible, muscle slightly rounded · `3` muscle fully rounded.
- **Brood patch**: `0` none · `1` starting · `2` well defined · `3` veined and red · `4` wrinkled · `5` feathering over · `P` present, stage not recorded.
- **Moult**: `B` body or covert moult only · `J` wholly juvenile · `M` active flight-feather moult · `P` partial post-juvenile moult · `X` examined, no moult · `U` not examined.
- **Plumage code**:
  - any species: `U` unknown · `A` adult · `B` breeding · `D` downy · `E` eclipse · `F` first winter · `I` immature · `J` juvenile · `W` winter;
  - waders only, summer/winter scale: `1` full winter · `2` trace of summer · `3` ¼ summer · `4` ½ summer · `5` ¾ summer · `6` trace of winter · `7` full summer.
- **Primary moult**: 10 characters from inner to outer primary.
  - Each character: `0` old · `1` missing or in pin · `2` up to ⅓ grown · `3` ⅓–⅔ · `4` more than ⅔ with sheath · `5` new · `V` very old (older generation) · `X` feather absent in the species.
  - Example: `555554321X` (a finch).
  - Primary score = sum of the digits, with `V` and `X` counted as 0.
- **Old greater coverts**: `0`–`9`, `A` = 10. A `9` can mean 9 or 10 retained coverts, depending on the convention used.
- **Alula**: `0` old · `1` new or growing · `U` unknown. In 2000+, three characters, smallest feather first (e.g. `U10`).
- **Carpal covert**: `0` old · `1` new.

### Derived data
- `Distance` (km) and `Direction` (°) from the ringing place, by the loxodrome method (Imboden & Imboden 1972).
- `Elapsed Time`: days since ringing.
- All three are always relative to the **first** (ringing) record, and are computed even if the coordinates or dates are inaccurate.
- On the ringing record they hold hyphens.

## 5. Design notes for a scheme-neutral data package

**What a EURING record describes.** A EURING record mixes things that belong at four levels:

| Level | EURING fields |
|---|---|
| The bird (the same on every record) | scheme + ring (first ring), primary identification method, species concluded, and in practice sex concluded |
| The marks | metal ring information, other marks (state change at this encounter), verification |
| The encounter (event) | date and accuracy, time, place code, coordinates and accuracy, catching method and lure, status, condition, circumstances (+ presumed), moved, manipulated |
| Observations on the bird at this encounter | age and sex (mentioned), brood size, pullus age, biometrics, moult, plumage, brood patch, fat, muscle |
| The record itself (provenance, processing) | species, sex and age *concluded*, verification, EURING code identifier, derived distance, direction and elapsed time, reference, remarks |

**Fields that mix several concepts.**
- *Circumstances* mixes cause of death or finding (shot, cat, wires), the kind of encounter (`20` ringer capture, `28` ring read in the field, `8x` identified by a mark) and the place (`27` nestbox, `06` ship).
- *Condition* combines alive or dead, health, fate (released or captive) and who released the bird (`8` = a ringer).
- *Manipulated* holds one code from a priority list that mixes origin (`H` hand-reared), treatment (`M`), transport (`F`/`T`), the bird's state (`P`), outcome (`R`, `E`) and captivity (`C`). Only one can be recorded.
- *Metal Ring Information* gives both the ring action (added, changed, removed) and the ring position (`2` tarsus, `3` above tarsus).
- *Other Marks Information* gives the type and the action of a single mark. Several marks collapse to `MM`; 2020 adds `More Other Marks`.
- *Age* is a plumage-based calendar-year class, and the code changes on 1 January even if the bird does not change.
- *Status* mixes breeding status, behaviour (roosting, moulting) and location (at sea).
- *Brood size* encodes "more than one female" by adding 50.
- *Ring number* stores a display format (dot padding) inside the identifier.

**What is lost when converting a simpler, session-based model to EURING.**
- Sessions and effort (nets, net hours, opening times), site identifiers and the ringer.
- Colour-ring combinations, tag IDs and logger links: only "mark present" or "mark added" survives, and the details go to `Remarks`, which the EDB does not store.
- Secondary, tertial, tail and body moult, feather wear, ageing criteria.
- Measurements whose method has no EURING code: wing chord other than maximum, tarsus by the ESF method, Kaiser fat (unless taken to be ESF), any other score.
- Exact coordinates finer than 1″ or than 4 decimals; time zone; uncertainty given as a continuous value (it must be binned into a radius class).
- Species concepts that differ from EURING's (e.g. African taxa missing from the list or lumped under one number).
- Ages coded in a plumage system (RSEA, SAFRING): they cannot be turned into calendar-year classes without knowing the date and the moult cycle (see the [crosswalk]({{ '/crosswalk/#ages-why-there-is-no-translation-table' | relative_url }})).

**What is lost when converting EURING to a simpler model.**
- The *mentioned* vs *concluded* pairs, if only one value is kept.
- The meaning of `Circumstances` and `Condition` if they are reduced to "alive" or "dead".
- The date accuracy class: it should become an interval (`dwc:eventDate` as an ISO 8601 range).
- The coordinate accuracy class: it should become `dwc:coordinateUncertaintyInMeters`, using the radius, with `0` = about 1 km in 2020 but undefined in 2000+.
- Ringing vs later encounter, if it was only implied by the derived-data hyphens and not made explicit.

**Dates, times and coordinates.**
- *Date*: always a full date with an accuracy class; never a partial date.
- *Time*: local, no time zone, possibly hour-only (`hh--`).
- *Coordinates*: WGS 84, either DMS (`±DDMMSS±DDDMMSS`) or signed decimal degrees (2020). Rounding conventions differ by scheme. Records converted from 1966 code are only accurate to 0.1°.
- *Place code*: administrative area, EURING's own code list rather than ISO 3166.
- *Distances*: loxodrome, from the first record.

A unified package should:
- store ISO 8601 dates, with intervals for inaccurate dates, and local time with an explicit UTC offset or time zone;
- store decimal WGS 84 coordinates with uncertainty in metres;
- keep EURING place codes only as a secondary field next to ISO 3166-1 and -2 codes.

**For GBIF compatibility.** EURING maps naturally onto:
- **Darwin Core Event** for the encounter (`eventDate`, `eventTime`, location, `samplingProtocol` = catching method);
- **Occurrence**, with `organismID` = scheme + ring (as ICNF already does);
- **MeasurementOrFact / Extended MoF** for the biometrics and scores, with the EURING method in `measurementMethod`;
- **ResourceRelationship** or `organismID` for linking encounters of the same bird.

What has no Darwin Core term:
- mentioned vs concluded values: could be `identificationRemarks` or a second `Identification`;
- *Manipulated*, *Moved* and *Circumstances*: currently packed into `dynamicProperties` by every publisher, each in a different way.

Defining these as controlled vocabularies, with EURING codes as one of their notations, would avoid the inconsistent `dynamicProperties` blobs found on GBIF today.

## Problems and inconsistencies

- **Alula and Old Greater Coverts types.** In the 2000+ manual's field summary, *Alula* is "integer, 1 digit", but the field description says "alphanumeric, three characters" with `U` allowed. *Old Greater Coverts* is "integer" in the summary but "alphanumeric" (it uses `A`) in the description. The `euring` package implements Alula as a 1-digit integer, which would reject a value such as `U10`.
- **Accuracy of co-ordinates `0`.** It is "accurate to the given co-ordinates" in 2000+ and "radius 1 km" in the 2020 tables, while the letter `G` also means 1 km. The numeric and letter scales overlap, and `3` (20 km) has no letter equivalent.
- **Accuracy of date `9`.** The 2000+ wording (the date is a proxy) and the 2020 table wording (accuracy unknown) differ; not verified against the 2020 manual.
- **New codes without a changelog seen here.** Metal Ring Information `9` and EURING Code Identifier `5`–`6` appear in the 2020 tables but not in 2000+. The 2020 update history could not be checked.
- **Example record in the 2000+ manual** is malformed (see [§3](#3-fields)).
- **Code-table files.** The `euring` package maintainers report problems in EURING's downloadable code tables:
  - files in Latin-1, not UTF-8, with `?` replacing some characters;
  - unescaped `|` inside text fields of pipe-delimited files;
  - leading spaces in codes;
  - dates written `DD/MM/YY`;
  - age letters given only as "et seq.".
- **Species numbers** follow a 1977 Holarctic sequence. When taxonomy changes, the meaning of a code changes or the code is annotated, but no taxon concept or version is attached to the number. Ringing DP therefore keeps taxa, not scheme numbers.
- **Place codes** are not ISO 3166 and depend on a 1999 atlas.
- **EDB hosting date**: sources give 2005 and 2006.
- **Availability.** euring.org (manual, code tables, EDB holdings) was offline on 17 Dec 2026. There is no versioned, machine-readable release of the code tables outside the website, such as a DOI or a repository.

## Sources {#sources}

Accessed 17 December 2026 unless noted.

- EURING (2020). *The EURING Exchange Code 2020*. Helsinki. ISBN 978-952-94-4399-4. <https://euring.org/files/documents/E2020ExchangeCodeV201.pdf> (offline when checked).
- EURING (2020). *The EURING Exchange Code 2020. On-line code tables*. Thetford. <https://www.euring.org/data-and-codes/euring-codes> (redirected to <https://maintenance.euring.org/>).
- du Feu, C.R., Clark, J.A., Fiedler, W., Baillie, S.R. & Laesser, J. (2016). *EURING Exchange Code 2000+*, v116.1, 28 Nov 2016. Copy hosted by Aranzadi: <https://www.aranzadi.eus/fileadmin/docs/anillamiento/Euring_Code_2000+.pdf>. Earlier version: <https://euring.org/files/documents/E2000PLUSExchangeCodeV117.pdf> (offline).
- Speek, G. et al. (2001). *The EURING exchange-code 2000*. Copy at <https://www.aranzadi.eus/fileadmin/docs/anillamiento/Euring_Code_2000.pdf>.
- BTO / EURING code tables application (scheme, species, place, circumstances): <https://app.bto.org/euringcodes/>.
- `euring` Python package, version 26.4 (D. Verheul, BSD-3): code tables and field definitions. <https://github.com/observation/euring>; notes on code-table adjustments: <https://euring.readthedocs.io/en/latest/code_table_notes.html>.
- du Feu, C.R., Clark, J.A., Schaub, M., Fiedler, W. & Baillie, S.R. (2016). The EURING Data Bank – a critical tool for continental-scale studies of marked birds. *Ringing & Migration* 31: 1–18. <https://doi.org/10.1080/03078698.2016.1195205>.
- EURING Data Bank pages (rules, data requests, holdings 2023), known from search-engine excerpts only: <https://euring.org/node/539>, <https://euring.org/node/25>, <https://euring.org/files/documents/EDB_data_holdings_202303.pdf>.
- Wikipedia, *European Union for Bird Ringing*: <https://en.wikipedia.org/wiki/European_Union_for_Bird_Ringing>.
- GBIF datasets and API: <https://api.gbif.org/v1/dataset/search?q=EURING>; datasets linked in [§1](#1-overview).
- Eurasian–African Bird Migration Atlas: <https://migrationatlas.org>.
