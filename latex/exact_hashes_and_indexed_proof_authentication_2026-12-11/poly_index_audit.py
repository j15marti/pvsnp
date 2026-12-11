#!/usr/bin/env python3
"""Exact audit of polynomially indexed sparse identities.

A term is (coefficient polynomial in j, exponent polynomials in j).
Coefficient arrays are ascending. Exponent coefficients are nonnegative
integers, making all expanded exponents valid on j >= 0.
No claim is made for an arbitrary Boolean circuit used as an index.
"""
from math import comb
from random import Random
from collections import Counter
from pathlib import Path
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0: p.pop()
    return tuple(p)


def degree(p): return len(trim(p))-1


def eval_poly(p, j):
    v = 0
    for c in reversed(p): v = v*j+c
    return v


def mul_poly(p, q):
    out = [0]*(len(p)+len(q)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(q): out[i+j] += a*b
    return trim(out)


def terms_at(terms, j):
    out = Counter()
    for c,es in terms:
        powers = tuple(eval_poly(e,j) for e in es)
        assert all(e >= 0 for e in powers)
        out[powers] += eval_poly(c,j)
    return {e:c for e,c in out.items() if c}


def jet_of_dict(p, B, s):
    ans = [0]*s
    for es,c in p.items():
        E = sum(e*B**i for i,e in enumerate(es))
        for k in range(s): ans[k] += c*(comb(E,k) if E >= k else 0)
    return ans


def check_family(terms, H):
    assert H >= 1 and terms
    n = len(terms[0][1])
    assert all(len(es)==n for c,es in terms)
    assert all(all(a >= 0 for a in e) for c,es in terms for e in es)
    s = len(terms)
    eta = max(degree(c) for c,es in terms)
    delta = max(degree(e) for c,es in terms for e in es)
    D = max(eval_poly(e,H-1) for c,es in terms for e in es)
    B = max(2,D+1)
    bound = eta+(s-1)*delta
    q = min(H,bound+1)
    width_bits = 0
    for j in range(q):
        v = jet_of_dict(terms_at(terms,j),B,s)
        width_bits = max(width_bits,max((abs(a).bit_length() for a in v),default=0))
        if any(v):
            return False, dict(sparsity_cap=s,eta=eta,delta=delta,
                              degree_bound=bound,sample_bound=q,
                              samples_used=j+1,degree_box_bits=D.bit_length(),
                              largest_sample_jet_bits=width_bits)
    return True, dict(sparsity_cap=s,eta=eta,delta=delta,
                      degree_bound=bound,sample_bound=q,
                      samples_used=q,degree_box_bits=D.bit_length(),
                      largest_sample_jet_bits=width_bits)


def main():
    rng = Random(20261211)
    stats = Counter()
    for case in range(420):
        n = rng.randint(1,4)
        H = rng.randint(1,18)
        terms = []
        for _ in range(rng.randint(1,5)):
            c = trim([rng.randint(-3,3) for _ in range(rng.randint(1,4))])
            es = tuple(trim([rng.randint(0,2) for _ in range(rng.randint(1,3))])
                       for _ in range(n))
            terms.append((c,es))
        if case % 3 == 0:
            terms += [(tuple(-v for v in c),es) for c,es in list(terms)]
        passed, meta = check_family(terms,H)
        truth = all(not terms_at(terms,j) for j in range(H))
        assert passed == truth
        stats['small_families'] += 1
        stats['true_families' if truth else 'false_families'] += 1
        D = max(eval_poly(e,H-1) for c,es in terms for e in es)
        B = max(2,D+1)
        s = len(terms)
        for j in range(H):
            p = terms_at(terms,j)
            assert (not any(jet_of_dict(p,B,s))) == (not p)
            stats['pointwise_jet_equivalence'] += 1
        # Direct finite differences independently confirm polynomial degree.
        deg = meta['degree_bound']
        values = [jet_of_dict(terms_at(terms,j),B,s) for j in range(deg+2)]
        for k in range(s):
            a = [v[k] for v in values]
            for _ in range(deg+1): a = [y-x for x,y in zip(a,a[1:])]
            assert all(v == 0 for v in a)
            stats['finite_difference_degree_checks'] += 1

    # A degree-eta coefficient can hide until the final permitted sample.
    for eta in range(1,13):
        c = (1,)
        for j in range(eta): c = mul_poly(c,(-j,1))
        terms = [(c,((0,),))]
        passed,meta = check_family(terms,eta+8)
        assert not passed and meta['samples_used']==eta+1
        stats['last_sample_controls'] += 1

    # The sparsity cap cannot be asserted without its syntax justification.
    for s in range(1,9):
        p = {(i,):(-1)**(s-i)*comb(s,i) for i in range(s+1)}
        assert not any(jet_of_dict(p,s+1,s))
        assert any(jet_of_dict(p,s+1,s+1))
        stats['outside_sparsity_cap_controls'] += 1

    # Too-small degree box causes a Kronecker collision.
    alias={(2,0):1,(0,1):-1}
    assert not any(jet_of_dict(alias,2,2))
    assert any(jet_of_dict(alias,3,2))
    stats['degree_box_control'] += 1

    # Boolean vanishing is different from formal identity.
    boolean_axiom={(2,):1,(1,):-1}
    assert any(jet_of_dict(boolean_axiom,3,2))
    assert all(x*x-x==0 for x in (0,1))
    stats['boolean_quotient_control'] += 1

    # Characteristic two cannot replace the characteristic-zero proof.
    for m in range(1,9):
        E=2**m
        v=jet_of_dict({(E,):1,(0,):-1},E+1,2)
        assert any(v) and all(a%2==0 for a in v)
        stats['finite_characteristic_controls'] += 1

    # An arbitrary tiny index can hide its sole defect after a sampled prefix.
    H=2**40
    assert all(int(j==H-1)==0 for j in range(100))
    assert int((H-1)==H-1)==1
    stats['arbitrary_index_scope_control'] += 1

    # Exponentially long, structurally authenticated family.
    # Polynomially distributed coefficients cancel on the same monomials.
    huge_terms=[((1,2,1),((0,1),(1,0,1))),
                ((-1,-2,-1),((0,1),(1,0,1))),
                ((0,1),((2,2),(0,1))),
                ((0,-1),((2,2),(0,1)))]
    valid,huge=check_family(huge_terms,2**60)
    assert valid and huge['samples_used']==9
    huge.update(expanded_records=2**60,all_records_valid=True)
    stats['huge_indexed_family'] += 1
    # Source-bound polynomial-calculus example on contradictory unit clauses.
    # Put t=j+1. R_t=x^t, Q_t=x^(t-1)-x^t, P_t=1-x^t.
    # Each list below is the actual formal residual of the claimed rule.
    lane_r=[((1,),((2,1),)),((-1,),((2,1),))]
    lane_q=[((1,),((1,1),)),((-1,),((2,1),)),
            ((-1,),((1,1),)),((1,),((2,1),))]
    lane_p=[((1,),((0,),)),((-1,),((2,1),)),
            ((-1,),((0,),)),((1,),((1,1),)),
            ((-1,),((1,1),)),((1,),((2,1),))]
    pc_H=2**100
    pc_lanes=[]
    for lane in (lane_r,lane_q,lane_p):
        valid,meta=check_family(lane,pc_H-1)
        assert valid
        pc_lanes.append(meta)
        stats['indexed_pc_lanes'] += 1
    for t in range(1,25):
        R={(t,):1}
        Q={(t-1,):1,(t,):-1}
        P={(0,):1,(t,):-1}
        assert all(not terms_at(lane,t-1) for lane in (lane_r,lane_q,lane_p))
        assert P.get((0,),0)==1 and R.get((t,),0)+P.get((t,),0)==0
        stats['small_pc_transition_controls'] += 1
    # Final R_H+P_H-1 has four raw terms; base source polynomials are x,1-x.
    final_terms=[((1,),((pc_H,),)),((1,),((0,),)),
                 ((-1,),((pc_H,),)),((-1,),((0,),))]
    final_ok,_=check_family(final_terms,1)
    assert final_ok
    stats['indexed_pc_final_identity'] += 1
    pc={'source':'Unit clauses (x) and (not x)',
        'H':pc_H,'transition_count':3*(pc_H-1),
        'sampled_transition_records':sum(a['samples_used'] for a in pc_lanes),
        'lanes':pc_lanes,'terminal_identity_verified':True,
        'scope':'Exponential structured proof control on an easy UNSAT source; not a hard-family lower bound.'}
    assert pc['sampled_transition_records']==12
    result={'seed':20261211,'arithmetic':'exact integers',
            'checks':dict(stats),'huge_family':huge,'indexed_pc_example':pc,'discrepancies':0,
            'scope':'Explicit polynomial index templates only. The huge family is a structural control, not a hard SAT instance.'}
    out=Path(__file__).with_name('poly_index_results.json')
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
