"""Explicit OTR-345 compiler. A truth table is a 4-bit integer indexed by 2*a+b."""
from itertools import combinations, product
from collections import Counter

def compile_otr(F):
    n=9*len(F)
    W=[(l,i) for l in (3,4,5) for i in range(n-l+1)]
    rules={pair:[] for pair in combinations(W,2)}
    for i,(j,k,f) in enumerate(F):
        a=9*i
        for l in (3,4,5):
            for u,v in ((a+1,9*j),(a+4,9*k)):
                s,t=min(u,n-l),min(v,n-l)
                if s==t: t=0 if s else 1
                rules[tuple(sorted(((l,s),(l,t))))].append((u,v,v,12))
        rules[(3,a),(4,a+3)].append((a,a+3,a+3,12))
        rules[(4,a+3),(5,a+4)].append((a+3,a+6,a+6,12))
        rules[(3,a+4),(5,a)].append((a+6,a+1,a+4,f))
    out=[]
    for ((l,s),(h,t)),rs in rules.items():
        pos=sorted(set(range(s,s+l))|set(range(t,t+h)))
        mask=sum(1<<p for p in pos)
        free=[p for p in pos if p%9 in (0,1,3,4,6)]
        ok=set()
        for bits in product(range(2),repeat=len(free)):
            x=sum(b<<p for b,p in zip(bits,free))
            def bit(i):
                assert i in pos
                return (x>>i)&1
            if all(bit(u)==((f>>(2*bit(v)+bit(w)))&1) for u,v,w,f in rs):
                ok.add(x)
        assert 0<len(ok)<2**len(pos)
        out.append((10*l+h,mask,ok))
    return out

def circuit_map(u,gates):
    # Gates in topological order, output is the last coordinate.
    F=[(i,i,12) for i in range(u)]+list(gates)
    m=len(F)
    return F+[(m-1,m+1,1),(m,m,12)]

def check(F,expected,raw=False):
    tables=compile_otr(F)
    m=len(F)
    family=(34,35,45)
    counts=Counter()
    if raw:
        words=range(1<<(9*m))
    else:
        # Enumerate all payloads after the common marker and copy tests.
        def encode(x,y,z):
            b=lambda a,i:(a>>i)&1
            return sum((b(x,i)+2*b(x,j)+8*b(y,i)+16*b(x,k)+64*b(z,i))<<(9*i)
                       for i,(j,k,f) in enumerate(F))
        words=(encode(*a) for a in product(range(1<<m),repeat=3))
        tables=[t for t in tables if t[0] in family and len(t[2]) < 2**sum((t[1]>>i)&1 for i in range(9*m) if i%9 in (0,1,3,4,6))]
    for x in words:
        bad=set()
        for h,mask,ok in tables:
            if (x&mask) not in ok:
                if h not in family: break
                bad.add(h)
        else:
            for r in range(4):
                for a in combinations(family,r):
                    if not bad.intersection(a):counts[a]+=1
    for r in range(4):
        for a in combinations(family,r):
            assert counts[a]==(expected if r==3 else 2**((3-r)*m))
    return counts

if __name__=='__main__':
    for f in range(16):
        check([(0,0,f)],1-(f&1)+(f>>3),True)
    print(check([(0,1,8),(0,1,7)],1,True))
    for f in range(16):
        check(circuit_map(2,[(0,1,f)]),f.bit_count())
    print("All checks passed")

    for m in range(1,5):
        for w in range(1<<m):
            shares=[(a,b,w^a^b) for a,b in product(range(1<<m),repeat=2)]
            for i,j in combinations(range(3),2):
                assert len({(s[i],s[j]) for s in shares})==1<<(2*m)
            assert all((a^b^c)==w for a,b,c in shares)
    print("Share checks passed")
