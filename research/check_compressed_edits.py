"""Finite checks for compressed_edits.md. Python 3.10+, assertions enabled."""
from itertools import product
from fractions import Fraction
from random import Random

rng = Random(3880)
# Polynomial basis, irreducible moduli in degrees 2,4,8 and 16.
mod = {2: 7, 4: 19, 8: 0x11b, 16: 0x1100b}


def rank(rows):
    pivots = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in pivots:
                pivots[i] = x
                break
            x ^= pivots[i]
    return len(pivots)


def reduce_poly(x, t):
    while x.bit_length() > t:
        x ^= mod[t] << (x.bit_length()-1-t)
    return x


def shifted(x, j, t):
    for k in range(t.bit_length()-1):
        other = x << (1 << k)
        control = (j >> k) & 1
        x ^= (other ^ x) & -control
    assert x.bit_length() <= 2*t
    return reduce_poly(x, t)


def linear(t, z, j):
    return (z & ((1 << t)-1)) ^ reduce_poly((z >> t) << j, t)


def pair(t, z, j, stagger):
    return linear(t, z, j) | (linear(t, z, (j+stagger) % t) << t)


def field_checks():
    for t in mod:
        for a in range(1, 1 << t):
            assert rank(reduce_poly(a << j, t) for j in range(t)) == t
        for j in range(t):
            assert rank(pair(t, 1 << i, j, 1) for i in range(2*t)) == 2*t
            for _ in range(60):
                b = rng.randrange(1 << t)
                assert shifted(b, j, t) == reduce_poly(b << j, t)
            z, y = (1 << t)-1, (1 << (2*t))-1
            for stagger in (0, 1):
                assert pair(t, z, j, stagger) == y
                for i in range(2*t):
                    assert pair(t, z ^ (1 << i), j, stagger) & y != y
                    assert pair(t, z, j, stagger) & (y ^ (1 << i)) != y
        for stagger in (0, 1):
            # Coefficient rows for the bilinear table in the basis y_i z_k.
            rows = []
            for j in range(t):
                for i in range(2*t):
                    row = sum(((pair(t, 1 << k, j, stagger) >> i) & 1) << k
                              for k in range(2*t))
                    rows.append(row << (2*t*i))
            assert rank(rows) == 2*t*t
        if t <= 8:
            for z in range(1, 1 << (2*t)):
                assert sum(linear(t,z,j) == 0 for j in range(t)) <= 1


def test_graph(t, j, z, y, stagger):
    n = 12*t
    graph = [0]*n
    def link(i, k):
        graph[i] |= 1 << k
        graph[k] |= 1 << i
    def clique(nodes):
        for i in nodes:
            for k in nodes:
                if i < k:
                    link(i, k)
    fillers = list(range(9*t,11*t-1))
    clique(list(range(8*t)) + fillers)
    for i in range(2*t):
        graph[2*i] ^= 1 << (2*i+1)
        graph[2*i+1] ^= 1 << (2*i)
    for k in list(range(4*t,8*t))+fillers:
        link(k,8*t+j)
    for col in range(t):
        edit = pair(t,z,col,stagger) & y
        for i in range(2*t):
            for v in (0,1):
                if ((col == j and v == 0) ^ bool(edit & (1 << i))):
                    link(2*i+v,8*t+col)
    ans = set()
    def search(rest, picked, need):
        if not need:
            ans.add(picked)
            return
        while rest.bit_count() >= need:
            # High-to-low vertex order starts with the single bank.
            i = rest.bit_length()-1
            rest ^= 1 << i
            search(rest & graph[i],picked | (1 << i),need-1)
    search((1 << n)-1,0,8*t)
    required = pair(t,z,j,stagger) & y
    want = sum(1 << i for i in list(range(4*t,8*t))+fillers+[8*t+j])
    want |= sum(1 << (2*i+((required >> i) & 1)) for i in range(2*t))
    assert ans == {want}


def errors():
    # Exhaust all slopes on each injective two-dimensional subspace basis in 4 bits.
    for a,b in product(range(1,16),repeat=2):
        if a == b:
            continue
        for c,d in product(range(16),repeat=2):
            hits = 16
            for u,v in ((a,c),(b,d),(a^b,c^d)):
                if v & ~u == 0:
                    hits += 1 << (4-u.bit_count())
            assert hits <= 36
    for u,v in product(range(16),repeat=2):
        for d in range(5):
            mask = (1 << d)-1
            wins = sum((((u&s) ^ (v&r) ^ (r&s) ^ (u&v)) & mask) == 0
                       for r,s in product(range(1 << d), repeat=2))
            assert wins == 3**d
    assert Fraction(1,2)+Fraction(1,2)*(Fraction(1,4)+Fraction(3,64)) < Fraction(2,3)
    p = Fraction(2,3)
    beta = Fraction(3,4)**4
    mass = (p-beta)/(1-beta)
    assert mass == Fraction(269,525) and p+mass-1 == Fraction(94,525)


if __name__ == "__main__":
    field_checks()
    for j,z,y,stagger in product(range(2),range(16),range(16),range(2)):
        test_graph(2,j,z,y,stagger)
    for _ in range(32):
        test_graph(4,rng.randrange(4),rng.randrange(256),rng.randrange(256),rng.randrange(2))
    errors()
    print("U3876-U3880 finite checks passed, including 1056 clique graphs.")
