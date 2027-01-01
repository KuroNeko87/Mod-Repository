"""Read-only static scanner. Opens archives as data: nothing is extracted to disk, loaded or run."""
import hashlib, io, os, re, zipfile, datetime
from .classfile import ClassFile, ClassError

MAX_ENTRY, MAX_TOTAL, MAX_ENTRIES, MAX_DEPTH = 64 << 20, 512 << 20, 100000, 3
DOC = re.compile(r"\.(txt|info|md|html?|rtf|docx?|pdf|url|cfg|lang|properties)$", re.I)
NESTED = re.compile(r"\.(zip|jar|rar|7z|litemod)$", re.I)
PROGRAM = re.compile(r"\.(exe|dll|bat|cmd|ps1|vbs|scr|com|so|dylib|sh)$", re.I)
VANILLA = re.compile(r"^(?:[a-z]{1,3}|net/minecraft/(?:client|server)/.+|net/minecraft/src/.+)$")
# Minecraft 1.2.5 client obfuscated names (checked against text constants in Forge's patched copies)
BLOCK, ITEM = {"1.2.5": "pb"}, {"1.2.5": "yr"}
RISK = {("java/lang/Runtime", "exec"): "starts another program", ("java/lang/ProcessBuilder", "start"): "starts another program",
        ("java/net/URLClassLoader", "<init>"): "loads code from another location", ("java/lang/ClassLoader", "defineClass"): "defines code at run time",
        ("java/net/URL", "openStream"): "opens a web address", ("java/net/URL", "openConnection"): "opens a web address",
        ("java/net/Socket", "<init>"): "opens a network connection", ("java/awt/Desktop", "browse"): "opens a web page"}

class Unreadable(Exception): pass

def digest(b): return hashlib.sha256(b).hexdigest()

def sniff(b):
    if b[:4] in (b"PK\x03\x04", b"PK\x05\x06"): return "zip"
    if b[:6] == b"Rar!\x1a\x07": return "rar"
    if b[:6] == b"7z\xbc\xaf\x27\x1c": return "7z"
    if b[:4] == b"\xca\xfe\xba\xbe": return "class"
    if b[:2] == b"MZ": return "windows-program"
    return "text" if b and b"\0" not in b[:4096] else "unknown"

def entries(data, kind):
    """Yield (name, bytes, iso-date). Enforces size limits so a malformed archive cannot exhaust memory."""
    total = n = 0
    if kind == "zip":
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for i in z.infolist():
                if i.is_dir(): continue
                n += 1; total += i.file_size
                if i.file_size > MAX_ENTRY or total > MAX_TOTAL or n > MAX_ENTRIES: raise ValueError("archive exceeds safety limits")
                yield i.filename, z.read(i), "%04d-%02d-%02d" % i.date_time[:3]
    else:
        lib = os.path.join(os.environ.get("SystemRoot", ""), "System32", "archiveint.dll")   # Windows 10 and 11 ship this library
        if os.name == "nt" and not os.environ.get("LIBARCHIVE") and os.path.exists(lib): os.environ["LIBARCHIVE"] = lib
        try: import libarchive
        except Exception as e: raise Unreadable("reading .%s files needs the libarchive library (%s)" % (kind, type(e).__name__))
        with libarchive.memory_reader(data) as a:
            for e in a:
                if e.isdir: continue
                n += 1; buf = bytearray()
                for blk in e.get_blocks():
                    buf += blk
                    if len(buf) > MAX_ENTRY or total + len(buf) > MAX_TOTAL or n > MAX_ENTRIES: raise ValueError("archive exceeds safety limits")
                total += len(buf)
                yield e.pathname, bytes(buf), datetime.datetime.fromtimestamp(e.mtime, datetime.timezone.utc).date().isoformat()

def _root(name, supers):
    seen = set()
    while name in supers and name not in seen:
        seen.add(name); name = supers[name]
    return name

def _static_ints(classes):
    """Static int fields whose initial value is a plain literal, keyed by (class, field)."""
    out = {}
    for c in classes:
        for _, m, _, code in c.methods:
            if m != "<clinit>" or not code: continue
            try: ops = list(c.ops(code))
            except Exception: continue
            for prev, o in zip(ops, ops[1:]):
                if o[0] == "putstatic" and o[3] == "I" and prev[0] == "int": out[(o[1], o[2])] = prev[1]
    return out

def find_ids(classes, mc="1.2.5"):
    """Find default numeric IDs written in the code. Candidates only: a user's config can override them.

    Item values from constructors include the +256 offset Minecraft 1.2.5 adds; `raw` keeps the written number."""
    supers = {c.name: c.super for c in classes}
    statics, used, found = _static_ints(classes), set(), {}
    def add(kind, value, how, where, label=None, raw=None):
        if value is None or not 0 < value <= 32767: return
        r = dict(kind=kind, value=value, method=how, where=where)
        if label: r["label"] = label
        if raw is not None: r["raw"] = raw
        found.setdefault((kind, value, where, label), r)
    for c in classes:
        for _, _, _, code in c.methods:
            try: ops = list(c.ops(code)) if code else []
            except Exception: continue
            strs, ints, pend = [], [], []
            for i, o in enumerate(ops):
                val = o[1] if o[0] == "int" else statics.get((o[1], o[2])) if o[0] == "getstatic" and o[3] == "I" else None
                if val is not None:
                    if o[0] == "int": ints.append(val)
                    if pend and pend[-1][1] is None and i == pend[-1][2] + 1:
                        pend[-1][1], pend[-1][3] = val, (o[1], o[2]) if o[0] == "getstatic" else None
                elif o[0] == "str": strs.append(o[1])
                elif o[0] == "new": pend.append([o[1], None, i, None])
                elif o[0] == "call":
                    owner, nm, ds = o[1:]
                    if owner.endswith("Configuration") and nm in ("getBlock", "getTerrainBlock", "getItem") and ints:   # Forge for 1.3.2 to 1.6.4
                        add("item" if nm == "getItem" else "block", ints[-1], "config-default", c.name, strs[-1] if strs else None)
                    elif owner.endswith("Configuration") and nm.startswith("getOrCreateBlockId") and ints:
                        add("block", ints[-1], "config-default", c.name, strs[-1] if strs else None)
                    elif owner.endswith("Configuration") and nm.startswith("getOrCreateInt") and ints and strs and "item" in strs[-1].lower() + strs[0].lower():
                        add("item", ints[-1], "config-default", c.name, strs[0])
                    elif owner == "ModLoader" and nm.lower() == "registerentityid" and "I)" in ds and ints:
                        add("entity", ints[-1], "registration", c.name, strs[-1] if strs else None)
                    if nm == "<init>":
                        for k in range(len(pend) - 1, -1, -1):
                            if pend[k][0] == owner:
                                cls, v, _, fld = pend.pop(k)
                                root = _root(cls, supers)
                                kind = "block" if root == BLOCK.get(mc) else "item" if root == ITEM.get(mc) else None
                                if kind is None and re.search(r"^Block|/Block", cls): kind = "block"   # extends a vanilla subclass we cannot see
                                if kind is None and re.search(r"^Item|/Item", cls): kind = "item"
                                if re.search("Metadata", cls): kind = None   # wrappers that take a metadata number, not an ID
                                if kind and v is not None and ds.startswith("(I"):
                                    how = "constructor-static-default" if fld else "constructor-literal"
                                    if fld: used.add(fld)
                                    add(kind, v + 256 if kind == "item" else v, how, cls, fld[1] if fld else None, v if kind == "item" else None)
                                break
                    strs, ints = [], []
                elif o[0].startswith("put"): strs, ints = [], []
    for (cls, fld), v in statics.items():
        if (cls, fld) in used or not re.search(r"^id[A-Z]|I[Dd]$", fld): continue
        if re.search(r"max|biome|dimension", fld, re.I): continue
        kind = "block" if re.search("block", fld, re.I) else "item" if re.search("item", fld, re.I) else None
        if kind: add(kind, v, "static-field-default", cls, fld)
    return sorted(found.values(), key=lambda r: (r["kind"], r["value"], r["where"]))

def config_ids(text, where):
    """Read block/item IDs from a bundled RedPower-style nested config file."""
    out, path = [], []
    for line in text.splitlines():
        line = line.split("#")[0].strip()
        if line.endswith("{"): path.append(line[:-1].strip())
        elif line == "}" and path: path.pop()
        else:
            m = re.match(r"([\w.]+)\.id\s*=\s*(\d+)$", line)
            if m and path and path[0] in ("blocks", "items"):
                out.append(dict(kind=path[0][:-1], value=int(m[2]), method="bundled-config", where=where, label=".".join(path[1:] + [m[1]])))
    return out

def scan_bytes(data, name, depth=0):
    kind = sniff(data)
    rec = dict(name=name, size=len(data), format=kind, sha256=digest(data), sha1=hashlib.sha1(data).hexdigest(), md5=hashlib.md5(data).hexdigest())
    if kind not in ("zip", "rar", "7z"): return rec
    ents, classes, errors, docs, nested, flags, cfg, dates = [], [], [], [], [], [], [], []
    try: found = list(entries(data, kind))
    except Unreadable as e: rec["errors"] = [str(e)]; return rec
    for n, b, d in found:
        ents.append((n, digest(b))); dates.append(d)
        if n.endswith(".class"):
            try: classes.append((n, ClassFile(b)))
            except ClassError as e: errors.append("%s: %s" % (n, e))
        elif DOC.search(n):
            docs.append(dict(path=n, size=len(b), sha256=digest(b)))
            if n.endswith(".cfg"): cfg += config_ids(b.decode("utf-8", "replace"), n)
        if NESTED.search(n):
            try: nested.append(scan_bytes(b, n, depth + 1) if depth < MAX_DEPTH else dict(name=n, note="depth limit"))
            except Exception as e: nested.append(dict(name=n, note="could not be read: %s" % str(e)[:80]))   # one odd inner file must not hide the rest
        if PROGRAM.search(n) or sniff(b) == "windows-program": flags.append("contains a program or script: " + n)
        if ".." in n.replace("\\", "/").split("/") or n.startswith(("/", "\\")): flags.append("unsafe path: " + n)
    cl = [c for _, c in classes]
    urls, behaviours = set(), {}
    for c in cl:
        for s in c.strings:
            if re.match(r"https?://", s): urls.add(s)
        for o, m, _ in c.refs:
            if (o, m) in RISK: behaviours.setdefault(RISK[(o, m)], set()).add(c.name)
    mods = []
    for n, c in classes:
        if re.search(r"(^|/)mod_\w+$", c.name):
            v = []
            for _, m, _, code in c.methods:
                if m in ("getVersion", "Version") and code: v += [o[1] for o in c.ops(code) if o[0] == "str"]
            # some authors keep the version in a class annotation instead of getVersion()
            if not v: v = [x[1] for x in c.cp.values() if x[0] == "utf" and re.match(r"^\d+\.\d+[\w.]*$", x[1])]
            mods.append(dict(entry=n, extends=c.super, version_strings=v))
    allrefs = {x for c in cl for x in c.classes}
    req = []
    if any(x == "BaseMod" or x == "ModLoader" for x in allrefs): req.append("modloader-api")
    if any(x.startswith(("forge/", "net/minecraftforge/")) for x in allrefs): req.append("forge-api")
    own = {c.name for c in cl}
    ext = sorted({p for p, rx in {"GuiAPI": r"^(ModSettings|GuiApi|de/matthiasmann|ModSettingScreen)", "PlayerAPI": r"^(PlayerAPI|PlayerBase|ServerPlayerAPI)", "RenderPlayerAPI": r"^(RenderPlayerAPI|RenderPlayerBase)",
        "CodeChickenCore": r"^codechicken/core", "NotEnoughItems": r"^codechicken/nei", "RedPower Core": r"^eloraam/core", "BuildCraft API": r"^buildcraft/", "IC2 API": r"^ic2/", "Forestry API": r"^forestry/",
        "CustomMobSpawner": r"^(drzhark/customspawner|CustomSpawner)", "AudioMod": r"^(AudioMod|SoundPool)", "FarmCraftory": r"^mod_FarmCraftory$", "GUICraftory": r"^mod_GUICraftory$"}.items()
        if any(re.search(rx, x) for x in allrefs - own)})
    rec.update(entries=len(ents), contents_sha256=digest("\n".join("%s %s" % e for e in sorted(ents)).encode()),
        classes=len(cl), classes_sha256=digest("\n".join(sorted(h for n, h in ents if n.endswith(".class"))).encode()) if cl else None,
        class_format=sorted({c.major for c in cl}), oldest_entry=min(dates, default=None), newest_entry=max(dates, default=None),
        mod_classes=mods, vanilla_named_classes=sorted(n[:-6] for n, h in ents if n.endswith(".class") and VANILLA.match(n[:-6])),
        api_references=req, client_code="net/minecraft/client/Minecraft" in allrefs, other_references=ext, ids=find_ids(cl) + cfg, documents=docs, nested=nested, urls=sorted(urls),
        behaviours={k: sorted(v) for k, v in sorted(behaviours.items())}, flags=flags, errors=errors)
    return rec

def effective(rec):
    """Facts for the whole download: the file itself plus client archives packed inside it (server copies are left out)."""
    out = dict(ids=list(rec.get("ids", [])), vanilla=set(rec.get("vanilla_named_classes", [])), classes=rec.get("classes") or 0, api=set(rec.get("api_references", [])),
        other=set(rec.get("other_references", [])), mods=list(rec.get("mod_classes", [])), urls=set(rec.get("urls", [])), behaviours=set(rec.get("behaviours", {})), newest=rec.get("newest_entry"))
    for n in rec.get("nested", []):
        if "sha256" not in n or re.search("server", n["name"], re.I): continue
        e = effective(n)
        out["ids"] += e["ids"]; out["mods"] += e["mods"]; out["classes"] += e["classes"]
        for k in ("vanilla", "api", "other", "urls", "behaviours"): out[k] |= e[k]
    return out

def scan_path(path, root):
    st = os.stat(path)
    with open(path, "rb") as f: data = f.read()
    rec = scan_bytes(data, os.path.basename(path))
    rec["path"] = os.path.relpath(path, root).replace("\\", "/")
    rec["modified"] = datetime.datetime.fromtimestamp(st.st_mtime, datetime.timezone.utc).isoformat()
    return rec

def apply_times(records, times):
    """Put original modified times (path -> ISO time) back on records scanned from a copy, which carries the copy's time."""
    for r in records:
        if r["path"] in times: r["modified"], r["modified_source"] = times[r["path"]], "original folder listing"
        else: r["modified"], r["modified_source"] = None, "unknown: scanned from a copy"
    return records

def hash_tree(root, tops=()):
    """path -> SHA-256 for every file. Quick, and needs no archive library. tops: only these folders directly inside root."""
    out = {}
    for d, ds, fs in os.walk(root):
        if tops and os.path.abspath(d) == os.path.abspath(root): ds[:] = [x for x in ds if x in tops]; fs = []
        for f in fs:
            p = os.path.join(d, f); h = hashlib.sha256()
            with open(p, "rb") as x:
                for b in iter(lambda: x.read(1 << 20), b""): h.update(b)
            out[os.path.relpath(p, root).replace("\\", "/")] = h.hexdigest()
    return out

def scan_tree(root, only=None):
    out = []
    for d, _, fs in sorted(os.walk(root)):
        for f in sorted(fs):
            p = os.path.join(d, f)
            if only is None or os.path.relpath(p, root).replace("\\", "/") in only: out.append(scan_path(p, root))
    return out
