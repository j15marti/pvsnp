"""Exhaustive small checks. Python 3.10+, no third-party packages."""
from itertools import combinations
from math import comb
import csv

def sizes(n, cap):
    length = 1 << n
    mask = (1 << length) - 1
    init = frozenset({0, mask} | {sum(1 << x for x in range(length) if x >> i & 1)
                                  for i in range(n)})
    cost, states = dict.fromkeys(init, 0), {init}
    for depth in range(1, cap + 1):
        new = set()
        for q in states:
            gates = ({mask ^ a for a in q} | {a & b for a,b in combinations(q,2)}
                     | {a | b for a,b in combinations(q,2)})
            for g in gates - q:
                cost.setdefault(g, depth)
                if depth < cap:
                    new.add(q | {g})
        states = new
    return cost

def cover(f, candidates, n, r):
    errors = [f ^ g for g in candidates]
    return min((h.bit_count() for h in range(1 << (1 << n))
                if all((h & e).bit_count() >= r for e in errors)), default=None)

def wrappers():
    a, b = sizes(2, 4), sizes(3, 5)
    rows = []
    for f in range(1,15):
        for budget in range(1,5):
            for r in range(1,5):
                for mode, g in [('OR',f | 240),('AND', f << 4)]:
                    t = cover(f, [z for z in a if a[z]<budget], 2, r)
                    u = cover(g, [z for z in b if b[z]<budget+1], 3, r)
                    assert b[g] == a[f]+1
                    if t is None: assert u is None
                    else:
                        assert t <= u <= t+r
                        if budget==a[f]: assert u==t+r
                    rows.append([f,mode,budget,r,a[f],b[g],t,u])
    with open('ledger.csv','w',newline='') as fd:
        w = csv.writer(fd)
        w.writerow(['core_mask','wrapper','strict_gate_budget','errors','core_size',
                    'wrapped_size','core_cover_blank_infinite','wrapped_cover_blank_infinite'])
        w.writerows(rows)
    print('wrapper cases',len(rows),'finite',sum(z[-1]!=None for z in rows))

def online():
    # Exact counts for a tiny class. Branch over every next unused address.
    family = [0,255,170,204,240]
    L, r = 8,2
    def volume(k,d):
        return sum(comb(k,i) for i in range(min(d,k)+1))
    assert 2*len(family)*volume(L,r-1)<2**L
    def walk(left, mistakes):
        if not left:
            assert min(mistakes)>=r
            return 1
        count=0
        for x in sorted(left):
            opts=[]
            for y in (0,1):
                m=[a+(((f>>x)&1)!=y) for a,f in zip(mistakes,family)]
                opts.append((sum(volume(len(left)-1,r-1-a) for a in m),y,m))
            count+=walk(left-{x},min(opts)[2])
        return count
    print('online paths',walk(set(range(L)),[0]*len(family)))
if __name__=='__main__':
    wrappers()
    online()
