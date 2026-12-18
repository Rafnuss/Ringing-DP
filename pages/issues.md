---
title: Issues in scheme formats
permalink: /issues/
---

Inconsistencies and possible errors in the schemes' own formats, found while building the translation tables. Problems in individual datasets are not listed here.

Questions about what a scheme's codes mean are kept with the codes, in the scheme's code-list repository, so that each is answered in one place; the lists below are read from there. Each section then says what Ringing DP does until the question is answered.

{% for pair in site.data.code_sources.repositories %}{% assign key = pair[0] %}{% assign repo = pair[1] %}{% assign questions = site.data.code_lists[key].questions | where: "status", "open" %}
## {{ repo.title }} {#{{ key }}}

From [{{ repo.title }}]({{ repo.url }}) ([all questions]({{ repo.url }}/blob/main/QUESTIONS.md)). {{ questions.size }} open:

{% for q in questions %}- **{{ q.id }}**{% if q.list != "" %} ({{ q.list | replace: "_", " " }}{% if q.notation != "" %} `{{ q.notation }}`{% endif %}){% endif %}: {{ q.question }}
{% endfor %}
{% if key == "afring" %}What Ringing DP does meanwhile:

- **Encounter `2`** is translated as `recapture`; use `resighting` when the bird was not caught. `0` (ring issued) and `L` (lost ring) are not encounters (`match` = `none`); rings belong in a ring-stock table (see [extensions]({{ '/extensions/' | relative_url }})).
- **Condition (`Cond`)** is translated to `manipulation` and `released`, like EURING *Manipulated*, not to EURING *Condition*.
- **Marks** has a value per device type and `tag_id`, so a geolocator is not reduced to a harness.
- **Primary moult** accepts 9 or 10 digits.
- **Country** uses upper-case ISO 3166-1 codes (`BI` for RSEA `bu`).
- **Fat** keeps the scale in `fat_scale`.
{% elsif key == "euring" %}What Ringing DP does meanwhile:

- **Species** are kept as taxa, not as scheme numbers.
- **Place codes** are not used: sites have an ISO 3166-1 `country_code`.
- Unofficial: no EURING decision exists for these questions yet.
{% endif %}{% endfor %}

## Between schemes

- **Age codes** use the same digits with different meanings (see the figure on the [home page]({{ '/' | relative_url }})). Ringing DP never translates a code without its `code_system`.
- **Adult**: RSEA `4` is a certain adult, and a bird that only "looks like" one gets `0`. EURING `4` means "after the first calendar year", which is not the same.
- **Colour-ring notation**: RSEA and SAFRING write combinations differently (AFRING question above); EURING does not code combinations.

## Other schemes

Details and sources are on each [scheme page]({{ '/schemes/' | relative_url }}).

- **EURING on GBIF**: national datasets each pack EURING codes into `dynamicProperties` differently.
- **North America**: fat is 0–7 in MAPS but 1–6 in the Bandit guide; how-aged `RC` lets banding history set a recapture's age, which MAPS and EURING forbid; sex codes 6 and 7 put the sexing method into the sex; MAPS dates are MM/DD in the US and DD/MM in Canada.
- **ABBBS**: the full age, method and status code lists are only in the printed banders manual, so the translation tables are partial. **Open**.
