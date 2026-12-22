"""HC64 finite consistency tests. Python standard library, deterministic seed.
These check small instances only. They cannot decide either open premise.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from random import Random

rng = Random(640021)
counts = Counter()


def bits(n):
    return product((0, 1), repeat=n)


def kernel(rows, col):
    # Find one nonzero rational null vector on the chosen four columns.
    a = [[F(row[i]) for i in col] for row in rows]
    pivot = []
    for j in range(4):
        k = next((k for k in range(len(pivot), len(a)) if a[k][j]), None)
        if k is None:
            continue
        i = len(pivot)
        a[i], a[k] = a[k], a[i]
        a[i] = [x / a[i][j] for x in a[i]]
        for t in range(len(a)):
            if t != i:
                b = a[t][j]
                a[t] = [x - b*y for x,y in zip(a[t],a[i])]
        pivot.append(j)
    j = next(j for j in range(4) if j not in pivot)
    v = [F(0)]*4
    v[j] = F(1)
    for i, p in enumerate(pivot):
        v[p] = -a[i][j]
    return v if sum(v) >= 0 else [-x for x in v]


def rounded(rows, l):
    r = len(rows[0])
    x = [F(l+2, r)]*r
    while True:
        col = [i for i,u in enumerate(x) if 0 < u < 1][:4]
        if len(col) < 4:
            break
        v = kernel(rows,col)
        scale = min(((1-x[i]) if b > 0 else -x[i])/b
                    for i,b in zip(col,v) if b)
        for i,b in zip(col,v):
            x[i] += b*scale
        assert sum(x) >= l+2 and all(0 <= t <= 1 for t in x)
        assert all(sum(a*b for a,b in zip(x,row)) <= l+2 for row in rows)
    free = [i for i,u in enumerate(x) if u == 1][:l]
    assert len(free) == l
    return set(free)


def image(q, z):
    return tuple(b if i < 0 else z[i]^b for i,b in q)


def cells(z, free):
    return tuple(t for i,t in enumerate(z) if i not in free)


def layouts():
    for r in range(3,24):
        for trial in range(40):
            l = rng.randint(1,r-2)
            qs = [[(rng.randrange(-1,r),rng.randrange(2)) for _ in range(r)]
                  for _ in range(3)]
            rows = [[sum(i == j for i,b in q) for j in range(r)] for q in qs]
            first = rounded(rows,l)
            A = set(rng.sample(range(r),l))
            for q,w in zip(qs,rows):
                fixed_sources = {i for j,(i,b) in enumerate(q) if j not in A}
                last = set(sorted(set(range(r))-fixed_sources)[:l])
                assert len(last) == l
                stage = first.copy()
                order = list(zip(sorted(first-last, key=lambda i:-w[i]),
                                 sorted(last-first, key=lambda i:w[i])))
                assert sum(w[i] for i in stage) <= l+2
                for out,enter in order:
                    old = stage.copy()
                    stage = (stage-{out}) | {enter}
                    assert len(old & stage) == l-1 and sum(w[i] for i in stage) <= l+2
                    if r <= 9:
                        pairs = {(cells(z,old),cells(z,stage)) for z in bits(r)}
                        assert len(pairs) == 2**(r-l+1)
                        counts['adjacent_full_scans'] += 1
                    counts['swaps'] += 1
                assert stage == last and sum(w[i] for i in stage) <= l
                if r <= 9:
                    seen = {}
                    for z in bits(r):
                        key, value = cells(z,stage), cells(image(q,z),A)
                        assert seen.setdefault(key,value) == value
                    counts['terminal_full_scans'] += 1
                counts['routes'] += 1


def routing():
    # One clause on two opposite occurrences with two seeds; one edge
    # between local stages and one final shared address assignment.
    for q in product(range(2), repeat=4):
        for data in bits(10):
            x = data[:2]
            y = data[2:6]
            t = data[6:]
            actual = all(x[q[z]] or not x[q[2+z]] for z in range(2))
            eq = all(y[i] == t[i] == x[q[i]] for i in range(4))
            clauses = all(y[z] or not y[2+z] for z in range(2))
            assert not eq or clauses == actual
            claims = all(y[z] or y[2+z] for z in range(2))
            flows = all((not y[i] or t[i]) and
                        (not t[i] or x[q[i]] == int(i < 2)) for i in range(4))
            assert not (claims and flows) or actual
            counts['routing_assignments'] += 1
    # One difficult but unused literal.
    assert all(any(row) for row in [[1],[1,0]])
    # Weight of terminal events need not equal the uniform fraction of addresses.
    q = [(-1,1),(0,1),(0,1)]
    assert sum(image(q,z)[0] for z in bits(3)) == 8


def path_control():
    for n in (2,4,8):
        # Bits of a clause mask: unit and then two implications per edge.
        # Compute which assignments satisfy each clause as a bitset.
        vals = list(bits(n))
        masks = [sum((1<<i) for i,v in enumerate(vals) if not v[0])]
        for j in range(n-1):
            for a,b in ((j,j+1),(j+1,j)):
                masks.append(sum(1<<i for i,v in enumerate(vals) if v[a] or not v[b]))
        pin = sum(1<<i for i,v in enumerate(vals) if v[-1])
        shortest = len(masks)
        for subset in range(1<<len(masks)):
            feasible = pin
            for i,mask in enumerate(masks):
                if subset >> i & 1:
                    feasible &= mask
            if not feasible:
                shortest = min(shortest,subset.bit_count())
            counts['path_subformulas'] += 1
        assert shortest == n
        # All clauses hold after a reset. Never increase earlier bits.
        assert all(mask & 1 for mask in masks)
        for x in vals:
            if x[-1]:
                assert all(0 <= b for b in x[:-1]) and tuple([0]*n) < x
                counts['reset_pivots'] += 1


def tagged_sample():
    # Small equality pairs. Check every ternary partial labeling, every
    # transformed fact, and every original table extending the labels.
    for p in product((-1,0,1),repeat=6):
        excludes = any(v == 1 for v in p)
        feasible = [x for x in bits(6) if x[:3] == x[3:] and
                    all(a == -1 or a == b for a,b in zip(p,x))]
        if excludes:
            pivot = next(i%3 for i,v in enumerate(p) if v == 1)
            for x in feasible:
                y = tuple((0 if i%3 == pivot else b) for i,b in enumerate(x))
                assert y[:3] == y[3:] and y < x
                assert all(y[i] <= x[i] for i in range(pivot))
        else:
            assert (0,)*6 in feasible
        counts['pin_patterns'] += 1


def learning():
    # Fixed target and a random acceptance family containing its word.
    for n in range(1,6):
        for _ in range(100):
            target = tuple(rng.randrange(2) for _ in range(n))
            accepted = {v for v in bits(n) if rng.randrange(3)} | {target}
            def prob(j):
                return F(sum(target[:j]+v in accepted for v in bits(n-j)),2**(n-j))
            adv = F(0)
            for j in range(n):
                total = 0
                for rest in bits(n-j-1):
                    answers = [int(target[:j]+(b,)+rest in accepted) for b in (0,1)]
                    total += answers[target[j]] - F(sum(answers),2)
                delta = total / 2**(n-j-1)
                assert delta == prob(j+1)-prob(j)
                adv += delta
            assert adv == 1-prob(0)
            counts['hybrid'] += 1
    for d in (1,2):
        h = 2*d-1
        words = list(bits(h))
        for mask in range(1<<len(words)):
            allowed = [v for i,v in enumerate(words) if mask>>i & 1]
            if all(len({tuple(v[i] for i in sub) for v in allowed}) < 2**d
                   for sub in combinations(range(h),d)):
                assert 2*len(allowed) <= 2**h
            counts['shattering_families'] += 1



def losses():
    # If a rounded terminal clause fails then the clause/edge charge is at least one.
    # Truth scores absorb polarity. A terminal tie may count as a failure.
    grid = [F(i,4) for i in range(-1,7)]
    for a in product(grid, repeat=3):
        for b in product(grid[:4], repeat=3):
            h = ((1-a[0])*(1-a[1])*(1-a[2]))**2
            assert 4096*h + 16*sum((x-y)**2 for x,y in zip(a,b)) >= 1
            counts['numeric_checks'] += 1


def example():
    """Create the examples or compare them to a deterministic reconstruction."""
    import json, sys
    from pathlib import Path
    root = Path(__file__).resolve().parent
    def artifact(name, content):
        if '--write' in sys.argv:
            (root/name).write_text(content)
        else:
            assert (root/name).read_text() == content
    r = 4
    qs = [tuple((j,0) for j in range(r))]
    qs.extend(tuple((j,int(j == i)) for j in range(r)) for i in range(r))
    qs.append(tuple((-1,0) for _ in range(r)))
    clauses = [[-6]]
    for i in range(2,6):
        clauses.extend([[1,i],[-1,-i]])
    # First four circuit wires are the four address bits in order.
    gates = [('xor',1,2), ('xor',3,4), ('xor',5,6)]
    def circuit(a):
        w = [0] + list(a)
        for op,x,y in gates:
            assert op == 'xor'
            w.append(w[x]^w[y])
        return w[-1]
    addresses = list(bits(r))
    X = {a:i+1 for i,a in enumerate(addresses)}
    witness = {X[a]:circuit(a) for a in addresses}
    expanded = []
    joint = []
    stages = [[0,1],[1,2],[2,3]]
    def lit(idx, sign):
        return idx if sign > 0 else -idx
    for z in addresses:
        for clause in clauses:
            direct, start = [], []
            for slot in clause:
                a = image(qs[abs(slot)-1],z)
                direct.append(lit(X[a],slot))
                v = []
                for _ in stages:
                    u = len(witness)+1
                    v.append(u)
                    witness[u] = circuit(a)
                start.append(lit(v[0],slot))
                for u,w in zip(v,v[1:]+[X[a]]):
                    joint.extend([[-u,w],[u,-w]])
            expanded.append(direct)
            joint.append(start)
    def dimacs(n, rows):
        return 'p cnf %d %d\n' % (n,len(rows)) + ''.join(
              ' '.join(map(str,row))+' 0\n' for row in rows)
    for rows in (expanded,joint):
        for row in rows:
            assert 1 <= len(row) <= 3
            assert any(witness[abs(x)] == int(x>0) for x in row)
            counts['example_clauses'] += 1
    # Verify uniqueness independently on all 16 original variables.
    models = []
    for vals in bits(16):
        if all(any(vals[abs(x)-1] == int(x>0) for x in row) for row in expanded):
            models.append(vals)
    assert models == [tuple(witness[i] for i in range(1,17))]
    wrong = expanded+[[16]]
    assigned, trace = {}, []
    while True:
        for i,row in enumerate(wrong,1):
            if any(assigned.get(abs(x)) == int(x>0) for x in row):
                continue
            left = [x for x in row if abs(x) not in assigned]
            if len(left) <= 1:
                trace.append([i,left[0] if left else 0])
                break
        else:
            raise AssertionError('Expected a unit conflict')
        if not left:
            break
        assigned[abs(left[0])] = int(left[0]>0)
    counts['unit_steps_including_conflict'] = len(trace)
    artifact('parity.cnf',dimacs(16,expanded))
    artifact('joint.cnf',dimacs(len(witness),joint))
    artifact('wrong_pin.cnf',dimacs(16,wrong))
    artifact('circuit.json',json.dumps({
        'address_order':'lexicographic, variable 1 is 0000, variable 16 is 1111',
        'wire_order':'input wires 1..4 in address order, then one new wire per gate',
        'gates':gates,'output':7,'seed_free_sets_zero_based':stages,
        'address_free_set_zero_based':[2,3],
        'slot_projections_source_and_negation_negative_source_means_zero':qs,
        'slot_clauses_one_based':clauses,
        'assignment_by_variable_id_1_up':' '.join(str(witness[i]) for i in range(1,len(witness)+1)),
        'wrong_pin_clause_id_and_forced_literal_zero_means_conflict':trace
    },indent=2)+'\n')


if __name__ == '__main__':
    layouts()
    routing()
    path_control()
    tagged_sample()
    learning()
    losses()
    example()
    for name,value in sorted(counts.items()):
        print(name,value)
