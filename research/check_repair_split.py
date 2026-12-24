"""Deterministic finite controls for repair_split.md. Python 3.10+, standard library."""
from itertools import combinations
from math import comb

def rank(rows):
    basis = {}
    for v in rows:
        while v:
            i = v.bit_length()-1
            if i not in basis:
                basis[i] = v
                break
            v ^= basis[i]
    return len(basis)

def block(x, y, m, width):
    for j in range(0, m, width):
        mask = (1 << min(width, m-j))-1
        a, b = (x >> j) & mask, (y >> j) & mask
        if not sum((a == u) * ((b & u) == 0) for u in range(mask+1)):
            return 1
    return 0

def check_graph():
    # ell=2: four universal vertices and two disjoint four-vertex components.
    # Gadget anchor is empty here. Also test a nonempty anchor below.
    count = 0
    for size in (2,3,4):
        N = 6*size
        pad = set(range(2*size))
        core = list(range(2*size,4*size))
        anchor = set(range(4*size,5*size-2))
        leaves = list(range(5*size-2,N))
        edges = list(combinations(leaves,2))
        assert len(edges)==comb(size+2,2)
        core_edges = list(combinations(core,2))
        core_tests = [0,(1<<len(core_edges))-1] if size>2 else range(64)
        masks = range(64) if size==2 else (0,1,2,3,1<<(len(edges)-1))
        for f in core_tests:
            for x in masks:
                for y in masks:
                    G = set()
                    for i,j in combinations(range(N),2):
                        if i in pad or j in pad or (i in anchor and j>=4*size):
                            G.add((i,j))
                    G.update(e for i,e in enumerate(core_edges) if f>>i&1)
                    G.update(e for i,e in enumerate(edges) if (x&y)>>i&1)
                    def clique(U):
                        return any(all(pair in G for pair in combinations(W,2))
                                   for W in combinations(U,size))
                    # Delete the universal vertices, test all candidate cliques.
                    result = clique(range(2*size,N))
                    assert result == (clique(core) or bool(x&y))
                    count += 1
    return count

def main():
    for m in range(1,9):
        a = range(1<<m)
        rows = [sum(bool(x&y)<<y for y in a) for x in a]
        assert rank(rows)==(1<<m)-1
        for w in {1,2,3,m}:
            assert all(block(x,y,m,w)==bool(x&y) for x in a for y in a)
    print('Rank and block decoding passed for m=1..8.')
    print('Graph cases passed:',check_graph())
    for n in range(4,11):
        d=(n-1).bit_length()
        masks=[sum(1<<i for i in T) for T in combinations(range(n),d)]
        def profile(z):
            return sum((z!=0 and z&s==z)<<j for j,s in enumerate(masks))
        profiles=[profile(z) for z in range(1<<n)]
        assert all(profiles[z]==1<<j for j,z in enumerate(masks))
        def code(z):
            return z if 0<z.bit_count()<=d else 0
        assert all((profiles[x]==profiles[y])==(code(x)==code(y))
                   for x in range(1<<n) for y in range(1<<n))
    print('Profile equality and identity restrictions passed for n=4..10.')

if __name__=='__main__':
    main()
