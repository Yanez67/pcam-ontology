#!/usr/bin/env python3
"""Derive serialisations from the Turtle source of truth.

Usage: python3 scripts/build.py [target_dir] [--merged]
  default target: ontology/latest
  --merged  also write pcam-merged.owl: pcam plus its whole import closure in one
            file, with no owl:imports, for review in Protégé without any import.
Never edit the derived files by hand.
"""
import pathlib
import sys

import rdflib
from rdflib import OWL, RDF

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "ontology" / "latest" / "pcam.ttl"
sys.path.insert(0, str(ROOT / "scripts"))


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    target = pathlib.Path(args[0]) if args else SOURCE.parent
    target.mkdir(parents=True, exist_ok=True)
    g = rdflib.Graph().parse(SOURCE, format="turtle")
    g.serialize(target / "pcam.owl", format="xml")
    g.serialize(target / "pcam.jsonld", format="json-ld", auto_compact=True)
    if target != SOURCE.parent:
        g.serialize(target / "pcam.ttl", format="turtle")
    print(f"built {len(g)} triples into {target}")
    if "--merged" in sys.argv:
        import validate
        merged = rdflib.Graph()
        for _, path in validate.closure_files(g):
            merged.parse(path, format="xml")
        pcam = rdflib.URIRef("https://w3id.org/pcam")
        for o in list(merged.subjects(RDF.type, OWL.Ontology)):
            merged.remove((o, None, None))
        merged += g
        merged.remove((pcam, OWL.imports, None))
        merged.serialize(target / "pcam-merged.owl", format="xml")
        print(f"built pcam-merged.owl ({len(merged)} triples)")


if __name__ == "__main__":
    main()
