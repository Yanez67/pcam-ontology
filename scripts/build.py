#!/usr/bin/env python3
"""Derive RDF/XML and JSON-LD serialisations from the Turtle source of truth.

Usage: python3 scripts/build.py [target_dir]
Default target: ontology/latest. Never edit the derived files by hand.
"""
import pathlib
import sys

import rdflib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "ontology" / "latest" / "pcam.ttl"


def main():
    target = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SOURCE.parent
    target.mkdir(parents=True, exist_ok=True)
    g = rdflib.Graph().parse(SOURCE, format="turtle")
    g.serialize(target / "pcam.owl", format="xml")
    g.serialize(target / "pcam.jsonld", format="json-ld", auto_compact=True)
    if target != SOURCE.parent:
        g.serialize(target / "pcam.ttl", format="turtle")
    print(f"built {len(g)} triples into {target}")


if __name__ == "__main__":
    main()
