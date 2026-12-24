"""Finite controls for block_audit.md. Run with Python 3.10+ and assertions."""
from functools import lru_cache
from itertools import combinations
from random import Random


def parity(x):
    return x.bit_count() % 2


def bit(x, i):
    return (x >> i) & 1


def indices(mask):
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def combine(cols, mask):
    out = 0
    for i in indices(mask):
        out ^= cols[i]
    return out


def basis(columns):
    pivots = {}
    for i, v in enumerate(columns):
        coeff = 1 << i
        while v:
            top = v.bit_length() - 1
            if top not in pivots:
                pivots[top] = v, coeff
                break
            w, c = pivots[top]
            v ^= w
            coeff ^= c
    return pivots


def solve(pivots, v):
    coeff = 0
    while v:
        vec, c = pivots[v.bit_length() - 1]
        v ^= vec
        coeff ^= c
    return coeff


def check_common(rng, trials=256):
    # The low L coordinates are C. Other coordinates are controls,
    # constant one and then individual gate values in topological order.
    L, controls, K, n = 6, 3, 3, 1
    start = L + controls + 1
    tests = 0
    for _ in range(trials):
        gates = [(rng.getrandbits(start + i), rng.getrandbits(start + i))
                 for i in range(K)]
        outputs = [rng.getrandbits(start + K) for _ in range(n)]
        sub = [1 << i for i in range(start + K)]
        free = (1 << L) - 1
        for i, masks in enumerate(gates + [(m,) for m in outputs]):
            pivot = False
            for mask in masks:
                operand = combine(sub, mask)
                active = operand & free
                if active:
                    j = next(indices(active))
                    free ^= 1 << j
                    sub = [v ^ operand if bit(v, j) else v for v in sub]
                    pivot = True
                    break
            if pivot and i < K:
                sub[start + i] = 0

        W = [sum(parity(v & x) << i for i, v in enumerate(sub[:L]))
             for x in range(1 << L) if (x & free) == x]
        assert len(set(W)) == len(W) >= 2 ** (L - K - n)

        def evaluate(value):
            for i, (a, b) in enumerate(gates):
                value |= (parity(value & a) & parity(value & b)) << (start + i)
            return tuple(parity(value & m) for m in outputs)

        # Find a translate by exhaustive search, independently of the offsets.
        for u in range(1 << controls):
            ctl = ((1 << controls) | u) << L
            assert any(len({evaluate(ctl | (offset ^ w)) for w in W}) == 1
                       for offset in range(1 << L))
            tests += 1
    return tests


def check_projections():
    # Enumerate the subspaces of 2 x 2 binary matrices.
    spaces = {frozenset([0])}
    for v in range(1, 16):
        spaces |= {w | frozenset(x ^ v for x in w) for w in spaces}
    assert len(spaces) == 67
    good = 0
    for W in spaces:
        dims = []
        for v in range(4):
            image = {parity(v & c) | (parity(v & (c >> 2)) << 1) for c in W}
            dims.append(len(image).bit_length() - 1)
            if len(image) == 4:
                # J stacks the two identity rows over their XOR.
                for offset in range(8):
                    vals = [offset ^ x ^ (parity(x) << 2) for x in image]
                    for i, j in combinations(range(3), 2):
                        assert len({(bit(y, i), bit(y, j)) for y in vals}) == 4
                        good += 1
        assert len(W) <= 1 << (dims[1] + dims[2])
    return len(spaces), good


def check_candidate(B, R, switch, c, C, rng):
    # Test the algebra of the YES subcube, with three guard bits,
    # one protected coordinate and an injective unprotected output map.
    q, D, n = R * R, B * R * R, B * R
    F = 3
    Hbits = (1 << F) - 1
    prep = F - 1 + 2 * n + 1
    T = prep + D + 1
    A = [(1 << (prep + k)) ^ rng.getrandbits(prep) for k in range(D)]
    P = rng.getrandbits(T - 1) | 1
    groups = [k // q for k in range(D)]
    X = [F + groups[k] * R + (k % q) // R for k in range(D)]
    Y = [F + n + groups[k] * R + k % R for k in range(D)]
    r, s = F + 2 * n, F + 2 * n + 1
    inputs = s + 1

    def evaluate(v):
        H = int(v & Hbits == Hbits)
        pre = sum(int(v & ((1 << i) - 1) == (1 << i) - 1) << (i - 2)
                  for i in range(2, F + 1))
        if H:
            pre |= ((v >> F) & ((1 << (2 * n)) - 1)) << (F - 1)
        Q = bit(v, r) & bit(v, s)
        pre |= Q << (prep - 1)
        g = 0
        for k in range(D):
            left = bit(c, k) ^ (H & bit(v, X[k])) ^ parity(C[k] & g)
            right = bit(switch, groups[k]) ^ (H & bit(v, Y[k]))
            g |= (left & right) << k
        Ag = combine(A, g)
        w = (1 ^ H) & (Q ^ parity(P & Ag))
        return (pre ^ Ag) | ((H ^ w) << (T - 1))

    probes = {0, Hbits, (1 << r) | (1 << s), Hbits | (1 << r) | (1 << s)}
    probes.update(1 << i for i in range(inputs))
    probes.update((1 << i) - 1 for i in range(2, F + 1))
    probes.update(Hbits | (1 << i) for i in range(F, inputs))
    probes.update(Hbits | (1 << X[k]) | (1 << Y[k]) for k in range(D))
    rows = [1 | (v << 1) | (evaluate(v) << (inputs + 1)) for v in probes]
    assert len(basis(rows)) == 1 + inputs + T

    @lru_cache(None)
    def coeff(mask):
        # On H=1, A0 embeds the prep values in the low output coordinates.
        v = mask
        out = 0
        while True:
            unprotected = evaluate(Hbits | v) & ((1 << (T - 1)) - 1)
            known = (1 << (F - 1)) - 1
            known |= (v >> F) << (F - 1)
            out ^= unprotected ^ known
            if not v:
                return out
            v = (v - 1) & mask

    mix = [(1 << X[k]) | (1 << Y[k]) for k in range(D)]
    Aprime = [coeff(mask) for mask in mix]
    pivots = basis(Aprime)
    assert len(pivots) == D

    @lru_cache(None)
    def z(mask):
        return solve(pivots, coeff(mask))

    mhat = sum(bit(z(1 << X[k]), k) << k for k in range(D))
    assert mhat == sum(bit(switch, groups[k]) << k for k in range(D))
    E = [sum(bit(z(mix[j] | (1 << Y[k])), k) << j
             for j in range(groups[k] * q)) for k in range(D)]
    chat = sum((bit(z(1 << Y[k]), k) ^ parity(E[k] & z(0))) << k for k in range(D))
    assert chat == c
    Chat = []
    for e in E:
        Chat.append(e ^ combine(Chat, e & mhat))
    assert Chat == C
    Ahat = [Aprime[j] ^ combine(Aprime, mhat & sum(bit(Chat[i], j) << i
                                                    for i in range(D)))
            for j in range(D)]
    assert Ahat == A


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    rng = Random(20261224)
    print("Common-space control settings", check_common(rng))
    spaces, patterns = check_projections()
    print("Matrix subspaces", spaces)
    print("Two-coordinate projections", patterns)
    checked = 0
    # Exhaust all switches, constants and lower-triangular C for B=3, R=1.
    for m in range(8):
        for c in range(8):
            for a in range(8):
                check_candidate(3, 1, m, c, [0, a & 1, a >> 1], rng)
                checked += 1
    # Include nontrivial within-block indices and multi-step interactions.
    for B, R in [(3, 2), (4, 2), (3, 3)]:
        q = R * R
        for _ in range(64):
            C = [rng.getrandbits((k // q) * q) for k in range(B * q)]
            check_candidate(B, R, rng.getrandbits(B), rng.getrandbits(B * q), C, rng)
            checked += 1
    print("Candidate rank and full recovery checks", checked)


if __name__ == "__main__":
    main()
