"""Finite independent checks of the main lemmas. No SAT assumption required."""
from itertools import product, combinations
from math import comb

def dot(u,x):
    return (u&x).bit_count()%2

def graphs(n):
    edges=list(combinations(range(n),2))
    # All zero and unit constraints force d=0, c=a&b.
    pairvalues=set()
    for a,b in product(range(1<<n),repeat=2):
        def f(x):return (dot(a,x)&dot(b,x))^dot(a&b,x)
        assert not any(f(1<<i) for i in range(n))
        pairvalues.add(sum(f((1<<i)|(1<<j))<<k for k,(i,j) in enumerate(edges)))
    colors={sum(int(c[i]!=c[j])<<k for k,(i,j) in enumerate(edges))
            for c in product(range(3),repeat=n)}
    yes=0
    for mask in range(1<<len(edges)):
        expected=any(v&mask==mask for v in colors)
        assert expected==any(v&mask==mask for v in pairvalues)
        yes+=expected
    print('graphs, colorable',1<<len(edges),yes)
def insert(v,B):
    while v:
        i=v.bit_length()
        if i not in B:
            B[i]=v
            return True
        v^=B[i]
    return False
def robust():
    tests=0
    for stream in product(range(1,8),repeat=5):
        for k in range(3):
            B=[{} for _ in range(k+1)]
            stored=[]
            for v in stream:
                if any(insert(v,b) for b in B):stored.append(v)
            for a in range(8):
                def clipped(rows):return min(k+1,sum(dot(a,v) for v in rows))
                assert clipped(stream)==clipped(stored)
                tests+=1
    print('truncated violation checks',tests)
def suffix(n,d):
    mon=[v for v in range(1<<n) if v.bit_count()<=d]
    B={}
    for z in mon:
        x=z^((1<<n)-1)
        row=sum(int(x&m==m)<<i for i,m in enumerate(mon))
        assert insert(row,B)
    print('suffix n, degree, full rank',n,d,len(B))
def array():
    r=2
    def row(t,i,j):return (t>>(r*(r*i+j)))&3
    def predicate(t,i0,k,i,j,z):
        return int(i0==i)&(((z^row(t,i0,j))>>k)&1)
    total=0
    for t,v in combinations(range(256),2):
        ix=((t^v)&-(t^v)).bit_length()-1
        i0,j0,k=ix//4,(ix//2)%2,ix%2
        assert all(not predicate(t,i0,k,i,j,row(t,i,j))
                   for i,j in product(range(r),repeat=2))
        assert predicate(t,i0,k,i0,j0,row(v,i0,j0))
        total+=1
    print('distinguished array pairs',total)
if __name__=='__main__':
    graphs(6)
    robust()
    array()
    for n,d in [(6,1),(9,2),(12,3),(10,4)]:suffix(n,d)
    for d in (8,64,512):assert comb(4*d,d)>=4**d
