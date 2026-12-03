# Proposed extensions for Atlas of Paths

Draft, 2026-12-03. Author: Andrea Viani (pcam). Status: proposal, not yet submitted to the maintainers of Atlas of Paths.

Atlas of Paths (AoP, `https://w3id.org/italia/onto/AtlasOfPaths/`, prefix `aop:`) is the OntoPiA ontology for the logistic structure of a walking path: path, pathways, stages, plans per travelling method, support services, signposting, nearby points of interest. It was published in 2019 (version 0.3, 24 April 2019) and its content has not changed since; the README of `Ontologie/AtlasOfPaths` in `italia/dati-semantic-assets` still marks it as unstable. The proposals below are therefore addressed to whoever maintains it today (see the maintenance questions in the draft issue `issue-aop-manutenzione.md` and issue #323 on `italia/dati-semantic-assets`).

pcam is an application profile that reuses AoP by IRI and adds what the cultural heritage of a path requires. Versions 1.1 and 1.2 of pcam also answered three logistic competency questions (CQp7.1–CQp7.3). In 1.3.0 they were withdrawn from pcam, because they describe the logistics of a path rather than its heritage, and the six `pcam:` terms that answered them were deprecated (kept until 2.0 for the stability of published IRIs). They are proposed here as extensions of AoP, where they belong.

All AoP terms cited below were checked on 2026-12-03 in the local copy used by pcam (`ontology/latest/imports/AtlasOfPaths.rdf`, identical to v0.3) and in the current online release (`Ontologie/AtlasOfPaths/latest/AtlasOfPaths-AP_IT.ttl` on `italia/dati-semantic-assets`, branch `master`). The two agree. Names in the `aop:` namespace below are **proposed names**: they do not exist in AoP.

## 1. Logistic extensions (from pcam CQp7.1–CQp7.3)

### 1.1 Detour distance per travelling method (pcam CQp7.1)

**Question.** Which points of interest lie within the detour distance allowed from the track of a path, for each travelling method?

**Gap in AoP.** `aop:hasNearbyPointOfInterest` (domain `aop:PathStage`, range `poi:PointOfInterest`) states that a point of interest is "nearby", with no distance threshold and no dependence on the travelling method. A point 5 km from the track is a reasonable detour by bicycle and not on foot.

**Proposal.** A datatype property on the plan, since a plan already carries the travelling method (`aop:hasTravellingMethod`, domain `aop:PathPlan`, range `aop:TravellingMethod`):

```turtle
aop:maxDetourDistance a owl:DatatypeProperty ;
    rdfs:domain aop:PathPlan ;
    rdfs:range xsd:decimal ;
    rdfs:comment "Maximum distance, in metres, from the track within which a point of interest is considered reachable with a detour by whoever follows the plan."@en .
```

The buffer is computed at query time from geometries (GeoSPARQL distance functions), not stored. Values used in pcam 1.1–1.2 for the Via Matildica del Volto Santo: 2000 m on foot (`aop:Walking`), 10000 m by bicycle (`aop:Cycling`). Former pcam term: `pcam:maxDetourDistance` (deprecated).

**Prerequisite: a track geometry for `aop:Pathway`.** AoP has no property for the line geometry of a pathway; `aop:PathStage` is described as georeferenced, but only points can be attached. pcam used GeoSPARQL `geo:hasGeometry`/`geo:asWKT` on `aop:Pathway` (external reuse). A second obstacle is in CLV: `clv:lat` and `clv:long` are both sub-properties of `clv:coordinate`, which `clv:Geometry` restricts to one value, so a geometry with distinct latitude and longitude is inconsistent (verified with HermiT on 2026-12-01). The proposal asks AoP to state how the geometry of a pathway is given (GeoSPARQL or a revised CLV), so that distance queries are possible without local workarounds.

### 1.2 First-aid posts (pcam CQp7.2)

**Question.** Which first-aid posts lie within the detour distance of the track?

**Gap in AoP.** `aop:SupportService` (⊑ `l0:Object`) is linked to stages by `aop:hasSupportService` (domain `aop:PathStage`, range `aop:SupportService`) and typed by `aop:hasServiceType` (range `aop:ServiceType`, ⊑ `l0:Concept`), but `aop:ServiceType` has no named individuals. The OntoPiA POI category vocabulary has no first-aid category either (hospitals fall under the generic public-services category `cat_8_publicservice`).

**Proposal.** A controlled vocabulary of `aop:ServiceType` individuals, starting with first aid. A first-aid post near a stage is then an `aop:SupportService` with `aop:hasServiceType aop:FirstAid`, with no new property:

```turtle
aop:FirstAid a owl:NamedIndividual , aop:ServiceType ;
    rdfs:label "First aid"@en , "Primo soccorso"@it .
```

The same vocabulary would host the service type that pcam defines for CQp4.3 (`pcam:DocumentIssuanceService`, issuing or validating a pilgrim credential) and other common walker services (water point, luggage transfer, tourist information). Former pcam term: `pcam:FirstAidPost`, an individual of `poi:PointOfInterestCategory` narrower than `cat_8_publicservice` (deprecated). A matching category in the POI vocabulary would still help data that describe first-aid posts as points of interest rather than services.

### 1.3 Mobile network coverage (pcam CQp7.3)

**Question.** Which stages have no mobile network coverage, and which is the nearest first-aid post to each of them?

**Gap in AoP.** No term for network coverage in AoP, ArCo or OntoPiA (checked 2026-12-01 and 2026-12-03). `aop:SecurityLevel` (⊑ `l0:Characteristic`, on `aop:Pathway` through `aop:hasSecurityLevel`) concerns the safety of the pathway, not coverage, and is attached to the pathway rather than to the stage.

**Proposal.** An object property on the stage, following the pattern of `aop:SecurityLevel`, with a small controlled vocabulary:

```turtle
aop:MobileCoverage a owl:Class ; rdfs:subClassOf l0:Characteristic .
aop:hasMobileCoverage a owl:ObjectProperty ;
    rdfs:domain aop:PathStage ;
    rdfs:range aop:MobileCoverage .
aop:FullMobileCoverage , aop:PartialMobileCoverage , aop:NoMobileCoverage
    a owl:NamedIndividual , aop:MobileCoverage .
```

The value is a declaration of the data provider for the whole stage, not a measurement; operators' coverage maps stay external data. The nearest first-aid post then follows from 1.2 and from the stage geometry. Former pcam terms: `pcam:hasMobileCoverage` (range `l0:Characteristic`) and the three coverage individuals (deprecated).

**Test material.** The SPARQL queries, the synthetic fixture and the expected results of the three questions are in the pcam 1.2.0 release: `tests/geosparql/cq/CQp7.1.rq`, `CQp7.2.rq`, `CQp7.3.rq` and `tests/fixtures/cq-fixture.ttl` at tag `1.2.0` of `a-viani/pcam-ontology` (Apache Jena GeoSPARQL 5.6.0).

## 2. Gaps of AoP recorded in the competency-question document of pcam

The competency-question document of the profile (`CQ pcam profile.docx`, column "Copertura rispetto ad AoP") records, for each group of questions, what AoP does not cover. pcam fills these gaps with ArCo patterns, so they are not requests for AoP to duplicate ArCo; they are listed so that the maintainers can decide which belong in AoP and which are better left to alignment with ArCo.

| pcam CQ | Coverage in AoP (checked on the source file) | How pcam answers it | Possible change in AoP |
| --- | --- | --- | --- |
| CQp1.1–1.2, names of the path | Absent. AoP inherits only `l0:name` and `l0:description` from `l0:Description`; no designation pattern, no distinction between the institutional name and historical variants. | `a-cd:DesignationInTime`, `a-cd:AssignedDesignation`, `a-cd:CustomaryDesignation` (ArCo) | A documented alignment to the ArCo designation pattern, rather than a new AoP pattern. |
| CQp2.1–2.2, cultural entities at stages | Partial. `aop:hasNearbyPointOfInterest` links a stage to a `poi:PointOfInterest`, a generic geographic concept with no heritage semantics. | `pcam:hasRelatedCulturalEntity` → `cis:CulturalEntity` | A link from stages to cultural entities, or an alignment of `poi:PointOfInterest` with `cis:CulturalEntity` where they coincide. |
| CQp3.1–3.3, mediation | Partial. `aop:Signposting` does not distinguish interpretive from wayfinding signage; web presence through `sm:hasWebSite`. No term for guides, apps, audiovisual productions or audiences. | `pcam:MediationDevice`, `pcam:hasMediationDevice`, `pcam:hasTargetAudience` | A type for interpretive signposting; mediation devices may stay outside AoP. |
| CQp4.1–4.3, attestation documents | Partial. Support services exist, but `aop:ServiceType` has no named individuals; no type of document issued to the walker, no relation between such a document and the path. | `pcam:AttestationDocument`, `pcam:hasAttestationDocument`, `pcam:DocumentIssuanceService` | The service-type vocabulary of 1.2, with a credential-issuing service. |
| CQp5.1–5.3, intangible practices | Minimal. `aop:PathTheme` (`aop:Religious`, `aop:Cultural`, …) labels the whole path; no practices, transmission or recurrence. | `pcam:hasIntangiblePractice` with ArCo | None: heritage description belongs to ArCo. |
| CQp6.1–6.4, recognition of the path | Absent. No concept of recognition, classification or legal status. | `core:ClassificationInTime` (ArCo) | None, or an alignment note. |

The thesis chapter in which these proposals were first formulated is not among the files of this repository: this section is reconstructed from the competency-question document and must be checked by the author against the thesis before submission.

## 3. Defects found while reusing AoP

Checked on `latest`, identical to v0.3; listed also in the draft maintenance issue.

1. `aop:hasNearbyPointOfInterest` has two `rdfs:comment` tagged `@en`, one of which is Italian; the property has no `@it` comment.
2. `aop:isNearbyAccomodationOf` (inverse of `aop:hasNearbyAccommodation`) spells "accomodation" in its local name, English label and comments, and the comments refer to a non-existent "hasNearbyAccomodation".
3. `aop:encountersPath` is derived by the property chain `route:hasRoute` ∘ `l0:hasMember` ∘ `aop:encountersPathStage` ∘ `l0:isMemberOf` ∘ `route:hasRoute`⁻. Since `route:hasRoute` also links a plan (`aop:PathPlan` ⊑ `route:TripPlan`) to its pathway, the chain gives the plan the range `aop:Path`, which is disjoint with `route:TripPlan`: data that use both `aop:encountersPathStage` and plans per travelling method are inconsistent (HermiT, 2026-12-01). pcam does not use `aop:encountersPathStage` for this reason.
4. The version IRI `https://w3id.org/italia/onto/AtlasOfPaths/0.3` returns 404 for RDF media types (as other OntoPiA version IRIs).
5. `l0:hasLastMember`, used in a restriction of `aop:Pathway`: see issue #323 on `italia/dati-semantic-assets`.

## 4. How to submit

As an issue on `italia/dati-semantic-assets` (the repository formerly named `daf-ontologie-vocabolari-controllati`), after or together with the maintenance questions, or by e-mail to info@schema.gov.it. Section 1 can be submitted on its own; sections 2 and 3 are optional context.
