"""Python 3.10+ standard library. Exact toy checks, not asymptotic evidence."""
from itertools import product
from math import comb
from random import Random
from fractions import Fraction as F

def nullvector(rows,cols,p):
    piv={}
    for a in rows:
        for i in range(cols):
            if not a[i]: continue
            if i in piv:
                a=[(x-a[i]*y)%p for x,y in zip(a,piv[i])]
            else:
                inv=pow(a[i],-1,p)
                piv[i]=[x*inv%p for x in a]
                break
    z=[0]*cols
    z[next(i for i in range(cols) if i not in piv)]=1
    for i in sorted(piv,reverse=True):
        z[i]=-sum(x*y for x,y in zip(z,piv[i]))%p
    return z

def solve(Q,p,d):
    # Sparse bivariate coefficients at (T degree, Y degree)
    def visit(B,prefix):
        if len(prefix)==d+1:
            if not any(j==0 for i,j in B): yield prefix
            return
        lo=min(i for i,j in B)
        for a in range(p):
            if sum(c*pow(a,j,p) for (i,j),c in B.items() if i==lo)%p: continue
            C={}
            for (i,j),c in B.items():
                for k in range(j+1):
                    key=(i-lo+k,k)
                    C[key]=(C.get(key,0)+c*comb(j,k)*pow(a,j-k,p))%p
            yield from visit({k:v for k,v in C.items() if v},prefix+(a,))
    return set(visit(Q,()))

def score_test():
    p,d=11,2
    rng=Random(91)
    def ev(f,t): return sum(a*pow(t,i,p) for i,a in enumerate(f))%p
    polys=list(product(range(p),repeat=d+1))
    count=0
    for trial in range(30):
        f=rng.choice(polys)
        M={}
        for t in range(1,p):
            a=ev(f,t)
            M[t,a]=rng.choice((2,3))
            if trial%2: M[t,(a+rng.randrange(1,p))%p]=1
            else: M[t,a]=M[t,(a+1)%p]=3
        W=0
        cost=sum(m*(m+1)//2 for m in M.values())
        while True:
            cols=[(i,j) for i in range(W+1) for j in range((W-i)//d+1)]
            if len(cols)>cost: break
            W+=1
        rows=[]
        for (t,a),m in M.items():
            for u in range(m):
                for v in range(m-u):
                    rows.append([comb(i,u)*comb(j,v)*pow(t,i-u,p)*pow(a,j-v,p)%p
                        if i>=u and j>=v else 0 for i,j in cols])
        z=nullvector(rows,len(cols),p)
        assert any(z) and all(sum(a*b for a,b in zip(z,row))%p==0 for row in rows)
        Q={k:v for k,v in zip(cols,z) if v}
        def good(g):return sum(M.get((t,ev(g,t)),0) for t in range(1,p))>W
        answers={g for g in polys if good(g)}
        assert answers and answers=={g for g in solve(Q,p,d) if good(g)}
        count+=len(answers)
    print('30 weighted lists verified against 1,331 polynomials each, retained',count)

def fourier():
    def sign(a,b):return (-1)**((a&b).bit_count())
    R=range(8)
    for row in product((-1,1),repeat=8):
        H=[F(sum(row[w]*sign(w,y) for w in R),8) for y in R]
        assert sum(x*x for x in H)==1
        for y in R:
            assert H[y]==F(sum(row[w]==sign(w,y) for w in R),4)-1
    # Error rows in span of the two characters 0,1.
    # Target y=x. Predictor (x>>1)*2 has its low bit erased.
    vals=[]
    for x in R:
        v=[F(sum(sign(x,w)*sign(x&6,w)*sign(b,w) for w in R),8) for b in (0,1)]
        vals.append(sum(z*z for z in v))
    assert sum(vals)==8
    assert sum(sign(x,w)*sign(x&6,w)*sign(x&1,w) for x in R for w in R)==64
    assert sum(sign(x,w)*sign(x&6,w) for x in R for w in R)==32
    print('256 Walsh rows, 2,048 correlations and rank-two mask passed')

def anchors():
    p=7
    for x,t in product(range(p),range(1,p)):
        assert len({((x+t*u+t*t*v)%p,v) for u,v in product(range(p),repeat=2)})==p*p
        for s in range(1,p):
            if s==t:continue
            assert len({((x+t*u+t*t*v)%p,(x+s*u+s*s*v)%p)
                        for u,v in product(range(p),repeat=2)})==p*p
    print('42 anchor and 210 ordered pair bijections passed')

if __name__=='__main__':
    score_test()
    fourier()
    anchors()
