---
title: Vocabularies
permalink: /vocabularies/
---

Ringing DP stores categories as short snake_case words, the same for every ringing scheme. Each vocabulary is a CSV file in [`vocabularies/`]({{ site.github.repository_url }}/tree/main/vocabularies) with the columns `value`, `label` and `definition`; `scripts/sync_vocabularies.py` copies them into the table schemas. How each scheme's codes translate into these values is on the [crosswalk]({{ '/crosswalk/' | relative_url }}).

{% assign names = site.data.vocabularies | sort %}{% for entry in names %}{% assign name = entry[0] %}
## {{ name }} {#{{ name }}}

{% assign users = "" | split: "" %}{% assign schemas = "sessions-table-schema|captures-table-schema|reports-table-schema|taxa-table-schema" | split: "|" %}{% for s in schemas %}{% for f in site.data[s].fields %}{% if f.vocabulary == name %}{% assign table = site.data[s].name %}{% capture u %}<a href="{{ '/tables/' | append: table | append: '/#' | append: f.name | relative_url }}"><code>{{ table }}.{{ f.name }}</code></a>{% endcapture %}{% assign users = users | push: u %}{% endif %}{% endfor %}{% endfor %}
{% if users.size > 0 %}<p class="small">Used by {{ users | join: ", " }}.</p>{% endif %}

<table class="small">
  <thead><tr><th>Value</th><th>Label</th><th>Definition</th></tr></thead>
  <tbody>
  {% for term in entry[1] %}<tr data-vocabulary="{{ name }}" data-value="{{ term.value }}"><td><code>{{ term.value }}</code></td><td>{{ term.label }}</td><td>{{ term.definition }}</td></tr>
  {% endfor %}
  </tbody>
</table>
{% endfor %}
