---
title: Ringing schemes compared
permalink: /schemes/
---

Compare source formats before translating bird-ringing (banding) records. Coverage varies by scheme and some codes have no direct equivalent. This section documents the main schemes' own formats. The table below compares them concept by concept; each scheme has its own page with field lists, code tables, sources and problems found.

| Page | Covers |
|---|---|
| [EURING]({{ '/schemes/euring/' | relative_url }}) | EURING Exchange Code 2020 (and 2000+), the EURING Data Bank |
| [AFRING (SAFRING and RSEA)]({{ '/schemes/afring/' | relative_url }}) | the ringing.africa platform, SAFRING manual and templates, RSEA e-schedule |
| [North America]({{ '/schemes/north-america/' | relative_url }}) | USGS Bird Banding Laboratory, Canadian Bird Banding Office, IBP MAPS |
| [Australia (ABBBS)]({{ '/schemes/abbbs/' | relative_url }}) | Australian Bird and Bat Banding Scheme |
| [Other schemes]({{ '/schemes/other/' | relative_url }}) | New Zealand (FALCON), Japan, Brazil, India, China |
| [GBIF and Darwin Core]({{ '/schemes/gbif/' | relative_url }}) | Darwin Core Archive, the Darwin Core Data Package (DwC-DP), ringing datasets on GBIF today |

The [ringing scheme vocabulary]({{ '/vocabularies/#ringing_scheme' | relative_url }}) lists the issuers accepted by the current schemas. The [crosswalk]({{ '/crosswalk/#ring-issuer-codes' | relative_url }}) maps EURING issuer codes to these values. Scheme comparisons also cover formats and issuers that are candidates for future versions.

## Concept by concept

| Concept | EURING 2020 | AFRING (SAFRING / RSEA) | North America (BBL / MAPS) | Australia (ABBBS) | New Zealand (FALCON) |
|---|---|---|---|---|---|
| **One record is** | one encounter (ringing or later) | one encounter | BBL: one banding or encounter; MAPS: one capture | one banding or encounter | one band event |
| **Sessions and effort** | none | none (RSEA: per-sheet header) | BBL none; MAPS station, nets, net-hours per net run | registered site, project | none |
| **Encounter type** | implied (ring added, *Circumstances*) | `Code`: 1 new, 2 retrap, 3 found by the public, X recovery, 4 resighting (SAFRING 2001 only), 0 issued, D destroyed, L lost, S sick | BBL banding vs encounter; MAPS N, R, U, C, A, L, D | `Retrap`: R own retrap, S same day, C control, D dead | event type field |
| **Alive / dead** | inside *Condition* | inside `Code`/`Cond` | inside *present condition* (bird × band) | inside `Status` (bird × band action) | separate status field |
| **Age** | calendar-year classes (`1` pullus … `3` 1st year, `4` after 1st year, `5` 2nd year …) | plumage classes (RSEA 0–4, 10–19; SAFRING 1–4) and age in years (SAFRING 5–9) | calendar-year (L, HY, AHY, SY, ASY, TY, ATY) + MAPS WRP molt cycle | age in years with `+` bounds (`P`, `1`, `1+`, `2`, `2+` …) | `P`, `J`, `A`, `U` and years with `+`/`-` |
| **Age basis** | – | – | how-aged codes | how-aged codes | – |
| **Sex** | M, F, U + mentioned/concluded; sexing method | 0–4 incl. probable male/female | M, F, U (+ codes 6/7 for later sexing) + how-sexed | M, F, U + how-sexed | incl. probable |
| **Rings and marks** | metal ring info (action + position); one other-mark code | `Mark` 0–9(10), one integer; colour rings as text | band + auxiliary markers with type, colour, leg, position, before/after | free-text extra columns | marks before and after the event |
| **Treatment, origin** | *Manipulated* (one code from a list) | `Cond` (mixed) | 3-digit bird status (mixed) | `Status` | condition |
| **Circumstances of a finding** | *Circumstances* 2 digits + presumed | `Cond` partly | how obtained, who reported | method of encounter | circumstances |
| **Date precision** | accuracy class 0–9 | none | codes inside day/month (41, 83 …) | precision code | T/D/M/Y/U |
| **Time** | local, no zone | decimal hours, no zone | optional | with time-zone code | yes |
| **Coordinates** | DMS or decimal + accuracy class | minute square (rounding differs SAFRING vs RSEA) | decimal + precision category (1′, 10′, 1°, county …) | registered site (Locode) | decimal or NZTM + accuracy class |
| **Species code** | 5-digit EURING (Voous order) | AFRING/SAFRING number (versioned, reused) | 4-letter alpha + BBL number | CAVS number | 4-digit NZ code |
| **Biometrics** | wing, P8, tarsus, bill, mass, fat, muscle, moult … with method codes | wing, tarsus, head, bill, tail, mass, fat, moult strings | MAPS: wing chord, mass, fat 0–7, skull, CP, brood patch, molt, wear | outside the core file | optional |
| **On GBIF** | no (some national schemes, Occurrence core, codes in `dynamicProperties`) | SAFRING (Occurrence core; dates look wrong), A Rocha Kenya via NMK IPT | BBL as species × state × year aggregates | Antarctic subset only | no |

## What every scheme agrees on

- The issuer and ring number identify a ring. Ringing DP uses `bird_id` to link encounters even when a ring changes.
- **Date, place and species** are always recorded; **wing length and mass** are almost universal, in mm and g.
- **Moult** is scored 0–5 per feather, innermost primary first, in all schemes that score it.

## Where they disagree

1. **What one code means.** Age `3` means immature in AFRING and first calendar year in EURING. The BBL uses `2` or `HY` for hatching year.
2. **How many concepts one field holds.** Every scheme packs several facts into some codes: alive/dead, released or not, ring action, treatment, how the bird was found. Only New Zealand and ABBBS separate most of them.
3. **Age systems.** Three families: plumage classes (RSEA, SAFRING 1–4, Japan), calendar-year classes (EURING, North America), and age in years with bounds (ABBBS, New Zealand, SAFRING 5–9). The encounter date alone cannot reliably translate between these systems.
4. **Precision.** Dates and coordinates carry precision as scheme-specific categories, or not at all.
5. **Species.** Each scheme has its own numbering, versioned or not. Only the scientific name plus checklist version (or an Avibase concept ID) is shared.
6. **Effort.** Only MAPS (and Japan's daily logs) record it in a structured way, yet constant-effort analyses need it.

These points drive the [proposed design]({{ '/design/' | relative_url }}).
