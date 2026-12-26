"""Small exhaustive regressions for dense_cut.md. Python 3, no dependencies."""

from collections import defaultdict, deque
from itertools import combinations, product


def check_layout(s):
    sites = []
    labels = defaultdict(list)
    graph = defaultdict(set)

    def add(table):
        sites.append((table, []))
        return len(sites) - 1

    def port(destination, bit, source=None):
        labels[bit].append(destination)
        sites[destination][1].append((bit, source))
        if source is not None:
            graph[destination].add(source)
            graph[source].add(destination)

    def wire(u, v):
        fresh = list(range(len(labels), len(labels) + s))
        for i, bit in enumerate(fresh * 2):
            target = v if i == 2 * s - 1 else add("copy")
            port(target, bit, u)
            u = target

    x, spare, y, twin, out, b, d = map(add, ["copy"] * 4 + ["gate", "test", "copy"])
    port(x, 0)
    port(spare, 0)
    for left, right in [(y, twin), (twin, y), (x, out), (y, out),
                        (b, d), (out, b), (d, b)]:
        wire(left, right)
    for u, v in labels.values():
        seen = {u}
        queue = deque([(u, 0)])
        while queue:
            j, dist = queue.popleft()
            assert j != v or dist >= s
            for nxt in graph[j] - seen:
                queue.append((nxt, dist + 1))
                seen.add(nxt)
    assert all(1 <= len(ps) <= 2 for _, ps in sites)

    def evaluate(j, state, setting, truth):
        table, inputs = sites[j]
        values = [setting[t] ^ (0 if src is None else state[src]) for t, src in inputs]
        if table == "copy":
            return values[0]
        a, c = values
        if table == "test":
            return (1 - a) * (1 - c)
        return (truth >> (2 * a + c)) & 1

    pending = set(range(len(sites))) - {y, b}
    order = []
    while pending:
        ready = [j for j in pending if all(src not in pending for _, src in sites[j][1])]
        assert ready
        pending.difference_update(ready)
        order.extend(ready)
    # All offsets at distance one. For longer paths, test each offset separately.
    masks = range(1 << len(labels)) if s == 1 else [0, (1 << len(labels)) - 1] + [
        1 << i for i in range(len(labels))]
    cases = 0
    for mask in masks:
        setting = [(mask >> i) & 1 for i in range(len(labels))]
        for truth in range(16):
            found = []
            for choice, clamp in product(range(2), repeat=2):
                state = {y: choice, b: clamp}
                for j in order:
                    state[j] = evaluate(j, state, setting, truth)
                if all(state[j] == evaluate(j, state, setting, truth) for j in state):
                    found.append((choice, clamp))
            assert found == [(i, 0) for i in range(2)
                             if (truth >> (2 * setting[0] + i)) & 1]
            cases += 1
    return cases


def check_counts():
    # All 4-bit predicates with at most three holes. Worst legal estimate errors.
    n = 4
    count = 0
    for size in range(4):
        for fail in combinations(range(1 << n), size):
            def visit(lo, width):
                if width == 1:
                    assert lo not in fail
                    return
                half = width // 2
                starts = [lo, lo + half]
                good = [sum(i not in fail for i in range(j, j + half)) for j in starts]
                for j, g in zip(starts, good):
                    if (max(good) - g) * (8 * n) <= 2 * half:
                        visit(j, half)
            visit(0, 1 << n)
            count += 1
    return count


def check_oracle():
    # All ordered lists of four singleton queries on eight points.
    total = 0
    for queries in product(range(8), repeat=4):
        blocked = set(queries)
        target = set(sorted(set(range(8)) - blocked)[:4])
        assert len(target) == 4 and not target.intersection(queries)
        total += 1
    return total


if __name__ == "__main__":
    print("Networks and settings", [check_layout(s) for s in (1, 2, 5)])
    print("Dense predicates", check_counts())
    print("Oracle cases", check_oracle())
