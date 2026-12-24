"""Exhaust all nonempty depth <= 3 live trees and all predictors."""
from itertools import product
from math import inf, comb

def dp(words, h):
    if not h:
        return 0, [0, inf]
    children = [dp({w[1:] for w in words if w[0] == b}, h-1)
                for b in "01" if any(w[0] == b for w in words)]
    r, a = children[0]
    if len(children) == 1:
        return r, [0]+[min(a[d], 1+a[d-1]) for d in range(1,h+1)]+[inf]
    s, b = children[1]
    return max(r,s)+(r == s), [0]+[min(a[d]+b[d-1], b[d]+a[d-1])
                                    for d in range(1,h+1)]+[inf]

def brute(words,h):
    live = {w[:i] for w in words for i in range(h+1)}
    nodes = sorted(p for p in live if len(p)<h)
    costs = [inf]*(h+2)
    for bits in product("01",repeat=len(nodes)):
        f = dict(zip(nodes,bits))
        e = sum(p+f[p] not in live for p in nodes)
        distance = min(sum(f[w[:i]] != w[i] for i in range(h)) for w in words)
        for d in range(distance+1):
            costs[d] = min(costs[d],e)
    return costs

def main():
    count = 0
    for h in range(4):
        leaves = [''.join(w) for w in product("01",repeat=h)]
        for mask in range(1,1<<len(leaves)):
            words = {w for i,w in enumerate(leaves) if mask>>i & 1}
            r,c = dp(words,h)
            assert c == brute(words,h)
            assert max(i for i,x in enumerate(c) if x<inf) == h-r
            count += 1
    print(count, "trees passed")
    for t in range(9):
        for s in range(9):
            words = {''.join(w)+'0'*s for w in product('01',repeat=t)}
            _,c = dp(words,t+s)
            for d in range(s+1):
                assert c[d] == sum(comb(t,j)*(d-j) for j in range(min(t+1,d)))
    print("81 free-prefix families passed")

if __name__ == "__main__":
    main()
