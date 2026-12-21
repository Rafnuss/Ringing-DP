---
title: Other schemes
permalink: /schemes/other/
---

Short notes on ringing (banding) schemes outside Europe and Africa, and on initiatives that cross schemes. Each note says only what the cited sources show (accessed 2026-12-17). Anything not confirmed is marked *unverified*. For AFRING and Australia see [AFRING]({{ '/schemes/afring/' | relative_url }}) and [ABBBS]({{ '/schemes/abbbs/' | relative_url }}).

* Contents
{:toc}

## Summary

| Scheme | Submission | Record model | Age system | Coordinates | Public data |
|---|---|---|---|---|---|
| New Zealand (NZNBBS / FALCON) | Excel "Bander's Data BOX" or FALCON web form | one row per band event; event type + status + marks at capture and at release | `P`, `J`, `A`, `U` and age in years with `+`/`-` | decimal degrees or NZTM/NZMG + accuracy class | not found on GBIF |
| Japan (Yamashina / MoE) | paper or digital "original sheets" + site register | new / repeat / return / recovery by time and distance | plumage: `A`, `J`, `1W`, `1S`, `2W`, `2S`, `SA`, `U` | registered site (PCODE), rounded to the minute | Web-GIS atlas of recoveries; data on request |
| Brazil (CEMAVE / SNA) | CSV report template (14 columns) by email; SNA.Net offline | project-based; separate recovery form | code (values in manual, *unverified*) | decimal latitude / longitude per record | data under IN 07/2021 |
| India (BNHS) | BNHS ring schedules (paper, being digitised) | *unverified* | *unverified* | *unverified* | Indian Bird Migration Atlas (2018) |
| China (NBBC) | *unverified* | *unverified* | *unverified* | *unverified* | not found |

## New Zealand: NZ National Bird Banding Scheme (FALCON)

**Overview.** Run by the National Banding Office, Department of Conservation (DOC), Wellington. All marking data must belong to a registered project and go into the **FALCON Bird Banding System** (`app.birdbanding.doc.govt.nz`). Data come in through the FALCON web form or by uploading the Excel template *Bander's Data BOX* ("Banding Office EXcel template"), version FALCON.1g, June 2026. FALCON accepts only Data BOX versions FALCON.1x. The template (April 2018, v6) replaced the separate banding-schedule and recovery spreadsheets with one sheet for all events. Banders are certified at levels 1–3; a Level 3 bander ("Provider") holds the bands; the person who banded or reported is the "Reporter".

**Record model.** One row per band event, identified by the primary mark (prefix + number). Each row records:
- the event type and how the bird was caught;
- wild or captive status;
- marks on the bird at capture and marks at release (up to 10 fields each);
- status and condition at capture and at release, plus two "status detail" codes;
- moult and up to 10 typed "detail" measurements.

Primary marks can be metal bands, PIT transponders (prefix `PIT`) or web tags (`WEB`). Ring stock (codes `0`, `L`, `T`, `R`, `P`, `U`, `Y`) is kept in the same sheet but ignored on upload. There is no session or effort table.

**Main fields** (data dictionary, Description + Help sheet):

| Field | Format | Required | Meaning |
|---|---|---|---|
| Prefix, Number | text | yes | primary mark |
| Date | `d/mm/yyyy h:mm` | yes | event date and time |
| Date Accuracy | `T` time, `D` day, `M` month, `Y` year, `U` unknown | yes | date precision |
| Banding_scheme | NZNBBS Non-gamebird / Gamebird / Foreign | yes | scheme of the band |
| L3_number/name, Bander_number/name, Other_name, Other_contact | 4-digit text, email | yes / if relevant | band holder, bander or reporter, non-registered person |
| NZNBBS_code | code | spreadsheet only | band life-cycle code (below) |
| Stock_code | `50`–`57` | stock rows only | stock status |
| Event_code | `first-mark-in-hand`, `in-hand`, `sighted-by-person`, `recorded-by-technology` | yes (bird) | event type |
| Capture_code | `1`–`19`, `99` | if relevant | capture method |
| Wild Captive | Wild / Source site / Captivity / Release site | yes (bird) | origin and translocation |
| Common_name, Scientific_name, Species_code | text; 4-digit code | yes (bird) | species (BirdsNZ Checklist 2022) |
| Age, Sex | codes | yes (bird) | see below |
| Region_Code, Locality_general, Locality_description | code, text | yes (bird) | place |
| Latitude, Longitude **or** Easting, Northing + Coordinate system | decimal WGS84, NZTM or NZMG | yes (bird) | coordinates |
| Locality_accuracy | `1`, `10`, `100`, `1000`, `10000`, `100000` m; `0` unknown | optional | precision |
| Colour_band_material/type/fixing_type, Mark_uncertainty, Left_tibia, Left_tarsus, Right_tibia, Right_tarsus, Non_leg_mark_type/id | ×2 (at capture, at release) | if marked | mark configuration (`*` marks the primary mark) |
| Status_code_1/2, Condition_1/2, Status_detail1/2 | codes | yes (bird) | state at capture and at release |
| P1–P10, Moult_notes | 0–5 per primary | optional | primary moult |
| Detail1–10 / Units1–10 / Data1–10 | typed triplets | optional | mass, wing, tail, bill, tarsus (min/max), fat score, brood patch, samples, nest, parents, etc. |
| Project_Name | text | one per upload | registered project |

**Key codes.**

| Concept | Codes |
|---|---|
| Life cycle (`NZNBBS_code`) | `0` stock held, `1` first marking, `2a` resighted without being caught, `2b` recaptured (not re-marked), `2c` technology-assisted retrap, `2d` translocation or rehab release, `3` add/change/remove mark, `C` captive/rehab history, `L` lost/destroyed/training, `T` transferred, `R` returned unused, `P` practice band, `U` used band returned, `X` dead: recovery, `Y` other use, `Z` foreign scheme band |
| Age | `U`, `P` pullus, `J` juvenile, `A` adult, `1-` within first year, `1` one year old, `1+` at least one year, `2-`, `2`, `2+` … up to `10+`; known age in years, `+` = at least, `-` = at most |
| Sex | `U`, `M`, `F`, `MU` probably male, `FU` probably female |
| Capture | `1` by hand, `1a` natural nest, `1b` nest box, `2` hand-net, `3` cannon-net, `4` mist-net, `5` fishing net, `6` noose-mat, `7` clap-trap, `8` whoosh net, `9` Potter trap, `10` drop-trap, `11` funnel trap, `12` leg noose, `13` neck hoop/crook, `14` noose hat / bal-chatri, `15` net gun, `16` cage trap, `17` at feeder, `18` spotlighting, `19` not captured, `99` other |
| Status | `alive`, `dead: recent`, `dead: not recent`, `dead: unspecified`, `dead: taxidermy`, `unknown: bandonly` |
| Condition | `0` good, `1` poor, `2` injured/sick, `3` rehabilitated, `4` artificially reared, `99` other |
| Status detail | about 90 codes: `01`–`05` caught or seen; `10`–`38` causes of death or injury (shot, road, cat, dog, mustelid, predator, poison, starvation …); `40`–`66` breeding status and deaths at colonies; `70`–`78` taken into rehabilitation; `79`–`98` found dead, oiled, fishing by-catch by gear type |
| Non-leg marks | web tag, insertion transponder, flipper band, jess, GPS, TDR, GLS, VHF, other |
| Colour band | material (darvic, acetate, celluloid, …), type (butt, wraparound, engraved flag, …), fixing (glue, solvent, soldered, …) |

**Design notes.** FALCON is the closest existing model to a scheme-neutral design:
- dates carry a precision code;
- locations carry an accuracy class;
- probable sex has its own code;
- ages are numeric with `+`/`-` bounds;
- marks are structured per leg position and recorded both before and after the event;
- alive/dead status, condition and circumstances are separate fields;
- trackers (GLS, GPS) are marks.

Its gaps:
- no catching effort;
- time zone not stated (*unverified*);
- biometrics are free key–value pairs, so methods (e.g. wing chord) are not coded.

**GBIF.** No NZ banding dataset was found by a GBIF dataset search.

**Sources.** DOC, *How to submit banding data*: <https://www.doc.govt.nz/our-work/bird-banding/how-to-submit-banding-data/>; Bander's Data BOX v.FALCON.1g: <https://www.doc.govt.nz/globalassets/documents/our-work/bird-banding/nznbbs-data-spreadsheet.xlsx>; NZNBBS template instructions (April 2018, v6): <https://www.doc.govt.nz/Documents/our-work/bird-banding/nznbbs-template-instructions.pdf>; FALCON: <https://app.birdbanding.doc.govt.nz/>.

## Japan: Japan Bird Banding Scheme (Yamashina Institute)

**Overview.** The Ministry of the Environment commissions the Yamashina Institute for Ornithology to run the scheme. The Bird Migration Research Center (Abiko, Chiba) is the banding centre. Banding ran from 1924 to 1943 and was restarted in 1961. About 3.5 million birds were banded in 1961–2002 with about 20,000 recoveries; about 180,000 birds are banded each year. Rings are inscribed "KANKYOSHO TOKYO JAPAN", in 16 sizes. The data belong to the Ministry. They are released on request, provided detailed site information is not published. Recoveries from the public come in through an online form.

**Submission and record model** (Bird Banding Manual, Japanese, 2010 edition, ch. 7–8):
- Banders submit "original sheets" (band number, date, site, species, age, sex, remarks), a daily log (weather, participants, net opening and round times, number and type of nets), daily and seasonal release totals, and ring and net stock lists. Data typed in by banders arrive on disk; deadlines are 31 July, 15 November or 10 January.
- Sites are registered as a 6-digit **PCODE** (2 digits prefecture + 4 digits site) with name, reading, WGS84 latitude/longitude in degrees and minutes (seconds < 30 rounded down, ≥ 30 up), elevation and habitat class.
- The daily log is an effort record, which Australian CODD and AFRING do not have.

**Key codes.**

| Concept | Codes |
|---|---|
| Re-encounter | `Rp` repeat (same site, < 6 months); `Rt` return (same site, ≥ 6 months; also shorebirds known to have left the country within 6 months); `Rc` recovery (≥ 5 km from the banding site; again `Rc` if retrapped ≥ 6 months after a recovery). New bandings in black ink, re-encounters in red. |
| Age | `A` adult plumage, `J` juvenile plumage (or < 1 year), `1W`/`1S` first winter/summer plumage, `2W`/`2S` second winter/summer, `SA` sub-adult (seabirds, raptors), `U` unknown |
| How aged | `P` plumage, `G` greater-covert spots, `T` tail, `I` iris colour, `S` skull ossification, `O` mouth colour / tongue spots |
| Sex | `M` (♂), `F` (♀), `U`, `M?`, `F?` |
| How sexed | `P` plumage, `B` brood patch, `C` cloaca, `M` measurements |
| Recovery: ring checked | `O` confirmed (ring, photo or rubbing), `X` not confirmed |
| Recovery: dead (`×`) | `×cat` cat, `×cr` crow, `×tr` traffic, `×cls` collision with glass etc., `×pry` raptor, `×car` carnivore, `×fx` fox, `×fn` fishing net, `×fl` long-line / drift-net by-catch; state of body `×fr` fresh, `×dc` decomposed, `×sk` skeleton |
| Recovery: killed by people (`+`) | `+gun` shooting, `+net` netting, `+trp` trapping |
| Recovery: alive | `V` released with ring, `( )` ring removed and released, `Vm` ring number read from photographs, `y` died in care, `?` method unknown |

Biometrics and moult go as free text in the remarks column (e.g. `PW 1-4=0,5-9=4`). Colour marks, transmitters (`PTT…`), photos and deaths are also noted there.

**Design notes.**
- Re-encounter types are defined by time (6 months) and distance (5 km). A neutral package should store dates and coordinates and derive repeat / return / recovery from them, not store the class.
- Plumage-based age codes (`1W`, `2S`) map to EURING calendar years only for temperate migrants.

**Sources.** Yamashina Institute, Birds and rings: <https://www.yamashina.or.jp/hp/english/banding/birds_rings.html>; data use: <https://yamashina.or.jp/hp/ashiwa/data_riyou.html>; recovery report form: <https://www.yamashina.or.jp/hp/ashiwaform/en/>; Biodiversity Center of Japan, Bird Banding reports and manual: <https://www.biodic.go.jp/banding_en/banding/report.html>, manual PDF <https://www.biodic.go.jp/banding_en/banding/pdf/banding_manual.pdf>; Web-GIS atlas: <https://www.biodic.go.jp/birdRinging_en/index.html>.

## Brazil: CEMAVE / Sistema Nacional de Anilhamento (SNA)

**Overview.** CEMAVE, ICMBio's research centre for wild birds, coordinates the national ringing system (SNA). It registers banders, approves projects, issues rings, processes ringing data and handles recoveries. Rules are in Instrução Normativa ICMBio nº 07/2021, which also governs access to and use of the data. Banders are registered in categories Júnior, Pleno, Sênior and Instrutor. Ringing is project-based and needs a capture authorisation (SISBio). Rings carry a size letter + serial number. Shorebird flags follow the Pan American Shorebird Program (PASP): dark blue flags for Brazil, with a blue ring (Brazil) or orange ring (Paraguay).

**Submission.** The online system SNA.Net is "temporarily unavailable". Reports are emailed as a CSV template. CEMAVE keeps them but cannot load them for now.

| Template | Columns |
|---|---|
| Ringing report (`relatorio_anilhamento_modelo_atualizado.csv`) | Nº Projeto; Localidade; Município; UF; Latitude; Longitude; Código da Anilha; Número da Anilha; Espécie; Código da Idade; Código do Sexo; Data; Diâmetro do Tarso; Observações |
| Recovery / recapture (`recuperacao_modelo_atualizado.xlsx`) | COD ANILHA; NUM ANILHA; DATA RECUPERAÇÃO; LOCALIDADE; MUNICÍPIO; UF; LATITUDE; LONGITUDE; INSTRUMENTO DE CAPTURA; ESTADO ATUAL DA AVE; ANILHA FOI RETIRADA?; OBS; RECUPERADOR; EMAIL RECUPERADOR |

The recovery workbook also contains an example field sheet (`AS1`) with columns for point, campaign, status, ring letter and number, species, guild, age (`A`, `J`), sex (`M`, `F`, `I`), plumage, moult of remiges, rectrices and body, wing, tail, tarsus length and width, culmen (total, partial, width), mass, bag mass and time. This is one project's own format, not the national standard.

**Design notes.**
- Ringing and recoveries are kept in separate templates.
- The ring is split into a size code and a number.
- Tarsus diameter is recorded, to check ring size.
- Age and sex code lists are in the *Manual de Anilhamento de Aves Silvestres* (3rd ed.); they could not be checked (*unverified*).

**Sources.** ICMBio, SNA page and templates: <https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/aves-silvestres/destaques/sistema-nacional-anilhamento>; IN 07/2021: <https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/aves-silvestres/destaques/sistema-nacional-anilhamento/in_sna_07_2021.pdf>; report template: <https://www.gov.br/icmbio/pt-br/assuntos/centros-de-pesquisa/aves-silvestres/destaques/sistema-nacional-anilhamento/relatorio_anilhamento_modelo_atualizado.csv>; PASP marking protocol: <https://www.shorebirdplan.org/wp-content/uploads/2016/08/PASP-Marking-Protocol-April-2016.pdf>.

## India: Bombay Natural History Society (BNHS)

**Overview.** BNHS issues rings for India and keeps the national ringing records, which go back to 1929. Between 500,000 and 700,000 birds have been ringed (sources differ), with about 3,000 recoveries from 29 countries. These were compiled in the *Indian Bird Migration Atlas* (BNHS, 2018). Most historical data are on paper schedules. A citizen-science project (BNHS–SEVA) had scanned 20,000 sheets and entered about 120,000 birds of more than 450 species. A 2015 paper noted that India has no database comparable to the EURING Data Bank. Data format and codes: *unverified*.

**Sources.** BNHS blog, digitisation project: <https://blog.bnhs.org/bnhs-and-citizens-come-together-to-unravel-the-mysteries-of-bird-migration-a-bnhs-seva-initiative/>; Buner et al. 2015, 2016 (ringing capacity building, Himachal Pradesh): <https://gwct.org.uk/research/scientific-publications/2010-19/2015/buner2015/>, <https://www.gwct.org.uk/research/scientific-publications/2010-19/2016/buner2016>.

## China: National Bird Banding Center

**Overview.** The National Bird Banding Center of China, at the Chinese Academy of Forestry, was set up in 1982. It is reported to have marked more than four million birds since the early 1980s. Records are linked to the band number and registered in a national database that is "shared around the world" (press report). No public data format, code list or online database was found. Cross-border recoveries between China and Japan are shown in Japan's Web-GIS atlas.

**Sources.** China Daily, 27 April 2024: <https://www.chinadaily.com.cn/a/202404/27/WS662c66b2a31082fc043c459e.html>; Avian Research review (2025): <https://www.sciopen.com/article/10.1016/j.avrs.2025.100329>.

## North America

See the [North America (BBL / BBO)]({{ '/schemes/north-america/' | relative_url }}) page.

## Cross-scheme initiatives

| Initiative | What it does for ringing data | Source |
|---|---|---|
| **EURING** exchange code and EURING Data Bank | The only formal exchange format between schemes (European). Other schemes have no published mapping to it; AFRING, ABBBS and FALCON use their own codes. See [EURING]({{ '/schemes/euring/' | relative_url }}). | <https://euring.org/> |
| **AFRING** | One database and portal for SAFRING, RSEA and other African ringers; common Excel template, no exchange format. | [AFRING page]({{ '/schemes/afring/' | relative_url }}) |
| **Movebank** | Lists "bird ring" among location sensor types and has attributes `animal ring ID` (number or colour pattern of a band) and `animal marker ID` (other marks). No dedicated model for recaptures or resightings. | <https://www.movebank.org/cms/movebank-content/mb-data-model>, <https://www.movebank.org/cms/movebank-content/movebank-attribute-dictionary>, <https://vocab.nerc.ac.uk/collection/MVB/current/MVB000022/1> |
| **Colour-mark registries** | Colour-mark combinations are coordinated per flyway: EAAFP leg-flag protocol (Australia, Asia), PASP (Americas), and in Europe cr-birding.org (used by apps such as BirdRing). | ABBBS band design page; PASP protocol; <https://apps.apple.com/us/app/birdring/id1439768064> |
| **GBIF** | Ringing data are published as Occurrence (scheme subsets: SAFRING, ABBBS Antarctic; European: TIPU Finland, Polish rings, SEO Spain) or Sampling-event datasets (projects). There is no ringing-specific extension. See [GBIF and Darwin Core]({{ '/schemes/gbif/' | relative_url }}). | <https://www.gbif.org/dataset/search?q=ringing> |

## What these schemes add to a scheme-neutral design

- **Date precision** (FALCON `T/D/M/Y/U`) and **location accuracy** (FALCON 1 m … 100 km) are needed for historical and public reports.
- **Status (alive/dead) ≠ condition ≠ circumstances ≠ band action.** ABBBS, FALCON and Japan each separate at least two of these. AFRING mixes them in `Code` and `Cond`.
- **Marks before and after an event** (FALCON) are the only way to record changes of colour combination, flags and trackers without free text.
- **Age bounds** (`1+`, `2-`) appear in ABBBS and FALCON. They map to EURING calendar-year codes better than plumage classes (AFRING, Japan) do. Keep plumage codes and age bounds as separate concepts.
- **Probable sex** exists in AFRING, FALCON and Japan but not in ABBBS or EURING.
- **Sites as a registered table** (ABBBS Locode, Japan PCODE, AFRING gazetteer) point to a separate sites resource.
- **Effort** is recorded only in Japan's daily log and in project data (Brazil campaigns). The national formats themselves carry none.
- **Species codes** differ everywhere: AFRING/SAFRING numbers, CAVS, NZ 4-digit codes, Japanese and Brazilian names. A scientific name plus checklist version is the only common key.
