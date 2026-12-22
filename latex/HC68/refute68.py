"""Tiny Boolean ratchet controls. Run with Python 3.10+ and assertions enabled.

Each sign vector x supplies clauses on z_0,...,z_n. Integer variable j+1
denotes z_j, which occupies bit j in an assignment. Inputs x_1,...,x_n
occupy bits 0 through n-1. This script checks finite identities only.
"""

from itertools import product


def prefix_word(n, x):
    """The unique witness as an integer, including the zero initial bit."""
    y = 0
    parity = 0
    for i in range(n):
        parity ^= (x >> i) & 1
        y |= parity << (i + 1)
    return y


def chain(n, x):
    """Width-three encoding by literal repetition, with one unit pin."""
    clauses = [(-1, -1, -1)]
    for i in range(1, n + 1):
        a = i
        b = -(i + 1) if (x >> (i - 1)) & 1 else i + 1
        # z_(i-1) equals the signed z_i.
        clauses.extend([(-a, b, b), (a, -b, -b)])
    return clauses


def valid(clauses, word):
    return all(any(bool((word >> (abs(t) - 1)) & 1) == (t > 0)
                   for t in clause) for clause in clauses)


def validate_chains():
    count = 0
    for n in range(1, 7):
        for x in range(1 << n):
            h = chain(n, x)
            assert len(h) == 2 * n + 1 and all(len(c) == 3 for c in h)
            answers = [z for z in range(1 << (n + 1)) if valid(h, z)]
            assert answers == [prefix_word(n, x)]
            assert answers[0] >> n == x.bit_count() % 2
            count += 1
    return count


def candidate_bank(n, x, b, cut):
    """Two maps share b joint cut bits. Remaining inputs are local literals."""
    assert 0 <= b <= n and 0 <= cut < (1 << b)
    upper = ((1 << n) - 1) ^ ((1 << b) - 1)
    first = cut | (upper & x)
    second = first ^ (upper & (x << 1))
    return first << 1, second << 1


def build_index(n, b):
    """Enumerate every candidate and cut, including inconsistent cut guesses."""
    hits = {}
    trials = 0
    for x in range(1 << n):
        h = chain(n, x)
        passing = []
        for cut in range(1 << b):
            for j, z in enumerate(candidate_bank(n, x, b, cut)):
                if valid(h, z):
                    assert z == prefix_word(n, x)
                    passing.append((cut, j))
                trials += 1
        if passing:
            hits[x] = passing
    return hits, trials


def cover(domain, hits, shifts):
    """Cover the face by translations. Use a deterministic greedy choice."""
    remaining = set(domain)
    chosen = []
    total, good = len(domain), len(hits)
    assert 0 < good <= total
    while remaining:
        v = max(shifts, key=lambda w: sum((x ^ w) in hits for x in remaining))
        old = len(remaining)
        remaining = {x for x in remaining if x ^ v not in hits}
        assert len(remaining) * total <= old * (total - good)
        chosen.append(v)
    # l+1 = bit_length(2^l), so this charges ceil((l+1)/density).
    assert len(chosen) <= (total.bit_length() * total + good - 1) // good
    return chosen


def test_faces(n, b, hits):
    """Check arbitrary coordinate commitments and the reconstructed output."""
    covered = empty = translations = 0
    for face in product((-1, 0, 1), repeat=n):
        fixed = sum((a == 1) << i for i, a in enumerate(face))
        pinned = sum((a != -1) << i for i, a in enumerate(face))
        shifts = [x for x in range(1 << n) if x & pinned == 0]
        domain = [fixed ^ v for v in shifts]
        good = set(domain).intersection(hits)
        if not good:
            empty += 1
            continue
        chosen = cover(domain, good, shifts)
        for x in domain:
            outputs = []
            for v in chosen:
                for cut, j in hits.get(x ^ v, ()):
                    z = candidate_bank(n, x ^ v, b, cut)[j]
                    corrected = z ^ prefix_word(n, v)
                    assert valid(chain(n, x), corrected)
                    outputs.append(corrected >> n)
                    translations += 1
            assert outputs and int(any(outputs)) == x.bit_count() % 2
        covered += 1
    assert covered + empty == 3 ** n
    return covered, empty, translations


def negative_controls(n):
    """Full cuts or an unrestricted running XOR compute every answer."""
    all_hits, _ = build_index(n, n)
    assert len(all_hits) == 1 << n
    for x in range(1 << n):
        state = 0
        for j in range(n):
            carry = (state >> j) & 1
            raw = (x >> j) & 1
            # One shared fan-in-two XOR per new output bit.
            state |= (carry ^ raw) << (j + 1)
        assert valid(chain(n, x), state)
        assert (state >> 1, 0) in all_hits[x]
    return len(all_hits)


def main():
    if not __debug__:
        raise SystemExit("Run without -O to retain all assertions.")
    print("Unique SAT witnesses:", validate_chains())
    n = 6
    for b in (0, 1, 2):
        hits, trials = build_index(n, b)
        assert 0 < len(hits) < 1 << n
        covered, empty, translations = test_faces(n, b, hits)
        print(f"b={b}: {trials} trials, {len(hits)}/{1<<n} inputs solved, "
              f"{covered} covered faces, {empty} empty-success faces, "
              f"{translations} verified translations.")
    print("Full-cut and unrestricted XOR controls both solve", negative_controls(n), "inputs.")
    print("PASS. Finite controls only. No unrestricted lower bound is inferred.")


if __name__ == "__main__":
    main()
