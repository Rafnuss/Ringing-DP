---
title: North America (BBL / BBO)
permalink: /schemes/north-america/
---

Reference notes on the **North American Bird Banding Program** (NABBP), run by the USGS Bird Banding Laboratory (BBL) and the Canadian Bird Banding Office (BBO), and on the **MAPS** protocol of The Institute for Bird Populations (IBP), the main constant-effort mist-netting standard in North America. This page lists facts (fields, formats, codes) and the design points that matter for a scheme-neutral Ringing DP. It does not replace the manuals: for definitions and coding rules, see the [sources](#sources).

* Contents
{:toc}

## North America (BBL) in Ringing DP {#scheme-bbl}

<div class="scheme-overview" data-scheme="bbl"><p class="small text-muted">This overview needs JavaScript.</p></div>


{:.alert .alert-info}
Checked 17 December 2026. Most `usgs.gov` pages and the ScienceBase / `data.usgs.gov` catalogue refused automated access, but the BBL code pages on `pwrc.usgs.gov`, the FGDC metadata of the 2025 data release and the USGS PDFs on the USGS file server could be read. The column list of the current **Bander Portal upload template** (an Excel file behind the Bander Portal login) could not be read; the field table below is built from the Bandit documentation, the MAPS export format that feeds the template, and the public data release. Anything that could not be checked against a BBL, BBO or IBP document is marked **unverified**.

## 1. Overview

**Governance.** The United States and Canada have shared a banding agreement since 1923; the current Memorandum of Understanding came into force on 13 January 2012. In the US the program is run by the **Bird Banding Laboratory** (USGS Eastern Ecological Science Center, Patuxent, Laurel MD); in Canada by the **Bird Banding Office** of the Canadian Wildlife Service (Environment and Climate Change Canada, Ottawa). Both offices issue permits and bands, set marking standards and process encounter reports. Banding data of both countries sit in **one database housed by the USGS**. Mexico is not a party to the shared database; reports from Mexico reach the BBL (there is a Mexico toll-free reporting line, report method `64`). How Mexican banding is permitted and stored is **unverified**.

**Legal basis.** Banding needs a federal permit (US: Migratory Bird Treaty Act; Canada: Migratory Birds Convention Act, scientific permit under the Migratory Birds Regulations 2022). Master permit holders can hold sub-permittees. Gallinaceous birds (grouse, quail, turkey…) are outside federal jurisdiction and get no federal bands.

**Scale.** About 1.2 million birds banded per year in the US and Canada together (about 340,000 in Canada). The 2025 data release holds over 85 million banding, encounter and recapture records of over 1,000 species, from 1960 on.

**Submission tools.**

| Tool | Period | Notes |
|---|---|---|
| Paper banding schedules | until the 2000s | coding forms; the BBL "schedule" is still the unit of a submission |
| Band Manager, then **Bandit** (desktop, Windows/Mac) | Bandit 2.0 in 2008 (start dates **unverified**) – 31 Jan 2025 | Bandit 2.0 (2008), 4.0, 5.0 (Mac); exported `.tab` files sent by e-mail or FTP; support ended **1 February 2025** |
| **Bander Portal** (web, `pwrc.usgs.gov/bbl/Bander_portal`) | data submission since about January 2023 | the only route now. Excel upload templates (banding and recapture, each with and without auxiliary markers), permit and band inventory, delinquent data, data requests, valid-code tables. Also open to the public (encounter history, data requests) |
| `reportband.gov` / 1-800-327-BAND | since 1995 (phone), 1999 (web) | public encounter reporting; bands are inscribed with `www.reportband.gov` |
| MAPSNet (IBP) | MAPS stations | verifies MAPS data and exports a file that "easily imports" into the Bander Portal templates, converting MAPS codes to BBL codes |

**Public data.**
- **ScienceBase data release**, one per year since about 2020: *North American Bird Banding Program Dataset 1960–2025, retrieved 2025-07-11* (Nakash, Malorodova, Howes & Celis-Murillo 2025, [doi:10.5066/P1KPZGAR](https://doi.org/10.5066/P1KPZGAR)); earlier versions e.g. 1960–2024 ([doi:10.5066/P133N5HT](https://doi.org/10.5066/P133N5HT)). CSV files plus 16 lookup tables and two shapefiles of 10-minute and 1-degree blocks. Licence **CC0 1.0**. Each version is a snapshot; records are curated daily, so versions differ.
- Band and permit numbers in the release are **obfuscated aliases** (`B` + 11 digits, `P` + 7 digits).
- Locations of **sensitive species** (diurnal raptors, US threatened and endangered species, Canadian SARA species) are generalized to a 10-minute block; **gamebirds** (waterfowl, cranes, rails, woodcock, doves, crows, ravens) to a 1-degree block (bandings) or coarser (country, state). Other species keep the reported precision.
- Larger or unfiltered extracts: data request via the Bander Portal (US) or the BBO request form (Canada); free of charge.
- **GBIF.** Only one BBL dataset was found on GBIF: *USGS PWRC – Bird Banding Lab – US State Centroid – 1960–2010* (dataset `721a99a4-71f4-4466-b346-83c367889238`, published through `ipt.gbif.us`, CC0). It is an occurrence dataset of about 14.1 million records reduced to **species × state centroid × year**: no band number, no date below the year, no age or sex, no encounters. Despite the title, it holds records after 2010 (a 2013 record was seen in December 2026). No MAPS dataset was found on GBIF; MAPS data are shared through IBP's [MAPS Data Exploration Tool](https://ibp-maps-data-exploration-tool.org/app/maps) under the MAPS data-use policy (contributors asked when they provide ≥ 20 % of a request).

## 2. Record model

**Three record sources, two event types.** The NABBP database keeps one record per event. The public release has `EVENT_TYPE` `B` (banding) or `E` (encounter), and `RECORD_SOURCE` `B` (banding), `E` (encounter) or `R` (recapture):

| Term | BBL meaning |
|---|---|
| **Banding** | first marking of a bird with a federal band (or, with permission, with auxiliary markers only). Event date = date of **release** |
| **Encounter** | any report of a banded or auxiliary-marked bird by **anyone**: found dead, shot, caught, read in the field, photographed |
| **Recapture** | a banded bird **recaptured during banding operations** by a bander (how obtained `66`) |

All records of one bird are linked by the **band number**. `ORIGINAL_BAND` is the band put on at first banding; `BAND` is the band on the bird at the time of the record; `OTHER_BANDS` lists every other federal band the bird has carried (replacements, additional bands). `BAND_STATUS` tells whether a band is the original, a replacement, an additional band etc.

**Recaptures are only partly kept.** The BBL holds recaptures submitted by banders, but **only recaptures that change the bird's status are mandatory** (a marker added or removed, blood sample taken…); all others are optional (BBL auxiliary-marker guide, v2.2, March 2025). Banders are asked to submit more of them (e.g. for longevity records). Same-place, same-season repeats are therefore under-represented in the BBL database. How obtained once separated recaptures in the same 10-minute block (`99`) from those in another block (`89`); both were replaced by `66`.

**One schedule per bander.** Banding data are submitted per permit (master permit plus sub-bander ID) and are accounted for **per band**: the BBL issues band strings, and every band must end as used, lost or destroyed. Lost and destroyed bands are records too.

**Sessions and effort.** The BBL model has **no session, station or effort** concept: a banding record carries its own date, location (a Bander Portal location ID resolved to coordinates and precision) and permit. Capture time is optional (needed to tell two recaptures on the same day apart). Effort is held only by programs such as MAPS:

**MAPS model.** A MAPS **location** (4-character code) holds one or more **stations** (4-character code, plus a 5-digit number assigned by IBP), each with about ten numbered **net sites** (2-digit codes). Stations run once per ten-day **period** (periods 1–12, 1 May – 28 August; season dates shift by latitude and elevation), at least 5 consecutive years. IBP keeps five linked files per location and year:

| File | One row per | Content |
|---|---|---|
| Banding | capture (new, recapture, unbanded, lost/destroyed band) | §3.3 |
| Effort ("Summary of Mist-Netting Effort") | station × date × group of nets with the same open/close times | intended period, sub-period (A–J), date, net numbers, open time, close time, net-hours (12 m net × 1 h = 1 net-hour; 9 m = 0.75, 6 m = 0.5) |
| Breeding status | station × species | period and year breeding-status codes |
| Habitat structure assessment | station × habitat type, first year and every 5 years | vegetation cover, heights, snags, management history; station map with net positions |
| Station registration | station | name, codes, coordinates (decimal degrees, ≥ 5 decimals) of the station centre, datum, coordinate source, average altitude, habitat description, nets |

In MAPS **every capture of a banded bird is a recapture** (code `R`): returns, repeats (even on the same day) and foreign recaptures, all with full data. Captured-but-unbanded birds (escapes after touching, species not bandable, mortalities) are recorded too, because they count for capture rates. Non-MAPS records on MAPS sheets are flagged `NM`. **Capture time** is the start time of the **net run** to the nearest 10 minutes, not the handling time, so that captures can be tied to effort.

## 3. Fields

### 3.1 Public data release (ScienceBase, 2025 version)

| Field | Format | Meaning |
|---|---|---|
| `RECORD_ID` | integer (may be negative) | record identifier in the NABBP database |
| `EVENT_TYPE` | `B`, `E` | banding or encounter (encounters include recaptures) |
| `BAND` | `B` + 11 digits | **alias** of the band on the bird at the time of the record |
| `ORIGINAL_BAND` | `B` + 11 digits | alias of the band put on at first banding |
| `OTHER_BANDS` | list of aliases | other federal bands the bird carried |
| `EVENT_DATE` | text `MM/DD/YYYY` | banding: date of release; encounter: date of capture or observation. May hold **inexact date codes** (§4.13) |
| `EVENT_DAY`, `EVENT_MONTH` | text `01`–`99` | may be inexact codes |
| `EVENT_YEAR` | `YYYY` | 1960–2025 |
| `SPECIES_ID` | 4 digits | BBL species number (§4.1) |
| `SPECIES_NAME` | text | common name; for encounters, verbatim as reported (may be "unknown") |
| `ISO_COUNTRY` | ISO 3166-1 alpha-2 | country |
| `ISO_SUBDIVISION` | ISO 3166-2 (`US-MD`, `CA-ON`) | US and Canada only |
| `LAT_DD`, `LON_DD` | decimal degrees | centre of the block or area when not exact |
| `COORD_PREC` | integer | coordinate precision code (§4.12) |
| `AGE_CODE` | `0`–`8` | §4.2 (banding records) |
| `SEX_CODE` | `0`–`7` | §4.4 (banding records) |
| `BIRD_STATUS` | 1 character (`-`, `2`–`9`) | §4.6 (banding records) |
| `EXTRA_INFO` | 2 characters (`--`, `00`–`99`) | §4.6 (banding records) |
| `HOW_OBTAINED` | 2 digits | §4.9 (encounters and recaptures) |
| `WHO_OBTAINED` | `20`–`29` | §4.11 |
| `REPORTING_METHOD` | 2 digits | §4.11 |
| `PRESENT_CONDITION` | `00`–`14` | §4.10 |
| `MIN_AGE_AT_ENC` | decimal years | minimum age at encounter, from age at banding and the dates; `12.25` = 12 years 3 months |
| `PERMIT` | `P` + 7 digits | **alias** of the banding permit |
| `BAND_STATUS` | `0`–`8`, `F`, `X` | §4.8 |
| `BAND_TYPE` | 2 characters | §4.7 |
| `RECORD_SOURCE` | `B`, `E`, `R` | banding, encounter or recapture record |

Not in the public release: how aged, how sexed, auxiliary marker details, reward band, remarks, biometrics, capture time, bander. The older BBL data-request format (manual page `summary.php`) also had `B_REGION`, `B_FLYWAY_CODE`, `B_LAT_10_MIN_BLK` / `B_LON_10_MIN_BLK`, `B_DIRECTION_CODE`, `B_HOW_AGED_CODE`, `B_HOW_SEXED_CODE`, `B_AUX_MARKER` (coded), `B_MARKER_LONG_DESC`, `B_REWARD_BAND_NUM`, `B_REMARKS`, `B_COMMENTS`, `B_BAND_SIZE_CODE` and `WAS STATUS CHANGED` (`Y`/`N`, any later change of status).

The guidance in the release metadata: records with inexact dates, and encounters with how obtained `50`, `56`, `70` or `98`, should not be used for age, longevity or survival analyses.

### 3.2 Banding and recapture submission (Bandit / Bander Portal)

The Bander Portal templates are Excel files with locked grey columns (codes filled from a description picked in the next column) and lookup tables; the column headers were designed to match Bandit field names. The template used in 2023–2024 was `Banding_Data_Upload_Template_NO_MARKERS_07202023.xlsx` (columns A–BF, i.e. 58 columns) and `Recaps_Data_Upload_Template_NO_MARKERS_07202023.xlsx` (A–BH, 60 columns). **The exact column names of the current template are unverified.** The table lists the Bandit band-record fields (Bandit Bander Reference Guide 2.01, 2008), which the template follows.

| Field | Format | Req. | Meaning |
|---|---|---|---|
| Band Number | prefix (4 digits, leading zeros) + suffix (5 digits); shown `PPPP-SSSSS` | yes | federal band; 9 digits in total (MAPS: "always nine characters") |
| Disposition | code | yes | record type: new banding, recapture `R`, foreign recapture `F`, replaced band `5`, additional band `6`, double-banded `D` (first band) / `S` (second band), destroyed band `4` (never on a released bird), lost band `8`, lost record `9` (the band is on a bird), new banding is `1` (codes gathered from several BBL guides; no single official list was found) |
| Species | 4-letter alpha or 4-digit number | yes | §4.1 |
| Age | alpha or numeric | yes | §4.2 |
| How Aged | 2-letter code | no¹ | §4.3 |
| Sex | alpha or numeric | yes | §4.4 |
| How Sexed | 2-letter code | no¹ | §4.5 |
| Banding Date | date | yes | date of release |
| Bird Status | 3 digits | yes | status (1 digit) + extra info (2 digits), §4.6 |
| Location | location ID | yes | a banding location registered on the permit (coordinates, precision, country/state) |
| Aux Marker fields | type, colour, code, code colour, position, leg (above/below joint) | if status says so | §4.7; "at capture" and "at release" sets on recapture records |
| Remarks | text (first 100 characters submitted) | depends on status | required for status 2xx, 4xx, 5xx, 7xx, 8xx, `85` and bypassed errors |
| Bander ID | text | – | sub-bander who handled the bird |
| Replaced Band Number | band number | for `5`, `6`, `D`, `S` | the other band of the bird |
| Reward Band Number | 5–6 digits | – | reward band studies |
| Band Size | code | – | §4.7 |
| Capture Time | time | for multiple same-day recaptures | time of capture |
| How Obtained, Present Condition | codes | recaptures | §4.9, §4.10; recaptures released alive: present condition `07` |
| Wing Chord, Bird Weight, Weight Time, Tail Length, Tarsus Length, Culmen Length, Bill Length/Width/Height | mm, g, time | – | optional measurements; wing and weight checked against species ranges (Pyle) |
| Fat Score, Skull, Cloacal Protuberance, Brood Patch, Body Molt, Eye Color, Ectoparasites, Tests Performed | codes | – | optional condition data (scales not defined in the Bandit guide; fat "1–6" there, see §6) |
| How Captured, Net Nest Cavity Designator / Number | text | – | capture method and net or nest identifier |
| User Field 1–5 | text, 30 characters | – | bander-defined fields (e.g. molt details, muscle score); not for status or marker information |

¹ Not required, but must be valid and consistent if filled. Bandit transmitted 12 fields to the BBL: Band Number, Disposition, Species, Age, How Aged, Sex, How Sexed, Banding Date, Bird Status, Location, Aux Marker Combined, Remarks. The other fields stayed with the bander. Whether the Bander Portal now stores all template columns (measurements, user fields) is **unverified**; they are not in the public release.

**Encounter reports** (`reportband.gov`, phone, e-mail) record band number or marker, species as reported, date (or an inexact date code), place (coded to coordinates and a precision code by BBL staff), how obtained, present condition, who reported and report method, plus the reporter's contact details (not released).

### 3.3 MAPS banding file (MAPS Manual 2026, Table 4)

| # | Field | Type, width | Meaning |
|---|---|---|---|
| 1 | `LOC` | C4 | location code |
| 2 | `BI` | C2 | bander's initials |
| 3 | `BS` | C2 | band size (`U` for unbanded sheet, `R` for recapture sheet) |
| 4 | `PG` | C3 | data sheet page |
| 5 | `C` | C1 | capture code (§4.15) |
| 6 | `BAND` | C9 | band number (9 characters, prefix padded with `0`) |
| 7 | `SPEC` | C4 | IBP 4-letter alpha code (Pyle & DeSante list; converted to BBL code on export where they differ) |
| 8 | `AGE` | C1 | numeric age (§4.2) |
| 9 | `HA` | C2 | up to two how-aged codes, most important first |
| 10 | `WRP` | C4 | Wolfe-Ryder-Pyle molt-cycle code (§4.16) |
| 11 | `SEX` | C1 | `M`, `F`, `U`, `X` |
| 12 | `HS` | C2 | up to two how-sexed codes |
| 13 | `SK` | C1 | skull pneumatization 0–6, 8 |
| 14 | `CP` | C1 | cloacal protuberance 0–3 |
| 15 | `BP` | C1 | brood patch 0–5 |
| 16 | `F` | C1 | fat 0–7 |
| 17 | `BM` | C1 | body molt 0–4 |
| 18 | `FM` | C1 | flight-feather molt `N`, `A`, `S`, `J` |
| 19 | `FW` | C1 | flight-feather wear 0–5 |
| 20 | `JP` | C1 | juvenile body plumage 0–3 |
| 21 | `WNG` | N3 | wing chord, mm (unflattened) |
| 22 | `WEIGHT` | N5.1 | body mass, g (0.1 g electronic, 0.5 g spring balance) |
| 23 | `STATUS` | C3 | BBL bird status on release; `000` = unbanded or dead |
| 24 | `DATE` | date | `MM/DD/YYYY` (US) or `DD/MM/YYYY` (Canada) |
| 25 | `TIME` | C3 | start of the net run, 24 h, nearest 10 min, final zero omitted (`062` = 06:20) |
| 26 | `STATION` | C4 | station code |
| 27 | `NET` | C4 | net site (2 digits; `?` if unknown) |
| 28 | `DISP` | C1 | disposition of injured or dead bird (§4.17) |
| 29 | `NOTE` | C2 | note number; `NM` non-MAPS record, `QS` species uncertain |
| 30–38 | `PPC`, `SSC`, `AL`, `PPF`, `SSF`, `TT`, `RR`, `BPL`, `NF` | C1 each | feather generations in primary coverts, secondary coverts, alula, primaries, secondaries, tertials, rectrices, body plumage; non-feather parts (§4.18) |
| 39 | `FP` | C1 | feather pull (`O`, `X`, `I`, `C`) |
| 40 | `TAIL` | N3 | tail, mm (optional) |
| 41 | `TARSUS` | N5.1 | tarsus, mm (optional) |
| 42 | `NOTES` | C50 | field note |

When exported for the Bander Portal, MAPSNet converts codes to BBL codes and packs all molt-limit and plumage fields into one user field (`USER1`). Present condition is not filled by MAPSNet and must be set to `07` on recaptures. Live unbanded birds (`000`) are not submitted to the BBL; banding mortalities are.

## 4. Codes

### 4.1 Species
- **BBL species number**: 4 digits, from the AOU 6th edition (1983) numbering, kept and extended by the BBL after the AOU dropped numbers in the 7th edition (1998). A fourth digit distinguishes added taxa: splits (`0552` Common Gull, `0553` Short-billed Gull, AOS 62nd Supplement 2021), subspecies or populations with legal status (`2111` California Ridgway's Rail, `2781` Western Snowy Plover), "unidentified X/Y" categories (`0012` Western/Clark's Grebe) and formerly recognized species kept for lumps (e.g. Dark-eyed Junco forms, Yellow-rumped Warbler forms). Numbers run `0000`–`9996` and include dead bird, hybrid and unidentified designations.
- **Alpha code**: 4 letters (`BCCH` Black-capped Chickadee), required for submission. IBP maintains its own list (Pyle & DeSante, 4- and 6-letter codes, updated to 2025) which differs from the BBL list in a few species.
- **Taxonomy**: AOS (formerly AOU) Check-list of North and Middle American Birds and its supplements (the 2025 release names the AOS check-list and the Clements checklist). Common names English and French; scientific names follow AOS.
- The species table also gives recommended band sizes, a threatened/endangered flag and a gamebird designation (which drives location generalization in the release).
- Count: the 2025 release metadata gives **1,103** categories for `species.csv` in one place and **1,096** species in another.

### 4.2 Age (year class)

| Num. | Alpha | Meaning |
|---|---|---|
| `0` | `U` | unknown; strictly only for birds banded after the breeding season and before 1 January |
| `4` | `L` | local: nestling or young incapable of sustained flight |
| `2` | `HY` | hatching year: capable of sustained flight, hatched in the calendar year of banding |
| `1` | `AHY` | after hatching year: hatched before the calendar year; year unknown |
| `5` | `SY` | second year: hatched in the previous calendar year |
| `6` | `ASY` | after second year |
| `7` | `TY` | third year |
| `8` | `ATY` | after third year |
| `3` | `J` | juvenile, **obsolete** (old records; mostly equivalent to `L`) |

Codes describe the bird at the date of the record, counted in calendar years; a bird that would be coded `U` on 31 December is coded `AHY` from 1 January. MAPS uses the same numeric codes plus `9` = **not attempted** (X), and distinguishes `0` = attempted but indeterminable; MAPS single-letter alphas are `L H A S O T Z U X` (note `A` = AHY and `O` = ASY). MAPSNet accepts numeric codes only. There is no code beyond ATY (4th year and older go to `8` with a note).

### 4.3 How aged (BBL, current)
`AM` auxiliary marker on bird (micro-ageing of marked birds without a federal band) · `BO` behaviour · `BP` brood patch · `BU` bursa of Fabricius · `CA` calendar (AHY between 1 January and fledging time) · `CC` combination of characters · `CL` cloaca / cloacal protuberance · `EG` egg in oviduct · `EY` eye colour · `FB` fault bar · `FF` flight feathers, wear or colour · `IC` inconclusive or conflicting · `LP` molt limit present · `MB` mouth / bill · `MR` actively molting remiges · `NA` not attempted · `NF` recently fledged, incapable of powered flight · `NL` no molt limit · `NN` nestling in nest / downy young · `OT` other · `PC` primary covert shape or wear · `PL` body plumage · `RC` recaptured bird with USGS band (allows ages beyond SY/TY from banding history) · `SK` skull · `TL` tail length · `TS` tail shape or wear.

Discontinued single-character codes (`0`–`3`, `A`–`C`, `F`, `J`, `L`, `M`, `N`, `P`, `S`, `T`, `W`, `X`, `Z`) remain in old records.

MAPS uses its own single-letter codes, up to two per record: `S` skull, `C` cloacal protuberance, `B` brood patch, `J` juvenile plumage, `L` molt limit, `P` plumage, `M` molt, `F` feather wear, `I` mouth/bill, `E` eye colour, `V` age updated after photo review, `O` other. MAPS forbids `W` and `T` for ageing, and forbids ageing recaptures from previous captures.

### 4.4 Sex

| Num. | Alpha | Meaning |
|---|---|---|
| `0` | `U` | unknown |
| `4` | `M` | male |
| `5` | `F` | female |
| `6` | `m` | male, sexed upon recapture |
| `7` | `f` | female, sexed upon recapture |

MAPS: `M`, `F`, `U` (indeterminable), `X` (not attempted); numeric `4`, `5`, `0`, `9`.

### 4.5 How sexed (BBL, current)
`BO` behaviour · `BP` brood patch (females) · `CC` combination · `CL` cloaca · `DN` DNA · `EG` egg in oviduct · `EY` eye colour · `FF` flight feathers · `FS` feather shape · `IC` inconclusive (sex U only) · `LL` laparotomy / laparoscopy · `MB` mouth / bill · `NA` not attempted (sex U only) · `OT` other · `PL` body plumage · `RC` sexed upon recapture · `TL` tail length · `WL` wing length. MAPS: `C B J P I E W T O`.

### 4.6 Bird status (3 digits = status + extra info)
**Status** (first digit): `-` dead bird (banding mortality) · `2` transported to another 10-minute block · `3` normal wild bird, released in the same 10-minute block, held ≤ 24 h · `4` hand-reared, game-farm or hacked · `5` sick, exhausted, injured or deformed, held ≤ 24 h · `6` experimental (obsolete) · `7` rehabilitated and held > 24 h · `8` held > 24 h for experiment or other purposes (incl. falconry) · `9` dog-caught (obsolete). Feather sampling, cloacal swabs and the federal band itself do not change the status.

**Extra info** (two digits): `--` banding mortality · `00` federal band only · `01` colour leg bands · `02` neck collar · `03` reward band · `04` control band · `06` miscellaneous metal band with address · `07` double-banded (two federal bands) · `08` temporary marker (dye, imping, tape) · `09` flight feathers clipped · `10` clipped + marker · `11` laparotomy · `12` laparotomy + marker · `14` mouth swab · `15` + marker · `16` tracheal swab · `17` + marker · `18` blood sample · `19` blood + marker · `20` fostered / cross-fostered · `21` + marker · `25` two or more marker types · `29` misc. band + marker · `30` double-banded + marker · `33` from artificial nest structure · `34` + marker · `39` wing / patagial / head / back tag · `40` oiled · `41` oiled + marker · `51` nasal saddle or disc · `59` web tag · `69` leg flag · `70` spotlighted · `71` + marker · `75` PIT tag · `80` satellite / cell / GPS transmitter · `81` radio transmitter · `85` miscellaneous combination · `87` drugs or tranquilizers · `88` + marker · `89` transmitter (obsolete) · `90` data logger incl. geolocator · `99` none. Examples: `300` normal bird with federal band, `301` colour-banded, `318` blood-sampled, `325` two marker types, `390` geolocator.

The status on a recapture record is the status **at release**.

### 4.7 Bands and auxiliary markers
- **Band size**: `X` (hummingbird), `0A`, `0`, `1C` (discontinued 1999), `1`, `1B`, `1P` (Snowy Plover only), `1A`, `1D`, `2`, `2A`, `3`, `3B`, `3A`, `4`, `4A`, `5`, `5A`, `5R`, `6`, `6M`, `7A`, `7`, `7B`, `7D`, `8`, `8A`, `9`, `9A`, `9C`; `0V`…`9V` no federal band (coded colour marker only; `7V` albatross project); `EX` expandable; `UK` unknown; `N` no band (unbanded mortality); `V` virtual alias for a foreign band. Each size has an inside diameter and height (e.g. size `1`: 2.39 mm × 5.5 mm).
- **Band type** (material \ closure \ inscription, 79 codes): e.g. `00` unknown, `11` aluminium butt-end, `12` aluminium lock-on, `16` aluminium rivet, `21`/`22` monel, `31` titanium, `51`–`59` incoloy or stainless, `60`–`78` bimetallic, `41`/`42` aluminium (web address), `W1`–`W9`, `WP`, `S3` web-address types, `98` banding mortality (no band made), `99` no band manufactured.
- **Auxiliary marker type**: `00` federal band (`00B` anodized, `00C` painted, `00D` taped), `01` colour leg band (`01A` plastic, `01B` anodized, `01C` painted aluminium, `01D` tape over aluminium), `02` neck collar, `03` reward band, `06` misc. metal band with inscription, `08A`–`08I` dye, paint, streamer, imped or glued temporary markers, `39A` wing tag, `39B` back tag, `39C` head tag, `51A` nasal saddle, `51B` nasal disc, `59` web/toe tag, `69` leg flag, `75A`–`75K` PIT tag, `80A`–`80K` satellite/cell/GPS transmitter, `81A`–`81K` radio transmitter, `90A`–`90K` data logger/geolocator, `85` misc. The letter gives the **attachment**: `A` tail mount, `B` wing-loop harness, `C` leg attachment, `D` surgical implant, `E` subcutaneous, `F` neck, `G` other, `H` leg-loop harness, `J` glue, `K` prong and suture.
- **Colour codes**: `1` red … `34` turquoise (single colours), `99` multi-colour, and 3–4-digit two-colour codes (first colour = top: `102` red/yellow, `506` white/black, …). Marker code and code colour are separate fields; position is leg (left/right), above (`LA`) or below (`LB`) the joint, and order top to bottom. A coded data-request string such as `01ARF37 0206` reads: plastic colour band (`01A`), code `RF37`, band colour `02` (yellow), code colour `06` (black).

### 4.8 Band status
`0` original band · `1` replacement band · `2` additional band · `3` inactive file with an encounter · `4` bands found to be multiple when an encounter was loaded · `5` band lost · `6` record lost · `7` double-banded, second band · `8` band destroyed · `9` temporary record · `F` schedule in file (mostly lost or destroyed bands) · `X` banding mortality.

### 4.9 How obtained (current codes)
`00` found dead · `01` shot · `02` starvation · `03` injury · `04` traps or snares (not banding traps) · `10` banding mortality (trap, holding, handling) · `12` cat · `13` struck stationary object · `15` weather · `16` collected or captured for a scientific study (not banding) · `17` drowned · `21` in building or enclosure · `23` oil or tar · `24` fell from nest · `26` fishing gear · `27` train · `28` caught by hand · `29` **marker read or photographed (not the federal band) while bird free** · `30` died in nest · `33` caught or seen at nest · `36` exhaustion · `39` aircraft · `42` farm machinery · `44` control operations · `50` band with skeleton only · `52` **federal band read or photographed while bird free** · `53` captured for scientific purposes (not collected), status changed · `54` wires, towers, ceilometers · `56` "obtained" (no details) · `57` other entanglement · `58` located by electronic sensors · `59` uninjured bird caught by hand · `60` motor vehicle / road · `61` disease · `62` poisoning · `63` wind turbine · `64` predator other than cat · `66` **trapped and released during banding operations (recapture)** · `70` band purchased, traded or received · `71` social media / web / photo · `72` educational activity · `91` illegally taken · `97` miscellaneous · `98` band or number only (incl. metal detecting).

About 40 further codes are discontinued (e.g. `05`, `06`–`09`, `11`, `14`, `18`–`20`, `22`, `25`, `31`, `32`, `34`, `35`, `37`, `38`, `40`, `41`, `43`, `45`–`49`, `51`, `55`, `87`–`89`, `96`, `99`) but stay in historical data; on 1 September 1965 "killed" was replaced by "caught" in many definitions.

### 4.10 Present condition (bird × band)

| Code | Bird | Band |
|---|---|---|
| `00` / `01` / `02` | unknown | unknown / left on / removed |
| `03` / `04` / `05` | dead | unknown / left on / removed |
| `06` / `07` / `08` | alive, released | unknown / left on / removed |
| `09` / `10` / `11` | alive, in captivity | unknown / left on / removed |
| `12` / `13` / `14` | alive, fate unknown | unknown / left on / removed |

In use since 1 September 1965; read together with how obtained.

### 4.11 Who reported and report method
**Who** (since 1972): `20` miscellaneous · `21` finder (or family, hunting party) · `22` state, provincial or federal agency · `23` bird bander · `24` US parts collection survey · `25` US hunter mail questionnaire · `26` Canadian parts collection survey · `27` Canadian hunter questionnaire · `28` special mail questionnaire · `29` special parts collection.
**Report method**: `00` unknown · `01` paper (until 2010) · `02` reported at the initiative of someone else (until 1999) · `06` 1-800 phone (until 2010) · `07` web (`reportband.gov`, since 1999) · `11` postal mail · `12` e-mail · `13` electronic colour-marker report · `14` Bandit / Band Manager / paper schedule · `15` Bander Portal (since 9 January 2023) · `61`–`64` 1-800 line (call centre, USGS BBL, CWS BBO, Mexico) · `65` phone colour-marker report · `72`–`75` CWS BBO e-mail and 1-800 reports (since 2020).

### 4.12 Coordinate precision
`0` exact · `1` 1-minute block (centre) · `10` 10-minute block (centre) · `60` 1-degree block (centre) · `7` county centroid · `11` centroid of town, place or area (or distance and direction from it) · `12` state centroid · `72` country centroid · `33` latitude to 10-minute block, longitude to 1-degree block (historical) · `8` / `18` / `28` / `38` NW / NE / SW / SE of the given point (historical). BBL also writes blocks in a truncated "degrees-minutes" notation, e.g. `390-0760` for the 10-minute block centred at 39.08333, −76.08333. Older records carry `B_REGION` (state or province code), flyway and a direction code (quarter of the earth) instead of signed coordinates.

### 4.13 Inexact dates
Encoded **inside** the month, day and year values:
- Month: `82` summer (21 Jun–21 Sep), `83` spring (20 Mar–20 Jun), `92` winter (21 Dec–19 Mar), `93` fall (22 Sep–20 Dec), `94` hunting season (1 Sep–31 Mar), `99` month and day unknown.
- Day: `41` / `42` / `43` first / second / third ten days of the month, `45` special hunting season, `51`–`81` date of the finder's letter or postmark **plus 50** (no encounter date given), `99` day unknown.
- Year: `0000` banding year unknown, `9999` encounter year unknown.

### 4.14 Older summary-file fields
Banding summary files (all game-bird bandings, non-game since 1955) group bandings with the same attributes in the same **5-day period** (day code `1`–`6`, `0` unknown) with a bird count and a truncated band prefix. Only records from 1960 on are complete; earlier bandings are in the database only if the bird was later encountered.

### 4.15 MAPS capture codes
`N` new band · `R` recapture (return, repeat or foreign; also recoveries) · `U` unbanded (escaped, released unbanded, died before banding) · `C` changed band (two records: old band on the recapture sheet, new band on the banding sheet) · `A` added band (both bands) · `L` lost band · `D` destroyed band.

### 4.16 Wolfe-Ryder-Pyle (WRP) molt-cycle codes
Three characters: **cycle** (`F` first, `S` second, `T` third, `4` fourth, `D` definitive, `U` unknown) + **status** (`C` mid-cycle, not molting; `P` molting; `U` unknown) + **plumage** (`J` juvenile, `F` formative, `A` alternate, `B` basic, `X` auxiliary formative, `U` unknown). Optional prefix: `M-` "at minimum", and `H-` / `A-` with `FCF` to separate HY from SY in species without a prealternate molt.
Common MAPS codes and the calendar age they usually imply during the MAPS season (May–August): `FPJ` → HY · `FCJ` → HY or L · `FPF` → HY · `FCF`: `H-FCF` → HY, `A-FCF` → SY · `M-FCF` → AHY · `FPA`, `FCA` → SY · `M-FCA` → AHY · `SPB` → SY · `M-SPB` → AHY · `DCB`, `DPA`, `DCA`, `DPB` → usually ASY · `SCB`, `TPB` → TY · `TCB` → 4th year · `4PB` → ATY · `UCU` → U. Others: `FCU`, `DCU`, `UPB`, `UPU`, `UUU`.

### 4.17 MAPS condition and data scales
- **Skull** 0 none · 1 trace (1–5 %) · 2 6–33 % · 3 34–66 % · 4 67–94 % · 5 95–99 % · 6 complete · 8 examined, not determinable (alpha `N T L H G A F` from Ralph et al. 1993 must be converted).
- **Cloacal protuberance** 0 none · 1 small · 2 medium · 3 large.
- **Brood patch** 0 none · 1 smooth (defeathered) · 2 vascularized · 3 heavy · 4 wrinkled · 5 refeathering.
- **Fat** 0 none · 1 trace (< 5 % of furcular hollow) · 2 5–33 % · 3 34–66 % · 4 full · 5 bulging · 6 greatly bulging · 7 excessive.
- **Body molt** 0 none · 1 trace · 2 light · 3 medium · 4 heavy.
- **Flight-feather molt** `N` none · `A` adventitious (asymmetric) · `S` symmetric (normal molt) · `J` growth of juvenile flight feathers.
- **Flight-feather wear** (outer four primaries) 0 none … 5 excessive.
- **Juvenile body plumage** 3 full or growing · 2 > half left · 1 < half left · 0 none.
- **Disposition** `B` body injury · `D` death, not predation · `E` eye injury · `F` fouled feathers (oil) · `I` ill · `L` leg injury · `M` malformed · `O` old healed injury · `P` predator-caused death · `R` band removed, released unbanded · `S` stress or shock · `T` tongue injury · `W` wing injury · `X` ectoparasites.
- **Feather pull** `O` outer rectrices (R6 both sides; formerly `P`) · `X` R3 both sides · `I` one inner and one outer · `C` contour feathers only.
- **Status** (BBL codes): `300`, `301`, `318`, `380`, `500`, `700`, plus MAPS `000` (unbanded or dead).

### 4.18 MAPS molt limits and plumage (per feather tract)
Tracts: primary coverts, secondary coverts, alula, primaries, secondaries, tertials, rectrices, body plumage, non-feather parts. Codes: `J` juvenile · `L` molt limit juvenile/formative · `F` formative · `B` basic · `R` retained juvenile + basic (woodpeckers) · `M` mixed basic generations (woodpeckers) · `A` alternate · `N` not juvenile, formative vs basic unknown · `U` unknown. At least one tract must be scored when the bird is aged by `L` or `P`, or aged more precisely than AHY.

## 5. Design notes for a scheme-neutral data package

**Age.** North American year classes are **calendar-year** codes, like EURING, and change on 1 January. The mapping is close but not one-to-one:

| BBL | EURING | Match | Note |
|---|---|---|---|
| `L` (4) | `1` pullus | close | both "unable to fly freely" |
| `HY` (2) | `3` | exact | |
| `AHY` (1) | `4` | exact | |
| `SY` (5) | `5` | exact | |
| `ASY` (6) | `6` | exact | |
| `TY` (7) | `7` | exact | |
| `ATY` (8) | `8` | exact | EURING also has `9`, `A`… for known 4th year and older; BBL has no codes for them and keeps such birds as ATY with a note |
| `U` (0) | `2` (full-grown) or `0` | related | BBL `U` is for a flying bird of unknown age; EURING `0` is "not recorded" |
| `J` (3, obsolete) | `1` or `3` | related | |
| MAPS `9` not attempted | `0` | close | BBL has no "not attempted" age |

Differences in *rules*: EURING age is a statement about plumage only; BBL allows `RC` (age of a recapture from its banding history) and `CA` (age from the calendar), whereas MAPS asks banders not to age recaptures from previous captures. A package should keep the **verbatim scheme code** plus a mapped EURING age and the how-aged method, so the basis of the age stays visible.

**WRP versus calendar age.** WRP codes describe the molt cycle and plumage, not the calendar year. They do not change on 1 January and are valid across hemispheres and breeding seasons; the calendar age is derived from WRP + date + species molt strategy. MAPS records both. WRP is the only standard in this set that encodes molt-cycle ageing; Ringing DP keeps it in its own column, `moult_cycle`, not as a replacement for age.

**Recaptures and effort.** BBL data cannot support constant-effort analyses: recaptures are optional, there is no effort, and the capture time is optional. MAPS shows what a session/effort table needs: station, net (with length and stacking), date, open and close times per group of nets, net-hours, intended period and sub-period, and a capture time that refers to the **net run**, not to handling. A Ringing DP `sessions` table plus a per-net effort table can hold this without loss.

**Record types.** MAPS capture codes and BBL dispositions become `encounter_type` and `ring_action` in `captures` (new → `marking`; recapture; changed or added band → `ring_action` `replaced` or `added`); unbanded birds (`U`) → `encounter_type` `unringed`, with the ring fields empty. Encounters by the public (most *how obtained* codes) go to `reports`. Band replacement needs **two ring numbers per encounter** (`ring_number` and `previous_ring_number`), or an individual identifier linking all rings of a bird (BBL `ORIGINAL_BAND` / `OTHER_BANDS`). Lost and destroyed bands are ring records, not bird records.

**Status and manipulation.** The BBL 3-digit status mixes condition (sick, oiled), origin (hand-reared, rehabilitated), treatment (blood, laparotomy, swabs), transport, capture method (spotlighting, drugs) and markers in one code, and keeps only one value for combinations (`25`, `85`). Unpacking it into separate columns (EURING-like `manipulated`, `moved`, marker list) is lossless in one direction only; keep the verbatim code.

**Markers.** The BBL marker model (type with attachment letter, colour codes incl. two-colour bands, code, code colour, leg, above/below joint, order, at-capture vs at-release) is richer than RSEA or EURING. A `mark_history` table (one row per marker per encounter, with a status "present / added / removed"; see [extensions]({{ '/extensions/' | relative_url }})) would hold it; until then the combination goes in `colour_marks`. Data loggers and geolocators have their own codes (`90A`–`90K`); link them to tracking data (e.g. GeoLocator DP, Movebank) by a tag ID.

**Encounters.** How obtained + present condition + who reported + report method correspond to EURING *Circumstances*, *Condition* and finder data, with `related` matches at best (BBL codes mix cause and method; present condition adds the fate of the band). Keep verbatim codes in scheme-specific columns and map to a small set of scheme-neutral categories (dead / alive released / alive captive / unknown; caught / read in field / found).

**Dates.** BBL dates are `MM/DD/YYYY` text with inexact codes inside the day and month; MAPS writes `MM/DD/YYYY` in the US and `DD/MM/YYYY` in Canada. A package should store ISO 8601 dates and convert inexact codes to ISO intervals (e.g. day `41` → `YYYY-MM-01/YYYY-MM-10`, month `83` → `YYYY-03-20/YYYY-06-20`), which is what Darwin Core `eventDate` accepts. Postmark dates (+50) are not event dates and should go to remarks.

**Coordinates.** Precision is a category (exact, 1-minute, 10-minute, 1-degree block, county, state, country), not a distance. For GBIF, convert to `coordinateUncertaintyInMeters` (half-diagonal of the block at that latitude, or the radius of the administrative unit) and keep the category in `georeferenceRemarks` or a scheme column. Generalization of sensitive species should be done at publication with Darwin Core `dataGeneralizations` and `informationWithheld`, not in the stored data.

**Identifiers and GBIF.** The public release replaces band numbers by aliases; a GBIF export of NABBP data would use them as `organismID` and the record ID in `occurrenceID`. Darwin Core terms: `eventDate`, `decimalLatitude/Longitude`, `coordinateUncertaintyInMeters`, `scientificName` (from the BBL species table; species numbers in `taxonID` only with a namespace), `sex`, `lifeStage` (verbatim BBL age goes in `lifeStage` or a MeasurementOrFact `age class`), `establishmentMeans` or `degreeOfEstablishment` for hand-reared birds, `occurrenceStatus = present`, `basisOfRecord = HumanObservation` (live) or `MaterialSample`/`PreservedSpecimen` only if collected; biometrics, fat, molt, skull, WRP and markers as Extended MeasurementOrFact rows; MAPS stations and net-hours as a sampling-event dataset (`samplingEffort`, `sampleSizeValue`/`sampleSizeUnit = net-hours`, `parentEventID` station → session). The existing BBL GBIF dataset (state × year checklist-like occurrences) shows how much is lost without such a model.

**Taxonomy.** BBL species numbers are not stable taxon identifiers: they encode AOU 1983 numbering with local extensions, include subspecies, hybrids, "unidentified" pairs and lumps. Store the scheme code, the scientific name as used by the scheme, and the checklist version; match to GBIF's backbone by name.

## 6. Problems and inconsistencies

- **Recapture coverage.** BBL recaptures are mandatory only when the status changes; recapture rates computed from BBL data are biased low and differ by bander. MAPS recaptures are complete.
- **Age `U`.** Defined as "only for birds banded after the breeding season and before 1 January", yet used for any bird that cannot be aged; the 2025 age table still lists obsolete `J`.
- **Two age-coding philosophies.** BBL how-aged `RC` lets the banding history set the age of a recapture; MAPS forbids it; EURING forbids it.
- **Fat scale.** MAPS uses 0–7; the Bandit guide (2008) describes the Bandit fat field as "a scale of 1–6". Which scale the Bander Portal expects is **unverified**.
- **Sex codes.** BBL `6`/`7` (sexed upon recapture) put the *method* in the sex code, overlapping with how sexed `RC`.
- **How-aged / how-sexed codes** differ between BBL (2 letters) and MAPS (1 letter, up to two codes); MAPSNet converts, but MAPS `V` (photo review) and the second code have no clear BBL target (**unverified**).
- **Species list size** is given as 1,103 and 1,096 in the same 2025 metadata; IBP and BBL alpha codes differ for a few species.
- **Dates.** Text dates with inexact codes in the month and day; US vs Canadian order in MAPS exports.
- **GBIF dataset title** says 1960–2010 but holds later records.
- **Disposition codes** of Bandit / Bander Portal (record type: new, recapture, foreign, replaced, added, double-banded, lost, destroyed) could not be found as a complete published list.

## Sources {#sources}

All accessed 17 December 2026.

- USGS BBL, NABBP data release: Nakash E., Malorodova M., Howes L., Celis-Murillo A. (2025) *North American Bird Banding Program Dataset 1960–2025 retrieved 2025-07-11*. USGS data release, [doi:10.5066/P1KPZGAR](https://doi.org/10.5066/P1KPZGAR); FGDC metadata: <https://data.usgs.gov/datacatalog/metadata/USGS.68837a85d4be027deba86316.xml>. Earlier release (1960–2024): [doi:10.5066/P133N5HT](https://doi.org/10.5066/P133N5HT).
- USGS BBL, Understanding BBL codes: <https://www.usgs.gov/labs/bird-banding-laboratory/science/understanding-bbl-codes> (not reachable by automated access; the code pages below were used).
- BBL code pages (Bander Portal reference): age and how aged <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/age.php>; sex and how sexed <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/sex.php>; bird status and extra info <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/birdstatus.php>; auxiliary markers and colours <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/auxinfo.php>; band status <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/bandstatus.php>; band type <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/typecode.php>; band sizes <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/sizes.php>; how obtained <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/howobt.php>; species table <https://www.pwrc.usgs.gov/BBL/Bander_Portal/login/speclist.php>.
- BBL manual pages: present condition <https://www.pwrc.usgs.gov/BBL/manual/prescond.php>; who reported <https://www.pwrc.usgs.gov/BBL/manual/WHO.php>; report method <https://www.pwrc.usgs.gov/BBL/manual/WHY.php>; inexact dates <https://www.pwrc.usgs.gov/BBL/manual/datecode.php>; coordinate precision <https://www.pwrc.usgs.gov/BBL/manual/inexact.php>; day codes <https://www.pwrc.usgs.gov/BBL/manual/day.php>; banding data fields <https://www.pwrc.usgs.gov/BBL/manual/summary.php>; recapture quality filters <https://www.pwrc.usgs.gov/BBL/recapture/recapflag.php>.
- USGS BBL, Bander Portal: <https://www.usgs.gov/labs/bird-banding-laboratory/science/bander-portal>; Excel data entry template (Bandit 4.0): <https://www.usgs.gov/labs/bird-banding-laboratory/science/excel-data-entry-template>.
- USGS BBL (2025) *Submitting Your Auxiliary Marker Data to the North American Bird Banding Program*, v2.2, March 2025: <https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/media/files/Guide%20to%20Submitting%20Auxiliary%20Marker%20Data.pdf>.
- USGS BBL, Memo to All Banders 99 (November 2021): <https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/media/files/MTAB99.pdf>; MTAB 110 (December 2024, end of Bandit, user-defined fields): <https://d9-wret.s3.us-west-2.amazonaws.com/assets/palladium/production/s3fs-public/media/files/MTAB110_Final_0.pdf>.
- Laurent K., Malorodova R., Elms M. (2008) *Bandit Bander Reference Guide*, version 2.01: <https://www.reginfo.gov/public/do/DownloadDocument?objectID=11882501>.
- ECCC, Bird banding program overview: <https://www.canada.ca/en/environment-climate-change/services/bird-banding/program-overview-contact-information.html>; North American bird banding program, management: <https://www.canada.ca/en/environment-climate-change/corporate/international-affairs/partnerships-countries-regions/north-america/bird-banding-management.html>; data requests: <https://www.canada.ca/en/environment-climate-change/services/bird-banding/how-to-request-data.html>.
- DeSante D.F., Kaschube D.R., Burton K.M., Velez P., Froehlich D., Albert S. (2026) *MAPS Manual: 2026 Protocol*. The Institute for Bird Populations: <https://www.birdpop.org/docs/misc/MAPSManual26.pdf>.
- IBP, *MAPS Banding Codes 2026* (summary sheet): <https://www.birdpop.org/docs/misc/MAPS-Materials-MAPS-Banding-Codes-Summary-2026.pdf>.
- IBP (Kaschube D.) *Instructions to upload MAPSPROG data into BBL Bander Portal*, revision 11 September 2024: <https://www.birdpop.org/docs/misc/BANDER_PORTAL_instructions_v70.pdf>.
- IBP, MAPS Data Exploration Tool: <https://ibp-maps-data-exploration-tool.org/app/maps>; bird species alpha codes: <https://www.birdpop.org/pages/birdSpeciesCodes.php>.
- North American Banding Council (2001) *The North American Banders' Study Guide*: <https://www.nabanding.net/wp-content/uploads/2012/04/STUDYGUIDE.pdf> (not read for this page).
- GBIF, *USGS PWRC – Bird Banding Lab – US State Centroid – 1960–2010*: <https://www.gbif.org/dataset/721a99a4-71f4-4466-b346-83c367889238>.
