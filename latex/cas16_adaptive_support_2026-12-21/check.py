"""Finite checks for CAS-15/16; no asymptotic or complexity-class claim."""
import itertools
import random
from fractions import Fraction

def transform(a, u, invert=False):
    a = list(a)
    for j in range(u):
        for m in range(1 << u):
            if m & (1 << j):
                a[m] += (-1 if invert else 1) * a[m ^ (1 << j)]
    return a

def combine(a, b, u):
    z1, z2 = transform(a, u), transform(b, u)
    h = transform([x*y for x,y in zip(z1,z2)], u, True)
    assert all(x >= 0 for x in h)
    return tuple(int(x > 0) for x in h)

def brute(a,b,u):
    h = [0]*(1<<u)
    for x,y in itertools.product(range(1<<u), repeat=2):
        if a[x] and b[y]:
            h[x|y] = 1
    return tuple(h)

def least(n, rules, extra):
    reached = set(extra)
    for v in range(n):
        if any(set(p) <= reached for p in rules[v]):
            reached.add(v)
    return reached

def support(mask, rules, positives, forbidden, n):
    marked = {v for v in range(n) if mask>>v&1}
    return (bool(marked & forbidden) and
            all(v in positives or any(set(p) <= marked for p in rules[v])
                for v in marked))

def path(n, rules, target, selector, d, a):
    pins={}
    for i in range(d):
        v=selector(i,a & ((1<<i)-1))
        val=(a>>i)&1
        if v in pins and pins[v]!=val: return True
        pins[v]=val
    positives={v for v,b in pins.items() if b}
    forbidden={target}|{v for v,b in pins.items() if not b}
    return any(support(m,rules,positives,forbidden,n) for m in range(1<<n))

def main():
    pairs=0
    u=3
    families=list(itertools.product((0,1), repeat=1<<u))
    for a,b in itertools.product(families,repeat=2):
        assert combine(a,b,u)==brute(a,b,u)
        pairs+=1
    rng=random.Random(1615)
    cases=0
    adaptive=0
    for _ in range(300):
        n=rng.randrange(1,8)
        rules=[]
        for v in range(n):
            pool=[()]+[(i,) for i in range(v)]+list(itertools.combinations(range(v),2))
            rules.append([p for p in pool if rng.random()<.2])
        positives={v for v in range(n) if rng.random()<.2}
        forbidden={v for v in range(n) if rng.random()<.25}
        actual=least(n,rules,positives)
        got=any(support(m,rules,positives,forbidden,n) for m in range(1<<n))
        assert got==bool(actual&forbidden)
        cases+=1
        t=rng.randrange(n)
        d=rng.randrange(5)
        tree={(i,a):rng.randrange(n) for i in range(d) for a in range(1<<i)}
        selector=lambda i,a:tree[i,a]
        got=all(path(n,rules,t,selector,d,a) for a in range(1<<d))
        assert got==(t in least(n,rules,set()))
        adaptive+=1
    c=Fraction(13,10)
    beta=((c+2)/c**2-c)/2
    assert beta>Fraction(3,10)
    print("Exhaustive cover-family joins:", pairs)
    print("Random support vs least-model decisions:", cases)
    print("Random adaptive split equivalences:", adaptive)
    print("FLMV beta(1.3):", beta, float(beta), "margin:", beta-Fraction(3,10))

if __name__=="__main__":
    main()
