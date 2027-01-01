# The VirusTotal check

Every file in the archive is looked up on VirusTotal, which compares it with dozens of antivirus engines. The result is shown on the mod's page, and a download only opens when the file passes.

"No engine flagged this file" is not a promise that the file is safe.

## Turning it on

1. Make a free account at <https://www.virustotal.com/> and open your profile's **API key** page. Copy the key.
2. In this repository on GitHub, open **Settings**, then **Secrets and variables**, then **Actions**.
3. Choose **New repository secret**. Name it `VT_API_KEY`, paste the key and save.
4. Open the **Actions** tab, choose **VirusTotal check** and then **Run workflow**.

Never put the key in a file, an issue or a chat. If it ever gets out, make a new one on VirusTotal and replace the secret.

## What happens then

- It runs every day at about 01:23 UTC and takes around two hours. Your computer can be off.
- The free key allows 500 requests a day and 4 a minute, for noncommercial use. The check uses up to 480, so the first pass over about 3,100 files takes about a week.
- After that it asks for a fresh scan of files whose last scan is more than a year old, and repeats each lookup about twice a year.
- Results are saved in `inventory/virustotal.json`. `reports/16-virustotal.md` lists the files that need attention.

## Files VirusTotal does not know

A lookup cannot scan a file VirusTotal has never seen. On the computer with the collection, start `modarchive.bat` and choose 10. It asks for the key, does not save it, and uploads only the unknown files. **Uploaded files become visible to VirusTotal's users.** The daily check picks up the results within about a week.

## Which downloads open

| Detections | Result |
| --- | --- |
| 0 | The download may open |
| 1 or 2 | Waits until a person has looked. Old mods and installers often cause a false alarm |
| 3 or more | On hold |
| Not checked yet | Closed |

To decide about a file yourself, add it to `inventory/scan-decisions.json` by its SHA-256:

```json
"files": {
  "the file's SHA-256": {"decision": "allow", "flagged": 1, "reason": "One engine reports a generic name; the contents were read and look normal.", "date": "2027-01-10"}
}
```

`flagged` is the number of detections you accepted. If more engines flag the file later, it goes back on hold. Use `"decision": "hold"` to keep a file closed whatever the result.
