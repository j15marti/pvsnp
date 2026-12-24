from itertools import combinations
from math import comb

def edges(vertices):
    return set(combinations(sorted(vertices), 2))

for l in range(3, 9):
    V = set(range(3*l))
    B = set(range(l+2))
    for t in range(1, l+1):
        T = set(range(t))
        E = edges(B) - edges(B-T)
        assert len(E) == comb(l+2,2)-comb(l+2-t,2)
        for u in T:
            assert sum(u in e for e in E) < 2*l-1
        for e in E:
            S = (V-B) | set(e)
            assert len(S) == 2*l and edges(S) & E == {e}
            if l == 3:
                for K in combinations(sorted(V), 2*l):
                    assert (edges(K) <= (edges(S) | E)) == (set(K) == S)
print("Passed block and degree checks for l=3..8 and all candidate cliques at l=3")
