"""Static website generator: plain HTML, one stylesheet, one small search script. Opens straight from disk."""
import datetime, html, json, os, shutil
from collections import Counter
from . import hosting, report, virustotal
from .compat import _ranges
from .scan import effective
from .validate import claims

E = lambda s: html.escape(str(s), quote=True)
LIC = {"explicit-permission": "Redistribution allowed", "restrictive": "Restrictive terms", "unknown": "Not established", "missing": "No terms found", "public-domain": "Public domain", "open-source": "Open source"}
CONF = {"confirmed": "Confirmed", "probable": "Probable", "conflicting": "Sources conflict", "unknown": "Unknown"}
CMP = {"exact-match": "Exact match", "other-release-only": "Has other releases only", "different-container": "Same release, different file type", "not-found": "Not found", "same-name-different-file": "Same name, different file"}
BASIS = {"static-potential": "Potential, from file inspection", "historically-documented": "Documented at the time", "runtime-confirmed": "Confirmed by running"}
LMM = "LittleMaid packs"
STATUS = {"queued": "Not started", "active": "In progress", "needs-review": "Needs review", "complete": "Core facts done", "exhausted": "Sources exhausted"}

class Site:
    def __init__(s, mods, res, ppl, inv, out, root=None):
        s.m, s.r, s.p, s.inv, s.out = mods, res, ppl, inv, out
        def lines(*q):
            f = os.path.join(root, *q) if root else ""
            return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()] if os.path.exists(f) else []
        s.dl = hosting.links(root, hosting.plan(root, mods, inv)) if root else {}
        s.cap = {}; [s.cap.setdefault(c["mod"], []).append(c) for c in lines("research", "private", "web", "index.jsonl")]
        v = os.path.join(root, "inventory", "variants.json") if root else ""; s.var = {}
        [s.var.setdefault(x["mod"], []).append(x) for x in (json.load(open(v, encoding="utf-8")) if os.path.exists(v) else [])]
        s.vt, s.dec, s.live = (virustotal.load(root), virustotal.decisions(root), bool(hosting.config(root).get("live"))) if root else ({}, {}, False)
        s.by = {r["sha256"]: r for r in inv}; s.conf = report.conflicts(mods, inv); s.n = 0; s.cx = {}
        for c in s.conf:
            for k in c["releases"]: s.cx.setdefault(k, []).append(c)
    def nm(s, k): return s.m[k]["name"]["value"] if k in s.m else k
    def tag(s, c): return '<span class="c c-%s">%s</span>' % (c, CONF[c])
    def val(s, v): return E(", ".join(map(str, v)) if isinstance(v, list) else v if v is not None else "Not known")
    def cite(s, mid, c):
        src = s.r[mid]["sources"]; o = []
        for k in c.get("direct", []) + c.get("indirect", []): o.append('<a href="#s-%s" title="%s">%s</a>' % (E(k), E(src[k]["title"]), E(k)))
        return '<span class="cite">%s</span>' % " ".join(o) if o else ""
    def claim(s, mid, c, val=None):
        t = "%s %s %s" % (val or s.val(c["value"]), s.tag(c["confidence"]), s.cite(mid, c))
        if c.get("alternatives"): t += '<ul class="alt">%s</ul>' % "".join("<li>%s <span>from the %s</span></li>" % (s.val(a["value"]), E(a["from"])) for a in c["alternatives"])
        if c.get("note"): t += '<p class="note">%s</p>' % E(c["note"])
        return t
    def page(s, path, title, body, active=""):
        up = "../" * path.count("/")
        nav = "".join('<a href="%s%s"%s>%s</a>' % (up, h, ' aria-current="page"' if h == active else "", t) for h, t in [("index.html", "Mods"), ("people.html", "Authors"), ("install.html", "Installing"), ("conflicts.html", "Compatibility"), ("documents.html", "Documents"), ("wanted.html", "Missing"), ("stats.html", "Statistics"), ("policy.html", "Policy")])
        p = os.path.join(s.out, path); os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><link rel="stylesheet" href="%sstyle.css"></head><body><a class="skip" href="#main">Skip to content</a><header><div class="w"><a class="brand" href="%sindex.html">Legacy Mod Archive</a><nav aria-label="Main">%s</nav></div></header><main id="main" class="w">%s</main><footer><div class="w"><p>%s Mods belong to their respective authors. Not affiliated with Mojang or Microsoft.</p></div></footer></body></html>' % (E(title), up, up, nav, body, "" if s.dl else "Downloads are not open yet."))
        s.n += 1
    def button(s, h):
        u = s.dl.get(h)
        return '<p class="dl">%s</p>' % " ".join('<a class="btn" href="%s">%s</a>' % (E(x), "Download" if i == 0 else "Mirror %d" % i) for i, x in enumerate(u)) if u else "<button disabled>%s</button>" % ("Download on hold" if s.live else "Download not open yet")
    def scan(s, h):
        """What VirusTotal said, in one line, with the date and the full report."""
        e, d = s.vt.get(h), s.dec.get(h); v = virustotal.verdict(e, d); day = lambda x: "%d %s" % (int(x[8:]), datetime.date.fromisoformat(x).strftime("%B %Y"))
        why = ' <span class="meta">%s</span>' % E(d["reason"]) if d and d.get("reason") else ""
        if not e: t = "Not checked yet."
        elif e["state"] == "unknown": t = "VirusTotal does not know this file%s." % (", so it was sent there for scanning" if e.get("sent") else " yet")
        elif e["engines"] < virustotal.ENGINES: t = "Waiting for a complete scan."
        else:
            t = ("No engine flagged this file (0 of %d)." % e["engines"] if not e["flagged"] else "<b>%d of %d engines flagged this file.</b>" % (e["flagged"], e["engines"])) + (" Scanned %s." % day(e["scanned"]) if e.get("scanned") else "")
            if e["flagged"]: t += " %s %s" % (E("; ".join("%s: %s" % x for x in list(e.get("names", {}).items())[:5])) + ".", {"clear": "Checked by a person and approved.", "review": "Often a false alarm with old mods. The download waits until a person has looked.", "held": "The download is on hold."}[v])
            elif v == "held": t += " The download is on hold."
            t += ' <a href="%s">Full report</a>' % (virustotal.PAGE % h)
        return '<p class="vt vt-%s"><span>VirusTotal</span> %s%s</p>' % (v, t, why)
    def rel_row(s, mid, r):
        rows = [("Minecraft", s.claim(mid, r["minecraft"])), ("Released", s.claim(mid, r["released"])), ("Loader", s.claim(mid, r["loader"]))]
        if "loader_version" in r: rows.append(("Loader version", s.claim(mid, r["loader_version"])))
        rows += [("Client or server", s.claim(mid, r["side"])), ("Install into", s.claim(mid, r["install"]))]
        if r["requires"]: rows.append(("Requires", "".join('<div class="req">%s</div>' % s.claim(mid, q["claim"], '<a href="%s.html">%s</a>: %s' % (q["mod"], E(s.nm(q["mod"])), s.val(q["claim"]["value"]))) for q in r["requires"])))
        rows.append(("Terms for this release", s.claim(mid, r["licensing"]["claim"], "<b>%s.</b> %s" % (LIC[r["licensing"]["class"]], E(r["licensing"]["claim"]["value"] or "")))))
        for k, t in (("changes", "Changes"), ("known_bugs", "Known bugs")):
            if k in r: rows.append((t, s.claim(mid, r[k])))
        h = '<section class="rel" id="r-%s"><h3>%s <span class="st">%s</span></h3>%s<dl>%s</dl>' % (E(r["id"]), s.val(r["version"]["value"] or "No version"), STATUS[r["research"]["status"]], '<p class="vc">Version: %s</p>' % s.claim(mid, r["version"]) if r["version"]["confidence"] != "confirmed" or r["version"].get("note") else "", "".join("<div><dt>%s</dt><dd>%s</dd></div>" % x for x in rows))
        h += "<h4>Files</h4>"
        for f in r["files"]:
            v = s.by[f["sha256"]]
            cm = "".join("<li>%s: <b>%s</b>%s</li>" % (('<a href="%s">%s</a>' % (E(c["record"]), E(c["archive"]))) if c.get("record") else E(c["archive"]), CMP[c["result"]], ". " + E(c["note"]) if c.get("note") else "") for c in f["comparison"]) or "<li>Not compared yet</li>"
            h += '<div class="file"><p><b>%s</b></p><p class="meta">%s bytes, %s</p><p class="hash"><span>SHA-256</span> <code>%s</code></p><ul>%s</ul>%s%s</div>' % ("<br>".join(E(n) for n in f["original_names"]), format(v["size"], ","), E(f["role"]), f["sha256"], cm, s.scan(f["sha256"]), s.button(f["sha256"]))
        ids = {}
        for f in r["files"]:
            for i in effective(s.by[f["sha256"]])["ids"]: ids.setdefault(i["kind"], set()).add(i["value"])
        cl = sorted({c for f in r["files"] for c in effective(s.by[f["sha256"]])["vanilla"]})
        lab = mid + " " + r["id"]; mine = s.cx.get(lab, [])
        comp = "".join("<div><dt>Default %s IDs</dt><dd>%s</dd></div>" % (k, _ranges(v)) for k, v in sorted(ids.items()))
        if cl: comp += "<div><dt>Minecraft classes included</dt><dd>%s</dd></div>" % (E(", ".join(cl)) if len(cl) < 20 else "%d classes" % len(cl))
        if comp: h += "<h4>Compatibility facts read from the files</h4><dl>%s</dl>" % comp
        if mine or r.get("conflicts"):
            h += '<h4>Conflicts</h4><ul class="conf">'
            for c in r.get("conflicts", []): h += "<li><b>%s.</b> %s <i>%s</i></li>" % (E(c["with"]), s.claim(mid, c["claim"]), BASIS[c["basis"]])
            for c in mine[:30]:
                o = [x for x in c["releases"] if x != lab]
                h += "<li>%s%s. <i>%s</i></li>" % ('<a href="%s.html">%s %s</a>: ' % (o[0].split()[0], E(s.nm(o[0].split()[0])), E(o[0].split(" ", 1)[1])) if o else "", E(c["text"]), BASIS[c["basis"]])
            if len(mine) > 30: h += "<li>And %d more. The full list is in <a href=\"../compatibility.json\">compatibility.json</a>.</li>" % (len(mine) - 30)
            h += "</ul>"
        if r["research"]["gaps"]: h += "<h4>Still missing</h4><ul>%s</ul>" % "".join("<li>%s</li>" % E(g) for g in r["research"]["gaps"])
        return h + "</section>"
    def mod(s, mid):
        m, q = s.m[mid], s.r[mid]
        b = '<p class="crumb"><a href="../index.html">Mods</a></p><h1>%s</h1>' % s.val(m["name"]["value"])
        if m["name"].get("note"): b += '<p class="note">%s %s %s</p>' % (E(m["name"]["note"]), s.tag(m["name"]["confidence"]), s.cite(mid, m["name"]))
        b += '<p class="lead">%s</p>' % E(m["summary"])
        if m["record_level"] == "stub": b += '<p class="stub">Not in the collection. Listed because other records refer to it.</p>'
        if m["kind"] == "unidentified": b += '<p class="stub">Unidentified file. If you recognize it, the evidence below is a starting point.</p>'
        rows = [("By", "<br>".join('<a href="../people/%s.html">%s</a>, %s %s %s' % (p["person"], E(s.p[p["person"]]["name"]), E(p["role"]), s.tag(p["claim"]["confidence"]), s.cite(mid, p["claim"])) for p in m["people"]) or "Not known")]
        L = m["licensing"]; rows.append(("Terms", s.claim(mid, L["claim"], "<b>%s.</b> %s" % (LIC[L["class"]], E(L["claim"]["value"] or ""))) + ('<p class="note">Applies to other releases, not assumed for the ones below.</p>' if L.get("applies_to") == "other-releases" else "")))
        W = {"addon-of": "Add-on for", "requires": "Requires", "supports": "Works with", "patches": "Patches", "successor-of": "Continues", "succeeded-by": "Continued as", "derived-from": "Based on"}
        if m["relations"]: rows.append(("Related", "".join('<div class="req">%s</div>' % s.claim(mid, r["claim"], '%s <a href="%s.html">%s</a>' % (W[r["type"]], r["mod"], E(s.nm(r["mod"])))) for r in m["relations"])))
        back = sorted({(k, "requires") for k, o in s.m.items() if any(x["mod"] == mid for r in o["releases"] for x in r["requires"])} | {(k, r["type"]) for k, o in s.m.items() for r in o["relations"] if r["mod"] == mid and r["type"] not in ("requires",)})
        if back: rows.append(("Used by", ", ".join('<a href="%s.html">%s</a> (%s)' % (k, E(s.nm(k)), t.replace("-", " ").replace("requires", "needs it").replace("supports", "works with it")) for k, t in back)))
        ST = {"read": "read", "search-extract": "seen in search only", "unavailable": "unavailable", "not-opened": "not opened yet"}
        if m.get("links"): rows.append(("Original pages", "<br>".join('<a href="%s">%s</a> <span class="meta">(%s)</span>' % (E(l["url"]), E(l["type"].replace("-", " ").capitalize()), ST[l["state"]]) for l in m["links"])))
        b += "<dl>%s</dl>" % "".join("<div><dt>%s</dt><dd>%s</dd></div>" % x for x in rows)
        if m["releases"]: b += "<h2>Releases</h2>" + "".join(s.rel_row(mid, r) for r in m["releases"])
        if s.var.get(mid):
            vn = {r["id"]: s.val(r["version"]["value"] or r["id"]) for r in m["releases"]}
            b += '<h2>How the releases differ</h2><div class="tw"><table class="plain"><thead><tr><th>Compared</th><th>Same files</th><th>Changed</th><th>Only in the first</th><th>Only in the second</th></tr></thead><tbody>%s</tbody></table></div>' % "".join("<tr><td>%s and %s</td><td>%d</td><td>%d</td><td>%d</td><td>%d</td></tr>" % (vn[x["a"]], vn[x["b"]], x["same"], x["changed"], x["only_a"], x["only_b"]) for x in s.var[mid])
        docs = [v for v in q["sources"].values() if v["capture"] == "original-file"]; cp = s.cap.get(mid, [])
        if docs or cp: b += "<h2>Historical documentation</h2><ul>%s</ul><p class=\"note\">Listed for reference. The archive keeps private copies; the text itself is not republished here.</p>" % ("".join("<li>%s <span class=\"meta\">(inside the download, SHA-256 %s)</span></li>" % (E(v["title"]), v["sha256"][:16]) for v in docs) + "".join('<li><a href="%s">%s</a> <span class="meta">(%s, saved %s)</span></li>' % (E(c.get("wayback_url") or c["url"]), E(c.get("title") or c["url"]), "Wayback snapshot" if c["source"] == "wayback" else "web page", c["retrieved"][:10]) for c in cp))
        if q["questions"]: b += "<h2>Open questions</h2><ul>%s</ul>" % "".join("<li>%s</li>" % E(x) for x in q["questions"])
        RL = {"primary": "Primary", "archived-primary": "Archived primary", "contemporary": "From the period", "curated": "Later, curated", "repost": "Repost", "collection": "Collection only"}
        CP = {"original-file": "Original saved privately", "notes-only": "Read; notes kept", "search-extract": "Search extract only", "none": ""}
        b += '<h2>Sources</h2><ol class="src">%s</ol>' % "".join('<li id="s-%s"><b>%s</b> %s <span class="meta">%s</span>%s</li>' % (E(k), E(k), '<a href="%s">%s</a>' % (E(v["url"]), E(v["title"])) if v.get("url") else E(v["title"]), "; ".join(x for x in (RL[v["reliability"]], CP[v["capture"]]) if x), '<p class="note">%s</p>' % E(v["notes"]) if v.get("notes") else "") for k, v in q["sources"].items())
        b += '<p class="own">Is this your work, or do you know more about it? See <a href="../policy.html#holders">corrections, credit and removal</a>.</p>'
        s.page("mods/%s.html" % mid, "%s | Legacy Mod Archive" % s.nm(mid), b)
    def build(s):
        full = [k for k in s.m if s.m[k]["record_level"] == "full"]; order = sorted(s.m, key=lambda k: s.nm(k).lower())
        group = lambda k: LMM if any(r["type"] == "addon-of" and r["mod"] == "littlemaidmob" for r in s.m[k]["relations"]) else {"mod": "Mods", "addon": "Add-ons", "library": "Libraries and loaders", "loader": "Libraries and loaders", "patch": "Patches", "unidentified": "Unidentified", "pack": "Packs"}[s.m[k]["kind"]]
        rows = ""
        for k in order:
            m = s.m[k]; mc = sorted({v for r in m["releases"] for v in (r["minecraft"]["value"] or [])}); lo = " ".join(str(r["loader"]["value"] or "") for r in m["releases"]); lt = [t for t in ("Forge", "ModLoader", "LiteLoader", "Fabric") if t in lo] or (["Other"] if m["releases"] else [])
            text = " ".join([s.nm(k), k, m["summary"], m.get("original_title", ""), *m.get("aliases", []), *m.get("categories", []), *(" ".join([s.p[p["person"]]["name"], *s.p[p["person"]].get("aliases", [])]) for p in m["people"]), *(n for r in m["releases"] for f in r["files"] for n in f["original_names"]), *(f["sha256"] for r in m["releases"] for f in r["files"])]).lower()
            by = ", ".join(s.p[p["person"]]["name"] for p in m["people"] if any(w in p["role"] for w in ("author", "developer", "maintainer"))) or "Not known"
            rows += '<tr data-t="%s" data-mc="%s" data-lo="%s" data-k="%s" data-c="%s"><td><a href="mods/%s.html">%s</a><p>%s</p></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % (E(text), E("|".join(mc)), E("|".join(lt)), E(group(k)), E("|".join(m.get("categories", []))), k, E(s.nm(k)), E(m["summary"]), E(by), E(", ".join(mc) or "-"), len(m["releases"]) or "None here", LIC[m["licensing"]["class"]] + (" (other releases)" if m["licensing"].get("applies_to") == "other-releases" else ""))
        mcs = sorted({v for m in s.m.values() for r in m["releases"] for v in (r["minecraft"]["value"] or [])}, key=lambda v: [int(x) for x in v.split(".")]); cats = sorted({c for m in s.m.values() for c in m.get("categories", [])}); G = Counter(map(group, s.m))
        opt = lambda v: "".join('<option value="%s">%s</option>' % (E(x), E(x)) for x in v)
        fs = [(k, r, f) for k in full for r in s.m[k]["releases"] for f in r["files"]]
        s.page("index.html", "Legacy Mod Archive", '<h1>Minecraft mods from 1.2.5 to 1.7.10</h1><p class="lead">%d mods, add-ons and packs, kept as they were first released. Each page says who made it, how to install it and where every fact comes from.</p><form class="f" role="search" onsubmit="return false"><label>Search<input id="q" type="search" placeholder="Name, author, file name or SHA-256"></label><label>Kind<select id="k"><option value="">Any</option>%s</select></label><label>Category<select id="c"><option value="">Any</option>%s</select></label><label>Loader<select id="lo"><option value="">Any</option>%s</select></label><label>Minecraft<select id="mc"><option value="">Any</option>%s</select></label></form><p id="n" class="meta" aria-live="polite"></p><div class="tw"><table id="t"><thead><tr><th>Mod</th><th>Author</th><th>Minecraft</th><th>Releases</th><th>Terms</th></tr></thead><tbody>%s</tbody></table></div><p id="none" hidden>No mod matches. Try fewer words or clear a filter.</p><h2>Check a file you have</h2><p>Pick a file to see if this catalog knows it. The check runs in your browser and nothing is uploaded.</p><input type="file" id="file" aria-label="File to check"><p id="fr" aria-live="polite"></p><script src="search.js"></script>' % (len(full), opt([g for g, _ in G.most_common()]), opt(cats), opt(["Forge", "ModLoader", "LiteLoader", "Fabric", "Other"]), opt(mcs), rows), "index.html")
        for k in s.m: s.mod(k)
        works = {}; [works.setdefault(x["person"], []).append((k, x)) for k in order for x in s.m[k]["people"]]
        ps = sorted(s.p, key=lambda i: s.p[i]["name"].lower()); b = '<h1>Authors</h1><p class="lead">%d people and teams credited in the catalog.</p><ul class="cols">%s</ul>' % (len(ps), "".join('<li><a href="people/%s.html">%s</a> <span class="meta">%d</span></li>' % (i, E(s.p[i]["name"]), len({k for k, _ in works.get(i, [])})) for i in ps))
        s.page("people.html", "Authors | Legacy Mod Archive", b, "people.html")
        for i in ps:
            p = s.p[i]; b = '<p class="crumb"><a href="../people.html">Authors</a></p><h1>%s</h1>%s<h2>In this archive</h2><ul>%s</ul><p class="own">Is this you? See <a href="../policy.html#holders">corrections, credit and removal</a>.</p>' % (E(p["name"]), '<p class="meta">Also seen as %s</p>' % E(", ".join(p["aliases"])) if p.get("aliases") else "", "".join('<li><a href="../mods/%s.html">%s</a>, %s %s</li>' % (k, E(s.nm(k)), E(x["role"]), s.tag(x["claim"]["confidence"])) for k, x in works.get(i, [])))
            s.page("people/%s.html" % i, "%s | Legacy Mod Archive" % p["name"], b)
        T = {"block-id-vanilla": "Default block IDs already used by Minecraft", "class-replacement": "Same Minecraft class included", "block-id": "Shared block IDs", "item-id": "Shared item IDs", "entity-id": "Shared entity IDs", "vanilla-block-replaced": "Minecraft blocks replaced by a mod", "on-top-of-forge": "Installed over Forge's own classes"}
        lk = lambda x: '<a href="mods/%s.html">%s %s</a>' % (x.split()[0], E(s.nm(x.split()[0])), E(x.split(" ", 1)[1]))
        b = '<h1>Compatibility</h1><p class="lead">Up to Minecraft 1.6, mods used fixed numbers for blocks and items, and some replaced parts of the game itself. Minecraft 1.7 hands out the numbers itself.</p><p>The lists below come from reading the files, not from running them. Most ID clashes can be fixed in a mod\'s config file. A pair that is not listed is not proven to work together.</p>'
        doc = [(k, r, c) for k in order for r in s.m[k]["releases"] for c in r.get("conflicts", [])]
        b += "<h2>Reported by authors at the time</h2><ul>%s</ul><h2>Confirmed by running the mods</h2><p>None yet. No mod has been run for this archive.</p>" % "".join("<li>%s and %s: %s</li>" % (lk(k + " " + r["id"]), E(c["with"]), E(c["claim"]["value"])) for k, r, c in doc)
        for t in T:
            g = [c for c in s.conf if c["type"] == t]
            if g: b += "<h2>%s</h2><details%s><summary>%d %s</summary><ul>%s</ul></details>" % (T[t], " open" if len(g) < 12 else "", len(g), "entry" if len(g) == 1 else "entries", "".join("<li>%s: %s</li>" % (" and ".join(map(lk, c["releases"])), E(c["text"])) for c in g[:300]) + ('<li>And %d more in <a href="compatibility.json">compatibility.json</a>.</li>' % (len(g) - 300) if len(g) > 300 else ""))
        s.page("conflicts.html", "Compatibility | Legacy Mod Archive", b, "conflicts.html")
        li = lambda ks: "<ul>%s</ul>" % "".join('<li><a href="mods/%s.html">%s</a>: %s</li>' % (k, E(s.nm(k)), E(t)) for k, t in ks)
        un = [(k, s.m[k]["summary"]) for k in order if s.m[k]["kind"] == "unidentified" or (s.r[k]["status"] == "needs-review")]
        na = [(k, "no author found") for k in order if k in full and not s.m[k]["people"] and k not in dict(un)]
        inc = [(k, "%s: %s" % (s.val(r["version"]["value"] or "no version"), g)) for k in order for r in s.m[k]["releases"] for g in r["research"]["gaps"] if any(w in g.lower() for w in ("package", "folder", "templates", "sound", "outer"))]
        b = '<h1>Missing and unidentified</h1><p class="lead">Can you help with any of these? An old download folder, an archived page or a memory of a forum name can settle an entry.</p><h2>Files nobody has identified fully</h2>%s<h2>Mods with no known author</h2>%s<h2>Downloads that look incomplete</h2>%s<h2>Releases missing from the collection</h2><p>Missing here does not mean lost: some are held by other archives.</p>' % (li(un), li(na), li(inc))
        b += "".join('<h3><a href="mods/%s.html">%s</a></h3><ul>%s</ul>' % (k, E(s.nm(k)), "".join("<li>%s</li>" % E(w) for w in s.m[k]["wanted"])) for k in order if s.m[k].get("wanted"))
        s.page("wanted.html", "Missing | Legacy Mod Archive", b, "wanted.html")
        nd = [(k, v) for k in order for v in s.r[k]["sources"].values() if v["capture"] == "original-file"]; nw = sum(map(len, s.cap.values()))
        b = '<h1>Documents</h1><p class="lead">%d readme, licence and information files found inside the downloads, and %d saved web pages.</p><p>The archive records where each document came from and its hash. Copies are kept privately for research; a document is only republished when its owner allows it.</p>' % (len(nd), nw)
        by = {}; [by.setdefault(k, []).append(v) for k, v in nd]
        b += "".join('<h3><a href="mods/%s.html">%s</a></h3><ul>%s</ul>' % (k, E(s.nm(k)), "".join('<li>%s <span class="meta">SHA-256 %s</span></li>' % (E(v["title"]), v["sha256"][:16]) for v in by.get(k, [])) + "".join('<li><a href="%s">%s</a> <span class="meta">%s</span></li>' % (E(c.get("wayback_url") or c["url"]), E(c.get("title") or c["url"]), "Wayback snapshot" if c["source"] == "wayback" else "web page") for c in s.cap.get(k, []))) for k in order if k in by or k in s.cap)
        s.page("documents.html", "Documents | Legacy Mod Archive", b, "documents.html")
        s.page("install.html", "Installing | Legacy Mod Archive", INSTALL, "install.html")
        ex = sum(any(c["result"] == "exact-match" for c in f["comparison"]) for _, _, f in fs); nf = sum(all(c["result"] == "not-found" for c in f["comparison"]) and bool(f["comparison"]) for _, _, f in fs)
        cc = Counter(c["confidence"] for k in full for _, c in claims(s.m[k])); lc = Counter(s.m[k]["licensing"]["class"] for k in full); tot = sum(cc.values()); rs = Counter(s.r[k]["status"] for k in full)
        bar = lambda d, names: '<dl class="bars">%s</dl>' % "".join('<div><dt>%s</dt><dd><span class="bar" style="width:%d%%"></span> %d</dd></div>' % (E(names.get(k, k)), max(1, round(70 * v / max(d.values()))), v) for k, v in d.most_common())
        s.page("stats.html", "Statistics | Legacy Mod Archive", '<h1>Statistics</h1><p class="lead">%d records, %d releases and %d distinct files, %.0f MB in total.</p><p>%d files match a copy held by another archive or the official source. %d were not found in any archive that was checked. Other archives may still hold them.</p><h2>What is here</h2>%s<h2>Research progress</h2>%s<h2>VirusTotal check</h2>%s<p>Nothing found means that no engine flagged the file, not that it is proven safe.</p><h2>How sure each recorded fact is</h2>%s<p>%s facts in total. Unknown means nobody has established it yet, not that it cannot be found.</p><h2>Terms by record</h2>%s' % (len(full), sum(len(s.m[k]["releases"]) for k in full), len(fs), sum(s.by[f["sha256"]]["size"] for _, _, f in fs) / 1e6, ex, nf, bar(Counter(group(k) for k in full), {}), bar(rs, STATUS), bar(Counter(virustotal.verdict(s.vt.get(f["sha256"]), s.dec.get(f["sha256"])) for _, _, f in fs), virustotal.WORD), bar(cc, CONF), format(tot, ","), bar(lc, LIC)), "stats.html")
        s.page("policy.html", "Policy | Legacy Mod Archive", POLICY, "policy.html")
        s.page("404.html", "Page not found | Legacy Mod Archive", '<h1>Page not found</h1><p>The address may have changed. Try the <a href="index.html">list of mods</a>.</p>')
        open(os.path.join(s.out, "style.css"), "w", encoding="utf-8").write(CSS); open(os.path.join(s.out, "search.js"), "w", encoding="utf-8").write(JS); open(os.path.join(s.out, ".nojekyll"), "w").close()
        J = lambda n, d: json.dump(d, open(os.path.join(s.out, n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        J("catalog.json", report.export(s.m, s.p)); J("manifest.json", report.manifest(s.m, s.inv)); J("compatibility.json", report.compatibility(s.m, s.inv))
        return s.n

def build(mods, res, ppl, inv, out, root=None):
    if os.path.isdir(out):   # clear pages of an earlier build, and only those
        if os.listdir(out) and not os.path.exists(os.path.join(out, "catalog.json")): raise SystemExit("%s holds other files. Choose an empty folder." % out)
        for d in ("mods", "people"): shutil.rmtree(os.path.join(out, d), ignore_errors=True)
    os.makedirs(out, exist_ok=True); return Site(mods, res, ppl, inv, out, root).build()

INSTALL = """<h1>Installing old mods</h1><p class="lead">Mods for Minecraft 1.2.5 went into one of two places. From 1.6 on, almost everything goes in the mods folder. Each release page says which.</p>
<h2>Before you start</h2><ul><li>Use a launcher that keeps separate game folders, such as Prism Launcher, and make one just for this.</li><li>Back up any world you care about.</li><li>Use Java 8. Newer versions often stop these mods from starting.</li></ul>
<h2>Files for minecraft.jar</h2><p>These replace parts of the game. In Prism Launcher, open the instance, choose Version and add them as jar mods, which leaves the original game file untouched.</p><ol><li>Add the loader first: Minecraft Forge, or ModLoader for the few mods that need the original. Do not add both, because Forge for 1.2.5 already includes a replacement for ModLoader.</li><li>Add libraries next, such as Player API, GuiAPI and CodeChickenCore.</li><li>Add the other jar mods last. When two contain the same class, the later one wins.</li></ol><p>When editing minecraft.jar by hand, also remove its META-INF folder, or the game will not start.</p>
<h2>Files for the coremods folder</h2><p>Forge for Minecraft 1.3 to 1.5 has a separate coremods folder for mods that change the game while it loads. From 1.6 on these go in the mods folder too.</p><h2>Files for the mods folder</h2><p>Put the ZIP or JAR file into the mods folder without unpacking it, unless the release page says otherwise.</p>
<h2>When the game does not start</h2><ul><li>An "ID conflict" message means two mods want the same number. Change one of them in its file in the config folder, or use ID Resolver.</li><li>Check that every item under Requires is installed, in a version from the same period.</li><li>Take out half of the mods and try again to find the one that causes the crash.</li></ul><p>This is general guidance from the period. No combination of mods has been run for this archive.</p>
<h2>Check a download</h2><p>Every file has a SHA-256 value on its page. The checker on the <a href="index.html">front page</a> compares a file on your computer with the catalog without uploading it.</p>"""

POLICY = """<h1>Policy</h1><p class="lead">This is an independent, noncommercial archive that preserves the history of Minecraft modding.</p>
<h2>Ownership</h2><p>The archive claims no ownership, authorship or copyright over any third-party mod, artwork or documentation. All rights stay with their holders. Keeping a file here is not legal permission to redistribute it, and the archive's own licenses (MIT for the tools and website code, CC0 for the catalog data) never cover a mod.</p>
<h2>What is kept</h2><p>Historical files are included whether their original terms are permissive, restrictive, unknown or undocumented. The original terms are researched and shown on every page. File names, credits and contents are left exactly as they were.</p>
<h2 id="holders">Corrections, credit and removal</h2><p>You can ask for a correction, claim authorship or request removal. Legitimate removal requests are honored.</p><ol><li>Say which mod or file you mean and how you are connected to it.</li><li>The file's download is paused while the request is reviewed.</li><li>If the request is legitimate, the file is removed here and from mirrors the archive controls. The page stays as a historical record unless you object to that too.</li></ol><p>To send a request, <a href="https://github.com/KuroNeko87/Mod-Repository/issues/new">open an issue on GitHub</a>. Issues are public, so leave out private details such as your address or phone number.</p>
<h2>How facts are labeled</h2><dl><div><dt>Confirmed</dt><dd>A source that directly states it: the file's own contents, the author, or two independent sources.</dd></div><div><dt>Probable</dt><dd>Good evidence that stops short of a direct statement.</dd></div><div><dt>Sources conflict</dt><dd>Credible sources disagree, and each version is shown.</dd></div><div><dt>Unknown</dt><dd>Not established yet.</dd></div></dl><p>A file name or stored date shows what is in the collection. It never confirms a version or release date by itself.</p>
<h2>Safety</h2><p>Files are inspected without being run. Each one is also looked up on <a href="https://www.virustotal.com/">VirusTotal</a>, which compares it with dozens of antivirus engines. Files it does not know may be uploaded there, where its users can see them. A file is only offered for download when no engine flags it, or when a person has looked at the detections and given a reason for approving it. No check can promise that an old file is safe, so keep backups and use a separate game folder.</p>"""

CSS = """:root{--bg:#f3f1ea;--panel:#fffefa;--ink:#24261f;--mut:#5d6156;--line:#cfccbf;--head:#33472c;--acc:#2f6a1f;--ok:#2b6620;--prob:#6b5200;--bad:#9a3412;--unk:#55595f}
@media(prefers-color-scheme:dark){:root{--bg:#1b1d18;--panel:#252821;--ink:#e7e6dd;--mut:#a9ad9f;--line:#41453a;--head:#263620;--acc:#9ccf84;--ok:#9ccf84;--prob:#e2c363;--bad:#f0a27e;--unk:#b3b7bd}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Verdana,"DejaVu Sans",Geneva,sans-serif;font-size:15px}.w{max-width:62rem;margin:0 auto;padding:0 1rem}
header{background:var(--head);border-bottom:4px solid #7a5b3a}header .w{display:flex;flex-wrap:wrap;gap:.25rem 1.5rem;align-items:center;padding-top:.6rem;padding-bottom:.6rem}.brand{font:700 1.15rem "Courier New",monospace;color:#fff;text-decoration:none}nav{display:flex;flex-wrap:wrap;gap:0 .25rem}nav a{color:#e9efe3;text-decoration:none;padding:.4rem .6rem}nav a:hover,nav a[aria-current]{background:#0003;color:#fff;text-decoration:underline}
a{color:var(--acc)}:focus-visible{outline:3px solid #d08a1c;outline-offset:2px}.skip{position:absolute;left:-99rem}.skip:focus{left:0;background:#fff;color:#000;padding:.5rem;z-index:2}
h1{font-size:1.7rem;line-height:1.25;margin:1.4rem 0 .5rem}h2{font-size:1.2rem;margin:2rem 0 .6rem;border-bottom:1px solid var(--line);padding-bottom:.25rem}h3{font-size:1.1rem;margin:0 0 .5rem}h4{font-size:.95rem;margin:1.2rem 0 .3rem}p,li,dd{max-width:44rem;overflow-wrap:anywhere}.lead{font-size:1.05rem}.meta,.note,.crumb{color:var(--mut);font-size:.87rem}.note{margin:.2rem 0}.crumb{margin:1rem 0 -1rem}
.f{display:grid;grid-template-columns:2fr 1fr 1fr 1fr 1fr;gap:.75rem;margin:1.25rem 0 .5rem}.f label{font-size:.85rem;color:var(--mut)}input[type=search],select{display:block;width:100%;font:inherit;padding:.5rem;border:1px solid var(--mut);background:var(--panel);color:var(--ink);border-radius:2px;margin-top:.2rem;min-height:2.6rem}
.tw{overflow-x:auto}table{border-collapse:collapse;width:100%;background:var(--panel);border:1px solid var(--line)}th{background:var(--head);color:#fff;text-align:left;font-size:.85rem}th,td{padding:.55rem .7rem;vertical-align:top;border-bottom:1px solid var(--line)}td p{margin:.15rem 0 0;font-size:.85rem;color:var(--mut)}td:first-child{min-width:15rem}
dl{margin:.5rem 0}dl>div{display:grid;grid-template-columns:11rem 1fr;gap:.25rem 1rem;padding:.4rem 0;border-top:1px solid var(--line)}dt{color:var(--mut)}dd{margin:0}.req+.req{margin-top:.35rem}
.rel{background:var(--panel);border:1px solid var(--line);border-top:4px solid var(--head);padding:1rem;margin:1rem 0}.st{font-size:.8rem;font-weight:400;color:var(--mut);margin-left:.5rem}.file{border:1px solid var(--line);padding:.7rem;margin:.6rem 0}.file p{margin:.1rem 0}.file ul{margin:.4rem 0;padding-left:1.2rem}code{font:.82rem "Courier New",monospace}.hash span{font-size:.8rem;color:var(--mut)}.vt{border-left:4px solid var(--unk);padding:.15rem 0 .15rem .6rem;margin:.5rem 0!important}.vt span:first-child{font-size:.8rem;color:var(--mut)}.vt-clear{border-color:var(--ok)}.vt-review{border-color:var(--prob)}.vt-held{border-color:var(--bad)}button{font:inherit;font-size:.85rem;padding:.4rem .8rem;border:1px solid var(--line);background:transparent;color:var(--mut)}
.c{font-size:.75rem;border:1px solid;border-radius:2px;padding:.05rem .35rem;white-space:nowrap}.c-confirmed{color:var(--ok)}.c-probable{color:var(--prob)}.c-conflicting{color:var(--bad)}.c-unknown{color:var(--unk)}.cite{font-size:.75rem}.alt{margin:.2rem 0;padding-left:1.2rem}.alt span{color:var(--mut)}.stub{border:1px dashed var(--mut);padding:.6rem .8rem}.src{list-style:none;padding:0}.src li{padding:.4rem 0;border-top:1px solid var(--line)}.src li:target{background:#d08a1c33}.bar{display:inline-block;height:.8rem;background:var(--acc);vertical-align:middle;margin-right:.4rem}
.cols{columns:3 13rem;list-style:none;padding:0}.cols li{padding:.2rem 0;break-inside:avoid}.btn{display:inline-block;background:var(--head);color:#fff;text-decoration:none;padding:.45rem .9rem;border-radius:2px}summary{cursor:pointer;padding:.4rem 0;color:var(--acc)}.own{border-top:1px solid var(--line);margin-top:2rem;padding-top:1rem}
footer{border-top:1px solid var(--line);margin-top:3rem;color:var(--mut);font-size:.85rem}
@media(max-width:40rem){.f{grid-template-columns:1fr 1fr}.f label:first-child{grid-column:1/-1}dl>div{grid-template-columns:1fr}#t thead{display:none}#t,#t tbody,#t tr,#t td{display:block}#t tr{border-bottom:2px solid var(--line);padding:.5rem 0}#t td{border:0;padding:.1rem .7rem}#t td:nth-child(2):before{content:"By "}#t td:nth-child(3):before{content:"Minecraft "}#t td:nth-child(4):before{content:"Releases: "}}
"""

JS = """(function(){var $=function(i){return document.getElementById(i)},rows=[].slice.call(document.querySelectorAll('#t tbody tr'));
function has(r,k,v){return !v||r.getAttribute(k).split('|').indexOf(v)>-1}
function go(){var w=$('q').value.toLowerCase().split(/\\s+/).filter(Boolean),n=0;rows.forEach(function(r){var t=r.getAttribute('data-t');var ok=w.every(function(x){return t.indexOf(x)>-1})&&has(r,'data-mc',$('mc').value)&&has(r,'data-lo',$('lo').value)&&has(r,'data-k',$('k').value)&&has(r,'data-c',$('c').value);r.hidden=!ok;r.style.display=ok?'':'none';if(ok)n++});$('n').textContent=n+(n===1?' entry':' entries');$('none').hidden=n>0}
['q','mc','lo','k','c'].forEach(function(i){$(i).addEventListener('input',go)});go();
$('file').addEventListener('change',function(){var f=this.files[0];if(!f)return;if(!(window.crypto&&crypto.subtle)){$('fr').textContent='This browser cannot check files on this page.';return}f.arrayBuffer().then(function(b){return crypto.subtle.digest('SHA-256',b)}).then(function(d){var h=[].map.call(new Uint8Array(d),function(x){return ('0'+x.toString(16)).slice(-2)}).join('');var r=rows.filter(function(r){return r.getAttribute('data-t').indexOf(h)>-1})[0];$('fr').textContent='';if(r){var a=r.querySelector('a').cloneNode(true);$('fr').append('Exact match: ',a)}else $('fr').textContent='Not in this catalog yet. SHA-256: '+h})})})();"""
