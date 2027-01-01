# Legacy Mod Archive

An independent, noncommercial archive that preserves the history of Minecraft modding, covering Minecraft 1.2.5, 1.4.7, 1.5.2, 1.6.4 and 1.7.10. Maintained by KuroNeko87.

This repository holds the catalog, the research, the tools and the website. It holds no mod files; those will live in a separate repository.

**See the website:** <https://kuroneko87.github.io/Mod-Repository/>. To see it offline, open `site/preview/index.html` and keep the folder together.

**Corrections, credit or removal:** [open an issue](https://github.com/KuroNeko87/Mod-Repository/issues).

**On Windows:** double-click `modarchive.bat` for a menu. The first start needs Python 3.9 or newer and an internet connection.

| Folder | Holds |
| --- | --- |
| `catalog/` | One record per mod and one per author. The single source of truth |
| `research/mods/` | One ledger per mod: sources, searches, open questions, next step |
| `research/external/` | File hashes published by other archives |
| `research/private/` | Original documents and saved web pages. Never published; Git ignores it |
| `inventory/` | What the scanner read from the collection |
| `reports/` | Reports made from the catalog |
| `schema/` | Record formats and a [field guide](schema/FIELD-GUIDE.md) |
| `policy/` | [Preservation, ownership and removal policy](policy/PRESERVATION.md) |
| `hosting/` | Manifests, release notes and settings for the file repository |
| `tools/` | The `modarchive` program and its tests |
| `site/preview/` | The website, built from the catalog |

## Guides

- [Maintaining the archive](docs/MAINTAINING.md)
- [Contributing](CONTRIBUTING.md)
- [Hosting and going live](docs/HOSTING.md)
- [The daily VirusTotal check](docs/VIRUSTOTAL.md)

## License

The tools and website code are MIT. The catalog, research ledgers and inventory are CC0. See [LICENSE](LICENSE). Neither covers any mod, artwork or original document, nor the short quotes from authors' own descriptions, which stay theirs.

## Ownership

The archive claims no ownership of any mod. All rights stay with the authors and other holders. See the policy for corrections, credit and removal.
