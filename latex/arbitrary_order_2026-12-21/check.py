"""Finite tests. Exhaustive search replaces the hypothetical PH algorithms."""
from itertools import product, permutations
from random import Random

def affine(n, rows):
    return sum(1<<x for x in range(1<<n)
               if all(((x&r).bit_count()^(r>>n))&1==0 for r in rows))

def isolation():
    # Enumerate all maps, including repeated buckets, on a 4-address universe.
    counts=0
    for k in range(1,4):
        masks=[affine(2,r) for r in product(range(8),repeat=k)]
        for d,e in product(range(1,16),range(16)):
            u=d|e
            if (2*u.bit_count()-1).bit_length()!=k:continue
            wins=sum((q&u).bit_count()==1 and bool(q&d) for q in masks)
            assert wins*72>=len(masks)
            counts+=1
    print("affine probability checks",counts)

def passes(f,g,h,Q):
    return all(((q&(h^g)).bit_count()>1 or (q&(f^h)).bit_count()%2==0) for q in Q)

def exhaust():
    # All 8-bit truth tables. On 8 addresses every pair is an affine line.
    Q=[(1<<a)|(1<<b) for a in range(8) for b in range(a)]
    Q.append(1)
    checks=0
    # Translation by g converts every triple to the case g=0.
    for e,d in product(range(256),repeat=2):
        h=e^d
        ok=passes(e,0,h,Q)
        if d==0:assert ok
        if d and d.bit_count()*2>=e.bit_count():
            # Require contraction only when isolation holds.
            if any((q&(d|e)).bit_count()==1 and q&d for q in Q):assert not ok
        checks+=1
    print('translated candidate checks with isolation guard',checks)
    assert any(passes(e,0,e^d,Q) and d and d.bit_count()*2>=e.bit_count()
               for e,d in product(range(256),repeat=2)) # a deliberately inadequate family
    print("inadequate-family control detected")

def compressed():
    rng=Random(20261221)
    n=9
    N=1<<n
    # 22 functions, including errors at all distance scales.
    C=[0]+[(1<<(1<<k))-1 for k in range(n+1)]+[rng.getrandbits(N) for _ in range(11)]
    pairs={(d,e) for f,g,h in product(C,repeat=3)
           if (d:=f^h) and 8*d.bit_count()>=(e:=f^g).bit_count()}
    pending=pairs.copy()
    Q=[]
    for step in range(10000):
        if not pending:break
        k=step%(n+1)+1
        q=affine(n,[rng.randrange(2*N) for _ in range(k)])
        left={(d,e) for d,e in pending if not ((q&d) and (q&(d|e)).bit_count()==1)}
        if len(left)<len(pending):Q.append(q)
        pending=left
    assert not pending and len(Q)<N
    total=steps=0
    for f,g in product(C,repeat=2):
        for h in C:
            if passes(f,g,h,Q):
                assert h==f or 2*(h^f).bit_count()<(g^f).bit_count()
            if h==f:assert passes(f,g,h,Q)
            total+=1
        for _ in range(n+1):
            valid=[h for h in C if passes(f,g,h,Q)]
            g=max(valid,key=lambda h:(h^f).bit_count())
            steps+=1
        assert f==g
    print('compressed test: addresses, buckets, eligible difference pairs, triples, rounds',N,len(Q),len(pairs),total,steps)

def masked():
    cnt=0
    triples=[(0,0,0),(1,0,0),(0,1,0),(0,0,1)]
    for f in product(triples,repeat=2):
        for mask in product(range(2),repeat=2):
            for orders in product(list(permutations(range(2))),repeat=3):
                # edge i goes from i to i+1
                edge=[[0,0] for _ in range(3)]
                for i,order in enumerate(orders):
                    for a in order:
                        for j in (i,(i-1)%3):edge[j][a]^=f[a][i]^mask[a]
                for a in range(2):
                    assert tuple(edge[i][a]&edge[(i-1)%3][a] for i in range(3))==f[a]
                cnt+=1
    print('masked streams',cnt)
if __name__=='__main__':
    isolation()
    exhaust()
    compressed()
    masked()
