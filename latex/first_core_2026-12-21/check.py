"""Exhaustive finite checks. No third-party packages. Python 3.10+."""
from itertools import combinations, product
from collections import Counter

def first(H, y, K):
    for j in range(1,len(y)+1):
        for k in range(1,min(K,j)+1):
            for A in combinations(range(j),k):
                if all(any(h[i]!=y[i] for i in A) for h in H):
                    return j,A
    return None

def run(H, N, K):
    stats=Counter()
    for y in product((0,1),repeat=N):
        result=first(H,y,K)
        end=result[0] if result else N+1
        if result:
            j,A=result
            assert j-1 in A
            witnesses=[]
            for a in A:
                h=next(h for h in H if all(h[i]==y[i] for i in A if i!=a))
                assert h[a]!=y[a]
                witnesses.append(h)
            assert len(set(witnesses))==len(A)
        stats[len(result[1]) if result else 0]+=1
        for j in range(end):
            V=list(H)
            steps=0
            while True:
                assert V
                i=next((i for i in range(j) if 4*sum(h[i]==y[i] for h in V)<=3*len(V)),None)
                if i is None:break
                V=[h for h in V if h[i]==y[i]]
                steps+=1
                assert steps<K
            assert all(4*sum(h[i]==y[i] for h in V)>3*len(V) for i in range(j))
    print('size, addresses, cap, histogram (0 means no alarm)',len(H),N,K,dict(sorted(stats.items())))
if __name__=='__main__':
    X=list(product((0,1),repeat=3))
    H=[tuple((b+sum(a*t for a,t in zip(A,x)))%2 for x in X)
       for A in X for b in range(2)]
    run(H,8,12)
    # All 16 unit vectors. A zero string has no 12-point conflict,
    # although no unit vector fits it. This tests the majority branch.
    # The second family is tested on the all-zero stream below.
    U=[tuple(int(i==j) for j in range(16)) for i in range(16)]
    assert first(U,(0,)*16,12) is None and (0,)*16 not in U
    assert all(sum(h[i] for h in U)==1 for i in range(16))
    print('unit-vector negative control passed')
