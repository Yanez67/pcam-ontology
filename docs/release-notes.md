# pcam 1.0.1

Patch release: ontology metadata only. No class, property, individual or axiom changes from 1.0, so data and queries written for 1.0 are unaffected.

- Version IRI `https://w3id.org/pcam/1.0.1`, with `owl:priorVersion` `https://w3id.org/pcam/1.0`.
- Added to the ontology header, after a FOOPS! assessment (`docs/validation-notes.md`): `dcterms:title` (en, it), `dcterms:created`, `dcterms:issued`, `dcterms:publisher`, `dcterms:source` (Atlas of Paths and ArCo), `dcterms:bibliographicCitation`, `bibo:doi`, `bibo:status` (published).
- The documentation site now keeps every released version: `https://w3id.org/pcam/1.0` and `https://w3id.org/pcam/1.0.1` resolve to their own files and documentation. The w3id.org rules accept major.minor.patch version IRIs.

Files: `pcam.ttl` (source), `pcam.owl` (RDF/XML), `pcam.jsonld`, `pcam-merged.owl` (pcam with its whole import closure, no imports), `pcam-shapes.ttl`, `vmvs.ttl` (case-study data), and a zip with all of them.

Release 1.0: DOI 10.5281/zenodo.24713629. Deferred to 1.1: issuer per attestation document (CQp4.2), recurrence and continuity of intangible practices.
