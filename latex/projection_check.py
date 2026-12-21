"""Exhaustive finite checks of the two projection ingredients. Python 3."""
from itertools import combinations, product

def check_forests():
    count = 0
    for n in range(2, 7):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            adj = [set() for _ in range(n)]
            for i, (u,v) in enumerate(pairs):
                if (mask >> i) & 1:
                    adj[u].add(v)
                    adj[v].add(u)
            active = {v for v in range(n) if adj[v]}
            candidates = set(active)
            independent = set()
            while candidates:
                v = min(candidates)
                independent.add(v)
                candidates -= adj[v] | {v}
            for centers in (independent, active-independent):
                leaves = active-centers
                assert all(adj[v] & centers for v in leaves)
            count += 1
    return count

def check_projection():
    # All 3-input monotone truth tables, star, mixed and matching layouts.
    bits = list(product((0,1), repeat=3))
    count = 0
    for f in product((0,1), repeat=8):
        if any(a > b and all(i <= j for i,j in zip(u,v))
               for u,a in zip(bits,f) for v,b in zip(bits,f)):
            continue
        for parent in [(0,0,0),(0,0,1),(0,1,2)]:
            r = max(parent)+1
            # Three binary choice parts and one part of accepting witnesses.
            parts = [[(i,b) for b in range(2)] for i in range(3)]
            parts.append([(3,y) for y,a in zip(bits,f) if a])
            parts.extend([[(4+i,None)] for i in range(r)])
            k = 4+r
            for x in bits:
                def edge(a,b):
                    (i,u),(j,v) = sorted([a,b],key=lambda p:p[0])
                    if i==j: return False
                    if i<3 and j==3: return u==v[i]
                    if i<3 and j==4+parent[i] and u==1: return bool(x[i])
                    return True
                # A k-clique has one vertex in each independent part.
                got = any(all(edge(a,b) for a,b in combinations(choice,2))
                          for choice in product(*parts))
                assert got == bool(f[bits.index(x)])
                count += 1
    return count

if __name__ == "__main__":
    print("Graphs:",check_forests())
    print("Projection tests:",check_projection())
