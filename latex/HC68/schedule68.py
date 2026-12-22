"""Exhaust the finite schedule in HC68. Run python3 schedule68.py.

The integer costs and index ranges are a finite model. We enumerate each
raw P flag with every cost 0..t+1. All larger costs act like t+1. Bits
in the mask at position t-1 represent layers numbered t from one.
"""
from collections import Counter
from itertools import product


def check_schedule(max_layers=5):
    if not __debug__:
        raise SystemExit("Use Python without -O. This check requires assertions.")
    counts = Counter()
    for size in range(1, max_layers + 1):
        last = 1 << (size - 1)
        universe = 2 * last - 1
        rows = range(1, size + 1)
        # None means no P hit. A present but unaffordable P is irrelevant
        # even for soundness. A cost can first become affordable after t/2.
        p_cases = []
        for costs0 in product(*[[None, *range(t + 2)] for t in rows]):
            costs = (None,) + costs0
            accessible = sum(1 << (t-1) for t in rows
                             if costs[t] is not None and costs[t] <= t)
            enabled = sum(1 << (i-1) for i in rows
                          if any(costs[t] is not None and costs[t] <= i
                                 for t in range(i, min(size, 2*i) + 1)))
            p_cases.append((costs, accessible, enabled))

        for horizon in range(size):  # size-1 is already the full horizon
            for direct_r in range(1 << size):
                r_enabled = sum(1 << (i-1) for i in rows
                                if any(direct_r & (1 << (t-1))
                                       for t in range(i, min(size, i+horizon)+1)))
                for costs, accessible, enabled in p_cases:
                    counts["tested"] += 1
                    hits = r_enabled | enabled
                    truth = (hits >> 1) | (0 if hits & 1 else last)
                    if direct_r & ~truth or (truth & last and not direct_r & last):
                        continue
                    counts["compatible"] += 1
                    assert hits != 0
                    false_p = accessible & ~truth
                    if hits & 1:
                        # No later layer can supply the last hit. Its own
                        # false P must both exist and meet the local cost cap.
                        t = hits.bit_length()
                        assert not truth & (1 << (t-1))
                        assert not direct_r & (1 << (t-1))
                        assert costs[t] is not None and costs[t] <= t
                        assert false_p & (1 << (t-1))
                        counts["first_hit_error"] += 1
                    if false_p:
                        counts["false_accessible_p"] += 1
                        continue
                    counts["sound"] += 1
                    assert hits & 1 == 0
                    j = (hits & -hits).bit_length()
                    assert j >= 2
                    i = j-1
                    assert hits == (universe ^ ((1 << (j-1))-1))
                    assert truth == (universe ^ ((1 << (i-1))-1))
                    assert all(not direct_r & (1 << (t-1))
                               for t in range(i, min(size, i+horizon)+1))
                    assert all(costs[t] is None or costs[t] > i
                               for t in range(i, min(size, 2*i)+1))
                    if any(costs[t] is not None and i < costs[t] <= t
                           for t in range(i, min(size, 2*i)+1)):
                        counts["later_affordable"] += 1
    assert counts["compatible"] == counts["sound"] + counts["false_accessible_p"]
    if max_layers >= 3:
        assert 0 < counts["first_hit_error"] < counts["false_accessible_p"]
        assert 0 < counts["later_affordable"] < counts["sound"]
    return dict(sorted(counts.items()))


if __name__ == "__main__":
    print("Finite schedule check, J through 5:", check_schedule())
