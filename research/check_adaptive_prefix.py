"""Enumerate adaptive operand transcripts and their fibers for small binary DAGs."""
from random import Random
from collections import Counter
def parity(x):
    return x.bit_count()&1
def check(r,k,t,dag,slide):
    n=r+k-1 if slide else r*k
    hist={}
    for y in range(1,1<<r):
        def child(x):
            return sum(parity(x & (y<<(i if slide else i*r)))<<i for i in range(k))
        def rec(xs,j,path):
            if j==t:
                counts=Counter(child(x) for x in xs)
                good=len(counts)==1<<k
                if good: assert len(set(counts.values()))==1
                hist.setdefault(path,[]).append((y,good))
                return
            def val(x,i):
                reg=x|(y<<n)
                for h in range(i):
                    a,b=dag[h]
                    reg|=(parity(a&reg)*parity(b&reg))<<(n+r+h)
                return reg
            for side,op in enumerate(dag[j]):
                bins=[[x for x in xs if parity(val(x,j)&op)==b] for b in [0,1]]
                if all(bins):
                    assert len(bins[0])==len(bins[1])
                    for b,part in enumerate(bins):
                        rec(part,j+1,path+((side,b),))
                    return
            rec(xs,j+1,path+((-1,0),))
        rec(list(range(1<<n)),0,())
    for path,L in hist.items():
        assert len(L)==2**r-1
        a=sum(s!=-1 for s,b in path)
        assert sum(not good for _,good in L)<=(2**a-1)*((2**k-1) if slide else 1)
    return len(hist)
if __name__=='__main__':
    rng=Random(3759)
    for slide,r,k,t in [(False,3,2,2),(True,4,2,2),(False,4,1,3)]:
        n=r+k-1 if slide else r*k
        print(slide,r,k,t,sum(check(r,k,t,[(rng.randrange(1<<(n+r+i)),rng.randrange(1<<(n+r+i))) for i in range(t)],slide) for _ in range(32)))
