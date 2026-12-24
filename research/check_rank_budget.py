"""Small exact controls for rank_budget.md. Python 3.10 or later."""
from itertools import product, combinations
from math import comb
from random import Random


def check_forced_parity():
    # Eight assignment coordinates, width two, three address blocks.
    # We check the gadget with this fixed variable universe independently
    # of the length parameter, allowing room to pad to nine slots.
    t, a, k, R = 8, 1, 3, 2
    P = 1 << a
    blocks = 0
    for size in range(1, R+1):
        for support in combinations(range(t), size):
            z = support[0]
            for start in range(0, t, P):
                table = list(range(start, start+P))
                if z in table:
                    continue
                chosen = sorted(set(range(t)) - set(table) - set(support))[:k]
                assert len(chosen) == k
                chain = chosen + [z]
                parity_sum = 0
                for address in product(range(P), repeat=k):
                    seen = set()
                    for y in product(range(2), repeat=t):
                        if not y[chain[0]] or [y[p] for p in table] != [1, 0]:
                            continue
                        if any(y[p] for p in support[1:] if p not in table):
                            continue
                        if all((not y[chain[i]] or not y[table[u]] or y[chain[i+1]])
                               and (not y[z] or y[table[u]])
                               for i, u in enumerate(address)):
                            seen.add(sum(y[p] for p in support) % 2)
                    assert seen == {int(not any(address)) ^ int(start in support)}
                    parity_sum ^= next(iter(seen))
                assert parity_sum == 1  # top multilinear coefficient
                blocks += 1
    # A second example has two-bit addresses and two links.
    for aa in product(range(4), repeat=2):
        flags = set()
        for mid, z in product(range(2), repeat=2):
            if ((aa[0] != 0 or mid) and (not mid or aa[1] != 0 or z)
                    and (not z or not any(aa))):
                flags.add(z)
        assert flags == {int(not any(aa))}
    assert blocks == (t + comb(t, 2)) * 3
    return blocks


def check_product():
    # Product of three copies of a punctured two-bit cube. Each
    # local function is affine and any nonzero function has mass >=1/3.
    pts = list(product((0, 1, 2), repeat=3))
    tests = 0
    for d in (1, 2):
        monomials = []
        for pattern in product((0, 1, 2), repeat=3):
            if sum(bool(p) for p in pattern) <= d:
                monomials.append(sum(int(all(not p or p == x for p, x in zip(pattern, pt))) << i
                                     for i, pt in enumerate(pts)))
        value = 0
        smallest = len(pts)
        for i in range(1, 1 << len(monomials)):
            value ^= monomials[(i & -i).bit_length()-1]
            smallest = min(smallest, value.bit_count())
            tests += 1
        assert smallest == len(pts)//3**d
    return tests


def check_assignment_transport():
    # Two variables, two slots, arbitrary selected truth patterns.
    # Sign transport is an affine map of the planted assignment.
    tried = 0
    for indices in product(range(2), repeat=6):
        for p, q in product(range(1, 8), repeat=2):
            truth = p | q << 3
            signs = []
            for y in range(4):
                observed = sum(((y >> x) & 1) << j for j, x in enumerate(indices))
                s = observed ^ truth ^ 63
                assert (s ^ observed ^ 63) == truth
                signs.append(s)
            assert signs[0] ^ signs[1] ^ signs[2] ^ signs[3] == 0
            tried += 1
    return tried


def check_interpolation():
    # Exhaust dependencies among degree < D evaluation rows on four bits.
    n = 4
    trials = 0
    for d in range(1, n+1):
        monomials = [m for m in range(1 << n) if m.bit_count() < d]
        rows = [sum(int(m & x == m) << i for i, m in enumerate(monomials))
                for x in range(1 << n)]
        value = 0
        minimum = (1 << n) + 1
        for i in range(1, 1 << (1 << n)):
            value ^= rows[(i & -i).bit_length()-1]
            if value == 0:
                minimum = min(minimum, (i ^ (i >> 1)).bit_count())
            trials += 1
        assert minimum == 1 << d
    return trials


def check_budgets():
    # Integer log costs avoid floating point comparisons.
    tests = 0
    rng = Random(20261224)
    for increments in product(range(4), repeat=5):
        costs = [0]
        for inc in increments:
            costs.append(costs[-1]+inc)
        intervals = [(i, j, rng.randrange(costs[j]-costs[i]+1))
                     for j in range(1, 6) for i in range(j)]
        opt = [0]
        for j in range(1, 6):
            opt.append(max([opt[-1]]+[opt[i]+w for i, k, w in intervals if k == j]))
        assert all(opt[j]-opt[i] >= w for i, j, w in intervals)
        assert opt[-1] <= costs[-1]
        # Enumerate all compatible choices recursively, without caching.
        def brute(j):
            return max([0]+[w+brute(i) for i, k, w in intervals if k <= j])
        assert brute(5) == opt[-1]
        for widths in ((1, 1, 1, 1, 1), (5, 4, 3, 2, 1)):
            for numerator in (1, 2, 3, 4):
                bad = {j for i, j, w in intervals
                       if 2*w > numerator*sum(widths[i:j])}
                assert numerator*sum(widths[j-1] for j in bad) <= 2*costs[-1]
                tests += 1
    return tests


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print("Forced parity configurations", check_forced_parity())
    print("Product codewords", check_product())
    print("Assignment transport cases", check_assignment_transport())
    print("Interpolation tests", check_interpolation())
    print("Weighted interval tests", check_budgets())
