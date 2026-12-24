"""Check the branch embedding lemma by enumeration, including NO cases."""
from itertools import combinations, product
from random import Random

def embed(n, rows):
    active=set(range(n))
    safe={}
    basis={}
    def reduce(col):
        combo=0
        while col and col.bit_length() in basis:
            v,code=basis[col.bit_length()]
            col ^= v
            combo ^= code
        return col,combo
    pins=list(rows)
    for j,(u,v,x,y) in enumerate(pins):
        if u not in active or v not in active:
            continue
        val,combo=reduce(rows[pins[j]])
        if val:
            basis[val.bit_length()]=(val,combo^(1<<j))
            active.remove(u)
            safe[u]=(x+1)%3
    lifts={}
    for j,pin in enumerate(pins):
        if set(pin[:2])<=active:
            val,combo=reduce(rows[pin])
            assert not val
            lifts[pin]=combo^(1<<j)
    return sorted(active),safe,lifts

def valid(w,pins):
    return all((w[u],w[v])!=(x,y) for u,v,x,y in pins)

def run():
    random=Random(371)
    counts=[0,0]
    for trial in range(60):
        n=5
        pins=[(i,j,x,y) for i,j in combinations(range(n),2) for x,y in product(range(3),repeat=2)]
        random.shuffle(pins)
        rows={p:random.getrandbits(trial%4) for p in pins}
        active,safe,lifts=embed(n,rows)
        assert len(active)>=n-trial%4
        for case in range(12):
            child=[p for p in lifts if case==1 or (case>1 and random.randrange(2))]
            code=0
            for p in child:
                code ^= lifts[p]
            image=[p for j,p in enumerate(pins) if code>>j&1]
            syndrome=0
            for p in image:
                syndrome ^= rows[p]
            assert syndrome==0
            witnesses={w for w in product(range(3),repeat=len(active)) if valid(dict(zip(active,w)),child)}
            for w in witnesses:
                assert valid({**safe,**dict(zip(active,w))},image)
            projected={tuple(w[i] for i in active) for w in product(range(3),repeat=n) if valid(w,image)}
            assert projected==witnesses
            counts[bool(witnesses)]+=1
    print("NO, YES",counts)

if __name__=="__main__":
    run()
