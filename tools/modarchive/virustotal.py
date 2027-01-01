"""Ask VirusTotal about the collection, a daily portion at a time, and keep the answers in inventory/virustotal.json.
Files are looked up by SHA-256. Only send() uploads anything, and only files VirusTotal does not have yet.
A result with no detections means that no engine flagged the file. It does not prove the file safe."""
import datetime, json, os, time, urllib.error, urllib.parse, urllib.request, uuid

API = "https://www.virustotal.com/api/v3"
PAGE = "https://www.virustotal.com/gui/file/%s"
PAUSE = 15.5            # seconds between requests: the free key allows 4 a minute
ENGINES = 20            # fewer engines than this is not a usable result
HOLD = 3                # this many detections or more: held. 1 or 2: waits for a person
RESCAN, REFRESH, RETRY = 365, 180, 7   # days: scan again when older; ask again about known files; ask again about unknown files
BIG, MAX = 32 << 20, 650 << 20

class Stop(Exception): "today's allowance is used up, or VirusTotal cannot be reached"
class BadKey(Exception): "VirusTotal refused the key"

def _rd(p, d):
    if not os.path.exists(p): return d
    with open(p, encoding="utf-8") as f: return json.load(f)
def results_path(root): return os.path.join(root, "inventory", "virustotal.json")
def load(root): return _rd(results_path(root), {})
def decisions(root): return _rd(os.path.join(root, "inventory", "scan-decisions.json"), {}).get("files", {})
def save(root, res):
    """One line per file, in a fixed order, so that each day's change stays small."""
    p = results_path(root); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p + ".part", "w", encoding="utf-8", newline="\n") as f:
        f.write("{\n" + ",\n".join("%s: %s" % (json.dumps(k), json.dumps(res[k], ensure_ascii=False, sort_keys=True)) for k in sorted(res)) + "\n}\n")
    os.replace(p + ".part", p)

def verdict(e, d=None):
    """clear, review, held or waiting. Only clear files may be offered for download."""
    if d and d.get("decision") == "hold": return "held"
    if not e or e.get("state") != "known" or e.get("engines", 0) < ENGINES: return "waiting"
    n = e["flagged"]
    if d and d.get("decision") == "allow" and n <= d.get("flagged", -1): return "clear"   # an approval ends when more engines flag the file
    return "clear" if n == 0 else "held" if n >= HOLD else "review"
def verdicts(root, hashes):
    r, d = load(root), decisions(root); return {h: verdict(r.get(h), d.get(h)) for h in hashes}

class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(s, *a): return None     # the key must never follow a redirect to another site

class Client:
    def __init__(s, key, api=API, pause=PAUSE, sleep=time.sleep):
        s.key, s.api, s.pause, s.sleep, s.n, s.last = key, api, pause, sleep, 0, None
        s.open = urllib.request.build_opener(_NoRedirect).open
    def call(s, method, url, data=None, headers=None, timeout=60):
        for t in range(4):
            if s.last is not None: s.sleep(max(0, s.pause - (time.monotonic() - s.last)))
            s.last = time.monotonic(); s.n += 1
            try:
                with s.open(urllib.request.Request(url, data, dict(headers or {}, **{"x-apikey": s.key, "accept": "application/json"}), method=method), timeout=timeout) as r: return json.load(r)["data"]
            except urllib.error.HTTPError as e:
                try: code = json.load(e)["error"]["code"]
                except Exception: code = ""
                if e.code == 404: return None
                if e.code == 401: raise BadKey(code or "401")
                if e.code == 429 and t < 2: s.sleep(65); continue           # a minute limit clears; a daily one does not
                if e.code == 429: raise Stop("the allowance for today is used up")
                if e.code in (500, 502, 503, 504) and t < 3: s.sleep(20 * (t + 1)); continue
                if e.code >= 500: raise Stop("VirusTotal is not answering properly right now")
                raise Refused("%d %s" % (e.code, code))
            except (urllib.error.URLError, TimeoutError, ConnectionError, ValueError, KeyError) as e:
                if t < 3: s.sleep(20 * (t + 1)); continue
                raise Stop("VirusTotal could not be reached (%s)" % type(e).__name__)
        raise Stop("VirusTotal is not answering properly right now")
    def report(s, h): return s.call("GET", s.api + "/files/" + h)
    def rescan(s, h): return s.call("POST", s.api + "/files/%s/analyse" % h, b"")
    def upload(s, name, data):
        url = s.api + "/files"
        if len(data) > BIG:
            url = s.call("GET", s.api + "/files/upload_url"); u, own = urllib.parse.urlsplit(str(url)), urllib.parse.urlsplit(s.api)
            if u.netloc != own.netloc and not (u.hostname or "").endswith(".virustotal.com"): raise Refused("unexpected upload address")
            url = urllib.parse.urlunsplit(u._replace(scheme=own.scheme))
        b = uuid.uuid4().hex
        body = b"".join([b"--", b.encode(), b'\r\nContent-Disposition: form-data; name="file"; filename="', name.encode("ascii", "replace").replace(b'"', b"_"), b'"\r\nContent-Type: application/octet-stream\r\n\r\n', data, b"\r\n--", b.encode(), b"--\r\n"])
        return s.call("POST", url, body, {"Content-Type": "multipart/form-data; boundary=" + b}, timeout=900)
class Refused(Exception): "this one request was turned down"

def read(data, today):
    """Turn VirusTotal's answer into the few facts that are kept."""
    if data is None: return dict(state="unknown", checked=today)
    a = data.get("attributes", {}); st = a.get("last_analysis_stats") or {}; n = lambda *k: sum(int(st.get(x) or 0) for x in k)
    bad, e = n("malicious", "suspicious"), n("malicious", "suspicious", "undetected", "harmless")
    o = dict(state="known", checked=today, flagged=bad, engines=e)
    if a.get("last_analysis_date"): o["scanned"] = datetime.datetime.fromtimestamp(int(a["last_analysis_date"]), datetime.timezone.utc).date().isoformat()
    if bad: o["names"] = {k: str(v.get("result") or v["category"])[:80] for k, v in sorted((a.get("last_analysis_results") or {}).items()) if v.get("category") in ("malicious", "suspicious")}
    return o

def age(d, today): return (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(d)).days if d else 10 ** 6

def queue(hashes, res, today):
    """(what to do, hash), most useful first: new files, answers that should be ready, old scans, then repeats."""
    q = [[] for _ in range(5)]
    for h in hashes:
        e = res.get(h)
        if not e: q[1].append(("ask", h))
        elif e.get("sent"):
            if age(e["sent"], today) >= 1 and e["checked"] != today: q[0].append(("ask", h))
        elif e["state"] == "unknown":
            if age(e["checked"], today) >= RETRY: q[3].append(("ask", h))
        elif e["checked"] == today: pass
        elif (age(e.get("scanned"), today) > RESCAN or e["engines"] < ENGINES) and age(e.get("tried"), today) > (RESCAN if e["engines"] >= ENGINES else RETRY): q[2].append(("rescan", h))
        elif age(e["checked"], today) >= REFRESH: q[4].append(("ask", h))
    for g in q[2:]: g.sort(key=lambda x: res[x[1]]["checked"])
    return [x for g in q for x in g]

def run(root, hashes, client, limit, today, log=print):
    """One day's portion. Everything learned so far is kept whatever happens. Returns (requests, left over, why it stopped)."""
    res, why, rescans = load(root), None, True; q = queue(hashes, res, today); i = 0
    try:
        for i, (act, h) in enumerate(q):
            if client.n >= limit: why = "today's portion is done"; break
            old = res.get(h) or {}
            try:
                if act == "rescan":
                    if not rescans: continue
                    try: ok = client.rescan(h)
                    except Refused as x: rescans = False; log("  New scans were turned down (%s). Keeping the older results." % x); continue
                    res[h] = dict(old, tried=today, **({"sent": today} if ok else {}))
                else:
                    new = read(client.report(h), today)
                    if old.get("tried"): new["tried"] = old["tried"]
                    if old.get("sent"):
                        done = new["state"] == "known" and new["engines"] >= ENGINES and (new.get("scanned") or "") >= old["sent"]
                        if not done and age(old["sent"], today) < 4: new["sent"] = old["sent"]      # still working on it
                    res[h] = new
                    if new.get("flagged"): log("  Flagged by %d of %d: %s" % (new["flagged"], new["engines"], h))
            except Refused as x: log("  Skipped %s: %s" % (h[:12], x)); continue
            if client.n % 25 == 0: save(root, res); log("  %d requests, %d files to go" % (client.n, len(q) - i - 1))
    except Stop as x: why = str(x)
    finally: save(root, res)
    return client.n, len(queue(hashes, res, today)), why

def send(root, folder, inv, client, today, log=print, sha=None):
    """Upload the files VirusTotal does not have. Each file's hash is checked first; the collection is only read."""
    import hashlib
    res = load(root); by = {}; [by.setdefault(r["sha256"], r) for r in inv]; q = [by[h] for h, e in res.items() if e["state"] == "unknown" and not e.get("sent") and h in by and by[h]["size"]]
    log("%d files are unknown to VirusTotal." % len(q)); n = 0; why = None
    try:
        for r in sorted(q, key=lambda r: r["size"]):
            p = os.path.join(folder, *r["path"].split("/"))
            if not os.path.exists(p): log("  Not found: " + r["path"]); continue
            if r["size"] > MAX: log("  Too large: " + r["path"]); continue
            with open(p, "rb") as f: data = f.read()
            if hashlib.sha256(data).hexdigest() != r["sha256"]: log("  Changed since it was cataloged, not sent: " + r["path"]); continue
            try: client.upload(os.path.basename(r["path"]), data)
            except Refused as x:
                if "AlreadyExists" not in str(x): log("  Turned down: %s (%s)" % (r["path"], x)); continue
            res[r["sha256"]]["sent"] = today; n += 1; save(root, res); log("  %d of %d sent: %s" % (n, len(q), r["path"]))
    except Stop as x: why = str(x)
    return n, len(q) - n, why

def update_from(root, url, timeout=60):
    """Fetch the results the daily check has published, so that this computer knows which files are unknown."""
    with urllib.request.urlopen(url, timeout=timeout) as r: new = json.load(r)
    mine = load(root)
    for h, e in mine.items():
        if e.get("sent") and new.get(h, {}).get("state") != "known": new[h] = dict(new.get(h) or e, sent=e["sent"])
    save(root, new); return len(new)

WORD = {"clear": "Nothing found", "review": "Waiting for a person to look", "held": "On hold", "waiting": "Not checked yet"}
def write_report(root, mods, hashes):
    res, dec = load(root), decisions(root); v = {h: verdict(res.get(h), dec.get(h)) for h in hashes}; c = {k: sum(x == k for x in v.values()) for k in WORD}
    unk = sum((res.get(h) or {}).get("state") == "unknown" for h in hashes)
    s = "# VirusTotal check\n\n\"Nothing found\" means that no engine flagged the file. It does not prove the file safe. One or two detections on an old mod are often false alarms, so a person decides; %d or more keep a file on hold.\n\n| Result | Files |\n| --- | --- |\n%s| Of these, unknown to VirusTotal | %d |\n" % (HOLD, "".join("| %s | %d |\n" % (WORD[k], c[k]) for k in WORD), unk)
    for k, t in (("held", "On hold"), ("review", "To look at")):
        s += "\n## %s\n\n" % t; rows = []
        for mid, m in mods.items():
            for r in m["releases"]:
                for f in r["files"]:
                    h = f["sha256"]; e = res.get(h) or {}
                    if v.get(h) == k: rows.append((-e.get("flagged", 0), "| %s | %s | %d of %d | %s | [report](%s) | `%s` |\n" % (m["name"]["value"], f["original_names"][0].replace("|", "\\|"), e.get("flagged", 0), e.get("engines", 0), "; ".join("%s: %s" % x for x in e.get("names", {}).items()).replace("|", "/"), PAGE % h, h)))
        s += "| Mod | File | Flagged by | What they call it | | SHA-256 |\n| --- | --- | --- | --- | --- | --- |\n" + "".join(x for _, x in sorted(rows)) if rows else "None.\n"
    with open(os.path.join(root, "reports", "16-virustotal.md"), "w", encoding="utf-8", newline="\n") as f: f.write(s)
    return c
