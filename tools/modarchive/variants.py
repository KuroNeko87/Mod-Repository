"""Compare the contents of different releases of the same mod, file by file."""
import hashlib, os
from itertools import combinations
from .scan import entries, sniff

def contents(path):
    data = open(path, "rb").read()
    try: return {n: hashlib.sha256(b).hexdigest() for n, b, _ in entries(data, sniff(data))} if sniff(data) in ("zip", "rar", "7z") else {}
    except Exception: return {}   # a damaged or oversized file cannot be compared

def compare(mods, inv, collection):
    by, out = {}, []
    for r in inv: by.setdefault(r["sha256"], r["path"])
    for mid, m in mods.items():
        rel = [(r["id"], f["original_names"][0], os.path.join(collection, *by[f["sha256"]].split("/"))) for r in m["releases"] for f in r["files"]]
        if len({r["id"] for r in m["releases"]}) < 2: continue
        c = {p: contents(p) for _, _, p in rel}
        pairs = combinations(rel, 2) if len(rel) <= 8 else zip(rel, rel[1:])   # long histories: each release against the next one
        for (ra, na, pa), (rb, nb, pb) in pairs:
            if ra == rb: continue
            a, b = c[pa], c[pb]; common = a.keys() & b.keys()
            if not common: continue
            out.append(dict(mod=mid, a=ra, b=rb, a_name=na, b_name=nb, same=sum(a[k] == b[k] for k in common), changed=sum(a[k] != b[k] for k in common), only_a=len(a.keys() - b.keys()), only_b=len(b.keys() - a.keys())))
    return out
