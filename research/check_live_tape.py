"""Finite controls for live_tape.md. Python 3.10+, run with assertions."""
from itertools import combinations, product
from random import Random
from math import log2


def rank(rows):
    b = {}
    for x in rows:
        while x:
            p = x.bit_length()
            if p not in b:
                b[p] = x
                break
            x ^= b[p]
    return len(b)


def alternating():
    n = 6
    es = list(combinations(range(n), 2))
    joint = [es.index((i, i+1)) for i in range(0, n, 2)]
    fixed = [i for i in range(len(es)) if i not in joint]
    mx = 0
    for background in range(1 << len(fixed)):
        base = sum(((background >> i) & 1) << e for i, e in enumerate(fixed))
        total = 0
        for t in range(8):
            a = base | sum(((t >> i) & 1) << e for i, e in enumerate(joint))
            rows = [0]*n
            for s, (i, j) in enumerate(es):
                if a >> s & 1:
                    rows[i] ^= 1 << j
                    rows[j] ^= 1 << i
            r = rank(rows)
            assert r % 2 == 0
            total += 1 << (3-r//2)
        mx = max(mx, total)
    assert mx == 27
    return 1 << len(es)


def linear_masks(n):
    return [sum(((a & x).bit_count() % 2) << x for x in range(1 << n))
            for a in range(1 << n)]


def flat_checks():
    # Represent sets by bit masks on the 4-bit cube.
    lin = linear_masks(4)
    full = 65535
    affine = lin + [full ^ m for m in lin]
    flats = {full}
    for a in lin[1:]:
        flats |= {h & f for h in (a, full ^ a) for f in flats} - {0}
    assert len(flats) == 307
    target = (lin[1] & lin[2], lin[4] & lin[8])
    agree = {(full ^ target[0] ^ u) & (full ^ target[1] ^ v)
             for u, v in product(affine, repeat=2)}
    sharp = set()
    for f in flats:
        size = f.bit_count()
        d = max(0, size.bit_length()-3)
        best = max((a & f).bit_count() for a in agree)
        assert best*4**d <= size*3**d
        if best*4**d == size*3**d:
            sharp.add(d)
    assert sharp == {0,1,2}
    return len(flats)


def live():
    # All affine two-bit proposals on two pairs and two fair coin pins.
    lin = linear_masks(6)
    full = (1 << 64)-1
    affine = lin + [full ^ m for m in lin]
    target = (lin[1] & lin[2], lin[4] & lin[8])
    by_input = [sum(1 << (x + (r << 4)) for r in range(4)) for x in range(16)]
    def worst(a,b):
        s = (full ^ target[0] ^ a) & (full ^ target[1] ^ b)
        return min((s & f).bit_count() for f in by_input)
    assert max(worst(a,b) for a,b in product(affine,repeat=2)) == 1
    assert worst(target[0],lin[16]) == 2
    rng = Random(3881)
    for _ in range(10000):
        gate = rng.choice(affine) & rng.choice(affine)
        a,b = [rng.choice(affine) ^ rng.choice([0, gate]) for _ in range(2)]
        assert worst(a,b) <= 2
    return len(affine)**2


def memory():
    # A cut after one adaptive y probe. Emit this product early.
    # Retain s bits and allow R more z probes. Identity u=z here.
    n = 6
    mask = (1 << n)-1
    for s, r in product(range(n+1),range(3)):
        hits = 0
        for z,y in product(range(1 << n),repeat=2):
            # Read index j is recoverable from the stored prefix.
            if s < 2:
                j = 0
            else:
                j = z & 3
            early = (z & y) & (1 << j)
            known = (1 << s)-1
            for _ in range(r):
                avail = y & mask & ~known & ~(1 << j)
                known |= avail & -avail
            late = z & y & known & ~(1 << j)
            hits += ((early | late) == z & y)
        for k in (2,3,4,6):
            # Compare p^k <= 2^(S+kR+(k-1)h-n) (1+2^(1-k))^n, h=1.
            assert hits**k <= (1 << (n*k+s+k*r+k-1))*((1 << (k-1))+1)**n
    assert (.25+4/32+3/32-1+log2(1+2**-3))/4 < -.09


if __name__ == '__main__':
    print("Alternating matrices:", alternating())
    print("Affine flats:", flat_checks())
    print("Live affine circuits:", live())
    memory()
    print("U3881-U3884 checks passed")
