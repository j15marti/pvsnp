"""Finite checks for hidden dimension and prefix transfer. Python 3, no dependencies."""
from itertools import combinations, product
from collections import Counter

def rank(rows):
    basis = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in basis:
                basis[j] = x
                break
            x ^= basis[j]
    return len(basis)

def span(rows):
    S = {0}
    for x in rows:
        S |= {a ^ x for a in S}
    return S

def quotient_check(g):
    cols = [i << (2*j) for j in range(g) for i in (1, 2, 3)]
    spaces = {frozenset({0})}
    count = 0
    for d in range(2*g+1):
        nxt = set()
        for D in spaces:
            count += 1
            hidden = Counter()
            for i, c in enumerate(cols):
                h = min(c ^ v for v in D)
                if h:
                    hidden[h] ^= 1 << (i//3)
            assert rank(hidden.values()) >= g-d
            for v in range(1, 1 << (2*g)):
                if v not in D:
                    nxt.add(D | {v ^ w for w in D})
        spaces = nxt
    return count

def mux(a,b,c):
    return c if a else b

def frame(data):
    # Addresses 0,1 are the fixed reference and the NAND seed.
    A = [0, 1]
    for v in data:
        A.append(A[v+0] & A[v+0])  # word 00010, selector 0
    for j in range(2, len(data)+2, 6):
        for i in (j, j+2):
            x,y,z,w = A[i:i+4]
            u,v,h = z,mux(x,w,y),mux(z,x,w)
            A.append(u*v ^ u*h ^ v*h ^ x*u*v*h)
    return A[2+len(data):]

def circuits(g):
    n = 3*g
    for data in product(range(2),repeat=2*n):
        p = [a*b for a,b in zip(data[::2],data[1::2])]
        sums = [p[i]^p[i+1] for i in range(n) if i%3!=2]
        assert frame(data)==sums
        for e in range(g+1):
            out = []
            for j in range(g):
                a,b,c,d,f,h = data[6*j:6*j+6]
                if j<e:
                    out.extend([((a^c)*b)^(c*(b^d)),((c^f)*d)^(f*(d^h))])
                else:
                    out.extend([a*b^c*d,c*d^f*h])
            assert out == sums
        wins = 0
        for s,t in product(range(2),repeat=2):
            err = (s^data[0])*(t^data[2])
            q = [(a^err)*b for a,b in zip(data[::2],data[1::2])]
            wins += [q[i]^q[i+1] for i in range(n) if i%3!=2]==sums
        assert wins>=3
    # Check retained span intersections as functions on the entire cube.
    def truth(fun):
        return sum(fun(x)<<i for i,x in enumerate(product(range(2),repeat=2*n)))
    pins = [truth(lambda x:1)] + [truth(lambda x:x[i]) for i in range(2*n)]
    X,Y = pins[1::2],pins[2::2]
    P = [x&y for x,y in zip(X,Y)]
    def inside(L):
        return rank(pins+L)+n-rank(pins+L+P)
    for e in range(g+1):
        L = P[3*e:]
        for i in range(3*e):
            if i%3!=2:
                L += [(X[i]^X[i+1])&Y[i],X[i+1]&(Y[i]^Y[i+1])]
        assert inside(L) == n-e
    for s,t in product([0,pins[0]],repeat=2):
        err = (X[0]^s)&(X[1]^t)
        assert inside([err]+[(x^err)&y for x,y in zip(X,Y)])==0

def multiply(a,b):
    out = 0
    while b:
        if b&1:
            out ^= a
        b >>= 1
        a <<= 1
    return out

def remainder(a,b):
    while a.bit_length()>=b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a

def irreducibles(d):
    return [a for a in range(1<<d,2<<d)
            if all(remainder(a,b) for b in range(2,2<<(d//2)))]

def incidence():
    v = 1
    for i in range(1,4):
        for y in irreducibles(i):
            v = multiply(v,y)
    assert v.bit_length()==11
    assert sum(remainder(v,y)==0 for y in range(1,2048)) == 32
    for r in range(2,9):
        irr = irreducibles(r-1)
        assert 2*(r-1)*len(irr) >= 1<<(r-1)
        for k in range(1,10):
            counts = Counter(multiply(y,u) for y in irr for u in range(1,1<<k))
            assert max(counts.values()) <= (k+r-2)//(r-1)
        mod = irreducibles(r)[0]
        for k in range(1,r+1):
            counts = Counter()
            for y in range(1,1<<r):
                def image(u):
                    return u | ((remainder(multiply(y,u),mod)>>1)<<k)
                cols = [image(1<<j) for j in range(k)]
                assert span(cols)=={image(u) for u in range(1<<k)}
                counts.update(image(u) for u in range(1,1<<k))
            assert max(counts.values())==2

if __name__ == '__main__':
    print("Quotient subspaces:", [quotient_check(g) for g in (1,2,3)])
    for g in (1,2):
        circuits(g)
    print("Frames, escapes and four tapes checked on 64 + 4096 inputs.")
    incidence()
    print("Sliding incidence 32 at k=r=11. Irreducible and field bounds checked.")
