"""Exhaustive matching encoders/decoders on small paired promises."""
from itertools import product

def check(b,r,s,q):
    h=min(b*r,s+q)
    rows=[[i*r+j for j in range(r)] for i in range(b)]
    splits=[]
    for _ in range(h-b):
        splits.append([next(a for a in rows if len(a)>1).pop()])
    nq=max(0,h-s)
    probes=splits[:nq]
    stored=rows+splits[nq:]
    assert len(stored)<=s and len(probes)<=q
    assert sum(len(a)-1 for a in stored)==max(0,b*r-s-q)
    pairs=[(x,y) for x in range(1<<r) for y in range(1<<r) if x*y==0]
    count=0
    for state in product(pairs,repeat=b):
        clean=[True]*b
        for a in stored+probes:
            i=a[0]//r
            clean[i]&=all(not (state[i][0]>>(j%r)&1) for j in a)
        assert all(state[i][int(not clean[i])]==0 for i in range(b))
        count+=1
    return count

if __name__=="__main__":
    print(sum(check(b,r,s,q) for b,r in [(1,4),(2,3),(3,2),(3,3)]
              for s in range(b,b*r+1) for q in range(b*r+1)))
