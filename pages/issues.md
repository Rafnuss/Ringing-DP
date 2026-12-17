---
title: Issues
permalink: /issues/
---

Inconsistencies and possible errors found while building Ringing DP: in the RSEA e-schedule itself, between RSEA, SAFRING and EURING, and in real datasets. Each item says what Ringing DP does about it. Items marked **open** need an answer from RSEA / AFRING.

Sources: RSEA *Electronic Ring Schedule* template (`Introduction` and `Lookups` sheets, version March 2016, as found in the Ngulia 2018–2019 workbooks); the [SAFRING Bird Ringing Manual](https://safring.ringing.africa/media/manuals) (2001); the [AFRING species list](https://www.ringing.africa/species) (checked December 2026); EURING code tables of the exchange code 2020.

## RSEA e-schedule

### Primary moult of nine-primary species
The template says to enter `555554310` "if P1 is reduced or absent". Feathers are scored in descendant order, P1 innermost, and the reduced primary of nine-primaried passerines is the outermost (P10 in that numbering). Read literally, the instruction would shift every score by one feather. **Open**: confirm that the nine digits are P1–P9. Ringing DP accepts 9 or 10 digits; EURING writes `X` for the missing feather and always has 10.

### Encounter code (`Code`)
- `2` lumps a retrap (bird in the hand) and a resighting (colour rings read in the field). SAFRING separates them (`2` and `4`) and EURING separates them through *Catching Method* and *Circumstances*. The RSEA translation gives `recapture`; set `encounter_type` = `resighting` (and `catching_method` = `not_caught`) when the bird was not caught.
- `S` (sick) describes the state of the bird, not the kind of encounter, and overlaps with `Cond`. It has no SAFRING code. **Open**: is `S` still used, and for what?
- `0` (ring issued) and `L` (lost or destroyed ring) record rings, not birds. Ringing DP does not keep them as captures; they belong in a ring-stock table (see [extensions]({{ '/extensions/' | relative_url }})).

### Condition (`Cond`)
The list mixes treatment (`5` kept for experiment, `10` blood sample taken), origin (`7` captive-bred) and release (`8` released away from the capture place). Codes 1–4 are unused. Its EURING counterpart is mostly the *Manipulated* field, not EURING *Condition*, which says whether the bird was alive and healthy or dead.

### Marks (`Mark`)
There is no code for geolocators or GPS loggers. `5` (harness) codes the attachment, not the device. Databases invent their own code (the A Rocha Kenya database uses `11` for a geolocator). Ringing DP has `marks` values for each device type (`geolocator`, `gps`, `radio`, `pit_tag`) and `tag_id` to link to a [GeoLocator DP](https://geopressure.org/GeoLocator-DP/) tag. SAFRING has an extra `10` ("Canadian": a colour ring with an inscription).

### Brood patch (`Brood`)
RSEA has three levels (0–2); EURING has six plus `P`. Real data contain codes `3` and `4` from an older, finer scale, probably the BTO 0–5 scale or a cloacal-protuberance score. These cannot be mapped back with confidence.

### Country codes
Lower-case two-letter codes, mostly ISO 3166-1, except Burundi `bu` (ISO `BI`). The list also says "Southern Sudan". Ringing DP uses upper-case ISO codes.

### Locality length
The 25-character limit is often exceeded in practice (about half the localities of one database). Ringing DP does not enforce it.

### Template versions
The March 2016 template documents 34 columns. Workbooks made from it also have a `Fat` column (Ngulia, 2019) that the instructions do not mention. Their `Scheme` column holds values such as `FOREIGN_SVS`, while the instructions say it "should always read 'RSEA'". The current template is `Ring eSchedule template RSEA_Ver_23.01.xls`. **Open**: publish the column list and code lists of each template version.

## Ages

### Same digits, different meanings
RSEA, SAFRING and EURING all use small integers for age, but with different meanings. Only `1` (pullus) agrees across all three. See the [crosswalk]({{ '/crosswalk/#ages' | relative_url }}). SAFRING `5`–`9` are age-in-years classes and do not exist in RSEA. RSEA `10`–`19` do not exist in SAFRING.

### Ages written in the wrong system
At Ngulia (Tsavo West), the 1991–2016 workbooks use EURING ages. The 2017–2023 workbooks were entered on the RSEA/AFRING template, but codes `2`–`4` kept their EURING meaning: no RSEA-only code (`10`–`19`) occurs, and birds coded `2` are Palaearctic warblers that cannot be juveniles under parental care. RSEA `0` (unageable) replaced EURING `2` only from 2020 ([ngulia-dataset, age codes](https://github.com/A-Rocha-Kenya/ngulia-dataset)). Nothing in the file shows which system a column follows. Ringing DP records the system in `code_system` and translates EURING ages to `calendar_year`, RSEA ages to `life_stage`, so the two cannot be confused.

### Age 0 and "looks like an adult"
RSEA asks for `0` when a bird "looks like" a full adult but could be a first-year that has completed its moult. Some ringers write `4` instead, which RSEA reserves for a certain adult. A full-adult `4` is not the same as EURING `4` (after first calendar year).

## SAFRING and EURING

- **Colour-ring notation**: RSEA writes `left top→bottom # right top→bottom`, with `*` for the knee and `x` for an empty position. SAFRING separates the legs with a comma and the rings with `/`. EURING does not code combinations.
- **Fat**: RSEA has no fat column. SAFRING describes the Kaiser 0–8 scale but does not collect it. EURING names three methods (BWG, ESF, Operation Baltic) but not Kaiser by name. **Open**: which EURING fat method code corresponds to Kaiser (1993)? Ringing DP has a separate `fat_scale` value `kaiser_1993`.
- **Tarsus**: SAFRING recommends the ESF method (foot bent at 90°), which is not one of the four RSEA methods.
- **SAFRING data on GBIF**: the [SAFRING historical ringing records](https://www.gbif.org/dataset/b4ae1720-1431-49ee-bfeb-8146fc42b1a3) (2005–2009) contain several errors:
  - verbatim `class` is "Vertebrata" and `order` is "Aves";
  - `lifeStage` has "juvinile";
  - `stateProvince` holds the country outside South Africa;
  - about 260,000 records have no life stage, probably the unmapped ages 0 and 5–9.
  - in a sample of 300 records, `eventDate` equals `modified` and differs from the date inside `catalogNumber` (`<ring>-<yyyy-mm-dd>-n`). `eventDate` is probably the data-entry date, not the ringing date (**unverified**);
  - coordinates are the corner of the minute square, not its centre, and no uncertainty is given;
  - there is no `organismID` and no encounter type, so ringing and recovery records of one bird cannot be linked.
- **SAFRING versions disagree**: the 2001 manual has `Code 4` (resighting). The 2002 SAFRING Excel template drops it, adds `0` (ring issued) and `S` (sick), and its own example row breaks its coordinate format.

## Other schemes

Details and sources are on each [scheme page]({{ '/schemes/' | relative_url }}).

- **EURING**: the 2000+ manual contradicts itself on the type of *Alula* and *Old Greater Coverts*; its example record has 61 fields instead of 60; coordinate accuracy `0` and date accuracy `9` are worded differently in 2000+ and 2020; the downloadable code tables have encoding errors and no versioned release. EURING has no dataset on GBIF; the national scheme datasets there each pack EURING codes into `dynamicProperties` differently.
- **North America**: fat is 0–7 in MAPS but 1–6 in the Bandit guide; the 2025 data release gives two different species-list sizes; how-aged `RC` lets banding history set a recapture's age, which MAPS and EURING forbid; sex codes 6 and 7 put the sexing method into the sex; MAPS export dates are MM/DD in the US and DD/MM in Canada; the GBIF dataset is titled 1960–2010 but holds later records and is aggregated to species × state × year.
- **ABBBS**: the only ABBBS data on GBIF are the Antarctic records; the metadata say the band number is in "Collector Number", which the archive does not contain, and `lifeStage` is empty. The full age, method and status code lists are only in the printed manual.

## Seen in real data

Converting the A Rocha Kenya ringing database (about 21,500 captures, 1995–2026) to Ringing DP shows which checks a data-entry system needs:

- codes outside the lists (capture type, mark, brood patch, pectoral muscle);
- a time of `00:00` used for "not recorded";
- `0` used for "not recorded" in altitude, net counts and wear;
- moult strings with notes, letters or the wrong length;
- body moult written as a single `0` instead of `000`;
- latitude written as `03.19` (degrees and minutes) with a positive sign;
- a minute-square with 81 minutes;
- coordinates off by six degrees of longitude;
- locality names that contain private addresses;
- the same ring recorded as "new" twice, or under two species;
- retraps dated before the ring was put on.

The converter fixes none of these silently: each change is written to a log next to the package.
