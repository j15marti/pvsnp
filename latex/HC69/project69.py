"""HC69 finite check of projected blockers. Python 3.10+, no packages."""
from itertools import combinations, product

def literals(n):
    for values in product((-1,0,1), repeat=n):
        yield frozenset(i*s for i,s in enumerate(values,1) if s)

def assignments(n):
    return [p for p in literals(n) if len(p)==n]

def neg(values):
    return frozenset(-i for i in values)

def models(formula, table):
    return [v for v in table if all(v & c for c in formula)]

def blockers(suffix, table, pins):
    good=models(suffix, table)
    bad={p for p in pins if not any(p<=v for v in good)}
    minimal={p for p in bad if all(p-{t} not in bad for t in p)}
    assert all(any(q<=p for q in minimal) for p in bad)
    return {neg(p) for p in minimal}

def audit(n):
    table=assignments(n)
    pins=[list(literals(i)) for i in range(n+1)]
    possible=[p for p in pins[n] if p]
    totals=dict(formulas=0, steps=0, tuples=0, incompatible=0, projected=0)
    for k in range(4):
        for formula in combinations(possible,k):
            if not models(formula,table):
                continue
            totals['formulas']+=1
            prev=set()
            for i in range(1,n+1):
                suffix={c for c in formula if max(map(abs,c))>i}
                done=set(formula)-suffix
                current=done | blockers(suffix,table,pins[i])
                assert models(current,assignments(i))
                if i==n:
                    assert current==set(formula)
                totals['steps']+=1
                for size in (1,2):
                    for group in combinations(current,size):
                        totals['tuples']+=1
                        if any(all(a in c for c in group) for a in (i,-i)):
                            continue
                        residual=frozenset().union(*group)-{i,-i}
                        if residual & neg(residual):
                            continue
                        totals['incompatible']+=1
                        assert any(c<=residual for c in prev)
                        if all(i in c or -i in c for c in group):
                            totals['projected']+=1
                prev=current
    print('Projected blockers:',totals)

def chain(n):
    # User's overlapping gadget A=-x_i, B=x_{i+1}, C=0, D=x_i.
    formula=[frozenset(c) for i in range(1,n)
             for c in ((-i,i+1),(-i-1,i))]+[frozenset((n,))]
    table=assignments(n)
    assert len(models(formula,table))==1
    for i in range(1,n):
        suffix=[c for c in formula if max(map(abs,c))>i]
        assert blockers(suffix,table,list(literals(i)))=={frozenset((i,))}
    assert not models(formula,[a for a in table if -1 in a])
    # With x_1=0 an explicit inconsistent subformula must cross every cut.
    for i in range(1,n):
        a={j if j>i else -j for j in range(1,n+1)}
        assert [c for c in formula if not c&a]==[frozenset((i,-i-1))]
    assert [c for c in formula if not c&set(range(-n,0))]==[frozenset((n,))]
    print(f'Equality chain: {n} variables, {n-1} proper nonempty cuts, '
          f'one singleton blocker per cut, at least {n} clauses in a local contradiction at cut 1.')

if __name__=='__main__':
    if not __debug__:
        raise SystemExit("Assertions must be enabled.")
    audit(3)
    chain(9)
    print('PASS. Finite checks only.')


def selector_counts():
    # With d=5 columns, the two sign classes of inner product over a row
    # are counted exactly. Factorization makes larger numbers of rows cheap.
    for d in (2, 3, 4, 5):
        # A tagged oracle has U and V as the tag-zero/tag-one slices.
        # Check the affine split of the multilinear extension over F_5.
        width=(d-1).bit_length()
        for a in range(1<<d):
            for b in range(1<<d):
                def extension(mask, point):
                    out=0
                    for col in range(d):
                        term=(mask>>col)&1
                        for j,x in enumerate(point):
                            term*=x if (col>>j)&1 else 1-x
                        out+=term
                    return out%5
                for p in product((0,1,2),repeat=width):
                    u,v=extension(a,p),extension(b,p)
                    tag=3
                    mixed=((1-tag)*u+tag*v)%5
                    def direct():
                        for word,mask in enumerate((a,b)):
                            for col in range(d):
                                term=(mask>>col)&1
                                for j,x in enumerate(p):
                                    term*=x if (col>>j)&1 else 1-x
                                yield term*(tag if word else 1-tag)
                    assert sum(direct())%5==mixed
                val=0
                for col in reversed(range(d)):
                    want=val^(((a>>col)&1)&((b>>col)&1))
                    ends=[s for s in (0,1) if ((1-want) or s) and ((1-s) or want)]
                    assert ends==[want]
                    val=ends[0]
                assert val==((a&b).bit_count()&1)
        print('Selector rows, exact extension split and IP, columns', d, 'matrix pairs', 1<<(2*d))

if __name__=='__main__':
    selector_counts()


def schedules():
    total = no_yes = shifted = clean = 0
    for n in range(2, 15):
        for hits in product((0, 1), repeat=n):
            total += 1
            yes = hits[1:] + (1-hits[0],)
            assert (not any(yes)) == (hits[0] == 1 and not any(hits[1:]))
            no_yes += int(not any(yes))
            if hits[0]:
                last = max(i for i, flag in enumerate(hits) if flag)
                assert not yes[last]
            if hits[0] and not hits[1]:
                continue
            shifted += 1
            assert any(yes)
            if hits[-1] != yes[-1] or any(h and not y for h, y in zip(hits, yes)):
                continue
            clean += 1
            assert not hits[0] and hits[-1]
            start = hits.index(1) - 1
            assert yes == tuple(int(i>=start) for i in range(n))
    print("Schedule masks:", total, "all-NO:", no_yes, "shift-compatible:", shifted,
          "clean suffix checks:", clean)


if __name__ == "__main__":
    schedules()
