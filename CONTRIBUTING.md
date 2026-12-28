# Contributing

Useful help includes identifying a file, finding an original page, naming an author, or having a release that is on the [missing list](reports/13-wishlist.md).

## Report something

[Open an issue](https://github.com/KuroNeko87/Mod-Repository/issues). Say which mod and release you mean, what you know, and how you know it. A link, a screenshot of an old page or a file hash helps most. "I remember it" is welcome too; it will be recorded as a lead.

## Offer a missing file

Send the file name, size and SHA-256 first. On Windows: `certutil -hashfile "file.zip" SHA256`. Do not repack or rename the file, and do not upload files to issues.

## Change a record

- One mod per change. Edit `catalog/mods/<id>.yaml` and `research/mods/<id>.yaml` together.
- Every claim needs a source. Facts from one release do not carry over to another.
- Summaries are written in your own words. Do not paste forum posts or readmes.
- Mark later, reposted or translated pages for what they are.
- Do not describe a mod as open source unless its license says so.
- Run `validate` before you send it.

Never run a mod just to check a record, and never treat a scan as proof that a file is safe.

## Authors and rights holders

Your corrections come first. The policy explains how to claim credit or ask for removal.
