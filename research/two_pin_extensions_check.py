"""Checks of the two-pin reversible gadget and charged algebraic oracle model."""
from itertools import product
from math import isqrt
from random import Random
from hashlib import sha256
import json

A=({0,1,2,4},{0,1,3,7})
B=({0,1,5,6},{0,2,6,7})

def perm(f,g):
    used=[0]*4
    P=[]
    for j in range(8):
        p=int(j not in A[f])+2*int(j not in B[g])
        P.append(p+4*used[p])
        used[p]+=1
    assert used==[2]*4 and sorted(P)==list(range(8))
    return P

P={(f,g):perm(f,g) for f,g in product(range(2),repeat=2)}

def pair_check():
    for f,g in P:
        assert len(A[f]&B[g])==2
        assert len(A[f]&B[g]&set(range(4,8)))==f*g
        for h in (0,1):
            assert int((3+4*h) not in A[f])==1-f
            assert int((1+4*h) not in B[g])==g
    print("four reversible permutations",P,
          "key",sha256(json.dumps(list(P.values())).encode()).hexdigest()[:16])

# Formula grammar uses variable IDs (zero-based); tuple ops are N, A, V, C.
def V(i):return ('V',i)
def C(b):return ('C',int(b))
def N(a):return ('N',a)
def AND(a,b):return ('A',a,b)
def OR(a,b):return N(AND(N(a),N(b)))
def tree(xs,op):
    if len(xs)==1:return xs[0]
    j=len(xs)//2
    return op(tree(xs[:j],op),tree(xs[j:],op))
def table_formula(mask,ell):
    terms=[]
    for a in range(1<<ell):
        lits=[V(3+i) if a>>i&1 else N(V(3+i)) for i in range(ell)]
        terms.append(AND(tree(lits,AND),C(mask>>a&1)))
    return tree(terms,OR)
def dep(a):
    if a[0] in ('V','C'):return 0
    if a[0]=='N':return dep(a[1])
    return 1+max(dep(a[1]),dep(a[2]))

def transpositions(p):
    cur=list(range(8))
    pairs=[]
    # Postcompose swaps of output labels until cur equals p.
    for j in range(8):
        if cur[j]!=p[j]:
            a,b=cur[j],p[j]
            pairs.append((a,b))
            cur=[b if x==a else a if x==b else x for x in cur]
    assert cur==p
    return pairs
def adjacent(a,b):
    path=[a]
    for i in range(3):
        if (a^b)>>i&1:a^=1<<i;path.append(a)
    e=list(zip(path,path[1:]))
    return e+e[-2::-1]

def compile_inverse(ell,f,g):
    F,G=table_formula(f,ell),table_formula(g,ell)
    tasks=[]
    for (i,j),p in P.items():
        cond=AND(F if i else N(F),G if j else N(G))
        for a,b in transpositions(p):
            for u,v in adjacent(a,b):
                target=(u^v).bit_length()-1
                controls=[V(c) if u>>c&1 else N(V(c)) for c in range(3) if c!=target]
                tasks.append((target,AND(cond,AND(*controls))))
    h=max(dep(t) for _,t in tasks)
    w=3+ell+2*h
    w+=1-w%2
    free=list(range(3+ell,w))
    rows=[]
    # Native cyclic rows N, C, T as in one_pin_check.py.
    def emit(t,g):rows.append((t,g))
    def cx(t,c):
        assert t!=c
        a=[(t+i)%w for i in range((c-t)%w)]
        for i in a+a[-2::-1]+a[1:]+a[-2:0:-1]:emit(i,'C')
    def swap(i,j):
        cx(i,j);cx(j,i);cx(i,j)
    def tof(t,b,c):
        assert len({t,b,c})==3
        start=len(rows)
        p,q=(t+1)%w,(t+2)%w
        if b!=p:
            swap(b,p)
            if c==p:c=b
        if c!=q:swap(c,q)
        undo=rows[start:][::-1]
        emit(t,'T')
        rows.extend(undo)
    def toggle(a,t,free):
        op=a[0]
        if op=='C':
            if a[1]:emit(t,'N')
        elif op=='V':cx(t,a[1])
        elif op=='N':toggle(a[1],t,free);emit(t,'N')
        else:
            b,c=free[:2]
            start=len(rows)
            toggle(a[1],b,free[2:])
            left=rows[start:];del rows[start:]
            start=len(rows)
            toggle(a[2],c,free[2:])
            right=rows[start:];del rows[start:]
            tof(t,b,c);rows.extend(left);tof(t,b,c)
            rows.extend(right);tof(t,b,c);rows.extend(left);tof(t,b,c)
            rows.extend(right)
    # Normalize parity: lane 2 becomes the parity of all physical outputs.
    for i in range(w):
        if i!=2:cx(2,i)
    for t,a in tasks:toggle(a,t,free)
    return w,rows

def expected(y,ell,f,g):
    x=(y>>3)&((1<<ell)-1)
    j=(y&3)+4*(y.bit_count()&1)
    return (y&~7)|P[f>>x&1,g>>x&1][j]

def pack_columns(w,fn):
    length=1<<w
    cols=[bytearray((length+7)//8) for _ in range(w)]
    for y in range(length):
        v=fn(y)
        for i in range(w):
            if v>>i&1:cols[i][y//8]|=1<<(y%8)
    return [int.from_bytes(c,'little') for c in cols]

def native_check(ell,f,g):
    w,rows=compile_inverse(ell,f,g)
    mask=(1<<(1<<w))-1
    z=pack_columns(w,lambda y:y)
    orig=z.copy()
    def run(seq):
        for t,k in seq:
            if k=='N':z[t]^=mask
            elif k=='C':z[t]^=z[(t+1)%w]
            else:z[t]^=z[(t+1)%w]&z[(t+2)%w]
    run(rows)
    assert z==pack_columns(w,lambda y:expected(y,ell,f,g))
    yodd=0
    for val in orig:yodd^=val
    assert (yodd&~z[0]&~z[1]).bit_count()==(f&g).bit_count()*(1<<(w-3-ell))
    run(reversed(rows))
    assert z==orig
    return w,len(rows),1<<w

def prime_after(n):
    # Small finite tests only.
    p=n+1
    while any(p%d==0 for d in range(2,isqrt(p)+1)):p+=1
    return p

def mle(bits,z,p):
    ans=0
    for j in range(1<<len(z)):
        if bits>>j&1:
            v=1
            for i,x in enumerate(z):v=v*(x if j>>i&1 else 1-x)%p
            ans=(ans+v)%p
    return ans

def weighted_odd(g,h,w,p,prefix=()):
    d=w-len(prefix)
    parity=sum(prefix)%2
    v=(mle(g,list(prefix)+[2]*d,p)-mle(h,list(prefix)+[2]*d,p))%p
    S=((-1)**(d+parity)*v)%p
    z=2*pow(3,-1,p)%p
    B=(pow(3,d,p)*(mle(g,list(prefix)+[z]*d,p)-mle(h,list(prefix)+[z]*d,p)))%p
    return (S-B)*pow(2,-1,p)%p

def one_queries(rng):
    count=0
    for w in range(1,8):
        p=prime_after(3**w)
        h=sum((j.bit_count()&1)<<j for j in range(1<<w))
        for _ in range(12):
            ones=rng.sample(range(1<<w),1<<(w-1))
            g=sum(1<<j for j in ones)
            test=(mle(g,[2]*w,p)-mle(h,[2]*w,p))%p
            assert bool(test)==(g!=h)
            for k in range(w+1):
                pref=tuple(rng.randrange(2) for _ in range(k))
                expected_sum=sum(1<<(j>>k).bit_count() for j in range(1<<w)
                    if j%(1<<k)==sum(x<<i for i,x in enumerate(pref))
                    and h>>j&1 and not(g>>j&1))
                assert weighted_odd(g,h,w,p,pref)==expected_sum
                count+=1
            if g!=h:
                pref=()
                for _ in range(w):
                    pref+= (0,) if weighted_odd(g,h,w,p,pref+(0,)) else (1,)
                j=sum(x<<i for i,x in enumerate(pref))
                assert h>>j&1 and not(g>>j&1)
    return count

def two_queries(rng):
    checks=queries=xorqueries=0
    for ell in range(1,6):
        M=1<<ell;w=ell+3;p=prime_after(3**w)
        for _ in range(10):
            f,g=rng.getrandbits(M),rng.getrandbits(M)
            G1=G2=J=0
            for y in range(1<<w):
                v=expected(y,ell,f,g)
                G1|=(v&1)<<y
                G2|=((v>>1)&1)<<y
                if not(v&3) and y.bit_count()&1:J|=1<<y
            assert J.bit_count()==(f&g).bit_count()
            assert mle(J,[pow(2,-1,p)]*w,p)*pow(2,w,p)%p==J.bit_count()
            # XOR-only joint extension: leading coefficient of X(t,...,t).
            X=G1^G2
            from math import comb, factorial
            lead=sum((-1)**(w-i)*comb(w,i)*mle(X,[i]*w,p)
                     for i in range(w+1))*pow(factorial(w),-1,p)%p
            corr=(-1)**w*lead%p
            odd=(4*M-corr)*pow(2,-1,p)%p
            assert odd==3*M-2*(f&g).bit_count()
            assert (3*M-odd)*pow(2,-1,p)%p==J.bit_count()
            xorqueries+=w+1
            # Restrict physical scratch bits 0,1 to 3 or 1; lane 2 arbitrary.
            # Remaining extension is complement(f) or g, globally on x.
            for i,tab in ((1,((1<<M)-1)^f),(2,g)):
                func=G1 if i==1 else G2
                low=[1,int(i==1),0]
                logp=p.bit_length()-1
                t=min(ell,logp.bit_length()-1);Bsize=1<<t
                a=[1<<(1<<k) for k in range(t)]
                z=[v*pow(1+v,-1,p)%p for v in a]
                scale=1
                for v in a:scale=scale*(1+v)%p
                result=0
                for hi in range(1<<(ell-t)):
                    high=[hi>>k&1 for k in range(ell-t)]
                    val=mle(func,low+z+high,p)*scale%p
                    assert val<1<<Bsize
                    result|=val<<(hi*Bsize)
                    queries+=1
                assert result==tab
            checks+=1
    return checks,queries,xorqueries

def main():
    rng=Random(20261224)
    pair_check()
    states=0
    for f,g in product(range(4),repeat=2):
        w,rows,count=native_check(1,f,g)
        states+=count
    print("16 native inverse circuits, all raw states",states,"last width",w,"last rows",rows)
    print("one-pin weighted prefix checks",one_queries(rng))
    print("two-pin tables, separate queries, XOR-only queries",two_queries(rng))

if __name__=='__main__':main()
