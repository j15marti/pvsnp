"""Python 3.10+. One-seed OTR-4 selector merge. Run with assertions enabled."""
from itertools import product
from functools import reduce
from collections import Counter

def f(code,a,b,c):
    if not code:
        return 1 ^ (a & b)
    return ((code&1)&a&b)^((code>>1)&1&a&c)^((code>>2)&1&b&c)^((code>>3)&1&a&b&c)

def mux(s,a,b):
    return b if s else a

def compressed(x,y,z,w,override=None):
    return f(7+8*(x if override is None else override), z, mux(x,w,y), mux(z,x,w))

def build(rows):
    # The row list starts at site 2. Allocate H,L, then A,B,C,T and complements.
    m=len(rows)+2
    H,L=0,1
    def reg(j):
        return [2+j*m+i for i in range(m)]
    A,B,C,T=map(reg,range(4))
    n=8*m+2
    def bar(x):
        return x^1 if x<2 else x+4*m
    gates={}
    def put(i,a,b,c,s=L,word=15):
        def bank(t):
            return t if isinstance(t,tuple) else (t,t,L)
        u,v,w=map(bank,(a,b,c))
        gates[i]=(word,i,*u[:2],*v[:2],*w[:2],u[2],v[2],w[2],s)
    def copy(i,a):
        put(i,a,a,a)
    def add(i,a,b):
        put(i,a,b,H,H)
    put(H,L,L,L,L,0)
    put(L,H,H,H,H)
    for j in range(2,2+4*m):
        put(bar(j),j,H,H,j)
    copy(T[0],H)
    copy(T[1],L)
    for i,(kind,*p) in enumerate(rows,2):
        if kind=='pin':
            copy(T[i],H if p[0] else L)
        elif kind=='compressed':
            x,y,z,w=[A[k] for k in p]
            put(T[i],z,(w,y,x),(x,w,z),x)
        elif kind=='free':
            add(T[i],A[i-1],A[i])
        elif kind=='nand':
            j,k=p
            add(T[i],bar(A[i-1]),(L,A[k],A[j]))
        else:
            raise ValueError(kind)
    for i in range(m):
        copy(A[i],B[i])
        copy(B[i],C[i])
        if i<2:
            copy(C[i],T[i])
        else:
            add(C[i],T[i],(B[1],B[0],A[i-1]))
    return [gates[j] for j in range(n)]

def pack(records):
    n=len(records)
    k=n//2
    w=(n-1).bit_length()
    return ('1'*n+'0'+format(k,f'0{w+1}b')+
            ''.join(format(word,'05b')+''.join(format(a,f'0{w}b') for a in add)
                    for word,*add in records))

def unpack(bits):
    n=bits.index('0')
    w=(n-1).bit_length()
    pos=n+1
    def take(t):
        nonlocal pos
        pos+=t
        return int(bits[pos-t:pos],2)
    k=take(w+1)
    assert k==n//2
    records=[]
    for i in range(n):
        word=take(5)
        args=[take(w) for _ in range(11)]
        assert args[0]==i and max(args)<n
        records.append((word,*args))
    assert pos==len(bits)
    return records

def val(record,v):
    word,i,a,b,c,d,e,g,p,q,r,t=record
    return f((word&15) if v[t] else (word>>1),v[b if v[p] else a],
             v[d if v[q] else c],v[g if v[r] else e])

def misses(recs,v):
    return {i for i,rec in enumerate(recs) if val(rec,v)!=v[i]}

def complete(recs,a,which='ABC'):
    m=len(a)
    v=[1,0]+list(a)+[0]*(7*m)
    def fill(j):
        v[j]=val(recs[j],v)
        v[j+4*m]=1-v[j]
    for j in range(2,2+m):
        v[j+4*m]=1-v[j]
    for j in range(2+3*m,2+4*m):
        fill(j)
    for i in range(m):
        b,c=2+m+i,2+2*m+i
        if 'A' in which:
            v[b]=a[i]
            v[b+4*m]=1-v[b]
        if 'C' in which:
            fill(c)
        else:
            v[c]=v[b]
            v[c+4*m]=1-v[c]
        if 'A' not in which:
            fill(b)
    return v

def profile(recs):
    m=(len(recs)-2)//8
    for pair in ('AB','AC','BC'):
        missing=next(i for i,name in enumerate('ABC') if name not in pair)
        ignore=set(range(2+m*missing,2+m*(missing+1)))
        changes=Counter()
        for a in product((0,1),repeat=m):
            v=complete(recs,a,pair)
            assert sum(v)*2==len(v)
            before=misses(recs,v)
            assert before<=ignore
            v[2+m]^=1
            diff=before^misses(recs,v)
            h=tuple(int(i in diff) for i in range(2+2*m,2+3*m))
            assert h==(0,0)+a[1:-1]
            changes[h]+=1
        assert len(changes)==1<<(m-2) and set(changes.values())=={4}

def solutions(recs):
    m=(len(recs)-2)//8
    for a in product((0,1),repeat=m):
        v=complete(recs,a)
        if not misses(recs,v):
            assert sum(v)*2==len(v)
            yield a

def single_mux_test():
    # All affine functions of six data bits and two formal compressed answers.
    def table(j):
        return sum(((i>>j)&1)<<i for i in range(64))
    x=[table(i) for i in range(6)]
    p=[x[i]&x[i+1] for i in (0,2,4)]
    rows=[(1<<64)-1]+x+[p[0]^p[1],p[1]^p[2]]
    span=[0]
    for a in rows:
        span+=[f^a for f in span]
    S=set(span)
    assert len(S)==512
    assert all(q not in S for q in p)
    count=0
    for i,f in enumerate(span):
        for j,g in enumerate(span):
            assert ((f&g) in S)==(i<2 or j<2 or i//2==j//2)
            count+=1
    print("One-mux affine-product tests:",count)

def run():
    assert len({tuple(f(op,*v) for v in product((0,1),repeat=3)) for op in range(16)})==16
    bad=[0,0]
    for x,y,z,w in product((0,1),repeat=4):
        wanted=(x&y)^(z&w)
        assert compressed(x,y,z,w)==wanted
        for j in (0,1):
            bad[j]+=int(compressed(x,y,z,w,j)!=wanted)
    assert min(bad)>0
    print("Fixed window mistakes out of 16:",bad)
    frames=[]
    for data in range(64):
        bits=[(data>>i)&1 for i in range(6)]
        rows=[('pin',bits[i]^(bits[i-1] if i else 0)) for i in range(6)]
        rows.extend([('compressed',2,3,4,5),('compressed',4,5,6,7)])
        recs=build(rows)
        binary=pack(recs)
        assert unpack(binary)==recs
        frames.append(int(binary,2))
        v=[0]*len(recs)
        assert misses(recs,v)=={0}
        v[0]=1
        assert len(misses(recs,v))>=40
        ans=list(solutions(recs))
        p,q,r=[bits[i]*bits[i+1] for i in (0,2,4)]
        assert ans==[tuple([1,0]+bits+[bits[-1]^p^q,bits[-1]^p^r])]
        if data==13:
            profile(recs)
    for x in range(64):
        assert frames[x]==frames[0]^reduce(
            int.__xor__,[frames[1<<i]^frames[0] for i in range(6) if x>>i&1],0)
    print("64 unique ten-position frames, bits per frame:",len(binary))
    print("3072 pair completions and flip tests passed")
    count=0
    for j,k in product(range(2,4),repeat=2):
        for l,u in product(range(2,5),repeat=2):
            rows=[('free',),('free',),('nand',j,k),('nand',l,u),
                  ('nand',5,5),('nand',6,7)]
            recs=build(rows)
            expected=[]
            for x,y in product((0,1),repeat=2):
                a=[1,0,x,y]
                for i,h in ((j,k),(l,u)):
                    a.append(1-a[i]*a[h])
                if a[-1]:
                    expected.append(tuple(a+[0,1]))
            assert sorted(solutions(recs))==sorted(expected)
            count+=1
    print("Exact witness lists for NAND circuits:",count)

if __name__=='__main__':
    single_mux_test()
    run()
