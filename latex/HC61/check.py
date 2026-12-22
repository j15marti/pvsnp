"""Exact finite checks for HC61. Python 3 standard library, no external packages."""
from itertools import product, combinations
from fractions import Fraction as F

BITS = (0, 1)
PAIRS = list(product(BITS, repeat=2))
STATES = [(), (0,), (1,), (0,1)]

def value(table, x, y):
    return (table >> (2*x+y)) & 1

def local_ok(table, left, right, claims):
    return all(1-value(table,a,b) not in claims or
               1-a in left or 1-b in right for a,b in PAIRS)

def check_claims():
    n = 0
    for table in range(16):
        for left,right,claims in product(STATES, repeat=3):
            # All pairs still possible given the child claims.
            possible = [(a,b) for a,b in PAIRS
                        if all(x == a for x in left) and all(y == b for y in right)]
            forced = all(value(table,a,b) == d for a,b in possible for d in claims)
            assert local_ok(table,left,right,claims) == forced
            n += 1
    return n

def gf2_rank(rows):
    pivots = {}
    for w in rows:
        while w:
            i = w.bit_length()-1
            if i in pivots:
                w ^= pivots[i]
            else:
                pivots[i] = w
                break
    return len(pivots)

def check_polynomials():
    n = 0
    for r in range(1,5):
        size = 1 << r
        for h in range(1, size+1):
            degree = h.bit_length()-1
            monomials = [j for j in range(size) if bin(j).count('1')<=degree]
            rows = [sum(1<<i for i,j in enumerate(monomials) if x&j == j)
                    for x in range(size)]
            for subset in combinations(rows,h):
                assert gf2_rank(subset) == h
                n += 1
    return n

def minimal_pairs(table,target):
    # Local justifications for forcing a requested Boolean value.
    out = []
    for a,b in product((None,0,1),repeat=2):
        demands=frozenset((i,t) for i,t in enumerate((a,b)) if t is not None)
        if all(value(table,x,y)==target for x,y in PAIRS
               if all((x,y)[i]==v for i,v in demands)):
            out.append(demands)
    return [s for s in out if not any(u<s for u in out)]

def build_traces(gates, root, target, budget):
    # Indices are topological. Negative indices are input terminals.
    out=[]
    def visit(pending, cost):
        nonlocal out
        if cost>budget:
            return
        i=max(pending,default=-1)
        if i<0:
            out.append((pending,cost))
            return
        d=pending[i]
        table,l,r=gates[i]
        options=minimal_pairs(table,d)
        for opt in options:
            after=dict(pending)
            del after[i]
            for port,v in opt:
                name=(l,r)[port]
                if after.get(name,v)!=v:
                    break
                after[name]=v
            else:
                visit(after,cost+(len(options)-1).bit_length())
    visit({root:target},0)
    assert sum(F(1,2**c) for _,c in out)<=1
    assert len(out)<=2**budget
    return out

def check_sharing():
    n=0
    # Shared lower gate, two distinct parents, reconverging root.
    for lower,upper in product(range(16),repeat=2):
        gates=[(lower,-1,-2),(8,0,-3),(14,0,-3),(upper,1,2)]
        for budget in (0,1,2,4):
            choices=[build_traces(gates,3,d,budget) for d in BITS]
            for row in product(BITS,repeat=3):
                vals={-i-1:v for i,v in enumerate(row)}
                for i,(table,l,r) in enumerate(gates):
                    vals[i]=value(table,vals[l],vals[r])
                active=[d for d in BITS if any(all(vals[name]==v for name,v in a.items())
                        for a,_ in choices[d])]
                assert active in ([],[vals[3]])
                if budget>=4:
                    assert active==[vals[3]]
                n+=1
    # Two ports, one physical input. A single demand is charged.
    assert build_traces([(8,-1,-1)],0,1,0)==[({-1:1},0)]
    return n

def check_bound():
    n=0
    for j in range(1,16):
        s=F(j,16)
        for i in range(j+1):
            f=1-F(i,16)
            for k in range(16-j):
                cost=F(k,16)
                assert (1-s)*(f-cost)**2/f >= (1-s-cost)**2
                n+=1
    return n

if __name__=='__main__':
    print('gate cases',check_claims())
    print('polynomial evaluation ranks',check_polynomials())
    print('reconvergent circuit cases',check_sharing())
    print('failure inequalities',check_bound())
