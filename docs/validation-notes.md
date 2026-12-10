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

## Why the profile imports the ArCo root module (2026-12-03)

`pcam.ttl` imports `https://w3id.org/arco/ontology/arco`, the root module of the ArCo network, and no other ArCo module directly. The root module states in its `dc:description` that it "imports all the other modules": its `owl:imports` list the nine modules catalogue, clothing-description, construction-description, context-description, cultural-event, denotative-description, location, musical-instrument and natural-specimen-description. The last four enter the closure of pcam only through the root: no other ArCo module imports them. The local copy `imports/arco-arco.owl` is byte-identical to `ArCo-release/ontologie/arco/arco.owl` on ArCo `master` (checked 2026-12-03), so local and online sources agree.

**Why the root.** The ArCo terms reused by the profile and its data that are defined only in the root module are `arco:CulturalProperty`, `arco:IntangibleCulturalProperty`, `arco:ArchaeologicalProperty`, `arco:ArchitecturalOrLandscapeHeritage` and `arco:HistoricOrArtisticProperty`. The axiom `arco:CulturalProperty rdfs:subClassOf cis:CulturalEntity` is also stated only there. Through it, every individual typed with one of these classes is a `cis:CulturalEntity`: for example `arco:ArchaeologicalProperty` ⊑ `arco:TangibleCulturalProperty` ⊑ `arco:CulturalProperty` ⊑ `cis:CulturalEntity`. The SHACL shapes require `sh:class cis:CulturalEntity` on the path and on the objects of `pcam:hasRelatedCulturalEntity` and `pcam:hasIntangiblePractice`; in the test fixture `ex:testArchaeologicalSite`, `ex:testPalace` (objects of `pcam:hasRelatedCulturalEntity`) and `ex:testFestival` (object of `pcam:hasIntangiblePractice`) are typed only with ArCo subclasses, so the fixture conforms because of this hierarchy. The comment of `pcam:hasIntangiblePractice` relies on the same axiom.

**Alternative not adopted.** Importing only core, context-description, denotative-description and location, and citing the `arco:` classes by IRI without importing their module, was considered and discarded:
- the subclass chain to `cis:CulturalEntity` would be lost, so individuals typed only with ArCo subclasses would fail the SHACL shapes unless they were also typed `cis:CulturalEntity` by hand, and the reasoner would no longer connect recognised heritage to the cultural entities of the profile;
- copying the axiom `arco:CulturalProperty rdfs:subClassOf cis:CulturalEntity` into `pcam.ttl` is not allowed by the namespace policy (no redefinition of external axioms);
- `owl:imports` imports a whole ontology with its own imports; part of a module cannot be imported;
- the unsatisfiable classes are not a reason to reduce the imports: none of them is used by the profile and they do not make the ontology inconsistent. Of the seven unsatisfiable classes listed above, six are in modules that only the root brings in (four in the root itself, `cd:Roof` in construction-description, `a-cat:InformationForm` in catalogue), while `a-cd:AudioDocumentation` is in context-description, which a reduced import keeps. These counts follow from the modules where the classes are defined; a reduced closure has not been run through HermiT.

**Side effect to know.** The musical-instrument module adds to `a-dd:CommunicationMedium`, which the profile uses for CQp5.2 (`a-dd:hasCommunicationMedium`, shapes), two restrictions, `involvesSoloInstrument some MusicalInstrument` and `involvesAccompanyingInstrument some MusicalInstrument` (namespace `https://w3id.org/arco/ontology/musical-instrument/`) (`imports/arco-musical-instrument.owl`). These are existential restrictions: the reasoner infers an unnamed musical instrument for every communication medium, it does not require one in the data, and the closure stays consistent. The modelling choice is ArCo's, not pcam's; the profile does not assert anything on musical instruments. To be reported upstream together with the other ArCo defects.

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

## Release 1.1.0 (2026-12-01)

Validation of the release candidate (branch for 1.1.0, from `main` after pull request 11), required by section 11 of the project instructions before tagging.

**`scripts/validate.py`: all checks passed.**

| Step | Result |
| --- | --- |
| 1. Turtle well-formedness | every `.ttl` file parses |
| 2. Annotation policy | every `pcam:` term has `rdfs:label` and `rdfs:comment` (en, it) and `rdfs:isDefinedBy`; every class and property is linked to a CQ |
| 3. Namespace policy | no term created or axiomatised outside `pcam:` |
| 4. HermiT | ontology + import closure (24 modules, CPSV, COV and Language included) + VMVS and Disertori data + fixture: consistent; 7 unsatisfiable classes, all ArCo, the same as in 1.0; 0 in `pcam:` |
| 5. SHACL | `vmvs.ttl`, `vmvs-tracks.ttl`, `disertori.ttl`, `disertori-track.ttl`, `cq-fixture.ttl` conform; `invalid-fixture.ttl` rejected with the expected 13 violations |
| 6. SPARQL | 25 CQ tests pass (CQp1.1–CQp6.4, CQp4.4, CQp8.1–CQp8.7) |
| 7. GeoSPARQL | 3 CQ tests pass (CQp7.1–CQp7.3, Apache Jena GeoSPARQL 5.6.0) |

**Imports equal to the online releases.** The 24 files in `ontology/latest/imports/` were compared byte by byte with the files downloaded on 2026-12-01 from the URLs in `scripts/update_imports.py` (ArCo `master`, OntoPiA `latest`): all identical. The reasoner, SHACL and CQ results therefore hold for the current online versions.

**Reused terms.** All 108 ArCo, OntoPiA and `cis:` IRIs used in `pcam.ttl`, the shapes, the case-study data and fixtures, and the CQ queries are declared in the import closure, and none is `owl:deprecated`. Their logical signature (`rdf:type`, `rdfs:subClassOf`, `rdfs:domain`, `rdfs:range`, `rdfs:subPropertyOf`, `owl:inverseOf`, `owl:disjointWith`, `owl:equivalentClass`, `owl:deprecated`; blank nodes excluded) agrees with the local snapshot in the project folder for every term the snapshot contains. Two differences:

- The seven CPSV terms (CQp4.4) are not in the snapshot; they were verified online only (`docs/term-verification.md`).
- `l0:name` is a datatype property in the snapshot and in `l0.rdf`, but `Language.rdf` (OntoPiA Language module, imported by CPSV, new in 1.1) also declares it `owl:AnnotationProperty`. A property cannot be both a data property and an annotation property in OWL 2 DL, so the import closure is outside OWL 2 DL on this point. This is an upstream defect: HermiT reports the closure consistent, and the profile uses `l0:name` only as in 1.0 (with literals on individuals). Not blocking; to be reported to OntoPiA together with the other defects below.

The eight OntoPiA controlled-vocabulary IRIs used (channel `011`, `0121`, `023`, `025`; POI categories `cat_3_food`, `cat_6_travel`, `cat_7_geographical`, `cat_8_publicservice`) exist in the current vocabulary files on GitHub (`channel.rdf`, `poi-category-classification.ttl`), read 2026-12-01.

**GeoSPARQL.** opengis.net is not reachable from the validation environment. The terms were checked in the OGC GeoSPARQL 1.0 vocabulary file bundled with Apache Jena GeoSPARQL 5.6.0 (`schema/geosparql_vocab_all_v1_0_1_updated.rdf`): `geo:hasGeometry` (object property, domain `geo:Feature`, range `geo:Geometry`), `geo:asWKT` (datatype property, domain `geo:Geometry`, range `geo:wktLiteral`), `geo:Geometry` (class ⊑ `geo:SpatialObject`, disjoint with `geo:Feature`), `geo:wktLiteral` (datatype). Consequence of the domain: every `aop:Pathway` with a track is a `geo:Feature`, and every `clv:Geometry` with `geo:asWKT` is a `geo:Geometry`. HermiT run on the same closure plus this vocabulary: consistent, the same 7 unsatisfiable ArCo classes, so no individual is both a feature and a geometry. GeoSPARQL remains external reuse and is not imported. `uom:metre` is resolved by Jena's unit registry in the CQp7.x tests.

**Known upstream defects, annotated and not blocking:** the seven unsatisfiable ArCo classes above; `clv:Geometry` coordinate cardinality (`docs/cq-coverage.md`, CQp7.x); `l0:hasLastMember` with domain and range inverted (`docs/term-verification.md`); the property chain of `aop:encountersPath` (`docs/cq-coverage.md`, CQp8.x); `l0:name` as annotation property in `Language.rdf`.

### OOPS! scan of `pcam.ttl` (1.1.0)

Run on 2026-12-01 through the OOPS! REST service (`https://oops.linkeddata.es/rest`) on an RDF/XML serialisation of `ontology/latest/pcam.ttl` 1.1.0 with the `owl:imports` statements removed (with the imports, the web form did not return a result within ten minutes). This is the scan of the profile itself that the 1.0 notes left to be run. No critical pitfall.

| Pitfall | Cases | Level | Assessment |
| --- | --- | --- | --- |
| P08 Missing annotations | 2 | Minor | `l0:Object` and `schema:Audience`: external classes that `pcam.ttl` only references or types (`schema:Audience` as `owl:Class`, by design). Their annotations are in OntoPiA and on schema.org. No `pcam:` term. |
| P10 Missing disjointness | ontology-wide | Important | Not applied, for the reason given in the 1.0 scan above (an artefact can be both an attestation document and a mediation device). |
| P13 Inverse relationships not explicitly declared | 6 | Minor | `pcam:hasMediationDevice`, `pcam:hasRelatedCulturalEntity`, `pcam:hasIntangiblePractice`, `pcam:hasMobileCoverage`, `pcam:hasTargetAudience`, `pcam:hasAttestationDocument`. Not added: no CQ needs the inverse direction (SPARQL traverses a property in both directions), and section 5 of the project instructions allows a new `pcam:` property only when necessary. |
| P34 Untyped class | 12 | Important | `aop:Path`, `aop:PathStage`, `aop:PathPlan`, `aop:ServiceType`, `cis:CulturalEntity`, `a-dd:CulturalPropertyType`, `a-cd:DesignationType`, `arco:IntangibleCulturalProperty`, `poi:PointOfInterestCategory`, `l0:Object`, `l0:Characteristic`, `ro:Role`. All are declared `owl:Class` in the imported modules; they appear untyped only because the scanned file had no imports. `pcam.ttl` does not redeclare external classes (namespace policy, step 3 of `scripts/validate.py`). |

No IRI under `https://w3id.org/pcam/` is flagged except in P13.

### Checklist of section 3 on the diff 1.0.0..1.1.0

Scope: `pcam.ttl`, `pcam-shapes.ttl`, the case-study data, the fixtures and the CQ queries changed since tag `v1.0.0`. The checklists recorded per change in `docs/cq-coverage.md` and `docs/xd-iterations.md` were re-run on the whole diff.

**A — Subclass direction.** No `rdfs:subClassOf` axiom was added to `pcam.ttl`. New typings of `pcam:` individuals: `pcam:DistributorRole` a `ro:Role`; `pcam:FirstAidPost` a `poi:PointOfInterestCategory` (`skos:broader` `cat_8_publicservice`, whose vocabulary concepts have the same typing); `pcam:FullMobileCoverage`, `pcam:PartialMobileCoverage`, `pcam:NoMobileCoverage` a `l0:Characteristic`. Each holds for the individual without exceptions.

**B — Domain and range.** `pcam:maxDetourDistance`: `aop:PathPlan` → `xsd:decimal`; `pcam:hasMobileCoverage`: `aop:PathStage` → `l0:Characteristic`. Arc direction plan → distance and stage → level; both classes read in `AOP.txt` and `OntoPA_l0.txt` and in the online releases. Reused properties are used in their declared direction: `core:hasAgentRole` from the document (domain `owl:Thing`), `cpsv:producesOutput` and `cpsv:hasChannel` from the service, `aop:hasTheme` from the path, `route:crosses` from the route (`aop:Pathway`, not `aop:Path`, which is disjoint with `route:Route`), `route:hasEstimatedDuration` from a `route:TripPlan`, `core:involves` from the event.

**C — Universal quantifiers.** "A document may have any number of issuers/distributors": no cardinality on `core:hasAgentRole` in the shapes. "A stage declares at most one coverage level": `sh:maxCount 1`, a profile constraint, defensible for any stage since the levels are defined for the whole stage. "An agent role holds exactly one role": `sh:maxCount 1` on `core:hasRole` for every `core:AgentRole` in the data; it constrains data published with the profile, not ArCo, and an agent with two roles is stated with two agent roles.

**D — Universal assertions in OWL.** The only new OWL axioms are the two domains and two ranges in B. Every subject of `pcam:maxDetourDistance` is inferred to be an `aop:PathPlan`, every subject of `pcam:hasMobileCoverage` an `aop:PathStage`: both properties are defined for those classes only. The GeoSPARQL domain `geo:Feature` (not asserted by `pcam:`) was checked with HermiT as above.

**E — Consistency across occurrences.** Version `1.1.0` and version IRI `https://w3id.org/pcam/1.1.0` agree in `pcam.ttl`, `README.md`, `CITATION.cff` and `docs/release-notes.md`; the 28 CQs in the ontology comment match the queries in `tests/` and `docs/cq-coverage.md`. The `pcam:` terms in the README table match `pcam.ttl`. The concept DOI is the same in the ontology header, README and `CITATION.cff`.

**F — Unverified terms.** None among ArCo and OntoPiA terms. External reuse, flagged as such: `schema:Audience` (1.0), GeoSPARQL (checked in the OGC file bundled with Jena, not on opengis.net), `uom:metre`.

Result: no uncertain item. The release can be tagged.

## Release 1.2.0 (2026-12-03)

Validation of the release candidate (branch for 1.2.0, from `main` after pull requests 13 and 14), required by section 11 of the project instructions before tagging.

**`scripts/validate.py`: all checks passed.**

| Step | Result |
| --- | --- |
| 1. Turtle well-formedness | every `.ttl` file parses |
| 2. Annotation policy | 20 `pcam:` terms checked: `rdfs:label` and `rdfs:comment` (en, it), `rdfs:isDefinedBy`, CQ links |
| 3. Namespace policy | no term created or axiomatised outside `pcam:` |
| 4. HermiT | ontology + import closure (24 modules) + VMVS and Disertori data + fixture: consistent; the same 7 unsatisfiable ArCo classes as in 1.1.0; 0 in `pcam:` |
| 5. SHACL | `vmvs.ttl`, `vmvs-tracks.ttl`, `disertori.ttl`, `disertori-track.ttl`, `cq-fixture.ttl` conform; `invalid-fixture.ttl` rejected with the expected 13 violations |
| 6. SPARQL | 25 CQ tests pass; CQp5.1 returns two rows (`ex:testFestival`, `ex:testCommemoration`) |
| 7. GeoSPARQL | 3 CQ tests pass (CQp7.1–CQp7.3) |

**Inference check for the changed range.** HermiT on the same closure, with one probe class per fixture practice (`owl:oneOf`), asked for all superclasses: `ex:testCommemoration` (typed only `cis:CulturalEntity`) → `cis:CulturalEntity`, `l0:Entity`, `owl:Thing`, no `arco:CulturalProperty`; `ex:testFestival` (typed `arco:IntangibleCulturalProperty`) → also `arco:CulturalProperty`. The range no longer entails recognised heritage status.

**Imports equal to the online releases.** The 24 files in `ontology/latest/imports/` were compared byte by byte with the files downloaded on 2026-12-03 from the URLs in `scripts/update_imports.py`: all identical.

**Reused terms.** No new external term. `cis:CulturalEntity` and `arco:IntangibleCulturalProperty`: signature and annotations identical in the local snapshot (`Arco_core.txt`, `Arco_arco.txt`) and in the online `core.owl` and `arco.owl` (2026-12-02). The official comment of `cis:CulturalEntity` states that the class "will never be directly instantiated"; this is an annotation, not an axiom, and the profile already instantiated the class directly for the route since 1.0.

**OOPS!** Not re-run: oops.linkeddata.es is not reachable from the validation environment on 2026-12-03. The diff adds no term and no class; the only axiom change is a range to a class already used as range by `pcam:hasRelatedCulturalEntity`, so the 1.1.0 scan above applies, with `arco:IntangibleCulturalProperty` no longer referenced as a range in P34.

### Checklist of section 3 on the diff 1.1.0..1.2.0

Scope: `git diff 1.1.0` on `pcam.ttl`, `pcam-shapes.ttl`, the fixtures, the CQ expectations and the documentation.

**A — Subclass direction.** No `rdfs:subClassOf` axiom added or changed. The fixture relies on `arco:IntangibleCulturalProperty ⊑ arco:CulturalProperty ⊑ cis:CulturalEntity` (verified locally and online), read as "every intangible cultural property is a cultural property, every cultural property is a cultural entity": holds by the ArCo axioms.

**B — Domain and range.** `pcam:hasIntangiblePractice`: domain `aop:PathStage` (unchanged), range `cis:CulturalEntity`. Arc direction stage → practice. Range class read in `Arco_core.txt` and online `core.owl`.

**C — Universal quantifiers.** The new comments say "does not entail recognition" and "a practice formally recognised … can also be typed": no universal claim beyond the axioms.

**D — Universal assertions in OWL.** Every object of `pcam:hasIntangiblePractice` is inferred to be a `cis:CulturalEntity`, a generalisation of cultural heritage objects with no legal-recognition condition. The same inference already followed from the domain of `a-dd:hasCommunicationMedium` in CQp5.2. Defensible for any practice, recognised or not; checked with HermiT as above.

**E — Consistency across occurrences.** Range `cis:CulturalEntity` in `pcam.ttl`, `pcam-shapes.ttl` (`sh:class`), `README.md`, `docs/cq-coverage.md`, `docs/xd-iterations.md` and `docs/release-notes.md`; remaining mentions of `arco:IntangibleCulturalProperty` are the optional explicit type (comments, fixture) and the history of 1.0–1.1. Version `1.2.0` and version IRI `https://w3id.org/pcam/1.2.0` agree in `pcam.ttl`, `README.md`, `CITATION.cff` and `docs/release-notes.md`; `dcterms:description` and `rdfs:comment` of the header do not contradict each other.

**F — Unverified terms.** None added. External reuse unchanged (`schema:Audience`, GeoSPARQL, `uom:metre`).

Result: no uncertain item. The release can be tagged once CI is green on the release pull request.

## Release 1.3.0 (2026-12-10)

Validation of the release candidate (branch for 1.3.0, from `main` after pull requests 18 and 19), required by section 11 of the project instructions before tagging.

**`scripts/validate.py`: all checks passed.**

| Step | Result |
| --- | --- |
| 1. Turtle well-formedness | every `.ttl` file parses, including `instance-data/*/*-municipalities.ttl` and `external-data/*.ttl` |
| 2. Annotation policy | 20 `pcam:` terms checked: `rdfs:label` and `rdfs:comment` (en, it), `rdfs:isDefinedBy`, CQ links; the six deprecated terms carry `owl:deprecated` and `rdfs:seeAlso`, and no case-study data or fixture uses them |
| 3. Namespace policy | no term created or axiomatised outside `pcam:` |
| 4. HermiT | ontology + import closure (24 modules) + case-study data, municipalities, external data and fixture: consistent; the same 7 unsatisfiable ArCo classes as in 1.2.0; 0 in `pcam:` |
| 5. SHACL | the case-study data, the municipality files, the three external-data files and `cq-fixture.ttl` conform; `invalid-fixture.ttl` rejected with the expected 11 violations (13 in 1.2.0, minus the two CQp7.x violations) |
| 6. SPARQL | 29 CQ tests pass (CQp1.1–CQp6.4, CQp4.4, CQp8.1–CQp8.7, CQp9.1–CQp9.4) |

The GeoSPARQL step of 1.1.0–1.2.0 no longer exists: CQp7.1–CQp7.3 are withdrawn.

**Imports equal to the online releases.** The 24 files in `ontology/latest/imports/` were compared byte by byte with the files downloaded on 2026-12-10 from the URLs in `scripts/update_imports.py`: all identical.

**OOPS!** Not re-run: oops.linkeddata.es is not reachable from the validation environment on 2026-12-10. The diff adds no `pcam:` term and no axiom; it deprecates six terms without changing their signature, so the 1.1.0 scan applies.

### Checklist of section 3 on the diff 1.2.0..1.3.0

Scope: `git diff 1.2.0` on `pcam.ttl`, `pcam-shapes.ttl`, the case-study data, the external data, the fixtures, the CQ queries and expectations and the documentation.

**A — Subclass direction.** No `rdfs:subClassOf` axiom added or changed in `pcam:`. The new data rely on `aop:Pathway ⊑ route:Route` and `clv:City ⊑ clv:AdminUnitComponent ⊑ clv:AddressComponent ⊑ clv:Feature ⊑ clv:SpatialObject` (local files and online OntoPiA, `docs/term-verification.md`), read as "every pathway is a route", "every municipality is a feature and a spatial object": both hold by the OntoPiA axioms.

**B — Domain and range.** `route:crosses` (domain `route:Route`, range `clv:SpatialObject`): arc pathway → municipality. `clv:hasSpatialCoverage` (domain `owl:Thing`, range `clv:Feature`): arc product → municipality. `skos:member` (domain `skos:Collection`, range `skos:Concept` ∪ `skos:Collection`): arc inner-area class → municipality, and `pcam:Snai2021InnerAreas` → class. `qb:dataSet` (domain `qb:Observation`, range `qb:DataSet`); `sdmx-dimension:refArea`, `refPeriod`, `sdmx-measure:obsValue` have no domain. `dcterms:type` has no range. All read in the primary sources listed in `docs/term-verification.md`. Domains and ranges of the six deprecated terms unchanged.

**C — Universal quantifiers.** "No DOCG covers the crossed municipalities" (`docs/cq-coverage.md`) is the result of the search made when the wines were added (2026-12-03) and is limited to the crossed municipalities, not to the regions. CQp9.3 and CQp9.4 use a strict comparison; a municipality with equal population answers neither, as documented. The deprecation comments say the terms "will be removed in version 2.0": a plan, not an axiom.

**D — Universal assertions in OWL.** `route:crosses` makes every crossed municipality a `clv:SpatialObject` and every pathway a `route:Route`: already true by the vocabulary. `clv:hasSpatialCoverage` makes every object a `clv:Feature`: true for every OntoPiA municipality. `skos:member` makes each SNAI class a `skos:Collection`: asserted explicitly. Partial coverage: for Lambrusco Mantovano and for the municipalities marked as partial in the wine areas, `clv:hasSpatialCoverage` links a municipality only part of which lies in the production area; the axiom entails nothing about the extent, and the `rdfs:comment` of each product states it (author's decision, 2026-12-04). External data stay outside `pcam.ttl`, so no profile axiom is asserted about products, inner areas or population.

**E — Consistency across occurrences.** 29 CQs in `pcam.ttl` (en, it), `README.md`, `docs/release-notes.md`, `docs/cq-coverage.md` and the queries in `tests/cq/`; earlier counts in this file belong to earlier releases. Version `1.3.0` and version IRI `https://w3id.org/pcam/1.3.0` agree in `pcam.ttl`, `README.md`, `CITATION.cff` and `docs/release-notes.md`. Deprecation stated identically in `pcam.ttl` (comments en/it, `owl:deprecated`, `rdfs:seeAlso`), the release notes and `docs/aop-extension-proposal.md`.

**F — Unverified terms.** None among AoP, ArCo and OntoPiA terms. External reuse, verified and flagged as such: SKOS, Data Cube, SDMX-RDF, `dcterms:type`, AGROVOC `c_34241` (2026-12-04). Not verified, and not used: an AGROVOC concept for protected geographical indication (search unavailable on 2026-12-04; PGI stays a literal). Inferred, not read: which crossed municipalities fall inside the Lambrusco Mantovano boundary (road and levee description, stated in its comment).

Result: no uncertain item that blocks the release. The release can be tagged once CI is green on the release pull request.
