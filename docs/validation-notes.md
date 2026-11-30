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
