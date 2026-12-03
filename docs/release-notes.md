# pcam 1.3.0 (unreleased)

Minor release in preparation. Three competency questions withdrawn, six terms deprecated, nothing added in `pcam:`. Data written for 1.2 that do not use the deprecated terms remain valid.

**Withdrawn competency questions.** CQp7.1 (points of interest within the detour distance of the track, per travelling method), CQp7.2 (first-aid posts within that distance) and CQp7.3 (stages without mobile coverage and nearest first-aid post). They describe the logistics of a path, not its cultural heritage, and fit Atlas of Paths, whose scope is the logistic structure of a path (author's decision, 2026-12-03). They are proposed as extensions of Atlas of Paths, together with the gaps of AoP recorded in the competency-question document: [docs/aop-extension-proposal.md](aop-extension-proposal.md). The profile answers 25 competency questions (CQp1.1–CQp6.4, CQp4.4, CQp8.1–CQp8.7).

**Deprecated** (`owl:deprecated true`, `rdfs:seeAlso` the proposal, deprecation note added to `rdfs:comment` en/it; IRIs, labels, domains and ranges unchanged): `pcam:maxDetourDistance`, `pcam:hasMobileCoverage`, `pcam:FirstAidPost`, `pcam:FullMobileCoverage`, `pcam:PartialMobileCoverage`, `pcam:NoMobileCoverage`. They are not deleted because their IRIs are published in releases with a DOI; removal is planned for a future 2.0.

**SHACL.** Removed: the `pcam:hasMobileCoverage` constraint of `pcsh:PathStageShape`, the `pcam:maxDetourDistance` constraint of `pcsh:PathPlanShape`, `pcsh:CategorisedPointOfInterestShape` and `pcsh:PointGeometryShape`. Kept: `pcsh:PathPlanShape` (one travelling method, used by CQp8.7) and `pcsh:TrackShape` (WKT of the track geometries kept in the case-study data).

**Tests.** `tests/geosparql/` (Apache Jena GeoSPARQL, CQp7.x) and step 7 of `scripts/validate.py` removed; the three queries remain in the 1.2.0 release. The CQp7.x data were removed from `tests/fixtures/cq-fixture.ttl`; the negative fixture loses the two CQp7.x violations (11 expected). New check in step 2: deprecated `pcam:` terms must carry `rdfs:seeAlso`, and no case-study data or fixture may use them.

**Case-study data.** `pcam:maxDetourDistance` removed from the two VMVS path plans. Path plans per travelling method and the track geometries (VMVS, Sentiero dei disertori) are kept: the plans are used by CQp8.7, the geometries are case-study data with no competency question in 1.3.

**Imports.** Unchanged. No import served only CQp7.x: POI and CLV come in through AoP. GeoSPARQL was never imported; it remains only in the case-study track geometries and in `pcsh:TrackShape`, as external reuse.

**Migration from 1.2.** Data using the deprecated terms remain consistent with 1.3 (the terms still exist) but are no longer covered by the profile's shapes or tests.

# pcam 1.2.0

Minor release (2026-12-03). One change to an existing axiom; no term added or deprecated. Data written for 1.1 remain valid.

**Changed.** Range of `pcam:hasIntangiblePractice`: `arco:IntangibleCulturalProperty` → `cis:CulturalEntity` (domain `aop:PathStage` unchanged). `arco:IntangibleCulturalProperty` is a subclass of `arco:CulturalProperty`, defined as a testimony recognised as part of the national cultural heritage; as a range it made every practice linked to a stage a recognised cultural property, including practices never formally recognised. The new range is the class the profile already uses for the route independently of legal recognition. Practices that are formally recognised can still be typed `arco:IntangibleCulturalProperty` explicitly (`arco:IntangibleCulturalProperty ⊑ arco:CulturalProperty ⊑ cis:CulturalEntity`). Labels unchanged; comments (en, it) updated. Rationale: `docs/xd-iterations.md`, iteration 5.

**SHACL.** `pcsh:PathStageShape`: `sh:class cis:CulturalEntity` on `pcam:hasIntangiblePractice`.

**Tests.** The fixture adds `ex:testCommemoration`, typed only `cis:CulturalEntity`; CQp5.1 now returns two rows. HermiT does not infer `arco:CulturalProperty` for it.

**Metadata.** New `dcterms:description` (en, it) in the ontology header, for LOV. Version IRI `https://w3id.org/pcam/1.2.0`, prior version `https://w3id.org/pcam/1.1.0`, `dcterms:modified` 2026-12-03. README lists the DOI of release 1.1.0 (10.5281/zenodo.24748819).

**Migration from 1.1.** None required.

# pcam 1.1.0

Minor release (2026-12-01). Adds 11 competency questions (28 in total) and a second case study. Data and queries written for 1.0 keep working, except for the CQp4.2 migration below. Nothing is deprecated.

**Scope.** The profile now describes routes of any kind (devotional, historical, archaeological, artistic) as `aop:Path` individuals with the same TBox. The Via Matildica del Volto Santo remains the primary case study; the Sentiero dei disertori (Istoreco "Sentieri Partigiani" network, Appennino reggiano) is the second.

**New `pcam:` terms** (no new class):

- `pcam:DistributorRole` (individual of `ro:Role`), CQp4.2.
- `pcam:maxDetourDistance` (datatype property, `aop:PathPlan` → `xsd:decimal`, metres), CQp7.1, CQp7.2.
- `pcam:hasMobileCoverage` (object property, `aop:PathStage` → `l0:Characteristic`) with the individuals `pcam:FullMobileCoverage`, `pcam:PartialMobileCoverage`, `pcam:NoMobileCoverage`, CQp7.3.
- `pcam:FirstAidPost` (individual of `poi:PointOfInterestCategory`, `skos:broader` the OntoPiA category `cat_8_publicservice`), CQp7.2, CQp7.3.

**Competency questions.**

- **CQp4.2 revised**: "Quali enti emettono, e quali distribuiscono, ciascun documento che attesta la partecipazione al cammino?" Issuing and distributing agents are stated on each `pcam:AttestationDocument` through `core:hasAgentRole`, any number per document. `pcam:IssuerRole` comment updated; `pcam:hasAttestationDocument` unchanged.
- **New CQp4.4**: channels through which a document is obtained. Reuses CPSV-AP_IT (`cpsv:Service`, `cpsv:producesOutput`, `cpsv:hasChannel`, `cpsv:Channel`, `cpsv:hasChannelType`) and the OntoPiA channel vocabulary. New import `https://w3id.org/italia/onto/CPSV` (with COV and Language).
- **New CQp7.1–CQp7.3**: points of interest within a detour distance of the track per travelling method, first-aid posts, mobile coverage per stage. The buffer is computed at query time with GeoSPARQL (external reuse: `geo:hasGeometry`, `geo:asWKT` on `aop:Pathway` and on `clv:Geometry`); tests run with Apache Jena GeoSPARQL.
- **New CQp8.1–CQp8.7**: thematic routes (meeting paths, theme, loops, old towns, heritage by type, historical events at the route's places, length and duration). Reuse of `aop:hasTheme`, `aop:encountersPath`, `route:crosses`, `route:routelLength`, `route:hasEstimatedDuration`, `core:EventOrSituationInTime`, `core:involves`, `a-loc:OldTown` and ArCo heritage classes.

**Case-study data.**

- VMVS: twelve stops (`route:numberOfStages` 12), walking variants 4B–5B, 7B, 8B (`route:hasAltRoute`), cycling pathway, track geometries simplified from the official GPX tracks (CC BY, confirmed by the author).
- Sentiero dei disertori: `instance-data/disertori/`, loop track from Progetto MEMO (ANPI), CC BY 4.0.

**SHACL.** New shapes for agent roles on documents (with a warning for issuer or distributor roles still on a path), channels, path plans, point and track geometries, events and durations.

**Migration from 1.0.** Move each `core:hasAgentRole` with `pcam:IssuerRole` from the `aop:Path` to the `pcam:AttestationDocument` it concerns.

**Metadata.** Version IRI `https://w3id.org/pcam/1.1.0`, prior version `https://w3id.org/pcam/1.0.1`. `bibo:doi` and `dcterms:bibliographicCitation` now give the Zenodo concept DOI 10.5281/zenodo.24713628, which resolves to the latest version, instead of the DOI of release 1.0.0. New `CITATION.cff` (author, license, concept DOI) for GitHub and Zenodo.

**Known upstream issues, not blocking** (`docs/validation-notes.md`): seven unsatisfiable ArCo classes (unchanged from 1.0); `clv:Geometry` coordinate cardinality; `l0:hasLastMember` domain and range inverted; property chain of `aop:encountersPath` (so `aop:encountersPathStage` is not used); `l0:name` declared as annotation property in the OntoPiA Language module, new in the import closure through CPSV.

Validation, checklist of section 3 on the diff from 1.0.0 and OOPS! scan: `docs/validation-notes.md`.

# pcam 1.0.1

Patch release: ontology metadata only. No class, property, individual or axiom changes from 1.0, so data and queries written for 1.0 are unaffected.

- Version IRI `https://w3id.org/pcam/1.0.1`, with `owl:priorVersion` `https://w3id.org/pcam/1.0`.
- Added to the ontology header, after a FOOPS! assessment (`docs/validation-notes.md`): `dcterms:title` (en, it), `dcterms:created`, `dcterms:issued`, `dcterms:publisher`, `dcterms:source` (Atlas of Paths and ArCo), `dcterms:bibliographicCitation`, `bibo:doi`, `bibo:status` (published).
- The documentation site now keeps every released version: `https://w3id.org/pcam/1.0` and `https://w3id.org/pcam/1.0.1` resolve to their own files and documentation. The w3id.org rules accept major.minor.patch version IRIs.

Files: `pcam.ttl` (source), `pcam.owl` (RDF/XML), `pcam.jsonld`, `pcam-merged.owl` (pcam with its whole import closure, no imports), `pcam-shapes.ttl`, `vmvs.ttl` (case-study data), and a zip with all of them.

Release 1.0: DOI 10.5281/zenodo.24713629. Deferred to 1.1: issuer per attestation document (CQp4.2), recurrence and continuity of intangible practices.
