#!/usr/bin/env python3
"""Finite controls for unique-witness Fourier evaluation through feedback/syndromes.
Uses only stdlib. Tests are not proofs of the general conjecture.
"""
from itertools import product
from random import Random

def parity(x):
    return x.bit_count() & 1

def rref(rows, n):
    a = list(rows)
    pivots = []
    k = 0
    for j in range(n):
        t = next((i for i in range(k, len(a)) if (a[i] >> j) & 1), None)
        if t is None:
            continue
        a[k], a[t] = a[t], a[k]
        for i in range(len(a)):
            if i != k and (a[i] >> j) & 1:
                a[i] ^= a[k]
        pivots.append(j)
        k += 1
    return a, pivots

def rank(rows, n):
    return len(rref(rows, n)[1])

def solve(rows, rhs, n):
    a, piv = rref([r | (b << n) for r,b in zip(rows,rhs)], n)
    if any(v == 1<<n for v in a):
        return None
    return sum(((a[i] >> n) & 1)<<p for i,p in enumerate(piv))

def nullspace(rows, n):
    a,piv = rref(rows,n)
    out = []
    for j in range(n):
        if j not in piv:
            out.append((1<<j) | sum(((a[i]>>j)&1)<<p for i,p in enumerate(piv)))
    return out

def columns(rows, n):
    return [sum(((r>>j)&1)<<i for i,r in enumerate(rows)) for j in range(n)]

def affine(f, x):
    return parity(f[0] & x) ^ f[1]

def valid(qs, x):
    return all((affine(l,x)&affine(r,x)) == affine(p,x) for l,r,p in qs)

def find_local(qs,d,k):
    """Find local coefficients whose residual rank is <= k, or None."""
    choices=[[(a,b,p[0] ^ (l[0] if a else 0) ^ (r[0] if b else 0))
              for a,b in product(range(2),repeat=2)] for l,r,p in qs]
    def rec(basis):
        selected=[]
        for opts in choices:
            hit=next(((a,b) for a,b,v in opts if rank(basis+[v],d)==len(basis)),None)
            if hit is not None:
                selected.append(hit)
                continue
            if len(basis)==k: return None
            for v in set(v for _,_,v in opts):
                got=rec(basis+[v])
                if got is not None: return got
            return None
        return selected
    return rec([])

def syndrome_count(qs, d, local, use_trellis=True):
    """Returns exact integer count, one witness, and maximum active cut width.
    local supplies (alpha,beta) for each affine correction P.
    """
    h=len(qs)
    residual=[p[0] ^ (l[0] if a else 0) ^ (r[0] if b else 0)
              for (l,r,p),(a,b) in zip(qs,local)]
    basis=[]
    for f in residual:
        if rank(basis+[f],d)>len(basis):
            basis.append(f)
    ell=len(basis)
    Bcols=columns(basis,d)
    gamma=[solve(Bcols, [(f>>j)&1 for j in range(d)],ell) for f in residual]
    delta=[p[1] ^ (l[1] if a else 0) ^ (r[1] if b else 0)
           for (l,r,p),(a,b) in zip(qs,local)]
    rows=[f[0] for l,r,p in qs for f in (l,r)] + basis
    constants=[f[1] for l,r,p in qs for f in (l,r)] + [0]*ell
    c=sum(v<<j for j,v in enumerate(constants))
    k=len(rows)
    H=nullspace(columns(rows,d),k)
    cols=columns(H,k)
    e=len(H)
    target0=sum(parity(r&c)<<j for j,r in enumerate(H))
    total,witness,max_width=0,None,0
    for g in range(1<<ell):
        target=target0
        for j in range(ell):
            if (g>>j)&1: target ^= cols[2*h+j]
        active=[]
        forced=0
        for i,((a,b),di,gi) in enumerate(zip(local,delta,gamma)):
            allowed = [u+2*v for u,v in product(range(2),repeat=2)
                       if (u&v) ^ (a&u) ^ (b&v) ^ di ^ parity(gi&g) == 0]
            assert len(allowed) in (1,3)
            if len(allowed)==1:
                w=allowed[0]
                target ^= (cols[2*i] if w&1 else 0) ^ (cols[2*i+1] if w&2 else 0)
                forced |= w<<(2*i)
            else:
                active.append((i,allowed))
        acols=[cols[2*i+j] for i,_ in active for j in (0,1)]
        allrank=rank(acols,e)
        if rank(acols+[target],e)>allrank:
            continue
        dp={0:(1,forced)}
        for j,(i,allowed) in enumerate(active):
            left=acols[:2*(j+1)]
            right=acols[2*(j+1):]
            rr=rank(right,e)
            width=rank(left,e)+rr-allrank
            max_width=max(max_width,width)
            nd={}
            for z,(count,word) in dp.items():
                for w in allowed:
                    nz=z ^ (cols[2*i] if w&1 else 0) ^ (cols[2*i+1] if w&2 else 0)
                    if use_trellis and rank(right+[target^nz],e)>rr: continue
                    old,oldword=nd.get(nz,(0,word | (w<<(2*i))))
                    nd[nz]=(old+count,oldword)
            dp=nd
            if use_trellis: assert len(dp)<=1<<width
        cnt,word=dp.get(target,(0,0))
        if cnt:
            total+=cnt
            if witness is None:
                y=word | (g<<(2*h))
                witness=solve(rows,[((y^c)>>j)&1 for j in range(k)],d)
                assert witness is not None and valid(qs,witness)
    return total*(1<<(d-rank(rows,d))),witness,max_width

def degree(vals):
    a=list(vals)
    for j in range((len(a)-1).bit_length()):
        for i in range(len(a)):
            if i&(1<<j): a[i]^=a[i^(1<<j)]
    return max((i.bit_count() for i,v in enumerate(a) if v),default=-1),a

def moment_tests(rng):
    tested=total_unique=slack_one=0
    for _ in range(1000):
        h=rng.randrange(1,4); d=rng.randrange(1,6); b=rng.randrange(1,5)
        qs=[tuple((rng.randrange(1<<(d+b)),rng.randrange(2)) for _ in range(3)) for _ in range(h)]
        fibers=[[u for u in range(1<<d) if valid(qs,u|(w<<d))] for w in range(1<<b)]
        s=2*h-d
        for obs in range(1<<d):
            vals=[sum((u&obs)==obs for u in fs)&1 for fs in fibers]
            deg,_=degree(vals)
            assert deg==-1 or deg<=s+obs.bit_count()
            tested+=1
        if all(len(fs)==1 for fs in fibers):
            total_unique+=1
            if s==1:
                slack_one+=1
                high=[]
                for j in range(d):
                    _,a=degree([(fs[0]>>j)&1 for fs in fibers])
                    high.append(sum(v<<i for i,v in enumerate(a) if i.bit_count()>=2))
                assert rank(high,1<<b)<=1
    # Nonvacuous complete example: one AND output plus optional private pins.
    qs=[((1<<1,0),(1<<2,0),(1,0))]
    vals=[next(u for u in range(2) if valid(qs,u|(w<<1))) for w in range(4)]
    assert vals==[0,0,0,1] and degree(vals)[0]==2
    return tested,total_unique,slack_one

def main():
    rng=Random(20261227)
    for _ in range(1200):
        h=rng.randrange(1,5); d=rng.randrange(0,2*h+2)
        forms=[rng.randrange(1<<d) for _ in range(rng.randrange(0,4))]
        qs=[]; local=[]
        for i in range(h):
            l=(rng.randrange(1<<d),rng.randrange(2)); r=(rng.randrange(1<<d),rng.randrange(2))
            a,b=rng.randrange(2),rng.randrange(2)
            p=(0,rng.randrange(2))
            v=(l[0] if a else 0) ^ (r[0] if b else 0)
            for f in forms:
                if rng.randrange(2): v^=f
            qs.append((l,r,(v,p[1]))); local.append((a,b))
        expected=sum(valid(qs,x) for x in range(1<<d))
        count, wit, width=syndrome_count(qs,d,local)
        assert count==expected and (wit is not None)==bool(expected)
    for _ in range(300):
        h=rng.randrange(1,5); d=rng.randrange(1,7)
        qs=[tuple((rng.randrange(1<<d),rng.randrange(2)) for _ in range(3)) for _ in range(h)]
        best=min(rank([p[0] ^ (l[0] if a else 0) ^ (r[0] if b else 0)
                       for (l,r,p),(a,b) in zip(qs,loc)],d)
                 for loc in product(list(product(range(2),repeat=2)),repeat=h))
        assert find_local(qs,d,best) is not None
        if best: assert find_local(qs,d,best-1) is None
        local=find_local(qs,d,best)
        assert rank([p[0] ^ (l[0] if a else 0) ^ (r[0] if b else 0)
                     for (l,r,p),(a,b) in zip(qs,local)],d)==best
    print("300 optimal shared-feedback rank searches matched exhaustive local choices")
    print("1200 random exact-count and recovered-witness controls passed")
    m,t,s=moment_tests(rng)
    print(f"{m} parity-moment degree controls passed; {t} total unique families, {s} of slack one")
    # Exact high-degree excess for r independent product outputs.
    for k in range(1,6):
        vals=[int(w==(1<<(2*k))-1) for w in range(1<<(2*k))]
        assert degree(vals)[0]-k==k
    print("Independent-product degree-excess controls passed (k=1..5)")
if __name__=="__main__":
    main()
