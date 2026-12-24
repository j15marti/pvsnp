"""Finite checks for the GCR-7 single internal edit and period solver."""

from random import Random
from one_pin_check import compile_rows


def apply_rows(columns, mask, rows):
    state = list(columns)
    width = len(state)
    for target, kind in rows:
        first = state[(target + 1) % width]
        toggle = mask if kind == "N" else first
        if kind == "T":
            toggle &= state[(target + 2) % width]
        state[target] ^= toggle
    return state


def parity(columns):
    value = 0
    for column in columns:
        value ^= column
    return value


def cancelled_instances(clauses, n):
    selector = n + 1
    width, rows = compile_rows(clauses + ((selector,),), selector)
    # U3710 ends by adding every other lane to lane zero.
    gather_size = 1 + sum(4 * distance - 4 for distance in range(2, width))
    prefix, gather = rows[:-gather_size], rows[-gather_size:]
    base = prefix + prefix[::-1] + gather
    edited = prefix + [(selector, "N")] + prefix[::-1] + gather
    return width, prefix, base, edited


def evaluate(terms, point):
    return sum((monomial & point) == monomial for monomial in terms) % 2


def derivative(terms, direction):
    result = set()
    for monomial in terms:
        moved_bits = monomial & direction
        subset = moved_bits
        while subset:
            term = monomial ^ subset
            result.symmetric_difference_update([term])
            subset = (subset - 1) & moved_bits
    return result


def kernel_basis(terms, width):
    basis = [1 << i for i in range(width)]
    while True:
        derivatives = [derivative(terms, direction) for direction in basis]
        active = [monomial for poly in derivatives for monomial in poly]
        if not active:
            return basis
        monomial = max(active, key=int.bit_count)
        pivot = next(i for i, poly in enumerate(derivatives) if monomial in poly)
        basis = [
            direction ^ (basis[pivot] if monomial in poly else 0)
            for i, (direction, poly) in enumerate(zip(basis, derivatives))
            if i != pivot
        ]


def check_compiler():
    cases = [
        ((1, 2), (-1, 2)),
        ((1,), (-1,)),
        ((1, -1),),
        ((-1, 2), (1, -2)),
    ]
    total = 0
    for clauses in cases:
        width, prefix, base, edited = cancelled_instances(clauses, 2)
        state_count = 1 << width
        mask = (1 << state_count) - 1
        columns = [
            sum(((state >> lane) & 1) << state for state in range(state_count))
            for lane in range(width)
        ]
        value = mask
        for clause in clauses:
            clause_column = 0
            for literal in clause:
                clause_column |= columns[abs(literal)] ^ (mask if literal < 0 else 0)
            value &= clause_column
        transformed = apply_rows(columns, mask, prefix)
        assert transformed[1:] == columns[1:]
        assert transformed[0] == columns[0] ^ (value & columns[3])
        assert parity(apply_rows(columns, mask, base)) == columns[0]
        assert parity(apply_rows(columns, mask, edited)) == columns[0] ^ value
        total += state_count
    return total


def check_periods():
    rng = Random(3715)
    total = 0
    for width in range(1, 7):
        candidates = [s for s in range(1 << width) if s.bit_count() <= 3]
        cases = [{s for s in candidates if rng.randrange(2)} for _ in range(30)]
        cases += [set(), {0}, {1}, {3} if width >= 2 else {1}]
        for terms in cases:
            span = {0}
            for direction in kernel_basis(terms, width):
                span |= {v ^ direction for v in span}
            truth = [evaluate(terms, point) for point in range(1 << width)]
            expected = {
                mask for mask in range(1 << width)
                if all(value == truth[point ^ mask] for point, value in enumerate(truth))
            }
            assert span == expected
            total += 1
    return total


if __name__ == "__main__":
    print(f"Checked {check_compiler()} circuit states and {check_periods()} period spaces.")
