#!/usr/bin/env python3
"""Exact controls for source-bound sparse Taylor fingerprints.

This is a finite mathematical implementation audit, not a universal SAT solver.
All coefficients use integers or exact fractions. Sparse expansions are controls
only; arithmetic-DAG hash evaluation does not expand intermediate polynomials.
"""
from collections import Counter
from fractions import Fraction
from math import comb, factorial
from pathlib import Path
from random import Random
import json


def clean(p):
    return {e:c for e,c in p.items() if c}


def poly_add(p,q):
    out=dict(p)
    for e,c in q.items(): out[e]=out.get(e,0)+c
    return clean(out)


def poly_scale(p,c): return clean({e:a*c for e,a in p.items()})


def poly_mul(p,q):
    out={}
    for e,a in p.items():
        for f,b in q.items():
            g=tuple(x+y for x,y in zip(e,f))
            out[g]=out.get(g,0)+a*b
    return clean(out)


def jet_add(a,b): return [x+y for x,y in zip(a,b)]


def jet_mul(a,b):
    s=len(a)
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(s)]


def jet_power(a,h):
    out=[1]+[0]*(len(a)-1)
    while h:
        if h&1: out=jet_mul(out,a)
        h//=2
        if h: a=jet_mul(a,a)
    return out


def nilpotent_power(a,h):
    assert a[0]==1
    s=len(a)
    u=list(a);u[0]-=1
    out=[0]*s
    v=[1]+[0]*(s-1)
    for k in range(s):
        out=jet_add(out,[comb(h,k)*c for c in v])
        v=jet_mul(v,u)
    return out


def jet(p,D,s):
    B=D+1
    out=[0]*s
    for e,c in p.items():
        E=sum(a*B**i for i,a in enumerate(e))
        for k in range(s): out[k]+=c*comb(E,k)
    return out


def determinant(a):
    a=[[Fraction(x) for x in row] for row in a]
    n=len(a);out=Fraction(1)
    for j in range(n):
        p=next((i for i in range(j,n) if a[i][j]),None)
        if p is None:return Fraction(0)
        if p!=j:a[p],a[j]=a[j],a[p];out=-out
        z=a[j][j];out*=z
        for k in range(j,n):a[j][k]/=z
        for i in range(j+1,n):
            z=a[i][j]
            for k in range(j,n):a[i][k]-=z*a[j][k]
    return out


def evaluate_dag(nodes,n,D,s):
    """Jet hash and independent polynomial expansion on one shared grammar."""
    hashes=[];polys=[];caps=[];degrees=[]
    for node in nodes:
        op=node[0]
        if op=='const':
            p=clean({(0,)*n:node[1]});h=[node[1]]+[0]*(s-1)
            cap=int(node[1]!=0);deg=[0]*n
        elif op=='var':
            e=tuple(int(i==node[1]) for i in range(n));p={e:1}
            weight=(D+1)**node[1];h=[comb(weight,k) for k in range(s)]
            cap=1;deg=list(e)
        else:
            i,j=node[1:]
            if op=='add':
                p=poly_add(polys[i],polys[j]);h=jet_add(hashes[i],hashes[j])
                cap=caps[i]+caps[j];deg=[max(a,b) for a,b in zip(degrees[i],degrees[j])]
            else:
                p=poly_mul(polys[i],polys[j]);h=jet_mul(hashes[i],hashes[j])
                cap=caps[i]*caps[j];deg=[a+b for a,b in zip(degrees[i],degrees[j])]
        hashes.append(h);polys.append(p);caps.append(cap);degrees.append(deg)
        assert h==jet(p,D,s)
        assert len(p)<=cap
    return hashes,polys,caps,degrees


def main():
    rng=Random(20261211)
    checks=Counter()
    def random_poly(n,D,terms):
        p={}
        for _ in range(terms):
            e=tuple(rng.randrange(D+1) for _ in range(n))
            p[e]=p.get(e,0)+rng.randint(-5,5)
        return clean(p)
    for _ in range(500):
        n=rng.randint(1,4);D=rng.randint(1,5)
        p=random_poly(n,D,rng.randint(0,8))
        s=max(1,len(p))
        assert (not any(jet(p,D,s)))==(not p)
        checks['sparse_exact_zero']+=1
        q=p if rng.randrange(4)==0 else random_poly(n,D,rng.randint(0,8))
        s=max(1,len(p)+len(q))
        assert (jet(p,D,s)==jet(q,D,s))==(p==q)
        checks['difference_budget_identity']+=1
        ell=rng.randint(1,9)
        assert jet(poly_add(p,q),2*D,ell)==jet_add(jet(p,2*D,ell),jet(q,2*D,ell))
        assert jet(poly_mul(p,q),2*D,ell)==jet_mul(jet(p,2*D,ell),jet(q,2*D,ell))
        checks['addition_homomorphism']+=1
        checks['multiplication_homomorphism']+=1
    for r in range(1,9):
        for _ in range(30):
            es=sorted(rng.sample(range(80),r))
            mat=[[comb(e,k) for e in es] for k in range(r)]
            expected=Fraction(1)
            for i in range(r):
                expected/=factorial(i)
                for j in range(i+1,r):expected*=es[j]-es[i]
            assert determinant(mat)==expected!=0
            checks['binomial_vandermonde_determinants']+=1
    for s in range(1,17):
        p={(i,):(-1)**(s-i)*comb(s,i) for i in range(s+1)}
        assert len(p)==s+1 and jet(p,s,s)==[0]*s
        assert jet(p,s,s+1)[s]==1
        checks['uncertified_sparsity_failure']+=1
    for m in range(1,17):
        H=2**m;p={(H,):1,(0,):-1}
        assert jet(p,H,2)==[0,H]
        assert all(c%2==0 for c in jet(p,H,2))
        checks['positive_characteristic_failure']+=1
        checks['succinct_degree_positive_control']+=1
    # The hash is not a homomorphism out of the Boolean quotient.
    assert jet({(2,):1,(1,):-1},2,3)==[0,1,1]
    checks['boolean_quotient_failure']+=1
    # Kronecker degree-box mismatch can identify different monomials.
    assert jet({(2,0):1,(0,1):-1},1,4)==[0]*4
    assert any(jet({(2,0):1,(0,1):-1},2,2))
    checks['degree_box_failure']+=1
    # Scalar hashes commute even if the original words should not.
    x=[1,1,0,0];y=[1,2,1,0]
    assert jet_mul(x,y)==jet_mul(y,x)
    checks['noncommutative_order_failure']+=1
    for _ in range(120):
        n=rng.randint(1,4)
        nodes=[('const',rng.randint(-3,3))]+[('var',i) for i in range(n)]
        for _ in range(10):
            a=rng.randrange(len(nodes));b=rng.randrange(len(nodes))
            nodes.append((rng.choice(['add','mul']),a,b))
        hashes,polys,caps,degrees=evaluate_dag(nodes,n,1024,rng.randint(1,9))
        assert all(max(d)<=1024 for d in degrees)
        checks['shared_dag_node_hashes']+=len(nodes)
        checks['syntactic_support_caps']+=len(nodes)
    for _ in range(200):
        s=rng.randint(1,10)
        a=[1]+[rng.randint(-4,4) for _ in range(s-1)]
        H=rng.randrange(80)
        assert nilpotent_power(a,H)==jet_power(a,H)
        checks['unit_jet_power_identity']+=1
    huge=2**100
    s=12
    direct=nilpotent_power([1,1]+[0]*(s-2),huge)
    assert direct==[comb(huge,k) for k in range(s)]
    assert direct==jet_power([1,1]+[0]*(s-2),huge)
    checks['huge_index_unit_power']+=1
    result={'seed':20261211,'arithmetic':'exact integers and fractions',
      'checks':dict(checks),'total_checks':sum(checks.values()),'failures':0,
      'large_index_example':{'H':'2^100','jet_length':s,
                            'largest_coefficient_bits':max(abs(x).bit_length() for x in direct)},
      'scope':'Formal characteristic-zero polynomials; source support and degree bounds are mandatory. No general SAT or compressed-history theorem.'}
    path=Path(__file__).with_name('exact_jet_results.json')
    path.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
