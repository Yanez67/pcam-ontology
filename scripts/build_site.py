#!/usr/bin/env python3
"""Assemble the GitHub Pages site from the WIDOCO output and the serialisations.

Usage: python3 scripts/build_site.py <widoco_dir> <site_dir>

Layout (the w3id.org rules in w3id/.htaccess point here):
  <site>/                 documentation of the latest version (index-en.html, index-it.html)
  <site>/pcam.ttl|.owl|.jsonld   serialisations of the latest version
  <site>/<version>/       the same for the version named in owl:versionIRI (e.g. 1.0)
"""
import pathlib
import shutil
import subprocess
import sys

import rdflib
from rdflib import OWL

ROOT = pathlib.Path(__file__).resolve().parent.parent
SOURCE = ROOT / "ontology" / "latest" / "pcam.ttl"
REDIRECT = """<!doctype html>
<meta charset="utf-8">
<title>pcam</title>
<meta http-equiv="refresh" content="0; url=index-en.html">
<link rel="canonical" href="index-en.html">
<p><a href="index-en.html">pcam documentation</a></p>
"""


def fill(target, widoco):
    shutil.copytree(widoco, target, dirs_exist_ok=True)
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build.py"), str(target)], check=True)
    if not (target / "index.html").exists():
        (target / "index.html").write_text(REDIRECT, encoding="utf-8")


def main():
    widoco, site = map(pathlib.Path, sys.argv[1:3])
    if (widoco / "doc").is_dir():  # WIDOCO writes the documentation into <outFolder>/doc
        widoco = widoco / "doc"
    g = rdflib.Graph().parse(SOURCE, format="turtle")
    version_iri = str(next(g.objects(rdflib.URIRef("https://w3id.org/pcam"), OWL.versionIRI)))
    version = version_iri.rstrip("/").rsplit("/", 1)[-1]
    if site.exists():
        shutil.rmtree(site)
    fill(site, widoco)
    fill(site / version, widoco)
    (site / ".nojekyll").write_text("", encoding="utf-8")
    print(f"site assembled in {site} (latest and {version}/)")


if __name__ == "__main__":
    main()
