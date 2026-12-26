---
title: Translation tables
permalink: /crosswalk/
---

A translation table maps one code system and concept to one or more [Ringing DP values]({{ '/vocabularies/' | relative_url }}). [Download the CSV files]({{ site.github.repository_url }}/tree/main/translations) or jump to {% for system in site.data.vocabularies.code_system %}{% if site.data.translations[system.value] %}[{{ system.label }}](#{{ system.value }}) · {% endif %}{% endfor %}[writing back](#writing-back-to-a-scheme).

Preserve the original encounter, age, sex, condition and marks codes in the corresponding `verbatim_*` fields and identify their `code_system`. For other details, keep the source record or add [extra columns]({{ '/extensions/#extra-columns' | relative_url }}). Several codes can produce the same values, so reversing a translation can be ambiguous.

Columns of a translation table: `code` (the scheme's code; its meaning is defined in the scheme's own code list, see below), one column per Ringing DP field it fills, `match` and `note`. One code can fill several fields: EURING age `5` gives `life_stage = full_grown`, `calendar_year = 2`, `calendar_year_exact = true`. An empty cell leaves the field empty.

## Match levels

| Level | Meaning |
|---|---|
| `exact` | the code and the Ringing DP values mean the same for the mapped concept |
| `close` | same concept, small differences; check the note |
| `broad` | the scheme code says more or less than the values; part of the meaning stays only in the verbatim code |
| `related` | overlapping concepts; translate with care |
| `none` | no Ringing DP value: the code is kept verbatim (or the record is not an encounter, e.g. a lost ring) |

## Ages

The schemes use three age systems, so Ringing DP has three groups of age fields and each scheme fills only those it knows:

| Field | Plumage systems (RSEA, SAFRING 1–4, Japan) | Calendar-year systems (EURING, North America) | Age in years (SAFRING 5–9, ABBBS, New Zealand) |
|---|---|---|---|
| `life_stage` | yes | pullus only, otherwise `full_grown` | `full_grown` |
| `calendar_year`, `calendar_year_exact` | pullus only | yes | – (depends on the date) |
| `age_years_min`, `age_years_max` | – | – | yes |
| `moult_cycle` | – | MAPS (WRP codes) | – |

No age is converted across systems: an RSEA immature is not given a calendar year, and a EURING `4` is not called an adult. A calendar year can be derived from age in years and the date only with knowledge of the breeding season, which is left to the user.

## Ring issuer codes

The [EURING ringing scheme table](#euring_2020-ringing_scheme) translates the three-letter issuer codes. Its values apply to `ring_scheme`, `previous_ring_scheme` and `ringer_scheme`. It covers every issuer of the EURING scheme table, inside and outside Europe. Schemes that no longer exist are included, because their rings are still reported.

## EURING species codes

[`species.csv`]({{ '/translations/euring_2020/species.csv' | relative_url }}) gives the Avibase concept (`avibase_id`) of each EURING species code, following the eBird/Clements checklist of 2026. It is too long to show on this page. `note` starts with the EURING name. Every code for a bird has a concept:

- Concepts that the checklist lacks, such as species before a split, come from Avibase itself. A European stonechat coded `11390` (*Saxicola torquatus* sensu lato) gets the concept that includes the European, African and Siberian stonechats, not the African species that kept the name.
- When no concept with the same meaning was found, the code gets a wider one, marked `broad`: a genus or family for a rare hybrid, for example.
- Unknown species (`00000`) are *Aves sp.*, `avibase-AF0D818A`.

Only `99999` (ring destroyed or lost) has no concept, as there is no bird.

## Reading a EURING file

The R package [ringingdp](https://github.com/Rafnuss/ringingdp) has a function for it, `read_euring()`. Other importers should make the same choices:

| EURING record | Ringing DP |
|---|---|
| bird caught and handled by a ringer | a row of `captures`; the others are `reports` |
| no session in the record | one session per site and day, with the effort left empty |
| pullus with *Catching Method* `-` | `catching_method` = `hand` |
| *Metal Ring Information* `0` | `ring_action` = `none`; the number given by the scheme (such as `NMR…`) goes to `ring_number` |
| ring dots | removed |
| *Species*, *Sex* and *Age* mentioned and concluded | the concluded value |
| *Primary Moult* with `X` (no such primary) or `V` (old primary in a suspended moult) | a final `X` is dropped, `V` becomes `0` |
| *Accuracy of Date* `1` to `7` | an interval in `reports.datetime`; a capture keeps the date |
| *Time* without time zone | the time only when the time zone is known, otherwise the date |
| place known only by its place code (*Accuracy of Co-ordinates* `9` or `Z`), or without coordinates | the importer asks for the point and the radius that covers the area, which can be a whole region or country |
| ring number that cannot be read in full | not converted: the bird is not known |

## Defaults during import

An importer can fill a missing method or scale when the source specification defines it for that field and the associated measurement or score is present. Apply the rule only to data known to follow that source specification. Keep any explicitly recorded method, and leave the method blank if the source protocol is uncertain. The ring issuer identifies the ring and does not establish how a bird was measured.

| Input specification | Source field | Ringing DP value when missing |
|---|---|---|
{% for row in site.data.import_defaults %}| [{{ row.input_profile }}]({{ row.source }}) | {{ row.source_field }} | `{{ row.table }}.{{ row.field }} = {{ row.value }}` when `{{ row.requires_field }}` is present |
{% endfor %}

The [defaults CSV]({{ site.github.repository_url }}/blob/main/_data/import_defaults.csv) is available for import tools. Ringing DP validation checks the result. Importers apply defaults during conversion.

## Translation tables

{% assign systems = site.data.vocabularies.code_system %}{% for system in systems %}{% assign tables = site.data.translations[system.value] %}{% if tables %}
### {{ system.label }} {#{{ system.value }}}

{{ system.definition }} Scheme page: {% if system.value contains "euring" %}[EURING]({{ '/schemes/euring/' | relative_url }}){% elsif system.value == "afring" %}[AFRING]({{ '/schemes/afring/' | relative_url }}){% elsif system.value == "bbl" or system.value == "maps" %}[North America]({{ '/schemes/north-america/' | relative_url }}){% elsif system.value == "abbbs" %}[ABBBS]({{ '/schemes/abbbs/' | relative_url }}){% else %}[other schemes]({{ '/schemes/other/' | relative_url }}){% endif %}.

{% assign source = site.data.code_sources.code_systems[system.value] %}{% if source %}{% assign repo = site.data.code_sources.repositories[source.repository] %}Meaning of the codes: [{{ repo.title }}]({{ repo.url }}).{% endif %}

{% for table in tables %}[{{ table[0] | replace: "_", " " }}](#{{ system.value }}-{{ table[0] }}){% unless forloop.last %} · {% endunless %}{% endfor %}

{% for table in tables %}{% if table[0] == "species" %}<h4 id="{{ system.value }}-species">species <a class="small" href="{{ '/translations/euring_2020/species.csv' | relative_url }}">CSV</a></h4>
<p class="small">See <a href="#euring-species-codes">EURING species codes</a>.</p>
{% continue %}{% endif %}{% assign list_name = table[0] %}{% if source %}{% assign code_list = site.data.code_lists[source.repository].codes[list_name] %}{% else %}{% assign code_list = nil %}{% endif %}
<h4 id="{{ system.value }}-{{ table[0] }}">{{ table[0] | replace: "_", " " }} <a class="small" href="{{ '/translations/' | append: system.value | append: '/' | append: table[0] | append: '.csv' | relative_url }}">CSV</a></h4>
<table class="small">
  <thead><tr>{% for cell in table[1][0] %}<th>{% if cell[0] == "code" or cell[0] == "match" or cell[0] == "note" %}{{ cell[0] }}{% else %}<code>{{ cell[0] }}</code>{% endif %}</th>{% if cell[0] == "code" and code_list %}<th>label</th>{% endif %}{% endfor %}</tr></thead>
  <tbody>
  {% for row in table[1] %}<tr>{% for cell in row %}<td>{% if cell[0] == "note" %}{{ cell[1] }}{% elsif cell[1] != "" and cell[1] %}<code>{{ cell[1] }}</code>{% elsif cell[0] == "code" %}<em>blank</em>{% endif %}</td>{% if cell[0] == "code" and code_list %}{% assign concept = code_list | where: "code", row.code | first %}<td>{{ concept.label }}</td>{% endif %}{% endfor %}</tr>
  {% endfor %}
  </tbody>
</table>
{% endfor %}{% endif %}{% endfor %}

## Writing back to a scheme

When exporting to the original scheme, reuse the verbatim codes if the observations are unchanged. For a new record, write a code only when it is the single `exact` match across all fields of the table. Otherwise leave the code empty, or choose it with the scheme’s instructions. Concepts without a code in the target scheme go to its remarks field (for EURING: secondary, tertial and tail moult, body moult, colour-mark combinations).

## Darwin Core

For GBIF, a session maps to a Darwin Core Event, a capture to an Occurrence of that Event and a report to an Occurrence with its own date and place (`organismID` = `bird_id` for both), and measurements and scores to Extended MeasurementOrFact rows. The `dwc` property of each field on the table pages gives the term; the [GBIF page]({{ '/schemes/gbif/#6-recommended-gbif-mapping-for-ringing-dp' | relative_url }}) has the full mapping.
