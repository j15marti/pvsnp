"""Exhaustive tests of the forced-set detector on small signed DAGs."""
from itertools import combinations, product

def run(n, k, copies, matching):
    edges = list(combinations(range(n), 2))
    m = len(edges)
    def masks():
        if matching:
            for pairs in combinations(range(m), n//2):
                if len(set().union(*(set(edges[i]) for i in pairs))) == n:
                    yield sum(1<<i for i in pairs)
        else:
            for vs in combinations(range(n), k):
                yield sum(1<<edges.index(e) for e in combinations(vs,2))
    base = list(masks())
    targets = [p << (j*m) for p in base for j in range(copies)]
    M = m*copies
    gates = []
    def gate(op, *args):
        gates.append((op,args))
        return len(gates)-1
    pos = [gate('+',i) for i in range(M)]
    neg = [gate('-',i) for i in range(M)]
    # Compute rejection. Each absent-edge test is conjoined with a shared
    # tautology on a different coordinate, introducing signed trace choices.
    taut = [gate('|',pos[i],neg[i]) for i in range(M)]
    leaf = [gate('&',neg[i],taut[(i+1)%M]) for i in range(M)]
    root = gate('&',*(gate('|',*(leaf[i] for i in range(M) if p>>i&1)) for p in targets))
    def evaluate(y, allowed=None):
        a = []
        for op,args in gates:
            i = args[0]
            if op == '+':
                ok = (y if allowed is None else allowed)>>i&1
                s = {1<<i} if ok else set()
            elif op == '-':
                s = set() if (y | (allowed or 0))>>i&1 else {0}
            elif op == '|':
                s = set().union(*(a[j] for j in args))
            else:
                s = {0}
                for j in args:
                    s = {x|z for x in s for z in a[j]}
            a.append({x for x in s if not any(t!=x and t&x==t for t in s)})
        return a[root]
    count = 0
    for y in range(1<<M):
        supports = evaluate(y)
        yes = any(p&y==p for p in targets)
        assert bool(supports) != yes
        for P in range(1<<M):
            hit = bool(evaluate(y,P))
            assert not (hit and yes)
            if P&y == P:
                assert hit == any(s&P==s for s in supports)
            count += 1
    print(n,k,copies,matching,count)
if __name__ == '__main__':
    run(3,3,2,False)
    run(4,3,1,False)
    run(4,0,1,True)
