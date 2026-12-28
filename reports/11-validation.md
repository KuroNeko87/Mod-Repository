# Validation and test results

Run on 2026-12-27.

| Check | Result |
| --- | --- |
| Collection compared with the inventory, by hash | 235 files, 0 missing, 0 changed |
| Every collection file cataloged | 234 of 234 mod files; `Mods.txt` is a list, not a mod |
| Records checked against the schema and evidence rules | 190 valid |
| Confirmed versions and names searched for in the file they cite | 79 versions and 96 names. Those not found were checked by hand, and overclaimed or badly cited ones were corrected. `validate` now checks this every time for saved documents |
| Tool tests | 35 passed |
| Website pages | 315, no broken internal links, no script errors |
| Website search, filters and file check | Work in Chrome, including Japanese names |
| Phone width (375 px) and dark mode | Checked on 8 page types, no sideways scrolling |
| Staging and mirror check on the full collection | 233 files, 0 missing, 0 damaged |
| Backup on the full collection | 234 distinct files, 0 failed |
| Launcher script | Menu and commands work in PowerShell 7.4 on Linux, from a folder with a space and an accent in its name |

## Not tested

- **Windows itself.** The launcher and tools were built for Windows PowerShell 5.1 and PowerShell 7, but the only machine available ran Linux. Treat the first start as the test. `modarchive.bat`, then 9, runs the tests on your PC.
- **Saving pages from the real internet.** The capture tool was tested against a local stand-in for a website and for the Wayback Machine, including slow answers, refusals, missing pictures and Japanese text.
- **RAR on Windows.** One file, Pam's Get all the Seeds, is a RAR. Checking, backup and staging do not need to open it. A new `scan` uses the archive library that ships with Windows 10 and 11, and reports the file if that fails.
- **Any mod.** No mod was run, so no compatibility statement is confirmed by play.
