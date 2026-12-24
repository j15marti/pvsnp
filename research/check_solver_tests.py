"""Finite GCR-7 controls, Python 3.10+, no dependencies."""
from itertools import combinations
from random import Random

def add(basis,x):
    while x:
        key=x.bit_length()
        if key not in basis:
            basis[key]=x
            return True
        x ^= basis[key]
    return False

def product_span(rows):
    basis={}
    for x in rows: add(basis,x)
    return basis

def monomials(pins,one,d):
    vals={one}
    for _ in range(d):
        vals.update({v&p for v in vals for p in pins})
    return vals

def check():
    n,k=5,3
    edges=list(combinations(range(n),2))
    cliques=[sum(1<<edges.index(e) for e in combinations(c,2))
             for c in combinations(range(n),k)]
    yes=[x for x in range(1<<len(edges)) if any(x&c==c for c in cliques)]
    one=(1<<len(yes))-1
    pins=[sum(((x>>j)&1)<<i for i,x in enumerate(yes)) for j in range(len(edges))]
    space=product_span(monomials(pins,one,3))
    rows=[sum(((v>>i)&1)<<j for j,v in enumerate(space.values())) for i in range(len(yes))]
    selected={}
    ids=[i for i,row in enumerate(rows) if add(selected,row)]
    assert len(ids)==len(space)
    print("YES graphs, cubic suite",len(yes),len(ids))
    # Every cubic on X is determined by these tests.
    mask=sum(1<<i for i in ids)
    assert len(product_span(v&mask for v in space.values()))==len(space)
    rng=Random(9)
    def aff(v):
        x=0
        for w in [one]+v:
            if rng.randrange(2): x^=w
        return x
    for _ in range(1000):
        g=aff(pins)&aff(pins)
        h=aff(pins+[g])&aff(pins+[g])
        # Apply a 2-gate suffix at all graphs and check its degree bound.
        f=aff(pins+[g,h])&aff(pins+[g,h])&(one^rng.choice(pins))
        if _==0: extended=product_span(monomials(pins,one,5))
        assert not add(extended,f)
        # Two affine replacements around a surviving nonlinear product.
        a=aff(pins)
        b=(a^pins[0])&pins[1]
        weights=[rng.randrange(2) for i in range(4)]
        def second(u,v):
            return (one*weights[0])^(u*weights[1])^(v*weights[2])^(pins[2]*weights[3])
        c=second(a,b)
        target=(b^pins[3])&(c^pins[4])
        result=0
        for i,j in [(0,0),(0,1),(1,0),(1,1)]:
            u=i*one
            v=(u^pins[0])&pins[1]
            event=(one^a^u)&(one^second(u,v)^(one*j))
            result ^= event&(v^pins[3])&((one*j)^pins[4])
        assert result==target
    # Constructive interpolation on a sample.
    q=67
    basis=product_span([v&((1<<q)-1) for v in pins+[one]])
    start=len(basis)
    while len(basis)<q:
        assert any(add(basis,a&b) for a,b in combinations(list(basis.values()),2))
    print("Interpolation: tests, initial rank, gates",q,start,q-start)
    print("All checks passed")

if __name__=='__main__': check()
