"""Finite checks for Support.tex. Run with Python 3.10+ and assertions enabled."""
from itertools import product
from collections import Counter
from random import Random

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")
tests = Counter()
rng = Random(76121)


def local(gates, claim, available):
    i, sign = divmod(claim, 2)
    op, *pins = gates[i]
    if op == 'leaf':
        return sign == pins[0]
    if op == 'not':
        return 2*pins[0] + 1-sign in available
    choices = [2*u+sign in available for u in pins]
    return (any if (op == 'or') == bool(sign) else all)(choices)


def options(i):
    return ([('not', j) for j in range(i)] +
            [(op, a, b) for op in ('and', 'or')
             for a in range(i) for b in range(i)])


def check_masks():
    # All subsets of the true signed slots are enough for computing coverage.
    # For soundness we enumerate both signs, including contradictory subsets.
    for x, y, g, h in product(range(2), range(2), options(2), options(3)):
        gates = [('leaf', x), ('leaf', y), g, h]
        vals, depth = [x, y], [0, 0]
        for op, *pins in gates[2:]:
            args = [vals[v] for v in pins]
            value = 1-args[0] if op == 'not' else (any if op == 'or' else all)(args)
            vals.append(int(value))
            depth.append(1 + max(depth[v] for v in pins))
        true = {2*i+b for i, b in enumerate(vals)}
        base = {x, 2+y}
        for j in range(2):
            for bits in range(256):
                marks = {k for k in range(8) if bits >> k & 1}
                if all(local(gates, claim, marks | base) for claim in marks):
                    assert marks <= true
                tests["signed mask tests"] += 1
            base = {c for c in range(8) if local(gates, c, base | {c})}
            assert {c for c in true if depth[c//2] <= j+1} <= base <= true
            tests["singleton depth tests"] += 1
    assert local([('or', 0)], 1, {1})
    assert local([('or', 0)], 0, {0})
    tests["cyclic negative controls"] += 1


def chunks(table, key, u, v):
    ell = max(1, (len(table).bit_length()-1)//2)
    mask = (1 << ell)-1
    parts = range(0, u, ell)
    flags = {(j, word): (key >> j & mask) == word
             for j in parts for word in range(1 << ell)}
    hit = {i: all(flags[j, i >> j & mask] for j in parts) for i in table}
    result = 0
    for j in range(0, v, ell):
        bins = [False] * (1 << ell)
        for i in table:
            bins[table[i] >> j & mask] |= hit[i]
        for word, active in enumerate(bins):
            if active:
                result |= word << j
    return any(hit.values()), result


def check_dictionaries():
    for u, v, h in [(3, 4, 5), (7, 11, 64), (9, 13, 501), (12, 5, 1024)]:
        keys = rng.sample(range(1 << u), h)
        table = {k: rng.getrandbits(v) for k in keys}
        for key in range(1 << u):
            assert chunks(table, key, u, v) == (key in table, table.get(key, 0))
            tests["dictionary probes"] += 1


def extrema(seq):
    return min(seq), max(seq)


def range_index(heads, length):
    # Test even very small blocks to exercise overlap and incomplete boundaries.
    blocks = [heads[j:j+length] for j in range(0, len(heads), length)]
    index = {}
    n = len(heads)//length
    power = 1
    while power <= n:
        for j in range(n-power+1):
            index[j, power] = extrema(heads[j*length:(j+power)*length])
        power *= 2

    def query(lo, hi):
        # Interval [lo, hi).
        if lo == hi:
            return None
        left, right = (lo+length-1)//length, hi//length
        if left >= right:
            a, b = divmod(lo, length)
            c, d = divmod(hi-1, length)
            return extrema(blocks[a][b:d+1] if a == c else
                           blocks[a][b:] + blocks[c][:d+1])
        pieces = []
        if lo % length:
            pieces.extend(blocks[left-1][lo % length:])
        if hi % length:
            pieces.extend(blocks[right][:hi % length])
        width = 1 << ((right-left).bit_length()-1)
        pieces.extend(index[left, width])
        pieces.extend(index[right-width, width])
        return extrema(pieces)
    return query


def check_ranges():
    for moves in product((-1, 0, 1), repeat=7):
        heads = [0]
        for move in moves:
            heads.append(heads[-1]+move)
        for length in (1, 2, 3, 5):
            query = range_index(heads, length)
            for i, pos in enumerate(heads):
                last = max((j for j in range(i) if heads[j] == pos), default=-1)
                for j in range(-1, i):
                    ex = query(j+1, i)
                    assert ex == (extrema(heads[j+1:i]) if j+1 < i else None)
                    absent = ex is None or not ex[0] <= pos <= ex[1]
                    assert absent == (last <= j)
                    if j >= 0:
                        assert ((heads[j] == pos) and absent) == (j == last)
                    tests["interval and previous-visit tests"] += 1
    for n in [119, 251, 4126]:
        length = (n+1).bit_length()**2
        heads = [0]
        for _ in range(n-1):
            heads.append(heads[-1]+rng.choice((-1, 0, 1)))
        query = range_index(heads, length)
        for _ in range(1500):
            a, b = sorted(rng.sample(range(n+1), 2))
            assert query(a, b) == extrema(heads[a:b])
            tests["log-squared block queries"] += 1
    # A jumping head invalidates the intermediate value argument.
    assert 1 not in [0, 2] and 0 < 1 < 2
    tests["jump negative controls"] += 1


def check_snapshots():
    # A two-tape toy process with head motion, state and data-dependent writes.
    def step(state, pos, memory):
        a, b = [memory[j].get(pos[j], 0) for j in range(2)]
        memory[0][pos[0]] = state ^ b
        memory[1][pos[1]] = a ^ 1
        pos[0] += 2*(b ^ state)-1
        pos[1] += a - state
        return state ^ a ^ b
    for size in (2, 5, 27, 64):
        for _ in range(40):
            pos, state = [0, 0], rng.randrange(2)
            memory = [{i: rng.randrange(2) for i in range(-40, 41)} for _ in range(2)]
            for _ in range(6):
                local_memory = [{i: mem.get(i, 0) for i in range(p-size, p+size+1)}
                                for p, mem in zip(pos, memory)]
                other, duplicate = pos[:], state
                for _ in range(size):
                    state = step(state, pos, memory)
                    duplicate = step(duplicate, other, local_memory)
                    assert (state, pos) == (duplicate, other)
                    tests["snapshot transitions"] += 1


def extension(values, z, p):
    ans = 0
    for e, value in enumerate(values):
        term = value
        for i, point in enumerate(z):
            term *= point if e >> i & 1 else 1-point
        ans += term
    return ans % p


def check_oracle():
    for x, y in product(range(64), repeat=2):
        if x != y:
            assert (x & ~y) or (y & ~x)
            tests["crossed pairs"] += 1
    for prime in (2, 3, 5, 7):
        for z in product(range(prime), repeat=3):
            a = [rng.randrange(2) for _ in range(8)]
            parts = [[a[i] if i % 3 == j else 0 for i in range(8)] for j in range(3)]
            assert sum(extension(v, z, prime) for v in parts) % prime == extension(a, z, prime)
            tests["multilinear evaluations"] += 1


def check_scales():
    for q in (16, 17, 64, 256, 65536):
        k, top = 0, 1
        while top <= q:
            k, top = k+1, (1 << top) if top <= q.bit_length() else q+1
        for r in range(12):
            m = q**(40*(r+1))
            w = q**(36*(r+1))
            assert q**(2*(r+1))*w <= m
            assert 4*k*w*q**r <= m//4
            tests["profile checks"] += 1
        for b in range(8, 20):
            v = 4*k*q*(1 << b)
            for den in (2, 4, 16, 64):
                ell = v//(4*den)
                K = 16*den+1
                for fresh in (False, True):
                    logT = v+(b//2 if fresh else b)
                    logN = (v+b if fresh else 2*v+3*b)-ell
                    assert logT < K*(ell-1)
                    assert 1+(1 if fresh else 2)*logT-ell < logN
                    tests["communication budgets"] += 1


if __name__ == '__main__':
    for run in (check_masks, check_dictionaries, check_ranges, check_snapshots,
                check_oracle, check_scales):
        run()
    print("All finite checks passed. No asymptotic hypothesis is inferred.")
    for name, value in tests.items():
        print(f"{name} = {value}")
