# Competency questions and their encoding (profile 1.1)

Source: `CQ pcam profile.docx`. Each CQ has a SPARQL test in `tests/cq/<CQ>.rq`; expected rows are in `tests/cq/expected.json`. The question text (Italian and English) is in the header of each query.

| CQ | Subject | Terms | Test data |
| --- | --- | --- | --- |
| CQp1.1 | path | `a-cd:hasDesignationInTime`, `a-cd:DesignationInTime`, `core:hasType` `a-cd:AssignedDesignation`, `l0:name` | VMVS + fixture |
| CQp1.2 | path | as CQp1.1, with `a-cd:CustomaryDesignation`, `pcam:Acronym` | fixture |
| CQp2.1 | stage | `route:hasRoute`/`l0:hasMember`, `pcam:hasRelatedCulturalEntity`, `cis:CulturalEntity` | VMVS + fixture |
| CQp2.2 | stage | `pcam:hasRelatedCulturalEntity`, `a-cd:hasProtectiveMeasure`, `a-cd:ProtectiveMeasure` | fixture |
| CQp3.1 | path | `pcam:hasMediationDevice`, `pcam:MediationDevice` | fixture |
| CQp3.2 | path | `core:hasAgentRole`, `core:AgentRole`, `core:hasRole` `pcam:ProducerRole`, `core:hasAgent` | fixture |
| CQp3.3 | path | `pcam:hasTargetAudience`, `schema:Audience` (external) | fixture |
| CQp4.1 | path | `pcam:hasAttestationDocument`, `pcam:AttestationDocument` | VMVS + fixture |
| CQp4.2 | document | `pcam:hasAttestationDocument`, `core:hasAgentRole`, `core:AgentRole`, `core:hasRole` `pcam:IssuerRole` / `pcam:DistributorRole`, `core:hasAgent` (any number per document) | VMVS (distributors) + fixture |
| CQp4.3 | stage | `aop:hasSupportService`, `aop:SupportService`, `aop:hasServiceType` `pcam:DocumentIssuanceService` | VMVS + fixture |
| CQp4.4 | document | `cpsv:producesOutput`, `cpsv:Service`, `cpsv:hasChannel`, `cpsv:Channel`, `cpsv:hasChannelType` (OntoPiA channel vocabulary) | VMVS + fixture |
| CQp5.1 | stage | `pcam:hasIntangiblePractice`, `cis:CulturalEntity` (optionally `arco:IntangibleCulturalProperty` for recognised practices) | fixture |
| CQp5.2 | stage | `a-dd:hasCommunicationMedium`, `a-dd:CommunicationMedium`, `core:hasType`, `a-dd:CommunicationMediumType` | fixture |
| CQp5.3 | stage | `a-cd:hasCircumstance`, subclasses of `a-cd:Circumstance`, `core:hasType` `a-cd:CircumstanceType` | fixture |
| CQp6.1 | recognition | `core:hasClassificationInTime`, `core:ClassificationInTime`, `core:involvesAgent` | fixture |
| CQp6.2 | recognition | `ti:atTime`, `ti:TimeInterval`, `ti:date` | fixture |
| CQp6.3 | recognition | `core:hasConcept`, `core:Concept` | fixture |
| CQp6.4 | recognition | `core:hasClassificationSystem`, `core:ClassificationSystem` | fixture |
| CQp7.1 | path | `route:hasTripPlan` `aop:PathPlan`, `aop:hasTravellingMethod` (`aop:Walking`, `aop:Cycling`), `pcam:maxDetourDistance`, `route:hasRoute` `aop:Pathway` `geo:hasGeometry`/`geo:asWKT` (external), `poi:hasPOICategory`, `clv:hasGeometry` | fixture (GeoSPARQL) |
| CQp7.2 | path | as CQp7.1, with `poi:hasPOICategory` `pcam:FirstAidPost` | fixture (GeoSPARQL) |
| CQp7.3 | stage | `pcam:hasMobileCoverage` `pcam:NoMobileCoverage`, `clv:hasGeometry`/`geo:asWKT`, `pcam:FirstAidPost` | fixture (GeoSPARQL) |
| CQp8.1 | path | `aop:encountersPath` (symmetric) | fixture |
| CQp8.2 | path | `aop:hasTheme`, `aop:PathTheme` (`aop:Archaeological`, `aop:Cultural`, `aop:Historical`, `aop:Religious`, `aop:Naturalistic`) | Disertori + fixture |
| CQp8.3 | pathway | `l0:hasFirstMember` and `l0:hasLastMember` with the same stop | Disertori + fixture |
| CQp8.4 | pathway | `route:crosses` `a-loc:OldTown` (⊑ `clv:City` ⊑ `clv:SpatialObject`) | fixture |
| CQp8.5 | stage | `pcam:hasRelatedCulturalEntity`, `arco:ArchaeologicalProperty`, `arco:ArchitecturalOrLandscapeHeritage`, `arco:HistoricOrArtisticProperty` | fixture |
| CQp8.6 | stage | `core:EventOrSituationInTime`, `core:involves`, `ti:hasTemporalEntity`/`ti:date` | Disertori + fixture |
| CQp8.7 | pathway, plan | `route:routelLength`; `route:hasTripPlan` `aop:PathPlan` `route:hasEstimatedDuration` `ti:Duration` `ti:duration` | Disertori + fixture |
| CQp9.1 | path | `route:hasRoute`/`route:hasAltRoute` `aop:Pathway` `route:crosses` `clv:City` (OntoPiA municipality IRIs); external data: `clv:hasSpatialCoverage` from `skos:Concept` (EU geographical indication) | VMVS + Disertori + external data |
| CQp9.2 | path | as CQp9.1 up to `clv:City`; external data: `skos:member` of `skos:Collection` (ISTAT inner-area classes, SNAI 2021–2027) | VMVS + Disertori + external data |
| CQp9.3 | path, municipality | as CQp9.1 up to `clv:City`; external data: `qb:Observation` `qb:dataSet`, `sdmx-dimension:refArea`, `sdmx-dimension:refPeriod`, `sdmx-measure:obsValue` (ISTAT resident population) | VMVS + Disertori + external data |

From a path to its stages the profile follows AoP: `aop:Path` `route:hasRoute` `aop:Pathway` `l0:hasMember` `aop:PathStage`.

## Pre-delivery checklist (project instructions, section 3)

**A — Subclass direction.** `pcam:AttestationDocument ⊑ l0:Object`: every attestation document is a durable object (`l0:Object`: "any entity that tends to be stable in time"). `pcam:MediationDevice ⊑ l0:Object`: holds for editorial products, applications and audiovisual productions; it excludes mediation that is an event (e.g. a guided walk), which would be `l0:EventOrSituation`. See open question 3.

**B — Domain and range.** All read in the source files and confirmed online (`docs/term-verification.md`). Arc directions: path → document, path → device, device → audience, stage → cultural entity, stage → practice.

**C — Universal quantifiers.** Comments avoid universal claims beyond the axioms. `pcam:CulturalRoute` is stated "independently of legal recognition status".

**D — Universal assertions in OWL.** `pcam:hasIntangiblePractice` has range `cis:CulturalEntity` (since 1.2; in 1.0 and 1.1 the range was `arco:IntangibleCulturalProperty ⊑ arco:CulturalProperty`, whose definition is a heritage *recognised* as part of national heritage, so every linked practice was inferred to be a recognised cultural property). Every practice linked by this property is inferred to be a `cis:CulturalEntity`, the same class the profile uses for the route independently of legal recognition; the inference was already entailed by CQp5.2, since `a-dd:hasCommunicationMedium` has domain `cis:CulturalEntity`. Recognised practices can be typed `arco:IntangibleCulturalProperty` explicitly. No `rdfs:subClassOf` is asserted between external classes; `aop:Path` is not made a subclass of `cis:CulturalEntity` (the VMVS individual is typed explicitly, and `a-dd:hasCulturalPropertyType` has domain `cis:CulturalEntity`).

**E — Consistency across occurrences.** The same domains and ranges are used in `pcam.ttl`, the SHACL shapes, the SPARQL tests, the README and this document.

**F — Unverified terms.** None. `schema:Audience` (external) was verified manually by the author on schema.org on 2026-11-30; all other reused terms in local files and online releases.

## Decisions taken with the author (2026-11-30)

1. **Number of CQs.** The CQ document lists 17 CQs (CQp1.1–CQp6.4). The two CQs on recurrence and continuity of intangible practices (`pcam:hasRecurrencePattern`, `pcam:continuityStatus`, still "da confermare") are deferred to a later version. Profile 1.0 covers 17 CQp; 1.1.0 adds CQp4.4, CQp7.1–CQp7.3 and CQp8.1–CQp8.7 and revises CQp4.2, for 28 CQp in total (2026-12-01).
2. **Intangible practices.** CQp5.1 was anchored on `arco:IntangibleCulturalProperty`, as in the CQ document; since 1.2 the range of `pcam:hasIntangiblePractice` is `cis:CulturalEntity` (author's decision, 2026-12-02, see `docs/xd-iterations.md`, iteration 5). `pcam:IntangiblePractice`, `pcam:IntangiblePracticeType`, `pcam:CraftPractice`, `pcam:RitualPractice` and `pcam:PerformativePractice` are not created.
3. **Mediation devices.** `pcam:MediationDevice ⊑ l0:Object` is kept: event-like mediation (e.g. guided walks) is out of scope.
4. **Roles and relationship types.** `pcam:ProducerRole` (individual of `ro:Role`) is added for CQp3.2. The `a-cd:RelationshipType` individuals (`pcam:PhysicalProximity`, `pcam:HistoricalContinuity`, `pcam:DevotionalFunction`, `pcam:CommunityMemory`) are left out of 1.0, since no CQ uses them.

## Known limitations and backlog after 1.1

- ~~Range of `pcam:hasIntangiblePractice` entails recognised heritage status.~~ Solved in 1.2: range `cis:CulturalEntity`.
- ~~Issuer per document (CQp4.2).~~ Solved in 1.1: issuers and distributors are stated on each `pcam:AttestationDocument` (`docs/xd-iterations.md`, iteration 4.1).
- **Recurrence and continuity of intangible practices.** Two CQs deferred to a later version (author's decision, 2026-11-30).

## Detour, first aid and mobile coverage (CQp7.1–CQp7.3, version 1.1)

Decided with the author on 2026-12-01. The detour buffer is a spatial computation done at query time, not stored as axioms or as materialised buffers.

- **Modelled.** `pcam:maxDetourDistance` (domain `aop:PathPlan`, `xsd:decimal`, metres): one `aop:PathPlan` per travelling method, linked to the path with `route:hasTripPlan` (`aop:PathPlan` has exactly one `aop:hasTravellingMethod` in AoP). The values used by the author are 2000 m on foot (`aop:Walking`) and 10000 m by bicycle (`aop:Cycling`). `pcam:FirstAidPost` is an individual of `poi:PointOfInterestCategory`, `skos:broader` the OntoPiA category `cat_8_publicservice`, because the OntoPiA POI category vocabulary has only eight top-level categories and none for first aid (checked online on 2026-12-01). `pcam:hasMobileCoverage` (domain `aop:PathStage`, range `l0:Characteristic`) with the individuals `pcam:FullMobileCoverage`, `pcam:PartialMobileCoverage`, `pcam:NoMobileCoverage` is a declaration for the whole stage; operator coverage maps are external data.
- **Geometries.** The track is on `aop:Pathway` with GeoSPARQL `geo:hasGeometry`/`geo:asWKT` (WGS84 longitude/latitude). Points of interest and stages keep `clv:hasGeometry` (required by `poi:PointOfInterest`, of which `route:Stage` is a subclass via `poi:MultiplePointOfInterest`) and the `clv:Geometry` is serialised with `geo:asWKT`. `clv:lat` and `clv:long` are not used: both are sub-properties of `clv:coordinate`, which `clv:Geometry` limits to one value (`owl:maxCardinality 1`, local snapshot and online release agree), so a geometry with distinct latitude and longitude is inconsistent (HermiT, 2026-12-01). `clv:Geometry` is also not used for the track, since it requires exactly one `clv:lat` and one `clv:long`, which only fits points.
- **External reuse, not verified.** GeoSPARQL (`geo:hasGeometry`, `geo:asWKT`, `geo:wktLiteral`, `geo:Geometry`) and the OGC unit `uom:metre`: opengis.net is not reachable from the validation environment, so these terms are flagged as external reuse, as `schema:Audience`. At release 1.1.0 the GeoSPARQL terms were checked in the OGC GeoSPARQL 1.0 vocabulary file bundled with Apache Jena GeoSPARQL, and HermiT was run with that vocabulary added (`docs/validation-notes.md`, release 1.1.0).
- **Tests.** `tests/geosparql/cq/*.rq` run with Apache Jena GeoSPARQL 5.6.0 (`tests/geosparql/pom.xml`, `RunGeoSparql.java`), step 7 of `scripts/validate.py`. The distance uses Jena's `spatialF:distance` (great circle), because Jena evaluates the standard `geof:distance` in metres only for projected reference systems; the standard form is given in each query header. The fixture has a line of about 11 km and points at about 1, 1.5, 5, 8 and 12 km.
- **VMVS.** Track geometries from the official GPX tracks (`instance-data/vmvs/vmvs-tracks.ttl`, see `instance-data/vmvs/README.md`), one path plan per travelling method linked to its pathway with `route:hasRoute` (from `route:TripPlan`, which has some `route:hasRoute` `route:Route`). No VMVS points of interest, first-aid posts or coverage data yet, so CQp7.x return VMVS rows only when those are added.
- **CQ queries made DISTINCT.** With two pathways sharing the Mantova and Lucca stages, the queries that go from a path to its stages (`route:hasRoute`/`l0:hasMember`) return each stage once.

**Checklist (section 3) on this diff.** A: no new `rdfs:subClassOf`. B: `pcam:maxDetourDistance` `aop:PathPlan` → `xsd:decimal`; `pcam:hasMobileCoverage` `aop:PathStage` → `l0:Characteristic`; both read in the source files. C/D: every plan having a detour distance is a path plan, every stage with a coverage declaration is a path stage, every coverage level is a characteristic; the comments of the coverage individuals hold for any stage. E: same terms in `pcam.ttl`, shapes, fixture, queries and this document. F: GeoSPARQL and `uom:` flagged as not verified.

## Thematic routes of any kind (CQp8.1–CQp8.7, version 1.1)

Decided with the author on 2026-12-01 (phase 4). The profile describes routes that are not devotional or multi-day walks (archaeological loops, art-city itineraries, historical routes such as the partisan trails) as `aop:Path` individuals in their own right, with the same TBox: every 1.0 CQ already has a generic `aop:Path` as subject. Second case study: the Sentiero dei disertori (Istoreco, Appennino reggiano; `instance-data/disertori/`). No new `pcam:` term.

- **Theme (CQp8.2).** `aop:hasTheme` (domain `aop:Path`, range `aop:PathTheme` ⊑ `l0:Topic`) with the five AoP individuals. There is no art or urban theme: an art-city itinerary is `aop:Cultural` or `aop:Historical`; the urban setting is CQp8.4. A finer theme (e.g. the Resistance) can be an individual of `aop:PathTheme` in the data.
- **Loop (CQp8.3).** No term: a loop is a pathway whose first and last member are the same stop. `route:stageOrdering` admits one value per `route:Stage`, so the stop carries position 1. The closing step is not stated with `l0:directlyPrecedes`, because `l0:precedes` is transitive and every stop would precede itself.
- **Old town (CQp8.4).** `route:crosses` (domain `route:Route`, range `clv:SpatialObject`) to an `a-loc:OldTown`. "Città d'arte" has no term in ArCo or OntoPiA and no class is created.
- **Heritage by type (CQp8.5).** Same property as CQp2.1; the types are ArCo subclasses of `arco:CulturalProperty`, so they imply recognition. Entities with no stated recognition (the Disertori monuments) stay `cis:CulturalEntity` and are answered by CQp2.1.
- **Events (CQp8.6).** `core:EventOrSituationInTime` `core:involves` the stops where the event took place, `ti:hasTemporalEntity` for the date when a source gives it. Events that a route commemorates but that happened elsewhere (e.g. the armistice of 8 September 1943) are out of scope (author's decision, 2026-12-01): ArCo and OntoPiA have no commemoration property, and `l0:hasTopic`/`a-cd:hasSubject` point to topics, not events.
- **Length and duration (CQp8.7).** `route:routelLength` (literal with unit; no verified OntoPiA unit vocabulary for `mu:hasMeasurementUnit`, so `route:hasLength` `mu:Value` is not used) and `route:hasEstimatedDuration` on the path plan, so that the duration depends on the travelling method.
- **Meeting paths (CQp8.1), upstream defect.** AoP derives `aop:encountersPath` with the property chain `route:hasRoute` ∘ `l0:hasMember` ∘ `aop:encountersPathStage` ∘ `l0:isMemberOf` ∘ `route:hasRoute`⁻. Since `route:hasRoute` also links a trip plan to its pathway (the pattern of CQp7.x), the chain reaches the path plan, which gets range `aop:Path` while being a `route:TripPlan`, and `aop:Path` is disjoint with `route:TripPlan`: HermiT reports the data inconsistent (checked 2026-12-01 by removing the plan links, which restores consistency). `aop:encountersPathStage` (marked "unstable" in AoP) is therefore not used; CQp8.1 asks which paths meet, without the stage.

**Checklist (section 3) on this diff.** A: no new `rdfs:subClassOf`. B: all reused domains and ranges read in the local files and confirmed online (`docs/term-verification.md`); arcs: path → theme, pathway → old town, stage → cultural entity, event → stop, plan → duration. C/D: no universal claim added; `arco:ArchaeologicalProperty` is asserted only on fixture entities. E: same terms in shapes, fixture, queries, data and this document. F: none unverified; `xsd:duration` is outside the OWL 2 datatype map and ignored by HermiT, as `xsd:date`.

## Territory: food products, inner areas and depopulation (CQp9.1–CQp9.3, version 1.3)

Approved by the author on 2026-12-03 (option A of the design note): the CQs are answered through the municipalities that a path crosses, with no new term in `pcam:`.

- **CQp9.1** «Quali prodotti agroalimentari e vini a denominazione tutelata hanno zona di produzione nei comuni attraversati da un percorso?» / *Which protected food products and wines have a production area in the municipalities crossed by a path?*
- **CQp9.2** «Quali percorsi attraversano comuni classificati come aree interne, e con quale classe?» / *Which paths cross municipalities classified as inner areas, and with which class?*
- **CQp9.3** «Quali comuni attraversati da un percorso hanno perso popolazione residente fra il 2019 e il 2025?» / *Which municipalities crossed by a path lost resident population between 2019 and 2025?*

**Case-study data.** Each `aop:Pathway` is linked with `route:crosses` (domain `route:Route`, range `clv:SpatialObject`; `aop:Pathway ⊑ route:Route`, `clv:City ⊑ clv:AdminUnitComponent ⊑ clv:AddressComponent ⊑ clv:Feature ⊑ clv:SpatialObject`) to the IRIs of the OntoPiA controlled vocabulary "Archivio storico dei comuni" (`https://w3id.org/italia/controlled-vocabulary/territorial-classifications/cities/<ISTAT code>-(<validity start>)`, typed `clv:City`), choosing the concept whose validity is open. The assertions are generated by `scripts/municipalities_crossed.py` (track geometry ∩ ISTAT municipal boundaries of 1 January 2026, Openpolis geojson-italy, CC BY 4.0) into `instance-data/*/*-municipalities.ttl`: 35 municipalities for the VMVS pathways (walking, variants, cycling), 2 for the Sentiero dei disertori (Castelnovo ne' Monti, Ventasso). A municipality counts as crossed if the simplified track touches it, so a track running along a boundary can add a neighbouring municipality.

**External data.** `external-data/` holds graphs that describe municipalities and products, not routes; they are not part of the profile and are generated by `scripts/external_data.py` from the CSV extracts in `external-data/csv/`.
- Inner areas: the ISTAT classification of municipalities for SNAI 2021–2027 (file `20220715_Elenco_Comuni_Classi_di_Aree_Interne.xlsx`, administrative geography at 30 September 2020, column "Aree Interne 2021-2027"), CC BY 4.0. Each class (A Polo … F Ultraperiferico) is a `skos:Collection` whose `skos:member`s are the municipalities; `pcam:Snai2021InnerAreas` groups classes D, E, F, which ISTAT defines as inner areas. Subset: the municipalities crossed by the case studies.
- Population: ISTAT resident population on 1 January (dataflow IT1/22_289, DCIS_POPRES1), years 2019 and 2025, as `qb:Observation`s of `pcam:istatResidentPopulation` with `sdmx-dimension:refArea` the municipality. 2019 is the first year of the post-census series in that dataflow; 2026 is an estimate and is not used.
- Food products and wines: nine EU geographical indications (eAmbrosia register), each a `skos:Concept` in `pcam:EuGeographicalIndications` with `clv:hasSpatialCoverage` (domain `owl:Thing`, range `clv:Feature`) to the municipalities of its production area and `dcterms:type` FOOD/WINE. For a PDO, `dcterms:type` also takes the AGROVOC concept "designation of origin" (`http://aims.fao.org/aos/agrovoc/c_34241`, FAO, reused by IRI; its alternative labels include protected designation of origin, DOP and DOC). No AGROVOC concept for protected geographical indication was found (AGROVOC search unavailable on 2026-12-04, not verified), so a PGI keeps the literal "PGI". Food, area read in the single document published in the Official Journal: Erbazzone Reggiano PGI (province of Reggio Emilia), Parmigiano Reggiano PDO (provinces of Parma, Reggio Emilia, Modena; the parts of the provinces of Bologna and Mantova are not encoded because they do not follow municipal boundaries in the text), Lucca PDO (olive oil, 19 listed municipalities), Farina di Neccio della Garfagnana PDO (19 listed municipalities). Wines (DOC; no DOCG covers the crossed municipalities): Reggiano and Colli di Scandiano e di Canossa (single document in the Official Journal, 2025); Colline Lucchesi and Montecarlo (no OJ publication in eAmbrosia; area read in the production specification as amended by DM 7.3.2014, copy published by AIS, because the official MASAF file is a 7z archive). Where the text includes only part of a municipality, the municipality is linked and the comment says so. Checked and not crossed: Emilia-Romagna, Modena, Lambrusco di Sorbara, Lambrusco Grasparossa di Castelvetro, Lambrusco Salamino di Santa Croce. Lambrusco Mantovano (DOC) has partial coverage: its two sub-zones (Viadanese-Sabbionetano and Oltre Po Mantovano) are delimited by roads, canals and the Po levee, not by municipalities, so only the crossed Oltre Po municipalities (Motteggiana, San Benedetto Po, Suzzara) are linked, each for part of its territory; their inclusion is read from the boundary description in article 3 of the production specification and is stated as such in the comment.

**Not used.** `pcam:hasIntangiblePractice`: its range `cis:CulturalEntity` would type every product as a cultural entity (checklist D); it remains available for a gastronomic practice documented at a stage. The PAT list (MASAF, XXV revision 2025) is a PDF organised by region, with no municipal area: not encoded.

**Checklist (section 3).** A: no `rdfs:subClassOf` added. B: `route:crosses`, `clv:hasSpatialCoverage`, `skos:member`, `qb:dataSet`, `sdmx-dimension:refArea`/`refPeriod`, `sdmx-measure:obsValue` used in the direction of their declared domain and range (`docs/term-verification.md`). C, D: no universal axiom added; the inferred types (`route:Route` for pathways, `clv:Feature` for municipalities, `skos:Collection`, `qb:Observation`) hold for every individual concerned. E: the same terms in queries, data, this file and the README. F: SKOS and Data Cube verified against their W3C/UKGovLD sources; no term unverified.

