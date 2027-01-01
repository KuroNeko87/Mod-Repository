"""Markdown and data reports generated from the inventory, catalog and ledgers."""
import collections, csv, glob, json, os
from . import capture, hosting, report
from .scan import effective
from .site import BASIS, CMP, CONF, LIC, STATUS
from .validate import claims

def _t(head, rows): return "\n".join(["| " + " | ".join(head) + " |", "|" + " --- |" * len(head)] + ["| " + " | ".join(str(c).replace("|", "/").replace("\n", " ") for c in r) + " |" for r in rows]) + "\n"
def _j(root, *p):
    p = os.path.join(root, *p); return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else []

def write(root, mods, res, ppl, inv):
    out = os.path.join(root, "reports"); os.makedirs(out, exist_ok=True); done = []
    def w(n, s):
        with open(os.path.join(out, n), "w", encoding="utf-8", newline="\n") as f: f.write(s)
        done.append(n)
    nm = lambda k: str(mods[k]["name"]["value"]); C = collections.Counter; full = [k for k in mods if mods[k]["record_level"] == "full"]; order = sorted(mods, key=lambda k: nm(k).lower())
    ver = lambda r: str(r["version"]["value"] or "no version"); files = [(k, r, f) for k in mods for r in mods[k]["releases"] for f in r["files"]]; used = {f["sha256"]: (k, r) for k, r, f in files}
    ar = [r for r in inv if r.get("entries")]; bad = [r["path"] for r in inv if r.get("errors")]; flags = [(r["path"], f) for r in ar for f in r["flags"]]
    # 1 inventory
    with open(os.path.join(out, "01-inventory.csv"), "w", encoding="utf-8-sig", newline="") as f:
        c = csv.writer(f); c.writerow(["path", "record", "release", "bytes", "format", "modified", "newest entry", "classes", "sha256", "sha1", "md5"])
        for r in inv: k = used.get(r["sha256"]); c.writerow([r["path"], k[0] if k else "", k[1]["id"] if k else "", r["size"], r["format"], r.get("modified"), r.get("newest_entry", ""), effective(r)["classes"] if r.get("entries") else "", r["sha256"], r["sha1"], r["md5"]])
    done.append("01-inventory.csv")
    s = "# Complete inventory\n\n%d files, %s bytes. %d are archives. Old file lists, settings and sound files that belong to a mod are left out of the catalog; see `inventory/not-cataloged.json`. The full table is in `01-inventory.csv`; the scan data is in `inventory/collection.json`.\n\n" % (len(inv), format(sum(r["size"] for r in inv), ","), len(ar))
    s += "- Archives that could not be read: %s\n- Bundled programs, scripts or unsafe paths: %s\n- Archives packed inside another archive: %s\n" % (", ".join(bad) or "none", flags or "none", ", ".join("`%s`" % r["path"] for r in ar if r.get("nested")) or "none")
    b = C(r["path"].split("/")[0] for r in inv); sz = C()
    for r in inv: sz[r["path"].split("/")[0]] += r["size"]
    s += "\n## By Minecraft version folder\n\n" + _t(["Folder", "Files", "MB"], [(k, n, round(sz[k] / 1e6, 1)) for k, n in b.items()])
    s += "\n## Behavior worth knowing about\n\nDescriptions, not verdicts. No file was run, and a scan cannot prove a file safe.\n\n" + _t(["File", "Behavior", "Where"], [(r["path"], x, ", ".join(c[:3])) for r in ar for x, c in r["behaviours"].items()])
    w("01-inventory.md", s)
    # 3 ledgers
    w("03-research-ledgers.md", "# Research progress\n\n%s.\n\n\"Core facts done\" means the author, version and Minecraft version rest on direct evidence. \"In progress\" means at least one of them is still only probable.\n\n" % ", ".join("%s: %d" % (STATUS[k], v) for k, v in C(res[k]["status"] for k in full).most_common()) + _t(["Record", "Status", "Release", "Release status", "Still missing", "Next step"], [(nm(k), STATUS[res[k]["status"]], ver(r), STATUS[r["research"]["status"]], "; ".join(r["research"]["gaps"]), res[k]["next"]) for k in order for r in mods[k]["releases"]]))
    # 4 documentation
    docs = [(nm(k), v["title"], v["path"], v["sha256"][:16]) for k in order for v in res[k]["sources"].values() if v["capture"] == "original-file"]; p = os.path.join(root, "research", "private", "web", "index.jsonl"); caps = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []; q = capture.queue(mods, res)
    kinds = C(v["capture"] for r in res.values() for v in r["sources"].values() if v.get("url"))
    s = "# Historical documentation\n\n## Saved\n\n%d documents bundled inside the files are saved byte for byte in `research/private/bundled/`, each with its hash.\n\n%d web pages are saved. " % (len(docs), len(caps))
    s += "" if caps else "**The original web pages still have to be saved from your PC.** The research workspace could read summaries of them but could not reach the sites to download the pages. Run `modarchive.bat` and choose 1; it works through all %d addresses below and logs any it cannot save.\n\n" % len(q)
    s += "Source entries with a web address: %d read and kept as notes, %d seen only as search extracts.\n\n## Capture queue\n\n" % (kinds["notes-only"], kinds["search-extract"]) + _t(["Record", "Address", "Snapshot nearest to"], [(nm(i["mod"]), i["url"], i["target"]) for i in q]) + "\n## Bundled documents\n\n" + _t(["Mod", "Document", "Private copy", "SHA-256"], [(a, b, "`%s`" % c, "`%s`" % d) for a, b, c, d in docs])
    w("04-documentation.md", s)
    # 5 duplicates and variants
    ex, rp = report.duplicates(inv); var = _j(root, "inventory", "variants.json")
    s = "# Duplicates and variants\n\n## Exact duplicates\n\n" + ("".join("- %s\n" % " = ".join("`%s`" % p for p in v) for v in ex.values()) or "None.\n") + "\nBoth names are kept in the record. Nothing was deleted.\n\n## Same contents repackaged\n\n" + ("".join("- %s\n" % ", ".join(v.values()) for v in rp.values()) or "None.\n")
    s += "\n## Releases of the same mod, compared file by file\n\n" + _t(["Mod", "First", "Second", "Same", "Changed", "Only in first", "Only in second"], [(nm(v["mod"]), v["a_name"], v["b_name"], v["same"], v["changed"], v["only_a"], v["only_b"]) for v in var])
    s += "\n## Labels that disagree\n\n" + _t(["Mod", "What disagrees", "Reading"], [(nm(k), "; ".join("%s (%s)" % (", ".join(a["value"]) if isinstance(a["value"], list) else a["value"], a["from"]) for a in c["alternatives"]), c.get("note", "")) for k in order for r in mods[k]["releases"] for c in (r["version"], r["minecraft"]) if c.get("alternatives")])
    w("05-duplicates-and-variants.md", s)
    # 6 archives
    rows = [(nm(k), f["original_names"][0], c["archive"], CMP[c["result"]], c.get("note", "")) for k in order for r in mods[k]["releases"] for f in r["files"] for c in f["comparison"]]; ct = C(r[3] for r in rows if r[2] == "MCArchive"); exact = len({f["sha256"] for _, _, f in files if any(c["result"] == "exact-match" for c in f["comparison"])})
    w("06-archive-comparison.md", "# Comparison with other archives\n\n%d of %d distinct files match a hash published by MCArchive, Modrinth, Forge or CurseForge. MCArchive's hashes were read on 2026-12-27 and 2027-01-01 and are kept in `research/external/`. Modrinth was asked about every file added in January 2027.\n\n" % (exact, len(files)) + _t(["MCArchive result", "Files"], ct.most_common()) + "\n**Not found** means the archive did not list the mod, or had no file with that fingerprint, on that day. It does not mean lost. **Has other releases only** can hide a match, because some entries sit behind a \"more\" link that could not be opened. Other archives were not searched one by one.\n\n" + _t(["Mod", "File", "Archive", "Result", "Note"], sorted(rows, key=lambda r: (r[3] != CMP["same-name-different-file"], r[0].lower()))))
    # 7 unidentified and incomplete
    un = [k for k in order if res[k]["status"] == "needs-review"]; s = "# Unidentified and incomplete files\n\n## Needs identification or review\n\n"
    for k in un: s += "### %s\n\n%s\n\nFiles: %s\n\n%s\n\nNext: %s\n\n" % (nm(k), mods[k]["summary"], ", ".join("`%s`" % n for r in mods[k]["releases"] for f in r["files"] for n in f["original_names"]), "\n".join("- " + x for x in res[k]["questions"]), res[k]["next"])
    s += "## No author found\n\n" + "".join("- %s\n" % nm(k) for k in order if k in full and not mods[k]["people"] and k not in un) + "\n## Downloads that look incomplete\n\n" + _t(["Mod", "Release", "Missing part"], [(nm(k), ver(r), g) for k in order for r in mods[k]["releases"] for g in r["research"]["gaps"] if any(x in g.lower() for x in ("package", "folder", "templates", "sound", "outer"))])
    w("07-unidentified-and-incomplete.md", s)
    # 8 compatibility
    db = report.compatibility(mods, inv); json.dump(db, open(os.path.join(out, "08-compatibility.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False); done.append("08-compatibility.json"); lb = lambda x: nm(x.split()[0]) + " " + x.split(" ", 1)[1]
    s = "# Compatibility database\n\nThe data is in `08-compatibility.json`. It covers %d releases and %d potential conflicts. Everything here comes from reading the files, and nothing was confirmed by running them. IDs are defaults that a config file can change.\n\n" % (len(db["releases"]), len(db["potential_conflicts"])) + _t(["Kind of finding", "Count"], C(c["type"] for c in db["potential_conflicts"]).most_common())
    s += "\n## Reported at the time\n\n" + _t(["Release", "With", "Report"], [(nm(k) + " " + ver(r), c["with"], c["claim"]["value"]) for k in order for r in mods[k]["releases"] for c in r.get("conflicts", [])]) + "\n## Potential\n\n" + _t(["Releases", "Finding"], [(" / ".join(map(lb, c["releases"])), c["text"]) for c in db["potential_conflicts"]])
    s += "\n## Limits\n\n- Only numbers written in the code or in a bundled config are found. No finding does not prove two mods work together.\n- Item numbers include Minecraft's +256 offset when read from code. RedPower's come from its config file as written.\n- Biome and entity IDs are only partly covered.\n- A short class name usually means a replaced Minecraft class. The game's own jar was not available to compare with.\n"
    w("08-compatibility.md", s)
    # 13 wishlist
    old = [l.strip() for l in open(os.path.join(root, "inventory", "Mods.txt"), encoding="utf-8", errors="replace") if l.strip()] if os.path.exists(os.path.join(root, "inventory", "Mods.txt")) else []; have = {r["name"] for r in inv}; gone = [o for o in old if o not in have]
    w("13-wishlist.md", "# Missing releases\n\nMissing from this collection, not necessarily lost. Entries marked \"on MCArchive\" can be fetched there.\n\n## Named in an old file list\n\n`Mods.txt` names these, and they are no longer in the folder. They may survive in an old backup.\n\n%s\n## By mod\n\n" % "".join("- `%s`\n" % o for o in gone) + "".join("**%s**\n\n%s\n" % (nm(k), "".join("- %s\n" % x for x in mods[k]["wanted"])) for k in order if mods[k].get("wanted")))
    # 15 statistics
    cc = C(c["confidence"] for k in full for _, c in claims(mods[k])); L = C(mods[k]["licensing"]["class"] for k in full); un_d = C(k for k in full if not mods[k]["people"])
    s = "# Preservation statistics\n\n" + _t(["Measure", "Count"], [("Files in the collection", len(inv)), ("Distinct files cataloged", len(files)), ("Megabytes", round(sum(r["size"] for r in inv) / 1e6, 1)), ("Records for files held", len(full)), ("Short records for mods referred to but not held", len(mods) - len(full)), ("Releases", sum(len(m["releases"]) for m in mods.values())), ("People and teams credited", len(ppl)), ("Records with no known author", len(un_d)), ("Files matching another archive or the official source", exact), ("Documents saved from inside the files", len(docs)), ("Web pages saved", len(caps)), ("Web pages waiting to be saved", max(0, len(q) - len({c["requested"] for c in caps}))), ("Missing releases listed", sum(len(m.get("wanted", [])) for m in mods.values()))])
    s += "\n## Research status\n\n" + _t(["Status", "Records"], [(STATUS[k], v) for k, v in C(res[k]["status"] for k in full).most_common()]) + "\n## Certainty of recorded facts\n\n" + _t(["Level", "Facts"], [(CONF[k], v) for k, v in cc.most_common()]) + "\n## Original terms\n\nRecorded for accuracy; they do not decide what is archived.\n\n" + _t(["Terms", "Records"], [(LIC[k], v) for k, v in L.most_common()])
    w("15-statistics.md", s); return done
