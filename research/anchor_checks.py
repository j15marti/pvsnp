"""Exhaust the local graph tests, including arbitrary reconstructed spokes."""
from itertools import combinations

def check(n,k):
    w=0
    B=tuple(range(1,k-1))
    R=tuple(range(k-1,n))
    outside=set(combinations(range(1,n),2))
    unique=set(combinations(range(1,k+1),2))
    broken=outside-{(1,2)}
    tests=0
    for mask in range(1<<len(B)):
        spokes={(0,i) for j,i in enumerate(B) if mask>>j&1}
        for base,extra in [(unique,()),(outside,()),(broken,())]+[(broken,(i,)) for i in R]:
            graph=base|spokes|{(0,i) for i in extra}
            valid=[c for c in combinations(range(n),k) if set(combinations(c,2))<=graph]
            assert valid and all(w not in c for c in valid)
            if base==unique:
                assert len(valid)==1
            tests+=1
        for p in B:
            graph=(outside|spokes|{(0,i) for i in R})-{(0,p)}
            assert unique<=graph and (0,p) not in graph
            tests+=1
    return tests

if __name__=="__main__":
    print(sum(check(n,k) for k in range(4,10) for n in range(k+2,2*k+1) if n<=13))
