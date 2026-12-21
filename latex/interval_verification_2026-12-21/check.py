"""Finite checks for the integer certificate, the block bound and the oracle suffix."""
from itertools import product
from math import prod
def runs(mask,n):
    p=[(mask>>i)&1 for i in range(n)]
    return list(zip([i for i in range(n) if p[i] and (not i or not p[i-1])],
                    [i for i in range(n) if p[i] and (i==n-1 or not p[i+1])]))
def test_polynomial():
    for mask in range(256):
        I=runs(mask,8)
        for t in range(8):
            v=prod((2*t-2*a+1)*(2*t-2*b-1) for a,b in I)
            assert v and (v<0)==bool(mask>>t&1)
    print('interval point tests',256*8)
def test_moments():
    # We deliberately use only a degree-one score on four bits for this test.
    phi=[[1]+[(x>>i)&1 for i in range(4)] for x in range(16)]
    weights=[-3,2,2,2,-2]
    labels=[sum(a*b for a,b in zip(row,weights)) for row in phi]
    h=[(1 if x>0 else -1)*(-1 if 3<=i<=12 else 1) for i,x in enumerate(labels)]
    def summary(v):
        return [sum(y*row[j]*t**l for t,(y,row) in enumerate(zip(v,phi)))
                for j in range(5) for l in range(3)]
    wanted=summary(h)
    raw=[wanted[j] for j in range(0,15,3)]
    hits=plain=0
    for v in product([-1,1],repeat=16):
        m=summary(v)
        plain+=m[::3]==raw
        if m==wanted:
            assert list(v)==h
            hits+=1
    assert hits==1
    print('tables, raw collisions including target, lifted matches:',2**16,plain,hits)
def test_parity():
    parity=[(-1)**x.bit_count() for x in range(8)]
    phi=[[int((x&m)==m) for m in range(7)] for x in range(8)]
    count=0
    for coeff in product(range(-2,3),repeat=7):
        val=[sum(a*b for a,b in zip(z,coeff)) for z in phi]
        assert sum(x*y for x,y in zip(val,parity))==0
        if 0 not in val:
            assert any(x*y<0 for x,y in zip(val,parity))
            count+=1
    print('quadratics, strict:',5**7,count)
    for n in range(3,13):
        N=1<<n
        def baseline(t):
            w=(t&7).bit_count()
            return (2*w-1)*(2*w-3)
        assert sum(baseline(t)*parity[t%8]<0 for t in range(N))==N//8
        assert all(baseline(t)*parity[t%8]*(-1 if t%8==7 else 1)>0 for t in range(N))
def test_suffix():
    n=4
    m=1<<(n-1)
    replies=set()
    for prefix in range(1<<m):
        feasible=[w for w in range(1<<n) if all(not (prefix>>i&1) or w!=i for i in range(m))]
        ans=tuple(j in feasible for j in range(m))
        assert ans==tuple(not(prefix>>j&1) for j in range(m))
        replies.add(ans)
    assert len(replies)==1<<m
    print('distinguishable prefixes, suffixes per prefix:',len(replies),m)
if __name__=='__main__':
    test_polynomial()
    test_moments()
    test_parity()
    test_suffix()
