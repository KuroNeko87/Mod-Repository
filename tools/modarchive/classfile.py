"""Minimal static Java class reader. Parses bytes only; never loads or runs a class."""
import struct

class ClassError(ValueError):
    pass

# operand length of every opcode; -1 = variable (tableswitch, lookupswitch, wide)
_LEN = [0]*256
for op in (0x10,0x12,0x15,0x16,0x17,0x18,0x19,0x36,0x37,0x38,0x39,0x3a,0xa9,0xbc): _LEN[op]=1
for op in list(range(0x99,0xa9))+[0x11,0x13,0x14,0x84,0xb2,0xb3,0xb4,0xb5,0xb6,0xb7,0xb8,0xbb,0xbd,0xc0,0xc1,0xc6,0xc7]: _LEN[op]=2
_LEN[0xc5]=3
for op in (0xb9,0xba,0xc8,0xc9): _LEN[op]=4
for op in (0xaa,0xab,0xc4): _LEN[op]=-1

class ClassFile:
    def __init__(self, data):
        try:
            self._parse(data)
        except (struct.error, IndexError, KeyError, UnicodeDecodeError, TypeError) as e:
            raise ClassError(str(e)) from e

    def _parse(self, d):
        if d[:4] != b"\xca\xfe\xba\xbe":
            raise ClassError("bad magic")
        self.major = struct.unpack(">H", d[6:8])[0]
        n = struct.unpack(">H", d[8:10])[0]
        p, i = 10, 1
        cp = self.cp = {}
        while i < n:
            t = d[p]
            if t == 1:
                l = struct.unpack(">H", d[p+1:p+3])[0]
                cp[i] = ("utf", d[p+3:p+3+l].decode("utf-8", "replace")); p += 3+l
            elif t == 3: cp[i] = ("int", struct.unpack(">i", d[p+1:p+5])[0]); p += 5
            elif t == 4: cp[i] = ("float", None); p += 5
            elif t in (5, 6): cp[i] = ("wide", None); p += 9; i += 1
            elif t == 7: cp[i] = ("class", struct.unpack(">H", d[p+1:p+3])[0]); p += 3
            elif t == 8: cp[i] = ("str", struct.unpack(">H", d[p+1:p+3])[0]); p += 3
            elif t in (9, 10, 11, 12): cp[i] = ({9:"field",10:"meth",11:"imeth",12:"nt"}[t],)+struct.unpack(">HH", d[p+1:p+5]); p += 5
            elif t == 15: cp[i] = ("handle", None); p += 4          # Java 7+ constants: lengths matter, contents are not used
            elif t in (16, 19, 20): cp[i] = ("other", None); p += 3
            elif t in (17, 18): cp[i] = ("dynamic", None); p += 5
            else: raise ClassError("constant tag %d" % t)
            i += 1
        self.access, this, sup, ni = struct.unpack(">HHHH", d[p:p+8]); p += 8
        self.name, self.super = self.cls(this), self.cls(sup) if sup else None
        self.interfaces = [self.cls(struct.unpack(">H", d[p+2*k:p+2*k+2])[0]) for k in range(ni)]; p += 2*ni
        self.fields, p = self._members(d, p)
        self.methods, p = self._members(d, p)

    def _members(self, d, p):
        out = []
        c = struct.unpack(">H", d[p:p+2])[0]; p += 2
        for _ in range(c):
            acc, nm, ds, na = struct.unpack(">HHHH", d[p:p+8]); p += 8
            code = b""
            for _ in range(na):
                an, al = struct.unpack(">HI", d[p:p+6]); p += 6
                if self.cp[an][1] == "Code":
                    cl = struct.unpack(">I", d[p+4:p+8])[0]; code = d[p+8:p+8+cl]
                p += al
            out.append((acc, self.cp[nm][1], self.cp[ds][1], code))
        return out, p

    def cls(self, i): return self.cp[self.cp[i][1]][1]
    def ref(self, i):
        e = self.cp[i]; nt = self.cp[e[2]]
        return self.cls(e[1]), self.cp[nt[1]][1], self.cp[nt[2]][1]
    @property
    def strings(self): return sorted({self.cp[v[1]][1] for v in self.cp.values() if v[0] == "str"})
    @property
    def classes(self): return sorted({self.cp[v[1]][1] for v in self.cp.values() if v[0] == "class"})
    @property
    def refs(self): return [self.ref(k) for k, v in self.cp.items() if v[0] in ("meth", "imeth", "field")]

    def ops(self, code):
        """Yield (mnemonic-ish tuple) for constants, calls and field access, in order."""
        p = 0
        while p < len(code):
            op = code[p]
            if 0x02 <= op <= 0x08: yield ("int", op-3)
            elif op == 0x10: yield ("int", struct.unpack(">b", code[p+1:p+2])[0])
            elif op == 0x11: yield ("int", struct.unpack(">h", code[p+1:p+3])[0])
            elif op in (0x12, 0x13):
                k = code[p+1] if op == 0x12 else struct.unpack(">H", code[p+1:p+3])[0]
                e = self.cp.get(k, ("?",))
                if e[0] == "int": yield ("int", e[1])
                elif e[0] == "str": yield ("str", self.cp[e[1]][1])
                else: yield ("other",)
            elif op == 0xbb: yield ("new", self.cls(struct.unpack(">H", code[p+1:p+3])[0]))
            elif op in (0xb2, 0xb3, 0xb4, 0xb5): yield ({0xb2:"getstatic",0xb3:"putstatic",0xb4:"getfield",0xb5:"putfield"}[op],)+self.ref(struct.unpack(">H", code[p+1:p+3])[0])
            elif op in (0xb6, 0xb7, 0xb8, 0xb9): yield ("call",)+self.ref(struct.unpack(">H", code[p+1:p+3])[0])
            elif op == 0x59: pass            # dup
            elif op == 0xac: yield ("ireturn",)
            elif op == 0xb0: yield ("areturn",)
            elif op == 0x60: yield ("iadd",)
            else: yield ("op", op)
            l = _LEN[op]
            if l >= 0: p += 1+l
            elif op == 0xc4: p += 6 if code[p+1] == 0x84 else 4
            else:
                q = (p+4) & ~3
                if op == 0xaa:
                    lo, hi = struct.unpack(">ii", code[q+4:q+12]); p = q+12+4*(hi-lo+1)
                else:
                    p = q+8+8*struct.unpack(">i", code[q+4:q+8])[0]
