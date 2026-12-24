"""Finite controls for many_choices.md. Run with assertions enabled, Python 3.10+."""
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(12242026)


def beta(q, a):
    rho = Fraction(1, (1 << a) - 1)
    def B(t):
        return (1 + (t-1)*(1+(t-1)*rho)/t)/t
    return min(B(2), B(1 << (q.bit_length()-1)))


def example():
    k, b, L = 1024, 52, 8192
    Q = 1 + (k+b-1)//b
    a = Q.bit_length()
    def possible(j):
        return any(L**(q-1)*beta(q, a)**j >= 1 for q in range(2, Q+1))
    assert possible(94) and not possible(95)
    assert (k-b-a+1)*(k-94) == 900240


def parity(x):
    return x.bit_count() & 1


def char_test():
    # Full local character check for 4 choices, 3 bits per private space.
    # Enumerate actual nonzero directions when calculating row means.
    totals = [sum((-1)**parity(x & m) for x in range(1, 8)) for m in range(8)]
    count = 0
    for mask in product(range(8), repeat=4):
        for c in (1, 2, 3):
            value = 0
            for y in range(4):
                v = (-1)**parity(c & y)
                for i in range(4):
                    if i != y:
                        v *= totals[mask[i]]
                value += v
            assert abs(value) <= 7**3 + 3*7**2
            count += 1
    return count


# An affine expression is a bitset over 1, raw pins and named product outputs.
# Keep original gate numbers, including when a gate has been removed.
def evaluate(gates, raw):
    x = raw | 1
    for g, (l, r) in gates.items():
        x |= (parity(x & l) & parity(x & r))*g
    return x


def subst(z, bit, val):
    return z ^ bit ^ val if z & bit else z


def expand(f, labels):
    for g, h in labels.items():
        f = subst(f, g, h)
    return f


def linearize(gates, free):
    A, labels = [], {}
    for g, (l, r) in gates.items():
        u, v = expand(l, labels), expand(r, labels)
        A.append(u & free)
        labels[g] = v if u & 1 else 0
    return A, labels


def columns(A, row):
    # An independent column set and null vectors, by elimination.
    base, cols, ker = {}, [], []
    for bit in row:
        col = sum(1 << i for i, f in enumerate(A) if bit & f)
        x = bit
        while col:
            j = col.bit_length()
            if j not in base:
                base[j] = col, x
                cols.append(bit)
                break
            c, v = base[j]
            col ^= c
            x ^= v
        if not col:
            ker.append(x)
    return cols, ker


def trial(r, sizes, n, old, direct=False):
    rows, groups, pos = [], [], 1 + old
    for s in sizes:
        group = []
        for _ in range(s):
            group.append(len(rows))
            rows.append([1 << (pos+j) for j in range(r)])
            pos += r
        groups.append(group)
    assert sum(s-1 for s in sizes) == r+len(sizes)
    p = r - max(sizes).bit_length() + 1
    gates = {1 << j: (rng.getrandbits(j), rng.getrandbits(j))
             for j in range(pos, pos+n)}
    if direct:
        # Four pivots in the first row of each group. Mixed second operands
        # include earlier products, producing shared nonlinear feedback.
        for j, g in enumerate(gates):
            row = rows[groups[j//p][0]]
            gates[g] = (row[j%p] | rng.randrange(2), gates[g][1])
    original = gates.copy()
    # Two masks, only the option-membership coordinates are needed.
    outs = [rng.getrandbits(pos+n) for _ in range(2*len(rows))]
    initial = outs[:]
    rec = [1 << j for j in range(1, pos)]

    def replace(bit, value):
        nonlocal gates, rec, outs
        def sub(z):
            return subst(z, bit, value)
        gates = {g: (sub(l), sub(h)) for g, (l, h) in gates.items()}
        rec = list(map(sub, rec))
        outs = list(map(sub, outs))

    dropped = []
    while True:
        for group in groups:
            if len(group) == 1:
                for bit in rows[group[0]]:
                    replace(bit, 0)
        active = [i for group in groups if len(group)>1 for i in group]
        free = sum(sum(rows[i]) for i in active)
        A, labels = linearize(gates, free)
        choice = None
        for i in active:
            cols, _ = columns(A, rows[i])
            if len(cols) >= p:
                choice = i, cols[:p]
                break
        if choice is None:
            break
        i, cols = choice
        movable = sum(cols)
        anchor = evaluate(gates, 0)
        before = len(gates)
        for g in list(gates):
            l, h = gates[g]
            u, v = (l, h) if l & movable else (h, l)
            if not (u & movable):
                continue
            bit = (u & movable) & -(u & movable)
            c = parity(u & anchor)
            del gates[g]
            replace(bit, u ^ bit ^ c)
            replace(g, subst(v, bit, u ^ bit ^ c) if c else 0)
            movable ^= bit
        assert movable == 0 and before-len(gates) == p
        for j, bit in enumerate(x for x in rows[i] if x not in cols):
            replace(bit, int(j == 0))
        next(group for group in groups if i in group).remove(i)
        dropped.append(i)

    filt = {i: columns(A, rows[i])[1] for i in active}
    assert all(len(ker) >= r-p+1 for ker in filt.values())
    seen = set()
    for rep in range(32):
        winners = {rng.choice(group) for group in groups}
        raw = 0
        for i in active:
            if i not in winners:
                v = rng.randrange(1, 1 << len(filt[i]))
                for j, delta in enumerate(filt[i]):
                    if v >> j & 1:
                        raw ^= delta
        assert not any(parity(raw & f) for f in A)
        at_anchor = evaluate(gates, raw)
        assert all(bool(at_anchor & g) == bool(parity(h & (raw | 1)))
                   for g, h in labels.items())
        background = (rep % (1 << old)) << 1
        x = evaluate(gates, raw | background)
        restored = sum(parity(x & f) << j for j, f in enumerate(rec, 1))
        assert (restored & ((1 << (old+1))-2)) == background
        assert {i for i, row in enumerate(rows) if not restored & sum(row)} == winners
        y = evaluate(original, restored)
        assert all(parity(x & v)==parity(y & w) for v, w in zip(outs, initial))
        seen.add(restored)
    if direct:
        assert n == 12 and len(dropped) == 3 and not gates
        assert all(len(group) == 3 for group in groups)
        # Predict a binary choice in each group from arbitrary shared wires.
        # Grant a syntactically legal option at each group for either bit.
        # The first deleted option and the third survivor must stay dirty.
        markers = [0, 1, 2, 3, 4, 5]
        def hits(mask, exps, y):
            return any(tuple(parity(mask & exps[j]) for j in markers[i:i+3]) == y
                       for i in (0, 3))
        for ybits in product((0, 1), repeat=3):
            # Pick which of the two surviving choices must be selected.
            directions = []
            fixed = 0
            for group, win in zip(groups, ybits):
                fixed |= filt[group[2]][0]
                basis = filt[group[1-win]][:3]
                row_values = [0]
                for bit in basis:
                    row_values += [u ^ bit for u in row_values]
                directions.append(row_values[1:])
            for changes in product(*directions):
                raw = fixed | sum(changes)
                x = evaluate(gates, raw)
                if not hits(x, outs, ybits):
                    restored = sum(parity(x & f) << j for j, f in enumerate(rec, 1))
                    winner_ids = {g[j] for g, j in zip(groups, ybits)}
                    assert {i for i, row in enumerate(rows) if not restored & sum(row)} == winner_ids
                    assert not hits(evaluate(original, restored), initial, ybits)
                    return True
        raise AssertionError("No common failure")
    return len(dropped), len(seen)


def multiply(x, y):
    # GF(16), modulus X^4 + X + 1.
    out = 0
    while y:
        if y & 1:
            out ^= x
        x <<= 1
        if x & 16:
            x ^= 19
        y >>= 1
    return out


def cover():
    # r=2, b=2, k=4. Two groups of three. Use GF(16).
    # This field is smaller than the general recipe but 4*(r-1) <= 16/4.
    assert all({multiply(x, y) for y in range(16)} == set(range(16))
               for x in range(1, 16))
    cases = [g for g in product(range(4), repeat=3) if 0 in g]
    worst, count = 0, 0
    for pair in product(cases, repeat=2):
        failures = 0
        for s in range(16):
            def chosen(g):
                return next(x for x in g if ((x & 1) ^ multiply(s, x >> 1)) == 0)
            failures += int(any(chosen(g) for g in pair))
        worst = max(worst, failures)
        count += 1
    assert worst == 2
    return count, worst


if __name__ == "__main__":
    example()
    print("Fourier tests:", char_test())
    data = [trial(r, sizes, n, 4)
            for r, sizes in [(3, [4, 3]), (4, [4, 4]), (5, [5, 4])]
            for n in range(0, 25) for _ in range(4)]
    print("Circuits, deletions, reconstruction checks:",
          len(data), sum(x for x, _ in data), 32*len(data))
    assert all(trial(6, [4, 4, 4], 12, 0, True) for _ in range(100))
    print("Direct joint failures on original two-answer circuits: 100")
    print("Separate list inputs, worst misses out of 16:", cover())
