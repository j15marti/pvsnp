"""Optimal adaptive demand costs via independent exhaustive coordinate DP."""
from functools import lru_cache
from itertools import product
from math import comb, inf

def bound(profile,d):
    return sum(sum(comb(f,j) for j in range(min(f,d-r)+1))
               for r,f in enumerate(profile[:d],1))

@lru_cache(None)
def cost(words,d):
    if d<=0: return 0
    if not words[0]: return inf
    best=inf
    for i in range(len(words[0])):
        parts=[tuple(sorted(w[:i]+w[i+1:] for w in words if w[i]==b))
               for b in (0,1)]
        for a,b in (parts,parts[::-1]):
            if a and b: v=cost(a,d)+cost(b,d-1)
            elif a: v=cost(a,d)
            else: v=1+cost(b,d-1)
            best=min(best,v)
    return best

def main():
    for t in range(1,5):
        words=tuple(x+x for x in product(range(2),repeat=t))
        for d in range(1,t+1):
            assert cost(words,d)==bound(list(range(1,t+1)),d)
        print('pairs',t,cost(words,t))
    for t in range(1,4):
        words=[]
        for z,*u in product(range(2),repeat=1+2*t):
            x,w=u[:t],u[t:]
            words.append(tuple([z]+x+w+[a^(z&b) for a,b in zip(x,w)]))
        for d in range(1,t+1):
            lower=bound([max(2,r) for r in range(1,t+1)],d)
            upper=bound([2*r+1 for r in range(1,t+1)],d)
            actual=cost(tuple(words),d)
            assert lower<=actual<=upper
            print('shared',t,d,lower,actual,upper)

if __name__=='__main__':
    main()
