# pcam 1.0 as eXtreme Design iterations

## How to read this document

eXtreme Design (XD) is a pattern-based, test-driven ontology engineering method. Requirements are written as competency questions (CQs). They are grouped into small *stories*, each story is matched to Content Ontology Design Patterns (CODPs), and the patterns are reused and specialised into a module. Each module is tested against its CQs with unit tests and then integrated with the modules built before it (Presutti et al. 2009; Blomqvist, Hammar and Presutti 2016).

**This is a reconstruction.** Profile 1.0 was not built through successive iterations. The CQs and the choice of reused ArCo, AoP and OntoPiA terms come from the author's thesis, written before any code. The Turtle ontology, the SHACL shapes and the SPARQL tests were then written in one pass on 2026-11-30 and validated together. This document arranges that work after the fact into the XD structure: one iteration per CQ group, with the pattern, the resulting fragment, the unit test and the outcome. It does not claim that the work happened in this order. Each test listed here does exist in the repository and passes (`scripts/validate.py`, GitHub Actions on PR #1). Later versions (the deferred CQs on recurrence and continuity, the 1.1 CQs) can follow XD as actual iterations.

Pattern provenance is stated only where the source files declare it, through the OPLa annotations `opla:reusesPatternAsTemplate` / `opla:isNativeTo` or the module comments. Where the source declares no ODP, the reused element is called an "ArCo pattern" or an "AoP structure", not a CODP.

## Stories and iterations

| Iteration | Story (CQs) | Subject of the CQs | Main reused pattern |
| --- | --- | --- | --- |
| 0 | Route skeleton (prerequisite of all CQs) | path, pathway, stage | AoP / Route structure |
| 1 | Designation (CQp1.1, CQp1.2) | path | Time-Indexed Situation, via `a-cd:DesignationInTime` |
| 2 | Cultural entities at stages (CQp2.1, CQp2.2) | stage | ArCo `a-cd:ProtectiveMeasure` |
| 3 | Cultural mediation (CQp3.1–CQp3.3) | path | AgentRole (ArCo `core:AgentRole`) |
| 4 | Attestation (CQp4.1–CQp4.3) | path, stage | AgentRole; AoP support service |
| 5 | Intangible practices (CQp5.1–CQp5.3) | stage | ArCo `a-dd:CommunicationMedium`, `a-cd:Circumstance` |
| 6 | Institutional recognition (CQp6.1–CQp6.4) | recognition act | Time-Indexed Classification, via `core:ClassificationInTime` |

All tests run on the same knowledge base: the import closure, `ontology/latest/pcam.ttl`, `instance-data/vmvs/vmvs.ttl` (verified VMVS facts only) and `tests/fixtures/cq-fixture.ttl` (synthetic, `https://example.org/pcam-test/`). The expected rows are in `tests/cq/expected.json`.

---

### Iteration 0 — Route skeleton

**Requirement.** Every CQ starts from a path or from one of its stages, so the profile first needs a path whose stages can be reached.

**Reused structure.** AoP (`https://w3id.org/italia/onto/AtlasOfPaths`) with Route (`https://w3id.org/italia/onto/Route`): `aop:Path` `route:hasRoute` `aop:Pathway` (⊑ `route:Route` ⊑ `l0:Sequence`) `l0:hasMember` `aop:PathStage` (⊑ `route:Stage`). No ODP is declared in the AoP source file.

**Choice.** The path is the subject of the profile, and no `pcam:` class for the route is created: the route type is the individual `pcam:CulturalRoute` (`a-dd:CulturalPropertyType`). Discarded: `arco:CulturalProperty` for the route, because its definition requires recognition as national heritage, while the profile has to apply to routes regardless of their recognition status. The VMVS path is typed `cis:CulturalEntity` in the data. No `rdfs:subClassOf` axiom is added between `aop:Path` and `cis:CulturalEntity`, because not every path is a cultural entity.

**Fragment.** None in `pcam:` beyond the individual `pcam:CulturalRoute`. Data:

```turtle
pcam:ViaMatildicaDelVoltoSanto a aop:Path , cis:CulturalEntity ;
    a-dd:hasCulturalPropertyType pcam:CulturalRoute ;
    route:hasRoute pcam:vmvsMainPathway .
pcam:vmvsMainPathway a aop:Pathway ; route:numberOfStages "11"^^xsd:int ;
    l0:hasFirstMember pcam:mantovaStage ; l0:hasLastMember pcam:luccaStage .
```

**Test.** The property path `route:hasRoute/l0:hasMember` from path to stage is used by every stage-level CQ test (CQp2.x, CQp4.3, CQp5.x). SHACL: `pcsh:PathShape` requires at least one `route:hasRoute` to an `aop:Pathway`, and `pcsh:PathwayShape` requires members typed `aop:PathStage`.

**Outcome.** Passed.

---

### Iteration 1 — Designation (CQp1.1, CQp1.2)

**CQs.**
- CQp1.1 Qual è la denominazione adottata in sede istituzionale per il cammino? / Which designation has been adopted institutionally for the path?
- CQp1.2 Quali varianti onomastiche storicamente attestate definiscono l'identità territoriale del cammino? / Which historically attested name variants define the territorial identity of the path?

**Reused pattern.** `a-cd:DesignationInTime` (ArCo context-description, ⊑ `core:EventOrSituationInTime`), reached through `a-cd:hasDesignationInTime` ⊑ `core:hasEventOrSituationInTime`. ArCo core declares `core:hasEventOrSituationInTime` native to the Time-Indexed Situation ODP (`http://ontologydesignpatterns.org/cp/owl/timeindexedsituation.owl`). The designation type uses `core:hasType` (⊑ `core:hasConcept`) with individuals of `a-cd:DesignationType`.

**Choice.** AoP inherits only `l0:name` from `l0:Description`: a literal name cannot distinguish the institutional designation from historical variants. The designation pattern separates the name, its type and its validity (`core:current`). `a-cd:AssignedDesignation` marks the institutional designation, `a-cd:CustomaryDesignation` the customary variants.

**Fragment.** One new controlled-vocabulary individual, because ArCo has no designation type for acronyms:

```turtle
pcam:Acronym a owl:NamedIndividual , a-cd:DesignationType ;
    rdfs:label "Acronym"@en , "Acronimo"@it ;
    pcam:competencyQuestion "CQp1.2" .
```

**Unit tests.** `tests/cq/CQp1.1.rq`, `tests/cq/CQp1.2.rq`. Fixture: `ex:testAssignedDesignation`, `ex:testCustomaryDesignation`, `ex:testAcronym`. VMVS data: `pcam:vmvsAssignedDesignation` ("Via Matildica del Volto Santo"). SHACL: `pcsh:DesignationShape` and the qualified constraint in `pcsh:PathShape` (at least one `AssignedDesignation`). The negative fixture lacks it and is rejected.

**Outcome.** Passed: CQp1.1 returns 2 rows (VMVS and fixture), CQp1.2 returns 2 rows (fixture). CQp1.2 has no VMVS answer yet: historical variants still need a verified source (`instance-data/vmvs/README.md`).

---

### Iteration 2 — Cultural entities at stages (CQp2.1, CQp2.2)

**CQs.**
- CQp2.1 Quali entità di interesse culturale sono associate alle tappe del cammino?
- CQp2.2 Quali provvedimenti di tutela riguardano le entità di interesse culturale associate al cammino?

**Reused pattern.** `cis:CulturalEntity`; ArCo protective measure: `a-cd:hasProtectiveMeasure` (domain `cis:CulturalEntity`, range `a-cd:ProtectiveMeasure`). No ODP is declared on these terms.

**Choice.** Discarded: `aop:hasNearbyPointOfInterest` (domain `aop:PathStage`, range `poi:PointOfInterest`). Its range is a generic geographic concept with no heritage semantics, so it cannot reach ArCo descriptions such as protective measures. The link from stage to cultural entity therefore needs a new property, whose range `cis:CulturalEntity` opens the ArCo descriptions.

**Fragment.**

```turtle
pcam:hasRelatedCulturalEntity a owl:ObjectProperty ;
    rdfs:domain aop:PathStage ; rdfs:range cis:CulturalEntity ;
    pcam:competencyQuestion "CQp2.1" , "CQp2.2" .
```

**Unit tests.** `CQp2.1.rq`, `CQp2.2.rq`. Fixture: `ex:testStageA` → `ex:testChurch` → `ex:testProtectiveMeasure`. VMVS: `pcam:luccaStage` → `pcam:voltoSanto`. SHACL: `pcsh:PathStageShape`, `pcsh:RelatedCulturalEntityShape`.

**Outcome.** Passed (CQp2.1: 2 rows; CQp2.2: 1 row, fixture only).

---

### Iteration 3 — Cultural mediation (CQp3.1–CQp3.3)

**CQs.**
- CQp3.1 Quali forme di mediazione culturale si sviluppano attorno al cammino?
- CQp3.2 Da quale soggetto sono prodotte le forme di mediazione culturale sviluppate attorno al cammino?
- CQp3.3 A quali pubblici si rivolgono le forme di mediazione culturale sviluppate attorno al cammino?

**Reused pattern.** For CQp3.2, `core:AgentRole` with `core:hasAgentRole`, `core:hasRole` (range `ro:Role`) and `core:hasAgent`. The ArCo context-description module declares reuse of the AgentRole ODP (`http://www.ontologydesignpatterns.org/cp/owl/agentrole.owl`) as a template. For CQp3.3, `schema:Audience` (external reuse from schema.org).

**Choice.** No reference ontology covers editorial products, dedicated applications or audiovisual productions about a route, nor target audiences. Discarded:
- `a-dd:hasCommunicationMedium`, whose domain is `cis:CulturalEntity` and which describes how an intangible property is transmitted, not how a route is interpreted for its publics;
- `aop:Signposting`, which does not separate interpretation from orientation;
- `sm:hasWebSite`, which covers web presence only.

A new class is therefore needed. `pcam:MediationDevice ⊑ l0:Object` means that event-like mediation, such as a guided walk, is out of scope (author's decision, 2026-11-30). The producer is a new role individual, since ArCo declares no role individuals in the ontology.

**Fragment.**

```turtle
pcam:MediationDevice a owl:Class ; rdfs:subClassOf l0:Object .
pcam:hasMediationDevice a owl:ObjectProperty ;
    rdfs:domain aop:Path ; rdfs:range pcam:MediationDevice .
pcam:hasTargetAudience a owl:ObjectProperty ;
    rdfs:domain pcam:MediationDevice ; rdfs:range schema:Audience .
pcam:ProducerRole a owl:NamedIndividual , ro:Role ; l0:name "Producer"@en , "Produttore"@it .
```

**Unit tests.** `CQp3.1.rq`, `CQp3.2.rq`, `CQp3.3.rq`. Fixture: `ex:testGuidebook`, `ex:testProducerAgentRole` → `ex:testPublisher`, `ex:testFamilies`. SHACL: `pcsh:MediationDeviceShape`, `pcsh:AgentRoleShape`.

**Outcome.** Passed (1 row each, fixture only). No VMVS mediation devices have been verified yet.

---

### Iteration 4 — Attestation (CQp4.1–CQp4.3)

**CQs.**
- CQp4.1 Quali documenti attestano la partecipazione progressiva al cammino?
- CQp4.2 Da quale ente sono emessi i documenti che attestano la partecipazione progressiva al cammino? (1.0 wording; revised in iteration 4.1)
- CQp4.3 In quali tappe del cammino è disponibile il servizio che rilascia o convalida il documento di attestazione?

**Reused pattern.**
- CQp4.2: AgentRole, as in iteration 3.
- CQp4.3: the AoP support-service structure: `aop:PathStage` `aop:hasSupportService` `aop:SupportService` `aop:hasServiceType` `aop:ServiceType`. AoP declares no individuals of `aop:ServiceType`.

**Choice.** AoP leaves uncovered the type of document issued to the walker and the relation between that document and the path as a whole. Hence a new class and property. Discarded: the ArCo documentation classes `a-cd:Documentation` (⊑ `l0:Object`), `a-cd:Certification` and `a-cd:SourceOrDocument` (both ⊑ `a-cd:Documentation`). Reached through `a-cd:hasDocumentation`, they describe materials that document an entity ("documentation related to the cultural entity described in a catalogue record"), while an attestation document certifies a walker's participation and does not document the path; `pcam:isAttestedBy` (withdrawn in thesis §3.6.3) and the earlier class names `pcam:CredenzialeDelPellegrino` and `pcam:DocumentoDiAttestazione`.

Following the CQ document, the issuer role hangs on the path, not on each document. With several documents and several issuers, the profile cannot yet say which body issues which document: this is a known limitation, deferred to version 1.1 (author's decision, 2026-11-30).

P10 (OOPS!) suggested making the classes disjoint. Disjointness with `pcam:MediationDevice` is not asserted, because a credential with maps and stage notes also mediates (checklist D).

**Fragment.**

```turtle
pcam:AttestationDocument a owl:Class ; rdfs:subClassOf l0:Object .
pcam:hasAttestationDocument a owl:ObjectProperty ;
    rdfs:domain aop:Path ; rdfs:range pcam:AttestationDocument .
pcam:IssuerRole a owl:NamedIndividual , ro:Role .
pcam:DocumentIssuanceService a owl:NamedIndividual , aop:ServiceType .
```

**Unit tests.** `CQp4.1.rq`, `CQp4.2.rq`, `CQp4.3.rq`. VMVS: `pcam:credenzialeVMVS`, `pcam:testimoniumVMVS`, and `pcam:luccaTestimoniumService` at `pcam:luccaStage`. Fixture: `ex:testCredential`, `ex:testIssuerAgentRole`, `ex:testIssuanceService`. SHACL: `pcsh:AttestationDocumentShape`, `pcsh:SupportServiceShape`. The negative fixture has a document without a name and a service without a type, and is rejected.

**Outcome.** Passed (CQp4.1: 3 rows; CQp4.2: 1 row, fixture only; CQp4.3: 2 rows). The issuing body of the VMVS documents is still to be verified.

---

### Iteration 4.1 — Issuing and distributing agents per document (CQp4.2, version 1.1)

**Story.** On a walking route the attestation documents are usually issued by one body and handed out by many: hostels, bars, stage information points. In 1.0 the issuer role hung on the path, so with several documents and agents the profile could not say who issues or distributes what.

**CQ (revised with the author, 2026-12-01).**
- CQp4.2 Quali enti emettono, e quali distribuiscono, ciascun documento che attesta la partecipazione al cammino?
- EN: Which agents issue, and which distribute, each document attesting participation in the path?

"Progressiva" is dropped: the final document (Testimonium) attests completion, not progress.

**Reused pattern.** ArCo AgentRole, as in iteration 3 (CQp3.2), with the document as subject. Verified on 2026-12-01 in `Arco_core.txt` and in the current ArCo release (`core.owl`, master), which agree: `core:hasAgentRole` domain `owl:Thing`, range `core:AgentRole`; `core:hasRole` domain `core:AgentRole`, range `ro:Role`; `core:hasAgent` domain `core:AgentRole`, range `core:Agent`. AoP (`AOP.txt` and current `AtlasOfPaths-AP_IT.rdf`) has no property relating a support service or a document to a provider, and no role individuals; ArCo and OntoPiA declare no issuer or distributor role.

**Choice.** No new class or property. One new controlled-vocabulary individual, `pcam:DistributorRole` (`ro:Role`); `pcam:IssuerRole` is kept and its comment now refers to a single document. A reuser states n agents with one `core:AgentRole` per agent–role pair; the same agent may hold both roles through two agent roles. Discarded: two new object properties (`pcam:issuedBy`, `pcam:distributedBy`), because the AgentRole pattern already covers the relation and keeps the profile uniform with CQp3.2.

The single-issuer case observed by the author is a typical situation, not a universal one (checklist C, D): neither OWL nor SHACL restricts the number of issuers or distributors per document. SHACL requires exactly one `core:hasRole` per `core:AgentRole`, so that each agent–role pair is explicit.

**Compatibility.** `pcam:hasAttestationDocument` is unchanged (Section 8 decision untouched); no term is deprecated. 1.0 data with the issuer on the path stay consistent (`core:hasAgentRole` has domain `owl:Thing`) but are no longer answered by CQp4.2; `pcsh:PathShape` raises a warning on them.

**Fragment.**

```turtle
pcam:DistributorRole a owl:NamedIndividual , ro:Role .
ex:credential a pcam:AttestationDocument ;
    core:hasAgentRole ex:ar1 , ex:ar2 , ex:ar3 .
ex:ar1 core:hasRole pcam:IssuerRole ;      core:hasAgent ex:association .
ex:ar2 core:hasRole pcam:DistributorRole ; core:hasAgent ex:association .
ex:ar3 core:hasRole pcam:DistributorRole ; core:hasAgent ex:hostel .
```

**Unit tests.** `CQp4.2.rq` now returns path, document, role and agent. Fixture: `ex:testCredential` (issuer `ex:testAssociation`; distributors `ex:testAssociation`, `ex:testHostel`) and `ex:testCertificate` (issuer `ex:testDiocese`). SHACL: `pcsh:AttestationDocumentShape` validates the agent roles of a document; `pcsh:AgentRoleShape` has `sh:maxCount 1` on `core:hasRole`. The negative fixture adds an agent role with two roles and is rejected with 6 violations (the validation script requires at least 6).

**VMVS data.** From the official page https://www.viamatildica.it/credenziale/ (read 2026-12-01): the credential is handed out at the Mantova infopoint and at the tourist information offices of Guastalla and Reggio Emilia; the Testimonium is requested at the ospitale di San Martino e Giacomo in Lucca. These are encoded as distributor roles. The page does not name the issuing body, so no issuer is stated for VMVS.

**Outcome.** Passed (CQp4.2: 8 rows, 4 VMVS and 4 fixture).

---

### Iteration 4.2 — Channels for obtaining a document (CQp4.4, version 1.1)

**Story.** A walker can obtain the VMVS credential by requesting it with the form on the official site and receiving it by post, or by collecting it in person at designated places along the route; the Testimonium is requested in person in Lucca. Other routes use apps, e-mail or shops. The profile could not say through which channels a document is obtained.

**CQ (approved by the author, 2026-12-01).**
- CQp4.4 Attraverso quali canali si può ottenere ciascun documento che attesta la partecipazione al cammino?
- EN: Through which channels can each document attesting participation in the path be obtained?

**Reused pattern.** CPSV-AP_IT, the OntoPiA ontology of public services: `cpsv:Service` `cpsv:producesOutput` `cpsv:Output`; `cpsv:Service` `cpsv:hasChannel` `cpsv:Channel` `cpsv:hasChannelType`, with the type taken from the OntoPiA channel vocabulary. Not in the local snapshot: verified online only (`docs/term-verification.md`). AoP has no channel notion; ArCo and the other imported OntoPiA modules have none either.

**Choice.** No new term in `pcam:`. The service that hands out a document is a `cpsv:Service` producing it; the document is also typed `cpsv:Output` in the data, without any `rdfs:subClassOf` between `pcam:AttestationDocument` and `cpsv:Output` (not every attestation document needs to be described as a service output). A service may have any number of channels, each with exactly one type (CPSV restriction). Where a document has a stage-level support service (CQp4.3), the same individual is typed both `aop:SupportService` and `cpsv:Service`. Discarded: a `pcam:ObtainingMode` vocabulary, because the OntoPiA channel vocabulary already covers web, post, in person, app, e-mail and telephone.

Online registration of the VMVS credential makes it valid; it is not a way to obtain it and is not modelled as a channel.

**Impact.** `pcam.ttl` now imports `https://w3id.org/italia/onto/CPSV`, which brings COV and Language into the closure (local copies and catalog entries added). `cpsv:Service` carries existential restrictions (some channel, some authentication method, some time-indexed role): in OWL they are inferred, not required, so a service without those statements remains consistent.

**Fragment.**

```turtle
ex:credentialService a cpsv:Service ;
    cpsv:producesOutput ex:credential ;
    cpsv:hasChannel ex:web , ex:post , ex:inPerson .
ex:web      a cpsv:Channel ; cpsv:hasChannelType channel:023 .
ex:post     a cpsv:Channel ; cpsv:hasChannelType channel:0121 .
ex:inPerson a cpsv:Channel ; cpsv:hasChannelType channel:011 .
```

**Unit tests.** `CQp4.4.rq`. VMVS: `pcam:credenzialeVMVSService` (web form, post, in person) and `pcam:luccaTestimoniumService` (in person), source https://www.viamatildica.it/credenziale/. Fixture: `ex:testCredentialService` (mobile app, post). SHACL: `pcsh:DocumentServiceShape`, `pcsh:ChannelShape`; the negative fixture adds a channel without type.

**Outcome.** Passed (CQp4.4: 6 rows, 4 VMVS and 2 fixture).

---

### Iteration 5 — Intangible practices (CQp5.1–CQp5.3)

**CQs.**
- CQp5.1 Quali pratiche di patrimonio immateriale sono localizzate lungo le tappe del cammino?
- CQp5.2 Attraverso quali modalità si trasmettono le pratiche di patrimonio immateriale localizzate lungo le tappe?
- CQp5.3 A quale tipo di occasione sono legate le pratiche di patrimonio immateriale localizzate lungo le tappe?

**Reused pattern.**
- `cis:CulturalEntity` as range (since 1.2; `arco:IntangibleCulturalProperty` in 1.0 and 1.1, still usable as explicit type for recognised practices).
- `a-dd:hasCommunicationMedium` → `a-dd:CommunicationMedium`, typed with `core:hasType` and `a-dd:CommunicationMediumType`. The denotative-description module declares Classification and Description-and-Situation ODPs as templates.
- `a-cd:hasCircumstance` (⊑ `core:hasEventOrSituationInTime`, so Time-Indexed Situation) → `a-cd:Circumstance`, its eight disjoint subclasses, and `a-cd:CircumstanceType`.

**Choice.** `aop:PathTheme` (individuals `Religious`, `Cultural`) labels the path as a whole and cannot model specific practices. Discarded on 2026-11-30 by the author: the `pcam:IntangiblePractice` / `pcam:IntangiblePracticeType` vocabulary, in favour of reuse. Consequence (checklist D): the range `arco:IntangibleCulturalProperty` makes every linked practice a cultural property in ArCo's sense. Recurrence and continuity of practices are deferred to a later version.

**Revision 1.2 (2026-12-02, author's decision).** The range becomes `cis:CulturalEntity`. Reason: checklist D. With `arco:IntangibleCulturalProperty` every practice linked to a stage, including commemorations or customs never formally recognised (e.g. along the Sentiero dei disertori), was inferred to be an `arco:CulturalProperty`, contradicting the choice of `cis:CulturalEntity` for the route. Alternative discarded: no range plus a SHACL constraint, because CQp5.2 already entails `cis:CulturalEntity` through the domain of `a-dd:hasCommunicationMedium`, so removing the range would not avoid the inference and would only make the axiom less explicit. Data valid under 1.1 stay valid (`arco:IntangibleCulturalProperty ⊑ arco:CulturalProperty ⊑ cis:CulturalEntity`). The fixture adds `ex:testCommemoration`, typed only `cis:CulturalEntity`; HermiT does not infer `arco:CulturalProperty` for it.

**Fragment.**

```turtle
pcam:hasIntangiblePractice a owl:ObjectProperty ;
    rdfs:domain aop:PathStage ; rdfs:range cis:CulturalEntity .
```

**Unit tests.** `CQp5.1.rq`, `CQp5.2.rq`, `CQp5.3.rq`. Fixture: `ex:testFestival`, typed `arco:IntangibleCulturalProperty`, with `a-dd:SingingCommunication` and an `a-cd:YearCycleCircumstance` of type `a-cd:ReligiousCircumstance`; since 1.2 also `ex:testCommemoration`, typed only `cis:CulturalEntity` (CQp5.1). SHACL: `pcsh:IntangiblePracticeShape`, `pcsh:CommunicationMediumShape`.

**Outcome.** Passed (fixture only; CQp5.1 two rows since 1.2, CQp5.2 and CQp5.3 one row each). Practices at VMVS stages are not encoded until the stage is confirmed on the route.

---

### Iteration 6 — Institutional recognition (CQp6.1–CQp6.4)

**CQs.**
- CQp6.1 Quali soggetti hanno riconosciuto il cammino come entità patrimoniale unitaria?
- CQp6.2 In quale momento il cammino è stato riconosciuto come entità patrimoniale unitaria?
- CQp6.3 Quale qualifica è stata attribuita al cammino in sede di riconoscimento?
- CQp6.4 In base a quale quadro di riferimento è avvenuto il riconoscimento del cammino?

**Reused pattern.** `core:ClassificationInTime`, which ArCo annotates with `opla:reusesPatternAsTemplate` → the Time-Indexed Classification ODP (`http://www.ontologydesignpatterns.org/cp/owl/timeindexedclassification.owl`). It is used with `core:involvesAgent`, `core:hasConcept`, `core:hasClassificationSystem`, and time through `ti:atTime` → `ti:TimeInterval` → `ti:date`.

**Choice.** AoP has no concept of recognition, classification or legal status. The single n-ary pattern answers all four CQs. No new term is needed.

**Fragment.** None in `pcam:`.

**Unit tests.** `CQp6.1.rq`–`CQp6.4.rq`. Fixture: `ex:testRecognition` with `ex:testRegion`, `ex:testRecognitionTime` (2020-01-01), `ex:testQualification`, `ex:testFramework`. SHACL: `pcsh:RecognitionShape`, `pcsh:DateShape`.

**Outcome.** Passed (1 row each, fixture only). The VMVS recognition data are still to be verified.

---

### Iteration 7 — Logistics of the path (CQp7.1–CQp7.3, versions 1.1–1.2; withdrawn in 1.3.0)

**Stories.** Points of interest within the detour distance of the track per travelling method; first-aid posts; stages without mobile coverage. Designed and tested in 1.1 (`docs/cq-coverage.md`).

**Review (2026-12-03).** The three stories describe the logistic structure of a path, which is the scope of Atlas of Paths, and not its cultural heritage, which is the scope of the profile. Author's decision: the stories leave pcam and become proposals for AoP (`docs/aop-extension-proposal.md`). The six terms are deprecated, not deleted, because their IRIs are published in releases with a DOI. No CQ of the profile depends on them; CQp8.7 keeps the path plans per travelling method, which are AoP terms.

### Iteration 8 — Thematic routes of any kind (CQp8.1–CQp8.7, version 1.1)

**Story.** The author wants the profile to describe not only devotional walks but also archaeological loops, art-city itineraries and historical routes such as the partisan trails of the Appennino reggiano. A route of this kind is short, often a loop, has a theme, goes through heritage of a given type and through places of historical events.

**CQ (approved by the author, 2026-12-01).**
- CQp8.1 Quali percorsi incontrano un altro percorso? (revised during testing: the stage was dropped, see below)
- CQp8.2 Qual è il tema di ciascun percorso?
- CQp8.3 Quali percorsi sono ad anello, cioè partono e arrivano nella stessa sosta?
- CQp8.4 Quali percorsi attraversano il centro storico di una città?
- CQp8.5 Quali beni archeologici, architettonici o storico-artistici si trovano lungo ciascun percorso?
- CQp8.6 Quali eventi storici si sono svolti nei luoghi attraversati dal percorso, e quando?
- CQp8.7 Qual è la lunghezza e la durata stimata di ciascun percorso?

**Reused patterns.** AoP theme (`aop:hasTheme`, `aop:PathTheme`) and path encounter (`aop:encountersPath`); Route (`route:crosses`, `route:routelLength`, `route:hasEstimatedDuration`); ArCo time-indexed situation (`core:EventOrSituationInTime`, `core:involves`) with TI; ArCo location (`a-loc:OldTown`) and heritage classes.

**Choice.** No new `pcam:` term. Each thematic route is an `aop:Path` in its own right (author's decision on the alternative `route:hasDeviation` of an existing path, because only a path has a theme). Loops are derived (same first and last stop). Events commemorated but located elsewhere are out of scope (author's decision). Test design: `aop:encountersPathStage` made the data inconsistent through the AoP property chain on `aop:encountersPath` combined with path plans linked by `route:hasRoute` (CQp7.x); the stage was removed from CQp8.1 (`docs/cq-coverage.md`).

**Fragment.**

```turtle
pcam:SentieroDeiDisertori a aop:Path ;
    aop:hasTheme aop:Historical ;
    route:hasRoute pcam:disertoriPathway .
pcam:disertoriPathway a aop:Pathway ;
    l0:hasFirstMember pcam:cervarezzaDisertoriStage ;
    l0:hasLastMember  pcam:cervarezzaDisertoriStage .
pcam:battagliaDelloSparavalle a core:EventOrSituationInTime ;
    core:involves pcam:sparavalleDisertoriStage .
```

**Unit tests.** `CQp8.1.rq`–`CQp8.7.rq`. Disertori data: theme, loop, event, length and duration (`instance-data/disertori/`). Fixture: `ex:testThematicPath` (archaeological loop crossing `ex:testOldTown`, with an archaeological site, a palace and a dated event). SHACL: `pcsh:PathShape` checks `aop:hasTheme` and `aop:encountersPath`; `pcsh:HistoricalEventShape`, `pcsh:TripPlanDurationShape`; the negative fixture adds a path whose theme is not an `aop:PathTheme`.

**Outcome.** Passed (CQp8.1: 2 rows, CQp8.2–8.7: 2, 2, 1, 2, 2, 2 rows).

---

## Integration and regression

**Integration.** The six modules share only reused external terms and the path–pathway–stage skeleton of iteration 0. They meet in one file, `pcam.ttl`, which imports AoP, ArCo (`arco` module), RO and TI. Integration testing checks the whole of it at once:
- HermiT on the full import closure plus data: consistent. Seven classes are unsatisfiable, all upstream in ArCo, none in `pcam:` or reused by it (`docs/validation-notes.md`).
- SHACL conformance of the VMVS data and of the fixture, and rejection of a negative fixture with at least 7 violations.
- The namespace policy: no term created outside `pcam:`, no axiom added to an external term.
- The annotation policy: labels and comments in English and Italian, `rdfs:isDefinedBy`, and a link from each class and property to its CQs through `pcam:competencyQuestion`.

**Regression.** `scripts/validate.py` reruns all CQ tests (18 in 1.1) and all checks on every push and pull request through GitHub Actions. A change that breaks an earlier story's test fails CI. New stories, such as the deferred CQs on recurrence and continuity, are to be added as new iterations: CQ, pattern selection, fragment, test, then integration against the existing suite.

## Ontology-level evaluation

- OOPS! (run by the author): no critical pitfalls; details in `docs/validation-notes.md`.
- Verification of the 53 reused terms against local snapshots and current official releases: `docs/term-verification.md`.

## References

- Presutti, V., Daga, E., Gangemi, A., Blomqvist, E. (2009). eXtreme Design with Content Ontology Design Patterns. In *Proceedings of the 2009 International Conference on Ontology Patterns (WOP 2009)*, CEUR-WS.org, vol. 516, pp. 83–97.
- Blomqvist, E., Hammar, K., Presutti, V. (2016). Engineering Ontologies with Patterns – The eXtreme Design Methodology. In P. Hitzler, A. Gangemi, K. Janowicz, A. Krisnadhi, V. Presutti (eds.), *Ontology Engineering with Ontology Design Patterns: Foundations and Applications*, Studies on the Semantic Web 25, AKA Verlag / IOS Press, pp. 23–50.
- Presutti, V., Gangemi, A. (2008). Content Ontology Design Patterns as Practical Building Blocks for Web Ontologies. In *Conceptual Modeling – ER 2008*, Springer, pp. 128–141.
