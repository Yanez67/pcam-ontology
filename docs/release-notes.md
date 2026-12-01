# pcam 1.1.0 (in preparation)

Minor release. Not tagged yet.

- **CQp4.2 revised**: "Quali enti emettono, e quali distribuiscono, ciascun documento che attesta la partecipazione al cammino?" Issuing and distributing agents are stated on each `pcam:AttestationDocument` through `core:hasAgentRole`, any number per document, instead of on the path.
- New individual `pcam:DistributorRole` (`ro:Role`). `pcam:IssuerRole` comment updated. No new class or property; `pcam:hasAttestationDocument` unchanged; nothing deprecated.
- SHACL: agent roles of a document are validated; each `core:AgentRole` holds exactly one `core:hasRole`; a warning flags issuer or distributor roles still stated on a path.
- Migration from 1.0: move each `core:hasAgentRole` with `pcam:IssuerRole` from the `aop:Path` to the `pcam:AttestationDocument` it concerns.
- **New CQp4.4**: "Attraverso quali canali si può ottenere ciascun documento che attesta la partecipazione al cammino?" Reuses CPSV-AP_IT (`cpsv:Service`, `cpsv:producesOutput`, `cpsv:hasChannel`, `cpsv:Channel`, `cpsv:hasChannelType`) and the OntoPiA channel vocabulary. New import: `https://w3id.org/italia/onto/CPSV` (with COV and Language). No new `pcam:` term.
- **New CQp8.1–CQp8.7** (thematic routes of any kind: meeting paths, theme, loops, old towns, heritage by type, historical events, length and duration). No new `pcam:` term; reuse of `aop:hasTheme`, `aop:encountersPath`, `route:crosses`, `route:routelLength`, `route:hasEstimatedDuration`, `core:EventOrSituationInTime`, `core:involves`, `a-loc:OldTown` and ArCo heritage classes. Second case study: Sentiero dei disertori (Istoreco; track from Progetto MEMO, CC BY 4.0). `aop:encountersPathStage` is not used because of an AoP property-chain defect (`docs/cq-coverage.md`).
- Version IRI `https://w3id.org/pcam/1.1.0`, prior version `https://w3id.org/pcam/1.0.1`.

# pcam 1.0.1

Patch release: ontology metadata only. No class, property, individual or axiom changes from 1.0, so data and queries written for 1.0 are unaffected.

- Version IRI `https://w3id.org/pcam/1.0.1`, with `owl:priorVersion` `https://w3id.org/pcam/1.0`.
- Added to the ontology header, after a FOOPS! assessment (`docs/validation-notes.md`): `dcterms:title` (en, it), `dcterms:created`, `dcterms:issued`, `dcterms:publisher`, `dcterms:source` (Atlas of Paths and ArCo), `dcterms:bibliographicCitation`, `bibo:doi`, `bibo:status` (published).
- The documentation site now keeps every released version: `https://w3id.org/pcam/1.0` and `https://w3id.org/pcam/1.0.1` resolve to their own files and documentation. The w3id.org rules accept major.minor.patch version IRIs.

Files: `pcam.ttl` (source), `pcam.owl` (RDF/XML), `pcam.jsonld`, `pcam-merged.owl` (pcam with its whole import closure, no imports), `pcam-shapes.ttl`, `vmvs.ttl` (case-study data), and a zip with all of them.

Release 1.0: DOI 10.5281/zenodo.24713629. Deferred to 1.1: issuer per attestation document (CQp4.2), recurrence and continuity of intangible practices.
