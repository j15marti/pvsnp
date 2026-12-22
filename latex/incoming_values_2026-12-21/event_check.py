#!/usr/bin/env python3
"""Finite tests of positive read clauses, transition distribution and visit-only residuals."""
from itertools import product
from collections import Counter

stats = Counter()

def check_reads():
    # Every binary initialization, every length-four trace on three cells.
    # Positions need not satisfy a speed limit for this Boolean identity.
    cells = range(3)
    for init in product((0, 1), repeat=3):
        for heads in product(cells, repeat=4):
            for writes in product((0, 1), repeat=4):
                tape = list(init)
                for u, here in enumerate(heads):
                    for bit in (0, 1):
                        tests = []
                        for v in cells:
                            tests.append(here != v or init[v] == bit or v in heads[:u])
                            for s in range(u):
                                tests.append(here != v or heads[s] != v or
                                             writes[s] == bit or v in heads[s+1:u])
                        assert all(tests) == (tape[here] == bit)
                        stats['read rails'] += 1
                    tape[here] = writes[u]

def check_transitions():
    # All maps from one state bit and two read bits to one proposed output bit.
    tuples = list(product((0, 1), repeat=3))
    for table in product((0, 1), repeat=8):
        for u, (state, a, b) in enumerate(tuples):
            for bit in (0, 1):
                clauses = []
                for (q, x, y), result in zip(tuples, table):
                    if result == bit:
                        continue
                    # Two conjuncts per read mismatch. A false mismatch can fail
                    # at a different coordinate on the two read bits.
                    for cx, cy in product((True, a != x), (b != y, True)):
                        clauses.append(state != q or cx or cy)
                assert all(clauses) == (table[u] == bit)
                stats['state and write alternatives'] += 1
            # All binary displacement maps. The true source is at coordinate 1.
            for target in range(4):
                clauses = []
                for (q, x, y), move in zip(tuples, table):
                    for cx, cy in product((a != x, True), (True, b != y)):
                        clauses.append(state != q or cx or cy or target - move == 1)
                assert all(clauses) == (target == 1 + table[u])
                stats['head alternatives'] += 1

def check_residuals():
    # One cell, six children, each with no visit or a final bit of 0 or 1.
    for init in (0, 1):
        for actions in product((None, 0, 1), repeat=6):
            visits = [i for i,a in enumerate(actions) if a is not None]
            for prediction in product((0, 1), repeat=6):
                x = init
                last = 0
                records = {}
                changes = 0
                at = []
                for i, act in enumerate(actions):
                    at.append(x)
                    if act is not None:
                        residual = x ^ init ^ prediction[i]
                        if residual != last:
                            records[i] = residual
                            last = residual
                        changes += (x != act and i != visits[-1])
                        x = act
                if not any(prediction):
                    assert changes == len(records)
                    stats['zero-predictor identities'] += 1
                for i in range(6):
                    j = next((k for k in visits if k >= i), None)
                    if j is None:
                        assert x == at[i]
                        continue
                    r = records.get(max((k for k in records if k <= j), default=-1), 0)
                    assert init ^ prediction[j] ^ r == at[i]
                    stats['residual lookups'] += 1

if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without Python optimization.')
    check_reads()
    check_transitions()
    check_residuals()
    for key, count in stats.items():
        print(f'{count:10,d}  {key}')
    print('All tests passed. Finite identities only.')
