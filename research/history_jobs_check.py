"""Finite controls for the private-proof schedule and one-sided path.
Run with python3 -I history_jobs_check.py, without -O.
"""
from itertools import product


def check_intervals():
    tested = 0
    for m in range(1, 13):
        for b in product((0, 1), repeat=m + 1):
            level = [(i, i+1) for i in range(m)]
            depth = 0
            while len(level) > 1:
                nxt = []
                for k in range(0, len(level)-1, 2):
                    i, mid = level[k]
                    mid2, end = level[k+1]
                    assert mid == mid2
                    if b[end] and not b[i]:
                        assert (b[mid] and not b[i]) or (b[end] and not b[mid])
                    nxt.append((i, end))
                if len(level) % 2:
                    nxt.append(level[-1])
                level = nxt
                depth += 1
            assert depth == (m-1).bit_length()
            assert level == [(0, m)]
            bad = [i for i in range(m) if b[i+1] and not b[i]]
            if not b[0] and b[-1]:
                assert bad
            tested += 1
        for missing in range(m):
            b = [int(i > missing) for i in range(m + 1)]
            assert not b[0] and b[-1]
            assert [i for i in range(m) if b[i+1] and not b[i]] == [missing]
    return tested


def check_jobs():
    # True candidate rows have a syntactic witness to a lower rank.
    # Each two-rank job has one or both accepted candidates. No references
    # to same-window jobs. All accepted candidates are retained.
    count = 0
    for accepted in product((1, 2, 3), repeat=5):
        rows = {}
        for job, mask in enumerate(accepted):
            start = (0, 0, 2, 2, 4)[job]
            for p in range(2):
                if not (mask >> p) & 1:
                    continue
                rows[job, p, 1] = start+1
                rows[job, p, 2] = start+2
                for parent in ((), (), (0, 1), (0, 1), (2, 3))[job]:
                    choices = [q for q in range(2) if (parent, q, 2) in rows]
                    assert choices and all(rows[parent,q,2] < rows[job,p,1] for q in choices)
                assert rows[job,p,1] < rows[job,p,2]
        assert any((4, p, 2) in rows for p in range(2))
        count += 1
    return count


def affine_games():
    # Exact minimax over oriented answers. A mask represents a set of histories.
    from functools import lru_cache
    from itertools import combinations_with_replacement
    count = 0
    for m in range(1, 7):
        universe = range(1 << (m-1))
        full = (1 << len(universe)) - 1
        bit = [0] + [sum(1 << x for x in universe if x >> i & 1)
                     for i in range(m-1)] + [full]
        goals = [v & ~u for u, v in zip(bit, bit[1:])]
        cuts = [sum(1 << x for x in universe if (x & a).bit_count() % 2)
                for a in universe]
        batches = {}
        for q in range(3):
            batches[q] = set()
            for qs in combinations_with_replacement(cuts, q):
                parts = [full]
                for row in qs:
                    parts = [p & b for p in parts for b in (row, full ^ row) if p & b]
                batches[q].add(tuple(sorted(parts)))

        @lru_cache(None)
        def wins(mask, rounds):
            if any(mask & ~g == 0 for g in goals):
                return True
            return bool(rounds) and any(
                all(wins(mask & p, rounds[1:]) for p in ps if mask & p)
                for ps in batches[rounds[0]])

        for rounds in product(range(3), repeat=3):
            cap = 1
            for q in rounds:
                cap *= q+1
            assert wins(full, rounds) == (cap >= m)
            count += 1
    return count


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("Answer strings:", check_intervals())
    print("Candidate availability patterns:", check_jobs())
    print("Oriented affine games:", affine_games())
