#!/usr/bin/env python3
"""Exact checks for the reply-trie reduction and stopping expansion.

Each round reveals a fair public bit, then the prover sends one bit.  A row
is a bit mask of accepting replies for one public tape. Costs are rejection
probabilities. We enumerate true conditional expectations and check the
independent-child rejecting-tree bound without sampling.
Run with Python 3.10 or later.  No external packages are required.
"""

from fractions import Fraction
from functools import cache
from itertools import product

DEPTH = 6  # Number of truncations checked at each stopping problem.


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def direct_count(rows, replies, rounds):
    """Independent game recursion. Return the optimal number of winning tapes."""
    if not rounds:
        return (rows[0] >> replies[0]) & 1
    width = 1 << (rounds - 1)
    # Rows for a known public prefix are consecutive. The action is chosen
    # after seeing that prefix, before seeing any later public bits.
    choices = [tuple(y for y in replies if bool(y & width) == bit)
               for bit in (False, True)]
    return sum(
        max(direct_count(rows[s:s + width], group, rounds - 1)
            for group in choices if group)
        for s in range(0, len(rows), width)
    )


def rejecting_tree(rows, replies, rounds):
    """Chance is shared up to a decision. Children then use independent tapes."""
    if not rounds:
        return Fraction(1 - ((rows[0] >> replies[0]) & 1))
    width = 1 << (rounds - 1)
    groups = [tuple(y for y in replies if bool(y & width) == bit)
              for bit in (False, True)]
    total = Fraction(0)
    for start in range(0, len(rows), width):
        rejection = Fraction(1)
        for group in groups:
            if group:
                rejection *= rejecting_tree(rows[start:start + width], group,
                                            rounds - 1)
        total += rejection
    return total / (len(rows) // width)


def average(values):
    return sum(values, Fraction(0)) / len(values)


def conditional(values, width):
    """Average over all continuations of each observed public prefix."""
    result = []
    for s in range(0, len(values), width):
        result.extend([average(values[s:s + width])] * width)
    return tuple(result)


@cache
def stopping(stages):
    """Compare backward induction with lower sums and explicit stopping rules."""
    # Each pair is (number of still possible tapes, losses on all tapes).
    future = stages[-1][1]
    for width, losses in reversed(stages[:-1]):
        future = tuple(map(min, losses, conditional(future, width)))
    optimum = average(future)
    residual = [losses for _, losses in stages]
    lower = Fraction(0)
    gaps = []
    for k in range(1, DEPTH + 1):
        path_min = tuple(map(min, zip(*residual)))
        lower += average(path_min)
        for i, (width, _) in enumerate(stages):
            charge = conditional(path_min, width)
            updated = tuple(a - b for a, b in zip(residual[i], charge))
            check(min(updated) >= 0, "Negative residual")
            residual[i] = updated

        # The first stage crossing this threshold must exist on every tape.
        bound = Fraction(1, k + 1)
        rule_costs = []
        for tape in range(len(path_min)):
            for i, (_, losses) in enumerate(stages):
                if residual[i][tape] <= bound:
                    rule_costs.append(losses[tape])
                    break
            else:
                raise AssertionError("Threshold rule failed to stop")
        check(lower <= optimum <= average(rule_costs) <= lower + bound,
              "Stopping bounds failed")
        gaps.append(optimum - lower)
    return 1 - optimum, tuple(gaps)


def chain_value(rows, replies, rounds):
    """Follow the largest child and solve each possible exit recursively."""
    stages = []
    for bit in reversed(range(rounds)):
        width = 1 << bit
        left = tuple(y for y in replies if not y & width)
        right = tuple(y for y in replies if y & width)
        replies, light = (left, right) if len(left) >= len(right) else (right, left)
        if not light:
            continue
        losses = []
        for s in range(0, len(rows), width):
            child_value, _ = chain_value(rows[s:s + width], light, bit)
            losses.extend([1 - child_value] * width)
        stages.append((width, tuple(losses)))
    check(len(replies) == 1, "The heavy path did not end at a leaf")
    terminal = tuple(1 - ((row >> replies[0]) & 1) for row in rows)
    stages.append((1, terminal))
    return stopping(tuple(stages))


def two_round_games():
    max_gap = [Fraction(0)] * DEPTH
    count = 0
    for mask in range(1, 16):
        replies = tuple(y for y in range(4) if mask & (1 << y))
        # The first public bit is known before any action. Every conditional
        # expectation in the expansion thus stays within one two-row block.
        # Solve the 256 blocks once, then pair all possible first-bit cases.
        blocks = []
        for rows in product(range(16), repeat=2):
            direct = direct_count(rows, replies, 2)
            value, gaps = chain_value(rows, replies, 2)
            check(2 * value == direct, "Conditional game value mismatch")
            for i, gap in enumerate(gaps):
                max_gap[i] = max(max_gap[i], gap)
            reject = rejecting_tree(rows, replies, 2)
            check((1 - value) ** len(replies) <= reject <= 1 - value,
                  "Conditional rejecting tree bound failed")
            check((4 * reject).denominator == 1, "Unexpected denominator")
            blocks.append((rows, int(2 * value), int(4 * reject)))

        # Independently evaluate each full table by testing both first actions.
        # At the final round a tape is won iff some allowed suffix accepts.
        def wins(a, b):
            return max(bool(a & group) + bool(b & group)
                       for group in (mask & 3, mask & 12))

        for (rows0, num0, r0), (rows1, num1, r1) in product(blocks, repeat=2):
            check(wins(*rows0) + wins(*rows1) == num0 + num1,
                  "Four-tape numerator mismatch")
            # Rejection is (r0+r1)/8 and the optimal loss is loss/4.
            loss = 4 - num0 - num1
            check(8 * loss ** len(replies) <= (r0 + r1) * 4 ** len(replies)
                  and r0 + r1 <= 2 * loss, "Rejecting tree bound failed")
            count += 1
    check(count == 65536 * 15, "Incomplete game enumeration")
    print(f"Two rounds: {count:,} payoff-table and reply-list pairs")
    print("Rejecting-tree bounds passed for all pairs.")
    print("Largest truncation gaps:", ", ".join(map(str, max_gap)))


def unbalanced_game():
    # A depth-five comb. The first reply must predict the second public bit.
    # A prover that could see future randomness would win all 32 tapes.
    rounds = 5
    replies = (0, 1, 2, 4, 8, 16)
    rows = tuple(sum(1 << y for y in replies if (y >> 4) == ((x >> 3) & 1))
                 for x in range(32))
    wins = direct_count(rows, replies, rounds)
    value, gaps = chain_value(rows, replies, rounds)
    check(wins == 16 and value == Fraction(1, 2), "Prediction value mismatch")
    reject = rejecting_tree(rows, replies, rounds)
    check((1 - value) ** len(replies) <= reject <= 1 - value,
          "Unbalanced rejecting tree bound failed")
    check(gaps == tuple(Fraction(1, 2 ** (k + 1)) for k in range(1, DEPTH + 1)),
          "Expected a positive geometric truncation gap")
    # Delete the unique successful reply on one tape. The other first action
    # still wins 16 tapes, so remove all its successes on a second tape too.
    changed = list(rows)
    changed[8] = changed[0] = 0
    wins = direct_count(changed, replies, rounds)
    value, _ = chain_value(changed, replies, rounds)
    check(wins == 15 and 32 * value == 15, "One-tape deficit mismatch")
    print("Five-round comb: 16/32, then 15/32. Gaps:", ", ".join(map(str, gaps)))


if __name__ == "__main__":
    two_round_games()
    unbalanced_game()
