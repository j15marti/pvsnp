"""Finite checks for scalar_query.md. Run python3 -I research/check_scalar_query.py."""
from fractions import Fraction
from itertools import product
from collections import Counter
from random import Random

rng = Random(3851)


def parity(x):
    return x.bit_count() & 1


def rank(xs):
    piv = {}
    for x in xs:
        while x:
            j = x.bit_length()
            if j not in piv:
                piv[j] = x
                break
            x ^= piv[j]
    return len(piv)


def mul(a, p):
    z = 0
    while p:
        if p & 1:
            z ^= a
        p >>= 1
        a <<= 1
    return z


def decision_checks():
    n, m, k = 3, 2, 2
    c = n+m-1
    count = 0
    for a,p,j,banks in product(range(1<<n),range(1<<m),range(1<<k),range(1<<(k*c))):
        d = 0
        for i in range(k):
            if j>>i & 1:
                d ^= (banks>>(c*i)) & ((1<<c)-1)
        q = parity(d & mul(a,p))
        assert q == parity(sum(parity(a & (d>>h))<<h for h in range(m)) & p)
        for w in (0,1):
            s,t = w^parity(a&d),w^parity(a&(d>>1))
            for h in range(2):
                for i in range(n):
                    x,y = (a>>i)&1, (d>>(i+h))&1
                    u,v = x^s,y^t
                    assert (u*v)^(u*t)^(s*v)^(s*t) == x*y
        count += 1
    print("Bank/shift and feedback cases", count)
    for m in range(2,34):
        c = 2*m
        coeff = mul(1+(1<<m),(1<<m)-1)
        assert coeff == (1<<c)-1
        for k in (1,2,5):
            row = sum(coeff<<(i*c) for i in range(k))
            assert all(parity(row & (1<<j)) for j in range(k*c))
    print("All-sensitive layouts", 32*3)


def eval_circuit(gates,out,z,u,s):
    values = z | (u<<s)
    for i,(a,b) in enumerate(gates):
        if a is not None:
            values |= (parity(values&a) & parity(values&b)) << (s+3+i)
    return parity(values&out), values


def leaves(gates,out,s):
    # Coordinates: s bank inputs, two core inputs and one, AND labels.
    def rec(gs,ans,bank,remaining,d):
        for i,(a,b) in enumerate(gs):
            if a is None or not (a|b)&remaining:
                continue
            if not a&remaining:
                a,b = b,a
            bit = (a&remaining)&-(a&remaining)
            label = 1<<(s+3+i)
            for reply in (0,1):
                replacement = (a^bit) ^ (reply<<(s+2))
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
                yield from rec(new,sub(ans),list(map(sub,bank)),remaining^bit,d+1)
            return
        yield gs,ans,bank,remaining,d
    yield from rec(gates,out,[1<<i for i in range(s)],(1<<s)-1,0)


def pivot_checks():
    checks = 0
    for _ in range(240):
        s = rng.randrange(1,7)
        g = rng.randrange(1,9)
        gates = [(rng.getrandbits(s+3+i),rng.getrandbits(s+3+i)) for i in range(g)]
        out = rng.getrandbits(s+3+g)
        seen = [Counter() for _ in range(4)]
        for gs,ans,bank,remaining,d in leaves(gates,out,s):
            assert sum(a is None for a,b in gs)==d==s-remaining.bit_count()
            assert rank(row&remaining for row in bank)==remaining.bit_count()
            assert all(a is None or not ((a|b)&remaining) for a,b in gs)
            for pin in range(4):
                base = None
                for z in range(1<<s):
                    if z&~remaining:
                        continue
                    pred,values = eval_circuit(gs,ans,z,pin|4,s)
                    full = sum(parity(row&values)<<i for i,row in enumerate(bank))
                    if base is None:
                        base = full
                    assert full^base == sum(parity(row&z)<<i for i,row in enumerate(bank))
                    assert pred == eval_circuit(gates,out,full,pin|4,s)[0]
                    seen[pin][full] += 1
                    checks += 1
        for counter in seen:
            assert len(counter)==1<<s and max(counter.values())==1
    print("Pivot endpoint checks on 240 circuits",checks)


def soundness_checks():
    # Conditional one-sided acceptance: allow arbitrary affine intercepts.
    count = 0
    for d in range(1,5):
        for actual,pred,b,r in product(range(1<<d),range(1<<d),range(2),range(2)):
            answers = [(parity(z & actual)^b,parity(z & pred)^r) for z in range(1<<d)]
            if any(y and not x for x,y in answers):
                continue
            if any(y for x,y in answers):
                assert actual == 0 or actual == pred
            if pred:
                assert sum(y for x,y in answers)*2 == 1<<d
            count += 1
    print("Sound affine pairs", count)


def slope_checks():
    for d,limit in [(5,Fraction(15,64)),(8,Fraction(47,512))]:
        n,m = 5,4
        c = n+m-1
        dist = Counter(mul(a,p) for a,p in product(range(1<<n),range(1<<m)))
        for _ in range(48):
            basis = []
            while len(basis)<d:
                row = rng.getrandbits(c)
                if rank(basis+[row])>len(basis):
                    basis.append(row)
            projected = Counter()
            for value,num in dist.items():
                projected[sum(parity(value&row)<<i for i,row in enumerate(basis))]+=num
            assert Fraction(max(projected.values()),1<<(n+m))<=limit
    print("Projected slope distributions",96)
    assert Fraction(1,4)+Fraction(3,4)*Fraction(47,512)==Fraction(653,2048)
    for k in range(2,7):
        c = 9
        for _ in range(20):
            size = c+7*(k-1)+1
            w = []
            while len(w)<size:
                row = rng.getrandbits(k*c)
                if rank(w+[row])>len(w):
                    w.append(row)
            low = []
            for j in range(1<<k):
                projected = []
                for row in w:
                    value = 0
                    for i in range(k):
                        if j>>i & 1:
                            value ^= (row>>(c*i))&((1<<c)-1)
                    projected.append(value)
                if rank(projected)<=7:
                    low.append(j)
            assert rank(low)<=k-2
    print("Selector-space checks",100)


if __name__ == '__main__':
    decision_checks()
    pivot_checks()
    soundness_checks()
    slope_checks()
