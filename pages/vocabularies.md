---
title: Vocabularies
permalink: /vocabularies/
---

Ringing DP stores categories as readable snake_case values. Each vocabulary is a CSV file in [`vocabularies/`]({{ site.github.repository_url }}/tree/main/vocabularies) with the columns `value`, `label` and `definition`. Use the exact value in the CSV, including underscores. A field can restrict the list further. The [crosswalk]({{ '/crosswalk/' | relative_url }}) describes how to translate source codes.

{% assign names = site.data.vocabularies | sort %}
{% for entry in names %}[{{ entry[0] }}](#{{ entry[0] }}){% unless forloop.last %} · {% endunless %}{% endfor %}

{% for entry in names %}{% assign name = entry[0] %}
## {{ name }} {#{{ name }}}

{% assign users = "" | split: "" %}{% assign schemas = site.pages | where: "layout", "schema" | sort: "schema" %}{% for page_schema in schemas %}{% assign s = page_schema.schema %}{% for f in site.data[s].fields %}{% if f.vocabulary == name %}{% assign table = site.data[s].name %}{% capture u %}<a href="{{ '/tables/' | append: table | append: '/#' | append: f.name | relative_url }}"><code>{{ table }}.{{ f.name }}</code></a>{% endcapture %}{% assign users = users | push: u %}{% endif %}{% endfor %}{% endfor %}
{% if users.size > 0 %}<p class="small"><a href="{{ '/vocabularies/' | append: name | append: '.csv' | relative_url }}">Download CSV</a> · Used by {{ users | join: ", " }}.</p>{% endif %}

<table class="small">
  <thead><tr><th>Value</th><th>Label</th><th>Definition</th></tr></thead>
  <tbody>
  {% for term in entry[1] %}<tr data-vocabulary="{{ name }}" data-value="{{ term.value }}"><td><code>{{ term.value }}</code></td><td>{{ term.label }}</td><td>{{ term.definition }}</td></tr>
  {% endfor %}
  </tbody>
</table>
{% endfor %}
