---
title: Issues in scheme formats
permalink: /issues/
---

Inconsistencies and possible errors in the schemes' own formats, found while building the translation tables. Problems in individual datasets are not listed here.

Questions about what a scheme's codes mean are GitHub issues of the scheme's code-list repository, so that each is answered in one place; the lists below are read from there. Each section then says what Ringing DP does until the question is answered.

{% for pair in site.data.code_sources.repositories %}{% assign key = pair[0] %}{% assign repo = pair[1] %}{% assign questions = site.data.code_lists[key].questions %}
## {{ repo.title }} {#{{ key }}}

Open questions in [{{ repo.title }}]({{ repo.url }}/issues?q=is%3Aissue+label%3Aquestion), where they are discussed and decided ({{ questions.size }} open when this page was built):

{% for q in questions %}- [#{{ q.number }}]({{ q.url }}) {{ q.title }}
{% endfor %}
{% if key == "afring" %}What Ringing DP does meanwhile:

- **Encounter `2`** is translated as `recapture`; when the bird was not caught it is a `resighting`, in `reports`. `3` and `X` are birds `found`, in `reports`. `0` (ring issued), `D` (destroyed ring) and `L` (lost ring) are not encounters (`match` = `none`); rings belong in a ring-stock table (see [extensions]({{ '/extensions/' | relative_url }})).
- **Condition (`Cond`)** is translated to `manipulation` and `released`, like EURING *Manipulated*, not to EURING *Condition*.
- **Marks** has a value per device type and `tag_id`, so a geolocator is not reduced to a harness.
- **Primary moult** accepts 9 or 10 digits.
- **Country** uses upper-case ISO 3166-1 codes (`BI` for RSEA `bu`).
- **Fat** keeps the scale in `fat_scale`.
{% elsif key == "euring" %}What Ringing DP does meanwhile:

- **Species** are kept as Avibase taxon concepts, not as scheme numbers.
- **Place codes** are not used: derive a country for export from the coordinates and their uncertainty where the location is unambiguous.
- Unofficial: no EURING decision exists for these questions yet.
{% endif %}{% endfor %}

## Between schemes

- **Age codes** use the same digits with different meanings (see the figure on the [home page]({{ '/' | relative_url }})). Ringing DP never translates a code without its `code_system`.
- **Adult**: RSEA `4` is a certain adult, and a bird that only "looks like" one gets `0`. EURING `4` means "after the first calendar year", which is not the same.
- **Colour-ring notation**: RSEA and SAFRING write combinations differently and AFRING sets no format ([afring-codes issue 9](https://github.com/Rafnuss/afring-codes/issues/9)); EURING does not code combinations.

## Other schemes

Details and sources are on each [scheme page]({{ '/schemes/' | relative_url }}).

- **EURING on GBIF**: national datasets each pack EURING codes into `dynamicProperties` differently.
- **North America**: fat is 0–7 in MAPS but 1–6 in the Bandit guide; how-aged `RC` lets banding history set a recapture's age, which MAPS and EURING forbid; sex codes 6 and 7 put the sexing method into the sex; MAPS dates are MM/DD in the US and DD/MM in Canada.
- **ABBBS**: the full age, method and status code lists are only in the printed banders manual, so the translation tables are partial. **Open**.
