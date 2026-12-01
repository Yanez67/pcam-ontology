# pcam 1.0

First release of the pcam application profile: Atlas of Paths (OntoPiA) extended with patterns reused from ArCo, to describe the cultural heritage of Italian walking routes. Case study: Via Matildica del Volto Santo.

- Ontology IRI `https://w3id.org/pcam`, version IRI `https://w3id.org/pcam/1.0`, namespace `https://w3id.org/pcam/`. License CC BY 4.0.
- Covers the 17 competency questions CQp1.1–CQp6.4 (`docs/cq-coverage.md`), each with a SPARQL test.
- New terms: 2 classes, 5 object properties, 1 annotation property, 5 individuals (see README). Every reused term verified in the local release files and online (`docs/term-verification.md`).
- Validation: HermiT consistent on the full import closure (7 classes unsatisfiable upstream in ArCo, none in pcam), SHACL conformance of the case-study data and of the test fixture, 17/17 CQ tests (`docs/validation-notes.md`).
- Documentation: https://a-viani.github.io/pcam-ontology/

Files: `pcam.ttl` (source), `pcam.owl` (RDF/XML), `pcam.jsonld`, `pcam-merged.owl` (pcam with its whole import closure, no imports), `pcam-shapes.ttl`, `vmvs.ttl` (case-study data), and a zip with all of them.

Deferred to 1.1: issuer per attestation document (CQp4.2), recurrence and continuity of intangible practices.
