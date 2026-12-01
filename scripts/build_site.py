#!/usr/bin/env python3
"""Assemble the GitHub Pages site from the WIDOCO output and the serialisations.

Usage:
  python3 scripts/build_site.py <widoco_dir> <site_dir> [--source <pcam.ttl>] [--version-only]

Layout (the w3id.org rules in w3id/pcam/.htaccess point here):
  <site>/                        documentation of the latest version (index-en.html, index-it.html)
  <site>/pcam.ttl|.owl|.jsonld   serialisations of the latest version
  <site>/<version>/              the same for the version named in owl:versionIRI (e.g. 1.0, 1.0.1)

--source       ontology file to publish (default: ontology/latest/pcam.ttl)
--version-only fill only <site>/<version>/ and keep the rest of the site; used for
               earlier released versions, rebuilt from their git tags.
"""
import argparse
import pathlib
import shutil

import rdflib
from rdflib import OWL

ROOT = pathlib.Path(__file__).resolve().parent.parent
REDIRECT = """<!doctype html>
<meta charset="utf-8">
<title>pcam</title>
<meta http-equiv="refresh" content="0; url=index-en.html">
<link rel="canonical" href="index-en.html">
<p><a href="index-en.html">pcam documentation</a></p>
"""


def fill(target, widoco, graph):
    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(widoco, target, dirs_exist_ok=True)
    graph.serialize(target / "pcam.ttl", format="turtle")
    graph.serialize(target / "pcam.owl", format="xml")
    graph.serialize(target / "pcam.jsonld", format="json-ld", auto_compact=True)
    if not (target / "index.html").exists():
        (target / "index.html").write_text(REDIRECT, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("widoco", type=pathlib.Path)
    ap.add_argument("site", type=pathlib.Path)
    ap.add_argument("--source", type=pathlib.Path, default=ROOT / "ontology" / "latest" / "pcam.ttl")
    ap.add_argument("--version-only", action="store_true")
    a = ap.parse_args()
    widoco = a.widoco / "doc" if (a.widoco / "doc").is_dir() else a.widoco  # WIDOCO writes into <outFolder>/doc
    g = rdflib.Graph().parse(a.source, format="turtle")
    version_iri = str(next(g.objects(rdflib.URIRef("https://w3id.org/pcam"), OWL.versionIRI)))
    version = version_iri.rstrip("/").rsplit("/", 1)[-1]
    if a.version_only:
        fill(a.site / version, widoco, g)
        print(f"version {version} written to {a.site / version}")
        return
    for child in a.site.iterdir() if a.site.exists() else []:
        if not (child.is_dir() and child.name[:1].isdigit()):  # keep earlier version folders
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    fill(a.site, widoco, g)
    fill(a.site / version, widoco, g)
    (a.site / ".nojekyll").write_text("", encoding="utf-8")
    print(f"site assembled in {a.site} (latest and {version}/)")


if __name__ == "__main__":
    main()
