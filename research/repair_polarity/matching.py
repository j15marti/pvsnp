"""Canonical matching compiler and independent checks. Python 3.10+, no dependencies.
python3 matching.py --emit 2 4 5 0x81 > example.txt
Rows contain k tokens i:a, each meaning that zero-based coordinate i differs from a.
"""
from itertools import product,permutations
from math import isqrt
import argparse
from check import formula, rotations, d, solve

def template(r,q,k,mask):
    # Boolean edge variables followed by three arrays of OR prefixes.
    ts=list(product(range(r),repeat=3))
    b=len(ts)
    p=5*b
    s=isqrt(p+k-2)+1
    ids=list(range(p,s*s))
    controls=[(4*b+i,(mask>>i)&1) for i in range(b)]
    bans=[[(i,t)] for i in range(p) for t in range(2,q)]
    bans.extend([[(i,1),(4*b+i,0)] for i in range(b)])
    t=b
    for j in range(3):
        groups=[[] for _ in range(r)]
        for i,e in enumerate(ts): groups[e[j]].append(i)
        for a in range(r):
            prior=None
            for i in groups[a]:
                # next = prior OR edge, no simultaneous ones
                for x,y,z in product(range(2),repeat=3):
                    if prior is None and x: continue
                    if x+y!=z:
                        bans.append(([] if prior is None else [(prior,x)])+[(i,y),(t,z)])
                prior=t
                t+=1
            bans.append([(prior,0)])
    assert t==4*b and len(ids)>=k-1
    return s,bans,ids,controls

def emit(r,q,k,mask):
    assert r>=1 and 4<=q<=6 and 4<=k<=6 and 0<=mask<1<<(r**3)
    s,bans,pins,ctl=template(r,q,k,mask)
    print('# domain',q,'width',k,'coordinates',q*s*s,'initial value 0')
    for row in formula(q,k,s,bans,pins,ctl):
        print(' '.join(f'{i}:{a}' for i,a in row))

def augment(r,m):
    owner={}
    def visit(i,seen):
        for j in range(r):
            if j in seen or not m>>(i*r+j)&1: continue
            seen.add(j)
            if j not in owner or visit(owner[j],seen):
                owner[j]=i
                return True
        return False
    return all(visit(i,set()) for i in range(r))

def checks():
    # All 256 side-two masks, all 256 candidate subsets.
    ts=list(product(range(2),repeat=3))
    for m in range(256):
        s,bans,pins,ctl=template(2,4,4,m)
        accepted=0
        for sub in range(256):

            bits=[(sub>>i)&1 for i in range(8)]
            for j,a in product(range(3),range(2)):
                acc=0
                for i,e in enumerate(ts):
                    if e[j]==a:
                        acc|=bits[i]
                        bits.append(acc)
            assert ctl==[(32+i,(m>>i)&1) for i in range(8)]
            bits.extend(v for i,v in ctl)
            if not any(all(bits[i]==a for i,a in row) for row in bans):
                accepted+=1
        assert bool(accepted)==solve(2,{e for i,e in enumerate(ts) if m>>i&1})
    print('256 side-two masks: Boolean matching recurrence')
    # Evaluate a fully expanded side-two instance (triples 000,111).
    s,bans,pins,ctl=template(2,4,4,129)
    values=[1,0,0,0,0,0,0,1]
    for j,a in product(range(3),range(2)):
        flag=0
        for i,e in enumerate(ts):
            if e[j]==a:
                flag|=values[i]
                values.append(flag)
    values.extend(v for i,v in ctl)
    values.extend([0]*len(pins))
    x=sum((rotations(4)[v] for v in values),())
    seed=(0,)*len(x)
    count=failures=0
    for c in formula(4,4,s,bans,pins,ctl):
        assert not d(c,x)
        failures+=d(c,seed)
        count+=1
    assert failures==1 and sum(v!=0 for v in x)==3*s*s
    print('full side-two YES / seed check',count,'clauses')
    for r in range(1,5):
        ps=[sum(1<<(i*r+j) for i,j in enumerate(p)) for p in permutations(range(r))]
        for mask in range(1<<(r*r)):
            assert augment(r,mask)==any(mask&p==p for p in ps)
        print('augmenting path cross-check',r,1<<(r*r))
    # Test erasure including a non-monotone implementation of matching.
    # DNF terms test every edge and nonedge of a YES assignment.
    r=3
    good=[m for m in range(512) if augment(r,m)]
    for z in range(512):
        surviving=[m for m in good if m==(511^z)]
        for m in range(512):
            hz=any(t&m==t for t in surviving)
            assert not hz or m in good
    print('262144 mask/input pairs: exact-test DNF erasure soundness')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Checks require assertions.')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--emit',nargs=4,metavar=('SIDE','Q','K','MASK'))
    args=parser.parse_args()
    if args.emit: emit(*(int(z,0) for z in args.emit))
    else: checks()
