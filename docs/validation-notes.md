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
