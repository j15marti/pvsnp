"""Finite checks for the two-phase specialization lemma."""
from itertools import product, combinations
from random import Random

def embed(n, pins, columns):
    basis, safe, kept = {}, {}, []
    live=set(range(n))
    def reduce(v):
        mask=0
        while v and v.bit_length() in basis:
            w,rep=basis[v.bit_length()]
            v ^= w
            mask ^= rep
        return v,mask
    def put(i):
        v,mask=reduce(columns[i])
        if v:
            basis[v.bit_length()]=v,mask^(1<<i)
        return bool(v)
    for i in range(len(pins)):
        put(i)
    a=len(basis)
    basis.clear()
    h=(3*a+n-1)//n
    first=0
    while live:
        hit=False
        for v in sorted(live):
            incident=[i for i,p in enumerate(pins) if v in p[:2] and set(p[:2])<=live]
            old=basis.copy()
            selected=[i for i in incident if put(i)]
            basis=old
            if len(selected)>h:
                def label(i):
                    p=pins[i]
                    return p[2+p[:2].index(v)]
                safe[v]=min(range(3),key=lambda c:sum(label(i)==c for i in selected))
                for i in selected:
                    if label(i)!=safe[v]:
                        assert put(i)
                live.remove(v)
                first+=1
                hit=True
                break
        if not hit:
            break
    assert 2*first<=n
    while live:
        v=min(live)
        live.remove(v)
        kept.append(v)
        count=0
        for i,p in enumerate(pins):
            if p[0]==v and p[1] in live and put(i):
                safe[p[1]]=(p[3]+1)%3
                live.remove(p[1])
                count+=1
        assert count<=h
    assert len(kept)>=n-a and 2*len(kept)*(h+1)>=n
    lifts={}
    for i,p in enumerate(pins):
        if set(p[:2])<=set(kept):
            v,mask=reduce(columns[i])
            assert not v
            lifts[i]=mask^(1<<i)
    return kept,safe,lifts,first

def test():
    rng=Random(20261224)
    yes=no=high=0
    for n in range(3,8):
        pins=[(u,v,x,y) for u,v in combinations(range(n),2) for x,y in product(range(3),repeat=2)]
        for rank in (0,1,2,n,2*n,4*n):
            for style in range(3):
                cols=[rng.getrandbits(rank) if style==0 or (style==1 and u==0) or
                      (style==2 and v==u+1) else 0 for u,v,_,_ in pins]
                active,safe,lifts,count=embed(n,pins,cols)
                high+=count
                def valid(w,idx):
                    for i in idx:
                        u,v,x,y=pins[i]
                        if (w[u],w[v])==(x,y):
                            return False
                    return True
                for j in range(8):
                    child=[i for i in lifts if j==1 or (j>1 and rng.randrange(3)==0)]
                    image=0
                    for i in child:
                        image^=lifts[i]
                    parent=[i for i in range(len(pins)) if image>>i&1]
                    syndrome=0
                    for i in parent:
                        syndrome^=cols[i]
                    assert syndrome==0
                    small={w for w in product(range(3),repeat=len(active)) if valid(dict(zip(active,w)),child)}
                    assert all(valid({**safe,**dict(zip(active,w))},parent) for w in small)
                    big={tuple(w[i] for i in active) for w in product(range(3),repeat=n) if valid(w,parent)}
                    assert big==small
                    yes+=bool(small)
                    no+=not small
    print("YES",yes,"NO",no,"high-rank retirements",high)

if __name__=="__main__":
    test()
