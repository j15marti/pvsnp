"""Finite checks for E28-E36. Run with Python 3.10+ and no dependencies."""
from itertools import combinations, product
from math import ceil

def check_horn(n):
    # Each listed rule is a positive head and at most two lower premises.
    rules = [(v, body) for v in range(1, n+1)
             for k in range(min(2, v-1)+1)
             for body in combinations(range(1, v), k)]
    formulas = cases = refutations = steps = 0
    for mask in range(1 << len(rules)):
        active = [(v, body) for i,(v,body) in enumerate(rules) if mask >> i & 1]
        axioms = [frozenset([v]+[-u for u in body]) for v,body in active]
        axioms.append(frozenset([-n]))
        models = [x for x in product((0,1), repeat=n)
                  if all(any(x[abs(i)-1] == (i>0) for i in c) for c in axioms)]
        formulas += 1
        for size in range(n+1):
            for X in combinations(range(1,n+1), size):
                split_ok = True
                for a in product((0,1), repeat=size):
                    cases += 1
                    lines = axioms + [frozenset([v if b else -v]) for v,b in zip(X,a)]
                    facts = {v for v in X if frozenset([v]) in lines}
                    def resolve(left, right, pivot):
                        nonlocal steps
                        assert left in lines and right in lines
                        assert pivot in left and -pivot in right
                        c = (left-{pivot}) | (right-{-pivot})
                        for lit in list(range(-n,0))+list(range(1,n+1)):
                            assert (lit in c) == ((lit != pivot and lit in left)
                                                 or (lit != -pivot and lit in right))
                        steps += 1
                        lines.append(c)
                        return c
                    for i,(v,body) in enumerate(active):
                        if set(body) <= facts:
                            c = lines[i]
                            for u in body:
                                c = resolve(frozenset([u]),c,u)
                            assert c == {v}
                            facts.add(v)
                    bad = next((v for v in facts if frozenset([-v]) in lines),None)
                    sat = any(all(x[v-1]==b for v,b in zip(X,a)) for x in models)
                    assert sat == (bad is None)
                    if bad:
                        assert not resolve(frozenset([bad]),frozenset([-bad]),bad)
                        refutations += 1
                    split_ok &= bad is not None
                assert split_ok == (not models)
    return [n,formulas,cases,refutations,steps]

def chain(n):
    N=1<<n
    rows=[]
    for k in range(min(5,N)+1):
        best=N
        for X in combinations(range(N),k):
            # True-prefix assignments on the split realize every consecutive gap.
            gaps=[b-a for a,b in zip((0,)+X,X+(N-1,))]
            worst=0
            for j in range(k+1):
                start=max((0,)+X[:j])
                end=min(X[j:]+(N-1,))
                worst=max(worst,end-start)
            assert worst==max(gaps)
            best=min(best,worst)
        assert best == ceil((N-1)/(k+1))
        rows.append([n,N,k,best,ceil((N-1)/(k+1))])
    return rows

if __name__ == '__main__':
    import json
    print(json.dumps([[check_horn(n) for n in (1,2,3,4)],
                      [row for n in range(1,6) for row in chain(n)]]))

