"""Tests use small made-up archives and hand-built classes, never real mods."""
import hashlib, http.server, io, json, os, socket, struct, sys, tempfile, threading, time, unittest, zipfile
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modarchive import __main__ as cli, capture, compat, hosting, report, scan, site, validate
from modarchive.classfile import ClassFile, ClassError
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))

class K:
    """Tiny class-file writer for tests."""
    def __init__(s, name, sup): s.cp, s.ix = [], {}; s.this, s.sup = s.cls(name), s.cls(sup); s.m, s.f = [], []
    def add(s, k, b, w=1):
        if k not in s.ix: s.ix[k] = len(s.cp) + 1; s.cp.append(b)
        return s.ix[k]
    def utf(s, t): e = t.encode(); return s.add(("u", t), b"\1" + struct.pack(">H", len(e)) + e)
    def cls(s, n): return s.add(("c", n), b"\7" + struct.pack(">H", s.utf(n)))
    def string(s, t): return s.add(("s", t), b"\x08" + struct.pack(">H", s.utf(t)))
    def ref(s, tag, o, n, d): nt = s.add(("n", n, d), b"\x0c" + struct.pack(">HH", s.utf(n), s.utf(d))); return s.add((tag, o, n, d), bytes([tag]) + struct.pack(">HH", s.cls(o), nt))
    def method(s, n, d, code): s.m.append((s.utf(n), s.utf(d), code))
    def out(s):
        c = s.utf("Code"); ms = b""
        for n, d, k in s.m: a = struct.pack(">HHI", 9, 9, len(k)) + k + b"\0\0\0\0"; ms += struct.pack(">HHHHHI", 9, n, d, 1, c, len(a)) + a
        return b"\xca\xfe\xba\xbe" + struct.pack(">HHH", 0, 50, len(s.cp) + 1) + b"".join(s.cp) + struct.pack(">HHHHH", 1, s.this, s.sup, 0, 0) + struct.pack(">H", len(s.m)) + ms + b"\0\0"

def mod_class(block=200, item=5000):
    k = K("mod_Test", "BaseMod")
    ck = bytearray(b"\x11" + struct.pack(">h", block) + b"\xb3" + struct.pack(">H", k.ref(9, "mod_Test", "blockThingID", "I")) + b"\xb1"); k.method("<clinit>", "()V", bytes(ck))
    init = lambda c: k.ref(10, c, "<init>", "(I)V")
    code = b"\xbb" + struct.pack(">H", k.cls("BlockThing")) + b"\x59\xb2" + struct.pack(">H", k.ref(9, "mod_Test", "blockThingID", "I")) + b"\xb7" + struct.pack(">H", init("BlockThing")) + b"\x57"
    code += b"\xbb" + struct.pack(">H", k.cls("ItemThing")) + b"\x59\x11" + struct.pack(">h", item) + b"\xb7" + struct.pack(">H", init("ItemThing")) + b"\x57\xb1"
    k.method("load", "()V", code); k.method("getVersion", "()Ljava/lang/String;", b"\x12" + bytes([k.string("9.9")]) + b"\xb0"); return k.out()

def make_zip(files, comp=zipfile.ZIP_DEFLATED):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w", comp) as z:
        for n, d in files.items(): z.writestr(n, d)
    return b.getvalue()
def std(block=200, extra=None): return make_zip({"mod_Test.class": mod_class(block), "BlockThing.class": K("BlockThing", "pb").out(), "ItemThing.class": K("ItemThing", "yr").out(), "readme.txt": b"hello", **(extra or {})})

class Scan(unittest.TestCase):
    def test_ids_version_loader(s):
        r = scan.scan_bytes(std(), "a.zip"); s.assertEqual(r["errors"], [])
        s.assertEqual([(i["kind"], i["value"], i.get("raw")) for i in r["ids"]], [("block", 200, None), ("item", 5256, 5000)])
        s.assertEqual(r["mod_classes"][0]["version_strings"], ["9.9"]); s.assertEqual(r["api_references"], ["modloader-api"]); s.assertEqual(r["documents"][0]["path"], "readme.txt")
    def test_repack_is_not_exact_duplicate(s):
        f = {"a.txt": b"x" * 500, "b.txt": b"y"}; a, b = scan.scan_bytes(make_zip(f), "a"), scan.scan_bytes(make_zip(f, zipfile.ZIP_STORED), "b")
        s.assertNotEqual(a["sha256"], b["sha256"]); s.assertEqual(a["contents_sha256"], b["contents_sha256"])
        a["path"], b["path"] = "a", "b"; ex, re = report.duplicates([a, b, dict(a, path="c")]); s.assertEqual([len(v) for v in ex.values()], [2]); s.assertEqual(len(re), 1)
    def test_nested_program_and_unsafe_path(s):
        r = scan.scan_bytes(make_zip({"in.zip": std(), "x.exe": b"MZ1", "../up.txt": b"1"}), "o"); s.assertEqual(r["nested"][0]["classes"], 3); s.assertEqual(len(r["flags"]), 2)
    def test_corrupt_class_is_reported(s): s.assertEqual(len(scan.scan_bytes(make_zip({"a.class": b"\xca\xfe\xba\xbe\0"}), "o")["errors"]), 1); s.assertRaises(ClassError, ClassFile, b"nope")
    def test_size_limit(s):
        old = scan.MAX_ENTRY; scan.MAX_ENTRY = 10
        try: s.assertRaises(ValueError, scan.scan_bytes, make_zip({"a": b"0" * 50}), "o")
        finally: scan.MAX_ENTRY = old
    def test_type_from_contents(s): s.assertEqual(scan.scan_bytes(b"MZ..", "innocent.zip")["format"], "windows-program")
    def test_config_ids(s): s.assertEqual([(i["kind"], i["value"], i["label"]) for i in scan.config_ids("blocks {\n base {\n a.id=5 # x\n }\n}\nitems {\n b.id=9\n}", "c")], [("block", 5, "base.a"), ("item", 9, "b")])
    def test_tree_is_unchanged(s):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "m.zip"); open(p, "wb").write(std()); b = (os.stat(p).st_mtime_ns, os.listdir(d)); scan.scan_tree(d); s.assertEqual(b, (os.stat(p).st_mtime_ns, os.listdir(d)))

class Compat(unittest.TestCase):
    def test_conflicts(s):
        a, b = scan.scan_bytes(std(200, {"xt.class": K("xt", "x").out()}), "a"), scan.scan_bytes(std(200, {"xt.class": K("xt", "x").out()}), "b")
        s.assertEqual({f["type"] for f in compat.findings({"a 1": [a], "b 1": [b]})}, {"block-id", "item-id", "class-replacement"}); s.assertTrue(all(f["basis"] == "static-potential" for f in compat.findings({"a 1": [a], "b 1": [b]})))
        s.assertEqual(compat.findings({"a 1": [a], "a 2": [b]}, {frozenset(("a 1", "a 2"))}), [])
    def test_vanilla(s): s.assertEqual(compat.findings({"a 1": [scan.scan_bytes(std(97), "a")]})[0]["type"], "block-id-vanilla")
    def test_deliberate_replacement(s): r = dict(ids=[dict(kind="block", value=60, method="constructor-literal", where="BlockNewFarmland")]); s.assertEqual([f["type"] for f in compat.findings({"a 1": [r]})], ["vanilla-block-replaced"])

class Rules(unittest.TestCase):
    SRC = {"F": dict(title="f", reliability="collection"), "P": dict(title="p", reliability="primary"), "C1": dict(title="c", reliability="curated", group="x"), "C2": dict(title="d", reliability="curated", group="x"), "C3": dict(title="e", reliability="contemporary", group="y")}
    def ck(s, conf, d=(), i=(), v="x", **k): return validate.check_claim(dict(value=v, confidence=conf, direct=list(d), indirect=list(i), **k), s.SRC)
    def test_confirmed(s): s.assertFalse(s.ck("confirmed", ["P"])); s.assertFalse(s.ck("confirmed", ["C1", "C3"])); s.assertTrue(s.ck("confirmed", ["C1", "C2"])); s.assertTrue(s.ck("confirmed", [], ["P"]))
    def test_collection_never_direct(s): s.assertTrue(s.ck("probable", ["F"])); s.assertFalse(s.ck("probable", [], ["F"]))
    def test_other(s): s.assertTrue(s.ck("probable")); s.assertTrue(s.ck("conflicting", ["P"])); s.assertTrue(s.ck("unknown", v="x")); s.assertFalse(s.ck("unknown", v=None)); s.assertTrue(s.ck("confirmed", ["NOPE"]))
    def test_confirmed_facts_must_be_in_the_cited_document(s):
        with tempfile.TemporaryDirectory() as d:
            open(os.path.join(d, "r.txt"), "w").write("Version 1.4 by Someone"); src = {"D1": dict(capture="original-file", path="r.txt")}; c = lambda v: dict(value=v, confidence="confirmed", direct=["D1"])
            s.assertEqual(validate.cited_text(d, dict(people=[dict(claim=c("Someone"))], releases=[dict(version=c("render 1.4"))]), src), []); s.assertEqual(len(validate.cited_text(d, dict(people=[dict(claim=c("Nobody"))], releases=[dict(version=c("2.0"))]), src)), 2)
    def test_catalog(s): s.assertEqual(validate.validate(ROOT, json.load(open(os.path.join(ROOT, "inventory", "collection.json"), encoding="utf-8"))), [])

class Nested(unittest.TestCase):
    def test_packed_client_counts_but_server_does_not(s):
        r = scan.scan_bytes(make_zip({"Client.zip": std(200), "Server_1.zip": std(201)}), "o"); e = scan.effective(r)
        s.assertEqual([i["value"] for i in e["ids"] if i["kind"] == "block"], [200]); s.assertEqual(compat.groups({"x 1": [r]})["x 1"]["ids"]["block"].keys(), {200})
    def test_forge_on_top(s):
        a = scan.scan_bytes(std(150, {"xt.class": K("xt", "x").out()}), "a"); b = scan.scan_bytes(make_zip({"xt.class": K("xt", "x").out()}), "b")
        s.assertEqual([f["type"] for f in compat.findings({"minecraft-forge 1": [b], "z 1": [a]})], ["on-top-of-forge"])
    def test_times_from_a_copy_are_not_trusted(s): r = scan.apply_times([dict(path="a", modified="x"), dict(path="b", modified="x")], {"a": "2017-07-16"}); s.assertEqual([i["modified"] for i in r], ["2017-07-16", None])

PNG = b"\x89PNG\r\n\x1a\nfake"
class Web(http.server.BaseHTTPRequestHandler):
    """A small site and a small Wayback Machine on one port."""
    hits = {}
    def log_message(q, *a): pass
    def send(q, data, ctype="text/html", code=200, **h):
        q.send_response(code); q.send_header("Content-Type", ctype); [q.send_header(k.replace("_", "-"), v) for k, v in h.items()]; q.end_headers(); q.wfile.write(data)
    def do_GET(q):
        p = q.path[3:] if q.path.startswith("/wb/") else q.path; n = q.hits[p] = q.hits.get(p, 0) + 1; me = "http://127.0.0.1:%d" % q.server.server_port
        if p == "/robots.txt": return q.send(b"User-agent: *\nDisallow: /private\n", "text/plain")
        if p == "/page": return q.send(('<html><head><title>My  Mod</title><link rel="stylesheet" href="/s.css"><script>evil()</script></head><body onload="x()"><h1>Hello</h1><p>Text &amp; more</p><img src="a.png" alt="shot"><img src="/gone.png"><a href="/other">next</a></body></html>').encode())
        if p == "/s.css": return q.send(b"body{background:url('bg.png')}", "text/css")
        if p in ("/a.png", "/bg.png"): return q.send(PNG + p.encode(), "image/png")
        if p == "/sjis": return q.send("<html><head><meta charset=Shift_JIS><title>\u30e1\u30a4\u30c9</title></head><body>\u8aac\u660e</body></html>".encode("cp932"), "text/html")
        if p == "/busy": return q.send(b"wait", code=429, Retry_After="0") if n < 3 else q.send(b"<html>ok</html>")
        if p == "/check": return q.send(b"<html><title>Just a moment...</title></html>")
        if p == "/no": return q.send(b"", code=403)
        if p == "/tometa": q.send_response(302); q.send_header("Location", "http://169.254.169.254/x"); q.end_headers(); return
        if p.startswith("/cdx/search/cdx"):
            if "nothing" in p: return q.send(b"[]", "application/json")
            return q.send(json.dumps([["timestamp", "original", "digest"], ["20190101000000", me + "/page", "B"], ["20120715000000", me + "/page", "A"]]).encode(), "application/json")
        if p.startswith("/web/20120715000000id_/"): return q.send(b'<html><head><title>Old</title></head><body><img src="/a.png">2012 text</body></html>')
        if p.startswith("/web/20120715000000im_/"): return q.send(PNG + b"old", "image/png")
        q.send(b"", code=404)

class Capture(unittest.TestCase):
    def setUp(s):
        Web.hits = {}; s.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Web); threading.Thread(target=s.srv.serve_forever, daemon=True).start(); s.u = "http://127.0.0.1:%d" % s.srv.server_port
        s.t = tempfile.TemporaryDirectory(); s.f = capture.Fetcher(delay=0, allow_private=True, wayback=s.u + "/wb", log=lambda *a: None)
    def tearDown(s): s.srv.shutdown(); s.srv.server_close(); s.t.cleanup()
    def rd(s, r, n): return open(os.path.join(s.t.name, r["folder"], n), "rb").read()
    def test_page_with_pictures_and_offline_copy(s):
        r = capture.save(s.f, s.u + "/page", "test-mod", s.t.name)
        s.assertEqual(hashlib.sha256(s.rd(r, "original.html")).hexdigest(), r["sha256"]); s.assertIn(b"<script>evil()", s.rd(r, "original.html"))
        s.assertEqual((r["title"], r["assets_saved"], r["assets_failed"], r["rights"]), ("My Mod", 3, 1, "private-research"))
        o = s.rd(r, "offline.html").decode(); s.assertNotIn("evil", o); s.assertNotIn("onload", o); s.assertIn('src="files/', o); s.assertIn(s.u + "/other", o)
        css = [a["file"] for a in r["assets"] if a.get("file", "").endswith(".css")][0]; s.assertIn(b"url('bg.png')", s.rd(r, css)); s.assertRegex(s.rd(r, css[:-4] + ".local.css").decode(), r"url\([0-9a-f]{20}\.png\)")
        t = s.rd(r, "text.txt").decode(); s.assertIn("Text & more", t); s.assertIn("[image: shot]", t); s.assertNotIn("evil", t); s.assertEqual(capture.verify(s.t.name), (4, []))
        r2 = capture.save(s.f, s.u + "/page", "test-mod", s.t.name); s.assertNotEqual(r["folder"], r2["folder"])   # never overwrites
        open(os.path.join(s.t.name, r["folder"], "original.html"), "ab").write(b"x"); s.assertEqual(len(capture.verify(s.t.name)[1]), 1)
    def test_wayback_picks_the_nearest_date(s):
        r = capture.run([dict(mod="m", url=s.u + "/page", target="20120801")], s.t.name, s.f, original=False, log=lambda *a: None); s.assertEqual(r, (1, 0, 0))
        i = json.loads(open(os.path.join(s.t.name, "research/private/web/index.jsonl")).read()); s.assertEqual((i["snapshot"], i["assets_saved"]), ("20120715000000", 1)); s.assertTrue(i["wayback_url"].endswith("/web/20120715000000/" + s.u + "/page"))
    def test_japanese_text(s): r = capture.save(s.f, s.u + "/sjis", "m", s.t.name); s.assertIn("\u8aac\u660e", s.rd(r, "text.txt").decode("utf-8")); s.assertIn("\u30e1\u30a4\u30c9", r["title"])
    def test_failures_are_logged_and_the_run_continues_and_resumes(s):
        q = [dict(mod="m", url=s.u + p) for p in ("/missing", "/no", "/check", "/private/x", "/busy", "/page")]; log = lambda *a: None
        s.assertEqual(capture.run(q, s.t.name, s.f, wayback=False, log=log), (2, 0, 4))
        why = [json.loads(l)["reason"] for l in open(os.path.join(s.t.name, "research/private/web/failures.jsonl"), encoding="utf-8")]; s.assertEqual(why, ["page missing", "refused by the site", "the site asked for a human check", "the site asks tools not to fetch this page"])
        s.assertEqual(Web.hits["/busy"], 3); s.assertEqual(capture.run(q, s.t.name, s.f, wayback=False, log=log)[:2], (0, 2))
        s.assertEqual(capture.run([dict(mod="m", url=s.u + "/nothing")], s.t.name, s.f, original=False, log=log), (0, 0, 1))
    def test_broken_pages_do_not_stall(s):
        for t in ("<script>" * 40000, "<noscript a " * 40000, "<iframe><b" * 40000, " src=\"" * 60001, "<style>" + "url( " * 50000, "<style>" * 40000, "<meta " * 50000, " onx='" * 50000, "url(" + " " * 200000):
            n = time.monotonic(); capture.Page("<html>" + t); capture.offline("<html>" + t, {}, "http://x/"); capture.css_urls(t); s.assertLess(time.monotonic() - n, 5, t[:12])
        s.assertEqual(capture.drop("a<SCRIPT x>1</script >b<script>c", "script"), "abc")
    def test_dead_site_is_tried_only_briefly(s):
        with socket.socket() as k: k.bind(("127.0.0.1", 0)); u = "http://127.0.0.1:%d" % k.getsockname()[1]
        for i in range(2): s.assertRaises(capture.Failed, s.f.get, u + "/%d" % i, tries=1)
        with s.assertRaises(capture.Failed) as e: s.f.get(u + "/3")
        s.assertIn("earlier in this run", str(e.exception))
    def test_repeated_pictures_are_downloaded_once(s):
        for i in range(2): capture.save(s.f, s.u + "/page", "m", s.t.name)
        s.assertEqual((Web.hits["/a.png"], Web.hits["/gone.png"], Web.hits["/page"]), (1, 1, 2))
    def test_stops_asking_a_silent_wayback(s):
        with socket.socket() as k: k.bind(("127.0.0.1", 0)); s.f.wayback = "http://127.0.0.1:%d" % k.getsockname()[1]
        s.f.tries = 1; s.assertEqual(capture.run([dict(mod="m", url=s.u + "/%d" % i) for i in range(6)], s.t.name, s.f, original=False, log=lambda *a: None), (0, 3, 3))
    def test_unsafe_addresses(s):
        for u in ("file:///etc/passwd", "ftp://x/y"): s.assertRaises(capture.Failed, s.f.get, u)
        g = capture.Fetcher(delay=0, log=lambda *a: None); s.assertRaises(capture.Failed, g.get, s.u + "/page"); s.assertRaises(capture.Failed, g.get, "http://localhost/")
        real = s.f._check; s.f._check = lambda u: g._check(u) if "169.254" in u else real(u); s.assertRaises(capture.Failed, s.f.get, s.u + "/tometa")
    def test_queue_covers_every_ledger_address_once(s):
        m, r, _ = validate.load(ROOT); q = capture.queue(m, r); u = [i["url"] for i in q]; s.assertEqual(len(u), len(set(u))); s.assertGreater(len(u), 100); s.assertTrue(all(len(i["target"]) == 8 for i in q))

class Hosting(unittest.TestCase):
    def setUp(s):
        s.t = tempfile.TemporaryDirectory(); s.c = os.path.join(s.t.name, "col"); os.makedirs(os.path.join(s.c, "Jar Mods")); open(os.path.join(s.c, "A & b (1).zip"), "wb").write(std()); open(os.path.join(s.c, "Jar Mods", "z.jar"), "wb").write(std(201)); s.inv = scan.scan_tree(s.c)
        s.rows = [dict(upload_name=hosting.upload_name("mod", "V 1", r["sha256"], r["name"]), release_tag="files-mod", sha256=r["sha256"], collection_path=r["path"]) for r in s.inv]
    def tearDown(s): s.t.cleanup()
    def test_names(s): s.assertRegex(s.rows[0]["upload_name"], r"^[a-z0-9.\-]+$")
    def test_stage_then_mirror_check(s):
        o = os.path.join(s.t.name, "up"); before = scan.hash_tree(s.c); s.assertEqual(hosting.stage(s.c, o, s.rows), 2); s.assertEqual(hosting.stage(s.c, o, s.rows), 0); s.assertEqual(hosting.check(o, s.rows), ([], [], [])); s.assertEqual(before, scan.hash_tree(s.c))
        p = os.path.join(o, "files-mod", s.rows[0]["upload_name"]); open(p, "ab").write(b"x"); s.assertEqual(hosting.check(o, s.rows)[1], [s.rows[0]["upload_name"]]); s.assertRaises(SystemExit, hosting.stage, s.c, o, s.rows); os.remove(p); s.assertEqual(len(hosting.check(o, s.rows)[0]), 1)
    def test_backup(s):
        d = os.path.join(s.t.name, "bak"); s.assertEqual(hosting.backup(s.c, d, s.inv), (2, 2, [])); s.assertEqual(hosting.backup(s.c, d, s.inv), (0, 2, [])); s.assertRaises(SystemExit, hosting.backup, s.c, os.path.join(s.c, "x"), s.inv)
    def test_plan_for_the_real_catalog(s):
        m, _, _ = validate.load(ROOT); inv = json.load(open(os.path.join(ROOT, "inventory", "collection.json"), encoding="utf-8")); left = set(json.load(open(os.path.join(ROOT, "inventory", "not-cataloged.json"), encoding="utf-8"))); rows = hosting.plan(ROOT, m, inv)
        s.assertEqual({r["sha256"] for r in rows}, {r["sha256"] for r in inv if r["name"] != "Mods.txt" and r["path"] not in left}); s.assertEqual(len({r["upload_name"] for r in rows}), len(rows)); s.assertTrue(all(len(r["upload_name"]) < 120 for r in rows)); s.assertEqual(hosting.links(ROOT, rows), {})

class Command(unittest.TestCase):
    def test_scan_refuses_to_write_into_the_collection(s):
        with tempfile.TemporaryDirectory() as d: open(os.path.join(d, "a.zip"), "wb").write(std()); s.assertRaises(SystemExit, cli.main, ["scan", d, "--out", os.path.join(d, "x.json")]); s.assertEqual(os.listdir(d), ["a.zip"])
    def test_site_links_downloads_only_when_live(s):
        m, r, p = validate.load(ROOT); inv = json.load(open(os.path.join(ROOT, "inventory", "collection.json"), encoding="utf-8"))
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "hosting")); c = os.path.join(d, "hosting", "config.json"); one = {"mffs": m["mffs"]}
            keep = {k: m[k] for k in m}; h = next(f["sha256"] for x in m["mffs"]["releases"] for f in x["files"])
            for live in (False, True):
                json.dump(dict(live=live, repository="o/r", mirrors=["https://mirror.example/x"]), open(c, "w")); site.build(keep, r, p, inv, os.path.join(d, "s"), d); t = open(os.path.join(d, "s", "mods", "mffs.html"), encoding="utf-8").read()
                s.assertEqual("https://github.com/o/r/releases/download/files-mffs/" in t, live); s.assertEqual("mirror.example" in t, live)
            open(os.path.join(d, "mine.txt"), "w").close(); s.assertRaises(SystemExit, site.build, one, r, p, inv, d, d)

if __name__ == "__main__": unittest.main()
