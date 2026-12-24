"""Exhaustive small native GCR-7 checks for a shared prefix and guarded edits."""

from itertools import product
from one_pin_check import compile_rows
from internal_edit_check import apply_rows, parity


def compile_toggle(clauses, n):
    width, rows = compile_rows(clauses, n)
    gather_size = 1 + sum(4 * distance - 4 for distance in range(2, width))
    return width, rows[:-gather_size], rows[-gather_size:]


def check():
    # Lanes are p, z, validity, positive clause, negative clause, x.
    width, prefix, gather = compile_toggle(
        ((1,), (2,), (-3, 5), (-4, -5)), 5
    )
    # Rotate the target from lane 0 to z. The three controls become lanes 2–4.
    gate_width, zero_guard, _ = compile_toggle(
        ((-1,), (-2,), (-3,), (4, -4)), 5
    )
    assert gate_width == width
    zero_guard = [((target + 1) % width, gate) for target, gate in zero_guard]

    # Translations around the second guard flip a descriptor lane or a dummy.
    # The dummy can be a borrowed lane since every invocation restores it.
    dummy = 6
    state_count = 1 << width
    mask = (1 << state_count) - 1
    columns = [
        sum(((state >> lane) & 1) << state for state in range(state_count))
        for lane in range(width)
    ]
    pin_zero = mask ^ columns[0]
    accepted = []
    for descriptor in product((0, 1), repeat=3):
        switches = [
            (lane if bit else dummy, "N")
            for lane, bit in zip((2, 3, 4), descriptor)
        ]
        rows = prefix + zero_guard + switches + zero_guard + switches[::-1]
        rows += prefix[::-1] + gather
        result = parity(apply_rows(columns, mask, rows))
        valid, positive, negative = descriptor
        expected = 0
        if valid:
            expected = columns[2]
            expected &= columns[3] ^ (0 if positive else mask)
            expected &= columns[4] ^ (0 if negative else mask)
            if positive:
                expected &= columns[5]
            if negative:
                expected &= mask ^ columns[5]
        assert result == (columns[0] ^ expected)
        current = pin_zero & result
        assert all((prior & current) == 0 for prior in accepted)
        accepted.append(current)
    assert sum(bool(witnesses) for witnesses in accepted) == 3
    print(f"Checked 8 challenges on {state_count} complete register states.")


if __name__ == "__main__":
    check()
