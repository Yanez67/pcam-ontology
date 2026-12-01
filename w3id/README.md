# w3id.org redirects

`pcam/` holds the files for the `pcam` folder of the [perma-id/w3id.org](https://github.com/perma-id/w3id.org) repository: `.htaccess` (redirect rules with content negotiation) and `README.md` (description and maintainer, as w3id.org requires).

The rules point to the GitHub Pages site built by `.github/workflows/pages.yml` (`https://a-viani.github.io/pcam-ontology/`): the latest version at the site root, each released version in a subfolder named as in `owl:versionIRI` (e.g. `1.0/`). Term IRIs go to the WIDOCO anchor named after the local name (e.g. `index-en.html#AttestationDocument`).

To register or update the identifiers, the maintainer opens a pull request on perma-id/w3id.org from their own GitHub account:

1. Fork https://github.com/perma-id/w3id.org.
2. In the fork, create the folder `pcam/` and upload `w3id/pcam/.htaccess` and `w3id/pcam/README.md` from this repository (GitHub web: "Add file" → "Upload files"; files starting with a dot may need "Create new file" named `pcam/.htaccess`, pasting the content).
3. Commit to a new branch and open a pull request to `perma-id/w3id.org` `master`, titled e.g. "Add pcam".
4. After the merge, check: `curl -sI -H 'Accept: text/turtle' https://w3id.org/pcam` must answer 303 with `Location: https://a-viani.github.io/pcam-ontology/pcam.ttl`.

The redirects only work once the GitHub Pages site is published (after the merge to `main`).
