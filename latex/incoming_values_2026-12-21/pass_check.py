#!/usr/bin/env python3
"""Check origins for omitted first-covered tape values.

Run with Python 3.9+ from any directory, alongside check.py. No packages needed.
Each sibling group has an exact child-zero range. Later coverage includes
every scanned cell and may include extra cells in the parent's scanned range.
A first covered occurrence may pass an ancestor's value without declaring a
new X. A later covered occurrence declares its own value. Tests independently
audit every ordinary entrance and each alternative single-cell end challenge.
"""

import sys
sys.dont_write_bytecode = True

from collections import Counter
from itertools import product
from random import Random

from check import Block, Trace, require


def span(lo, hi):
    """Bit mask of half-open step interval [lo,hi)."""
    require(lo <= hi, "backward interval", lo, hi)
    return (1 << hi) - (1 << lo)


def audit(trace, tree, policy, seed, counts):
    # Receipt (source time, certified bit, number of positive-index passes).
    # Neither a missing symbol nor an extra cell is a new source of evidence.
    flags = {}
    certificates = {}
    proved = {}
    by_position = {v: 0 for v in trace.universe}
    for t, p in enumerate(trace.head):
        by_position[p] |= 1 << t

    def copy(origin, t, v, allowed, kind):
        src, bit, depth = origin
        needed = span(src, t)
        require(needed & ~allowed == 0, "unjustified gap", kind, src, t, v)
        require(needed & by_position[v] == 0, "actual scan in copy", kind, v)
        require(trace.bit(src, v) == bit == trace.bit(t, v), "copy value", kind, v)
        if src < t:
            counts["nonempty certified copies"] += 1
        if depth >= 2 and src < t:
            counts["copies after nested positive-index passes"] += 1
        return bit

    def source(block, i, v, origin):
        """Compute the origin, even for a carried exception outside child zero."""
        child = block.children[i]
        f = flags[block][v][i]
        if i == 0:
            if f == "-":
                counts["child-zero exceptions outside its scanned range"] += 1
            ans = origin
        elif f == "X":
            ans = (child.lo, proved[block, i, v], 0)
        else:
            require(f == "P" and all(x == "-" for x in flags[block][v][:i]),
                    "non-first pass", i, v)
            ans = (origin[0], origin[1], origin[2] + 1)
        copy(ans, child.lo, v, certificates[block][v], "downward origin")
        return ans

    def terminal(block, v, origin):
        """Follow the earliest local read and the latest write independently."""
        earlier = certificates[block][v]
        here = span(block.lo, block.hi)
        visits = by_position[v] & here
        false_local = here & ~visits
        if visits:
            first = (visits & -visits).bit_length() - 1
            last = visits.bit_length() - 1
            require(trace.head[first] == v == trace.head[last], "visit index")
            copy(origin, first, v, earlier | false_local, "first scan")
            counts["earliest local read checks"] += 1
            counts["latest local provider checks"] += 1
            if first < last:
                counts["distinct first and last local scans"] += 1
            prefix = (last + 1, trace.writes[last], 0)
        else:
            prefix = origin
            counts["terminal exceptions without a scan"] += 1
        return copy(prefix, block.hi, v, earlier | false_local, "terminal tail")

    def endpoint(block, j, v, origin):
        """Prove the boundary after j children, with one chosen carried cell."""
        children = block.children
        label = flags[block][v]
        stop = children[j - 1].hi
        prior = [i for i in range(j) if label[i] != "-"]
        if prior:
            i = prior[-1]
            counts["latest covered provider descents"] += 1
            if i > 0 and label[i] == "P":
                require(i == prior[0], "pass is not earliest", i, v)
                counts["latest provider is a pass without X"] += 1
        else:
            # With no provider, verify the direct copy and also exercise the
            # alternate proof descending into child zero with one exception.
            copy(origin, stop, v, certificates[block][v], "no prior coverage")
            counts["direct copies with no covered provider"] += 1
            i = 0
        entry = source(block, i, v, origin)
        child = children[i]
        if v not in child.visits:
            counts["descents with extra carried cell"] += 1
        require(all(x == "-" for x in label[i+1:j]), "latest provider gap")
        if child.children:
            value = endpoint(child, len(child.children), v, entry)
        else:
            value = terminal(child, v, entry)
        require(value == trace.bit(child.hi, v), "recursive endpoint", v)
        if i + 1 < j:
            counts["trailing omitted sibling gaps"] += 1
        counts["endpoints verified recursively"] += 1
        return copy((child.hi, value, 0), stop, v, certificates[block][v], "tail")

    def walk(block, entries, inherited):
        for v in block.visits:
            require(v in entries, "absent required entrance", v)
            copy(entries[v], block.lo, v, inherited[v], "incoming scan")
            counts["required entrance values"] += 1
        if not block.children:
            certificates[block] = inherited
            for v in block.visits:
                terminal(block, v, entries[v])
            return
        children = block.children
        covers = []
        for i, child in enumerate(children):
            chosen = child.visits.copy()
            if i and policy != "exact":
                chosen.update(v for v in block.visits - child.visits
                              if (seed + 3 * v + 7 * block.lo + 2 * i) % 5 < 2)
            require(child.visits <= chosen <= block.visits, "coverage")
            require(i or chosen == child.visits, "child zero must be exact")
            counts["extra coverage declarations"] += len(chosen - child.visits)
            covers.append(chosen)
        flags[block] = {}
        certificates[block] = inherited.copy()
        for v in trace.universe:
            current = []
            seen = False
            for i, child in enumerate(children):
                if v not in covers[i]:
                    current.append("-")
                    negative = span(child.lo, child.hi)
                    require(negative & by_position[v] == 0, "false selector", v)
                    certificates[block][v] |= negative
                elif i == 0:
                    current.append("I")  # inherited, never a new declaration
                    seen = True
                elif not seen and (policy != "mixed" or (i + seed + v) % 2):
                    current.append("P")
                    counts["first covered entries passed without X"] += 1
                    seen = True
                else:
                    current.append("X")
                    if not seen:
                        counts["optional first covered entries with X"] += 1
                    counts["explicit X declarations"] += 1
                    seen = True
            flags[block][v] = current
        for i, child in enumerate(children):
            available = {}
            for v in covers[i]:
                if flags[block][v][i] == "X":
                    # Earlier sibling obligations have already been proved.
                    proved[block, i, v] = endpoint(block, i, v, entries[v])
                available[v] = source(block, i, v, entries[v])
                if available[v][2] >= 2:
                    counts["nested pass origins"] += 1
            walk(child, available, certificates[block])
        for v in block.visits:
            # Each iteration is a separate challenge, with one endpoint bit.
            got = endpoint(block, len(children), v, entries[v])
            require(got == trace.bit(block.hi, v), "requested endpoint", v)
            counts["independent end challenges"] += 1

    walk(tree, {v: (0, 0, 0) for v in tree.visits}, {v: 0 for v in trace.universe})


def main():
    cases = {"exact": Counter(), "extras": Counter(), "mixed": Counter()}
    pairs = 0

    def run(tr, arities):
        nonlocal pairs
        tree = Block(tr, 0, len(tr.head), arities)
        for mode, counts in cases.items():
            audit(tr, tree, mode, pairs, counts)
        pairs += 1

    for moves in product((-1, 0, 1), repeat=5):
        for bits in product((0, 1), repeat=6):
            tr = Trace(moves, bits)
            run(tr, (3,))
            run(tr, (2, 3))
    require(pairs == 2 * 3**5 * 2**6, "exhaustive pair count")
    rng = Random(20261222)
    for n, shape in ((24, (4, 3)), (36, (3, 3, 2)), (48, (4, 3, 2))):
        for _ in range(256):
            run(Trace([rng.choice((-1, 0, 1)) for _ in range(n - 1)],
                      [rng.randrange(2) for _ in range(n)]), shape)
    print("All six-step binary trajectories, ignoring the immaterial final move.")
    print("15,552 traces with shapes (3,) and (2,3), plus 768 seeded cases.")
    print(f"{pairs:,} trace/tree pairs per policy. Random seed 20261222.")
    print("Exact and extras omit X at every first covered positive-index entrance.")
    print("Mixed also tests explicitly supplying some first occurrences.")
    for mode, counts in cases.items():
        require(counts["nested pass origins"] > 0, "nested case", mode)
        require(counts["latest provider is a pass without X"] > 0, "pass as provider")
        require(counts["distinct first and last local scans"] > 0, "repeat scans")
        if mode == "mixed":
            require(counts["child-zero exceptions outside its scanned range"] > 0,
                    "missing fallback")
            require(counts["optional first covered entries with X"] > 0,
                    "missing mixed explicit entrances")
        print("\n" + mode)
        for name, number in sorted(counts.items()):
            print(f"  {number:12,d}  {name}")
    print("\nAll origin, read, endpoint and gap checks passed. Finite checks only.")


if __name__ == "__main__":
    main()
