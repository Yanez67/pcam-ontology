#!/usr/bin/env python3
"""Refresh ontology/latest/imports/ from the official release files.

The local copies are unchanged official files; they exist so that Protégé and the
validation script load the import closure offline through catalog-v001.xml.
After running, re-run scripts/validate.py and record new versions in the project notes.
"""
import pathlib
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIR = ROOT / "ontology" / "latest" / "imports"
ARCO = "https://raw.githubusercontent.com/ICCD-MiBACT/ArCo/master/ArCo-release/ontologie/{0}/{0}.owl"
ONTOPIA = ("https://raw.githubusercontent.com/italia/daf-ontologie-vocabolari-controllati/"
           "master/Ontologie/{0}/latest/{0}-AP_IT.rdf")
SOURCES = {
    **{f"arco-{m}.owl": ARCO.format(m) for m in (
        "arco", "core", "catalogue", "context-description", "denotative-description", "location",
        "cultural-event", "clothing-description", "construction-description",
        "musical-instrument", "natural-specimen-description")},
    **{f"{m}.rdf": ONTOPIA.format(m) for m in (
        "AtlasOfPaths", "Route", "l0", "RO", "TI", "CLV", "POI", "SM", "MU", "AccessCondition",
        "CPSV", "COV", "Language")},
}

if __name__ == "__main__":
    for name, url in SOURCES.items():
        urllib.request.urlretrieve(url, DIR / name)
        print(f"{name} <- {url}")
