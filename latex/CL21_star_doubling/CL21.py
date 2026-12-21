"""Exhaustively compare the fixed-host projection and clique on small inputs."""
from itertools import combinations, permutations, product
from math import comb

for n, q in [(4, 3), (5, 3), (5, 4)]:
    edges = list(combinations(range(n), 2))
    positions = list(combinations(range(q), 2))
    count = 0
    for bits in product([0, 1], repeat=len(edges)):
        graph = {edge for edge, b in zip(edges, bits) if b}
        expected = any(set(combinations(S, 2)) <= graph for S in combinations(range(n), q))
        # The active neighbors of z in each part, as partial assignments.
        parts = [[frozenset(zip(pair, uv)) for uv in permutations(range(n), 2)
                  if tuple(sorted(uv)) in graph] for pair in positions]

        def compatible(a, b):
            union = a | b
            return len({i for i, u in union}) == len(union) == len({u for i, u in union})

        def search(chosen):
            if len(chosen) == len(parts):
                return True
            return any(search(chosen + [a]) for a in parts[len(chosen)]
                       if all(compatible(a, b) for b in chosen))

        assert search([]) == expected
        count += 1
    print(n, q, count)
for m in range(3, 101):
    for k in range(3, m+1):
        assert comb(2*m-1, k-1) >= 2**(k-1) * comb(m-1, k-1)

