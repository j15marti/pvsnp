"""Finite extension of select69.py to XOR comparisons on a single shared table.

Uses a toy family with one free root per component and forbids more than
two changed endpoint bits per prior row. The table has no succinctness
promise. Run python3 forest69.py with select69.py in the same directory.
"""
from random import Random
from select69 import evaluate, make_instance, true_support


def solve_forest(V, edges, order):
    adj = [[] for _ in range(V)]
    for u, v, value in edges:
        adj[u].append((v, value))
        adj[v].append((u, value))
    ans = [0]*V
    seen = set()
    for root in range(V):
        if not adj[root] or root in seen:
            continue
        ans[root] = (root + order) % 2
        stack = [(root, -1)]
        seen.add(root)
        while stack:
            u, parent = stack.pop()
            for v, value in adj[u]:
                if v == parent:
                    continue
                assert v not in seen
                seen.add(v)
                ans[v] = ans[u] ^ value
                stack.append((v, u))
    assert len(seen) <= 2 * len(edges)
    assert all(ans[u] ^ ans[v] == value for u, v, value in edges)
    return ans


def quota(q, order):
    rng = Random(order)
    seeds, targets = make_instance()
    # Associate one independent cycle to each group of four selector
    # keys, using a cheap offset so the initial vertex table gives the
    # complement of targets on all edges. To make T* give targets on each
    # edge, use an even cycle, hence four selectors per block.
    n = len(seeds)
    V = 4*((len(targets)+3)//4)
    pairs = [(i, i+1 if i%4 < 3 else i-3) for i in range(len(targets))]
    equations, pinned, counts = [], [], [0]*n
    while True:
        tab = solve_forest(V, equations, order + len(equations))
        trial = [(1 ^ t) ^ tab[u] ^ tab[v] for t, (u, v) in zip(targets, pairs)]
        # A changed vertex changes at most two selector bits, and each
        # active position needs at least 104 distinct changes.
        assert 4*q*n < 104
        assert all(any(evaluate(t, trial) for t in c) for c in pinned)
        failed = [[c for c in seed if not any(evaluate(t, trial) for t in c)]
                  for seed in seeds]
        assert 5 * sum(not bad for bad in failed) < n
        eligible = [i for i, bad in enumerate(failed) if bad and counts[i] < q]
        if not eligible:
            break
        i = rng.choice(eligible)
        c = rng.choice(failed[i])
        key = rng.choice(sorted(true_support(c, targets)))
        u, v = pairs[key]
        assert tab[u] ^ tab[v] == 0
        assert (u % 2) ^ (v % 2) == 1
        equations.append((u, v, 1))
        counts[i] += 1
        pinned.append(c)
    assert counts == [q]*(n-1) + [0]
    return len(equations)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    total = sum(quota(q, seed) for q in (1, 2) for seed in range(8))
    print("XOR controls: 16 runs,", total, "independent forest edges. Finite only.")
