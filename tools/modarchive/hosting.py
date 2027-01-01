"""Prepare the separate download repository, check mirrors against it and make verified backups. Nothing here uploads."""
import hashlib, json, os, re, shutil, urllib.parse
from . import report, virustotal

TAG = lambda mod: "files-" + mod
def upload_name(mod, rel, sha, name):
    """A plain name that GitHub, mirrors and Windows all keep unchanged. The original name lives in the manifest."""
    ext = re.search(r"\.(zip|jar|rar|7z|txt|litemod|exe|gz|lang|pak)$", name, re.I)
    return "%s--%s--%s%s" % (mod[:50], re.sub(r"[^a-z0-9.]+", "-", rel.lower()).strip("-.")[:40], sha[:8], ext[0].lower() if ext else ".bin")

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()

def config(root):
    p = os.path.join(root, "hosting", "config.json")
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"live": False, "repository": "", "mirrors": []}

def plan(root, mods, inv):
    """One row per distinct file, with where it will live."""
    c, by, rows = config(root), {r["sha256"]: r for r in inv}, []
    for r in report.manifest(mods, inv):
        up = upload_name(r["mod"], r["release"], r["sha256"], r["names"][0]); src = by[r["sha256"]]["path"]
        loc = ["https://github.com/%s/releases/download/%s/%s" % (c["repository"], TAG(r["mod"]), urllib.parse.quote(up))] + [m.rstrip("/") + "/" + up for m in c.get("mirrors", [])] if c.get("repository") else []
        rows.append(dict(r, upload_name=up, release_tag=TAG(r["mod"]), collection_path=src, planned_locations=loc))
    return rows

def cleared(root, rows):
    """Rows that may be offered: not withdrawn, and the VirusTotal check found nothing or a person approved the file."""
    v = virustotal.verdicts(root, [r["sha256"] for r in rows])
    return [r for r in rows if r.get("state") not in ("under-review", "removed") and v[r["sha256"]] == "clear"]

def links(root, rows):
    """sha256 -> download addresses the website may show. Empty until the archive is switched live."""
    if not config(root).get("live"): return {}
    return {r["sha256"]: r["planned_locations"] for r in cleared(root, rows)}

def write(root, mods, res, inv):
    rows = plan(root, mods, inv); out = os.path.join(root, "hosting", "files-repository"); rel = os.path.join(out, "releases")
    shutil.rmtree(rel, ignore_errors=True); os.makedirs(rel)
    names = [r["upload_name"] for r in rows]; assert len(set(names)) == len(names), "upload names must be unique"
    J = lambda p, d: open(os.path.join(out, p), "w", encoding="utf-8", newline="\n").write(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
    J("manifest.json", dict(format="legacy-mod-files", version=1, note="Hashes identify the files. Addresses may change; hashes do not.", files=[{k: v for k, v in r.items() if k not in ("locations", "collection_path")} for r in rows]))
    J("download-map.json", {r["sha256"]: r["planned_locations"] for r in cleared(root, rows)})
    open(os.path.join(out, "SHA256SUMS"), "w", encoding="utf-8", newline="\n").write("".join("%s  %s\n" % (r["sha256"], r["upload_name"]) for r in sorted(rows, key=lambda r: r["upload_name"])))
    by = {}
    for r in rows: by.setdefault(r["mod"], []).append(r)
    for mid, rs in by.items():
        m = mods[mid]; credit = ", ".join("%s (%s)" % (p["claim"]["value"], p["role"]) for p in m["people"]) or "Not known. If you recognize this file, please say so."
        terms = m["licensing"]["claim"]["value"] or "Not established."
        t = "# %s\n\n%s\n\n**Credit:** %s\n\n**Original terms:** %s\n\n| Original file name | Release | Size | SHA-256 |\n|---|---|---|---|\n" % (m["name"]["value"], m["summary"], credit, terms)
        t += "".join("| %s | %s | %s | `%s` |\n" % ("<br>".join(r["names"]).replace("|", "\\|"), r["release"], format(r["size"], ","), r["sha256"]) for r in rs)
        t += "\nThis file is preserved unchanged for historical purposes. The archive claims no ownership of it and grants no licence to it; all rights stay with the holders. Rights holders can ask for a correction or removal through the catalog's policy page.\n"
        open(os.path.join(rel, TAG(mid) + ".md"), "w", encoding="utf-8", newline="\n").write(t)
    return rows

def check(folder, rows):
    """Compare a folder of uploaded or mirrored files with the manifest."""
    want = {r["upload_name"]: r for r in rows}; have = {f: os.path.join(d, f) for d, _, fs in os.walk(folder) for f in fs}
    missing = [n for n in want if n not in have]; bad = [n for n in want if n in have and sha(have[n]) != want[n]["sha256"]]
    return missing, bad, sorted(set(have) - set(want) - {"manifest.json", "download-map.json", "SHA256SUMS"})

def stage(collection, out, rows):
    """Copy originals into an upload folder under their upload names, checking every hash. The collection is only read."""
    os.makedirs(out, exist_ok=True); n = 0
    for r in rows:
        dst = os.path.join(out, r["release_tag"], r["upload_name"]); os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(dst):
            if sha(dst) != r["sha256"]: raise SystemExit("Different file already at " + dst)
            continue
        src = os.path.join(collection, *r["collection_path"].split("/"))
        if sha(src) != r["sha256"]: raise SystemExit("Collection file changed: " + r["collection_path"])
        shutil.copyfile(src, dst)
        if sha(dst) != r["sha256"]: raise SystemExit("Copy failed its hash check: " + dst)
        n += 1
    return n

def backup(collection, dest, inv):
    """Content-addressed master copy: files/ab/<sha256>, plus the list of original names. Existing files are never replaced."""
    if os.path.abspath(dest).startswith(os.path.abspath(collection) + os.sep): raise SystemExit("Choose a backup folder outside the collection.")
    new = 0; names = {}
    for r in inv:
        names.setdefault(r["sha256"], []).append(dict(path=r["path"], modified=r.get("modified"), size=r["size"]))
        dst = os.path.join(dest, "files", r["sha256"][:2], r["sha256"])
        if not os.path.exists(dst):
            src = os.path.join(collection, *r["path"].split("/"))
            if sha(src) != r["sha256"]: raise SystemExit("Collection file changed: " + r["path"])
            os.makedirs(os.path.dirname(dst), exist_ok=True); tmp = dst + ".part"; shutil.copyfile(src, tmp)
            if sha(tmp) != r["sha256"]: raise SystemExit("Copy failed its hash check: " + r["path"])
            os.replace(tmp, dst); new += 1
    open(os.path.join(dest, "original-names.json"), "w", encoding="utf-8").write(json.dumps(names, indent=1, ensure_ascii=False))
    bad = [h for h in names if sha(os.path.join(dest, "files", h[:2], h)) != h]
    return new, len(names), bad
