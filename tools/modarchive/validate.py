"""Validate catalog and research files: shape (JSON Schema) and rules a schema cannot express."""
import glob, json, os, re, unicodedata
import yaml
from jsonschema import Draft202012Validator

STRONG = {"primary", "archived-primary"}
MEDIUM = {"contemporary", "curated"}

def load(root):
    def rd(p): return yaml.safe_load(open(p, encoding="utf-8"))
    mods = {os.path.basename(p)[:-5]: rd(p) for p in sorted(glob.glob(os.path.join(root, "catalog/mods/*.yaml")))}
    res = {os.path.basename(p)[:-5]: rd(p) for p in sorted(glob.glob(os.path.join(root, "research/mods/*.yaml")))}
    ppl = {os.path.basename(p)[:-5]: rd(p) for p in sorted(glob.glob(os.path.join(root, "catalog/people/*.yaml")))}
    return mods, res, ppl

def claims(node, path=""):
    if isinstance(node, dict):
        if "confidence" in node and "value" in node: yield path, node
        for k, v in node.items(): yield from claims(v, path + "/" + str(k))
    elif isinstance(node, list):
        for i, v in enumerate(node): yield from claims(v, "%s[%d]" % (path, i))

def check_claim(c, src):
    e = []
    d, i = c.get("direct", []), c.get("indirect", [])
    for s in d + i:
        if s not in src: e.append("cites unknown source " + s)
    ds = [src[s] for s in d if s in src]
    if any(s["reliability"] == "collection" for s in ds): e.append("file names, folders and timestamps cannot be direct evidence")
    if c["confidence"] == "confirmed":
        strong = any(s["reliability"] in STRONG for s in ds)
        medium = {s.get("group", s.get("url", s["title"])) for s in ds if s["reliability"] in MEDIUM}
        if not strong and len(medium) < 2: e.append("confirmed without direct primary evidence or two independent sources")
    if c["confidence"] == "probable" and not d + i: e.append("probable without any evidence")
    if c["confidence"] == "conflicting" and len(c.get("alternatives", [])) < 2: e.append("conflicting without at least two alternatives")
    if c["confidence"] == "unknown" and c["value"] is not None: e.append("unknown must have an empty value")
    return e

def validate(root, inventory=None):
    err = []
    mods, res, ppl = load(root)
    S = {n: Draft202012Validator(json.load(open(os.path.join(root, "schema", n + ".schema.json"), encoding="utf-8"))) for n in ("mod", "research")}
    seen = {}
    inv = {r["sha256"]: r for r in inventory or []}
    for mid, m in mods.items():
        err += ["%s: %s: %s" % (mid, "/".join(map(str, x.path)), x.message[:160]) for x in S["mod"].iter_errors(m)]
        if m.get("id") != mid: err.append(mid + ": id does not match file name")
        if mid not in res: err.append(mid + ": no research file"); continue
        for p, c in claims(m): err += ["%s%s: %s" % (mid, p, x) for x in check_claim(c, res[mid].get("sources", {}))]
        for r in m.get("relations", []):
            if r["mod"] not in mods: err.append("%s: relation to missing mod %s" % (mid, r["mod"]))
        for p in m.get("people", []):
            if p["person"] not in ppl: err.append("%s: missing person %s" % (mid, p["person"]))
        for r in m.get("releases", []):
            for q in r["requires"]:
                if q["mod"] not in mods: err.append("%s %s: requires missing mod %s" % (mid, r["id"], q["mod"]))
            for f in r["files"]:
                if f["sha256"] in seen: err.append("%s: file %s already in %s" % (mid, f["sha256"][:12], seen[f["sha256"]]))
                seen[f["sha256"]] = mid + " " + r["id"]
                if inv:
                    if f["sha256"] not in inv: err.append("%s: file %s not in inventory" % (mid, f["sha256"][:12]))
                    else:
                        names = {x["path"].split("/")[-1] for x in inventory if x["sha256"] == f["sha256"]}
                        if names != set(f["original_names"]): err.append("%s: original names differ from inventory: %s" % (mid, names ^ set(f["original_names"])))
                for k in f["comparison"]:
                    if k["result"] == "exact-match" and k.get("hash") and k["hash"].split(":")[-1] not in (f["sha256"], inv.get(f["sha256"], {}).get("md5"), inv.get(f["sha256"], {}).get("sha1")):
                        err.append("%s: claimed exact match but hashes differ for %s" % (mid, f["original_names"][0]))
                if f["distribution"]["archive"] == "withdrawn" and f["distribution"]["state"] == "published": err.append(mid + ": withdrawn file marked published")
    for mid, m in mods.items():
        if mid in res: err += ["%s: %s" % (mid, e) for e in cited_text(root, m, res[mid].get("sources", {}))]
    for rid, r in res.items():
        err += ["research/%s: %s: %s" % (rid, "/".join(map(str, x.path)), x.message[:160]) for x in S["research"].iter_errors(r)]
        if rid not in mods: err.append("research/%s: no catalog record" % rid)
        for sid, s in r.get("sources", {}).items():
            if s["capture"] == "original-file" and not (s.get("sha256") and s.get("path")): err.append("research/%s %s: saved file needs path and hash" % (rid, sid))
    return err

def cited_text(root, m, src):
    """A confirmed version or person that rests only on saved documents must appear in at least one of them."""
    err, squash = [], lambda t: re.sub(r"[\W_]", "", unicodedata.normalize("NFKC", str(t)).lower())
    def text(k):
        s = src.get(k, {}); p = os.path.join(root, *s.get("path", "?").split("/"))
        if s.get("capture") != "original-file" or not os.path.exists(p): return None   # private copies are not in every checkout
        b = open(p, "rb").read(); return squash(b.decode("utf-8", "replace") + b.decode("cp932", "replace"))
    def look(c, words, what):
        t = [text(k) for k in c.get("direct", [])]
        if c["confidence"] == "confirmed" and t and None not in t and not any(squash(w) in x for w in words for x in t): err.append("%s %s is marked confirmed but is not in the cited document" % (what, c["value"]))
    for p in m.get("people", []): look(p["claim"], [w for w in re.split(r"[(),]| and ", str(p["claim"]["value"])) if squash(w)], "person")
    for r in m.get("releases", []):
        v = r["version"]; n = re.search(r"\d[\w.]*", str(v["value"] or "")); look(v, [n[0] if n else str(v["value"])], "version")
    return err
