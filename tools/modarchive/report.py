"""Build facts shared by the reports and the website."""
from .compat import findings, groups

def installed_together(mods, inv):
    """One label per release, holding the inventory records of all its files."""
    by = {}
    for r in inv: by.setdefault(r["sha256"], r)
    out = {}
    for mid, m in mods.items():
        for rel in m["releases"]:
            recs = [by[f["sha256"]] for f in rel["files"] if f["sha256"] in by]
            if recs: out[mid + " " + rel["id"]] = recs
    return out

def conflicts(mods, inv):
    recs = installed_together(mods, inv)
    by = {}
    for a in recs: by.setdefault(a.split()[0], []).append(a)
    same = {frozenset((a, b)) for g in by.values() for a in g for b in g if a != b}
    return findings(recs, same, {k + " " + r["id"]: r["minecraft"]["value"] for k, m in mods.items() for r in m["releases"]})

def duplicates(inv):
    g = {}
    for r in inv: g.setdefault(r["sha256"], []).append(r["path"])
    exact = {k: v for k, v in g.items() if len(v) > 1}
    c = {}
    for r in inv:
        if r.get("contents_sha256"): c.setdefault(r["contents_sha256"], {}).setdefault(r["sha256"], r["path"])
    return exact, {k: v for k, v in c.items() if len(v) > 1}

def export(mods, ppl):
    """Portable catalog for other archives: facts and identifiers, no private research."""
    return {"format": "minecraft-mod-catalog", "version": 2, "people": list(ppl.values()), "mods": list(mods.values())}

def manifest(mods, inv):
    by = {r["sha256"]: r for r in inv}
    rows = []
    for mid, m in mods.items():
        for rel in m["releases"]:
            for f in rel["files"]:
                r = by[f["sha256"]]
                rows.append(dict(mod=mid, release=rel["id"], names=f["original_names"], size=r["size"], sha256=r["sha256"], sha1=r["sha1"], md5=r["md5"], locations=f["distribution"].get("urls", []), state=f["distribution"]["state"]))
    return rows

def compatibility(mods, inv):
    """The legacy compatibility database: defaults read from each release, plus every potential or reported conflict."""
    recs = installed_together(mods, inv); g = groups(recs); by = {}
    for mid, m in mods.items():
        for r in m["releases"]:
            k = mid + " " + r["id"]; d = g.get(k, dict(ids={}, classes=set()))
            by[k] = dict(minecraft=r["minecraft"]["value"], loader=r["loader"]["value"], loader_version=r.get("loader_version", {}).get("value"), side=r["side"]["value"], install=r["install"]["value"], requires=[dict(mod=q["mod"], note=q["claim"]["value"], confidence=q["claim"]["confidence"]) for q in r["requires"]],
                default_ids={t: sorted(v) for t, v in d["ids"].items()}, minecraft_classes=sorted(d["classes"]), reported_conflicts=[dict(with_=c["with"], text=c["claim"]["value"], basis=c["basis"]) for c in r.get("conflicts", [])])
    return dict(format="legacy-compatibility", version=1, note="IDs are defaults read from the files and can be changed in config files. Nothing here was confirmed by running the mods.", releases=by, potential_conflicts=conflicts(mods, inv))
