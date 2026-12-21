"""Run python3 F29_check.py with assertions enabled. No third-party packages."""
from itertools import combinations, product
from functools import reduce
from operator import xor
from collections import deque

def span(gens):
    s={0}
    for x in gens:s |= {a^x for a in s}
    return s

def packing(b,edges,rows):
    value=[0]*(1<<b)
    for s in range(1,1<<b):
        u=s&-s
        while True:
            old=u
            for e in edges:
                if (e&s)==e and e&u:u|=e
            if u==old:break
        zero=(u==s and all(bin(r&s).count('1')%2==0 for r in rows))
        value[s]=int(zero)
        sub=(s-1)&s
        while sub:
            value[s]=max(value[s],value[sub]+value[s^sub])
            sub=(sub-1)&s
    return value[-1]

def exhaustive_forest():
    # All four-slot graphs, two output uses, and kernels 0 and span(1111).
    b=4
    pairs=[(1<<i)|(1<<j) for i,j in combinations(range(b),2)]
    totals=[]
    for ker in ([0],[0,15]):
        count=0
        for bits in range(64):
            edges=[e for i,e in enumerate(pairs) if bits>>i&1]
            opts=[1,2,4,8]+edges
            cost={}
            for size in range(5):
                for subset in combinations(opts,size):
                    reach=span(subset+tuple(ker))
                    for a in reach:
                        for c in reach:cost.setdefault((a,c),size)
            for a,c in product(range(16),repeat=2):
                best=max(packing(b,edges,(a^i,c^j)) for i,j in product(ker,repeat=2))
                assert cost[a,c]==b-best
                count+=1
        totals.append(count)
    print('forest comparisons, independent and dependent',totals)

def basis(n):
    pairs=list(combinations(range(n),2))
    def wedge(a,b):
        return sum(((((a>>i)&(b>>j))^((a>>j)&(b>>i)))&1)<<k for k,(i,j) in enumerate(pairs))
    D={wedge(a,b) for a in range(1<<n) for b in range(1<<n)}
    dist={0:0}
    q=deque([0])
    while q:
        v=q.popleft()
        for e in D:
            if v^e not in dist:
                dist[v^e]=dist[v]+1
                q.append(v^e)
    return D,dist,wedge

def joint():
    D,c,w=basis(4)
    # Independent BFS allowing one product on either or both outputs.
    moves={(e,0) for e in D}|{(0,e) for e in D}|{(e,e) for e in D}
    q=deque([(0,0)])
    seen={(0,0):0}
    while q:
        x,y=q.popleft()
        for a,b in moves:
            pair=x^a,y^b
            if pair not in seen:
                seen[pair]=seen[x,y]+1
                q.append(pair)
    assert len(seen)==4096
    for (x,y),k in seen.items():
        assert min(c[z]+c[x^z]+c[y^z] for z in c)==k
    print('joint comparisons',len(seen))
    pts=(1,32,45,55)
    assert all(p in D for p in pts) and len(span(pts))==16
    assert all(x^y not in D for x,y in combinations(pts,2))
    assert reduce(xor,pts)==59 and 59 in D
    print('pair-library gap',4,1)
    D,c,w=basis(6)
    a,b,d,e,f,g=[1<<i for i in range(6)]
    for x,y,expect in [(w(a,b)^w(d,e),w(a,b)^w(f,g),3),
                       (w(a,d)^w(b,e),w(a,f)^w(b,g),4)]:
        assert (c[x],c[y],c[x^y])==(2,2,2)
        assert min(c[z]+c[x^z]+c[y^z] for z in c)==expect
        print('scalar costs 2 2 2, joint',expect)
def arithmetic():
    for m in [8,11,14,17]:
        old=3*m*m+3*(m+3)**2+2
        new=9*m*m+27
        assert new-old==3*m*m-18*m-2
        print(m+6,m,old,new,new-old)
if __name__=='__main__':
    arithmetic()
    exhaustive_forest()
    joint()
