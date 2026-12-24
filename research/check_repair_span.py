"""Finite controls for repair_span.md. Python 3.10+, standard library."""
from itertools import combinations
from math import comb

def basis(rows):
    b = {}
    for x in rows:
        while x:
            i = x.bit_length()-1
            if i not in b:
                b[i] = x
                break
            x ^= b[i]
    return b

def cliques(k):
    edges = list(combinations(range(2*k),2))
    for W in combinations(range(2*k),k):
        yield sum(1<<i for i,(u,v) in enumerate(edges) if u in W and v in W)

def dot(a,b):
    return (a&b).bit_count()%2

def rows_for_graph(f, masks):
    return [a for a in masks if a&f==a]

def query(rows,z,x):
    return int(any(not z or dot(a,x) for a in rows))

def tree(values,controls):
    if len(values)==1:
        return values[0]
    i=len(values)//2
    l,r=tree(values[:i],controls>>1),tree(values[i:],controls>>1)
    return l^((controls&1)&(l^r))

def selected(n,c):
    off=0
    while n>1:
        if c&1:
            off+=n//2
            n-=n//2
        else:
            n//=2
        c>>=1
    return off

def main():
    for k in (2,6,10):
        m=comb(2*k,2)
        b=basis(cliques(k))
        assert len(b)==m
        print('full clique span',k,m)
    masks=list(cliques(2))
    count=0
    for f in range(64):
        rows=rows_for_graph(f,masks)
        for x in range(64):
            assert query(rows,0,x)==int(bool(f))
            assert query(rows,1,x)==int(bool(f&x))
            for y in range(64):
                ok=any(dot(a,x) and dot(a,y) for a in rows)
                assert ok==bool(f&x&y)
                count+=1
    print('common witness triples',count)
    for k in (2,6):
        masks=list(cliques(k))
        m=comb(2*k,2)
        for a in masks:
            assert rows_for_graph(a,masks)==[a]
        for t in (2,3,5):
            # Adjacent differences, cyclic wrap followed by a repeated round.
            g=[(1<<i)^(1<<((i+1)%t)) for i in range(t)]+[3]
            R=basis(sum(a<<(j*m) for j in range(t) if row>>j&1)
                    for row in g for a in masks)
            assert len(R)==(t-1)*m
        print('unique witnesses and cyclic ranks',k)
    for m in range(1,10):
        for x in range(1<<m):
            for c in range(1<<(m-1).bit_length()):
                i=selected(m,c)
                v=[(x>>j)&1 for j in range(m)]
                assert tree(v,c)==v[i]
    print('balanced selector cases passed')

if __name__=='__main__':
    main()
