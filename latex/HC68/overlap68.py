"""Finite HC68 checks. Run python3 overlap68.py. Python 3.10+, standard library.

A polynomial is an integer bitmap. Bit S is the coefficient of the
square-free monomial with variable set S. A truth table uses bit x for
the value at candidate x. The deliberately coarse provenance index keeps
and compares the full key in every bucket. It is not a proof of equality.
"""
from itertools import combinations, combinations_with_replacement
from math import comb


def positions(bits):
    while bits:
        b = bits & -bits
        yield b.bit_length() - 1
        bits ^= b


def multiply(left, right):
    """In the Boolean quotient x_j^2=x_j, multiply monomials by union."""
    out = 0
    for i in positions(left):
        for j in positions(right):
            out ^= 1 << (i | j)
    return out


def truth(poly, d):
    """Evaluate an ANF by the binary subset transform."""
    table = poly
    assert poly.bit_length() <= 1 << d
    for j in range(d):
        step = 1 << j
        block = (1 << step) - 1
        low = ((1 << (1 << d)) - 1) // ((1 << (2 * step)) - 1) * block
        table ^= (table & low) << step
    return table


def affine_forms(d):
    """All affine Boolean forms and truth tables, independently evaluated."""
    for mask in range(1 << d):
        for bias in (0, 1):
            poly = bias | sum(1 << (1 << i) for i in positions(mask))
            tab = sum((bias ^ ((mask & x).bit_count() & 1)) << x
                      for x in range(1 << d))
            yield poly, tab


def row_family(d):
    """All degree <= 3 products of affine factors, including constants."""
    rows = {}
    forms = list(affine_forms(d))
    for triple in combinations_with_replacement(forms, 3):
        p, t = 1, (1 << (1 << d)) - 1
        for factor, table in triple:
            p, t = multiply(p, factor), t & table
        assert all(j.bit_count() <= 3 for j in positions(p))
        assert truth(p, d) == t
        if p in rows:
            assert rows[p] == t
        rows[p] = t
    return sorted(rows.items())


class Records:
    """A one-bit address with full equality and stage-specific provenance."""
    def __init__(self):
        self.buckets = [{}, {}]

    def put(self, tag, row):
        slot = self.buckets[tag[2] & 1]
        if tag in slot:
            assert slot[tag] == row
        slot[tag] = row

    def get(self, tag):
        return self.buckets[tag[2] & 1][tag]


def reduce_row(p, pivots):
    """Return residual and XOR of original retained row indices."""
    provenance = 0
    while p:
        i = p.bit_length() - 1
        if i not in pivots:
            break
        q, ids = pivots[i]
        p ^= q
        provenance ^= ids
    return p, provenance


def check_active(d, rows, selected):
    """Check every online update and the exact final candidate set."""
    storage = Records()
    kept, pivots = [], {}
    full_bad = kept_bad = 0
    cap = sum(comb(d, j) for j in range(min(3, d) + 1))
    for row_id in selected:
        tag = (3, 7, row_id)  # clock index, update number, exact source ID
        poly, tab = rows[row_id]
        full_bad |= tab
        residual, ids = reduce_row(poly, pivots)
        if residual:
            storage.put(tag, (poly, tab))
            ids ^= 1 << len(kept)
            pivots[residual.bit_length() - 1] = residual, ids
            kept.append(tag)
            kept_bad |= tab
            ids = 1 << (len(kept) - 1)
        assert len(kept) == len(pivots) <= cap
        # Verify the representation from actual old rows, never from a tag alone.
        rec_poly = rec_tab = 0
        for j in positions(ids):
            a, b = storage.get(kept[j])
            rec_poly ^= a
            rec_tab ^= b
        assert (rec_poly, rec_tab) == (poly, tab)
        assert kept_bad == full_bad
    valid = ((1 << (1 << d)) - 1) ^ kept_bad
    if valid:
        first = (valid & -valid).bit_length() - 1
        assert all((rows[j][1] >> first) & 1 == 0 for j in selected)
    return len(kept), bool(valid)


def test_provenance():
    records = Records()
    tags = [(3, 7, 1), (3, 7, 3), (3, 8, 1), (4, 7, 1)]
    for j, tag in enumerate(tags):
        records.put(tag, j)
    assert [records.get(t) for t in tags] == list(range(4))
    assert len(records.buckets[1]) == 4
    try:
        records.get((4, 8, 1))
    except KeyError:
        pass
    else:
        raise AssertionError("An unregistered provenance key was accepted")
    print("Provenance: 4 distinct colliding keys retrieved, absent key rejected.")


def test_active():
    for d in (1, 2, 3, 4):
        rows = row_family(d)
        limit = len(rows) if d <= 2 else 3 if d == 3 else 1
        cases = 0
        for size in range(limit + 1):
            for selected in combinations(range(len(rows)), size):
                check_active(d, rows, selected)
                cases += 1
        ranks = [check_active(d, rows, order) for order in (
            tuple(range(len(rows))), tuple(reversed(range(len(rows)))))]
        assert ranks == [(sum(comb(d, i) for i in range(min(3, d) + 1)), False)] * 2
        print(f"d={d}: {len(rows)} distinct rows, {cases} active subsets of size "
              f"0..{limit}, full-family rank {ranks[0][0]} in both orders.")


def test_minimal_cover():
    for m in range(1, 5):
        d = 3*m
        bits = [1 << (1 << j) for j in range(d)]
        groups = [bits[i*m:(i+1)*m] for i in range(3)]
        polys = [1 | sum(g) for g in groups]
        polys += [multiply(multiply(a, b), c)
                  for a in groups[0] for b in groups[1] for c in groups[2]]
        rows = [(p, truth(p, d)) for p in polys]
        count = m**3 + 3
        assert check_active(d, rows, tuple(range(count))) == (count, False)
        for j, (_, bad) in enumerate(rows):
            others = 0
            for i, (_, tab) in enumerate(rows):
                if i != j:
                    others |= tab
            assert bad & ~others  # a private witness for every original row
        print(f"d={d}: all {1<<d} candidates excluded by {count} rows, "
              f"every single deletion feasible.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions.")
    test_provenance()
    test_active()
    test_minimal_cover()
    print("Overlap checks PASS. Finite cases only.")
