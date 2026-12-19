---
title: Extensions
permalink: /extensions/
---

Ringing DP is deliberately small: three required tables (and four optional ones, `reports`, `taxa`, `nets` and `ringers`) that hold what all ringing schemes record. This page lists what can be added now as extra columns, and what could become a table later if datasets need it.

## Extra columns in `captures.csv`

All table schemas allow additional columns (`fieldsMatch: partial`). Use the names below for measurements outside the core, so that packages from different projects line up. Units are mm unless stated.

| Column | Content | EURING |
|---|---|---|
| `third_primary` | length of the third primary (from the outside) | Third Primary |
| `hind_claw` | hind claw length | Hind Claw |
| `tail_difference` | difference between longest and shortest rectrix | Tail Difference |
| `bill_depth`, `bill_width` | bill depth and width at the nostrils, or as stated in the metadata | – |
| `inner_foot_span` | inner foot span | – |
| `p1_minus_primary_coverts` | length of P1 (reduced outer primary) minus the longest primary covert | – |
| `wear_primaries`, `wear_secondaries`, `wear_tertials`, `wear_tail` | feather wear, A Rocha Kenya scale 1–8 (1 fresh … 8 extremely worn); empty when not scored | – |
| `body_moult_condition` | condition of the body plumage (old, mixed, new); scale to document | – |
| `breeding_plumage_percent` | percentage of breeding plumage (%) | Plumage Code (waders 1–7) |
| `plumage_code` | EURING plumage code | Plumage Code |
| `old_greater_coverts` | number of old greater coverts (EURING `0`–`9`, `A`) | Old Greater Coverts |
| `cloacal_protuberance`, `skull` | MAPS cloacal protuberance (0–3) and skull ossification (0–6) scores | – |

Describe any other column in the package metadata (`description` of the resource), with its unit and method.

## Extra columns in `sessions.csv`

`weather` is free text. A station that records the weather in a fixed form (CES protocols, the [Trektellen]({{ '/schemes/exports/' | relative_url }}#trektellen) count header) can add these columns, with values at the start of the session or as stated in the metadata. Keep `weather` for a short summary.

| Column | Content |
|---|---|
| `wind_direction` | compass point the wind comes from (`N`, `NNE`, … `NNW`), or `variable` |
| `wind_force` | wind force on the Beaufort scale, 0–12 |
| `cloud_cover` | cloud cover in oktas, 0–8 |
| `cloud_base` | height of the cloud base in m |
| `precipitation` | `none`, `drizzle`, `rain`, `snow`, `hail`, `fog`, `thunderstorm` or `blowing_dust_sand_snow` |
| `precipitation_percent` | share of the session with precipitation (%) |
| `temperature` | air temperature in °C |
| `humidity` | relative humidity (%) |
| `air_pressure` | air pressure in hPa |
| `visibility` | visibility in m |

## Possible tables for a later version

| Table | Why | What it would hold |
|---|---|---|
| `session_nets` | Nets of one session opened or closed at different times, or net runs (MAPS), which `sessions.net_ids` cannot express | `session_id`, `net_id`, opening and closing times; `net_ids`, `net_count` and `net_length` of the session are then left empty, as they can be computed (DwC-DP `survey`) |
| `mark_history` | colour rings, flags and tracking devices before and after each encounter (as New Zealand's FALCON) | one row per mark per encounter: type, colour, code, leg, position, action (DwC-DP `organism-identifier`) |
| `measurements` | long format (`capture_id`, `measurement_type`, `value`, `unit`, `method`) for any measurement, like the Darwin Core *Extended Measurement Or Fact* extension | replaces the extra columns above |
| `ring_stock` | ring series received, issued, used, lost; which schedule they were submitted in | `ring_number` ranges and status |

Open an [issue](https://github.com/Rafnuss/Ringing-DP/issues) with an example dataset if you need one of these.
