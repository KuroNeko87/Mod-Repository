"""modarchive command line. On Windows, start modarchive.bat in the project folder, or run
python -m modarchive --help from the tools folder."""
import argparse, datetime, json, os, sys
from . import capture as cap, hosting, report, reports, scan, site, validate, variants, virustotal

def rd(root, *p, default=None):
    p = os.path.join(root, *p)
    if not os.path.exists(p): return default
    with open(p, encoding="utf-8") as f: return json.load(f)

def wr(path, data):
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f: json.dump(data, f, indent=1, ensure_ascii=False)

def outside(out, folder):
    if os.path.abspath(out).lower().startswith(os.path.abspath(folder).lower().rstrip("\\/") + os.sep): sys.exit("Choose a place outside the collection folder. The collection is only ever read.")

def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"): s.reconfigure(encoding="utf-8", errors="replace", line_buffering=True)   # Japanese names on a Windows console
    a = argparse.ArgumentParser(prog="modarchive"); a.add_argument("--root", default=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
    s = a.add_subparsers(dest="cmd", required=True)
    def c(name, help, *args):
        p = s.add_parser(name, help=help)
        for x in args: p.add_argument(x)
        return p
    p = c("scan", "inventory a folder without changing it", "folder"); p.add_argument("--out", help="default: a new file next to the current inventory")
    c("verify", "check the collection against the inventory", "folder")
    c("new", "list files the catalog does not know yet", "folder")
    c("dupes", "list duplicates and repackaged copies"); c("conflicts", "list potential conflicts")
    c("variants", "compare releases of the same mod file by file", "folder")
    c("validate", "check all records"); c("ledger", "show research progress"); c("reports", "write the reports")
    p = c("build", "build the website"); p.add_argument("--out", help="default: site/preview")
    p = c("capture", "save the pages listed in the ledgers, or one address"); p.add_argument("--mod"); p.add_argument("--url"); p.add_argument("--only", choices=["original", "wayback"]); p.add_argument("--limit", type=int); p.add_argument("--delay", type=float, default=3); p.add_argument("--list", action="store_true", help="show the queue without downloading")
    c("capture-check", "re-hash every saved page")
    p = c("virustotal", "check files on VirusTotal by hash; the key comes from VT_API_KEY"); p.add_argument("--limit", type=int, default=480, help="requests for this run")
    c("virustotal-send", "upload the files VirusTotal does not know; they become visible to its users", "folder")
    c("hosting", "write the file repository's manifests and release notes")
    c("stage", "copy files into an upload folder under their upload names", "folder", "out")
    c("mirror-check", "compare an upload or mirror folder with the manifest", "folder")
    c("backup", "make or update a verified master copy", "folder", "dest")
    x = a.parse_args(argv); root = x.root
    if x.cmd == "scan":
        out = x.out or os.path.join(root, "inventory", "new-scan.json"); outside(out, x.folder); r = scan.scan_tree(x.folder); wr(out, r)
        print(len(r), "files scanned,", sum(bool(i.get("errors")) for i in r), "with read errors. Saved to", out); return 0
    inv = rd(root, "inventory", "collection.json", default=[])
    tops = sorted({r["path"].split("/")[0] for r in inv if "/" in r["path"]})
    if getattr(x, "folder", None) and os.path.basename(os.path.normpath(x.folder)) in tops and not os.path.isdir(os.path.join(x.folder, os.path.basename(os.path.normpath(x.folder)))):
        x.folder = os.path.dirname(os.path.normpath(x.folder)); print("Using", x.folder, "because the catalog covers:", ", ".join(tops))   # older settings point at one version folder
    if x.cmd in ("verify", "new"):
        now = scan.hash_tree(x.folder, tops); old = {r["path"]: r["sha256"] for r in inv}; known = set(old.values())
        if x.cmd == "verify":
            miss = [p for p in old if p not in now]; bad = [p for p in old if p in now and now[p] != old[p]]
            print("%d files checked, %d missing, %d changed" % (len(old), len(miss), len(bad))); [print("  missing", b) for b in miss]; [print("  changed", b) for b in bad]; return int(bool(miss or bad))
        skip = set(rd(root, "inventory", "not-cataloged.json", default=[])); n = [(h, p) for p, h in now.items() if h not in known and p not in skip and not p.lower().endswith(".ogg")]; print(len(n), "unknown files"); [print("  %s  %s" % r) for r in n]; return 0
    if x.cmd == "dupes":
        for t, g in zip(("Exact", "Same contents, different file"), report.duplicates(inv)):
            print(t + ":", len(g)); [print("  ", k[:16], v if isinstance(v, list) else list(v.values())) for k, v in g.items()]
        return 0
    if x.cmd == "capture-check": n, bad = cap.verify(root); print("%d saved files checked, %d damaged or missing" % (n, len(bad))); [print("  ", b) for b in bad]; return int(bool(bad))
    mods, res, ppl = validate.load(root)
    if x.cmd == "variants": v = variants.compare(mods, inv, x.folder); wr(os.path.join(root, "inventory", "variants.json"), v); print(len(v), "pairs compared"); return 0
    if x.cmd == "conflicts": [print("%-22s %s: %s" % (f["type"], " / ".join(f["releases"]), f["text"])) for f in report.conflicts(mods, inv)]; return 0
    if x.cmd == "ledger":
        for k, m in mods.items(): print("%-34s %-13s releases: %s" % (k, res[k]["status"], ", ".join("%s %s" % (r["id"], r["research"]["status"]) for r in m["releases"]) or "-"))
        return 0
    if x.cmd == "capture":
        if x.url: q = [dict(mod=x.mod or "misc", url=x.url, target="20120801")]
        else: q = [i for i in cap.queue(mods, res) if not x.mod or i["mod"] == x.mod]
        q = q[:x.limit] if x.limit else q
        if x.list: [print("%-32s %s" % (i["mod"], i["url"])) for i in q]; print(len(q), "addresses"); return 0
        print("%d addresses. A full run can take hours. Close the window or press Ctrl+C at any time; the next run continues from there." % len(q))
        r = cap.run(q, root, cap.Fetcher(delay=max(x.delay, 1)), x.only != "wayback", x.only != "original")
        print("Saved %d, already had %d, not saved %d. Details: research/private/web/failures.jsonl" % r); return 0
    if x.cmd in ("virustotal", "virustotal-send"):
        key = os.environ.get("VT_API_KEY", "").strip(); today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
        hs = sorted({f["sha256"] for m in mods.values() for r in m["releases"] for f in r["files"]})
        if not key: print("No VirusTotal key is set, so nothing was checked. See docs/VIRUSTOTAL.md."); return 0
        cl = virustotal.Client(key)
        try:
            if x.cmd == "virustotal":
                print("Checking up to %d of %d files. One request every 15 seconds." % (x.limit, len(hs))); n, left, why = virustotal.run(root, hs, cl, x.limit, today); print("%d requests made, %d files still to do.%s" % (n, left, " Stopped: %s." % why if why else ""))
            else:
                try: print("Latest results read for", virustotal.update_from(root, "https://raw.githubusercontent.com/KuroNeko87/Mod-Repository/master/inventory/virustotal.json"), "files.")
                except Exception as e: print("The published results could not be read (%s). Using the ones on this computer." % type(e).__name__)
                n, left, why = virustotal.send(root, x.folder, inv, cl, today); print("%d files sent, %d left.%s" % (n, left, " Stopped: %s. Run this again tomorrow." % why if why else ""))
        except virustotal.BadKey: print("VirusTotal did not accept the key. Copy it again from your VirusTotal profile."); return 1
        c = virustotal.write_report(root, mods, hs); print(", ".join("%s: %d" % (virustotal.WORD[k], v) for k, v in c.items())); return 0
    if x.cmd == "reports": [print("reports/" + n) for n in reports.write(root, mods, res, ppl, inv)]; return 0
    err = validate.validate(root, inv)
    if err or x.cmd == "validate": print("\n".join(err) if err else "%d records valid" % len(mods)); return int(bool(err))
    if x.cmd in ("hosting", "stage", "mirror-check"):
        rows = hosting.write(root, mods, res, inv) if x.cmd == "hosting" else hosting.plan(root, mods, inv)
        if x.cmd == "hosting": print("%d files in %d releases, %.1f MB. Written to hosting/files-repository. Nothing was uploaded." % (len(rows), len({r["release_tag"] for r in rows}), sum(r["size"] for r in rows) / 1e6)); return 0
        ok = hosting.cleared(root, rows); print("%d of %d files have passed the VirusTotal check. The others are left out." % (len(ok), len(rows))); rows = ok
        if x.cmd == "stage": outside(x.out, x.folder); print(hosting.stage(x.folder, x.out, rows), "files copied and checked. Nothing was uploaded."); return 0
        miss, bad, extra = hosting.check(x.folder, rows); print("%d expected, %d missing, %d damaged, %d unexpected" % (len(rows), len(miss), len(bad), len(extra))); [print("  missing", b) for b in miss[:50]]; [print("  damaged", b) for b in bad]; [print("  unexpected", b) for b in extra[:50]]; return int(bool(miss or bad))
    if x.cmd == "backup": n, t, bad = hosting.backup(x.folder, x.dest, inv); print("%d new files copied, %d in the backup, %d failed the check" % (n, t, len(bad))); return int(bool(bad))
    n = site.build(mods, res, ppl, inv, x.out or os.path.join(root, "site", "preview"), root); print(n, "pages written"); return 0

if __name__ == "__main__":
    try: sys.exit(main())
    except KeyboardInterrupt: print("\nStopped. Everything finished so far is kept."); sys.exit(130)
