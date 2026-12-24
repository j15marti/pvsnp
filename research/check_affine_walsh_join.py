#!/usr/bin/env python3
"""Finite checks for GCR-7 two-sided affine/Walsh join (not a proof)."""
from random import Random
from itertools import product

def dot(a,b):
    return (a&b).bit_count()&1

def solve(n, equations):
    """Return a point and nullspace basis, or None."""
    rows = {}
    for a,b in equations:
        while a:
            i = a.bit_length()-1
            if i not in rows:
                rows[i]=(a,b)
                break
            u,v=rows[i]
            a,b=a^u,b^v
        if not a and b:
            return None
    def complete(x, homogeneous):
        for i,(a,b) in sorted(rows.items()):
            x |= (dot(a,x) ^ (0 if homogeneous else b)) << i
        return x
    return complete(0,False), [complete(1<<i,True) for i in range(n) if i not in rows]

def basis(xs):
    rows={}
    for x in xs:
        while x:
            i=x.bit_length()-1
            if i in rows: x ^= rows[i]
            else:
                rows[i]=x
                break
    return list(rows.values())

def perp(n,rows):
    return solve(n,[(a,0) for a in rows])[1]

def common(n,L,R):
    return perp(n,perp(n,L)+perp(n,R))

def project(x,J):
    return sum(dot(x,a)<<i for i,a in enumerate(J))

def span(xs):
    out=[0]
    for x in xs: out += [y^x for y in out]
    return out

def affine_eval(expr, values):
    result=0
    for i,v in enumerate(values):
        if expr>>i&1: result ^= v
    return result

def eval_skel(n,G,out,x):
    v=[(x>>i)&1 for i in range(n)]+[1]
    for a,b in G: v.append(affine_eval(a,v)&affine_eval(b,v))
    return affine_eval(out,v)

def rows_of(n,G,out):
    mask=(1<<n)-1
    return basis([x&mask for ab in G for x in ab]+[out&mask])

def cells(n,G,out):
    """Branches substitute one operand; split final output into constant cells."""
    mask=(1<<n)-1
    def coeff(e,v):
        q=0
        for i,x in enumerate(v):
            if e>>i&1: q ^= x
        return q
    def impose(eq,v,b):
        return eq+[(v&mask,b^(v>>n))]
    def rec(i,eq,v):
        if i==len(G):
            q=coeff(out,v)
            for b in (0,1):
                e=impose(eq,q,b)
                if solve(n,e) is not None: yield b,e
            return
        a,b=map(lambda e:coeff(e,v),G[i])
        for d in (0,1):
            e=impose(eq,a,d)
            if solve(n,e) is not None:
                yield from rec(i+1,e,v+[b if d else 0])
    return list(rec(0,[],[1<<i for i in range(n+1)]))

def fwht(a):
    a=a[:]
    h=1
    while h<len(a):
        for i in range(0,len(a),2*h):
            for j in range(i,i+h):
                u,v=a[j],a[j+h]
                a[j],a[j+h]=u+v,u-v
        h*=2
    return a

def histogram(n,J,C):
    t=len(J); m=1<<t
    primal=[[0]*m for _ in range(2)]
    dual=[[0]*m for _ in range(2)]
    paths=[0,0]
    for b,eq in C:
        x,L=solve(n,eq)
        D=len(L)
        j=project(x,J)
        B=basis(project(v,J) for v in L)
        e=len(B)
        if e<=t-e:
            paths[0]+=1
            for v in span(B): primal[b][j^v]+=1<<(D-e)
        else:
            paths[1]+=1
            for u in span(perp(t,B)):
                dual[b][u]+=(1<<D)*(-1 if dot(u,j) else 1)
    for b in (0,1):
        q=fwht(dual[b])
        assert all(x%m==0 for x in q)
        primal[b]=[a+x//m for a,x in zip(primal[b],q)]
    return primal,paths

def join(n,G,a,H,b):
    L,R=rows_of(n,G,a),rows_of(n,H,b)
    J=common(n,L,R)
    CA,CB=cells(n,G,a),cells(n,H,b)
    A,pa=histogram(n,J,CA); B,pb=histogram(n,J,CB)
    M=1<<(n-len(J))
    counts=[]
    for i,j in product((0,1), repeat=2):
        assert all(x*y%M==0 for x,y in zip(A[i],B[j]))
        counts.append(sum(x*y//M for x,y in zip(A[i],B[j])))
    direct=[0]*4
    for x in range(1<<n):
        m=eval_skel(n,G,a,x)*2+eval_skel(n,H,b,x)
        direct[m]+=1
    assert counts==direct
    if counts[1]:
        c=next(i for i,(x,y) in enumerate(zip(A[0],B[1])) if x*y)
        e=[(u,c>>i&1) for i,u in enumerate(J)]
        q=next(q for v,q in CA if v==0 and solve(n,q+e) is not None)
        r=next(q for v,q in CB if v==1 and solve(n,q+e) is not None)
        p=solve(n,q+r+e)
        assert p is not None
        assert eval_skel(n,G,a,p[0])==0 and eval_skel(n,H,b,p[0])==1
        witness=p[0]
    else: witness=None
    if counts[1]+counts[2]==0:
        assert all(x*y==0 for x,y in zip(A[0],A[1]))
        assert A==B
    if counts[1]==counts[2]==1:
        da,db=len(L)-len(J),len(R)-len(J)
        d0=n-(len(L)+len(R)-len(J))
        assert d0==0
        if da and db: assert da==db==1
    return counts,witness, [pa[i]+pb[i] for i in range(2)],len(J)

def word_skel(n,word,output):
    v=[1<<i for i in range(n)]
    G=[]
    for row in word:
        t,*c=row
        if len(c)==0: v[t]^=1<<n
        elif len(c)==1: v[t]^=v[c[0]]
        else:
            G.append(tuple(v[i] for i in c))
            v[t]^=1<<(n+len(G))
    return G,eval_xor(v[i] for i in output)

def eval_xor(xs):
    q=0
    for x in xs: q^=x
    return q

def run_word(x,word):
    for t,*c in word:
        if all(x>>i&1 for i in c): x^=1<<t
    return x

def main():
    rng=Random(3714)
    paths=[0,0]; arbitrary=0; rev=0; no=0; zero_rank=0
    for _ in range(1000):
        n=rng.randrange(1,8)
        g,h=rng.randrange(5),rng.randrange(5)
        G=[tuple(rng.randrange(1<<(n+1+i)) for _ in range(2)) for i in range(g)]
        H=[tuple(rng.randrange(1<<(n+1+i)) for _ in range(2)) for i in range(h)]
        a,b=rng.randrange(1<<(n+1+g)),rng.randrange(1<<(n+1+h))
        C,x,p,t=join(n,G,a,H,b)
        arbitrary+=1
        paths=[i+j for i,j in zip(paths,p)]
        zero_rank+=t==0
    for _ in range(1000):
        n=rng.choice([3,5,7])
        word=[tuple(rng.sample(range(n),rng.randrange(1,4))) for _ in range(rng.randrange(12))]
        cut=rng.randrange(len(word)+1)
        W,V=word[:cut],word[cut:]
        G,a=word_skel(n,W[::-1],[0])
        H,b=word_skel(n,V,range(n))
        C,z,p,t=join(n,G,a,H,b)
        expected=sum(run_word(x,word).bit_count()%2 for x in range(0,1<<n,2))
        assert C[1]==C[2]==expected
        if z is not None:
            x=run_word(z,W[::-1])
            assert x&1==0 and run_word(x,word).bit_count()%2==1
        no+=expected==0
        rev+=1
        zero_rank+=t==0
        paths=[i+j for i,j in zip(paths,p)]
    for n in range(2,13):
        M=1<<(n-1)
        def P(x):
            p,i=x&1,x>>1
            if p: i=(i+1)%M
            if i==0: p^=1
            return (i<<1)|p
        def Pinv(x):
            p,i=x&1,x>>1
            if i==0: p^=1
            if p: i=(i-1)%M
            return (i<<1)|p
        assert all(Pinv(P(x))==x for x in range(1<<n))
        x=1; steps=0
        assert x&1 and not (Pinv(x)&1)
        while x&1:
            x=P(x)
            steps+=1
        assert x==0 and steps==M and Pinv(x)&1
    print("11 explicit directed-sink path controls; all checks passed")
    print(f"{arbitrary} arbitrary skeleton pairs; {rev} reversible cut pairs; {no} reversible NO; {zero_rank} zero-rank cuts; primal/dual cells {paths}; all checks passed")

if __name__=="__main__":
    main()
