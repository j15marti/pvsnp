"""Finite checks for GCR_transfer.pdf. Python 3.10+, standard library only.
Run python3 GCR_transfer_check.py. No circuit or oracle input is required.
"""
from itertools import product
from math import log, exp, ceil
from functools import lru_cache

def root_log(c):
    """Return log u for u**(-1)+u**(-c)=1."""
    a, b = 0.0, log(2.0)
    for _ in range(100):
        v = (a+b)/2
        if exp(-v)+exp(-c*v) > 1:
            a = v
        else:
            b = v
    return (a+b)/2

def check_matrix_search():
    # All nonempty supports for 2x2 and a two-row subfamily for 3x3.
    # Both entire square supports are also checked for exact depth.
    count=0
    for c in (2,3):
        arrays=list(product(range(c),repeat=c))
        queries=[sum(1<<i for i,a in enumerate(arrays) if a[r]==col)
                 for r in range(c) for col in range(c)]
        @lru_cache(None)
        def depth(mask):
            if mask.bit_count()<=1:
                return 0
            return 1+min(max(depth(mask & q),depth(mask & ~q))
                         for q in queries if 0 < (mask & q) < mask)
        full=(1<<len(arrays))-1
        assert depth(full)==c*(c-1)
        v=root_log(c)
        for mask in range(1,1<<(c*c)):
            assert depth(mask)*v<=log(mask.bit_count())+1e-9
            count+=1
    # Check the decrease in both branches of the abstract support bound.
    steps=0
    for c in range(1,40):
        v=root_log(c)
        for n in range(2,200):
            for a in range(1,n):
                if a/n <= exp(-v):
                    assert v+log(a)<=log(n)+1e-9
                else:
                    assert c*v+log(n-a)<=log(n)+1e-9
                steps+=1
    print("Row-search supports", count, "potential inequalities",steps)

def colors(u,x,B):
    return tuple((a-(u[i-1] if i else 0)-x[i])%B for i,a in enumerate(u))

def check_local_relations():
    # Exhaustively verify every color class, including every witness choice.
    cases=0
    words=0
    for L,t,B in [(2,7,2),(4,3,2),(8,2,2),(2,3,4),(4,2,4),(2,3,8)]:
        rows=list(product(range(B),repeat=t))
        maps={}
        for x in product(range(2),repeat=t):
            table={colors(u,x,B):u for u in rows}
            assert len(table)==B**t
            maps[x]=table
        for x in product(maps,repeat=L-1):
            X=((0,)*t,)+x
            for y in rows:
                v=[maps[z][y] for z in X]
                for a in range(1,L):
                    z=0
                    for i in range(t):
                        z+=X[a][i]
                        assert (v[a][i]-v[0][i])%B==z%B
                        if B>t and i+1==t:
                            assert (v[a][i]-v[0][i])%B==z
                        words+=1
                cases+=1
    print("All-witness checks",cases,"word identities",words)

def check_fourier():
    # Pair the endpoints in each row. Test the support inequality and the
    # coefficient cost when a reference bit appears more than once.
    n=0
    for rows,k in [(1,12),(2,6),(3,4),(4,3)]:
        for mask in range(1,1<<(rows*k)):
            w=0
            pred=set()
            for r in range(rows):
                x=0
                for j in range(k):
                    if mask>>(r*k+j)&1:
                        x^=(1<<(j+1))-1
                        pred.symmetric_difference_update({(0,j),(r+1,j)})
                w+=x.bit_count()
            assert 2*w>=mask.bit_count()
            assert len(pred)<=2*mask.bit_count()
            n+=1
    # Brute-force the exact success rate of a correctly segmented prefix
    # computation whose incoming parity is fixed to zero in every block.
    m=0
    for t in range(1,12):
        for h in range(1,t+1):
            ok=0
            for x in product(range(2),repeat=t):
                a=b=0
                for i,v in enumerate(x):
                    if i%h==0:
                        b=0
                    a^=v
                    b^=v
                    if a!=b:
                        break
                else:
                    ok+=1
            assert ok==2**(t-(ceil(t/h)-1))
            m+=1
    print("Nonempty prefix subsets",n,"block experiments",m)

def check_weight():
    tests=0
    for d,p in [(6,53),(14,127),(30,251)]:
        # Enumerating weights suffices after verifying the two coefficients.
        for u in range(2,d+1,2):
            a,b=-2*u*(u+1)%p,2*(u+1)*(u+2)%p
            for r in (1,2):
                assert (a*pow(u-1+r,-1,p)+b*pow(u+r,-1,p))%p==2
        for K in (2,4,8):
            for wt,b,s,off in product(range(d//2+1),(0,1),range(K),(0,1)):
                code=K*(4*wt+b)+s+off
                assert code//(4*K)==wt
                tests+=1
    print("Cauchy tag cases",tests)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_matrix_search()
    check_local_relations()
    check_fourier()
    check_weight()
    print("Finite checks passed. Asymptotic bounds require the proofs.")
