"""Compare inventory records for static, potential conflicts. Nothing here is runtime-confirmed."""
import json, os
from itertools import combinations
from .scan import effective

VANILLA = json.load(open(os.path.join(os.path.dirname(__file__), "data", "vanilla-1.2.5.json"), encoding="utf-8"))

def _ranges(v):
    out = []
    for x in sorted(v):
        if out and x == out[-1][1] + 1: out[-1][1] = x
        else: out.append([x, x])
    return ", ".join(str(a) if a == b else "%d-%d" % (a, b) for a, b in out)

def groups(records):
    """records: {label: [inventory records that are installed together]} -> per-release facts"""
    out = {}
    for label, recs in records.items():
        ids = {}
        eff = [effective(r) for r in recs]
        for e in eff:
            for i in e["ids"]: ids.setdefault(i["kind"], {}).setdefault(i["value"], []).append(i)
        out[label] = dict(ids=ids, classes={c for e in eff for c in e["vanilla"]})
    return out

def findings(records, same_mod=(), versions=None):
    """versions: {label: [Minecraft versions]}. Only releases for a shared version are compared."""
    versions = versions or {}; mc = lambda k: set(versions.get(k) or ["1.2.5"])
    g, out = groups(records), []
    van = set(range(VANILLA["blocks"][0], VANILLA["blocks"][1] + 1))
    for a, d in g.items():
        if "1.2.5" not in mc(a): continue   # the list of Minecraft's own IDs is for 1.2.5
        blocks = d["ids"].get("block", {})
        # a number written straight into the code (no field or setting) for a vanilla ID is normally a deliberate replacement
        rep = {v for v in van & set(blocks) if all(i["method"] == "constructor-literal" for i in blocks[v])}
        if rep: out.append(dict(type="vanilla-block-replaced", releases=[a], values=sorted(rep), text="Appears to replace Minecraft block %s on purpose (%s)" % (_ranges(rep), ", ".join(sorted({i["where"].split("/")[-1] for v in rep for i in blocks[v]}))), basis="static-potential"))
        hit = (van & set(blocks)) - rep
        if hit: out.append(dict(type="block-id-vanilla", releases=[a], values=sorted(hit), text="Default block IDs %s are already used by Minecraft 1.2.5" % _ranges(hit), basis="static-potential"))
    for a, b in combinations(sorted(g), 2):
        if frozenset((a, b)) in same_mod or not mc(a) & mc(b): continue
        for kind in ("block", "item", "entity"):
            hit = set(g[a]["ids"].get(kind, {})) & set(g[b]["ids"].get(kind, {}))
            if hit: out.append(dict(type=kind + "-id", releases=[a, b], values=sorted(hit), text="Both default to %s ID %s" % (kind, _ranges(hit)), basis="static-potential"))
        hit = g[a]["classes"] & g[b]["classes"]
        if hit and "minecraft-forge" in (a.split()[0], b.split()[0]):
            out.append(dict(type="on-top-of-forge", releases=[a, b], values=sorted(hit), text="Replaces Forge's copy of Minecraft class %s, so it goes in after Forge and may undo part of it" % ", ".join(sorted(hit)), basis="static-potential"))
        elif hit: out.append(dict(type="class-replacement", releases=[a, b], values=sorted(hit), text="Both contain Minecraft class %s; whichever is installed last wins" % ", ".join(sorted(hit)), basis="static-potential"))
    return out
