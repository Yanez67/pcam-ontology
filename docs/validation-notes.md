# Validation notes

## Unsatisfiable classes in the import closure (HermiT, 2026-11-30)

HermiT finds the ontology consistent. Seven classes are unsatisfiable. All of them are defined in ArCo 2.0 modules; none is in `pcam:`, and none is reused by `pcam:` (directly, as a superclass of a reused class, or in the VMVS data, the SHACL shapes or the CQ tests). They are upstream issues of ArCo.

| Class | Italian label (`rdfs:label@it`) | ArCo module | Local file |
| --- | --- | --- | --- |
| `arco:CartographicClassification` | Classificazione cartografica | arco | `imports/arco-arco.owl` |
| `arco:CartographicSymbol` | Simbolo cartografico | arco | `imports/arco-arco.owl` |
| `arco:CartographicTheme` | Tema cartografico | arco | `imports/arco-arco.owl` |
| `arco:ThematicCategory` | Categoria tematica | arco | `imports/arco-arco.owl` |
| `a-cd:AudioDocumentation` | Documentazione audio | context-description | `imports/arco-context-description.owl` |
| `cd:Roof` (`https://w3id.org/arco/ontology/construction-description/Roof`) | Copertura | construction-description | `imports/arco-construction-description.owl` |
| `a-cat:InformationForm` | Modulo informativo | catalogue | `imports/arco-catalogue.owl` |

The cause has been traced for `a-cat:InformationForm` only: in `arco-catalogue.owl` it is a subclass of `a-cat:CatalogueRecord ⊑ a-cat:Record`, and the same file declares `AllDisjointClasses(a-cat:AdditionalForm, a-cat:AlternativeIdentifier, a-cat:CatalogueRecordVersion, a-cat:InformationForm, a-cat:Record)`. The class is marked `owl:deprecated true` (replaced by `a-cat:CatalogueRecordMODI`). The causes of the other six have not been traced.

Protégé 5.6 lists six classes under `owl:Nothing`; the missing one is `a-cat:InformationForm` ("Modulo informativo"). The HermiT command line reports all seven both on the import closure and on the single merged file `pcam-merged.owl`. Why Protégé omits the deprecated class has not been verified.

## OOPS! scan (2026-11-30)

Run by the author on the web service, on an RDF/XML export from Protégé without imports. OOPS! is not reachable from the validation environment, so it is not part of `scripts/validate.py`.

| Pitfall | Cases | Level | Assessment |
| --- | --- | --- | --- |
| P04 Creating unconnected ontology elements | 7 | Minor | Not an error, see below. |
| P08 Missing annotations | 7 | Minor | Not an error, see below. |
| P10 Missing disjointness | ontology-wide | Important | Not applied, see below. |

No critical pitfalls.

**P04 and P08.** The seven cases are the same for both pitfalls: `aop:Path`, `aop:Pathway`, `aop:PathStage`, `aop:SupportService`, `a-cd:DesignationInTime`, `cis:CulturalEntity`, `pcam:AttestationDocument`. They coincide exactly with the seven classes used as `rdf:type` in `instance-data/vmvs/vmvs.ttl`, and three of them (`aop:Pathway`, `aop:SupportService`, `a-cd:DesignationInTime`) do not occur in `pcam.ttl` at all. The scanned file was therefore the VMVS data, exported without its import of `pcam.ttl`. In that file every class is only referenced, never defined, so OOPS! finds no annotations or axioms for them. `pcam:AttestationDocument` is flagged for the same reason: its labels, comments and `rdfs:subClassOf l0:Object` are in `pcam.ttl`. `pcam:MediationDevice` is not flagged because the VMVS data do not use it. No duplicate or misspelt IRI exists: `pcam:AttestationDocument` is spelled identically in the class declaration and in the range of `pcam:hasAttestationDocument` (checked with rdflib). Every `pcam:` term has `rdfs:label` and `rdfs:comment` in English and Italian and `rdfs:isDefinedBy` (step 2 of `scripts/validate.py`). A scan of `ontology/latest/pcam.ttl` itself is still to be run.

**P10, disjointness of `pcam:AttestationDocument` and `pcam:MediationDevice`.** The axiom is not added. A disjointness axiom is universal (checklist D): no individual could ever be both. That is not defensible: a credential can carry a map, stage descriptions and notes on the cultural sites, so it also interprets the route for the walker, and a guidebook can include a credential section. Being an attestation document and being a mediation device are two functions that one artefact can hold together. No disjointness is asserted between `pcam:` classes and external classes either, since that would add axioms about terms that `pcam:` does not own.

## OOPS! scan of the full import closure (2026-11-30)

Second run by the author on the web service, this time with the import closure included. It is kept separate from the scan above, which covered the VMVS data only. Pitfall lists were checked against the reused terms (every prefixed term in `pcam.ttl`, `vmvs.ttl`, the shapes, the test fixture and the CQ queries, plus `schema:Audience`) and against the local copies of the official release files in `ontology/latest/imports/`.

| Pitfall | Cases | Level | `pcam:` terms | Reused terms flagged |
| --- | --- | --- | --- | --- |
| P04 Creating unconnected ontology elements | 21 | Minor | none | none (CLV, l0, MU, CPEV, TI, cis, bibframe, ArCo classes) |
| P05 Defining wrong inverse relationships | 9 | Critical | none | none (all ArCo inverse pairs, e.g. `core:hasCategory`/`core:isCategoryOf`, `a-cd:involvesCollection`/`a-cd:isCollectionIn`) |
| P07 Merging different concepts in the same class | 18 | Minor | none | none (classes named "…Or…", e.g. `l0:EventOrSituation`, `a-cd:SourceOrDocument`; a naming heuristic) |
| P08 Missing annotations | 192 | Minor | none | `schema:Audience`, `l0:Object`, `ro:Role`, `ti:TimeInterval`, `ti:atTime`, `l0:hasMember`, `l0:name`, `ti:date` |
| P11 Missing domain or range in properties | 125 | Important | none | `ti:atTime`, `l0:hasMember`, `l0:name`, `ti:date` |
| P12 Equivalent properties not explicitly declared | 67 | Important | none | `a-cd:hasDesignationInTime` (paired with `a-dd:hasDesignationInTime`) |

**No `pcam:` term is flagged.** No IRI under `https://w3id.org/pcam/` appears in any list. **P10 (missing disjointness) does not appear in this run.**

**Reused terms, compared with the source files.**

- `schema:Audience`: `pcam.ttl` declares it as `owl:Class` with no annotations, by design (no axioms or annotations on external terms). Its definition is on schema.org.
- `l0:Object`, `ro:Role`, `ti:TimeInterval`, `ti:atTime`, `l0:hasMember`, `ti:date`: the local OntoPiA files give each of them `rdfs:label` and `rdfs:comment` in Italian and English, and give the properties a domain and range (`ti:atTime` owl:Thing → `ti:TimeInterval`; `l0:hasMember` `l0:Collection` → `l0:Entity`; `ti:date` owl:Thing → a datatype union). The P08 and P11 flags therefore do not match the release files. A likely reading, not verified, is that OOPS! did not load the l0, TI and RO modules themselves and saw these terms only as references from other modules.
- `l0:name`: true upstream. In `imports/l0.rdf` it has domain owl:Thing and range rdfs:Literal but no `rdfs:label` or `rdfs:comment`.
- `a-cd:hasDesignationInTime` / `a-dd:hasDesignationInTime`: two properties with the same labels and different ranges (`a-cd:DesignationInTime`, `a-dd:DesignationInTime`). In `imports/arco-denotative-description.owl` the `a-dd` one is marked `owl:deprecated true`. The profile uses the non-deprecated `a-cd` property, so the pair confirms the choice; declaring them equivalent would be an axiom on external terms and is not done.

**Impact on the profile.** None. No `pcam:` axiom depends on the annotations of external terms, and HermiT, SHACL and the CQ tests run on the local release files, where the domains and ranges listed above are present. The missing annotations on `l0:name` and the remaining P05, P11 and P12 cases are upstream issues of ArCo and OntoPiA; `pcam:` adds nothing to fix them.

## FOOPS! assessment (2026-12-01)

Run by the author on `https://w3id.org/pcam` (release 1.0), overall score 74%. Persistent IRI, resolution, content negotiation (HTML and RDF), version IRI, license, labels and definitions of all terms passed. The failing checks and what 1.0.1 does about them:

| Check | Missing in 1.0 | 1.0.1 |
| --- | --- | --- |
| OM1 minimum metadata | title (`rdfs:label` is not accepted) | `dcterms:title` en, it |
| OM2 recommended metadata | creation date, citation | `dcterms:created`, `dcterms:bibliographicCitation` |
| OM3 detailed metadata | DOI, publisher, logo, status, source, issued | `bibo:doi`, `dcterms:publisher`, `bibo:status`, `dcterms:source`, `dcterms:issued`; no logo |
| OM5.1 / OM5.2 provenance | creation date; issued, publisher | as above; `owl:priorVersion` for the previous version |
| FIND2 prefix in prefix.cc or LOV | not registered | registration by the author (outside the ontology) |
| FIND3, FIND_3_BIS registry | not in LOV | submission to LOV by the author |

`dcterms:issued` was not in the 1.0 header at all: it was left out when the header was written, not misread by FOOPS!. The `bibo:` terms were checked in the BIBO release file (`bibo.owl`, structureddynamics/Bibliographic-Ontology-BIBO): `bibo:doi` is a datatype property, `bibo:status` an object property with range `bibo:DocumentStatus`, and `bibo:status/published` an individual of that class. In pcam they are used only as ontology annotations; no axiom about them is added.

The version IRI is `https://w3id.org/pcam/1.0.1`, not 1.1, because the change is a metadata-only patch and 1.1 is reserved for the backlog in `docs/cq-coverage.md`. The w3id.org rules of release 1.0 accepted only major.minor version IRIs, so `w3id/pcam/.htaccess` now also accepts major.minor.patch; until that update is merged on perma-id/w3id.org, `https://w3id.org/pcam/1.0.1` does not resolve.
