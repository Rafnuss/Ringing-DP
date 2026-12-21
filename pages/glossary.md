---
title: Glossary
permalink: /glossary/
---

Ringing schemes use the same words for different things: a *recovery* is any later encounter for EURING but a dead bird for ABBBS, and a *first-year* bird is in its first calendar year in Europe but in its first twelve months in Australia. Ringing DP uses each word below with one meaning only, in its tables, vocabularies and pages. Words marked **avoid** mean different things in different schemes; they are explained here but not used. The scheme columns give each scheme's own word or code for the same idea, as documented on the [scheme pages]({{ '/schemes/' | relative_url }}).

The values of the coded fields are defined on the [vocabularies]({{ '/vocabularies/' | relative_url }}) page.

* Contents
{:toc}

{% for section in site.data.glossary %}
## {{ section.section }}

{% if section.intro %}{{ section.intro }}{% endif %}

{% if section.terms.size > 0 %}<table class="small glossary">
  <colgroup><col width="16%" /><col width="44%" /><col width="40%" /></colgroup>
  <thead><tr><th>Term</th><th>Definition</th><th>In Ringing DP, in the schemes</th></tr></thead>
  <tbody>
  {% for t in section.terms %}{% assign anchor = t.term | slugify %}
  <tr id="{{ anchor }}">
    <td><a href="#{{ anchor }}"><strong>{{ t.term }}</strong></a>{% if t.use == "avoid" %}<br /><span class="badge bg-warning text-dark">avoid</span>{% if t.see %}<br /><span class="text-muted">use <a href="#{{ t.see | slugify }}">{{ t.see }}</a></span>{% endif %}{% endif %}</td>
    <td>{{ t.definition | markdownify }}{% if t.note %}<p class="text-muted mb-0">{{ t.note | markdownify | remove: "<p>" | remove: "</p>" }}</p>{% endif %}</td>
    <td>{% if t.ringing_dp %}<p class="mb-1"><strong>Ringing DP</strong>: {{ t.ringing_dp | markdownify | remove: "<p>" | remove: "</p>" }}</p>{% endif %}{% if t.dwc %}<p class="mb-1"><strong>Darwin Core</strong>: {{ t.dwc | markdownify | remove: "<p>" | remove: "</p>" }}</p>{% endif %}{% if t.schemes %}<ul class="list-unstyled mb-0">{% for s in t.schemes %}<li><strong>{{ s[0] }}</strong>: {{ s[1] }}</li>{% endfor %}</ul>{% endif %}</td>
  </tr>
  {% endfor %}
  </tbody>
</table>{% endif %}
{% endfor %}
