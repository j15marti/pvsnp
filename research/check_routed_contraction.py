"""Finite controls for routed_contraction.tex. Run with Python 3."""
from fractions import Fraction
from itertools import product

def rank(columns):
    basis = {}
    for column in columns:
        while column:
            i = column.bit_length()
            if i not in basis:
                basis[i] = column
                break
            column ^= basis[i]
    return len(basis)

def check_restrictions():
    # Exhaust all successful subsets on the four-cycle.
    n = 4
    ones = (1 << (1 << n)) - 1
    x = [sum(((z >> i) & 1) << z for z in range(1 << n)) for i in range(n)]
    p = [x[i] & x[(i+1) % n] for i in range(n)]
    maxima = [0] * (n+1)
    for s in range(ones+1):
        aff = [s] + [a & s for a in x]
        r = rank(aff + [a & s for a in p]) - rank(aff)
        maxima[r] = max(maxima[r], s.bit_count())
        assert Fraction(s.bit_count(), 16) <= Fraction(3, 4)**((n-r+2)//3)
    assert maxima == [7,8,10,12,16], maxima
    print("C4 maximum successful subset sizes by rank", maxima)

def check_feedback():
    for bits in product(range(2), repeat=8):
        p = [bits[i] & bits[(i+1)%8] for i in range(8)]
        for w in product(range(2), repeat=2):
            valid = []
            for b in product(range(2), repeat=2):
                y = p[:]
                for i in range(2,8,2):
                    h = (i//2-1)%2
                    if b[h]:
                        y[i],y[i+1] = y[i+1],y[i]
                    assert y[i] == p[i] ^ (b[h] & (p[i]^p[i+1]))
                    assert y[i+1] == p[i+1] ^ (b[h] & (p[i]^p[i+1]))
                if all(b[i] == w[i]^y[i] for i in range(2)):
                    valid.append(b)
            assert len(valid)==1
            assert sum(u==valid[0][0] for u in range(2))==1
    eps = 4*Fraction(3,4)**8
    assert eps < Fraction(1,2) and 4*Fraction(3,4)**7 > Fraction(1,2)
    print("1024 feedback cases passed. Discard bound",eps)
if __name__ == '__main__':
    check_restrictions()
    check_feedback()
