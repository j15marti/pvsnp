"""Deterministic checks. Run python3 F28_check.py with assertions enabled."""
from itertools import product, combinations

def rank(rows):
    piv={}
    for x in rows:
        while x:
            k=x.bit_length()
            if k in piv:x^=piv[k]
            else:
                piv[k]=x
                break
    return len(piv)

def cover(E,n):
    return all(len({(e[i],e[j]) for e in E})==n*n for i,j in [(0,1),(1,2),(2,0)])

def matching(E,n):
    # Deterministic exact matching by states of used Y and Z vertices.
    states={(0,0)}
    for i in range(n):
        pairs=[(1<<j,1<<k) for u,j,k in E if u==i]
        states={(a|j,b|k) for a,b in states for j,k in pairs if not (a&j or b&k)}
        if not states:return False
    return True

def check_faces(t):
    m=2
    n=m+3*t
    w=[0]*m+[4]+[1]*(2*t-2)+[-2]*(t+1)
    def counts(e):
        return sum(w[a]>0 for a in e),sum(a<m for a in e)
    cells=set(product(range(n),repeat=3))
    old=set(product(range(m),repeat=3))
    free={e for e in cells if counts(e) in [(1,2),(3,0)]}
    assert len(free)==3*(2*t-1)*m*m+(2*t-1)**3
    T={e for e in cells-old-free if sum(w[a] for a in e)>=0}
    R={e for e in cells if counts(e)[0]%2==0}
    assert cover(R,n) and not matching(R,n)
    for e in free:
        assert matching(R|{e},n)
    k=0
    for x in range(256):
        H={v for i,v in enumerate(sorted(old)) if x>>i&1}
        if not cover(H,m):continue
        k+=1
        assert cover(T|H,n)
        assert matching(T|H,n)==matching(H,m)==matching(T|H|free,n)
    assert k==35
    print('side',n,'free',len(free),'promised targets',k,'OR singleton tests',len(free))

def control():
    # Label each of 32 columns by (1,i) in six dimensions.
    cols=[32+i for i in range(32)]
    assert rank(cols)==6
    for k in (1,2,3):
        assert all(rank(s)==k for s in combinations(cols,k))
    assert rank(cols[:4])==3
    print('control 32 products, optimum 6, first saving at width 4')

def polar():
    # All quadratic polar matrices on five formal bits. Compare rank/2
    # with minimum product count found by BFS on decomposable wedges.
    from collections import deque
    pairs=list(combinations(range(5),2))
    wedges={sum(((((a>>i)&(b>>j))^((a>>j)&(b>>i)))&1)<<k for k,(i,j) in enumerate(pairs)) for a in range(32) for b in range(32)}
    dist={0:0}
    todo=deque([0])
    while todo:
        s=todo.popleft()
        for e in wedges:
            if s^e not in dist:
                dist[s^e]=dist[s]+1
                todo.append(s^e)
    assert len(dist)==1024
    for s,c in dist.items():
        rows=[0]*5
        for k,(i,j) in enumerate(pairs):
            if s>>k&1:
                rows[i]|=1<<j
                rows[j]|=1<<i
        assert rank(rows)==2*c
    print('quadratic polar checks',len(dist))

if __name__=='__main__':
    check_faces(1)
    check_faces(2)
    control()
    polar()
