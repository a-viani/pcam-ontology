# Verification of reused terms

Date: 2026-11-30. Every external term used in `ontology/`, `shapes/`, `instance-data/` and `tests/` was checked in two places:

1. the local snapshot in the project folder *Sviluppo pcam* (see `versioni-ontologie.md`);
2. the current release files online, downloaded on 2026-11-30 from `raw.githubusercontent.com/ICCD-MiBACT/ArCo/master/ArCo-release/ontologie/<module>/<module>.owl` and `raw.githubusercontent.com/italia/daf-ontologie-vocabolari-controllati/master/Ontologie/<name>/latest/<name>-AP_IT.rdf`.

The comparison covers the logical signature of each term: `rdf:type`, `rdfs:subClassOf`, `rdfs:domain`, `rdfs:range`, `rdfs:subPropertyOf`, `owl:inverseOf`, `owl:disjointWith`, `owl:equivalentClass`, `owl:deprecated` (blank-node restrictions compared structurally). Result: **all 53 terms agree** between local snapshot and online release; no divergence to declare.

LodView (dati.beniculturali.it) and w3id.org were not reachable from the validation environment (network policy); the GitHub release files are the files those IRIs resolve to.

`schema:Audience` (schema.org, external to the reference frameworks): existence of https://schema.org/Audience verified manually by the author on 2026-11-30 (schema.org is not reachable from the validation environment). It remains flagged as external reuse in `pcam:hasTargetAudience`; `pcam.ttl` only declares it as `owl:Class` for OWL 2 DL typing.

| Term | Local file | Status | Signature (online) |
|---|---|---|---|
| `a-cd:AssignedDesignation` | Arco_context-description.txt | AGREE | a-cd:DesignationType; owl:NamedIndividual |
| `a-cd:Circumstance` | Arco_context-description.txt | AGREE | owl:Class; rdfs:subClassOf core:EventOrSituationInTime |
| `a-cd:CustomaryDesignation` | Arco_context-description.txt | AGREE | a-cd:DesignationType; owl:NamedIndividual |
| `a-cd:DesignationInTime` | Arco_context-description.txt | AGREE | owl:Class; rdfs:subClassOf core:EventOrSituationInTime |
| `a-cd:DesignationType` | Arco_context-description.txt | AGREE | owl:Class; rdfs:subClassOf core:Type |
| `a-cd:ProtectiveMeasure` | Arco_context-description.txt | AGREE | owl:Class; rdfs:subClassOf l0:Object |
| `a-cd:ReligiousCircumstance` | Arco_context-description.txt | AGREE | a-cd:CircumstanceType; owl:NamedIndividual |
| `a-cd:YearCycleCircumstance` | Arco_context-description.txt | AGREE | owl:Class; rdfs:subClassOf a-cd:Circumstance |
| `a-cd:hasCircumstance` | Arco_context-description.txt | AGREE | owl:ObjectProperty; owl:inverseOf a-cd:isCircumstanceOf; rdfs:domain owl:Thing; rdfs:range a-cd:Circumstance; rdfs:subPropertyOf core:hasEventOrSituationInTime |
| `a-cd:hasDesignationInTime` | Arco_context-description.txt | AGREE | owl:ObjectProperty; owl:inverseOf a-cd:isDesignationInTimeOf; rdfs:domain owl:Thing; rdfs:range a-cd:DesignationInTime; rdfs:subPropertyOf core:hasEventOrSituationInTime |
| `a-cd:hasProtectiveMeasure` | Arco_context-description.txt | AGREE | owl:ObjectProperty; owl:inverseOf a-cd:isProtectiveMeasureOf; rdfs:domain cis:CulturalEntity; rdfs:range a-cd:ProtectiveMeasure |
| `a-dd:CommunicationMedium` | Arco_denotative.txt | AGREE | owl:Class; rdfs:subClassOf core:CulturalEntityCharacteristic |
| `a-dd:CommunicationMediumType` | Arco_denotative.txt | AGREE | owl:Class; rdfs:subClassOf core:Type |
| `a-dd:CulturalPropertyType` | Arco_denotative.txt | AGREE | owl:Class; rdfs:subClassOf core:Type |
| `a-dd:SingingCommunication` | Arco_denotative.txt | AGREE | a-dd:CommunicationMediumType; owl:NamedIndividual |
| `a-dd:hasCommunicationMedium` | Arco_denotative.txt | AGREE | owl:ObjectProperty; owl:inverseOf a-dd:isCommunicationMediumOf; rdfs:domain cis:CulturalEntity; rdfs:range a-dd:CommunicationMedium; rdfs:subPropertyOf core:hasCulturalEntityCharacteristic |
| `a-dd:hasCulturalPropertyType` | Arco_denotative.txt | AGREE | owl:ObjectProperty; owl:inverseOf a-dd:isCulturalPropertyTypeOf; rdfs:domain cis:CulturalEntity; rdfs:range a-dd:CulturalPropertyType; rdfs:subPropertyOf core:hasType |
| `aop:Path` | AOP.txt | AGREE | owl:Class; owl:disjointWith aop:TravellingMethod; owl:disjointWith route:Route; owl:disjointWith route:TripPlan; rdfs:subClassOf l0:Description |
| `aop:PathStage` | AOP.txt | AGREE | owl:Class; rdfs:subClassOf route:Stage |
| `aop:Pathway` | AOP.txt | AGREE | owl:Class; rdfs:subClassOf route:Route |
| `aop:ServiceType` | AOP.txt | AGREE | owl:Class; rdfs:subClassOf l0:Concept |
| `aop:SupportService` | AOP.txt | AGREE | owl:Class; rdfs:subClassOf l0:Object |
| `aop:hasNearbyPointOfInterest` | AOP.txt | AGREE | owl:ObjectProperty; owl:inverseOf aop:isNearbyPointOfInterestOf; rdfs:domain aop:PathStage; rdfs:range poi:PointOfInterest |
| `aop:hasServiceType` | AOP.txt | AGREE | owl:ObjectProperty; owl:inverseOf aop:isServiceTypeOf; rdfs:domain aop:SupportService; rdfs:range aop:ServiceType |
| `aop:hasSupportService` | AOP.txt | AGREE | owl:ObjectProperty; owl:inverseOf aop:isSupportServiceOf; rdfs:domain aop:PathStage; rdfs:range aop:SupportService |
| `arco:IntangibleCulturalProperty` | Arco_arco.txt | AGREE | owl:Class; owl:disjointWith arco:TangibleCulturalProperty; rdfs:subClassOf arco:CulturalProperty |
| `cis:CulturalEntity` | Arco_core.txt (cis: terms declared in ArCo) | AGREE | owl:Class; rdfs:subClassOf l0:Entity |
| `core:Agent` | Arco_core.txt | AGREE | owl:Class |
| `core:AgentRole` | Arco_core.txt | AGREE | owl:Class; owl:disjointWith core:Classification; rdfs:subClassOf core:EventOrSituationInTime |
| `core:ClassificationInTime` | Arco_core.txt | AGREE | owl:Class; rdfs:subClassOf core:Classification; rdfs:subClassOf core:EventOrSituationInTime |
| `core:ClassificationSystem` | Arco_core.txt | AGREE | owl:Class; rdfs:subClassOf core:System |
| `core:Concept` | Arco_core.txt | AGREE | owl:Class; rdfs:subClassOf l0:Concept |
| `core:current` | Arco_core.txt | AGREE | owl:DatatypeProperty; rdfs:domain owl:Thing; rdfs:range xsd:boolean |
| `core:hasAgent` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isAgentOf; rdfs:domain core:AgentRole; rdfs:range core:Agent; rdfs:subPropertyOf ro:isRoleInTimeOf |
| `core:hasAgentRole` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isAgentRoleOf; rdfs:domain owl:Thing; rdfs:range core:AgentRole |
| `core:hasClassificationInTime` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isClassificationInTimeOf; rdfs:domain owl:Thing; rdfs:range core:ClassificationInTime; rdfs:subPropertyOf core:hasEventOrSituationInTime |
| `core:hasClassificationSystem` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isClassificationSystemOf; rdfs:domain core:Classification; rdfs:range core:ClassificationSystem |
| `core:hasConcept` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isConceptOf; rdfs:domain owl:Thing; rdfs:range core:Concept |
| `core:hasRole` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isRoleOf; rdfs:domain core:AgentRole; rdfs:range ro:Role; rdfs:subPropertyOf ro:withRole |
| `core:hasType` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isTypeOf; rdfs:domain owl:Thing; rdfs:range core:Type; rdfs:subPropertyOf core:hasConcept |
| `core:involvesAgent` | Arco_core.txt | AGREE | owl:ObjectProperty; owl:inverseOf core:isAgentInvolvedIn; rdfs:domain core:EventOrSituation; rdfs:range core:Agent; rdfs:subPropertyOf core:involves |
| `l0:Object` | OntoPA_l0.txt | AGREE | owl:Class; rdfs:subClassOf l0:Entity |
| `l0:description` | OntoPA_l0.txt | AGREE | owl:DatatypeProperty; rdfs:domain owl:Thing; rdfs:range rdfs:Literal |
| `l0:hasFirstMember` | OntoPA_l0.txt | AGREE | owl:ObjectProperty; owl:inverseOf l0:isFirstMemberOf; rdfs:domain l0:Sequence; rdfs:range l0:Entity; rdfs:subPropertyOf l0:hasMember |
| `l0:hasLastMember` | OntoPA_l0.txt | AGREE | owl:ObjectProperty; owl:inverseOf l0:isLastMemberOf; rdfs:domain l0:Entity; rdfs:range l0:Sequence; rdfs:subPropertyOf l0:hasMember |
| `l0:hasMember` | OntoPA_l0.txt | AGREE | owl:ObjectProperty; owl:inverseOf l0:isMemberOf; rdfs:domain l0:Collection; rdfs:range l0:Entity |
| `l0:name` | OntoPA_l0.txt | AGREE | owl:DatatypeProperty; rdfs:domain owl:Thing; rdfs:range rdfs:Literal |
| `ro:Role` | OntoPA_RO.txt | AGREE | owl:Class; rdfs:subClassOf l0:Object |
| `route:hasRoute` | OntoPA_Route.txt | AGREE | owl:ObjectProperty; owl:inverseOf route:isRouteOf; rdfs:domain owl:Thing; rdfs:range route:Route |
| `route:numberOfStages` | OntoPA_Route.txt | AGREE | owl:DatatypeProperty; rdfs:domain route:Route; rdfs:range xsd:int |
| `ti:TimeInterval` | OntoPA_TI.txt | AGREE | owl:Class; rdfs:subClassOf l0:Characteristic; rdfs:subClassOf ti:TemporalEntity |
| `ti:atTime` | OntoPA_TI.txt | AGREE | owl:ObjectProperty; rdfs:domain owl:Thing; rdfs:range ti:TimeInterval; rdfs:subPropertyOf ti:hasTemporalEntity |
| `ti:date` | OntoPA_TI.txt | AGREE | owl:DatatypeProperty; rdfs:domain owl:Thing; rdfs:range unionOf(xsd:date, xsd:dateTime) |

## Terms added for CQp4.4 (2026-12-01)

CPSV-AP_IT (OntoPiA public services, version IRI `https://w3id.org/italia/onto/CPSV/1.1`) is **not in the local snapshot** of the project folder: these terms were verified online only, in `raw.githubusercontent.com/italia/daf-ontologie-vocabolari-controllati/master/Ontologie/CPSV/latest/CPSV-AP_IT.rdf`, downloaded on 2026-12-01 and kept unchanged in `ontology/latest/imports/CPSV.rdf`.

| Term | Local file | Status | Signature (online) |
|---|---|---|---|
| `cpsv:Service` | — | ONLINE ONLY | owl:Class; rdfs:subClassOf l0:Object; existential restrictions on cpsv:hasChannel, cpsv:hasAuthenticationMethod, ro:hasRiT |
| `cpsv:Output` | — | ONLINE ONLY | owl:Class; rdfs:subClassOf l0:Object; l0:name some rdfs:Literal |
| `cpsv:Channel` | — | ONLINE ONLY | owl:Class; rdfs:subClassOf l0:Object; exactly 1 cpsv:hasChannelType cpsv:ChannelType |
| `cpsv:producesOutput` | — | ONLINE ONLY | owl:ObjectProperty; rdfs:domain cpsv:Service; rdfs:range cpsv:Output |
| `cpsv:hasChannel` | — | ONLINE ONLY | owl:ObjectProperty; owl:inverseOf cpsv:isChannelOf; rdfs:domain cpsv:Service; rdfs:range cpsv:Channel |
| `cpsv:hasChannelType` | — | ONLINE ONLY | owl:ObjectProperty; rdfs:domain cpsv:Channel; rdfs:range cpsv:ChannelType |

Channel types are concepts of the OntoPiA controlled vocabulary `https://w3id.org/italia/controlled-vocabulary/classifications-for-public-services/channel` (file `VocabolariControllati/classifications-for-public-services/channel/channel.rdf`, read 2026-12-01). Used: `011` Non telematico diretto / Direct non-electronic; `0121` Posta / Post; `023` Applicazione Web / Web Application; `025` App mobile / Mobile app (fixture only). Divergence to note: the published vocabulary types its concepts as `skos:Concept` and `cpsv:Channel`, while `cpsv:hasChannelType` has range `cpsv:ChannelType`. The profile references the concepts by IRI without importing the vocabulary, and the SHACL shapes check the channel type by namespace.

## Terms added for CQp7.1–CQp7.3 (verified 2026-12-01)

Same method: local snapshot compared with the online release files on GitHub. All agree.

| Term | Local file | Status | Signature (online) |
|---|---|---|---|
| `aop:PathPlan` | AOP.txt | AGREE | owl:Class; rdfs:subClassOf route:TripPlan; exactly 1 aop:hasTravellingMethod; exactly 1 route:isTripPlanOf aop:Path |
| `aop:hasTravellingMethod` | AOP.txt | AGREE | owl:ObjectProperty; rdfs:domain aop:PathPlan; rdfs:range aop:TravellingMethod |
| `aop:TravellingMethod` | AOP.txt | AGREE | owl:Class; rdfs:subClassOf l0:Description |
| `aop:Walking`, `aop:Cycling` | AOP.txt | AGREE | owl:NamedIndividual; aop:TravellingMethod |
| `aop:PathStage` | AOP.txt | AGREE | owl:Class; rdfs:subClassOf route:Stage |
| `route:hasTripPlan` | OntoPA_Route.txt | AGREE | owl:ObjectProperty; owl:inverseOf route:isTripPlanOf; rdfs:domain owl:Thing; rdfs:range route:TripPlan |
| `poi:PointOfInterest` | OntoPA_POI.txt | AGREE | owl:Class; exactly 1 clv:hasGeometry clv:Geometry; some poi:hasPOICategory |
| `poi:hasPOICategory` | OntoPA_POI.txt | AGREE | owl:ObjectProperty; rdfs:domain poi:PointOfInterest; rdfs:range poi:PointOfInterestCategory |
| `poi:PointOfInterestCategory` | OntoPA_POI.txt | AGREE | owl:Class; rdfs:subClassOf l0:Topic; some poi:POIcategoryName |
| `poi:POIcategoryName` | OntoPA_POI.txt | AGREE | owl:DatatypeProperty; rdfs:domain poi:PointOfInterestCategory; rdfs:range rdfs:Literal |
| `clv:hasGeometry` | OntoPA_CLV.txt | AGREE | owl:ObjectProperty; rdfs:domain owl:Thing; rdfs:range clv:Geometry |
| `clv:Geometry` | OntoPA_CLV.txt | AGREE | owl:Class; exactly 1 clv:lat, exactly 1 clv:long, max 1 clv:coordinate |
| `clv:lat`, `clv:long` | OntoPA_CLV.txt | AGREE | owl:DatatypeProperty, owl:FunctionalProperty; rdfs:subPropertyOf clv:coordinate (not used, see cq-coverage.md) |
| `l0:Characteristic` | OntoPA_l0.txt | AGREE | owl:Class (online: l0-AP_IT.rdf) |
| `poicat:cat_8_publicservice` | — | online only | skos:Concept, poi:PointOfInterestCategory in the OntoPiA vocabulary `poi-category-classification` |

Not verified (external, opengis.net unreachable): `geo:hasGeometry`, `geo:asWKT`, `geo:wktLiteral`, `geo:Geometry`, `uom:metre`. `spatialF:distance` is an Apache Jena function used only in the tests.

## Terms added for the VMVS stops and variants (verified 2026-12-01)

| Term | Local file | Status | Signature (online) |
|---|---|---|---|
| `route:Stage` | OntoPA_Route.txt | AGREE | owl:Class ("a stop during a trip or excursion"); exactly 1 route:stageOrdering xsd:int |
| `route:stageOrdering` | OntoPA_Route.txt | AGREE | owl:DatatypeProperty; rdfs:domain route:Stage; rdfs:range xsd:int; rdfs:subPropertyOf l0:positionInSequence |
| `route:numberOfStages` | OntoPA_Route.txt | AGREE | owl:DatatypeProperty; rdfs:domain route:Route; rdfs:range xsd:int ("total number of stages that form the route") |
| `route:hasAltRoute` | OntoPA_Route.txt | AGREE | owl:ObjectProperty; rdfs:subPropertyOf route:hasRoute; owl:inverseOf route:isAltRouteOf; rdfs:domain owl:Thing; rdfs:range route:Route |
| `l0:directlyPrecedes` | OntoPA_l0.txt | AGREE | owl:ObjectProperty; rdfs:subPropertyOf l0:precedes (transitive); rdfs:domain/range l0:Entity |
| `l0:hasFirstMember` | OntoPA_l0.txt | AGREE | owl:ObjectProperty; rdfs:subPropertyOf l0:hasMember; rdfs:domain l0:Sequence; rdfs:range l0:Entity |
| `l0:hasLastMember` | OntoPA_l0.txt | AGREE | owl:ObjectProperty; rdfs:subPropertyOf l0:hasMember; rdfs:domain l0:Entity; rdfs:range l0:Sequence (domain and range appear inverted upstream: the last stop is inferred to be an `l0:Sequence`; pre-existing in the 1.0 data, consistent under HermiT) |

`route:stageOrdering` is given only for the position on the main pathway: `route:Stage` allows exactly one value, so a stop shared by the main pathway and a variant cannot carry a second position.

## Terms added for CQp8.1–CQp8.7 (verified 2026-12-01)

Local file compared with the current online release (OntoPiA `latest`, ArCo `master`), signature by signature; differences only in blank-node labels are not reported.

| Term | Local file | Status | Signature (online) |
|---|---|---|---|
| `aop:hasTheme` | AOP.txt | AGREE | owl:ObjectProperty; rdfs:domain aop:Path; rdfs:range aop:PathTheme; owl:inverseOf aop:isThemeOf |
| `aop:PathTheme` | AOP.txt | AGREE | owl:Class ⊑ l0:Topic ("naturalistic, archaeological, cultural, historical and religious type") |
| `aop:Archaeological`, `aop:Cultural`, `aop:Historical`, `aop:Religious`, `aop:Naturalistic` | AOP.txt | AGREE | owl:NamedIndividual, aop:PathTheme |
| `aop:encountersPath` | AOP.txt | AGREE | owl:ObjectProperty, owl:SymmetricProperty; rdfs:domain/range aop:Path; owl:propertyChainAxiom (route:hasRoute l0:hasMember aop:encountersPathStage l0:isMemberOf inverse(route:hasRoute)) |
| `aop:encountersPathStage` | AOP.txt | AGREE (not used) | owl:ObjectProperty, owl:SymmetricProperty; rdfs:domain/range aop:PathStage; owl:versionInfo "unstable" |
| `aop:Path` disjointness | AOP.txt | AGREE | owl:disjointWith aop:TravellingMethod, route:Route, route:TripPlan |
| `route:crosses` | OntoPA_Route.txt | AGREE | owl:ObjectProperty; rdfs:domain route:Route; rdfs:range clv:SpatialObject; owl:inverseOf route:isCrossedBy |
| `route:routelLength` | OntoPA_Route.txt | AGREE | owl:DatatypeProperty; rdfs:domain route:Route; rdfs:range rdfs:Literal ("can be expressed in different measurement units") |
| `route:hasEstimatedDuration` | OntoPA_Route.txt | AGREE | owl:ObjectProperty; rdfs:domain route:TripPlan; rdfs:range ti:Duration |
| `route:hasLength` | OntoPA_Route.txt | AGREE (not used) | owl:ObjectProperty; rdfs:domain route:Route; rdfs:range mu:Value |
| `ti:Duration`, `ti:duration` | OntoPA_TI.txt | AGREE | owl:Class ⊑ ti:TemporalEntity; owl:DatatypeProperty, rdfs:domain ti:Duration, rdfs:range xsd:duration |
| `ti:hasTemporalEntity` | OntoPA_TI.txt | AGREE | owl:ObjectProperty; rdfs:domain owl:Thing; rdfs:range ti:TemporalEntity |
| `ti:TimeInstant`, `ti:date` | OntoPA_TI.txt | AGREE | owl:Class ⊑ ti:TemporalEntity, exactly 1 ti:date; ti:date rdfs:domain owl:Thing (fixture only) |
| `core:EventOrSituationInTime` | Arco_core.txt | AGREE | owl:Class ⊑ core:EventOrSituation ⊑ l0:EventOrSituation; some core:involves; some ti:hasTemporalEntity |
| `core:involves` | Arco_core.txt | AGREE | owl:ObjectProperty; rdfs:domain core:EventOrSituationInTime; rdfs:range owl:Thing; owl:inverseOf core:isInvolvedIn |
| `a-loc:OldTown` | Arco_location.txt | AGREE | owl:Class ⊑ clv:City (⊑ clv:AdminUnitComponent ⊑ … ⊑ clv:SpatialObject) |
| `arco:ArchaeologicalProperty` | Arco_arco.txt | AGREE | owl:Class ⊑ arco:TangibleCulturalProperty ⊑ arco:CulturalProperty ⊑ cis:CulturalEntity |
| `arco:ArchitecturalOrLandscapeHeritage` | Arco_arco.txt | AGREE | owl:Class ⊑ arco:ImmovableCulturalProperty ⊑ arco:TangibleCulturalProperty |
| `arco:HistoricOrArtisticProperty` | Arco_arco.txt | AGREE | owl:Class ⊑ arco:MovableCulturalProperty |

Searched and not found in ArCo or OntoPiA (local and online): a property relating a place or a route to an event it commemorates ("commemor": no match; `l0:hasTopic` and `a-cd:hasSubject` have range `l0:Topic` and `a-cd:Subject`); a term for "città d'arte"; an OntoPiA unit vocabulary usable with `mu:hasMeasurementUnit` (not verified).

## Release 1.1.0 re-verification (2026-12-01)

Before tagging 1.1.0 the whole set was checked again mechanically (`docs/validation-notes.md`, release 1.1.0): the 24 import files are byte-identical to the current online releases; all 108 ArCo, OntoPiA and `cis:` IRIs used in the repository are declared in the import closure and none is deprecated; their signatures agree with the local snapshot, except that the CPSV terms are online only (above) and `l0:name` is also declared `owl:AnnotationProperty` in the OntoPiA Language module (upstream defect, new in the closure through CPSV). The eight controlled-vocabulary IRIs exist in the current vocabulary files.

| Term | Source | Status | Signature |
|---|---|---|---|
| `geo:hasGeometry` | OGC GeoSPARQL 1.0 vocabulary, copy bundled in jena-geosparql 5.6.0 | external reuse, verified in that file | owl:ObjectProperty; rdfs:domain geo:Feature; rdfs:range geo:Geometry |
| `geo:asWKT` | same | as above | owl:DatatypeProperty; rdfs:subPropertyOf geo:hasSerialization; rdfs:domain geo:Geometry; rdfs:range geo:wktLiteral |
| `geo:Geometry` | same | as above | owl:Class; rdfs:subClassOf geo:SpatialObject; owl:disjointWith geo:Feature |
| `geo:wktLiteral` | same | as above | rdfs:Datatype |

opengis.net itself is still not reachable from the validation environment; `uom:metre` is not verified against an OGC file (it is resolved by Jena's unit registry in the tests).

## Terms used for CQp9.1–CQp9.3 (verified 2026-12-03)

OntoPiA terms: local file and current online release (raw.githubusercontent.com, italia/daf-ontologie-vocabolari-controllati, `Ontologie/<name>/latest`) agree. SKOS: W3C namespace document `https://www.w3.org/2009/08/skos-reference/skos.rdf`, read 2026-12-03. Data Cube and SDMX-RDF: source files of the W3C Recommendation in UKGovLD/publishing-statistical-data (`specs/src/main/vocab/cube.ttl`, `sdmx-dimension.ttl`, `sdmx-measure.ttl`); `https://www.w3.org/ns/qb.ttl` did not resolve on 2026-12-03.

| Term | Local file | Status | Signature |
|---|---|---|---|
| `route:crosses` | OntoPA_Route.txt | AGREE (already listed for CQp8.4) | owl:ObjectProperty; rdfs:domain route:Route; rdfs:range clv:SpatialObject |
| `aop:Pathway` | AOP.txt | AGREE | rdfs:subClassOf route:Route |
| `clv:City` | OntoPA_CLV.txt (v2.0) | AGREE | rdfs:subClassOf clv:AdminUnitComponent ⊑ clv:AddressComponent ⊑ clv:Feature ⊑ clv:SpatialObject |
| `clv:hasSpatialCoverage` | OntoPA_CLV.txt (v2.0) | AGREE | owl:ObjectProperty; rdfs:domain owl:Thing; rdfs:range clv:Feature |
| Municipality IRIs | — | online only | OntoPiA vocabulary `VocabolariControllati/territorial-classifications/cities/cities.ttl` (source ISTAT 2022–2023): concepts typed skos:Concept, clv:City, clv:Feature; skos:notation = ISTAT code; one concept per validity interval |
| `skos:member` | — | external reuse, verified | owl:ObjectProperty; rdfs:domain skos:Collection; rdfs:range skos:Concept ∪ skos:Collection |
| `skos:Collection`, `skos:Concept`, `skos:ConceptScheme`, `skos:inScheme`, `skos:prefLabel`, `skos:notation` | — | external reuse, verified | as in the SKOS namespace document |
| `qb:Observation`, `qb:DataSet` | — | external reuse, verified | owl:Class |
| `qb:dataSet` | — | external reuse, verified | owl:ObjectProperty; rdfs:domain qb:Observation; rdfs:range qb:DataSet |
| `sdmx-dimension:refArea`, `sdmx-dimension:refPeriod` | — | external reuse, verified | qb:DimensionProperty; no domain; rdfs:range rdfs:Resource |
| `sdmx-measure:obsValue` | — | external reuse, verified | qb:MeasureProperty; no domain or range |
| `dcterms:type` | — | external reuse, verified 2026-12-04 | rdf:Property, subproperty of dc:type; no range on the current DCMI term page; recommended practice is a controlled vocabulary |
| AGROVOC `c_34241` | — | external reuse by IRI, verified 2026-12-04 | skos:Concept "designation of origin"@en, "Denominazione di origine"@it; alt. labels include protected designation of origin, DOP, DOC; used as `dcterms:type` of PDO concepts |
