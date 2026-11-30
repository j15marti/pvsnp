"""Exact finite audit for quantified affine-image membership (GF(2))."""
import random
from collections import Counter

def quotient(columns, allowed, prefix):
    columns = list(columns)
    allowed = set(allowed)
    for universal in reversed(prefix):
        v = columns.pop()
        if not v or not allowed:
            continue
        pivot = 1 << (v.bit_length() - 1)
        def reduce(x):
            return x ^ v if x & pivot else x
        counts = Counter(map(reduce, allowed))
        allowed = {a for a, count in counts.items() if not universal or count == 2}
        columns = list(map(reduce, columns))
    return 0 in allowed

def brute(columns, allowed, prefix, i=0, x=0):
    if i == len(prefix):
        return x in allowed
    a = brute(columns, allowed, prefix, i+1, x)
    b = brute(columns, allowed, prefix, i+1, x ^ columns[i])
    return (a and b) if prefix[i] else (a or b)

def main():
    rng = random.Random(20261130)
    total = yes = 0
    for n in range(1, 11):
        for _ in range(200):
            r = rng.randint(1, 7)
            cols = [rng.randrange(1 << r) for _ in range(n)]
            D = set(rng.sample(range(1 << r), rng.randint(0, 1 << r)))
            prefix = [bool(rng.getrandbits(1)) for _ in range(n)]
            expected = brute(cols, D, prefix)
            assert quotient(cols, D, prefix) == expected
            total += 1
            yes += expected
    # The same relation with opposite order must not be conflated.
    assert quotient([1, 1], {0}, [True, False])
    assert not quotient([1, 1], {0}, [False, True])
    print(f'{total} random instances: {yes} true, {total-yes} false; zero mismatches; two order controls passed')
if __name__ == '__main__':
    main()
