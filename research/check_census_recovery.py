"""Small finite checks for census_recovery.tex, Python 3.10+, no dependencies.

The erasure decoders operate on surviving positive addresses. Exhaustive
enumeration elsewhere is used only to build small examples or audit answers.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import ceil
from random import Random


@lru_cache(None)
def field(q):
    """Tiny binary fields used by the checks, with fixed irreducible polynomials."""
    modulus = {4: 0b111, 8: 0b1011, 16: 0b10011, 32: 0b100101,
               64: 0b1000011, 128: 0b10000011}[q]

    def multiply(x, y):
        z = 0
        while y:
            if y & 1:
                z ^= x
            x <<= 1
            if x & q:
                x ^= modulus
            y >>= 1
        return z

    times = [[multiply(a, b) for b in range(q)] for a in range(q)]
    inv = [0] + [row.index(1) for row in times[1:]]
    return times, inv


def eval_bits(z, m, a, table):
    v = 0
    for j in reversed(range(m)):
        v = table[v][a] ^ ((z >> j) & 1)
    return v


def coordinate_rows(m, q):
    times, _ = field(q)
    for a, b in product(range(q), repeat=2):
        power, row = 1, 0
        for j in range(m):
            row |= ((power & b).bit_count() & 1) << j
            power = times[power][a]
        yield row


def decode_linear(equations, m):
    pivots = {}
    for row, bit in equations:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in pivots:
                pivots[pivot] = row, bit
                break
            r, u = pivots[pivot]
            row, bit = row ^ r, bit ^ u
        if not row and bit:
            return None
    if len(pivots) < m:
        return None
    z = 0
    for j in range(m):
        r, u = pivots[j]
        z |= (u ^ ((r & z).bit_count() & 1)) << j
    return z


def check_reports():
    rng = Random(20261229)
    total = comparisons = 0
    for m in range(2, 9):
        q = 1 << (2 * m - 1).bit_length()
        rows = list(coordinate_rows(m, q))
        J = len(rows)
        B = ceil(m / (m.bit_length() - 1))
        weights = [1 << (j // B) for j in range(m + 1)]
        C = [J * (2 * sum(weights[:k]) + weights[k]) for k in range(m + 1)]
        assert all(x < y for x, y in zip(C, C[1:]))
        reports = []
        for z in range(1 << m):
            k = z.bit_count()
            assert C[k] <= (4 * B + 1) * J * weights[k]
            bits = [(r & z).bit_count() & 1 for r in rows]
            if z:
                assert 4 * sum(bits) >= J
            # One bit per slot. Emit complete pairs below k and only the
            # true side at k. Repeated copies correspond to a single bit here.
            mask = (1 << (2 * k * J)) - 1
            for i, u in enumerate(bits):
                mask |= 1 << (2 * k * J + 2 * i + u)
            reports.append(mask)
            assert sum(weights[j] * ((mask >> (2 * J * j)) &
                       ((1 << (2 * J)) - 1)).bit_count()
                       for j in range(m + 1)) == C[k]
            loss = J // 4 - 1
            erased = set(rng.sample(range(J), loss))
            # Work even just below the distance limit in the informative layer.
            assert decode_linear(((r, bits[i]) for i, r in enumerate(rows)
                                  if i not in erased), m) == z
            total += 1
        for z, mask in enumerate(reports):
            for j in range(m):
                if not (z >> j) & 1:
                    assert mask & ~reports[z | (1 << j)] == 0
                    comparisons += 1
    return total, comparisons


def interpolation_polynomial(pairs, m, d, q):
    """Return a nonzero polynomial of weighted degree < d by elimination."""
    terms = [(i, j) for j in range((d - 1) // m + 1) for i in range(d - m * j)]
    times, inv = field(q)
    pivots = {}
    for x, y in pairs:
        xs = [1]
        ys = [1]
        for _ in range(d):
            xs.append(times[x][xs[-1]])
            ys.append(times[y][ys[-1]])
        row = [times[xs[i]][ys[j]] for i, j in terms]
        for h, a in enumerate(row):
            if a == 0:
                continue
            if h not in pivots:
                pivots[h] = [times[inv[a]][u] for u in row]
                break
            scaled = times[a]
            for k, v in enumerate(pivots[h]):
                row[k] ^= scaled[v]
    free = next(k for k in range(len(terms)) if k not in pivots)
    values = [0] * len(terms)
    values[free] = 1
    for h in sorted(pivots, reverse=True):
        for k in range(h + 1, len(terms)):
            values[h] ^= times[pivots[h][k]][values[k]]
    return {term: a for term, a in zip(terms, values) if a}


def strip(poly):
    shift = min(i for i, j in poly)
    return {(i - shift, j): a for (i, j), a in poly.items() if a}


def binary_roots(poly, m, prefix=0, level=0):
    """Extract only roots whose coefficients are binary, by Y = u + X Y'."""
    if level == m:
        if all(j > 0 for i, j in poly):
            yield prefix
        return
    for bit in (0, 1):
        child = {}
        for (i, j), a in poly.items():
            # For bit=1, odd binomial coefficients are submasks of j.
            h = j
            while True:
                term = (i + h, h)
                child[term] = child.get(term, 0) ^ a
                if not bit or h == 0:
                    break
                h = (h - 1) & j
        if child.get((0, 0), 0):
            continue
        yield from binary_roots(strip(child), m, prefix | (bit << level), level + 1)


def check_list():
    # Use actual retained row counts rather than the conservative worst-case
    # field-size requirement. Each selected row allows two candidate values.
    q, m = 32, 4
    times, _ = field(q)
    rng = Random(91229)
    count = 0
    for z in range(1 << m):
        for _ in range(3):
            pairs = []
            observed = []
            for a in rng.sample(range(q), 20):
                value = eval_bits(z, m, a, times)
                offset = rng.randrange(1, q)
                data = [(b, (value & b).bit_count() & 1)
                        for b in range(q) if not ((offset & b).bit_count() & 1)]
                candidates = [u for u in range(q)
                              if all(((u & b).bit_count() & 1) == bit for b, bit in data)]
                assert len(candidates) == 2
                pairs.extend((a, u) for u in candidates)
                observed.append((a, candidates))
            poly = strip(interpolation_polynomial(pairs, m, len(observed), q))
            roots = set(binary_roots(poly, m))
            ok = lambda y: all(eval_bits(y, m, a, times) in choices for a, choices in observed)
            expected = {y for y in range(1 << m) if ok(y)}
            assert {y for y in roots if ok(y)} == expected and z in expected
            count += 1
    return count


def check_tapes():
    # Stand-in finite decoder, including false proposals. Re-evaluate every
    # tape and maximize its realized report count as on page 7.
    runs = 0
    for m in range(1, 7):
        for z in range(1 << m):
            k = z.bit_count()
            oracle = lambda t: z & t
            true_lookup = [next((t for t in range(1 << m)
                                if oracle(t).bit_count() == h), None) for h in range(m + 1)]
            bad_lookup = [(3 * h + 2) % (1 << m) for h in range(m + 1)]
            realized = [(h, t) for table in (bad_lookup, true_lookup)
                        for h, t in enumerate(table) if t is not None and oracle(t).bit_count() == h]
            h, tape = max(realized)
            assert h == k and oracle(tape) == z
            runs += 1
    return runs


def check_joint_barrier():
    for r in (2, 3, 4, 5):
        q = 1 << r
        table, _ = field(q)
        support = Counter(a | (table[a][b] << r) | (table[table[a][b]][b] << (2*r))
                          for a, b in product(range(q), repeat=2))
        N = q**3
        f = set(support) | {t for t in range(N) if t.bit_count() <= r // 4}
        assert len(f) <= 2*q*q and ((q - 1) << r) not in f
        spectrum = [support[t] for t in range(N)]
        step = 1
        while step < N:
            for i in range(0, N, 2*step):
                for j in range(i, i+step):
                    a, b = spectrum[j], spectrum[j+step]
                    spectrum[j], spectrum[j+step] = a + b, a - b
            step *= 2
        assert spectrum[0] == q*q and max(map(abs, spectrum[1:])) <= 2*q


if __name__ == "__main__":
    print("Vectors decoded and monotonicity checks:", check_reports())
    print("Interpolation lists audited:", check_list())
    print("Finite tape maximizations:", check_tapes())
    check_joint_barrier()
    print("Bias and density checks passed for r = 2, 3, 4, 5")
