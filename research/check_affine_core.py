"""Finite controls. A set bit is an edge for clique and a defect for the sparse control."""
from itertools import combinations
from math import comb
for l in (2,3,4):
    edges=list(combinations(range(3*l),2))
    k=2*l
    B=set(range(k))
    m=comb(k,2)
    for q in range(l+1):
        # Triangular pivot equations: each pivot depends on original free data.
        piv=[edges.index((i,k+i)) for i in range(q)]
        for rhs in range(1<<q):
            for bits in (range(1<<m) if l==2 else (0,1,2**m-1,2**m-2)):
                E={a for j,a in enumerate(combinations(range(k),2)) if bits>>j&1}
                for i,p in enumerate(piv):
                    if ((rhs>>i)^(bits>>i)^(bits>>(i+1)))&1:
                        E.add(edges[p])
                assert all(sum(t in a for a in E)<k-1 for t in range(k,3*l))
                assert (set(combinations(range(k),2))<=E)==(bits==2**m-1)
    missing={(2*i,2*i+1) for i in range(l+1)}
    assert all(any(a in S and b in S for a,b in missing) for S in map(set,combinations(range(3*l),k)))
    print(l,len(edges),m,'passed')
for j in range(1,4):
    l=4**j; N=comb(3*l,2)
    w=sum(comb(N,i) for i in range(l+1))
    w+=int(w%2==0)
    assert w%2==1 and N-l-(w.bit_length()-1)>=comb(2*l,2)
    print(l,N,'control degree floor',N-l-(w.bit_length()-1))
