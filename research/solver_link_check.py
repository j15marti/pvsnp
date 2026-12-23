"""Finite controls for the one-sided gate proof. Python 3, standard library."""
from itertools import product, combinations


def clause_true(clause, assignment):
    return any(assignment[abs(lit)-1] == (lit > 0) for lit in clause)


def resolution():
    literals = (2, -2, 3, -3)
    sides = [set(c) for i in range(3) for c in combinations(literals, i)]
    trials = failures = 0
    for a, b in product(sides, repeat=2):
        left, right = a | {1}, b | {-1}
        for extra in (set(), {2}, {-3}):
            child = a | b | extra
            for w in product((0, 1), repeat=3):
                trials += 1
                if not clause_true(child, w):
                    failures += 1
                    assert not clause_true(right if w[0] else left, w)
    # Empty resolvent and opposite unit parents. No fixed choice works
    # for both possible values of the unobserved pivot.
    assert all(any(clause_true(c, (bit,)) for bit in (0, 1))
               for c in ({1}, {-1}))
    return trials, failures


def gates():
    cases = 0
    for mask, x, y in product((0, 1), repeat=3):
        a, b = mask & x, mask & y
        out = (a & b, a | b, mask & (1-a))
        assert out == tuple(mask & f for f in (x & y, x | y, 1-x))
        cases += 1
    for z, fallback, body, q in product((0, 1), repeat=4):
        c = body & fallback
        t = q | z
        g = t & (1-body)
        out = c | g
        assert out == (fallback if body else (q | z))
        if not body:
            assert (t, g, out) == ((1, 1, 1) if q else (z, z, z))
        cases += 1
    return cases


def substitution():
    # Two copies of region wires x,z. Parent t,g,Y and child q,t,g,Y.
    # One sample zero coordinate represents a masked wire.
    mapping = (0, 1, 0, 1, 1, 1, 1, 'one', 'one', 'one', 'one', 'zero')
    cases = 0
    for mask in range(1 << len(mapping)):
        coeff = [0, 0]
        offset = 0
        for i, image in enumerate(mapping):
            if (mask >> i) & 1:
                if image == 'one':
                    offset ^= 1
                elif image != 'zero':
                    coeff[image] ^= 1
        for x, z in product((0, 1), repeat=2):
            old = (x, z, x, z, z, z, z, 1, 1, 1, 1, 0)
            full = sum(v for i, v in enumerate(old) if (mask >> i) & 1) % 2
            assert full == (offset ^ (coeff[0] & x) ^ (coeff[1] & z))
            assert int((not old[10]) or old[6]) == z
            cases += 1
    return cases


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run without -O")
    print("Resolution cases and failed children:", resolution())
    print("Gate tests:", gates())
    print("Affine substitutions:", substitution())
