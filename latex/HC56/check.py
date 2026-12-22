"""Finite checks only, standard Python 3 without -O."""
from itertools import combinations, product
from fractions import Fraction as F
from math import ceil, log, log2


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    # Compare the sorted certificate statistic to all sublists.
    cases = 0
    for rows in product(list(product((-1, 1), repeat=4)), repeat=3):
        sums = [sum(col) for col in zip(*rows)]
        for q in range(1, 5):
            assert sum(sorted(sums)[:q]) == min(map(sum, combinations(sums, q)))
            if sum(sorted(sums)[:q]) > 0:
                assert sum(x <= 0 for x in sums) < q
                for subset in combinations(range(4), q):
                    assert max(sum(row[i] for i in subset) for row in rows)>0
            cases += 1
    print(cases, "matrix and trimming tests")
    # A small illustration of the strict control using only constant fits.
    m, q = 24, 26
    scores = [-1]*12+[1]*20
    assert sum(scores[:m]) == 0
    assert F(sum(scores[:q]), q) >= F(1, 64)
    assert -0.3*log2(0.3)-0.7*log2(0.7) < 0.9
    print("Constant-fit control and entropy bound passed")
    count = 0
    for t, H, n, h in product((1,2,3,10,1000), (1,32,65537), (1,32,100), range(1,16)):
        e = F(1,2**h)
        B = ceil(128*(H+n)/e**2)
        M, m, q = 4*t*B, 3*B, ceil(F(13*B,4))
        R = ceil(F(16*M,m)/e**2)
        assert 20*R*H < M
        assert F(M,m*R) <= e**2/16
        assert m*e**2/(128*(1+e/24)) > (H+2)*log(2)
        target = -B*e**2/64
        assert -F(B,112) < target - 1
        assert H*log(2)-float(q*e**2/32) < float(target)-1
        if h >= 5:
            assert (q-m-m*e)/q >= e/2
        if t >= 3:
            assert 10*q<=3*M
        count += 1
    print(count, "parameter checks. V remains open.")


if __name__ == "__main__":
    main()
