"""Check fixed orbit representatives independently by recursive join/union."""
from itertools import product, combinations

def clique(bits):
    # The two children have equal clique number.
    size = 1
    for joined in bits:
        if joined:
            size += size
    return size

for e in range(10):
    fixed = 0
    for a in product((0, 1), repeat=e+1):
        for b in product((0, 1), repeat=e):
            x, y = clique(a), clique(b)
            fixed += int(max(x,y) >= 2**(e+1)) + int(x+y >= 2**(e+1))
    assert fixed == 2**(e+1)+e+1
    print(e, fixed)

# All labelled graphs at the two smallest exponents.
for v in (3,6):
    edges = list(combinations(range(v),2))
    masks = [sum(1<<edges.index(edge) for edge in combinations(S,2))
             for S in combinations(range(v),2*v//3)]
    total = sum(any(g & m == m for m in masks) for g in range(1<<len(edges)))
    assert total%2 == int(v==3)
    print('labelled', v, total)
