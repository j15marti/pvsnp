"""Exact extension tables and one-pin SAT compiler. Standard Python 3.10+.
Run 'python extension.py --help'. The bitset engine is exponential in variables.
"""
import argparse
import hashlib
import itertools as it
import json
from collections import Counter
from pathlib import Path


def read_dimacs(path):
    clauses, pending = [], []
    n = m = None
    for line in Path(path).read_text().splitlines():
        fields = line.split()
        if not fields or fields[0] == 'c':
            continue
        if fields[0] == 'p':
            if n is not None or len(fields) != 4 or fields[1] != 'cnf':
                raise ValueError('bad header')
            n, m = map(int, fields[2:])
            continue
        if n is None:
            raise ValueError('missing header')
        for lit in map(int, fields):
            if lit:
                if abs(lit) > n:
                    raise ValueError('variable out of range')
                pending.append(lit)
            else:
                clauses.append(tuple(pending))
                pending = []
    if pending or len(clauses) != m or not 1 <= n:
        raise ValueError('bad counts or unfinished clause')
    return n, clauses


def pins(n):
    for h in range(min(n, 3)+1):
        for ids in it.combinations(range(1, n+1), h):
            for signs in it.product((-1, 1), repeat=h):
                yield tuple(i*s for i, s in zip(ids, signs))


class Table:
    """Bit i in a mask refers to the i-th assignment, variable 1 least significant.
    A balanced AND tree lets an edited clause replace just its ancestor path.
    """
    def __init__(self, n, clauses):
        self.n, self.clauses = n, list(clauses)
        self.cost = Counter()
        self.all = (1 << (1 << n)) - 1
        self.masks = {}
        for j in range(1, n+1):
            step = 1 << (j-1)
            lower = self.all // ((1 << step) + 1)
            self.masks[j] = self.all ^ lower
            self.masks[-j] = lower
        self.width = 1 << (max(1, len(clauses))-1).bit_length()
        self.tree = [self.all]*(2*self.width)
        for i, c in enumerate(self.clauses):
            self.tree[self.width+i] = self.clause_mask(c)
        for t in range(self.width-1, 0, -1):
            self.refresh(t)

    def clause_mask(self, c):
        x = 0
        for lit in c:
            x |= self.masks[lit]
            self.cost['literal_or'] += 1
        return x

    def refresh(self, t):
        self.tree[t] = self.tree[2*t] & self.tree[2*t+1]
        self.cost['tree_and'] += 1

    def replace(self, i, c):
        if not 0 <= i < len(self.clauses):
            raise IndexError(i)
        c = tuple(c)
        t = self.width+i
        self.tree[t] = self.clause_mask(c)
        self.clauses[i] = c
        while t > 1:
            t //= 2
            self.refresh(t)

    def witness(self, query):
        mask = self.tree[1]
        for lit in query:
            mask &= self.masks[lit]
            self.cost['pin_and'] += 1
        self.cost['queries'] += 1
        return (mask & -mask).bit_length()-1 if mask else None

    def violates(self, group):
        # Exact U3667 test for a finite group, including clauses on fresh keys.
        for clause in group:
            keys = set(clause)
            if any(-v in keys for v in keys):
                continue
            if len(keys) > 3:
                raise ValueError('requires clause width at most three')
            if self.witness([-v for v in keys if abs(v)<=self.n]) is not None:
                return True
        return False


class Builder:
    def __init__(self, n):
        self.p = self.last = 2*n+1
        self.A, self.C = [], []

    def new(self):
        self.last += 1
        return self.last

    def gate(self, a, b, conjunction, left):
        # A has obligations from outputs to inputs. C propagates forward.
        t = self.new()
        if left:
            self.A.extend([(-t, a), (-t, b)] if conjunction else [(-t, a, b)])
        else:
            self.C.extend([(-a, -b, t)] if conjunction else [(-a, t), (-b, t)])
        return t

    def fold(self, ids, conjunction, neutral):
        if not ids:
            return neutral
        t = ids[0]
        for a in ids[1:]:
            t = self.gate(t, a, conjunction, True)
        return t

    def threshold(self, ids, k, left):
        # At least k inputs true. k >= 1.
        row = []
        for v in ids:
            fresh = []
            for j in range(min(k, len(row)+1)):
                a = self.gate(row[j-1], v, True, left) if j else v
                fresh.append(self.gate(row[j], a, False, left) if j<len(row) else a)
            row = fresh
        return row[k-1]

    def split(self, side):
        # Private occurrence cycles only. First occurrence keeps its old id.
        copies, out = {}, []
        for clause in side:
            row = []
            for lit in clause:
                x = abs(lit)
                if x > self.p:
                    seq = copies.setdefault(x, [])
                    x = self.new() if seq else x
                    seq.append(x)
                row.append(x if lit>0 else -x)
            out.append(tuple(row))
        for seq in copies.values():
            if len(seq)>1:
                out.extend((-u,v) for u,v in zip(seq, seq[1:]+seq[:1]))
        return out


def compile_base(n, clauses, requests):
    """One dormant base, one positive selector per requested partial assignment."""
    b = Builder(n)
    y = [b.new() for _ in range(b.p)]
    z = [b.new() for _ in range(b.p)]
    for i in range(b.p):
        b.A.append((-y[i],i+1))
        b.C.append((-(i+1),z[i]))
    heavy = b.threshold(y, n+1, True)
    b.C.append((-b.threshold(z, n+1, False),))
    false = b.new()
    b.A.append((-false,))
    rails = {lit:y[2*(abs(lit)-1)+int(lit>0)] for lit in range(-n,n+1) if lit}
    requirements = [b.gate(y[2*i],y[2*i+1],False,True) for i in range(n)]
    requirements += [b.fold([rails[v] for v in clause],False,false) for clause in clauses]
    common = b.fold(requirements,True,None)
    selectors = []
    for request in requests:
        ok = b.fold([common]+[rails[v] for v in request],True,None)
        s = b.new()
        selectors.append(s)
        b.A.append((-s,heavy,ok))
    A = b.split(b.A)
    C = b.split(b.C)
    return b.last, b.p, A, C, selectors


def horn_model(clauses, dual=False):
    """Find a model by forward chaining, complementing every bit in dual mode."""
    sign = -1 if dual else 1
    work = [tuple(sign*x for x in c) for c in clauses]
    true = set()
    while True:
        start = len(true)
        for c in work:
            head = [i for i in c if i>0]
            assert len(head)<=1
            if all(-i in true for i in c if i<0):
                if not head:
                    return None
                true.add(head[0])
        if len(true)==start:
            return {abs(i):((abs(i) in true) != dual) for c in work for i in c}


def base_model(p,A,C,selectors):
    shared=[(-j,) for j in range(1,p+1)]
    u=horn_model(A+shared+[(-s,) for s in selectors],True)
    v=horn_model(C+shared)
    assert u is not None and v is not None
    values={**u,**v}
    assert all(any(values[abs(a)]==(a>0) for a in c) for c in A+C)
    return values


def dimacs(n, clauses):
    return ('p cnf %d %d\n'%(n,len(clauses)))+''.join(
        ' '.join(map(str,c))+' 0\n' for c in clauses)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('formula',help='DIMACS with at least one declared variable')
    ap.add_argument('out',type=Path,help='new output directory')
    ap.add_argument('--compile-only',action='store_true',help='skip exponential evaluation')
    ap.add_argument('--max-vars',type=int,default=16,help='bitset limit, default 16')
    args=ap.parse_args()
    n,B=read_dimacs(args.formula)
    if not args.compile_only and n>args.max_vars:
        ap.error('use --compile-only or deliberately raise --max-vars')
    queries=list(pins(n))
    m,p,A,C,sel=compile_base(n,B,queries)
    v=base_model(p,A,C,sel)
    base=dimacs(m,A+C).encode()
    table=None if args.compile_only else Table(n,B)
    args.out.mkdir(parents=True,exist_ok=False)
    (args.out/'base.cnf').write_bytes(base)
    (args.out/'model.txt').write_text(' '.join(str(i if v.get(i,False) else -i)
                                               for i in range(1,m+1))+' 0\n')
    with (args.out/'requests.jsonl').open('w') as f:
        for j,(query,s) in enumerate(zip(queries,sel)):
            row=dict(id=j,pins=query,selector=s)
            if table is not None:
                wit=table.witness(query)
                row.update(extends=wit is not None,witness=wit)
            f.write(json.dumps(row)+'\n')
    report=dict(input_sha256=hashlib.sha256(Path(args.formula).read_bytes()).hexdigest(),
                base_sha256=hashlib.sha256(base).hexdigest(),variables=m,separator=p,
                dual_horn_clauses=len(A),horn_clauses=len(C),requests=len(sel),
                mask_bits=2**n if table else 0,wordwide_counts=dict(table.cost) if table else {})
    (args.out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
