"""Finite binary controls for Support.tex. Run python3 check.py.

These are semantic checks on toy systems. No proof of asymptotic costs or
simulation of the proof-gated universal machine is attempted.
"""
from itertools import product
from collections import defaultdict
from math import isqrt
from random import Random

bits = (0, 1)
triples = tuple(product(bits, repeat=3))


def records(row, rule, horizon):
    history = [row]
    for _ in range(horizon):
        row = tuple(rule[4*row[p-1] + 2*row[p] + row[(p+1) % len(row)]]
                    for p in range(len(row)))
        history.append(row)
    return history


def intervals(masks, horizon):
    # -1 denotes an unselected column. Time zero starts every selected one.
    return [[None if m < 0 else (p, (m & ((1 << t)-1)).bit_count())
             for p, m in enumerate(masks)] for t in range(horizon+1)]


def system(rows, rule, init):
    # event = (date, head variable, tuple of premises)
    events = [(0, (v, init[p]), ()) for p, v in enumerate(rows[0]) if v is not None]
    for p in range(len(init)):
        prev = None
        for t, row in enumerate(rows[:-1]):
            target = rows[t+1][p]
            if target is None:
                continue
            old = row[p-1], row[p], row[(p+1) % len(init)]
            if prev == (old, target):
                continue
            prev = old, target
            for z, letter in zip(triples, rule):
                pre = tuple((v, bit) for v, bit in zip(old, z) if v is not None)
                events.append((t, (target, letter), pre))
    return events


def forward(events, initial=()):
    facts = set(initial)
    while True:
        new = {a for _, a, pre in events if facts.issuperset(pre)}
        if new <= facts:
            return facts
        facts.update(new)


def prune(events, facts, bad):
    reverse = [(0, bad, ())]
    for t, a, pre in events:
        if a not in facts:
            chosen = next(v for v in pre if v not in facts)
            reverse.append((t, chosen, (a,)))
    return reverse


def valid(rows, rule, init, facts):
    # Direct semantics. Do not use compressed rules.
    if (rows[-1][0], 1) in facts:
        return False
    for p, cell in enumerate(rows[0]):
        if cell is not None and (cell, init[p]) not in facts:
            return False
    for row, nxt in zip(rows, rows[1:]):
        allowed = [bits if c is None else tuple(x for x in bits if (c, x) in facts)
                   for c in row]
        for p, cell in enumerate(nxt):
            if cell is None:
                continue
            for x, y, z in product(allowed[p-1], allowed[p], allowed[(p+1) % len(row)]):
                if (cell, rule[4*x+2*y+z]) not in facts:
                    return False
    return True


def check_small():
    cases = successes = strict = candidates = tighter = 0
    for horizon, rules in [(1, range(256)), (2, (0, 30, 90, 204, 255))]:
        choices = range(-1, 1 << horizon)
        for code in rules:
            rule = tuple((code >> j) & 1 for j in range(8))
            for init in product(bits, repeat=3):
                history = records(init, rule, horizon)
                for masks in product(range(1 << horizon), choices, choices):
                    cases += 1
                    rows = intervals(masks, horizon)
                    atoms = {(v, x) for row in rows for v in row if v is not None for x in bits}
                    # Every valid labelling contains all authentic occurrences by induction.
                    needed = {(v, x) for row, tape in zip(rows, history)
                              for v, x in zip(row, tape) if v is not None}
                    optional = sorted(atoms-needed)
                    bad = rows[-1][0], 1
                    events = system(rows, rule, init)
                    least = forward(events)
                    assert needed <= least <= atoms
                    exists = False
                    for selected in product(bits, repeat=len(optional)):
                        cand = needed | {v for v, use in zip(optional, selected) if use}
                        candidates += 1
                        if valid(rows, rule, init, cand):
                            exists = True
                            assert least <= cand
                            losses = sum(any((v, x) in cand and (w, x) not in cand
                                             for v, w in zip(a, b) for x in bits)
                                         for a, b in zip(rows, rows[1:]))
                            assert losses <= len(atoms)//2 - sum(m >= 0 for m in masks)
                            depth = [0]*len(init)
                            for a, b in zip(rows, rows[1:]):
                                depth = [1+max(depth[p-1], depth[p], depth[(p+1)%len(init)])
                                         if any((v,x) in cand and (w,x) not in cand for x in bits)
                                         else depth[p] for p,(v,w) in enumerate(zip(a,b))]
                            assert depth[0] <= losses
                            tighter += int(depth[0] < losses)
                            assert all(tape[0] == 0 for tape in history[depth[0]:])
                    assert exists == (bad not in least)
                    if exists:
                        successes += 1
                        supported = atoms - forward(prune(events, least, bad))
                        assert least <= supported and valid(rows, rule, init, supported)
                        strict += int(least < supported)
    print('Schedules with rule and initial row:', cases)
    print('Candidate labels containing authentic occurrences:', candidates)
    print('Successful schedules:', successes)
    print('Valid labels with path count below global loss-time count:', tighter)
    print('Strict enlargements after backward pruning:', strict)


def partition(events, length):
    h = len(events)
    b = 1 << isqrt(h-1).bit_length()
    def strip(event, offset):
        _, head, pre = event
        cols = {((v[0]-offset) % length)//b for v, _ in (head, *pre)}
        return cols.pop() if len(cols) == 1 else -1
    offset = min(range(min(b, length)), key=lambda r: sum(strip(e, r) < 0 for e in events))
    by_strip = defaultdict(list)
    pieces = []
    cap = h//2
    for e in events:
        idx = strip(e, offset)
        if idx < 0:
            pieces.append([e])
        else:
            by_strip[idx].append(e)
    for stream in by_strip.values():
        stream.sort(key=lambda e: e[0])
        pieces.extend(stream[j:j+cap] for j in range(0, len(stream), cap))
    groups = [[]]
    for piece in pieces:
        if len(groups[-1]) + len(piece) > cap:
            groups.append([])
        groups[-1].extend(piece)
    assert sum(map(len, groups)) == h and max(map(len, groups)) <= cap
    return groups


class Module:
    def __init__(self, events, length):
        self.events = events
        self.scope = {v for _, a, pre in events for v in (a, *pre)}
        self.facts = set()
        self.started = False
        self.children = [] if len(events) <= 12 else [
            Module(part, length) for part in partition(events, length)]

    def saturate(self, incoming):
        self.started = True
        self.facts.update(incoming & self.scope)
        if not self.children:
            self.facts = forward(self.events, self.facts)
        else:
            while True:
                for child in self.children:
                    if not child.started or (self.facts & child.scope) - child.facts:
                        self.facts.update(child.saturate(self.facts))
                        break
                else:
                    break
        return self.facts


def check_recursive():
    rng = Random(22122026)
    runs = reverse_runs = 0
    for length in (8, 16, 32):
        for i in range(36):
            init = tuple(rng.choices(bits, k=length))
            rule = tuple(rng.choices(bits, k=8)) if i % 6 else (0,)*8
            masks = [rng.randrange(1 << 9)] + [rng.randrange(-64, 1 << 9)
                                                for _ in range(length-1)]
            rows = intervals(masks, 9)
            events = system(rows, rule, init)
            facts = forward(events)
            assert Module(events, length).saturate(set()) == facts
            runs += 1
            bad = (rows[-1][0], 1)
            if bad not in facts:
                rev = prune(events, facts, bad)
                assert Module(rev, length).saturate(set()) == forward(rev)
                reverse_runs += 1
    print('Recursive forward comparisons:', runs)
    print('Recursive backward comparisons:', reverse_runs)


def check_owners():
    count = 0
    for m in (1, 2, 3):
        for factors in product(tuple(product(bits, repeat=4)), repeat=m):
            count += 1
            actual = not all(all(f[:3]) for f in factors) or all(f[-1] for f in factors)
            blocked = any(not all(f[:3]) for f in factors)
            support = all(blocked or not all(f[:3]) or f[-1] for f in factors)
            assert actual == support
    print('Owner truth-table comparisons:', count)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O so assertions are enabled.')
    check_small()
    check_recursive()
    check_owners()
    print('All finite checks passed. No asymptotic bound is inferred.')
