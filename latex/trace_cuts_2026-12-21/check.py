"""Deterministic finite checks for Local tape histories and signed evidence."""
from collections import Counter
from random import Random
from bisect import bisect_right
rng = Random(3527)
checks = Counter()
if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def move(h, state, tape):
    read = tape.get(h, 0)
    write = (state + 2*read + 1) % 3
    tape[h] = write
    return h + ((read+state) % 3)-1, (state*3+read+2) % 7


def experiment(length, width):
    a = {i: rng.randrange(3) for i in range(-8, 9)}
    x, s = 0, rng.randrange(7)
    states = [(x, s, a.copy())]
    for _ in range(length):
        x, s = move(x, s, a)
        states.append((x, s, a.copy()))
    times = list(range(0, length+1, width))
    heads = [u[0] for u in states]
    domain = set(heads) | set(range(-9, 10))
    edits = []
    future = [set(heads[u:length]) for u in times]
    for j in range(1, len(times)):
        l, r = times[j-1:j+1]
        assert future[j] <= future[j-1]
        x, s, left = states[l]
        right = states[r][2]
        partial = {c: left[c] for c in set(heads[l:r]) if left.get(c, 0)}
        for i in range(l, r):
            assert (x, s) == states[i][:2]
            assert partial.get(x, 0) == states[i][2].get(x, 0)
            x, s = move(x, s, partial)
            checks['replayed steps'] += 1
        assert (x, s) == states[r][:2]
        for c in domain:
            v = right.get(c, 0)
            old = left.get(c, 0)
            if old != v:
                edits.append((c, j, v))
            if c not in future[j-1]:
                assert old == v
                checks['carried cells'] += 1
            if c not in set(heads[l:r]):
                assert old == v
                if partial.get(c, 0) != v:
                    checks['naive replay counterexamples'] += 1
            else:
                assert partial.get(c, 0) == v
    edits.sort()
    for j, time in enumerate(times):
        for c in domain:
            i = bisect_right(edits, (c, j, 3))-1
            v = edits[i][2] if i >= 0 and edits[i][0] == c else states[0][2].get(c, 0)
            assert v == states[time][2].get(c, 0)
            checks['edit lookups'] += 1
            if c not in future[j]:
                assert v == states[-1][2].get(c, 0)
                checks['drop suffixes'] += 1
    for lo, hi in zip(times, times[1:]):
        for t in range(lo, hi):
            assert set(heads[t:hi]) <= set(heads[lo:length])
            checks['nested suffixes'] += 1


for b in (1, 2, 4, 8, 16):
    for _ in range(250):
        experiment(64, b)
assert checks['naive replay counterexamples'] > 0
print("Finite checks passed. Simultaneous interval compression remains open.")
for key in sorted(checks):
    print(key, checks[key])
