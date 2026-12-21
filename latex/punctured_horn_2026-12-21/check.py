"""Finite controls for the puncture and ancestor lemmas. Python 3.10+, no dependencies.
The small truth table supplies the already-computed output facts; this is not
an experiment about asymptotic compression or a universal-machine simulation.
"""
from itertools import product


def activated(clause, model):
    return all(-literal in model for literal in clause if literal < 0)


def satisfied(clause, model):
    return any((lit in model if lit > 0 else -lit not in model) for lit in clause)


def resolve(left, right, pivot):
    assert pivot > 0 and pivot in left and -pivot in right
    return (left - {pivot}) | (right - {-pivot})


def least_model(clauses):
    model = set()
    while True:
        new = model.copy()
        for c in clauses:
            heads = {v for v in c if v > 0}
            assert len(heads) <= 1
            if heads and activated(c, model):
                new |= heads
        if new == model:
            return model
        model = new


def build(table):
    """One known output fact per address, two marker rules, binary AND tree."""
    n = len(table)
    z = lambda x, b: 2*x + b + 1
    d = lambda x: 2*n+x+1
    clauses = [frozenset({z(x,b)}) for x,b in enumerate(table)]
    marker = {}
    for x in range(n):
        for b in (0,1):
            marker[x,b] = len(clauses)
            clauses.append(frozenset({-z(x,b),d(x)}))
    level = [d(x) for x in range(n)]
    fresh = 3*n+1
    while len(level) > 1:
        nxt = []
        for l,r in zip(level[::2],level[1::2]):
            clauses.append(frozenset({-l,-r,fresh}))
            nxt.append(fresh)
            fresh += 1
        level = nxt
    root = level[0]
    clauses.append(frozenset({-root}))
    return clauses, marker, root


def unit_refutation(clauses, root):
    # All input axioms, including wrong markers, are active initially.
    proof = list(clauses)
    parents = [None] * len(proof)
    unit = {next(iter(c)): i for i,c in enumerate(proof) if len(c)==1 and next(iter(c))>0}
    for j,c in enumerate(clauses[:-1]):
        heads = [v for v in c if v > 0]
        body = sorted(-v for v in c if v < 0)
        if not heads or not body or not all(v in unit for v in body):
            continue
        idx = j
        for v in body:
            p = unit[v]
            proof.append(resolve(proof[p],proof[idx],v))
            parents.append((p,idx))
            idx = len(proof)-1
        unit[heads[0]] = idx
    proof.append(resolve(proof[unit[root]],proof[len(clauses)-1],root))
    parents.append((unit[root],len(clauses)-1))
    assert proof[-1] == set()
    anc = {len(proof)-1}
    for i in reversed(range(len(proof))):
        if i in anc and parents[i] is not None:
            anc.update(parents[i])
    return proof, parents, anc


def check_tables():
    instances = punctures = path_edges = 0
    for n in (1,2,4,8):
        for table in product((0,1),repeat=n):
            clauses, marker, root = build(table)
            model = least_model(clauses[:-1])
            assert root in model
            proof, parents, anc = unit_refutation(clauses,root)
            assert all(activated(proof[i],model) for i in anc)
            for x,b in enumerate(table):
                i = marker[x,b]
                assert i in anc and marker[x,1-b] not in anc
                # Extract an explicit certified path through parent edges.
                steps = 0
                while i != len(proof)-1:
                    i = next(j for j in sorted(anc) if parents[j] is not None and i in parents[j])
                    steps += 1
                path_edges += steps
                for kept in (0,1):
                    deleted = marker[x,1-kept]
                    positive = [c for j,c in enumerate(clauses[:-1]) if j!=deleted]
                    m = least_model(positive)
                    assert (root in m) == (kept==b)
                    if root not in m:
                        assert all(satisfied(c,m) for c in positive+[clauses[-1]])
                    punctures += 1
            instances += 1
    print(f"{instances} truth tables; {punctures} punctures; {path_edges} verified path edges")


def check_resolution_activation():
    # Include even tautological Horn clauses, to test the local implication.
    n = 3
    literals = list(range(-n,0))+list(range(1,n+1))
    clauses = [frozenset(lit for j,lit in enumerate(literals) if mask>>j&1)
               for mask in range(1<<len(literals)) if (mask>>n).bit_count()<=1]
    models = [{j+1 for j in range(n) if m>>j&1} for m in range(1<<n)]
    checks = 0
    for a,b in product(clauses,repeat=2):
        for pivot in range(1,n+1):
            if pivot not in a or -pivot not in b:
                continue
            c = resolve(a,b,pivot)
            for m in models:
                if satisfied(a,m) and activated(c,m):
                    assert activated(a,m) and activated(b,m)
                    checks += 1
    print(f"{checks} local activation implications checked")


if __name__ == '__main__':
    check_tables()
    check_resolution_activation()
