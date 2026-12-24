"""Finite checks for the two-anchor selector bound. Run with Python 3.10+.

These are checks of identities and small restricted gadgets, not a test
of the asymptotic claim. Bit vectors and coefficient rows are integers.
"""
from itertools import combinations, product


def subspaces(n):
    """Every row-reduced basis once, with least significant bit first."""
    for d in range(n + 1):
        for pivots in combinations(range(n), d):
            slots = [(i, 1 << j) for i, p in enumerate(pivots)
                     for j in range(p + 1, n) if j not in pivots]
            for values in range(1 << len(slots)):
                rows = [1 << p for p in pivots]
                for j, (i, bit) in enumerate(slots):
                    if values >> j & 1:
                        rows[i] |= bit
                yield rows


def span(rows):
    points = [0]
    for row in rows:
        points += [v ^ row for v in points]
    return points


def links(w, c):
    """r=2, H={0}, U at 1,2,3. Inactive table at 4,5,6,7."""
    for i in range(2):
        a, b = w >> (4*i) & 3, w >> (4*i+2) & 3
        yield (i+1, (4 if c else i+2) ^ a, (i+2 if c else 4) ^ b)


def valid(w, c, enabled, y):
    """y is the bit mask of the eight data and inactive variables."""
    if enabled and not y & 2:  # force U_1
        return False
    if y & 240 or y & 1 and y & 8:  # inactive zeros, Z => not hole
        return False
    return all(not (y >> u & 1) or (y >> x & 1) or (y >> z & 1)
               for u, x, z in links(w, c))


def check_gadget():
    def fields(v):
        return sum(t << (9*i + 3*j)
                   for i, row in enumerate(links(v & 255, v >> 8))
                   for j, t in enumerate(row))

    diffs = [fields(0) ^ fields(1 << i) for i in range(9)]
    for v in range(512):
        # All raw link identifiers must be affine in the joint input.
        prediction = fields(0)
        for i, diff in enumerate(diffs):
            if v >> i & 1:
                prediction ^= diff
        assert prediction == fields(v)
        assert valid(v & 255, v >> 8, 0, 0)
    for c in (0, 1):
        assert [y for y in range(256) if valid(0, c, 1, y)] == [14]
    return 512


def check_filtration():
    # A subspace of dimension > 2k(h-1)=4 drops >2 somewhere
    # on imposing the two pairs in order. The chosen prefix has length i+1.
    total = large = 0
    seen = set()
    for basis in subspaces(8):
        total += 1
        if len(basis) <= 4:
            continue
        large += 1
        for i in (0, 1):
            block = [v for v in basis if 4*i <= (v & -v).bit_length()-1 < 4*i+4]
            if len(block) > 2:
                break
        assert len(block) > 2
        points = span(block)
        for c in (0, 1):
            offset = 4*i + 2*c
            projected = {w >> offset & 3 for w in points}
            if len(projected) == 4:
                break
        assert len(projected) == 4
        w = next(w for w in points if w >> offset & 3 == i+2)
        assert not w & ((1 << (4*i))-1)
        assert not valid(w, c, 1, 14)  # the frozen anchor answer fails
        assert valid(w, c, 1, (1 << (i+2))-1)  # hole and prefix true
        seen.add((i, c))
    assert total == 417199 and len(seen) == 4
    return total, large


def parity(x):
    return x.bit_count() & 1


def check_pivots():
    # Columns: p, q (free), c (anchor), e (enable), x, y, xy, one.
    # All operand pairs, including dependence on a retained old product.
    anchors = (136, 140)  # p=q=x=y=0, e=1, c=0 or 1
    words = [p | q << 1 | c << 2 | e << 3 | x << 4 | y << 5
             | (x & y) << 6 | 128 for p,q,c,e,x,y in product(range(2), repeat=6)]
    immediate = delayed = idle = 0
    for a, b in product(range(256), repeat=2):
        choices = [v for v in (a, b, a ^ b) if v & 3]
        if not choices:
            idle += 1
            continue
        v = min(choices, key=lambda u: bool(u & 4))
        bit = v & -v
        # Set v to its anchor interpolation. If delayed, the partner
        # must lose all free coefficients under this substitution too.
        rhs = (v & 4) | (parity(v & anchors[0]) << 7)
        relation = v ^ rhs
        assert all(parity(relation & u) == 0 for u in anchors)
        aa = a ^ (relation if a & bit else 0)
        bb = b ^ (relation if b & bit else 0)
        if rhs & 4:
            delayed += 1
            assert not (aa | bb) & 3
        else:
            immediate += 1
        # At c=0, e=0 the product must be affine in the allowed columns.
        val = rhs >> 7
        if v == a:
            reduced = bb if val else 0
        elif v == b:
            reduced = aa if val else 0
        else:
            reduced = 0 if val else aa
        assert not reduced & bit
        for u in words:
            if u & 12:
                continue
            z = u ^ (bit if parity(relation & u) else 0)
            assert not parity(relation & z)
            assert (parity(a & z) & parity(b & z)) == parity(reduced & u)
    assert immediate + delayed + idle == 65536 and delayed > 0
    return immediate, delayed, idle


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Affine address and disabled cases:", check_gadget())
    print("Subspaces and above-threshold subspaces:", *check_filtration())
    print("Immediate, delayed and idle gate pairs:", *check_pivots())
