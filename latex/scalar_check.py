"""Finite component checks. Python 3, no dependencies."""
from itertools import product

def decoder():
    n=0
    for w in range(1,10):
        for v in product((0,1), repeat=w):
            t=sum(v)
            restored=tuple(int(sum(v)-x>=t) for x in v)
            assert restored==tuple(1-x for x in v)
            n+=1
    return n

def compare():
    n=0
    vals=list(product(range(3),repeat=3))
    for a,t in product(vals,repeat=2):
        j=next((i for i in range(3) if a[i]!=t[i]),3)
        for suffix in product(range(3),repeat=max(0,2-j)):
            trial=a[:j+1]+suffix
            assert (trial>=t)==(a>=t)
            n+=1
    return n

def pivot():
    # Exhaust all ranks on a two-bit pivot with range {0,1,2,3}.
    n=0
    for rank in product(range(4),repeat=4):
        if not(rank[0]<=rank[1]<=rank[3] and rank[0]<=rank[2]<=rank[3]):
            continue
        for h in product((0,1),repeat=4):
            if not(h[0]==0 and h[1]<=h[3]==1 and h[2]<=h[3]): continue
            lo=min(a for a,b in zip(rank,h) if b)
            hi=max(a for a,b in zip(rank,h) if not b)
            if lo>=hi:
                for x in range(4):
                    for arbitrary in (0,1):
                        gate=h[x] if rank[x]==lo else arbitrary
                        assert ((rank[x]>lo) or (rank[x]>=lo and gate))==h[x]
                        n+=1
    return n

def merge(seq,up):
    if len(seq)<=1: return seq
    m=len(seq)//2
    a,b=zip(*(sorted((x,y),reverse=not up) for x,y in zip(seq[:m],seq[m:])))
    return merge(a,up)+merge(b,up)

def network(seq,up=True):
    if len(seq)<=1: return seq
    m=len(seq)//2
    return merge(network(seq[:m])+network(seq[m:],False),up)

def lookup():
    n=0
    for data in product((0,1),repeat=4):
        for queries in product(range(4),repeat=4):
            rows=[(i,0,data[i]) for i in range(4)]+[(i,1,0) for i in queries]
            ordered=network(tuple(rows))
            assert list(ordered)==sorted(rows)
            good=True
            distinct=0
            prev=-1
            for i,q,b in ordered:
                if not q: current=b
                else:
                    good=good and bool(current)
                    distinct+=int(prev!=i)
                    prev=i
            assert distinct==len(set(queries))
            assert good==all(data[i] for i in queries)
            n+=1
    return n

if __name__=="__main__":
    for check in (decoder,compare,pivot,lookup):
        print(check.__name__,check())
