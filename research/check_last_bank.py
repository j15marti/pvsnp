"""Finite diagnostics for last_bank.md. Use python3 -I research/check_last_bank.py."""
from fractions import Fraction
from itertools import product
from random import Random

rng = Random(3857)


def parity(x):
    return x.bit_count() & 1


def rank(rows):
    piv = {}
    for x in rows:
        while x:
            j = x.bit_length()
            if j not in piv:
                piv[j] = x
                break
            x ^= piv[j]
    return len(piv)


def poly(x,y):
    z = 0
    while x:
        if x & 1:
            z ^= y
        x >>= 1
        y <<= 1
    return z


def mul(x,y,c):
    if c == 1:
        return x & y
    h = c//2
    mask = (1<<h)-1
    a,b = x&mask,x>>h
    d,e = y&mask,y>>h
    be = mul(b,e,h)
    # theta is the highest basis vector at each stage.
    low = mul(a,d,h)^mul(be,1<<(h-1),h)
    high = mul(a,e,h)^mul(b,d,h)^be
    return low | (high<<h)


def field_checks():
    c,m,n = 4,2,3
    cases = 0
    for z0,z1 in product(range(16),repeat=2):
        if not (z0 or z1):
            continue
        def f(x):
            return mul(z0,x,c)^mul(z1,mul(x,x,c),c)
        columns = [f(1<<i) for i in range(c)]
        assert rank(columns) >= (3 if z1 else 4)
        left = [sum(columns[i+j]<<(c*j) for j in range(m)) for i in range(n)]
        right = [sum(columns[i+j]<<(c*i) for i in range(n)) for j in range(m)]
        assert rank(left)==n and rank(right)==m
        cases += 1
    print("Nonzero field directions and three contractions", cases)
    for c in (2,4,8,16):
        elems = range(1,1<<c) if c<=8 else [rng.randrange(1,1<<c) for _ in range(24)]
        for x in elems:
            assert rank(mul(x,1<<i,c) for i in range(c)) == c
        ones = (1<<c)-1
        for i in range(c):
            assert parity(ones & (ones^(1<<i))) != parity(ones)
    print("Field tower and joint sensitivity passed")
    total = sum((-1)**parity(j & mul(z,poly(a,p),4))
                for j,z,a,p in product(range(16),range(16),range(8),range(4)))
    assert Fraction(total,8192).denominator == 512
    print("Field scalar denominator", Fraction(total,8192).denominator)


def pivot_leaves(gates,out,s,d):
    # Low s bits are b,z. Next s bits are the core bit and J, then constant one.
    one = 1<<(2*s)
    def rec(gs,ans,bank,rem,depth):
        for i,(a,b) in enumerate(gs):
            if depth == d:
                break
            if a is None or not (a|b)&rem:
                continue
            if not a&rem:
                a,b = b,a
            bit = (a&rem)&-(a&rem)
            label = 1<<(2*s+1+i)
            for reply in (0,1):
                replacement = (a^bit) ^ (reply*one)
                def sub(x):
                    if x is None:
                        return None
                    if x&label:
                        x ^= label
                        if reply:
                            x ^= b
                    if x&bit:
                        x ^= bit^replacement
                    return x
                new = [(None,None) if t==i else (sub(l),sub(r))
                       for t,(l,r) in enumerate(gs)]
                yield from rec(new,sub(ans),list(map(sub,bank)),rem^bit,depth+1)
            return
        yield gs,ans,bank,rem,depth
    yield from rec(gates,out,[1<<i for i in range(s)],(1<<s)-1,0)


def evaluate(gs,ans,values,s):
    for i,(a,b) in enumerate(gs):
        if a is not None:
            values |= (parity(values&a)&parity(values&b)) << (2*s+1+i)
    return parity(values&ans),values


def check_conditioning():
    tests = endpoints = 0
    for c in (2,3,4):
        s = c+1
        guard = 1<<s
        one = 1<<(2*s)
        for trial in range(8):
            # Correct scalar on x=1, identically zero on x=0. Mix x into pivots.
            gates = []
            output = 1^one
            for i in range(c):
                a,b = 2<<i, guard<<(i+1)
                if trial:
                    offset = rng.choice((guard,one,guard^one))
                    gates.append((offset,b))
                    output ^= 1<<(2*s+len(gates))
                    a ^= offset
                gates.append((a,b))
                output ^= 1<<(2*s+len(gates))
            gates.append((guard,output))
            output = 1<<(2*s+len(gates))
            for d in range(1,c+1):
                paths = list(pivot_leaves(gates,output,s,d))
                for core in (0,1):
                    accepted = badmass = Fraction()
                    for j in range(1<<c):
                        seen = set()
                        for gs,ans,bank,rem,depth in paths:
                            slope = 1 | j<<1
                            proj = 0
                            for i,row in enumerate(bank):
                                if slope>>i&1:
                                    proj ^= row
                            good = bool(proj&rem)
                            if not good:
                                badmass += Fraction(1,1<<(depth+c))
                            hits = 0
                            for v in range(1<<s):
                                if v&~rem:
                                    continue
                                pins = one | (core<<s) | (j<<(s+1))
                                y,vals = evaluate(gs,ans,v|pins,s)
                                orig = sum(parity(row&vals)<<i for i,row in enumerate(bank))
                                assert orig not in seen
                                seen.add(orig)
                                assert y == evaluate(gates,output,orig|pins,s)[0]
                                assert y == core*(1^parity(orig&slope))
                                if not parity(orig&slope):
                                    hits += 1
                                    if good and depth == d:
                                        accepted += Fraction(y,1<<(2*c))
                                    if good and depth < d:
                                        assert not y
                                endpoints += 1
                            if good:
                                assert hits == 1<<(s-depth-1)
                        assert len(seen)==1<<s
                    assert badmass <= Fraction(1,1<<(c-d+1))
                    assert accepted == core*(1-badmass)
                    assert core or not accepted
                    tests += 1
    print("Conditional pivot tests and endpoints",tests,endpoints)


def direct_sum():
    for k in range(1,5):
        for mode in ('and','or','xor','enabled'):
            total = 0
            bits = k*(3 if mode=='enabled' else 2)
            for x in range(1<<bits):
                qs = ((x & (x>>k)) & ((1<<k)-1))
                value = {'and':int(qs==(1<<k)-1),'or':int(qs!=0),'xor':parity(qs),
                         'enabled':parity(qs & (x>>(2*k)))}[mode]
                total += (-1)**(value^parity(x & ((1<<k)-1)))
            expected = {'and':2*k-1,'or':2*k-1,'xor':k,'enabled':2*k}[mode]
            assert Fraction(total,1<<bits).denominator == 1<<expected
    print("Disjoint composition tests",16)


if __name__ == "__main__":
    field_checks()
    check_conditioning()
    direct_sum()
