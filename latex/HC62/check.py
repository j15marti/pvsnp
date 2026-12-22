"""Finite checks for HC62. Uses only the standard Python 3 library."""
from itertools import product, combinations, permutations
from fractions import Fraction as Q
from collections import Counter

def test_local():
    # For every consistent pair of child claims, the four gate clauses
    # force each asserted output to agree with the truth table.
    ct=0
    for f in product((0,1), repeat=4):
        for x,y in product((0,1),repeat=2):
            for l,r,o0,o1 in product((0,1),repeat=4):
                def L(a): return l and x==a
                def R(b): return r and y==b
                o=(o0,o1)
                ok=all(not o[1-f[2*a+b]] or L(1-a) or R(1-b)
                       for a,b in product((0,1),repeat=2))
                if ok:
                    assert not o[1-f[2*x+y]]
                ct+=1
    return ct

def test_weights():
    ct=0
    # At most 1 accepted seed of 4, s=1/4. Use signed post-aggregation
    # masses. The penalty vanishes for accepting seeds and costs at least
    # |mass| otherwise. Compare squares directly to avoid float error.
    s=Q(1,4)
    for weights in product(range(-3,4),repeat=4):
        mu=Q(sum(weights),4)
        if mu<=0: continue
        var=Q(sum(a*a for a in weights),4)-mu**2
        for success in range(-1,4):
            penalty=Q(sum(abs(a) for i,a in enumerate(weights) if i!=success),4)
            x=(1-s)*mu-penalty
            assert x<=0 or x*x<=s*(1-s)*var
            ct+=1
    return ct

def test_moments():
    ct=0
    for counts in product(range(6),repeat=4):
        levels=sorted(set(counts)-{0})
        p=[Q(1)]
        for a in levels:
            p=[b-c/a for b,c in zip(p+[Q(0)],[Q(0)]+p)]
        p=[-c for c in p]
        p[0]+=1
        moments=[Q(sum(w**i for w in counts),4)
                 for i in range(2*len(p)-1)]
        mean=sum(v*moments[i] for i,v in enumerate(p))
        square=sum(v*w*moments[i+j] for i,v in enumerate(p)
                   for j,w in enumerate(p))
        assert mean==square==Q(sum(w>0 for w in counts),4)
        ct+=1
    return ct

def test_elimination():
    # Literal (v,b) wants bit v equal to b. Each child table exports
    # blocking clauses derived by two weakenings and one resolution.
    variables=(0,1,2)
    universe=list(product((0,1),repeat=3))
    checks=0
    for table in range(256):
        clauses=[frozenset((i,1-w[i]) for i in variables)
                 for j,w in enumerate(universe) if (table>>j)&1]
        sat=any(all(any(w[i]==b for i,b in C) for C in clauses)
                for w in universe)
        for order in permutations(variables):
            db=list(clauses)
            for v in order:
                home=[c for c in db if v in dict(c)]
                sep=sorted(set(i for c in home for i,b in c)-{v})
                db=[c for c in db if v not in dict(c)]
                for row in product((0,1),repeat=len(sep)):
                    block=frozenset((i,1-b) for i,b in zip(sep,row))
                    parents=[block|{(v,b)} for b in (0,1)]
                    if all(any(c<=p for c in home) for p in parents):
                        assert parents[0]&parents[1]==block
                        db.append(block)
            assert (frozenset() not in db)==sat
            checks+=1
    return checks

def test_overlap():
    # Uniform table on three bits. Each test addresses two positions,
    # allowing an overlap, repeated positions, and incompatible labels.
    checks=0
    for test in product(range(4), repeat=3):
        cases=[(0,0),(0,1),(1,2)]
        def passes(j,w):
            a,b=cases[j]
            return 2*w[a]+w[b]==test[j]
        for k in (1,2,3):
            l=Q(0)
            for seedlist in product(range(3),repeat=k):
                keys=sorted(set(v for j in seedlist for v in cases[j]))
                count=sum(all(passes(j,dict(zip(keys,x))) for j in seedlist)
                          for x in product((0,1),repeat=len(keys)))
                l+=Q(count,2**len(keys)*3**k)
            r=sum(Q(sum(passes(j,w) for j in range(3)),3)**k
                  for w in product((0,1),repeat=3))/8
            assert l==r
            checks+=1
    return checks

def test_flags():
    # For each local elimination instance, lift both parents of a
    # resolution into clauses conditional on the same failure flag.
    checks=0
    for width in range(1,7):
        flag=(width+1,0)
        for row in product((0,1),repeat=width):
            block=frozenset((i,1-v) for i,v in enumerate(row))
            parents=[block|{(width,b),flag} for b in (0,1)]
            derived=(parents[0]-{(width,0)}) | (parents[1]-{(width,1)})
            assert derived==block|{flag}
            for assignment in product((0,1),repeat=width+2):
                sat=lambda clause:any(assignment[i]==b for i,b in clause)
                assert all(map(sat,parents))==sat(derived)
                checks+=1
    return checks

if __name__=="__main__":
    total=0
    for fn in (test_local,test_weights,test_moments,test_elimination,test_overlap,test_flags):
        n=fn()
        print(fn.__name__,n)
        total+=n
    print("total",total)
