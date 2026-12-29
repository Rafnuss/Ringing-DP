---
title: Design rationale
permalink: /design/
---

**Status: beta, for testing and discussion.** A first draft of Ringing DP stored RSEA codes; the current version implements the scheme-neutral design below in the [table schemas]({{ '/tables/captures/' | relative_url }}), [vocabularies]({{ '/vocabularies/' | relative_url }}) and [translation tables]({{ '/crosswalk/' | relative_url }}). It builds on the [comparison of ringing schemes]({{ '/schemes/' | relative_url }}) and on the [GBIF and Darwin Core]({{ '/schemes/gbif/' | relative_url }}) review.

## Principles

### 1. Shared vocabulary values

Every categorical field takes short snake_case words from a Ringing DP vocabulary. Field forms and apps may still use single keys for speed; the key is translated when the record is saved.

### 2. One fact per field

Old codes often pack several facts into one character. Ringing DP splits them:

| Old code | Facts in it | Ringing DP fields |
|---|---|---|
| EURING *Condition* `8` | alive, healthy, released by a ringer | `vitality = alive`, `released = true` |
| EURING *Metal ring information* `2` | ring added, on the tarsus | `ring_action = added` (retain the source code separately for position) |
| ABBBS `Status` | bird alive/dead × band action | `vitality`, `ring_action` |
| AFRING `Code` `L` | a ring, not a bird: ring lost | not an encounter; a ring-stock record (extension) |
| BBL sex `6` | male, sexed at a later capture | `sex = male`, `sex_method = known_sex` |
| BBL 3-digit status | condition, origin, treatment, markers | `vitality`, `manipulation`, `marks` |

### 3. Age systems kept apart

Plumage can describe an immature bird without establishing its hatch year. Calendar year depends on the calendar boundary, while age in years measures elapsed time. Keeping [age fields separate]({{ '/crosswalk/#ages' | relative_url }}) prevents an import from inventing precision. The optional `moult_cycle` records a separate assessment.

### 4. Preserve the source

Source codes let a reviewer check and repeat an interpretation. The [translation guide]({{ '/crosswalk/' | relative_url }}) explains which codes have dedicated columns and when to keep additional source fields.

### 5. Scores keep their scale

Scores without a common meaning are stored as numbers with the name of their scale: `fat_score = 3`, `fat_scale = kaiser_1993`. Fat (Kaiser 0–8, MAPS 0–7, EURING), pectoral muscle, brood patch and body moult work this way. Moult strings (`5555432100`) are already shared and stay as they are.

### 6. The bird is an entity

`bird_id` identifies the individual across captures, reports and ring changes. When assigning a new ID from the first ring, use the scheme value and number, for example `eastern_african_ringing:K58415`. Keep previously assigned IDs stable. The field maps to Darwin Core `organismID` and DwC-DP `organism`. For `ring_action = replaced`, record the new ring in `ring_scheme` and `ring_number`, and the old one in `previous_ring_scheme` and `previous_ring_number` when known.

### 7. Precision is explicit

- Dates and times are one ISO 8601 value, as in Darwin Core `eventDate`: a date (`2019-05-06`), or a date and time with its UTC offset (`2019-05-06T06:00:00+03:00`). A time without an offset is refused, so there is never a doubt about the time zone, and a session over midnight simply ends on the next day. A report may give a month (`2019-05`) or an interval (`2019-05-01/2019-05-10`), which replaces the schemes' date-accuracy codes.
- Coordinates are decimal WGS 84 with `coordinate_uncertainty` in metres. A place that is an area (a minute square, a 10-minute block, a reserve, a coarsened private place) can be given as a GeoJSON `geometry`. For a site, the polygon replaces the point and radius, which can be computed from it. For a report, also give a representative point and an uncertainty radius that covers the area. Keep the original grid label in an extra column if the grid system or rounding convention matters.

### 8. Effort is numeric

Net count, net length, open and close times are numbers and times, so net-metre-hours can be computed and exported to GBIF's Humboldt extension.

### 9. Effort decides the table

Compute catch rates using captures as the numerator and effort from sessions as the denominator. A session counts towards effort even when it produces no captures. A separate reports table keeps chance observations out of this calculation. The [encounter examples]({{ '/tables/reports/#captures-or-reports' | relative_url }}) show where to put each record.

## Why separate tables?

The [table diagram]({{ '/#the-tables' | relative_url }}) shows which facts are shared. A fixed net position can be reused across sessions. A ringer can work across sites. A taxon concept can retain its ID when a checklist changes the scientific name. Keeping these details in optional tables avoids repeating them on every capture.

Common measurements have their own columns so researchers can compare records directly. Less common measurements can use [extra columns]({{ '/extensions/' | relative_url }}) or the [measurements table]({{ '/tables/measurements/' | relative_url }}). The [GBIF mapping]({{ '/schemes/gbif/#6-recommended-gbif-mapping-for-ringing-dp' | relative_url }}) shows how to turn measurements into separate rows for publication.

## Open decisions

- **Vocabulary identifiers.** Choose stable, resolvable identifiers for measurement types and coded values. The [vocabulary review]({{ '/schemes/gbif/#4-vocabularies' | relative_url }}) considers existing registries.
- **Governance.** Agree with participating schemes on who reviews new values, translation changes and releases. [Known issues]({{ '/issues/' | relative_url }}) identify source definitions that need clarification.
