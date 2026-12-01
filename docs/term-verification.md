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
