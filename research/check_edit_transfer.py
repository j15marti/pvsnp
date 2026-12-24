"""Exhaust b=1,r=1 graphs, toggles and threshold witnesses. Sample larger cases."""
from itertools import combinations
from random import Random

def edges(vertices):
    return set(combinations(sorted(vertices), 2))

def center(g,b,r):
    t=2*r+1
    return {(x,y) for x,y in edges(range(3*(b*t+r)))
            if y>=3*b*t or x//t==y//t or (x//t,y//t) in g}

def repair(w,h):
    return set(w)-{x for x,y in edges(w)-h}

def check(g,b,r,h,witnesses):
    t=2*r+1
    c=center(g,b,r)
    assert len(c^h)<=r
    decoded={(i,j) for i,j in edges(range(3*b))
             if 2*sum((i*t+x,j*t+y) in h for x in range(t)
                      for y in range(t))>t*t}
    assert decoded==g
    for w in witnesses:
        if edges(w)<=h:
            s=repair({x for x in w if x<3*b*t},c)
            p={x//t for x in s}
            assert len(p)>=2*b and edges(p)<=g
    for p in combinations(range(3*b),2*b):
        if edges(p)<=g:
            lift={x for x in range(3*(b*t+r)) if x>=3*b*t or x//t in p}
            w=repair(lift,h)
            assert len(w)>=2*(b*t+r) and edges(w)<=h
            s=repair({x for x in w if x<3*b*t},c)
            assert {x//t for x in s}==set(p)

if __name__=='__main__':
    base=sorted(edges(range(3)))
    count=0
    for mask in range(8):
        g={e for i,e in enumerate(base) if mask>>i&1}
        for flips in [set()]+[{e} for e in edges(range(12))]:
            check(g,1,1,center(g,1,1)^flips,combinations(range(12),8))
            count+=1
    rng=Random(7)
    for _ in range(100):
        b,r=rng.randint(2,4),rng.randint(0,4)
        g=edges(range(2*b))|{e for e in edges(range(3*b)) if rng.randrange(2)}
        pool=sorted(edges(range(3*(b*(2*r+1)+r))))
        check(g,b,r,center(g,b,r)^set(rng.sample(pool,r)),[])
    print(count,'exhaustive graph/edit cases and 100 sampled cases passed')

    for b in range(1,6):
        r=b
        t=2*b+1
        u=3*b*t
        for p in combinations(range(3*b),2*b):
            h=center(edges(p),b,r)^{(i*t,u) for i in range(3*b) if i not in p}
            decoded={i for i in range(3*b) if (i*t,u) in h}
            assert decoded==set(p)
            assert edges({x for x in range(u+3*b) if x>=u or x//t in decoded})<=h
    print('marker channel passed')
