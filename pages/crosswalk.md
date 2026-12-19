---
title: Crosswalk
permalink: /crosswalk/
---

Ringing DP stores [vocabulary]({{ '/vocabularies/' | relative_url }}) words, not scheme codes. A **translation table** says, for one scheme and one concept, which Ringing DP values each code gives. The tables are CSV files in [`translations/<code_system>/`]({{ site.github.repository_url }}/tree/main/translations), read by converters in both directions and tested against the schemas. A record keeps its original codes in the `verbatim_*` columns and names their system in `code_system`, so nothing is lost when a translation is not exact.

Columns of a translation table: `code` (the scheme's code; its meaning is defined in the scheme's own code list, see below), one column per Ringing DP field it fills, `match` and `note`. One code can fill several fields: EURING age `5` gives `life_stage = full_grown`, `calendar_year = 2`, `calendar_year_exact = true`. An empty cell leaves the field empty.

## Match levels

| Level | Meaning |
|---|---|
| `exact` | the code and the Ringing DP values mean the same |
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

## Translation tables

{% assign systems = site.data.vocabularies.code_system %}{% for system in systems %}{% assign tables = site.data.translations[system.value] %}{% if tables %}
### {{ system.label }} {#{{ system.value }}}

{{ system.definition }} Scheme page: {% if system.value contains "euring" %}[EURING]({{ '/schemes/euring/' | relative_url }}){% elsif system.value == "afring" %}[AFRING]({{ '/schemes/afring/' | relative_url }}){% elsif system.value == "bbl" or system.value == "maps" %}[North America]({{ '/schemes/north-america/' | relative_url }}){% elsif system.value == "abbbs" %}[ABBBS]({{ '/schemes/abbbs/' | relative_url }}){% else %}[other schemes]({{ '/schemes/other/' | relative_url }}){% endif %}.

{% assign source = site.data.code_sources.code_systems[system.value] %}{% if source %}{% assign repo = site.data.code_sources.repositories[source.repository] %}Meaning of the codes: [{{ repo.title }}]({{ repo.url }}).{% endif %}

{% for table in tables %}{% assign list_name = table[0] %}{% if source %}{% assign code_list = site.data.code_lists[source.repository].codes[list_name] %}{% else %}{% assign code_list = nil %}{% endif %}
<h4 id="{{ system.value }}-{{ table[0] }}">{{ table[0] | replace: "_", " " }}</h4>
<table class="small">
  <thead><tr>{% for cell in table[1][0] %}<th>{% if cell[0] == "code" or cell[0] == "match" or cell[0] == "note" %}{{ cell[0] }}{% else %}<code>{{ cell[0] }}</code>{% endif %}</th>{% if cell[0] == "code" and code_list %}<th>label</th>{% endif %}{% endfor %}</tr></thead>
  <tbody>
  {% for row in table[1] %}<tr>{% for cell in row %}<td>{% if cell[0] == "note" %}{{ cell[1] }}{% elsif cell[1] != "" and cell[1] %}<code>{{ cell[1] }}</code>{% elsif cell[0] == "code" %}<em>blank</em>{% endif %}</td>{% if cell[0] == "code" and code_list %}{% assign concept = code_list | where: "code", row.code | first %}<td>{{ concept.label }}</td>{% endif %}{% endfor %}</tr>
  {% endfor %}
  </tbody>
</table>
{% endfor %}{% endif %}{% endfor %}

## Writing back to a scheme

Because the verbatim codes are kept, a record converted from a scheme can be written back exactly. A record collected in Ringing DP can be written to a scheme's format by reading the translation tables backwards, choosing for each combination of values the code marked `exact`. Concepts without a code in the target scheme go to its remarks field (for EURING: secondary, tertial and tail moult, body moult, colour-mark combinations).

## Darwin Core

For GBIF, a session maps to a Darwin Core Event, a capture to an Occurrence of that Event and a report to an Occurrence with its own date and place (`organismID` = `bird_id` for both), and measurements and scores to Extended MeasurementOrFact rows. The `dwc` property of each field on the table pages gives the term; the [GBIF page]({{ '/schemes/gbif/#6-recommended-gbif-mapping-for-ringing-dp' | relative_url }}) has the full mapping.
