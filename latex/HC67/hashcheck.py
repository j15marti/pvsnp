"""Finite checks for quotient hashing in HC67. Run python3 hashcheck.py."""
from itertools import product

R = 3
N = 1 << R
SPACE = range(N)
NOISE = 1 << N  # independent constant term in a symbolic Boolean XOR


def cover(available):
    """Greedily square the uncovered fraction, with fixed tie breaking."""
    covered = set(available)
    basis = []
    while len(covered) < N:
        def extend(v):
            return covered | {x ^ v for x in covered}

        v = max(SPACE, key=lambda x: len(extend(x)))
        enlarged = extend(v)
        assert N * (N - len(enlarged)) <= (N - len(covered)) ** 2
        assert len(enlarged) > len(covered)
        basis.append(v)
        covered = enlarged
    return basis


def coordinates(basis):
    """Normalize T to a graph (Ru,u). The quotient of (p,u) is p XOR Ru."""
    rows = basis[:]
    free = []
    for bit in range(R):
        j = len(free)
        hit = next((i for i in range(j, len(rows)) if rows[i] >> bit & 1), None)
        if hit is None:
            continue
        rows[j], rows[hit] = rows[hit], rows[j]
        for i in range(len(rows)):
            if i != j and rows[i] >> bit & 1:
                rows[i] ^= rows[j]
        free.append(bit)
    assert len(free) == len(rows)
    pivots = [b for b in range(R) if b not in free]

    def pack(x, bits):
        return sum(((x >> b) & 1) << j for j, b in enumerate(bits))

    p = [pack(x, pivots) for x in SPACE]
    u = [pack(x, free) for x in SPACE]
    transform = []
    for a in range(1 << len(free)):
        row = 0
        for i, v in enumerate(rows):
            if a >> i & 1:
                row ^= v
        assert u[row] == a
        transform.append(p[row])
    label = [p[x] ^ transform[u[x]] for x in SPACE]
    assert all(label[v] == 0 for v in basis)
    assert len(set(zip(label, u))) == N
    return p, u, transform, label, len(pivots)


def check(available, q):
    basis = cover(available)
    assert len(basis) <= q + R.bit_length()
    p, u, transform, label, dim = coordinates(basis)
    size = 1 << dim
    representatives = {}
    for d in sorted(available):
        representatives.setdefault(label[d], d)
    assert set(representatives) == set(range(size))
    representatives[0] = 0
    masks = [((1 << q) - 1) << i & (size - 1) for i in range(0, dim, q)]
    # Only one representative per block pattern is needed at run time.
    lookup = [{w: representatives[w] for w in range(size) if w & ~mask == 0}
              for mask in masks]
    assert sum(map(len, lookup)) <= len(masks) * (1 << q)

    # Bit j of a noise mask flips the derivative at input j. The third
    # pattern gives identical errors for all directions (full dependence).
    patterns = [{d: 0 for d in available},
                {d: 1 << ((3 * d + 1) % N) for d in available},
                {d: 5 for d in available}]
    inputs = {(p[x], u[x]): x for x in SPACE}
    chosen = {d for bank in lookup for d in bank.values()}
    for noise in patterns:
        noise[0] = 0
        # Supply just the selected derivative circuits as tiny lookup
        # tables. Their entries are symbolic to cover every choice of f.
        circuits = {d: [(1 << z) ^ (1 << (z ^ d)) ^
                        (NOISE if noise[d] >> z & 1 else 0) for z in SPACE]
                    for d in chosen}
        max_bad = max(bin(v).count("1") for v in noise.values())
        errors = []
        for anchor in range(size):
            # Each symbol 1 << x stands for the unknown truth bit f(x).
            # Comparing linear forms verifies all 2^N Boolean tables at once.
            fiber = {u[x]: 1 << x for x in SPACE if label[x] == anchor}
            assert len(fiber) == 1 << len(basis)
            bad = 0
            for x in SPACE:
                displacement = label[x] ^ anchor
                steps = [bank[displacement & mask] for mask, bank in zip(masks, lookup)]
                current, previous, free_offset, prediction = x, 0, 0, 0
                for d, mask in zip(steps, masks):
                    # Parallel XORs of earlier free offsets determine this
                    # branch. Pivots are then constants or signed input bits.
                    now = u[x] ^ free_offset
                    fixed = anchor ^ transform[now]
                    signed = p[x] ^ transform[u[x]] ^ transform[now]
                    branch = (fixed & previous) | (signed & ~previous)
                    argument = inputs[branch, now]
                    assert current == argument
                    prediction ^= circuits[d][argument]
                    current ^= d
                    previous |= mask
                    free_offset ^= u[d]
                assert label[current] == anchor
                prediction ^= fiber[u[x] ^ free_offset]
                residual = prediction ^ (1 << x)
                assert residual in (0, NOISE)
                bad += residual == NOISE
            errors.append(bad)
        # Average over anchor fibers, then choose the best fixed anchor.
        assert sum(errors) <= size * len(masks) * max_bad
        assert min(errors) <= len(masks) * max_bad
    return len(patterns), bool(basis and len(masks) > 1)


def main():
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    cases = multiple = 0
    for bitmap, q in product(range(1, 1 << N), range(1, R + 1)):
        available = {d for d in SPACE if bitmap >> d & 1}
        if len(available) * (1 << q) < N:
            continue
        count, nontrivial = check(available, q)
        cases += count
        multiple += nontrivial
    assert multiple > 0
    print(f"Hash reconstruction PASS. All {(1 << N) - 1} nonempty direction sets, "
          f"{cases} eligible set/width/noise cases, all {1 << N} tables symbolically.")
    print(f"Nonzero kernel and multiple pivot blocks in {multiple} set/width cases.")


if __name__ == "__main__":
    main()
