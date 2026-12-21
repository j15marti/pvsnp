"""Finite checks for OneBit.tex. Python 3.10+, standard library only."""
from itertools import permutations, product
from math import log2, comb
from fractions import Fraction

def entropy(p):
    return -p*log2(p)-(1-p)*log2(1-p)

def adaptive(n):
    # First address is cyclic. Its answer changes the second address.
    for y in product(range(2), repeat=n):
        paths = []
        for i in range(n):
            j = (i+1)%n
            k = (i+2+y[j])%n
            paths.append((i,j,k))
        seen = [0]*n
        for order in permutations(range(n)):
            rank = {v:i for i,v in enumerate(order)}
            for i,j,k in paths:
                seen[i] += rank[i] > max(rank[j],rank[k])
        from math import factorial
        assert all(3*a == factorial(n) for a in seen)
        yield sum(y[i] == (y[j]^y[k]) for i,j,k in paths)

def main():
    for n in range(4,8):
        scores = list(adaptive(n))
        for k in range(n//2+1,n+1):
            p = k/n
            rate = 1-entropy(p) if p<1 else 1
            assert sum(s>=k for s in scores)/len(scores) <= 2**(-n*rate/3)+1e-12
        print(n, len(scores), "adaptive tables checked")
    for b in (2,3,4):
        mask = (1<<b)-1
        successes = 0
        for y in range(1<<(b*b)):
            v = [((y>>(b*i))&mask).bit_count()%2 for i in range(b)]
            predicted = v[:-1]+[sum(v[:-1])%2]
            all_ok = True
            for i in range(b*b):
                others = ((y>>(b*(i//b)))&mask) ^ (((y>>i)&1)<<(i%b))
                guess = predicted[i//b] ^ (others.bit_count()%2)
                all_ok &= guess == ((y>>i)&1)
            successes += all_ok
        assert 2*successes == (1<<(b*b))
        print(b,successes,"tables exactly recovered")
    # Exact arithmetic for 1-H(1/8)-9/20 > 0.0064.
    # gamma = (7/8) log2(7) - 2 - 9/20
    v = (2+Fraction(9,20)+Fraction(64,10000))*Fraction(8,7)
    assert 7**v.denominator > 2**v.numerator
    assert 256*Fraction(64,10000)>1
    print("gamma",1-entropy(1/8)-.45)
if __name__ == "__main__":
    main()
