#!/usr/bin/env python3
"""Finite checks of hierarchical tape reconstruction for the same row model.

Run with Python 3.9 or later and no extra packages. A trace supplies one binary
write and one unit-speed move per step, except that the final move is immaterial.
The tape starts blank, and a scan reads the old bit before the step's write.
A challenge uses at most one extra cell. Loops over all extra positions test
alternative challenges, never a joint grant of those cells.

These tests check trajectory-level invariants, not circuit lengths, hierarchy
separations or polynomial-time deciders.
"""

from collections import Counter
from itertools import product
from random import Random


def require(test, *details):
    if not test:
        raise AssertionError(details)


class Block:
    def __init__(self, trace, lo, hi, arities):
        self.lo = lo
        self.hi = hi
        self.visits = set(trace.head[lo:hi])
        self.children = []
        self.suffix = []
        self.records = []
        if not arities:
            return
        count = arities[0]
        width, rem = divmod(hi - lo, count)
        require(width > 0 and rem == 0, "bad subdivision", lo, hi, arities)
        for j in range(count):
            left = lo + j * width
            self.children.append(Block(trace, left, left + width, arities[1:]))
        self.suffix = [set() for _ in range(count + 1)]
        for i in reversed(range(count)):
            self.suffix[i] = self.suffix[i + 1] | self.children[i].visits
        require(self.suffix[0] == self.visits, "suffix union")
        for i, child in enumerate(self.children):
            self.records.append({
                v: trace.bit(child.hi, v)
                for v in child.visits & self.suffix[i + 1]
                if trace.bit(child.lo, v) != trace.bit(child.hi, v)
            })


class Trace:
    def __init__(self, moves, writes):
        self.head = []
        self.rows = [{}]
        self.writes = writes
        p = 0
        for i, bit in enumerate(writes):
            self.head.append(p)
            self.rows.append({**self.rows[-1], p: bit})
            if i < len(moves):
                p += moves[i]
        self.universe = set(range(min(self.head) - 1, max(self.head) + 2))

    def bit(self, time, v):
        return self.rows[time].get(v, 0)


def terminal_value(trace, block, v, start_bit):
    """Last local provider, or the incoming cell when there is none."""
    for time in range(block.hi - 1, block.lo - 1, -1):
        if trace.head[time] == v:
            return trace.writes[time]
    return start_bit


def incoming_test(trace, root, count, extras, seed):
    """Test nonnested sets, independent false-selector and endpoint challenges."""
    admitted = {}
    false_marks = {}
    proved = {}

    def prepare(block):
        children = block.children
        if not children:
            return
        sets = []
        forbidden = []
        for i, child in enumerate(children):
            current = child.visits.copy()
            # Child zero needs no decoder. Its exact range is available here.
            if extras and i:
                current.update(
                    v for v in block.visits - child.visits
                    if (13 * v + 7 * i + 3 * block.lo + seed) % 5 < 2
                )
            require(child.visits <= current <= block.visits, "range clipping")
            require(i != 0 or current == child.visits, "first child")
            sets.append(current)
            count["extra membership records"] += len(current - child.visits)
            absent = trace.universe - current
            forbidden.append(absent)
            # Challenge each false selector at its actual time. The terminal
            # step's head equality must be false for the corresponding cell.
            for u in range(child.lo, child.hi):
                require(trace.head[u] not in absent, "false selector", u)
                count["absent-position false selectors"] += len(absent)
            prepare(child)
        for a, b in zip(sets[1:], sets[2:]):
            if a - b and b - a:
                count["incomparable adjacent decoder sets"] += 1
        admitted[block] = sets
        false_marks[block] = forbidden

    def endpoint(block, j, v, entering):
        # Prove X at boundary j using only an earlier admitted entrance,
        # one recursively justified endpoint, and inherited false selectors.
        children = block.children
        sets = admitted[block]
        boundary = children[j - 1].hi
        source = 0
        for i in range(j - 1, 0, -1):
            if v in sets[i]:
                source = i
                break
        if source == 0:
            supplied = entering
        else:
            # This is an earlier sibling obligation, not a guessed tape bit.
            supplied = proved[block, source, v]
        prev = children[source]
        require(supplied == trace.bit(prev.lo, v), "incoming source", v)
        value = carry(prev, v, supplied)
        count["endpoint challenges"] += 1
        if source + 1 < j:
            count["positive-length inherited gaps"] += 1
            if source == 0:
                count["gaps starting from parent entrance"] += 1
            if source > 0 and j < len(children) and v in sets[j]:
                count["declared cells returning after a gap"] += 1
        for omitted in range(source + 1, j):
            require(v in false_marks[block][omitted], "missing inherited mark")
            gap = children[omitted]
            for step in range(gap.lo, gap.hi):
                require(trace.head[step] != v, "gap scan", step, v)
                require(value == trace.bit(step + 1, v), "gap copy", step, v)
                count["inherited copy steps"] += 1
        require(value == trace.bit(boundary, v), "requested endpoint", boundary, v)
        return value

    def carry(block, v, entering):
        # One independent, individually hardwired endpoint request. The
        # target may lie outside this child's whole visited range.
        require(entering == trace.bit(block.lo, v), "carried entrance", v)
        if v not in block.visits:
            count["carried targets outside child range"] += 1
        if block.children:
            value = endpoint(block, len(block.children), v, entering)
        else:
            value = terminal_value(trace, block, v, entering)
        require(value == trace.bit(block.hi, v), "carried endpoint", v)
        return value

    def check(block, available):
        require(block.visits <= available.keys(), "missing incoming cells")
        for v in block.visits:
            require(available[v] == trace.bit(block.lo, v), "needed value", v)
            count["required child entrance values"] += 1
        if not block.children:
            # Recheck every actual read, including repeat visits.
            replay = available.copy()
            for u in range(block.lo, block.hi):
                p = trace.head[u]
                require(replay[p] == trace.bit(u, p), "terminal read", u)
                replay[p] = trace.writes[u]
                count["terminal reads"] += 1
            return
        # Increasing order ensures that all earlier entrance obligations
        # used by endpoint() are already proved. Descendant ordinary
        # obligations are also complete before that child is used.
        for i, child in enumerate(block.children):
            child_start = {}
            for v in admitted[block][i]:
                if i == 0:
                    child_start[v] = available[v]
                else:
                    got = endpoint(block, i, v, available[v])
                    proved[block, i, v] = got
                    child_start[v] = got
            check(child, child_start)
        # Any one cell in this node's scanned range may be requested at end.
        for v in block.visits:
            carry(block, v, available[v])

    prepare(root)
    check(root, {v: 0 for v in root.visits})


def live_test(trace, root, count):
    """Replay path-local changes. Siblings contribute only their own records."""
    def check(block, proxy):
        for v in block.visits:
            require(proxy.get(v, 0) == trace.bit(block.lo, v), "ancestor value", v)
            count["required ancestor-path values"] += 1
        if not block.children:
            tape = proxy.copy()
            for t in range(block.lo, block.hi):
                v = trace.head[t]
                require(tape.get(v, 0) == trace.bit(t, v), "leaf read", t)
                tape[v] = trace.writes[t]
                count["terminal reads"] += 1
            return

        # For each alternative carried challenge, its value after the last
        # local scan is one hardwired bit. It must agree with the last
        # provider's replay, or with the inherited value if never visited.
        last = {}
        for i, child in enumerate(block.children):
            for v in child.visits:
                last[v] = i
        values = proxy.copy()
        for j in range(len(block.children) + 1):
            when = block.lo if j == 0 else block.children[j - 1].hi
            for v in trace.universe:
                ordinary = values.get(v, 0)
                if v in block.suffix[j]:
                    require(ordinary == trace.bit(when, v), "live prefix", j, v)
                    count["future-scanned boundary values"] += 1
                else:
                    require(last.get(v, -1) < j, "drop index", j, v)
                    # An extra endpoint value is specific to this challenge.
                    hardwired = trace.bit(block.hi, v)
                    require(hardwired == trace.bit(when, v), "dropped cell", j, v)
                    count["single-cell suffix exceptions checked"] += 1
                    if ordinary != hardwired:
                        count["unpatched dead-cell disagreements"] += 1
            if j == len(block.children):
                break
            child = block.children[j]
            check(child, values)
            changes = block.records[j]
            for v in child.visits:
                old = values.get(v, 0)
                final = trace.bit(child.hi, v)
                require((v in changes) == (old != final and v in block.suffix[j + 1]),
                        "change criterion", j, v)
                if v in block.suffix[j + 1]:
                    count["live sibling exports"] += 1
                if v in changes:
                    count["stored live changes"] += 1
                    if changes[v] == 0:
                        count["stored erasures"] += 1
                elif old != final:
                    count["omitted final changes"] += 1
            # Deliberately exclude all internal records of child.
            values.update(changes)

    def verify_carry(block, v, incoming):
        # Independently follow one target through every child. The drop
        # value is validated recursively, never used as its own proof.
        require(incoming == trace.bit(block.lo, v), "carry source", block.lo, v)
        if not block.children:
            outcome = terminal_value(trace, block, v, incoming)
        else:
            outcome = incoming
            for j, child in enumerate(block.children):
                outcome = verify_carry(child, v, outcome)
                if v not in block.suffix[j + 1]:
                    require(outcome == trace.bit(block.hi, v), "hardwired carry", v)
                    count["independently justified carry values"] += 1
        require(outcome == trace.bit(block.hi, v), "carry result", block.hi, v)
        return outcome

    check(root, {})
    for v in trace.universe:
        verify_carry(root, v, 0)


def main():
    counts = [Counter(), Counter(), Counter()]
    totals = Counter()

    def run(trace, arities, serial):
        root = Block(trace, 0, len(trace.head), arities)
        incoming_test(trace, root, counts[0], False, serial)
        incoming_test(trace, root, counts[1], True, serial)
        live_test(trace, root, counts[2])
        totals["trace and tree pairs"] += 1

    for moves in product((-1, 0, 1), repeat=5):
        for writes in product((0, 1), repeat=6):
            tr = Trace(moves, writes)
            totals["exhaustive six-step traces"] += 1
            for arities in ((3,), (2, 3)):
                run(tr, arities, totals["exhaustive six-step traces"])
    rng = Random(20261221)
    for n, arities in ((24, (4, 3)), (36, (3, 3, 2)), (48, (4, 3, 2))):
        for k in range(256):
            tr = Trace([rng.choice((-1, 0, 1)) for _ in range(n - 1)],
                       [rng.randrange(2) for _ in range(n)])
            totals["additional seeded traces"] += 1
            run(tr, arities, k)
    require(totals["exhaustive six-step traces"] == 3**5 * 2**6, "exhaustive count")
    require(counts[1]["extra membership records"] > 0, "no additional sets")
    for mode in counts[:2]:
        for key in ("positive-length inherited gaps", "declared cells returning after a gap",
                    "gaps starting from parent entrance", "carried targets outside child range",
                    "incomparable adjacent decoder sets"):
            require(mode[key] > 0, "unexercised incoming case", key)
    for key in ("stored erasures", "unpatched dead-cell disagreements", "omitted final changes"):
        require(counts[2][key] > 0, "unexercised live case", key)
    print("Binary work-tape checks. The final move has no effect on the scanned trajectory.")
    print("Exhaustive shapes (3,) and (2,3) use 2-step and 1-step terminals.")
    print("Additional traces are seeded with 20261221 and use 2-step terminals.")
    for title, values in zip(("Coverage", "Exact next-child sets", "Next-child sets plus extras",
                              "Changes on the ancestor path"), (totals, *counts)):
        print("\n" + title)
        for name, number in sorted(values.items()):
            print(f"  {number:12,d}  {name}")
    print("\nAll trajectory checks passed. No asymptotic claim is tested.")


if __name__ == "__main__":
    main()
