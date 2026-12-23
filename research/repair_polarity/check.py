"""All finite checks use Python 3.10+ and the standard library. Run without -O."""
from itertools import product, permutations, combinations
from math import isqrt
import csv, hashlib, sys

def edges(s):
    """Four forward arcs per site, retaining multiplicities and loops."""
    for a,b in product(range(s),repeat=2):
        for t in (0,1):
            yield a*s+b, ((a+2*b+t)%s)*s+b
            yield a*s+b, a*s+(b+2*a+t)%s

def rotations(q):
    return [tuple((x+j)%q for j in range(q)) for x in range(q)]

def core(q,s):
    # Entries (coordinate, forbidden residue). No width padding yet.
    yield ((0,0),(1,0))
    for v in range(s*s):
        i=q*v
        for a,b in product(range(q),repeat=2):
            if (a,b)!=(0,0) and b!=(a+1)%q:
                yield ((i,a),(i+1,b))
        for a,b in [(0,0)]+[(r,(r+1)%q) for r in range(q)]:
            for j in range(2,q):
                want=0 if a==b else (a+j)%q
                for c in range(q):
                    if c!=want: yield ((i,a),(i+1,b),(i+j,c))
    for u,v in edges(s):
        if u==v: continue
        for u1,v1 in ((u,v),(v,u)):
            for j in (0,1):
                for a in range(1,q):
                    yield ((q*u1,0),(q*u1+1,0),(q*v1+j,a))

def forbid(q,pairs):
    return tuple((q*i+((1-a)%q),1) for i,a in pairs)

def pad(q,k,c):
    used={i for i,_ in c}
    assert len(c)==len(used)<=k
    extra=[i for i in range(k) if i not in used][:k-len(c)]
    for vals in product(range(q),repeat=len(extra)):
        yield c+tuple(zip(extra,vals))

def formula(q,k,s,bans,pins,controls):
    for c in core(q,s): yield from pad(q,k,c)
    for b in bans: yield from pad(q,k,forbid(q,b))
    for i in pins:
        for t in range(1,q): yield from pad(q,k,forbid(q,[(i,t)]))
    for i,bit in controls:
        yield ((q*i,1-bit),)+tuple((q*j+1,1) for j in pins[:k-1])

def d(c,x):
    return int(all(x[i]==a for i,a in c))

def profile(q,k):
    # 9 blocks. Two data blocks, linked by a forbidden pair; rest pinned.
    pins=list(range(2,9))
    bans=[[(i,t)] for i in range(2) for t in range(2,q)]+[[(0,1),(1,1)]]
    words=rotations(q)
    for a,b in product(range(2),repeat=2):
        code=words[a]+words[b]+words[0]*7
        assert sum(v!=0 for v in code)==9*(q-1)
        assert not any(d(c,code) for c in core(q,3))
    # Full expanded physical stream for a YES input; compare two other states.
    seed=(0,)*(9*q)
    yes=words[1]+words[0]*8
    bad=words[1]*2+words[0]*7
    digest=hashlib.sha256()
    totals=[0,0,0]; n=0
    for c in formula(q,k,3,bans,pins,[(0,1),(1,0)]):
        assert len(set(i for i,a in c))==len(c)==k
        digest.update(bytes(v for pair in c for v in pair))
        for j,x in enumerate((seed,yes,bad)): totals[j]+=d(c,x)
        n+=1
    assert totals==[1,0,2],totals
    # Changing the last unit control forces the forbidden pair.
    for a,b in product(range(q),repeat=2):
        x=words[a]+words[b]+words[0]*7
        for ctl in (0,1):
            controls=[((0,0),),((q,1-ctl),)]
            v=sum(d(forbid(q,c),x) for c in bans)+sum(d(c,x) for c in controls)
            assert (v==0)==((a,b,ctl)==(1,0,0))
    return n,digest.hexdigest()

def local(q):
    # Exact allowed words for a block.
    cs=[c for c in list(core(q,1))[1:]]
    legal={x for x in product(range(q),repeat=q) if not any(d(c,x) for c in cs)}
    assert legal==set(rotations(q))|{(0,)*q}
    for a,b in product(range(q),repeat=2):
        assert ((a+q-b)%q>0)==(a!=b)
    for s in (2,3,4):
        es=list(edges(s))
        for mask in range(1,1<<(s*s)):
            size=mask.bit_count()
            cross=sum(((mask>>a)^(mask>>b))&1 for a,b in es)
            assert cross+1e-9 >= (8-5*2**.5)*size*(1-size/(s*s))

def solve(n,E):
    # Memoized layered decision DAG with input-dependent short circuit.
    from functools import lru_cache
    by=[[] for _ in range(n)]
    for i,j,k in sorted(E): by[i].append((1<<j,1<<k))
    @lru_cache(None)
    def visit(i,B,C):
        if i==n: return True
        return any(not (b&B or c&C) and visit(i+1,B|b,C|c) for b,c in by[i])
    return visit(0,0,0)

def routes(n,triples):
    # Source triples have one switchable internal triple and six fixed choices each.
    on=[]; fixed=set()
    for t,(a,b,c) in enumerate(triples):
        u=n+3*t
        on.append((u,u,u))
        fixed.update([(a,u+1,u+1),(u+1,b,u+2),(u+2,u+2,c),
                      (u,u+1,u+2),(u+1,u+2,u),(u+2,u,u+1)])
    return n+3*len(on),fixed,on

def gadgets():
    # Local covers, allowing optional external legs.
    _,fixed,on=routes(1,[(0,0,0)])
    options=sorted(fixed)+on
    signatures=[]
    for mask in range(128):
        chosen=[t for i,t in enumerate(options) if mask>>i&1]
        if all(all(sum(e[j]==v for e in chosen)==1 for v in (1,2,3)) for j in range(3)):
            signatures.append((bool(mask>>6),tuple(sum(e[j]==0 for e in chosen) for j in range(3))))
    assert sorted(signatures)==[(False,(0,0,0)),(True,(1,1,1))]
    for r in (2,3):
        templates=[list(product(range(2),repeat=3))] if r==2 else []
        templates.append([(i,j,i) for i,j in product(range(r),repeat=2)])
        for E in templates:
            n,f,o=routes(r,E)
            for mask in range(1<<len(E)):
                active={e for t,e in enumerate(E) if mask>>t&1}
                expected=any(all((i,p[i],z[i]) in active for i in range(r))
                             for p in permutations(range(r)) for z in permutations(range(r)))
                assert solve(n,f|{e for t,e in enumerate(o) if mask>>t&1})==expected
                if r==2 and len(E)==8:
                    assert solve(r,active)==expected
                    z=[0,0,2,-1,-1]
                    pad={e for e in product(range(5),repeat=3)
                         if max(e)>=2 and sum(z[i] for i in e)>=0}|active
                    assert all(len({(e[i],e[j]) for e in pad})==25 for i,j in combinations(range(3),2))
                    assert solve(5,pad)==expected

def main():
    if not __debug__: raise RuntimeError('Checks require assertions.')
    gadgets()
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow(['q','k','blocks','width_k_rows','seed_failures','yes_failures','bad_failures','ordered_stream_sha256'])
    for q in (4,5,6):
        local(q)
        for k in (4,5,6):
            n,h=profile(q,k)
            w.writerow([q,k,9,n,1,0,2,h])
if __name__=='__main__': main()
