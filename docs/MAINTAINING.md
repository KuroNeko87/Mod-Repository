# Maintaining the archive

The collection folder is only ever read. No tool here renames, changes or deletes anything in it, and none of them runs a mod.

## Start

Double-click `modarchive.bat`. The first start creates a private Python environment in `.venv` and installs three packages. The menu covers everyday work. Every command also works directly, for example `.\modarchive.ps1 capture --only wayback`.

| Command | Does |
| --- | --- |
| `verify FOLDER` | Checks that the collection still matches the inventory |
| `new FOLDER` | Lists files the catalog does not know |
| `scan FOLDER` | Reads every archive and writes `inventory/new-scan.json` |
| `variants FOLDER` | Compares releases of the same mod file by file |
| `validate` | Checks every record and its evidence |
| `reports`, `build` | Rewrites the reports and the website |
| `capture` | Saves the web pages listed in the ledgers |
| `capture --mod ID`, `capture --url ADDRESS --mod ID` | Saves one mod's pages, or one page |
| `capture-check` | Re-hashes everything saved |
| `backup FOLDER DESTINATION` | Makes or updates a verified master copy |
| `hosting`, `stage`, `mirror-check` | See [hosting](HOSTING.md) |

## Save web pages

Menu number 1 works through every address in the ledgers. For each one it saves the page as it is today and the Wayback snapshot closest to the mod's release date.

- Each page gets its own folder in `research/private/web/<mod>/` with the original page, its pictures and styles, an offline copy, the readable text and a record of addresses, dates and hashes.
- A full run can take hours, because the tool pauses between requests. It shows a line at least every half minute or so. You can close it at any time and start it again; finished pages are skipped.
- A site that does not answer twice is skipped for the rest of the run. If the Wayback Machine stops answering, its copies wait for the next run.
- If you click inside the window, Windows pauses the program until you press Enter or Esc. The title bar then says "Select".
- Anything it cannot save goes into `failures.jsonl` with the reason. It does not get around logins or human checks. For those, open the page yourself and use your browser's "Save page as".
- Saved pages are for research. Do not publish them without the right to do so.

After a run, choose 5 to add the new pages to the reports and the website.

## Add a mod

1. Put the file in the collection yourself, then run `new` to confirm it is unknown.
2. Run `scan`. Copy the new entry from `inventory/new-scan.json` into `inventory/collection.json`.
3. Copy a similar record in `catalog/mods/` and its ledger in `research/mods/`. The [field guide](../schema/FIELD-GUIDE.md) explains each field.
4. Say only what a source shows. A file name or date is a hint and never proof.
5. Run `validate`, then `reports` and `build`.

## Add evidence

Add the source to the ledger first, then point the claim at it. Raise a claim from probable to confirmed only when a source says it directly. If two sources disagree, record both as conflicting.

## Handle a removal request

1. Set the file's `distribution.state` to `under-review` and rebuild. Its download disappears from the website.
2. Decide yourself whether the request is legitimate. No tool decides this.
3. If it is, delete the file from the release and every mirror, set `archive: withdrawn` and `state: removed`, and rebuild. Otherwise set the state back.
4. Note the date and outcome without the requester's private details.

Pausing on the website does not take the file off GitHub. Remove or hide the release asset too.

## Before each commit

Run `validate` and the tests (menu 5 and 9). Check that `git status` shows nothing from `research/private/`.
