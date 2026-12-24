"""Check the GCR-7 quadratic affine-cover examples."""
from itertools import product


def parity_gather(width):
    sweep = [(lane, "C") for lane in range(width - 2, 0, -1)]
    return sweep + [(0, "C")] + sweep[::-1]


def simulate(state, rows):
    state = list(state)
    width = len(state)
    for target, gate_type in rows:
        control = state[(target + 1) % width]
        if gate_type == "T":
            control &= state[(target + 2) % width]
        state[target] ^= control
    return state


def quadratic(state, pairs):
    return sum(state[a] & state[b] for a, b in pairs) % 2


def test_native_yes(k):
    width = 3 * k + 1
    width += 1 - width % 2
    targets = list(range(1, 3 * k, 3))
    pairs = [(target + 1, target + 2) for target in targets]
    rows = parity_gather(width) + [(target, "T") for target in targets]
    for state in product(range(2), repeat=width):
        assert sum(simulate(state, rows)) % 2 == state[0] ^ quadratic(state, pairs)
    return 2 ** width


def test_native_no():
    prefix = [(0, "T")]
    suffix = prefix[::-1] + parity_gather(3)
    for state in product(range(2), repeat=3):
        p, x, y = state
        assert (simulate(state, prefix)[0] == x * y) == (p == 0)
        assert (sum(simulate(state, suffix)) % 2 == 1) == (p == 1 ^ (x * y))
        assert sum(simulate(state, prefix + suffix)) % 2 == p


def test_flat_dimensions(k):
    vector_count = 1 << (2 * k)
    low_mask = (1 << k) - 1
    values = [(v & low_mask & (v >> k)).bit_count() % 2 for v in range(vector_count)]
    spaces = {frozenset({0})}
    maximum_one = maximum_constant = 0
    while spaces:
        next_spaces = set()
        for subspace in spaces:
            size = len(subspace)
            for v in range(vector_count):
                translate = {v ^ u for u in subspace}
                color = {values[u] for u in translate}
                if len(color) == 1:
                    maximum_constant = max(maximum_constant, size)
                    if color == {1}:
                        maximum_one = max(maximum_one, size)
                if size < 1 << k and v not in subspace:
                    next_spaces.add(subspace | translate)
        spaces = next_spaces
    assert maximum_constant == 1 << k
    assert maximum_one == 1 << (k - 1)
    assert sum(values) // maximum_one == (1 << k) - 1
    assert vector_count // maximum_constant == 1 << k


if __name__ == "__main__":
    state_count = sum(test_native_yes(k) for k in range(1, 5))
    test_native_no()
    for k in range(1, 4):
        test_flat_dimensions(k)
    print(f"Checked {state_count} YES-template states, 8 NO-cut states, and flats for k=1,2,3.")
