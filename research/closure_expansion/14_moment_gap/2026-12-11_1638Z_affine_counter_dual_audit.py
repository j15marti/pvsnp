from fractions import Fraction as F
from random import Random
from math import comb
from itertools import combinations
from functools import reduce

def parity(x): return x.bit_count() & 1

def gram_min(rows,n,q):
    # Independent reference: raw squarefree integer monomials, not characters.
    masks=[u for u in range(1,1<<n) if u.bit_count()<=q]
    basis=[]
    for u in masks:
        v=[F(int((z&u)==u)) for z in rows]
        for b,norm in basis:
            c=sum(x*y for x,y in zip(v,b))/norm
            if c:v=[x-c*y for x,y in zip(v,b)]
        norm=sum(x*x for x in v)
        if norm:basis.append((v,norm))
    return F(len(rows))-sum(sum(b)**2/norm for b,norm in basis)

def predict(cols,b,n,q):
    groups={}
    for u in range(1<<n):
        if u.bit_count()>q:continue
        key=tuple(parity(u&c) for c in cols)
        s=parity(u&b)
        if key in groups and groups[key]!=s:return F(0)
        groups[key]=s
    return F(1<<len(cols),len(groups))

def dual_distance(cols,b,n):
    return min((u.bit_count() for u in range(1<<n) if parity(u&b) and all(not parity(u&c) for c in cols)),default=n+1)

def rows_for(cols,b):
    r=[b]
    for c in cols:r += [x^c for x in r]
    return r

def main():
    rng=Random(20261211);cases=checks=thresholds=0
    for n in range(1,7):
        for trial in range(35):
            cols=[rng.randrange(1<<n) for _ in range(rng.randrange(0,5))];b=rng.randrange(1<<n);rows=rows_for(cols,b);s=dual_distance(cols,b,n)
            cases+=1
            for q in range((n+1)//2+1):
                a=gram_min(rows,n,q);p=predict(cols,b,n,q)
                assert a==p,(cols,b,n,q,a,p)
                assert (a<1)==(s<=2*q and 0 not in rows)
                checks+=1;thresholds+=1
    cylinder_rows=0;formula_checks=0
    for h in range(1,11):
        n=2*h+1;cols=[(3<<(2*i))|(1<<(2*h)) for i in range(h)]
        for b in (0,1):
            rows=rows_for(cols,b<<(2*h));cylinder_rows+=len(rows)
            assert (0 in rows)==(b==0)
            for q in range((h+1)//2+1):
                reduced_cols=[(1<<i)|(1<<h) for i in range(h)]
                val=predict(reduced_cols,b<<h,h+1,q)
                if 2*q<h+1:assert val==F(2**h,sum(comb(h+1,i) for i in range(q+1)))
                elif b:assert val==0
                else:assert val==1
                formula_checks+=1
    x3c_checks=0
    for k in (1,2,3):
        U=(1<<(3*k))-1; universe=[sum(1<<i for i in s) for s in combinations(range(3*k),3)]
        for _ in range(24):
            sets=rng.sample(universe,rng.randrange(0,min(10,len(universe))+1))
            exact=any(sum(v.bit_count() for v in t)==U.bit_count() and reduce(int.__or__,t,0)==U for t in combinations(sets,k))
            r=1 if k%2 else 2; fallback=k+r+1
            low=r+fallback
            for e in range(1<<len(sets)):
                syndrome=0
                for i,v in enumerate(sets):
                    if e>>i&1: syndrome^=v
                if syndrome==U: low=min(low,r+e.bit_count())
            assert (low<=k+r)==exact
            x3c_checks+=1
    print(dict(x3c_checks=x3c_checks,random_affine_maps=cases,raw_rational_gram_checks=checks,threshold_checks=thresholds,cylinder_witness_rows=cylinder_rows,cylinder_formula_checks=formula_checks))

if __name__=='__main__':main()
