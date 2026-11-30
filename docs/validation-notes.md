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

Run by the author on the web service, on `pcam.ttl` exported from Protégé as RDF/XML without the imports. OOPS! is not reachable from the validation environment, so it is not part of `scripts/validate.py`.

| Pitfall | Cases | Level | Assessment |
| --- | --- | --- | --- |
| P04 Creating unconnected ontology elements | 7 | Minor | Attributed to external terms referenced by IRI (not yet confirmed against the case list, see below). Without the imports, OOPS! sees them as bare declarations. |
| P08 Missing annotations | 7 | Minor | Same attribution. Every `pcam:` term has `rdfs:label` and `rdfs:comment` in English and Italian, and `rdfs:isDefinedBy` (checked by step 2 of `scripts/validate.py`). Annotations of external terms belong to their source ontologies and are not copied into `pcam:`. |
| P10 Missing disjointness | ontology-wide | Important | Not applied, see below. |

No critical pitfalls.

**External terms that `pcam.ttl` references without defining** (11): classes `aop:Path`, `aop:PathStage`, `aop:ServiceType`, `l0:Object`, `cis:CulturalEntity`, `arco:IntangibleCulturalProperty`, `a-cd:DesignationType`, `a-dd:CulturalPropertyType`, `ro:Role`, `schema:Audience`; property `l0:name`. The seven cases of P04 and P08 are expected to be among these. The case list shown by OOPS! has not been checked yet.

**P10, disjointness of `pcam:AttestationDocument` and `pcam:MediationDevice`.** The axiom is not added. A disjointness axiom is universal (checklist D): no individual could ever be both. That is not defensible: a credential can carry a map, stage descriptions and notes on the cultural sites, so it also interprets the route for the walker, and a guidebook can include a credential section. Being an attestation document and being a mediation device are two functions that one artefact can hold together. No disjointness is asserted between `pcam:` classes and external classes either, since that would add axioms about terms that `pcam:` does not own.
