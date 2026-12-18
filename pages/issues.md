---
title: Issues in scheme formats
permalink: /issues/
---

Inconsistencies and possible errors in the schemes' own formats, found while building the translation tables. Each item says what Ringing DP does about it. Items marked **open** need an answer from the scheme. Problems in individual datasets are not listed here.

## RSEA e-schedule

Source: RSEA *Electronic Ring Schedule* template, version March 2016 (`Introduction` and `Lookups` sheets).

- **Primary moult of nine-primary species.** The template says to enter `555554310` "if P1 is reduced or absent". Primaries are scored from P1 (innermost), and the reduced primary of nine-primaried passerines is the outermost, so the instruction would shift every score by one feather. **Open**: confirm that the nine digits are P1–P9. Ringing DP accepts 9 or 10 digits.
- **Encounter code `2`** lumps a retrap and a resighting (colour rings read in the field); SAFRING separates them. The translation gives `recapture`; use `resighting` when the bird was not caught. **`S` (sick)** describes the bird, not the encounter. **Open**: is `S` still used? `0` (ring issued) and `L` (lost ring) record rings, not birds, and belong in a ring-stock table (see [extensions]({{ '/extensions/' | relative_url }})).
- **Condition (`Cond`)** mixes treatment, origin and release. Its EURING counterpart is *Manipulated*, not EURING *Condition*.
- **Marks** has no code for geolocators or GPS loggers; `5` (harness) codes the attachment, not the device. Ringing DP has a value per device type and `tag_id`.
- **Country codes** are lower-case and mostly ISO 3166-1, except Burundi `bu` (ISO `BI`). Ringing DP uses upper-case ISO codes.
- **Template versions** are not published with their column and code lists. **Open**.

## Between schemes

- **Age codes** use the same digits with different meanings (see the figure on the [home page]({{ '/' | relative_url }})). Ringing DP never translates a code without its `code_system`.
- **Adult**: RSEA `4` is a certain adult, and a bird that only "looks like" one gets `0`. EURING `4` means "after the first calendar year", which is not the same.
- **Colour-ring notation**: RSEA writes `left # right` with `*` for the knee; SAFRING separates the legs with a comma and the rings with `/`; EURING does not code combinations.
- **Fat**: RSEA has no fat column; SAFRING describes Kaiser 0–8 but does not collect it; EURING names three methods but not Kaiser. **Open**: which EURING method code matches Kaiser (1993)? Ringing DP keeps the scale in `fat_scale`.
- **Tarsus**: SAFRING recommends the ESF method, which is not one of the RSEA methods.
- **SAFRING versions disagree**: the 2001 manual has `Code 4` (resighting); the 2002 Excel template drops it, adds `0` and `S`, and its own example row breaks its coordinate format.

## Other schemes

Details and sources are on each [scheme page]({{ '/schemes/' | relative_url }}).

- **EURING**: the 2000+ manual contradicts itself on the type of *Alula* and *Old Greater Coverts*; coordinate accuracy `0` and date accuracy `9` are worded differently in 2000+ and 2020; the code tables have no versioned release. National datasets on GBIF each pack EURING codes into `dynamicProperties` differently.
- **North America**: fat is 0–7 in MAPS but 1–6 in the Bandit guide; how-aged `RC` lets banding history set a recapture's age, which MAPS and EURING forbid; sex codes 6 and 7 put the sexing method into the sex; MAPS dates are MM/DD in the US and DD/MM in Canada.
- **ABBBS**: the full age, method and status code lists are only in the printed banders manual, so the translation tables are partial. **Open**.
