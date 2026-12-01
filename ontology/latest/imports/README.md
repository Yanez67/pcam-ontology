# Local copies of imported ontologies

Unchanged copies of the official release files of the ontologies that `pcam.ttl` imports, directly or transitively. They are not part of `pcam:` and are not modified. `../catalog-v001.xml` maps every import IRI (and the older version IRIs that some modules still declare, e.g. `https://w3id.org/italia/onto/CLV/1.0`) to these files, so that Protégé and `scripts/validate.py` load the import closure offline.

Downloaded on 2026-11-30 (CPSV, COV and Language on 2026-12-01, for CQp4.4) by `scripts/update_imports.py` from:

- ArCo 2.0 modules: `https://raw.githubusercontent.com/ICCD-MiBACT/ArCo/master/ArCo-release/ontologie/<module>/<module>.owl` (files `arco-*.owl`)
- OntoPiA: `https://raw.githubusercontent.com/italia/daf-ontologie-vocabolari-controllati/master/Ontologie/<name>/latest/<name>-AP_IT.rdf` (files `<name>.rdf`)

Licenses, as declared in the files: CC BY 4.0 for both ArCo and OntoPiA.
