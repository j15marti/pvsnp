"""Finite checks for flag_kernel.md. Run python3 check_flag_kernel.py.
Small structural tests, not tests of asymptotic constants. No external packages.
"""
from itertools import combinations, product
from random import Random

def parity(x):
    return x.bit_count() & 1

def insert(basis, value, support):
    """Eliminate a column, storing a vector of edges witnessing each pivot."""
    while value:
        pivot = value.bit_length() - 1
        if pivot not in basis:
            basis[pivot] = value, support
            return None
        v, s = basis[pivot]
        value ^= v
        support ^= s
    return support

def trial(seed):
    rng = Random(seed)
    m, b, g = 4, 12, 14
    n = g * b
    edges = list(combinations(range(n), 2))
    tiles = {ij: [] for ij in combinations(range(g), 2)}
    cols = [0] * len(edges)
    for e, (u,v) in enumerate(edges):
        i,j = u//b, v//b
        if i != j:
            tiles[i,j].append(e)
            # Four common directions. One residual per non-reserve tile.
            cols[e] = rng.randrange(16)
            if (i,j) != (0,1) and rng.randrange(2):
                cols[e] ^= 1 << (4 + ((i+j) % 2))
    rows = [sum(1<<e for e,c in enumerate(cols) if (c>>a)&1) for a in range(6)]
    def solve_tile(pair, base):
        piv = base.copy()
        word = 0
        for e in tiles[pair]:
            z = insert(piv, cols[e], 1<<e)
            if z is not None:
                word ^= z
        return piv, word
    live = list(range(g))
    base = {}
    while True:
        for pair in combinations(live, 2):
            piv,_ = solve_tile(pair, base)
            if len(piv)-len(base) >= 3:
                base = piv
                for i in pair:
                    live.remove(i)
                break
        else:
            break
    assert live == list(range(2,g))
    allowed = {}
    for pair in combinations(live, 2):
        piv,z = solve_tile(pair, base)
        assert len(piv)-len(base) <= 1
        assert all(parity(z & row)==0 for row in rows)
        assert sum((z>>e)&1 for e in tiles[pair]) >= b*b-1
        allowed[pair] = z

    # A shared circuit with six product gates. On the kernel left operands
    # collapse to constants and the entire DAG becomes affine in the switches.
    def wire():
        return rng.getrandbits(len(edges)), rng.randrange(64), rng.randrange(2)
    right = [wire() for _ in rows]
    masks = [[wire() for _ in range(n)] for _ in range(5)]
    # Synthesize the left raw coefficients so that after earlier gate
    # restrictions the left operand is exactly row(z) XOR (j mod 2).
    # Represent affine functions as integers, with bit len(edges) constant.
    shift = len(edges)
    av = []
    left_wires = []
    for j,row in enumerate(rows):
        earlier = 0
        for v in av:
            earlier ^= v
        left_wires.append(earlier ^ row ^ ((j%2)<<shift))
        raw,mask,c = right[j]
        right_value = raw ^ (c<<shift)
        for i,v in enumerate(av):
            if (mask>>i)&1:
                right_value ^= v
        av.append(right_value if j%2 else 0)
    def solve(z):
        state = 0
        def affine(w):
            raw,prev,bit = w
            return parity(z & raw)^parity(state & prev)^bit
        for j,row in enumerate(rows):
            left = parity((z|(1<<shift)) & left_wires[j]) ^ parity(state)
            assert left == j%2
            state |= (left & affine(right[j]))<<j
        return [sum(affine(w)<<i for i,w in enumerate(mask)) for mask in masks]
    def group(j,k):
        return 2 + j*3 + k
    def sample(x):
        y = 0
        colors = [0]*b + [1]*b
        z = 0
        for j in range(m):
            if j:
                y = (y+x[j-1])%3
                for k,l in product(range(3),repeat=2):
                    if k != (l+x[j-1])%3:
                        z ^= allowed[group(j-1,k),group(j,l)]
            for k,l in combinations(range(3),2):
                z ^= allowed[group(j,k),group(j,l)]
            for k in range(3):
                colors.extend([(y+k)%3]*b)
        assert all(parity(z&row)==0 for row in rows)
        adj = [set() for _ in range(n)]
        for e,(u,v) in enumerate(edges):
            if (z>>e)&1:
                assert colors[u]!=colors[v]
                adj[u].add(v)
                adj[v].add(u)
        # Check every core group's equality via common adjacent neighbors.
        for i in live:
            u = i*b
            for v in range(u+1,u+b):
                common = adj[u]&adj[v]
                assert any(adj[w]&common for w in common)
        # Exhaust all permutations in each layer, fixing the first palette.
        from itertools import permutations
        perms = list(permutations(range(3)))
        paths = [(0,1,2)]
        for j in range(1,m):
            paths = [p+q for p in paths for q in perms
                     if all(p[-3+k]!=q[l] for k,l in product(range(3),repeat=2)
                     if any(group(j,l)*b<=v<(group(j,l)+1)*b
                            for v in adj[group(j-1,k)*b]))]
            assert len(paths)==1
        assert list(paths[0]) == colors[2*b::b]
        flags = solve(z)
        worst = 0
        for f in flags:
            vals = [sum((f>>i)&1 for i in range(2*b,n) if colors[i]==c)
                    for c in range(3)]
            bad = (f & ((1<<(2*b))-1)).bit_count()
            worst = max(worst, max(abs(3*v-sum(vals)) for v in vals)+2*bad)
        return (z,*flags),worst
    data = {x:sample(x) for x in product((0,1),repeat=m-1)}
    origin = data[(0,)*(m-1)][0]
    for x,(vv,_) in data.items():
        pred = list(origin)
        for i,bit in enumerate(x):
            if bit:
                delta = data[tuple(int(j==i) for j in range(m-1))][0]
                pred = [c^a^d for c,a,d in zip(pred,origin,delta)]
        assert tuple(pred)==vv
    return min(v for _,v in data.values())

if __name__=="__main__":
    scores = [trial(seed) for seed in range(12)]
    print("Checked 12 circuits, 96 graphs, 480 flag evaluations")
    print("Largest certified bound on normalized excess:",max(scores),"/",3*168)
    assert 5*max(scores)<3*168
    print("PASS at delta=1/5 for this finite test only")
