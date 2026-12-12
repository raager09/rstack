# Release process

The [public repository](https://github.com/raager09/rstack) contains a release candidate. Installing from its marketplace follows the default branch. The MIT license covers original source and content. Review third-party content rights before publication.

## Local checks and deterministic packaging

From the repository root, with Python 3.10+:

```sh
python scripts/validate.py
python scripts/validate_release.py
python -m unittest discover -s tests -v
python scripts/build_release.py --out ../rstack-dist
```

A fresh external destination is required. The builder writes repository/plugin, raw Claude skills, standalone skill, and Codex skills ZIPs plus `SHA256SUMS.txt`. Sorted paths, fixed timestamps and explicit archive permissions make the same inputs reproducible under the same Python/zlib implementation. No network, installing, publishing or signing occurs. Verify checksums before sharing. Do not build from a working tree containing private files; use a reviewed clean checkout. Review the exact public paths in `scripts/release-files.txt` against the tracked release tree. All four distributions are built from that manifest.

## CI

`validate.yml` runs static checks and unit tests across Windows/Linux and Python 3.10/3.12. `bench-fixtures.yml` is manually triggered and runs only hand-authored fixture rendering; it never calls paid models. `release-candidate.yml` is manually triggered and uploads archives for review without creating a GitHub release. These workflows use read-only repository permissions. Check the [validation matrix](https://github.com/raager09/rstack/actions/workflows/validate.yml) for the exact candidate commit.

## Before a public launch

1. Confirm namespace and repository ownership; scan for secrets and private designs. Review third-party links, names and asset rights.
2. Run real host smoke tests using `docs/host-testing.md`. Verify installation, discovery and activation in clean environments. Test marketplace path and removal/upgrade; do not install over unrelated names.
3. Run rstack / bench using fixed model settings and blinded independent reviewers; publish complete data, including failed cases and limits. Do not present fixture demos as model comparisons.
4. Verify the [marketplace installation](INSTALL.md) and `npx skills add raager09/rstack --skill rstack` in disposable projects against the public repository.
5. Create a signed or otherwise reviewed tag/release if desired; attach ZIPs and checksums. Enable GitHub Pages from `/docs` only after reviewing the site. Do not expose private benchmark reports by default.

## License status

The owner selected the MIT License for rstack's original source and content (see `LICENSE`). It does not grant rights to third-party sites, names, fonts or assets referenced in the catalogs.
