"""Save web pages and their Wayback Machine snapshots for private research.

Each capture gets its own folder with the exact original page, its images and styles, an offline copy, the readable text
and a JSON record (addresses, dates, hashes, failures). Nothing is ever overwritten, finished pages are skipped on the
next run, and a failure is written to the log before the run moves on. Uses only the Python standard library.
"""
import datetime, hashlib, html, http.client, ipaddress, json, os, re, socket, time, urllib.error, urllib.parse, urllib.request, urllib.robotparser
from html.parser import HTMLParser

AGENT = "Mozilla/5.0 (compatible; modarchive-research/1.0; private preservation research)"
WAYBACK = "https://web.archive.org"
TIMEOUT, MAX_READ, PAGE_TIME = 25, 90, 240   # seconds: no answer, one slow download, all pictures of one page
MAX_PAGE, MAX_ASSET, MAX_ASSETS, MAX_TOTAL = 32 << 20, 16 << 20, 250, 120 << 20
EXT = {"text/html": ".html", "application/xhtml+xml": ".html", "text/css": ".css", "image/png": ".png", "image/jpeg": ".jpg", "image/gif": ".gif", "image/webp": ".webp", "image/svg+xml": ".svg", "image/x-icon": ".ico", "image/vnd.microsoft.icon": ".ico", "text/plain": ".txt", "application/pdf": ".pdf"}
now = lambda: datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")

class Failed(Exception):
    def __init__(s, reason, detail=""): super().__init__(reason + (": " + detail if detail else "")); s.reason, s.detail = reason, detail

class Fetcher:
    """Downloads politely: one request at a time, a pause per site, and longer pauses when a site asks for them."""
    def __init__(s, delay=3.0, tries=3, robots=True, allow_private=False, wayback=WAYBACK, log=print):
        s.delay, s.tries, s.robots, s.private, s.wayback, s.log = delay, tries, robots, allow_private, wayback.rstrip("/"), log
        s.last, s.rules, s.dead, s.cache, s.cached = {}, {}, {}, {}, 0
    def _check(s, url):
        u = urllib.parse.urlsplit(url)
        if u.scheme not in ("http", "https") or not u.hostname: raise Failed("unsupported address", url)
        if not s.private:
            try: ips = {i[4][0] for i in socket.getaddrinfo(u.hostname, None)}
            except OSError as e: raise Failed("site not found", str(e))
            if any(not ipaddress.ip_address(i.split("%")[0]).is_global for i in ips): raise Failed("address is on a private network", u.hostname)
        return u
    def asset(s, url):
        """A picture or style sheet. Shorter pause, and each address is downloaded only once per run."""
        if url in s.cache:
            if isinstance(s.cache[url], Failed): raise s.cache[url]
            return s.cache[url]
        try: r = s.get(url, MAX_ASSET, 2, min(s.delay, 1.0 if url.startswith(s.wayback) else 0.3))
        except Failed as e: s.cache[url] = e; raise
        if len(r[0]) < 1 << 20 and s.cached < 200 << 20: s.cache[url] = r; s.cached += len(r[0])
        return r
    def _pause(s, host, delay=None):
        t = s.last.get(host, 0) + (s.delay if delay is None else delay) - time.monotonic()
        if t > 0: time.sleep(t)
        s.last[host] = time.monotonic()
    def allowed(s, url):
        u = urllib.parse.urlsplit(url); base = u.scheme + "://" + u.netloc
        if not s.robots or url.startswith(s.wayback): return True
        if base not in s.rules:
            r = urllib.robotparser.RobotFileParser()
            try: r.parse(s.get(base + "/robots.txt", limit=1 << 20, tries=1)[0].decode("utf-8", "replace").splitlines())
            except Failed: r.allow_all = True
            s.rules[base] = r
        return s.rules[base].can_fetch(AGENT, url)
    def get(s, url, limit=MAX_PAGE, tries=None, delay=None):
        """-> (bytes, final address, content type). Raises Failed."""
        url = quote(url); tries = tries or s.tries; me = s
        class Redirect(urllib.request.HTTPRedirectHandler):
            def redirect_request(self, req, fp, code, msg, headers, new): me._check(new); return super().redirect_request(req, fp, code, msg, headers, new)
        for n in range(tries):
            host = urllib.parse.urlsplit(url).hostname; wait = None
            if s.dead.get(host, 0) >= 2: raise Failed("connection failed", "this site did not answer earlier in this run")
            s._check(url); s._pause(host, delay)
            try:
                with urllib.request.build_opener(Redirect).open(urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept-Encoding": "identity"}), timeout=TIMEOUT) as r:
                    data, end = b"", time.monotonic() + MAX_READ; parts = []; size = 0
                    while size <= limit:
                        b = r.read1(1 << 16)
                        if not b: break
                        parts.append(b); size += len(b)
                        if time.monotonic() > end: raise Failed("too slow", "gave up after %d seconds" % MAX_READ)
                    data = b"".join(parts); s.dead.pop(host, None)
                    want = r.headers.get("Content-Length", "")
                    if want.isdigit() and size < int(want): raise OSError("the download stopped early")
                    if len(data) > limit: raise Failed("too large", "over %d MB" % (limit >> 20))
                    return data, r.geturl(), r.headers.get("Content-Type", "")
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503, 504) and n + 1 < tries:
                    ra = e.headers.get("Retry-After", ""); wait = min(int(ra), 300) if ra.isdigit() else min(20 * s.delay, s.delay * 4 ** (n + 1))
                elif e.code in (401, 403, 429, 503): raise Failed("refused by the site", "HTTP %d" % e.code)
                else: raise Failed("page missing" if e.code in (404, 410) else "site error", "HTTP %d" % e.code)
            except (urllib.error.URLError, http.client.HTTPException, OSError, ValueError) as e:
                if n + 1 >= tries:
                    if not url.startswith(s.wayback): s.dead[host] = s.dead.get(host, 0) + 1
                    raise Failed("connection failed", str(getattr(e, "reason", e))[:200])
                wait = s.delay * 2 ** (n + 1)
            s.log("    waiting %d s before trying again" % wait); time.sleep(wait)

def quote(url):
    u = urllib.parse.urlsplit(url.strip()); safe = "/%:=&?~#+!$,;'@()*[]|"
    return urllib.parse.urlunsplit((u.scheme, u.netloc.encode("idna").decode() if not u.netloc.isascii() else u.netloc, urllib.parse.quote(u.path, safe), urllib.parse.quote(u.query, safe), ""))

def decode(data, ctype=""):
    m = re.search(r"charset=[\"']?([\w\-]+)", ctype, re.I) or re.search(r"<meta[^>]+charset=[\"']?([\w\-]+)", data[:4096].decode("ascii", "replace"), re.I)
    for enc in ([m[1]] if m else []) + ["utf-8", "cp932", "cp1252"]:
        try: return data.decode(enc), enc.lower()
        except (UnicodeDecodeError, LookupError): pass
    return data.decode("utf-8", "replace"), "utf-8 (damaged characters replaced)"

class Page(HTMLParser):
    """Collects the readable text, the title and the address of every image, style sheet and icon."""
    BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "table", "ul", "ol", "blockquote", "pre", "section", "article", "td", "th", "dt", "dd"}
    def __init__(s, text):
        super().__init__(convert_charrefs=True); s.out, s.assets, s.base, s.title, s.skip, s.in_title = [], [], None, "", 0, False
        s.feed(text); s.close()
    def handle_starttag(s, t, attrs):
        a = {k: v for k, v in attrs if v}
        if t in ("script", "style", "noscript"): s.skip += 1
        if t == "title": s.in_title = True
        if t == "base" and "href" in a and not s.base: s.base = a["href"]
        if t in s.BLOCK: s.out.append("\n")
        if t == "img" and a.get("alt"): s.out.append("[image: %s]" % a["alt"])
        for k in {"img": ("src", "data-src"), "input": ("src",), "source": ("src",), "body": ("background",), "table": ("background",), "td": ("background",)}.get(t, ()):
            if k in a and (t != "input" or a.get("type") == "image"): s.assets.append(a[k])
        if t == "link" and "href" in a and re.search(r"stylesheet|icon", a.get("rel", ""), re.I): s.assets.append(a["href"])
        if "style" in a: s.assets += css_urls(a["style"])
    def handle_endtag(s, t):
        if t in ("script", "style", "noscript") and s.skip: s.skip -= 1
        if t == "title": s.in_title = False
        if t in s.BLOCK: s.out.append("\n")
    def handle_data(s, d):
        if s.in_title: s.title += d
        elif not s.skip: s.out.append(d)
    def text(s):
        t = "".join(s.out).replace("\xa0", " "); t = "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in t.splitlines())
        return re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"

def css_urls(css): return [m[1].strip() for m in re.finditer(r"url\(\s{0,9}(?:\"|'|&quot;)?([^)\"'&]{1,2000})", css) if not m[1].startswith("data:")]

def challenge(text): return len(text) < 60000 and bool(re.search(r"<title>\s*(Just a moment|Attention Required|Access denied|Verifying you are human)", text, re.I))

def drop(t, tag):
    """Remove every <tag ...>...</tag>. A tag that is never closed loses only its opening part."""
    low, out, i = t.lower(), [], 0; last = low.rfind("</" + tag)
    if len(low) != len(t): low = "".join(c.lower() if c < "\x80" else c for c in t); last = low.rfind("</" + tag)
    for m in re.finditer("<%s(?![a-z0-9])" % tag, low):
        if m.start() < i: continue
        out.append(t[i:m.start()]); e = low.find("</" + tag, m.end()) if m.end() <= last else -1
        g = low.find(">", e if e >= 0 else m.end()); i = g + 1 if g >= 0 else len(t)
    return "".join(out) + t[i:]

def offline(text, files, base):
    """The page with local copies of its pictures and styles, and without scripts."""
    t = text
    for tag in ("script", "noscript", "iframe"): t = drop(t, tag)
    t = re.sub(r"(?i)<(?:base|meta)\b[^<>]{0,3000}>", lambda m: "" if re.match(r"(?i)<base|.*http-equiv=[\"']?refresh", m[0], re.S) else m[0], t)
    def attr(m):
        v = html.unescape(m[3]); full = urllib.parse.urljoin(base, v.strip())
        if full in files: return m[1] + m[2] + files[full] + m[2]
        if m[1].lower().startswith("href") and not v.startswith("#"): return m[1] + m[2] + html.escape(full, quote=True) + m[2]
        return m[0]
    t = re.sub(r"(?i)\b((?:src|href|background)\s{0,9}=\s{0,9})([\"'])([^\n<>]{0,4000}?)\2", attr, t)
    t = re.sub(r"(?i)\s(on\w{1,30}|srcset)\s{0,9}=\s{0,9}([\"'])[^<>]{0,8000}?\2", "", t)
    return local_css(t, files, base)

def local_css(t, files, base):
    return re.sub(r"url\(\s{0,9}([\"']?)([^)\"']{1,2000})\1\s{0,9}\)", lambda m: "url(%s)" % (files.get(urllib.parse.urljoin(base, m[2].strip())) or m[2]), t)

def folder(root, mod): return os.path.join(root, "research", "private", "web", re.sub(r"[^a-z0-9\-]", "", mod.lower())[:60] or "misc")

def write(path, data, text=False):
    with open(path, "xb") as f: f.write(data.encode("utf-8") if text else data)   # "x" refuses to overwrite

def save(f, url, mod, root, source="original", snapshot=None, page_url=None):
    """Fetch one page and everything needed to read it offline. `url` is fetched; `page_url` is the address it stands for."""
    data, final, ctype = f.get(url); page_url = page_url or url; sha = hashlib.sha256(data).hexdigest()
    kind = ctype.split(";")[0].strip().lower(); ishtml = kind in ("text/html", "application/xhtml+xml") or (not kind and b"<html" in data[:2000].lower())
    base = page_url if snapshot else final
    if ishtml:
        text, enc = decode(data, ctype)
        if challenge(text): raise Failed("the site asked for a human check", "open the page yourself and save it by hand")
    name = "%s-%s" % (snapshot[:8] if snapshot else datetime.date.today().strftime("%Y%m%d"), hashlib.sha256((source + url).encode()).hexdigest()[:8])
    out = os.path.join(folder(root, mod), name); os.makedirs(os.path.dirname(out), exist_ok=True)
    n = 2
    while os.path.exists(out): out = os.path.join(folder(root, mod), "%s-%d" % (name, n)); n += 1
    os.makedirs(os.path.join(out, "files"))
    rec = dict(mod=mod, url=page_url, source=source, fetched_url=url, final_url=final, retrieved=now(), content_type=ctype, size=len(data), sha256=sha, rights="private-research", original="original" + (".html" if ishtml else EXT.get(kind, ".bin")))
    if snapshot: rec.update(snapshot=snapshot, wayback_url="%s/web/%s/%s" % (f.wayback, snapshot, page_url))
    write(os.path.join(out, rec["original"]), data)
    if ishtml:
        p = Page(text); rec.update(title=" ".join(p.title.split())[:300], encoding=enc); real = urllib.parse.urljoin(base, p.base) if p.base else base
        files, assets, total, todo, seen = {}, [], 0, [(a, real) for a in p.assets] + [(a, real) for a in css_urls(" ".join(re.findall(r"(?is)<style(?:(?!<style).){0,300000}?</style>", text)))], set()
        started = shown = time.monotonic()
        if todo: f.log("    page saved, now up to %d pictures and styles" % min(MAX_ASSETS, len({x for x, _ in todo})))
        while todo:
            if time.monotonic() - shown > 10: f.log("    %d done, %d to go" % (len(assets), len(todo) + 1)); shown = time.monotonic()
            a, b = todo.pop(0); full = urllib.parse.urljoin(b, a.strip())
            if full in seen or not full.startswith(("http://", "https://")): continue
            seen.add(full)
            if len(assets) >= MAX_ASSETS or total > MAX_TOTAL or time.monotonic() - started > PAGE_TIME: assets.append(dict(url=full, failed="limit for one page reached")); continue
            # inside a snapshot, an address may already point at the archive
            m = re.match(r".*?/web/(\d{4,14})\w*/(https?:/.*)", full); get = full if not snapshot else "%s/web/%sim_/%s" % (f.wayback, m[1] if m else snapshot, m[2] if m else full)
            try: d, _, ct = f.asset(get)
            except Failed as e: assets.append(dict(url=full, failed=str(e))); continue
            h = hashlib.sha256(d).hexdigest(); k = ct.split(";")[0].strip().lower(); ext = EXT.get(k) or (re.search(r"\.(png|jpe?g|gif|css|webp|svg|ico|bmp)$", urllib.parse.urlsplit(full).path, re.I) or ["", ""])[0].lower() or ".bin"
            local = "files/%s%s" % (h[:20], ext); total += len(d); files[full] = local
            if not os.path.exists(os.path.join(out, local)): write(os.path.join(out, local), d)
            assets.append(dict(url=full, file=local, size=len(d), sha256=h, content_type=ct))
            if ext == ".css": todo += [(u, full) for u in css_urls(d.decode("utf-8", "replace"))]
        for a in assets:   # a readable copy of each style sheet that points at the local pictures
            if a.get("file", "").endswith(".css"):
                raw = open(os.path.join(out, a["file"]), "rb").read().decode("utf-8", "replace"); lp = a["file"][:-4] + ".local.css"
                if not os.path.exists(os.path.join(out, lp)): write(os.path.join(out, lp), local_css(raw, {k: v.split("/")[-1] for k, v in files.items()}, a["url"]), True)
                files[a["url"]] = lp
        banner = '<meta charset="utf-8"><p style="font:13px sans-serif;background:#ffd;color:#222;padding:6px;margin:0">Offline research copy of %s%s, saved %s. Not for republication.</p>' % (html.escape(page_url), ", Wayback snapshot " + snapshot if snapshot else "", rec["retrieved"])
        write(os.path.join(out, "offline.html"), banner + re.sub(r"(?i)<meta[^>]+charset[^>]*>", "", offline(text, files, real)), True)
        write(os.path.join(out, "text.txt"), "%s\n%s\n\n%s" % (rec["title"], page_url, p.text()), True)
        rec.update(assets=assets, assets_saved=sum("file" in a for a in assets), assets_failed=sum("failed" in a for a in assets), offline="offline.html", text="text.txt")
    write(os.path.join(out, "record.json"), json.dumps(rec, indent=1, ensure_ascii=False), True); rec["folder"] = os.path.relpath(out, root).replace("\\", "/")
    return rec

def snapshots(f, url, target="20120801"):
    """Working snapshots of an address: the one nearest the target date and, for an old address ending in '-', any matching title."""
    q = dict(url=url, output="json", filter="statuscode:200", collapse="digest", limit="2000", fl="timestamp,original,digest")
    if url.endswith("-"): q["matchType"] = "prefix"
    data, _, _ = f.get("%s/cdx/search/cdx?%s" % (f.wayback, urllib.parse.urlencode(q)))
    try: rows = json.loads(data or b"[]")[1:]
    except ValueError: raise Failed("unreadable answer from the Wayback Machine")
    if not rows: raise Failed("no Wayback snapshot found")
    day = lambda t: datetime.date(int(t[:4]), max(1, min(12, int(t[4:6]))), max(1, min(28, int(t[6:8]))))
    rows.sort(key=lambda r: (abs((day(r[0]) - day(target)).days), r[0])); return rows

def queue(mods, res):
    """Every distinct address in the ledgers and records -> [{mod, url, target}]"""
    out, seen = [], {}
    def add(mod, url, target):
        k = re.sub(r"^https?://(www\.)?", "", url).rstrip("/")
        if k not in seen: seen[k] = 1; out.append(dict(mod=mod, url=url, target=target))
    for mid, m in mods.items():
        ds = [re.sub(r"\D", "", str(r["released"]["value"] or ""))[:8] for r in m["releases"]]; t = max([d for d in ds if len(d) == 8], default="20120801")
        for l in m.get("links", []): add(mid, l["url"], t)
        for s in res[mid].get("sources", {}).values():
            if s.get("url") and s.get("group") != "mcarchive": add(mid, s["url"], t)
    return out

def run(items, root, fetcher=None, original=True, wayback=True, log=print):
    """Work through the queue. Returns (saved, skipped, failed)."""
    f = fetcher or Fetcher(log=log); base = os.path.join(root, "research", "private", "web"); os.makedirs(base, exist_ok=True)
    idx, fails = os.path.join(base, "index.jsonl"), os.path.join(base, "failures.jsonl"); done = set(); saved = skipped = failed = quiet = 0
    if os.path.exists(idx):
        for l in open(idx, encoding="utf-8"):
            if l.strip(): r = json.loads(l); done.add((r["source"], r["requested"]))
    def note(p, d):
        with open(p, "a", encoding="utf-8") as h: h.write(json.dumps(d, ensure_ascii=False) + "\n")
    for n, it in enumerate(items, 1):
        for src in ([ "original"] if original else []) + (["wayback"] if wayback else []):
            if (src, it["url"]) in done: skipped += 1; continue
            if src == "wayback" and quiet >= 3: skipped += 1; continue
            log("[%d/%d] %s  %s  %s" % (n, len(items), it["mod"], src, it["url"]))
            try:
                if src == "original":
                    if re.search(r"/topic/\d+-$", it["url"]): raise Failed("old short address", "only the Wayback Machine can resolve it")
                    if not f.allowed(it["url"]): raise Failed("the site asks tools not to fetch this page")
                    r = save(f, it["url"], it["mod"], root)
                else:
                    ts, orig = snapshots(f, it["url"], it.get("target", "20120801"))[0][:2]
                    r = save(f, "%s/web/%sid_/%s" % (f.wayback, ts, orig), it["mod"], root, "wayback", ts, orig)
                note(idx, dict(requested=it["url"], **{k: r.get(k) for k in ("mod", "source", "url", "snapshot", "wayback_url", "retrieved", "title", "sha256", "size", "assets_saved", "assets_failed", "folder")})); saved += 1
                log("    saved, %d pictures and styles, %d failed" % (r.get("assets_saved", 0), r.get("assets_failed", 0)))
            except (Failed, OSError) as e:
                note(fails, dict(mod=it["mod"], url=it["url"], source=src, when=now(), reason=getattr(e, "reason", "file error"), detail=getattr(e, "detail", None) or str(e))); failed += 1; log("    not saved: %s" % e)
                if src == "wayback": quiet = quiet + 1 if getattr(e, "reason", "") == "connection failed" else 0
                if src == "wayback" and quiet == 3: log("The Wayback Machine is not answering, so its copies are skipped for now. Start this again in an hour to continue.")
            else:
                if src == "wayback": quiet = 0
    return saved, skipped, failed

def verify(root):
    """Re-hash every saved page and picture. Returns a list of problems."""
    bad, n = [], 0
    for d, _, fs in os.walk(os.path.join(root, "research", "private", "web")):
        if "record.json" not in fs: continue
        r = json.load(open(os.path.join(d, "record.json"), encoding="utf-8"))
        for name, h in [(r["original"], r["sha256"])] + [(a["file"], a["sha256"]) for a in r.get("assets", []) if "file" in a]:
            n += 1; p = os.path.join(d, name)
            if not os.path.exists(p) or hashlib.sha256(open(p, "rb").read()).hexdigest() != h: bad.append(os.path.relpath(p, root))
    return n, bad
