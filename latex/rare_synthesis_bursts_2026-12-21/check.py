#!/usr/bin/env python3
"""Finite controls, not a proof of any streaming lower bound."""
from itertools import product
from random import Random

def rank_checks():
    checks = runs = worst = 0
    # Every nonempty family of 3-output-bit strings, all 8 target strings,
    # including NO streams. Test every admitted pivot's actual successor.
    tables = tuple(product((0, 1), repeat=3))
    for mask in range(1, 1 << len(tables)):
        family = tuple(t for j, t in enumerate(tables) if (mask >> j) & 1)
        for target in tables:
            def explore(v, pos, updates):
                nonlocal checks, runs, worst
                if not v:
                    assert target not in family
                    runs += 1
                    worst = max(worst, updates)
                    return
                m = len(v)
                # Include all pivots that could be admitted by any legal estimates.
                pivots = [d for j, d in enumerate(v)
                          if 150 * max(j, m - j - 1) <= 121 * m]
                assert pivots
                for d in pivots:
                    first = next((i for i in range(pos, 3)
                                  if d[i] != target[i]), None)
                    if first is None:
                        assert target in family
                        runs += 1
                        worst = max(worst, updates)
                        continue
                    v2 = tuple(c for c in v if c[:first+1] == target[:first+1])
                    assert 150 * len(v2) <= 121 * m
                    assert all(c[:first] == d[:first] for c in v2)
                    assert all((c > d) == (target[first] > d[first]) for c in v2)
                    checks += 1
                    explore(v2, first + 1, updates + 1)
            explore(family, 0, 0)
    return checks, runs, worst

class Packed:
    def __init__(self, bits, w):
        self.w = w
        self.mask = (1 << w) - 1
        self.words = [0] * ((bits + w - 1) // w)
    def get(self, off, length):
        q, r = divmod(off, self.w)
        v = self.words[q] >> r
        if r + length > self.w:
            v |= self.words[q + 1] << (self.w - r)
        return v & ((1 << length) - 1)
    def put(self, off, length, value):
        q, r = divmod(off, self.w)
        mask = (1 << length) - 1
        value &= mask
        low_mask = (mask << r) & self.mask
        self.words[q] = ((self.words[q] & ~low_mask) |
                         ((value << r) & self.mask))
        if r + length > self.w:
            high_mask = mask >> (self.w - r)
            self.words[q+1] = ((self.words[q+1] & ~high_mask) |
                               (value >> (self.w - r)))
        assert 0 <= self.words[q] <= self.mask

def op_vec(op, a, b, mask):
    ans = 0
    for j, v in enumerate((~a & ~b, ~a & b, a & ~b, a & b)):
        if op >> j & 1:
            ans |= v
    return ans & mask

def packed_checks():
    rng = Random(20261221)
    lanes_checked = 0
    for n in (4, 9, 17, 33, 65, 129, 257, 513, 1025):
        h = (n+1).bit_length()
        s = (11*n + 10*h - 1) // (10*h)
        p = 4*h
        B = 1 << (s.bit_length()-1)
        w = 1 << (n+1).bit_length()
        ell = (n+p+1).bit_length()
        stride = 4 + 3*ell
        mask = (1 << B)-1
        for _ in range(25):
            base = rng.randrange(1 << (n - (B.bit_length()-1))) * B
            code = Packed(s*stride, w)
            regs = Packed(p*B, w)
            ins = []
            for j in range(s):
                op = rng.randrange(16)
                d = rng.randrange(p)
                a, b = (rng.randrange(n+p+2) for _ in range(2))
                packed = op | (d << 4) | (a << (4+ell)) | (b << (4+2*ell))
                # An instruction may exceed one word at tiny n. Decode per field.
                for offset, length, val in ((0,4,op),(4,ell,d),
                    (4+ell,ell,a),(4+2*ell,ell,b)):
                    code.put(j*stride+offset,length,val)
                ins.append((op,d,a,b))
            lo = B.bit_length()-1
            presets = Packed(max(1, lo*B), w)
            for k in range(lo):
                presets.put(k*B,B,sum(((i>>k)&1)<<i for i in range(B)))
            def vec(k):
                if k < n:
                    return presets.get(k*B,B) if k<lo else (mask if base>>k&1 else 0)
                if k < n+2:
                    return mask if k==n+1 else 0
                return regs.get((k-n-2)*B,B)
            for j, item in enumerate(ins):
                op,d,a,b = [code.get(j*stride+o,l) for o,l in
                            ((0,4),(4,ell),(4+ell,ell),(4+2*ell,ell))]
                assert (op,d,a,b)==item
                regs.put(d*B,B,op_vec(op,vec(a),vec(b),mask))
            for i in range(B):
                scalar = [(base+i)>>k&1 for k in range(n)] + [0,1] + [0]*p
                for op,d,a,b in ins:
                    scalar[n+2+d] = (op>>(2*scalar[a]+scalar[b]))&1
                for j in range(p):
                    assert (regs.get(j*B,B)>>i)&1 == scalar[n+2+j]
                    lanes_checked += 1
    return lanes_checked

if __name__ == "__main__":
    checks, runs, worst = rank_checks()
    print(f"Rank transitions checked: {checks}; terminal paths: {runs}; max mismatch depth: {worst}")
    print(f"Packed register-lane checks: {packed_checks()}")
    print("All finite checks passed. No asymptotic lower bound inferred.")
