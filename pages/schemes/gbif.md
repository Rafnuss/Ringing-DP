---
title: GBIF and Darwin Core
permalink: /schemes/gbif/
---

Reference notes on how a Ringing DP can be published to the [Global Biodiversity Information Facility (GBIF)](https://www.gbif.org). The page covers four things: how Camtrap DP, the model for Ringing DP, became GBIF-compatible; the new Darwin Core Data Package (DwC-DP); how ringing data are published on GBIF today; and the vocabularies and taxonomic identifiers that matter. It ends with a recommended field-level mapping and a publishing route.

{:.alert .alert-info}
Facts were checked on 17 December 2026 against the GBIF API (`api.gbif.org/v1`), the GBIF extension and data-package registries (`rs.gbif.org`), the DwC-DP schemas on `rs.tdwg.org`, the NERC Vocabulary Server and the documentation linked under [Sources](#sources). Points that could not be checked against a primary source are marked **unverified**.

## 1. How Camtrap DP became GBIF-compatible

Camtrap DP is a Frictionless Data Package for camera-trap data, maintained by the TDWG Machine Observations Interest Group (MOBS) [[1]](#sources). It reaches GBIF by two routes.

**Route A: direct upload to the IPT.** Version 3 of the GBIF Integrated Publishing Toolkit (IPT), released in February 2024, was the first to accept Frictionless Data Packages. Camtrap DP was the first package it supported [[2]](#sources). The publisher uploads the Camtrap DP as exported by the camera-trap platform (Agouti, Trapper, Wildlife Insights…) and the IPT runs checks before publishing [[3]](#sources). GBIF lists the packages an IPT accepts at [`rs.gbif.org/data-packages/`](https://rs.gbif.org/data-packages/). On 2026-12-17 the list held two: `camtrap-dp` 1.0 (tables `deployments`, `media`, `observations`) and `coldp` 1.1 (Catalogue of Life Data Package, 16 tables). **DwC-DP was not in it yet.**

**Route B: conversion to Darwin Core.** GBIF still indexes Darwin Core records. A published Camtrap DP is converted to a Darwin Core Archive (DwC-A) with the R package [`camtrapdp`](https://inbo.github.io/camtrapdp/) (INBO), function `write_dwc()`. GBIF uses the same package on its side [[3]](#sources). The mapping [[4]](#sources):

| Camtrap DP | Darwin Core | Notes |
|---|---|---|
| package metadata | EML (`write_eml()`), `datasetID`, `datasetName`, `license`, `rightsHolder`, `collectionCode` | the licence with scope `data` becomes `dcterms:license`; the one with scope `media` becomes `dcterms:rights` in the media extension |
| `deployments` | `parentEventID` = `deploymentID`; location, habitat; `samplingProtocol`; deployment duration in `samplingEffort` | the deployment is the sampling event |
| `observations` | **Occurrence core**, one row per observation: `occurrenceID` = `observationID`, `eventID`, `eventDate` (the event interval) | only `observationType = animal`; humans, blanks and vehicles are dropped |
| `media` | **Audubon Media Description** extension (`multimedia.csv`), linked to the occurrence | a file is repeated once per occurrence it shows |
| `gbifIngestion.observationLevel` | picks event-level or media-level observations | avoids publishing the same animal twice |

Three points matter for Ringing DP:

1. **The DP is the master copy and the DwC-A is derived from it.** A tested converter, one per standard and maintained with it, does the mapping. Publishers never map fields by hand in the IPT; the IPT mapping screen is the fallback for legacy data [[3]](#sources).
2. **Occurrence core, not Event core.** `write_dwc()` writes an Occurrence core with `eventID`/`parentEventID` columns. It does not write a separate event table. Effort goes in the free-text `samplingEffort`.
3. **Some information is lost.** For example, Camtrap DP's `classificationProbability` has no Darwin Core equivalent [[3]](#sources). Keeping the DP as the archived source avoids that loss.

A second precedent from the same group is the R package [`movepub`](https://inbo.github.io/movepub/) for Movebank tracking data. Its `write_dwc()` writes an Occurrence core plus an Extended MeasurementOrFact (eMoF) file [[5]](#sources). Each animal–tag deployment is a parent event. Under it sit a "tag attachment" HumanObservation, which is effectively the capture, carrying sex and life stage, and hourly GPS MachineObservations. Sex and life stage are also written to eMoF with OBIS vocabulary terms. A colour-ring resighting dataset by INBO on GBIF does the same (see §3).

## 2. Darwin Core Data Package (DwC-DP)

**Status.** TDWG ratified the *Darwin Core Conceptual Model* and the *Darwin Core Data Package Guide* as additions to the Darwin Core standard on 2026-05-26 (announced 2026-06-23) [[6]](#sources). The guide [[7]](#sources) is at `dwc.tdwg.org/dp/` (current version 2026-10-13). A DwC-DP is a Frictionless Data Package whose `datapackage.json` declares `"profile": "https://rs.tdwg.org/dwc-dp/1.0/dwc-dp-profile.json"`. Its tables use the schemas at `https://rs.tdwg.org/dwc-dp/1.0/table-schemas/`. GBIF lists "a GBIF implementation of the Data Package Guide" as the next step [[6]](#sources). GBIF's 2026 work programme covers infrastructure for event-centric data in both DwC-A and DwC-DP [[8]](#sources). A DwC-DP test IPT exists (`dwcdp-ipt.gbif-test.org`) [[9]](#sources). Production IPT and GBIF.org did not accept DwC-DP on 2026-12-17 (it is absent from `rs.gbif.org/data-packages/`). The date of production support is **unverified**.

**Tables.** The profile reserves 83 table names. The core classes are:

`event`, `occurrence`, `organism`, `identification`, `material`, `media`, `agent`, `protocol`, `survey`, `survey-target`, `organism-interaction`, `organism-relationship`, `resource-relationship`, `nucleotide-sequence`, `nucleotide-analysis`, `molecular-protocol`, `chronometric-age`, `geological-context`, `bibliographic-resource`, `provenance`, `usage-policy`

There are also join tables (`*-agent-role`, `*-identifier`, `*-media`, `*-protocol`, `*-reference`), assertion tables (`event-assertion`, `occurrence-assertion`, `organism-assertion`, `material-assertion`, `media-assertion`, `survey-assertion`, …) and the identification tables `identification-taxon` and `identification-agent-role`.

**Tables a ringing dataset would use** (field lists read from the 1.0 table schemas):

| DwC-DP table | Ringing content | Key fields |
|---|---|---|
| `event` | the ringing session; optionally a parent event for the site or the project | `eventID`, `parentEvent_fk`, `eventType`, `eventDate`, `eventTime`, `locationID`, `decimalLatitude`/`decimalLongitude`, `coordinateUncertaintyInMeters`, `habitat`, `reportedWeather`, `eventDurationValue`/`Unit`, `recordedBy_fk` |
| `survey` | effort and scope of the session (the Humboldt terms) | `event_fk`, `samplingProtocol`, `sampleSizeValue`/`Unit`, `samplingEffortValue`/`Unit`, `isAbsenceReported`, `hasNonTargetTaxa`, `protocolNames` |
| `occurrence` | one capture or encounter of one bird | `occurrenceID`, `event_fk`, `organism_fk`, `organismID`, `sex`, `lifeStage`, `reproductiveCondition`, `vitality`, `behavior`, `occurrenceStatus`, `organismQuantity`, `scientificName`, `taxonID`, `identifiedBy_fk` |
| `organism` | **the individual bird**, one row per bird across all its captures | `organism_pk`, `organismID`, `organismScope` (e.g. "multicellular organism"), `organismName`, `causeOfDeath`, `organismRemarks` |
| `organism-identifier` | every mark the bird carries: metal ring, replacement ring, colour-ring combination, flag, PIT tag, geolocator | `organism_fk`, `identifier`, `identifierType` (+ IRI/source) |
| `organism-relationship` | parent–offspring for broods, mates | `subjectOrganism_fk`, `relationshipType`, `relatedOrganism_fk` |
| `occurrence-assertion` | biometrics and scores: wing, mass, fat, muscle, moult, brood patch, verbatim age code | `occurrence_fk`, `assertionType` (+`IRI`, `Source`), `assertionValue` (+`IRI`), `assertionUnit` (+`IRI`), `assertionBy_fk`, `assertionProtocol_fk`, `assertionRemarks` |
| `organism-assertion` | facts about the bird that do not change between captures (e.g. year of hatching, if known from a pullus ring) | as above, with `organism_fk` |
| `agent`, `occurrence-agent-role` | ringers, scribes, the ringing group | `agentID` (ORCID where available), role |
| `protocol` | catching methods; measurement methods (wing method, fat scale, moult score system) | `protocolID`, `protocolName`, `protocolDescription` |
| `media`, `occurrence-media` | photos of birds in the hand | |

For ringing data, DwC-DP's main advance over DwC-A is that the **individual bird becomes a first-class entity** (`organism`) with its own identifiers (`organism-identifier`). The ring number no longer has to stand in for the bird. A bird that is re-ringed or later gets colour rings keeps one `organismID`. In DwC-A, `organismID` is only a repeated column on each occurrence.

## 3. Ringing data on GBIF today (classic DwC-A)

### 3.1 What datasets exist

GBIF dataset searches (`q=bird ringing`, `bird banding`, `ringing station`, `recapture`, `baguage`, `anillamiento`, `ringmerk`, `EURING`, `SAFRING`, `constant effort`) found about 45 ringing or banding datasets. Each row below was checked with the occurrence API: one record sampled, plus facets on `dwcaExtension`, `lifeStage`, `sex` and `organismId`.

| Dataset (publisher) | GBIF key / DOI | Records | Type | Extensions | Retraps / individual | Notes |
|---|---|---|---|---|---|---|
| A Rocha Kenya bird ringing data, Arabuko-Sokoke & Gede (A Rocha Kenya, via NMK IPT) | `9cabc8a4-884e-45ff-92c2-84d4c9c7d368` / [10.15468/wbewem](https://doi.org/10.15468/wbewem) | 2,812 | Event core | none | no `organismID`; ring only inside `occurrenceID` (`K58415_41796`) | `eventID` `ARKring.818`, `samplingEffort` "6 hours 15 minutes" (text), `locationID`, `habitat`, `eventRemarks` = weather; no sex/age; `taxonID` = local species number |
| Bird Ringing Data of the Taita Hills Forests 1996–2016 (NMK) | `1123ca36-1d89-4b36-b398-3b2931fcfcb2` / [10.15468/96cup5](https://doi.org/10.15468/96cup5) | 26,360 | Event core | none | none | `sampleSizeValue` 63, `sampleSizeUnit` "meters mistnet" |
| Bird Ringing Data, Tosso, Nigeria (A Rocha Kenya) | `30a32930-9099-4ac6-a22a-0c6ac4e81828` / [10.15468/snearh](https://doi.org/10.15468/snearh) | 46 | Event core | none | none | `sampleSizeValue` 3.683 "Kilometre" (net length), `samplingEffort` "5 hours" |
| APLORI Bird Ringing Data, Cross River State (APLORI) | `89d49375-018a-4c3c-abd6-799a48387810` / [10.15468/t7r6k6](https://doi.org/10.15468/t7r6k6) | 2,037 | Event core | none | ring encoded in `parentEventID` (`APLORI:AP88935:2016`) | event hierarchy misused as an individual key |
| Other NMK ringing datasets (Arabuko-Sokoke, Kenyan coastal forests, Lower Tana) | `2d9bd0c1-…`, `9fcd976d-…`, `97e238ac-…` | 2–3k each | Event core | none | none | same template as Taita |
| PPBio understorey-bird monitoring, Ducke (INPA, Brazil) | `8ef2b50d-9774-4da3-aeb4-18bd42a232c1` / [10.71819/ahbgok](https://doi.org/10.71819/ahbgok) | 2,485 | Event core | none | **`organismID`** = band (`D147101`); "nr" for unbanded | `occurrenceRemarks` "first time of individual capture" |
| Un poco del Chocó ringing stations, Ecuador (MoSI protocol) | `5030625e-6fbf-4c45-8ca5-9fe30d6de2f2` / [10.60545/v1ncdl](https://doi.org/10.60545/v1ncdl) | 4,377 | Occurrence core with `eventID` | **eMoF** | – | `samplingEffort` "60.2 net hours"; eMoF for wing, tail, mass, fat, body and flight moult, feather wear, with `measurementMethod` naming the MoSI scale; `basisOfRecord` LivingSpecimen; no `measurementTypeID` |
| Anillamiento de Aves en Colombia 2018–2023 (SELVA) | `9407c83f-8690-4965-b4fb-48e8911d9430` / [10.15472/t6ihap](https://doi.org/10.15472/t6ihap) | 5,581 | Occurrence | **eMoF**, Permit | `organismID` = band | wing chord and mass in eMoF, no IRIs |
| Vogeltrekstation (NL) – biometrics of ringed birds | `6efaa343-80d2-4581-866a-eaa27bf5e352` / [10.15468/67jkct](https://doi.org/10.15468/67jkct) | 3.85 M | Occurrence | MeasurementOrFact | **`organismID`** (up to 57 occurrences per bird) | `measurementType` "wing.length", "mass"; no IRIs |
| CR-Birding – large gulls, colour rings (INBO) | `cfc4cc99-1c4f-42df-89c5-41b632d3fb63` / [10.15468/6zdvsv](https://doi.org/10.15468/6zdvsv) | 198k | Occurrence | **eMoF with NERC IRIs** | **`organismID`**; `parentEventID` = bird + ring event; `samplingProtocol` "resighting" | eMoF `measurementTypeID` P01 `LSTAGE01` / `ENTSEX01`, `measurementValueID` S10; WoRMS `scientificNameID` |
| Ringing or Bird Recapture (ICNF, Portugal) | `8ea87d00-f94e-4221-8f2f-2e9150132361` / [10.15468/4fhcd5](https://doi.org/10.15468/4fhcd5) | 428k | Occurrence | none | **`organismID`** = ring | EURING codes in `dynamicProperties` (JSON) and `occurrenceRemarks`; `taxonID` "Euring ID:5880" |
| Operation Baltic; Historical Polish rings (Univ. Gdańsk, MIZ PAN) | `323d7447-…` / [10.15468/4mc65a](https://doi.org/10.15468/4mc65a); `1066dc76-…` / [10.15468/2jbra3](https://doi.org/10.15468/2jbra3) | 0.4 M; 1.6 M | Occurrence | none | `organismID` = ring | |
| Bird ringing and recovery database TIPU (Finnish Museum of Natural History) | `292a71df-588b-48fa-9ab5-29ae868ba88c` / [10.15468/kht1r3](https://doi.org/10.15468/kht1r3) | 16 M | Occurrence | none | – | `eventID` "…#Gathering", `occurrenceID` "…#Unit" (FinBIF model); lifeStage Adult/Juvenile |
| Bird Ringing Centre in Sweden (NRM) | `4f70108a-dda7-4e8b-8298-babaee5182c3` / [10.15468/cghs8p](https://doi.org/10.15468/cghs8p) | 9.9 M | Occurrence | none | – | minimal fields |
| SEO/BirdLife ringing (Spain); Aranzadi ring-recovery data | `f06fef3c-…` / [10.15470/1byo33](https://doi.org/10.15470/1byo33); `52f2051b-…` / [10.15470/gprffz](https://doi.org/10.15470/gprffz) | 9.4 M; 0.5 M | Occurrence | none | – | Aranzadi puts EURING condition/circumstances in `dynamicProperties` |
| CRBPO French ringing database (PatriNat) | `7d539268-815c-4ebd-bb42-70f5039d4c60` / [10.15468/yf8wjf](https://doi.org/10.15468/yf8wjf) | 2.2 M | Occurrence | none | – | `eventID` = `occurrenceID` |
| SAFRING Historical Bird Ringing Records 2005–2009 (SANBI / ADU) | `b4ae1720-1431-49ee-bfeb-8146fc42b1a3` / [10.15468/jclwaz](https://doi.org/10.15468/jclwaz) | 2.16 M | Occurrence | none | ring only inside `occurrenceID`/`catalogNumber` (`D50689-2008-12-12-1`) | lifeStage, sex filled; `samplingProtocol` "Ringing methods - various" |
| CIBIO Bird Ringing Database across several African countries | `8efcc772-3983-43ff-90b0-838a0491ac25` / [10.15468/qgfkp2](https://doi.org/10.15468/qgfkp2) | 10.8k | Occurrence | none | ring inside `dynamicProperties` | **all biometrics as JSON in `dynamicProperties`** (an anti-pattern: GBIF does not index it) |
| USGS Bird Banding Lab – US State Centroid 1960–2010 | `721a99a4-71f4-4466-b346-83c367889238` / [10.15468/vjeyea](https://doi.org/10.15468/vjeyea) | 14 M | Occurrence | none | – | locations generalised to state centroids; ITIS `scientificNameID` |
| ABBBS banding records, Australian Antarctic Territory (AADC) | `95ddbdfa-f762-11e1-a439-00145eb45e9a` / [10.15468/eqauxe](https://doi.org/10.15468/eqauxe) | 13.6k | Occurrence | none | – | WoRMS `scientificNameID` |
| Revtangen Bird Observatory 1936–2018 (Museum Stavanger) | `c2c4566c-966a-4efe-a986-a59c459ef4e1` / [10.15468/fixwcn](https://doi.org/10.15468/fixwcn) | 79k | Occurrence | none | – | `basisOfRecord` LivingSpecimen |
| University of Belize banding datasets (several) | e.g. `ce2b145f-fb21-4fd4-9b51-48cddb3592aa` / [10.15468/ym28w2](https://doi.org/10.15468/ym28w2) | 3.7k | Occurrence | none | – | |

Not found on GBIF with these searches: the EURING Data Bank, BTO ringing, the Swiss Ornithological Institute (Vogelwarte) ringing data, MAPS (Institute for Bird Populations), the Ngulia ringing data and the national ABBBS database. The BBL is present only as the state-centroid extract above. This is a search result, not proof of absence (**unverified**).

### 3.2 Patterns and current best practice

What the published datasets show:

1. **Occurrence core is the norm** for national schemes, which publish one row per encounter without effort. **Event core** is used by station or project datasets that know their sessions: the NMK/A Rocha IPT template, APLORI and PPBio. Every one of these puts effort in free text or in `sampleSizeValue`/`sampleSizeUnit` with a free-text unit ("meters mistnet", "Kilometre").
2. **Retraps.** Only about a third of the datasets checked fill `organismID`. Those that do (Vogeltrekstation, ICNF, Gdańsk, SELVA, PPBio, INBO) put the ring number there, and each encounter is its own occurrence. The others hide the ring inside `occurrenceID`, `catalogNumber`, `parentEventID` or `dynamicProperties`. In those datasets a retrap cannot be linked to its first capture through GBIF.
3. **Biometrics.** Most datasets drop them. Three use eMoF or MoF with free-text `measurementType`. One (INBO) uses NERC IRIs. One (CIBIO) uses `dynamicProperties`, which GBIF does not index.
4. **Age.** Scheme age codes are mostly lost. Some datasets reduce them to GBIF `lifeStage` values (Adult, Juvenile, Immature, Subadult, Nestling, Chick). Two (ICNF, Aranzadi) keep the EURING code in `dynamicProperties`.
5. **No dataset uses `ResourceRelationship`** among those checked; it does not show in the GBIF occurrence API, so this is **unverified**. `organismID` alone is how ringing datasets link encounters of one bird.

The recommended classic structure, consistent with GBIF's sampling-event guidance [[10]](#sources), the Humboldt Extension (ratified by TDWG on 2024-02-28 and registered in GBIF as `eco/humboldt_2025-07-10`) [[11]](#sources) and the OBIS eMoF pattern [[12]](#sources), is:

```
event.txt                 Event core: one row per ringing session (optionally parent rows per site/project)
humboldt.txt              Humboldt extension: effort (net-metre-hours), duration, target scope (eco:)
occurrence.txt            Occurrence extension: one row per capture/encounter, organismID = bird
extendedmeasurementorfact.txt   eMoF: coreid = eventID, occurrenceID = capture; biometrics + scores
resourcerelationship.txt  optional: links to tags (Movebank / GeoLocator DP), colour-ring resightings
eml.xml, meta.xml
```

The OBIS eMoF extension (`rs.gbif.org/extension/obis/extended_measurement_or_fact_2023-08-28.xml`) is made for this. It attaches to the Event core but carries an `occurrenceID` column, so one measurement links to one capture. It also has `measurementTypeID`, `measurementValueID` and `measurementUnitID` for vocabulary IRIs. GBIF lists the 2025 Darwin Core MeasurementOrFact extension too (`dwc/measurements_or_facts_2025-07-10`). Whether that one carries `occurrenceID` and the `…ID` IRI columns was not checked (**unverified**), so the OBIS eMoF is the safe choice.

## 4. Vocabularies

### 4.1 GBIF vocabulary server

GBIF interprets these Darwin Core terms against its vocabulary server (`api.gbif.org/v1/vocabularies/<name>/concepts`). The values below were checked on 2026-12-17:

| Term | GBIF vocabulary | Concepts relevant to ringing |
|---|---|---|
| `lifeStage` | `LifeStage` (39 concepts) | `Nestling`, `Chick`, `Fledgling`, `Juvenile`, `Immature`, `Subadult`, `Adult`, `Unknown` |
| `sex` | `Sex` (5) | `Male`, `Female`, `Indeterminate` (examined, not determinable), `Mixed`, `Other` |
| `occurrenceStatus` | `OccurrenceStatus` | `Detected` / `Present` |
| `establishmentMeans` | `EstablishmentMeans` | `native`, `introduced`, `vagrant`, `uncertain` |
| `degreeOfEstablishment` | `DegreeOfEstablishment` | `native`, `captive`, `released` (rehabilitated birds) |
| `eventType` | `eventType` | `Project`, `Survey`, `SubSurvey`, `SiteVisit`, `Sample`, `Observation` |
| `basisOfRecord` | `BasisOfRecord` | `HumanObservation` (most ringing datasets); `LivingSpecimen` is used by two (Revtangen, Un poco del Chocó), but a ringed wild bird is not a specimen held in a collection, so use `HumanObservation` |

The Darwin Core Occurrence core (version 2025-07-10) also has `vitality` (alive/dead) and `causeOfDeath`, which fit dead recoveries. GBIF has no controlled vocabulary for them yet (no `Vitality` vocabulary on the server).

The GBIF `LifeStage` vocabulary has no calendar-year concepts (EURING ages 3, 4, 5, 6…). These ages cannot be mapped to `lifeStage` without losing meaning (see the [crosswalk]({{ '/crosswalk/' | relative_url }})). Put the verbatim scheme age in eMoF and fill `lifeStage` only when the scheme code names a life stage: pullus → `Nestling`; juvenile plumage → `Juvenile`; RSEA immature → `Immature`; RSEA sub-adult → `Subadult`; full adult → `Adult`.

### 4.2 NERC Vocabulary Server (BODC P01, P06, S10/S11) and OBIS

OBIS recommends BODC P01 for `measurementTypeID`, P06 for `measurementUnitID` and S10/S11 for sex and life-stage values [[12]](#sources). Codes found by SPARQL on `vocab.nerc.ac.uk/sparql` and resolved on 2026-12-17:

| Ringing measurement | `measurementTypeID` | Label |
|---|---|---|
| wing length | `http://vocab.nerc.ac.uk/collection/P01/current/SPWLXX01/` | Length of biological entity specified elsewhere [Subcomponent: wings] |
| mass | `…/P01/current/SPWGXX01/` | Wet weight of biological entity specified elsewhere |
| tarsus | `…/P01/current/SPTLXX01/` | Length … [Subcomponent: tarsus] |
| bill (culmen) | `…/P01/current/SPCLXX01/` | Length … [Subcomponent: culmen] |
| head (head-bill) | `…/P01/current/SPHLXX01/` | Length … [Subcomponent: head] |
| tail | `…/P01/current/TAILEN01/` | Length (total length) … [Subcomponent: tail] |
| life stage | `…/P01/current/LSTAGE01/` | Development stage of biological entity specified elsewhere |
| sex | `…/P01/current/ENTSEX01/` | Sex of biological entity specified elsewhere |
| units | `…/P06/current/UXMM/` millimetres; `…/P06/current/UGRM/` grams | |
| sex values (S10) | `S102` female, `S103` male, `S105` indeterminate, `S104` not specified | |
| life-stage values (S11) | `S1116` adult, `S1127` juvenile, `S1171` immature, `S120` sub-adult | no S11 concept for nestling/pullus was found (**unverified**) |

P01 has **no concepts for fat score, pectoral muscle score, moult score, brood patch or cloacal protuberance**. Its wing concept says nothing about the measurement method (maximum chord, flattened, natural): that goes in `measurementMethod`, which Ringing DP already holds in its `*_method` fields. For terms with no P01 concept, Ringing DP should publish its own stable term IRIs (one per field, e.g. its table-page anchors). It could also propose new P01 terms to BODC through the OBIS vocabulary request process (**unverified**: the request route was not checked).

### 4.3 Movebank attribute dictionary (NERC collection MVB)

The Movebank attribute dictionary is published as NERC collection `MVB`, with resolvable IRIs. Movebank uses it for reference data, and `movepub` maps it to Darwin Core [[5]](#sources). Terms relevant to ringing:

| Concept | MVB IRI |
|---|---|
| animal ring ID | `http://vocab.nerc.ac.uk/collection/MVB/current/MVB000022/` |
| animal marker ID (e.g. colour rings) | `…/MVB000341/` |
| animal ID | `…/MVB000016/` |
| animal life stage / exact / age | `…/MVB000018/`, `…/MVB000524/`, `…/MVB000520/` |
| animal sex | `…/MVB000023/` |
| animal mass | `…/MVB000019/` |
| animal reproductive condition | `…/MVB000021/` |
| body condition | `…/MVB000527/` |
| capture method / timestamp / handling time / latitude / longitude | `…/MVB000397/`, `…/MVB000352/`, `…/MVB000349/`, `…/MVB000350/`, `…/MVB000351/` |
| tag ID / tag mass / attachment body part | `…/MVB000181/`, `…/MVB000184/`, `…/MVB000395/` |

These are useful as `skos:exactMatch`/`closeMatch` targets in the Ringing DP schemas, beside the Darwin Core terms. They also give a clean bridge to GeoLocator DP and Movebank for tagged birds.

### 4.4 TDWG groups

No TDWG group deals specifically with bird ringing or animal marks (**unverified**, from web search). The closest are:

- **Machine Observations Interest Group (MOBS)** [[13]](#sources). It maintains Camtrap DP and reviewed the Movebank → Darwin Core mapping (MOVE2GBIF).
- **Humboldt Extension Task Group.** Its effort and inventory terms are now in DwC-DP's `survey` table.
- **Darwin Core Maintenance Group.** It owns `organismID`, `vitality`, `causeOfDeath` and the DwC-DP organism and assertion tables.

A Ringing DP could become a MOBS or Darwin Core community profile, the way Camtrap DP did.

## 5. Taxonomy: Avibase IDs

**What an Avibase ID is.** Avibase (Lepage et al. 2014 [[14]](#sources), Birds Canada) identifies **taxonomic concepts**, not names. A concept is one circumscription (species, subspecies or group) "sec." a given checklist. All congruent concepts across checklists share one ID. The ID is a random 16-character hexadecimal key, e.g. `240E33900CE34D44` (House Sparrow, Wikidata P2026). The eBird/Clements checklist publishes the first 8 characters with a prefix, e.g. `avibase-8E1F2B45`, in its `taxon_concept_id` column, first included in v2023 [[15]](#sources). The resolver is `https://avibase.bsc-eoc.org/species.jsp?avibaseid=<ID>`, which takes 8- or 16-character IDs (Wikidata format constraint `([A-Z0-9]{8}|[A-Z0-9]{16})`) [[16]](#sources).

**Stability.** A change of genus or spelling does **not** change the ID. A split, a lump or a change of circumscription **does** create a new concept ID, because the meaning of the name changed. Clements gives the example of American Crow after a lump: `avibase-9E9F2476` → `avibase-69544B59` [[15]](#sources). This makes the Avibase ID the right key for ringing data spanning decades. A record coded as "Turdus merula sec. 1990" keeps its meaning after later splits, and Avibase can tell which current concepts it overlaps.

**Linking to other taxonomies.** Avibase pages list the same concept in Clements/eBird, IOC, HBW/BirdLife, Howard & Moore, Peters and regional checklists. In 2026, the Clements CSV carries `taxon_concept_id`. Whether the October 2024 and 2025 releases still include it is **unverified**: the 2024 release notes say it was "to be included in a future update". The IOC list is on GBIF as checklist `c696e5ee-9088-4d11-bdae-ab88daffab78` ([10.48580/d4g8](https://doi.org/10.48580/d4g8)) and Clements as `47f16512-bf31-410f-b272-d151c996b2f6` ([10.15468/3jnxf3](https://doi.org/10.15468/3jnxf3), last updated 2021). Both use numeric `taxonID`s, not Avibase IDs. Catalogue of Life uses both as sources; in the COL 2026 base release, *Turdus merula* comes from ITIS (source 2144).

**Does GBIF accept Avibase IDs?** As a value, yes. `taxonConceptID`, `taxonID` and `scientificNameID` are free-text Darwin Core terms, and GBIF stores them verbatim. For matching, no. GBIF matches every occurrence to Catalogue of Life Extended Release (COL XR, now the primary taxonomy) and to the frozen GBIF Backbone. Identifier-based matching (taxonID / scientificNameID / taxonConceptID, tried before the name) is documented only for IPNI, WoRMS, Dyntaxa, ITIS and UKSI identifiers [[17]](#sources). An Avibase ID will not drive the match (**unverified** for how unknown identifiers are flagged). So:

- always export `scientificName` (plus `taxonRank`, `kingdom` = Animalia, `class` = Aves, `family`), so GBIF can match by name;
- put the Avibase concept in **`taxonConceptID`**, the Darwin Core term for "the taxonomic concept to which the record refers", e.g. `avibase-8E1F2B45` or the resolver URL;
- put the checklist and version in **`nameAccordingTo`** (e.g. "IOC World Bird List v15.1", "Clements v2025");
- leave `scientificNameID` for a nomenclatural identifier (e.g. a COL or ITIS ID) if one is available.

**Bulk access.** No documented Avibase API or bulk download was found. The site sits behind a bot challenge (Cloudflare), so automated lookups fail. The paper describes a concept-resolution web service as planned, not implemented [[14]](#sources). In practice, the Avibase IDs for a Ringing DP `taxa` table come from the Clements CSV (`taxon_concept_id`) for every species in it. Other routes are Wikidata (property P2026, queryable by SPARQL) and the BirdNET+ taxonomy (CSV, JSON and REST API, carrying Avibase IDs) [[18]](#sources). Avibase's terms of use for reuse in bulk were not found (**unverified**).

## 6. Recommended GBIF mapping for Ringing DP

The mapping follows the current tables: `sites` (one place), `sessions` (one ringing session at one site), `captures` (one bird caught and handled in a session), the optional `reports` (encounters outside the sessions: resightings, birds found, encounters reported by other ringers or schemes) and the optional `taxa` (a dataset's own names or codes, keyed by `avibase_id`). The target is the classic DwC-A of §3.2. The DwC-DP target is in the last column; most terms are the same.

### 6.1 sessions (+ sites) → Event core (+ Humboldt)

| Ringing DP | Darwin Core (DwC-A) | Rule | DwC-DP |
|---|---|---|---|
| `session_id` | `eventID` | prefix with a dataset namespace so it is globally unique, e.g. `ark:session:818` | `event.eventID` |
| – | `eventType` | `SiteVisit` (GBIF eventType vocabulary) | `event.eventType` |
| `site_id` | `locationID`; optionally `parentEventID` = a site- or project-level event (`eventType` `Survey`/`Project`) | | `event.locationID`, `parentEvent_fk` |
| `start_datetime`, `end_datetime` | `eventDate` | ISO 8601 interval: `2019-05-06T06:00+03:00/2019-05-06T12:15+03:00`; the start alone if there is no end | `event.eventDate` |
| (computed) | `eco:eventDurationValue` / `eco:eventDurationUnit` | `6.25` / `hours` | `event.eventDurationValue` |
| `sites.locality` | `locality` | | `event.locality` |
| `sites.country_code` (or computed) | `countryCode` | ISO 3166-1 alpha-2 | |
| `sites.latitude`, `sites.longitude` | `decimalLatitude`, `decimalLongitude`, `geodeticDatum` = `EPSG:4326` | | |
| `sites.coordinate_uncertainty` | `coordinateUncertaintyInMeters` | | |
| `sites.geometry` | `footprintWKT` (converted from GeoJSON) | | |
| `sites.elevation` | `minimumElevationInMeters` = `maximumElevationInMeters` | | |
| `sites.habitat` | `habitat` | | |
| `protocol`, `catching_method`, `sound_lure` | `samplingProtocol` | labels, e.g. "constant effort; mist net; sound lure: Acrocephalus scirpaceus" | `survey.samplingProtocol` / `protocol` |
| `net_ids`, `net_count`, `net_length` | `sampleSizeValue` = total net length; `sampleSizeUnit` = `metres of mist net` | count and length computed from `nets` when `net_ids` is given | `survey.sampleSizeValue/Unit` |
| (computed) | `eco:samplingEffortValue` = net length × hours; `eco:samplingEffortUnit` = `net-metre-hours`; `samplingEffort` = human-readable text | effort must be numeric in Ringing DP for this to work | `survey.samplingEffortValue/Unit` |
| – | `eco:isAbsenceReported` = `false`; `eco:targetTaxonomicScope` = `Aves` | captures are not a complete species list | `survey` |
| `weather` | `eco:reportedWeather` | | `event.reportedWeather` |
| `session_remarks`, `sites.site_remarks` | `eventRemarks`, `locationRemarks` | | |
| `recorded_by` | `recordedBy` (`recordedByID` = ORCID from `ringers`) | personal names only with the ringers' consent; otherwise the code or group | `event-agent-role` |

### 6.2 captures → Occurrence extension

| Ringing DP | Darwin Core | Rule | DwC-DP |
|---|---|---|---|
| `capture_id` | `occurrenceID` | stable and globally unique: `ark:capture:41796`. Never reuse or renumber between versions | `occurrence.occurrenceID` |
| `session_id` | `eventID` (the core id) | | `occurrence.event_fk` |
| – | `basisOfRecord` = `HumanObservation`; `occurrenceStatus` = `present`; `individualCount` = 1 | | |
| `bird_id` | `organismID` | `<EURING scheme code>:<first ring number>`, e.g. `GPN:K58415`; the same value on every encounter of that bird, in `captures` and `reports` | `occurrence.organism_fk` → `organism.organismID` |
| `ring_scheme`, `ring_number`, `ring_action`, `previous_ring_number` | eMoF `ring number`, `ring action` | ring changes: eMoF / `organism-identifier` | `organism-identifier` |
| `encounter_type` (`marking` / `recapture`) | eMoF `encounter type`; label also in `occurrenceRemarks` | | `occurrence-assertion` |
| `vitality`, `released` | `vitality`; eMoF `released` | | `occurrence.vitality` |
| `datetime` | `eventDate` (with offset) | the session keeps the interval; the capture time is the handling or net-round time | `occurrence-assertion` or a child `event` per capture (**unverified**: not decided by GBIF guidance) |
| names from `taxa`, or looked up from `avibase_id` | `scientificName`, `vernacularName`, `taxonRank`, `kingdom`, `class`, `family` | always exported | `occurrence.scientificName` / `identification` |
| `avibase_id` | `taxonConceptID` | `avibase-XXXXXXXX` | `identification-taxon.taxonID` (**unverified**: whether concept IDs go there) |
| checklist (`taxa.checklist`) | `nameAccordingTo` | | |
| `sex` | `sex` → `Male`, `Female`; `Indeterminate` when examined and undetermined; empty when not recorded | `sex_method`, `sex_certainty` in eMoF | `occurrence.sex` |
| `life_stage`, `calendar_year`, `age_years_min`/`max`, `moult_cycle` | `lifeStage` from `life_stage` only; the others in eMoF | never derive `lifeStage` from a calendar year | `occurrence.lifeStage` + `occurrence-assertion` |
| `brood_patch` (+ scale) | `reproductiveCondition` (e.g. "brood patch 2") + eMoF score | | |
| `recorded_by` | `recordedBy` (`recordedByID` = ORCID) | personal names only with consent | `occurrence-agent-role` |
| `net_id`, `catching_method` | eMoF `net`; `samplingProtocol` if it differs from the session's | | |
| `marks`, `colour_marks`, `tag_id` | eMoF `marks`, `colour-mark combination`; `ResourceRelationship` to the tag deployment (Movebank / GeoLocator DP) | | `organism-identifier`, `resource-relationship` |
| `manipulation` | eMoF `manipulation` | | |
| `verbatim_*`, `code_system` | eMoF with `measurementMethod` = the code system | so the scheme's codes stay with the record | |
| `capture_remarks` | `occurrenceRemarks` | | |
| sensitive species | `dataGeneralizations`, `informationWithheld` | coordinates coarsened as needed | |

### 6.2b reports → Occurrence

A report has no session and no effort. It carries its own date and place, which Darwin Core allows on an Occurrence.

| Ringing DP | Darwin Core | Rule |
|---|---|---|
| `report_id` | `occurrenceID` | stable and globally unique, e.g. `ark:report:2051` |
| `datetime` | `eventDate` | a month, year or interval stays as it is (ISO 8601) |
| `site_id` (via `sites`) or `latitude`, `longitude`, `coordinate_uncertainty`, `locality`, `country_code` | `locationID`, `decimalLatitude`, `decimalLongitude`, `coordinateUncertaintyInMeters`, `locality`, `countryCode` | |
| `encounter_type` | `basisOfRecord` = `HumanObservation` (`MaterialSample` if the bird was kept); eMoF `encounter type` | |
| `circumstances`, `circumstances_presumed` | `causeOfDeath` for a dead bird; otherwise eMoF `circumstances` | |
| other shared fields | as for captures (§6.2) | `bird_id` → `organismID` links a report to the captures of the same bird |

In an Event-core archive (a *sampling-event* dataset) every occurrence needs an event, so the converter writes one event per report, with `eventType` `Observation`, no parent session and no Humboldt effort (**unverified**: whether GBIF prefers this or a separate occurrence dataset for the reports). Reports must never be counted as effort.

### 6.3 captures → Extended MeasurementOrFact

One eMoF row per non-empty measurement: `eventID` (core id), `occurrenceID` = capture, `measurementID` = `<capture_id>:<field>`.

| Ringing DP field | `measurementType` | `measurementTypeID` | `measurementUnit` (`…ID`) | `measurementMethod` from |
|---|---|---|---|---|
| `wing` | wing length | P01 `SPWLXX01` | mm (P06 `UXMM`) | `wing_method` |
| `mass` | body mass | P01 `SPWGXX01` (MVB000019 as match) | g (P06 `UGRM`) | – |
| `tarsus` | tarsus length | P01 `SPTLXX01` | mm | `tarsus_method` |
| `bill` | bill length | P01 `SPCLXX01` | mm | `bill_method` (to skull / feathers / nostril) |
| `head` | head-bill length | P01 `SPHLXX01` | mm | |
| `tail` | tail length | P01 `TAILEN01` | mm | |
| `fat_score` | fat score | Ringing DP term IRI | – (dimensionless) | `fat_scale` (e.g. Kaiser 1993, 0–8; EURING) |
| `muscle_score` | pectoral muscle score | Ringing DP term IRI | – | `muscle_scale` |
| `primary_moult` | primary moult score | Ringing DP term IRI | – | e.g. "0–5 per feather, inner to outer" |
| `secondary_moult`, `tertial_moult`, `tail_moult`, `body_moult` | … moult | Ringing DP term IRI | – | scheme scale |
| `brood_patch` | brood patch score | Ringing DP term IRI | – | `brood_patch_scale` |
| `calendar_year`, `age_years_min`, `age_years_max`, `moult_cycle`; `verbatim_age` | age | Ringing DP term IRI (MVB000520 as related) | – | `age_method`; for `verbatim_age` the `code_system` |
| `sex` | sex | P01 `ENTSEX01`, value S10 | – | `sex_method` |
| `encounter_type` | encounter type | Ringing DP term IRI | – | |
| `ring_number` (when ≠ organismID) | ring number | MVB000022 | – | ring scheme |
| `colour_marks` | colour-mark combination | MVB000341 | – | reading convention |

Use the code **label** as `measurementValue` and the Ringing DP code IRI as `measurementValueID`. Scores stay as given (strings for moult scores such as `5555432100`).

### 6.4 taxa

The optional `taxa` table is not published as a separate GBIF file in an occurrence dataset. Its names are copied onto each occurrence (§6.2); where it is absent or a name is empty, the exporter looks the name up from `avibase_id` in the checklist. It could also be published on its own as a checklist dataset (Taxon core), but that adds little. In DwC-DP it maps to `identification` / `identification-taxon`.

### 6.5 ResourceRelationship (optional)

Use one row per link that is not "same bird" (`organismID` already covers that):

| `resourceID` | `relationshipOfResource` | `relatedResourceID` | Use |
|---|---|---|---|
| capture | `tagged with` | Movebank / GeoLocator DP deployment or tag ID | geolocator or GPS fitted at this capture |
| capture or report | `tag retrieved` | tag deployment | the encounter at which the tag was taken off or found |
| capture | `offspring of` | parent capture | nestlings ringed at a nest with a ringed parent |
| capture or report | `reported to` | scheme reference of the encounter | encounter exchanged with another scheme |

## 7. Publishing route

1. **Now (DwC-A through an IPT).** Write a converter in the Ringing DP repository, as Camtrap DP did with `camtrapdp::write_dwc()`: Ringing DP → `event.txt`, `humboldt.txt`, `occurrence.txt`, `extendedmeasurementorfact.txt`, optional `resourcerelationship.txt`, `meta.xml`, `eml.xml`. The EML is generated from `datapackage.json` (title, contributors, licence, spatial and temporal coverage, citation). The converter could be Python (as `scripts/export_ringing_dp.py`) or R (as `camtrapdp`/`movepub`).
   - Upload the archive to an IPT as a *sampling-event* dataset. For East African data, the National Museums of Kenya IPT (`ipt.museums.or.ke`) already hosts the A Rocha Kenya and NMK ringing datasets.
   - Licence: one of CC0, CC BY 4.0 or CC BY-NC 4.0 (the only ones GBIF accepts).
2. **When GBIF supports DwC-DP.** Map Ringing DP to DwC-DP (`event`, `survey`, `occurrence`, `organism`, `organism-identifier`, `occurrence-assertion`, `agent`, `protocol`). This is the better target: the bird as `organism` and biometrics as typed assertions are native there. Watch `rs.gbif.org/data-packages/` for `dwc-dp`.
3. **Long term.** Ask GBIF and MOBS whether Ringing DP itself could be registered at `rs.gbif.org/data-packages/` like Camtrap DP, with GBIF running the converter. The ratification of DwC-DP may make this less likely, since GBIF may prefer domain packages to be DwC-DP profiles (**unverified**).

## 8. What this implies for the Ringing DP design

- **A bird identifier separate from the ring.** Add a bird or individual key (or a rule for deriving one from the first ring), plus a way to record ring replacements, added rings and colour rings. This maps to `organismID` and to DwC-DP `organism`/`organism-identifier`.
- **Globally unique, stable identifiers** for sessions, captures and reports: a namespace prefix and no renumbering between releases. GBIF uses `occurrenceID` to keep records stable across republication.
- **`avibase_id` on each capture, with `scientificName` always exported** (from the optional `taxa` table or looked up from the checklist, with its name and version). GBIF matches by name and ignores Avibase IDs.
- **Numeric effort**: net length (m), number of nets, start and end time with UTC offset. Then net-metre-hours and `eventDate` intervals can be computed. Free-text effort is what makes existing African ringing datasets on GBIF hard to reuse.
- **Verbatim scheme codes plus a mapped value.** Keep each scheme's age, sex and condition codes, and give the GBIF `lifeStage`/`sex`/`vitality` value only where the mapping is exact. Never translate EURING calendar-year ages to life stages.
- **A method field next to every measurement** (wing, bill, tarsus, fat scale, moult system), feeding `measurementMethod`. Give every field and code a resolvable IRI, so eMoF `…TypeID`/`…ValueID` can point to Ringing DP where P01 or MVB have nothing.
- **Person names are optional and consent-based** (`recordedBy`). Prefer ORCIDs or group names.
- **Effort-less records** (resightings, birds found by the public, encounters reported by other schemes) fit an Occurrence-core export. Ringing DP keeps them in the optional `reports` table, apart from the captures of a session, so a sampling-event export never mixes them with effort.

## Sources

Accessed 2026-12-17.

1. Camtrap DP. <https://camtrap-dp.tdwg.org/>. Bubnicki J.W. et al. (2023/2024). Camtrap DP: an open standard for the FAIR exchange and archiving of camera trap data. *Remote Sensing in Ecology and Conservation*. <https://doi.org/10.1002/rse2.374>
2. GBIF releases IPT version 3. <https://tools.gbif.org/news/3b0zVJSYPpzuFQ83F8v13q/gbif-releases-ipt-version-3>. IPT mailing list, Feb 2024: <https://lists.gbif.org/pipermail/ipt/2024-February/000799.html>
3. GBIF community forum, "Publishing Camtrap DP with the IPTv3+". <https://discourse.gbif.org/t/publishing-camtrap-dp-with-the-iptv3/5758>
4. `camtrapdp::write_dwc()`. <https://inbo.github.io/camtrapdp/reference/write_dwc.html>. Repositories <https://github.com/tdwg/camtrap-dp>, <https://github.com/inbo/camtrapdp>
5. `movepub::write_dwc()`. <https://inbo.github.io/movepub/reference/write_dwc.html>. MOVE2GBIF project report: <https://zenodo.org/records/7408643>
6. TDWG, "Darwin Core additions ratified" (2026-06-23). <https://www.tdwg.org/news/2026/dwc-additions-ratified/>
7. Darwin Core Data Package Guide. <https://dwc.tdwg.org/dp/>. Profile: <https://rs.tdwg.org/dwc-dp/1.0/dwc-dp-profile.json>. Table schemas: <https://rs.tdwg.org/dwc-dp/1.0/table-schemas/>. GBIF DwC-DP development site: <https://gbif.github.io/dwc-dp>
8. GBIF 2026 work programme. <https://docs.gbif.org/2026-work-programme/>
9. GBIF Global Nodes training, "Emerging publishing model: DwC-DP". <https://training.gbif.org/en/nodes/gnt-emerging-publishing-models> (test IPT: <https://dwcdp-ipt.gbif-test.org/>)
10. GBIF data-package registry <https://rs.gbif.org/data-packages/> and extension registry <https://rs.gbif.org/extensions.json>. GBIF API <https://api.gbif.org/v1/> (dataset search, occurrence search with `dwcaExtension`/`organismId` facets, vocabularies)
11. Humboldt Extension. <https://www.tdwg.org/community/osr/humboldt-extension>, <https://eco.tdwg.org/>. GBIF extension `http://rs.gbif.org/extension/eco/humboldt_2025-07-10.xml`
12. OBIS Manual, Extended MeasurementOrFact and vocabularies. <https://manual.obis.org/>. eMoF definition: `http://rs.gbif.org/extension/obis/extended_measurement_or_fact_2023-08-28.xml`
13. TDWG Machine Observations Interest Group. <https://www.tdwg.org/community/mobs/>
14. Lepage D., Vaidya G., Guralnick R. (2014). Avibase – a database system for managing and organizing taxonomic concepts. *ZooKeys* 420: 117–135. <https://doi.org/10.3897/zookeys.420.7089>
15. eBird/Clements Checklist update notes, October 2023 (Taxon Concept ID column; American Crow example) <https://www.birds.cornell.edu/clementschecklist/introduction/updateindex/october-2023> and October 2024 <https://www.birds.cornell.edu/clementschecklist/introduction/updateindex/october-2024/>, read through search snippets because direct fetch was refused (HTTP 403)
16. Wikidata property P2026, Avibase taxon ID. <https://www.wikidata.org/wiki/Property:P2026>
17. GBIF technical documentation, taxonomy interpretation. <https://techdocs.gbif.org/en/data-processing/taxonomy-interpretation>. Migration to COL XR: <https://data-blog.gbif.org/post/catalogue-of-life-taxonomic-backbone/>
18. BirdNET+ Taxonomy. <https://birdnet.cornell.edu/taxonomy/about>
19. NERC Vocabulary Server: P01 <http://vocab.nerc.ac.uk/collection/P01/current/>, P06, S10, S11, MVB <http://vocab.nerc.ac.uk/collection/MVB/current/> (SPARQL endpoint <https://vocab.nerc.ac.uk/sparql/>)
20. GBIF vocabulary server: `https://api.gbif.org/v1/vocabularies/{LifeStage,Sex,EstablishmentMeans,DegreeOfEstablishment,OccurrenceStatus,eventType}/concepts`
