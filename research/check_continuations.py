#!/usr/bin/env python3
"""Finite controls for simultaneously testing SAT continuations and deleting products."""
from itertools import combinations, product
from math import comb

def basis_indices(rows):
    pivots = {}
    for index, original in enumerate(rows):
        row = original
        while row:
            lead = row.bit_length() - 1
            if lead not in pivots:
                pivots[lead] = row
                yield index
                break
            row ^= pivots[lead]

def monomial_row(x, r, degree):
    terms = (sum(1 << i for i in subset)
             for d in range(min(r, degree)+1)
             for subset in combinations(range(r), d))
    return sum(1 << j for j, mask in enumerate(terms) if x & mask == mask)

def test_span():
    # All distinct products of two affine forms on five bits.
    r = 5
    words = range(1 << r)
    full = (1 << len(words)) - 1
    xs = [sum(1 << x for x in words if (x >> j) & 1) for j in range(r)]
    aff = [0]
    for v in [full] + xs:
        aff += [x ^ v for x in aff]
    products = {u & v for u in aff for v in aff}
    checks = 0
    for q in [0, 1]:
        sample = list(basis_indices(monomial_row(x, r, q+3) for x in words))
        assert len(sample) == sum(comb(r,d) for d in range(q+4))
        mask = sum(1 << j for j in sample)
        # Products of three affine output literals over one shared AND.
        # Testing their spanning forms (rather than listing all triples)
        # also covers affine combinations with that same gate by idempotence.
        for u in products:
            for v in (aff if q == 0 else products):
                violation = u & v
                assert bool(violation) == bool(violation & mask)
                checks += 1
        # On this cube checking each generator's vanishing separately
        # would miss cancellations. Verify injectivity on the entire span.
        cols = [u & v for u in products for v in (aff if q == 0 else products)]
        assert len(list(basis_indices(cols))) == len(list(basis_indices(v & mask for v in cols))) == len(sample)
    return checks

def sharpness():
    count = 0
    for r in range(3, 10):
        for k in range(3, r+1):
            xs = [x for x in range(1 << r) if x.bit_count() == k]
            for mask in xs:
                bits = [j for j in range(r) if (mask >> j) & 1]
                def fails(x):
                    a = all((x >> i) & 1 for i in bits[:-2])
                    b,c = ((x >> i) & 1 for i in bits[-2:])
                    return not ((not a) or (not b) or (not c))
                assert [x for x in xs if fails(x)] == [mask]
                count += 1
    return count

def check_tree(n,k):
    # x_1 is the most significant bit. Suppress the all-zero parent.
    gates = [(j,u) for j in range(2,k+1) for u in range(1,1<<(j-1))]
    assert len(gates) == (1<<k)-k-1
    def run(x, override=None):
        bits = [(x >> i) & 1 for i in reversed(range(n))]
        p = [1 ^ bits[0],bits[0]]
        for j in range(2,k+1):
            b = bits[j-1]
            g = [0] + [p[u] & b for u in range(1,len(p))]
            for u in range(1,len(p)):
                if override == (j,u):
                    g[u] ^= 1
            g[0] = b
            for val in g[1:]:
                g[0] ^= val
            p = [z for a,c in zip(p,g) for z in (a^c,c)]
            if override is None:
                assert p == [int(u == (x >> (n-j))) for u in range(1<<j)]
        y = p[0]
        for j in range(k+1,n+1):
            y &= 1 ^ bits[j-1]
            if override == (j,0):
                y ^= 1
        return y
    for x in range(1<<n):
        assert run(x) == int(x == 0)
    count = 0
    for j,u in gates+[(j,0) for j in range(k+1,n+1)]:
        v = max(1,u)
        rows = [(2*a+b) << (n-j) for a,b in product([0,v],[0,1])]
        assert len(set(rows)) == 4
        for x in rows:
            assert run(x,(j,u)) != int(x == 0)
        count += 1
    return count

def all_deletions():
    # At the first damaged level, saturate the affine span with every raw
    # signal, every intact earlier gate and every surviving same-level gate.
    # Later prefix products vanish on the chosen four rows. Chain stages
    # with their late bit fixed to zero cannot introduce new nonlinear values.
    tests = 0
    for n,k in [(4,4),(5,4),(6,3)]:
        gates = [(j,u) for j in range(2,k+1) for u in range(1,1<<(j-1))]
        gates += [(j,0) for j in range(k+1,n+1)]
        for mask in range(1,1<<len(gates)):
            first = (mask & -mask).bit_length()-1
            j,u = gates[first]
            rows = [(2*a+b) << (n-j) for a,b in product([0,max(1,u)],[0,1])]
            def column(f):
                return sum(1 << i for i,x in enumerate(rows) if f(x))
            cols = [15]+[column(lambda x: (x >> i) & 1) for i in range(n)]
            for i,(p,v) in enumerate(gates):
                if p>j or (mask >> i) & 1:
                    continue
                if p<=k:
                    cols.append(column(lambda x: (x >> (n-p)) == 2*v+1))
                else:
                    cols.append(column(lambda x: (x >> (n-p)) == 0))
            target = column(lambda x: x == 0)
            assert len(list(basis_indices(cols+[target]))) == len(list(basis_indices(cols)))+1
            tests += 1
    return tests

if __name__ == "__main__":
    print("clause-span checks",test_span())
    print("isolated failures",sharpness())
    print("four-input pivotal sets",sum(check_tree(n,k) for n in range(2,9) for k in range(2,n+1)))
    print("simultaneous deletion patterns",all_deletions())
    print("PASS")
