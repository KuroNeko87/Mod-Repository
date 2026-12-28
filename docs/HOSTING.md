# Hosting and deployment

The catalog and website come first. No mod file has been uploaded anywhere. Each step that makes something public needs KuroNeko87's go-ahead.

## Layout

| Part | Place | Holds |
| --- | --- | --- |
| Catalog and website | `KuroNeko87/Mod-Repository`, with GitHub Pages | Everything here except `research/private/` |
| Mod files | `KuroNeko87/Mod-Repository-Files` (new), as GitHub Releases | One release entry per mod, plus the manifests |
| Mirror | Internet Archive or another host | The same files under the same names |
| Master copy | A drive of your own, better two | Made with `backup` |

Two repositories keep a dispute about one mod file away from the catalog. GitHub can still act on the whole account, so the mirror and the master copy matter.

## How files are tracked

- `hosting/files-repository/manifest.json` lists every file with its original names, hashes, size, upload name and release.
- `download-map.json` turns a hash into addresses. The hash identifies the file; addresses can change.
- `SHA256SUMS` lets anyone check a download with standard tools.
- `releases/` holds the text for each release entry, with credit and original terms.
- Files are uploaded under plain names such as `mffs--v1-rev7--845d8c55.zip`, because GitHub changes names that contain spaces or symbols. The original name stays on the website and in the manifest.

Size today: 233 files in 187 releases, 103 MB. The largest file is under 16 MB, far below GitHub's 2 GB limit for a release file.

## Going live

1. Final review of the website and records.
2. Done: the licenses are chosen, and requests come in as GitHub issues.
3. Make the master copy: menu 7.
4. Commit this folder to `Mod-Repository` on a new branch and review the change.
5. Create the files repository. Copy the contents of `hosting/files-repository/` into it.
6. Copy the files under their upload names: `.\modarchive.ps1 stage "F:\PrismLauncher\mods\1.2.5" "D:\upload"`.
7. Create one draft release per folder in `D:\upload`, using the matching text from `releases/`. Start with two or three mods.
8. Download those drafts again and run `mirror-check` on them. It reports the other files as missing at this stage; no file should be damaged.
9. Publish the drafts. Set `"live": true` in `hosting/config.json`, run `build` and commit the result. Going live shows a download link for every file that is not under review, so do this once all releases are up.
10. Upload the mirror, add its address to `mirrors` in the same file and rebuild.

## Checks

- After every upload: `mirror-check` on a fresh download.
- Twice a year: `verify` on the collection, `backup` again, and `mirror-check` on each mirror.
- If a host disappears: change `repository` or `mirrors` in `hosting/config.json` and rebuild. No record needs editing.

## Risks

- **Removal requests.** Many files carry restrictive or unknown terms. Under GitHub's process a notice leaves about one working day to act, and repeated notices can cost the account.
- **Virus warnings.** Browsers and scanners sometimes flag old JAR files. The page shows the hash and says that scanning cannot prove safety.
- **One maintainer.** Give a trusted second person the location of the master copy.
