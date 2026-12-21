"""Exact finite controls for the rank-defect bound and addressed resolution."""
from fractions import Fraction
from random import Random
from itertools import product
rng=Random(20261221)
def span(rows):
    S={0}
    for x in rows:S|={y^x for y in S}
    return frozenset(S)
def dim(S):return len(S).bit_length()-1
def dot(a,b):return (a&b).bit_count()%2
def subspaces(n):
    W={frozenset([0])}
    for a in range(1,1<<n):W|={span(list(V)+[a]) for V in W}
    return W
def image(x,rows):return sum(dot(x,a)<<i for i,a in enumerate(rows))
def check(n,rows,allowed,W):
    U=[span(R) for R in rows]
    D=max(sum(dim(V&U_i) for U_i in U)-2*dim(V) for V in W)
    pp=Fraction(1)
    for R,A in zip(rows,allowed):pp*=Fraction(len(A),1<<len(R))
    passed=sum(all(image(x,R) in A for R,A in zip(rows,allowed)) for x in range(1<<n))
    prob=Fraction(passed,1<<n)
    assert prob*prob<=2**D*pp
    return D,prob
hbl=0
for n in range(2,6):
    W=subspaces(n)
    for _ in range(180):
        rows=[];allow=[]
        for _ in range(rng.randint(1,5)):
            R=[]
            for j in range(rng.randint(1,min(n,3))):
                R.append(rng.choice([x for x in range(1,1<<n) if x not in span(R)]))
            rows.append(R);allow.append({i for i in range(1<<len(R)) if rng.randrange(4)!=0})
        a=check(n,rows,allow,W)
        basis=[1<<i for i in range(n)]
        for _ in range(3*n):
            i,j=rng.sample(range(n),2);basis[i]^=basis[j]
        def transform(x):
            a=0
            for i,v in enumerate(basis):
                if x>>i&1:a^=v
            return a
        assert check(n,[[transform(x) for x in R] for R in rows],allow,W)==a
        hbl+=1
def sat(F,n):
    return any(all(any((x>>(abs(l)-1)&1)==(l>0) for l in C) for C in F) for x in range(1<<n))
def build(F):
    lines=list(F); meta=[('a',i) for i in range(len(F))];seen=set(F)
    if frozenset() in seen:return lines,meta,lines.index(frozenset())
    j=0
    while j<len(lines):
        for k in range(j):
            for p in lines[j]:
                if -p not in lines[k]:continue
                C=(lines[j]-{p})|(lines[k]-{-p})
                if any(-a in C for a in C) or C in seen:continue
                seen.add(C);lines.append(C);meta.append(('r',j,k,p))
                if not C:return lines,meta,len(lines)-1
        j+=1
    return None
def verify(F,proof,n):
    lines,meta,end=proof
    if not (0<=end<len(lines)) or lines[end]:return False
    for i in range(end+1):
        # Equivalent to universal checks of occurrence bits for every literal.
        C=lines[i];M=meta[i]
        if M[0]=='a':
            if not 0<=M[1]<len(F) or C!=F[M[1]]:return False
        else:
            _,a,b,p=M
            if not (0<=a<i and 0<=b<i and 1<=abs(p)<=n):return False
            if p not in lines[a] or -p not in lines[b]:return False
            if C!=(lines[a]-{p})|(lines[b]-{-p}):return False
    return True
unsat=mut=0
for _ in range(400):
    n=3
    F=[frozenset(v if rng.randrange(2) else -v for v in rng.sample(range(1,n+1),rng.randint(1,n))) for _ in range(rng.randint(1,15))]
    P=build(F); assert (P is None)==sat(F,n)
    if P is not None:
        assert verify(F,P,n);unsat+=1
        lines,meta,end=P;bad=meta.copy();bad[end]=('r',end,end,1)
        assert not verify(F,(lines,bad,end),n);mut+=1
print(f"HBL random systems and invertible mixes: {hbl}; all passed.")
print(f"Resolution test formulas: 400; valid UNSAT proofs: {unsat}; invalid cyclic mutations rejected: {mut}.")
