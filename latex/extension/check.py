"""Deterministic finite tests of the compiler, engine and tradeoffs."""
from extension import (Table, compile_base, base_model, pins, Counter, it,
                       horn_model, read_dimacs)
from math import comb
from random import Random


def sat(clauses):
    """Independent DPLL on the emitted clauses. Unit propagation then branching."""
    while True:
        if any(not c for c in clauses):
            return False
        if not clauses:
            return True
        units = {c[0] for c in clauses if len(c)==1}
        if any(-i in units for i in units):
            return False
        if not units:
            x=clauses[0][0]
            return any(sat(clauses+[(i,)]) for i in (x,-x))
        clauses = [tuple(i for i in c if -i not in units)
                   for c in clauses if not any(i in units for i in c)]


def val(mask,v):
    return ((mask>>(abs(v)-1))&1)==int(v>0)


def models(n,cs):
    return [a for a in range(1<<n) if all(any(val(a,l) for l in c) for c in cs)]


def check_compile(n,cs):
    table=Table(n,cs)
    ms=models(n,cs)
    queries=list(pins(n))
    m,p,A,C,sel=compile_base(n,cs,queries)
    base_model(p,A,C,sel)
    akeys,ckeys=({abs(i) for c in side for i in c} for side in (A,C))
    assert akeys&ckeys==set(range(1,p+1))
    assert max(map(len,A+C))<=3
    assert all(sum(i<0 for i in c)<=1 for c in A)
    assert all(sum(i>0 for i in c)<=1 for c in C)
    freq=Counter(abs(l) for c in A+C for l in c)
    assert max(freq.values())<=3 and all(freq[s]==1 for s in sel)
    for q,s in zip(queries,sel):
        truth=next((a for a in ms if all(val(a,i) for i in q)),None)
        assert truth==table.witness(q)
        assert sat(A+C+[(s,)])==(truth is not None)
    return len(queries)


def check_local():
    n=2
    m,p,A,C,sel=compile_base(n,[(-1,),(1,)], [()])
    assert not sat(A+C+[(sel[0],)])
    count=0
    for q in pins(p):
        if len(q)>n: continue
        assert horn_model(A+[(sel[0],)]+[(i,) for i in q],True) is not None
        assert horn_model(C+[(i,) for i in q]) is not None
        count+=1
    print('All-true separator patterns per side on incompatible example',count)


def rank(rows):
    d={}
    for a in rows:
        while a:
            b=a.bit_length()
            if b not in d:
                d[b]=a
                break
            a^=d[b]
    return len(d)


def check_costs():
    for L in range(1,9):
        m=1<<L
        assert rank([sum((not (s&t))<<s for s in range(m)) for t in range(m)])==m
        for h in range(1,L+1):
            a,b=divmod(L,h)
            sizes=[a+1]*b+[a]*(h-b)
            num=sum((1<<j)-j-1 for j in sizes)
            assert sum(comb(L+num,j) for j in range(h+1))>=m
            if h*2>=L: assert num==L-h
            masks=[]
            start=0
            for j in sizes:
                masks.append(((1<<j)-1)<<start)
                start+=j
            for s in range(m):
                for t in range(m):
                    disjoint=all((s&t&mask)==0 for mask in masks)
                    assert disjoint==(not (s&t))
    print('Full ranks and block decompositions verified through L=8')


def check_middle():
    # Exhaust both tables on a four-variable separator, 2^6 masks per side.
    p=4
    layer=[x for x in range(1<<p) if x.bit_count()==p//2]
    cases=0
    for u,v in it.product(range(1<<len(layer)),repeat=2):
        A={x for x in range(1<<p) if x.bit_count()>2}
        C={x for x in range(1<<p) if x.bit_count()<2}
        A.update(x for j,x in enumerate(layer) if u>>j&1)
        C.update(x for j,x in enumerate(layer) if v>>j&1)
        assert bool(A&C)==bool(u&v)
        for lit in (-4,-3,-2,-1,1,2,3,4):
            assert all(any(val(x,lit) for x in side) for side in (A,C))
        cases+=1
    print('Middle-layer compatibility comparisons',cases)


def check_updates():
    rng=Random(116)
    n=5
    def clause(w):
        return tuple(rng.choice((-1,1))*rng.randint(1,w) for j in range(rng.randint(1,3)))
    cs=[clause(n) for _ in range(11)]
    table=Table(n,cs)
    count=0
    for j in range(120):
        i=rng.randrange(len(cs))
        cs[i]=clause(n)
        table.replace(i,cs[i])
        ms=models(n,cs)
        assert table.tree[1]==sum(1<<v for v in ms)
        for _ in range(25):
            group=[clause(n+2) for _ in range(2)]
            assert table.violates(group)==any(
                all(any(val(a,l) for l in c) for c in cs) and
                any(not any(val(a,l) for l in c) for c in group)
                for a in range(1<<(n+2)))
            count+=1
    print('Edits and subsequent exact group checks',120,count)


if __name__=='__main__':
    n,B=read_dimacs('example.cnf')
    total=check_compile(n,B)
    small=[(),(1,),(-1,),(2,),(-2,),(1,-2),(-1,2),(1,2),(-1,-2)]
    for pair in it.combinations(small,2):
        total+=check_compile(2,pair)
    total+=check_compile(2,[])
    total+=check_compile(3,[(1,2,3),(-1,2,-3),(1,-1,2)])
    print('Selector pin checks by DPLL vs enumeration and bitsets',total)
    check_local()
    check_updates()
    check_middle()
    check_costs()

def check_controls():
    tests=0
    for a in range(1,5):
        p=2*a+1
        middle={j for j in range(1<<p) if j.bit_count()==a}
        touched=set()
        for pattern in it.product((0,1,2), repeat=p):
            largest=sum((bit!=0)<<i for i,bit in enumerate(pattern))
            if largest.bit_count()==a:
                touched.add(largest)
            tests+=1
        assert touched==middle
    print('Hidden-boundary patterns',tests)
    D=5
    cols=[0]*comb(D,3)
    triples=list(it.combinations(range(1,D+1),3))
    for v in range(1<<D):
        clauses=[]
        for j in range(1,D+1):
            c=D+j
            clauses.extend([(-c,),(-j,-c if v>>(j-1)&1 else c)])
        engine=Table(2*D,clauses)
        for i,t in enumerate(triples):
            exists=engine.witness(t) is not None
            assert exists==all(val(v,l) for l in t)
            cols[i]|=int(exists)<<v
    assert rank(cols)==len(triples)
    print('Independent positive triple columns',len(triples))

if __name__=='__main__':
    check_controls()
