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
| CQp5.1 | stage | `pcam:hasIntangiblePractice`, `arco:IntangibleCulturalProperty` | fixture |
| CQp5.2 | stage | `a-dd:hasCommunicationMedium`, `a-dd:CommunicationMedium`, `core:hasType`, `a-dd:CommunicationMediumType` | fixture |
| CQp5.3 | stage | `a-cd:hasCircumstance`, subclasses of `a-cd:Circumstance`, `core:hasType` `a-cd:CircumstanceType` | fixture |
| CQp6.1 | recognition | `core:hasClassificationInTime`, `core:ClassificationInTime`, `core:involvesAgent` | fixture |
| CQp6.2 | recognition | `ti:atTime`, `ti:TimeInterval`, `ti:date` | fixture |
| CQp6.3 | recognition | `core:hasConcept`, `core:Concept` | fixture |
| CQp6.4 | recognition | `core:hasClassificationSystem`, `core:ClassificationSystem` | fixture |

From a path to its stages the profile follows AoP: `aop:Path` `route:hasRoute` `aop:Pathway` `l0:hasMember` `aop:PathStage`.

## Pre-delivery checklist (project instructions, section 3)

**A — Subclass direction.** `pcam:AttestationDocument ⊑ l0:Object`: every attestation document is a durable object (`l0:Object`: "any entity that tends to be stable in time"). `pcam:MediationDevice ⊑ l0:Object`: holds for editorial products, applications and audiovisual productions; it excludes mediation that is an event (e.g. a guided walk), which would be `l0:EventOrSituation`. See open question 3.

**B — Domain and range.** All read in the source files and confirmed online (`docs/term-verification.md`). Arc directions: path → document, path → device, device → audience, stage → cultural entity, stage → practice.

**C — Universal quantifiers.** Comments avoid universal claims beyond the axioms. `pcam:CulturalRoute` is stated "independently of legal recognition status".

**D — Universal assertions in OWL.** `pcam:hasIntangiblePractice` has range `arco:IntangibleCulturalProperty ⊑ arco:CulturalProperty`, whose definition is a heritage *recognised* as part of national heritage. Every practice linked by this property is therefore inferred to be a recognised cultural property. This follows the anchoring in the CQ document; see open question 1. No `rdfs:subClassOf` is asserted between external classes; `aop:Path` is not made a subclass of `cis:CulturalEntity` (the VMVS individual is typed explicitly, and `a-dd:hasCulturalPropertyType` has domain `cis:CulturalEntity`).

**E — Consistency across occurrences.** The same domains and ranges are used in `pcam.ttl`, the SHACL shapes, the SPARQL tests, the README and this document.

**F — Unverified terms.** None. `schema:Audience` (external) was verified manually by the author on schema.org on 2026-11-30; all other reused terms in local files and online releases.

## Decisions taken with the author (2026-11-30)

1. **Number of CQs.** The CQ document lists 17 CQs (CQp1.1–CQp6.4). The two CQs on recurrence and continuity of intangible practices (`pcam:hasRecurrencePattern`, `pcam:continuityStatus`, still "da confermare") are deferred to a later version. Profile 1.0 covers 17 CQp; 1.1 adds CQp4.4 (2026-12-01).
2. **Intangible practices.** CQp5.1 is anchored on `arco:IntangibleCulturalProperty`, as in the CQ document. `pcam:IntangiblePractice`, `pcam:IntangiblePracticeType`, `pcam:CraftPractice`, `pcam:RitualPractice` and `pcam:PerformativePractice` are not created.
3. **Mediation devices.** `pcam:MediationDevice ⊑ l0:Object` is kept: event-like mediation (e.g. guided walks) is out of scope.
4. **Roles and relationship types.** `pcam:ProducerRole` (individual of `ro:Role`) is added for CQp3.2. The `a-cd:RelationshipType` individuals (`pcam:PhysicalProximity`, `pcam:HistoricalContinuity`, `pcam:DevotionalFunction`, `pcam:CommunityMemory`) are left out of 1.0, since no CQ uses them.

## Known limitations and backlog for 1.1

- ~~Issuer per document (CQp4.2).~~ Solved in 1.1: issuers and distributors are stated on each `pcam:AttestationDocument` (`docs/xd-iterations.md`, iteration 4.1).
- **Recurrence and continuity of intangible practices.** Two CQs deferred to a later version (author's decision, 2026-11-30).
