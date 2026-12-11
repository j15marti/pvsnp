#!/usr/bin/env python3
"""Exact audit of grammar-compressed polynomial-calculus register programs.

The verifier uses integer Taylor jets, an authenticated capped monomial-count
envelope, and a tropical total-degree envelope. Small expanded polynomial
runs are independent controls. The large example is never expanded.
"""
from math import comb
from random import Random
from pathlib import Path
import json


def clean(p): return {e:c for e,c in p.items() if c}


def padd(p,q,a=1,b=1):
    out={e:a*c for e,c in p.items()}
    for e,c in q.items(): out[e]=out.get(e,0)+b*c
    return clean(out)


def px(p,i):
    out={}
    for e,c in p.items():
        v=list(e);v[i]+=1;out[tuple(v)]=c
    return out


def pjet(p,n,D,s):
    powers=[(D+1)**i for i in range(n)]
    out=[0]*s
    for e,c in p.items():
        label=sum(a*b for a,b in zip(e,powers))
        for k in range(s):out[k]+=c*(comb(label,k) if label>=k else 0)
    return tuple(out)


def jadd(a,b):return tuple(x+y for x,y in zip(a,b))


def jmul(a,b):
    s=len(a);out=[0]*s
    for i,x in enumerate(a):
        if not x:continue
        for j in range(s-i):out[i+j]+=x*b[j]
    return tuple(out)


def matrix_product(A,B,add,mul,zero):
    d=len(A)
    return [[fold(add,(mul(A[i][k],B[k][j]) for k in range(d)),zero)
             for j in range(d)] for i in range(d)]


def fold(add,items,zero):
    out=zero
    for x in items:out=add(out,x)
    return out


def identity(d,zero,one):
    return [[one if i==j else zero for j in range(d)] for i in range(d)]


def leaf_summaries(inst,axioms,n,W,D,s):
    d=W+1;z=(0,)*s;one=(1,)+(0,)*(s-1)
    J=identity(d,z,one);C=identity(d,0,1);T=identity(d,None,0)
    op,dst,*rest=inst
    assert 0<=dst<W
    J[dst]=[z]*d;C[dst]=[0]*d;T[dst]=[None]*d
    if op=='load':
        p=axioms[rest[0]]
        J[dst][W]=pjet(p,n,D,s)
        C[dst][W]=min(s+1,len(p))
        T[dst][W]=min(D+1,max(map(sum,p),default=-1)) if p else None
    elif op=='lin':
        a,j,b,k=rest
        assert 0<=j<W and 0<=k<W
        for coeff,src in [(a,j),(b,k)]:
            if coeff:
                v=(coeff,)+(0,)*(s-1)
                J[dst][src]=jadd(J[dst][src],v)
                C[dst][src]=min(s+1,C[dst][src]+1)
                T[dst][src]=0
    elif op=='var':
        v,src=rest;assert 0<=v<n and 0<=src<W
        exponent=[0]*n;exponent[v]=1
        J[dst][src]=pjet({tuple(exponent):1},n,D,s)
        C[dst][src]=1;T[dst][src]=1
    else:raise ValueError('Invalid opcode')
    return J,C,T


def summarize(grammar,axioms,n,W,D,s,B):
    """Reject malformed grammar, degree/support failure, or matrix bit overflow."""
    d=W+1;z=(0,)*s
    tables=[];lengths=[];maxbits=0
    def cadd(a,b):return min(s+1,a+b)
    def cmul(a,b):return min(s+1,a*b)
    def tadd(a,b):
        if a is None:return b
        if b is None:return a
        return max(a,b)
    def tmul(a,b):return None if a is None or b is None else min(D+1,a+b)
    for i,node in enumerate(grammar):
        if node[0]=='leaf':
            J,C,T=leaf_summaries(node[1],axioms,n,W,D,s);H=1
        else:
            _,a,b=node
            assert 0<=a<i and 0<=b<i
            Ja,Ca,Ta=tables[a];Jb,Cb,Tb=tables[b]
            J=matrix_product(Jb,Ja,jadd,jmul,z)
            C=matrix_product(Cb,Ca,cadd,cmul,0)
            T=matrix_product(Tb,Ta,tadd,tmul,None)
            H=lengths[a]+lengths[b]
        nodebits=max((abs(c).bit_length() for row in J for e in row for c in e),default=0)
        maxbits=max(maxbits,nodebits)
        if nodebits>B:return None
        tables.append((J,C,T));lengths.append(H)
    return tables[-1],lengths[-1],maxbits


def verdict(summary,W,D,s,out):
    if summary is None:return False
    (J,C,T),_,_=summary
    gooddegree=T[out][W] is None or T[out][W]<=D
    return gooddegree and C[out][W]+1<=s and J[out][W]==(1,)+(0,)*(s-1)


def expand(grammar,i=None):
    if i is None:i=len(grammar)-1
    node=grammar[i]
    if node[0]=='leaf':return [node[1]]
    return expand(grammar,node[1])+expand(grammar,node[2])


def execute(word,axioms,n,W):
    regs=[{} for _ in range(W)]
    for inst in word:
        op,dst,*rest=inst
        if op=='load':regs[dst]=dict(axioms[rest[0]])
        elif op=='lin':
            a,j,b,k=rest;regs[dst]=padd(regs[j],regs[k],a,b)
        elif op=='var':v,j=rest;regs[dst]=px(regs[j],v)
    return regs


def concatenate(grammar,seq):
    assert seq
    node=seq[0]
    for nxt in seq[1:]:
        grammar.append(('cat',node,nxt));node=len(grammar)-1
    return node


def run():
    rng=Random(20261211)
    checks={'small_grammar_cases':0,'register_jet_comparisons':0,
            'support_envelopes':0,'degree_envelopes':0,
            'sound_acceptances':0,'proper_precision_rejections':0,
            'huge_word_macro':0,'taylor_collision_rejected_by_support':0,
            'explicit_refutation_macros':0,'invalid_terminal_macros':0}
    for case in range(160):
        n=1+case%2;W=3;s=rng.randint(2,8);D=50
        zero=(0,)*n;x=(1,)+(0,)*(n-1)
        ax=[{x:1},{zero:1,x:-1}]
        for v in range(n):
            e=[0]*n;e[v]=1;f=list(e);f[v]=2
            ax.append({tuple(f):1,tuple(e):-1})
        grammar=[];lengths=[]
        for _ in range(9):
            if not grammar or rng.random()<0.65:
                dst=rng.randrange(W);op=rng.randrange(3)
                if op==0:inst=('load',dst,rng.randrange(len(ax)))
                elif op==1:inst=('lin',dst,rng.randrange(-1,3),rng.randrange(W),rng.randrange(-1,3),rng.randrange(W))
                else:inst=('var',dst,rng.randrange(n),rng.randrange(W))
                grammar.append(('leaf',inst));lengths.append(1)
            else:
                a=rng.randrange(len(grammar));b=rng.randrange(len(grammar))
                grammar.append(('cat',a,b));lengths.append(lengths[a]+lengths[b])
        result=summarize(grammar,ax,n,W,D,s,1024)
        assert result is not None
        regs=execute(expand(grammar),ax,n,W)
        (J,C,T),H,mb=result
        assert H==len(expand(grammar))
        checks['small_grammar_cases']+=1
        for out,p in enumerate(regs):
            assert J[out][W]==pjet(p,n,D,s)
            checks['register_jet_comparisons']+=1
            assert min(s+1,len(p))<=C[out][W]
            checks['support_envelopes']+=1
            actualdeg=max(map(sum,p),default=-1)
            assert (actualdeg==-1 and T[out][W] is None) or (T[out][W] is not None and actualdeg<=T[out][W])
            checks['degree_envelopes']+=1
            if verdict(result,W,D,s,out):
                assert p=={zero:1};checks['sound_acceptances']+=1
        if mb>0:
            assert summarize(grammar,ax,n,W,D,s,mb-1) is None
            checks['proper_precision_rejections']+=1

    # Explicit accepted and deliberately incorrect terminal macros.
    for repetitions in range(1,33):
        ax=[{(1,):1},{(0,):1,(1,):-1}]
        for multiplier in (1,2):
            gram=[('leaf',('load',0,0)),('leaf',('load',1,1)),
                  ('leaf',('lin',2,1,0,multiplier,1)),
                  ('leaf',('lin',2,1,2,0,2))]
            prefix=concatenate(gram,[0,1,2]);tail=concatenate(gram,[3]*repetitions)
            concatenate(gram,[prefix,tail])
            ans=summarize(gram,ax,1,3,2,5,1024)
            actual=execute(expand(gram),ax,1,3)[2]
            assert verdict(ans,3,2,5,2)==(multiplier==1)
            assert (actual=={(0,):1})==(multiplier==1)
            checks['explicit_refutation_macros' if multiplier==1 else 'invalid_terminal_macros']+=1

    # Two contradictory units, a swap macro repeated 2^100 times, then addition.
    n=1;W=3;s=4;D=1;ax=[{(1,):1},{(0,):1,(1,):-1}]
    grammar=[('leaf',('load',0,0)),('leaf',('load',1,1)),
             ('leaf',('lin',2,1,0,0,0)),('leaf',('lin',0,1,1,0,0)),
             ('leaf',('lin',1,1,2,0,0)),('leaf',('lin',2,1,0,1,1))]
    prefix=concatenate(grammar,[0,1]);swap=concatenate(grammar,[2,3,4])
    power=swap
    for _ in range(100):
        grammar.append(('cat',power,power));power=len(grammar)-1
    root=concatenate(grammar,[prefix,power,5]);assert root==len(grammar)-1
    result=summarize(grammar,ax,n,W,D,s,1024)
    assert verdict(result,W,D,s,2)
    assert result[1]==3*(1<<100)+3
    checks['huge_word_macro']+=1

    # A sparse-bound omission would accept P=1+(x-1)^s because its s-jet is1.
    # This is an arithmetic collision control, not a legal source derivation.
    cap=4;D=4
    bad={tuple([k]):(-1)**(cap-k)*comb(cap,k) for k in range(cap+1)}
    bad[(0,)]+=1
    assert pjet(bad,1,D,cap)==(1,0,0,0) and bad!={(0,):1}
    # This is an arithmetic collision control, not a legal source derivation.
    assert len(clean(bad))+1>cap
    checks['taylor_collision_rejected_by_support']+=1

    data={'seed':20261211,'arithmetic':'exact integer Taylor coefficients',
          'checks':checks,'failures':0,
          'huge_example':{'grammar_rules':len(grammar),'expanded_steps':str(result[1]),
                          'max_stored_coefficient_bits':result[2],
                          'hash_width':s,'degree_bound':1},
          'scope':'Verifies the specified grammar and authenticated syntactic envelopes; no universal grammar-size or sparse-proof claim.'}
    Path(__file__).with_name('pc_macro_results.json').write_text(json.dumps(data,indent=2)+'\n')
    print(json.dumps(data,indent=2))


if __name__=='__main__':run()
