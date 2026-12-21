"""Exhaustive finite checks for the sparse prediction threshold. Python 3."""
from itertools import product


def check():
    for r in range(1, 5):
        n = 2**r
        mask = n-1
        for subset in range(1 << n):
            excluded = {x ^ mask for x in range(n) if subset >> x & 1}
            assert len(excluded) == bin(subset).count("1")
            assert (len(excluded) == n) == (subset == (1 << n)-1)
        for advice in range(n):
            # diagonal target differs at every bit on the matching column
            assert all(((advice >> j) & 1) != (((advice ^ mask) >> j) & 1)
                       for j in range(r))
        print(r, "bits:", 1 << n, "periodic exclusion subsets verified")
    for r in (1, 2):
        n = 2**r
        count = failures = 0
        # Period 2r allows words without period r.
        for columns in product(range(n*n), repeat=n):
            winners = [a for a in range(n) if all(
                any((word >> j & 1) == (a >> (j % r) & 1)
                    for j in range(2*r)) for word in columns)]
            permutation = set(columns) == {w + n*w for w in range(n)}
            assert (not winners) == permutation
            failures += int(not winners)
            count += 1
        print(r, "bits:", count, "ordered lists,", failures, "permutation failures")


if __name__ == "__main__":
    check()
