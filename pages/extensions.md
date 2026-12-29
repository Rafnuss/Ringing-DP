---
title: Extensions
permalink: /extensions/
---

Start with the [standard tables for your data]({{ '/datapackage/#choose-the-tables' | relative_url }}). This page suggests names for extra columns and describes possible future tables.

## Extra columns

All Ringing DP tables allow additional columns (`fieldsMatch: partial`). Choose names that do not duplicate standard columns. Describe project-specific fields in the resource description, including units or code meanings where relevant. To validate extra fields, copy the matching standard schema, retain its fields and constraints, and append the new fields in an inline Table Schema in the package manifest.

## Extra columns in `captures.csv`

Use the names below for measurements outside the core, so that packages from different projects line up. The same names serve as `measurement_type` in the [measurements table]({{ '/tables/measurements/' | relative_url }}), which explains when to use a column or a row. Units are mm unless stated.

| Column | Content | EURING |
|---|---|---|
| `hind_claw` | hind claw length | Hind Claw |
| `tail_difference` | difference between longest and shortest rectrix | Tail Difference |
| `bill_depth`, `bill_width` | bill depth and width at the nostrils, or as stated in the metadata | – |
| `inner_foot_span` | inner foot span | – |
| `p1_minus_primary_coverts` | length of P1 (reduced outer primary) minus the longest primary covert | – |
| `wear_primaries`, `wear_secondaries`, `wear_tertials`, `wear_tail` | feather wear, A Rocha Kenya scale 1–8 (1 fresh … 8 extremely worn); empty when not scored | – |
| `body_moult_condition` | state of the body moult; for AFRING data, its *Active Body Moult Progression* scale from 0 to 5 ([codes](https://github.com/Rafnuss/afring-codes/blob/main/codes/body_moult_progression.csv)), otherwise a scale to document | – |
| `moult` | moult of the whole bird as one state: `juvenile_plumage` (wholly juvenile, EURING `J`), `partial_post_juvenile` (post-juvenile moult without flight feathers, `P`), `flight_feathers` (active moult that includes flight feathers, `M`), `body` (active body or covert moult that is not part of the post-juvenile or main moult, `B`) or `none` (examined, not in moult and not in juvenile plumage, `X`); empty when not examined (`U`) | Moult |
| `primary_moult_state` | state of the primaries when recorded as one word: `old`, `active`, `suspended` or `complete`. Put the scores of single feathers in `primary_moult` | – |
| `breeding_plumage_percent` | percentage of breeding plumage (%) | Plumage Code (waders 1–7) |
| `plumage_code` | EURING plumage code | Plumage Code |
| `old_greater_coverts` | number of old greater coverts (EURING `0`–`9`, `A`) | Old Greater Coverts |
| `brood_size` | number of young alive in the nest | Brood Size (without the 50 added for several females) |
| `pullus_age` | age of the pullus in days | Pullus Age |
| `cloacal_protuberance`, `skull` | MAPS cloacal protuberance (0–3) and skull ossification (0–6) scores | – |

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

## Projects, scheme identifiers and permits

A single-project package can describe the project in `datapackage.json`. In a multi-project package, use `sessions.project_id` to identify the project for each session. Add a custom `projects.csv` only if you need a place for project names, permits or other shared information.

### Example across two stations and two schemes

These CSV excerpts show only the relevant columns. Ringer `R07` works at both sites and keeps the same ID. Both projects use station permit `00123`. The colour-marking project also uses approval `CM-08`.

`sessions.csv`

```csv
session_id,site_id,project_id,ringer_id
S01,forest-station,MONITOR,R07
S02,lake-station,COLOUR,R07
```

`projects.csv`

```csv
project_id,name,permits
MONITOR,Station monitoring,"[{""issuer"":""Banding Office"",""number"":""00123""}]"
COLOUR,Colour-marking study,"[{""issuer"":""Banding Office"",""number"":""00123""},{""issuer"":""Wildlife Authority"",""number"":""CM-08""}]"
```

`ringers.csv`

```csv
ringer_id,initials,scheme_identifiers
R07,AJ,"[{""scheme"":""southern_african_ringing"",""id"":""007""},{""scheme"":""north_american_banding"",""id"":""A07""}]"
```

Captures already link to their session through `session_id`, so the project and its permits can be looked up from there. If a session needs its own list of permits, add the same custom `permits` column to `sessions.csv` and record the complete list for that session.

### Choosing a column format

- For one scheme identifier, use `ringers.ringer_scheme` and `ringers.scheme_ringer_id`. For a single permit with no project table, the package description can be enough.
- A delimiter such as a comma or pipe works for a list of simple values if you document the delimiter and it cannot occur in those values. For scheme IDs or permits, JSON keeps each number paired with its scheme or issuer. Keep identifiers in quotes to preserve leading zeros. The doubled quotes in the examples are CSV escaping.
- For validation, declare these custom JSON columns as `type: array` in the resource's Table Schema. Include `projects.csv` in the manifest if you use it. Consider a separate permits table if you regularly update shared permit details or need to query permits as rows.

Use the [ringing scheme vocabulary]({{ '/vocabularies/#ringing_scheme' | relative_url }}) for every `scheme` in `scheme_identifiers`. For validators that support the Table Schema v2 `jsonSchema` constraint, add this field to the inline schema to check the codes inside the array.

```json
{
  "name": "scheme_identifiers",
  "type": "array",
  "constraints": {
    "jsonSchema": {
      "type": "array",
      "items": {
        "type": "object",
        "required": ["scheme", "id"],
        "properties": {
          "scheme": { "enum": {{ site.data.vocabularies.ringing_scheme | map: "value" | jsonify }} },
          "id": { "type": "string" }
        }
      }
    }
  }
}
```

## Possible tables for a later version

| Table | Why | What it would hold |
|---|---|---|
| `session_nets` | Nets of one session opened or closed at different times, or net runs (MAPS), which `sessions.net_ids` cannot express | `session_id`, `net_id`, opening and closing times; `net_ids`, `net_count` and `net_length` of the session are then left empty, as they can be computed (DwC-DP `survey`) |
| `mark_history` | colour rings, flags and tracking devices before and after each encounter (as New Zealand's FALCON) | one row per mark per encounter: type, colour, code, leg, position, action (DwC-DP `organism-identifier`) |
| `ring_stock` | ring series received, issued, used, lost; which schedule they were submitted in | `ring_number` ranges and status |

Open an [issue](https://github.com/Rafnuss/Ringing-DP/issues) with an example dataset if you need one of these.
