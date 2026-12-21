"""Small exact checks for local rigidity. Run with Python 3.10 or later."""
from itertools import permutations, product, combinations
from math import factorial
from collections import Counter
from fractions import Fraction

def blocks(S,b):
    return all(len(A)==b and all(S[j]==A for j in A) for A in S)

def order_hist(S):
    n=len(S)
    h=Counter()
    for p in permutations(range(n)):
        seen=set()
        k=0
        for i in p:
            seen.add(i)
            k+=S[i]<=seen
        h[k]+=1
    return h

def check_graphs():
    n=4
    count=regular=0
    for masks in product(range(1<<n),repeat=n):
        if not all(m>>i&1 for i,m in enumerate(masks)):continue
        S=[{j for j in range(n) if m>>j&1} for m in masks]
        if sum(map(len,S))>8:continue
        count+=1
        h=order_hist(S)
        w=Fraction(sum(v*(1<<k) for k,v in h.items()),factorial(n))
        if blocks(S,2):
            regular+=1
            assert w==4
        else:assert w>=4*(1+Fraction(1,16*n**3))
    print('graphs',count,'partitions',regular)

def small_decoders():
    # All one-probe decoders on four bits, constants included.
    # A rule gives the probe address and its two possible responses.
    n=4; total=0
    for rules in product(*[[(j,d) for j in range(n) if i!=j for d in range(4)] for i in range(n)]):
        total+=1
        S=[{i,j} for i,(j,_) in enumerate(rules)]
        C={y for y in range(16) if all(((y>>i)&1)==((d>>((y>>j)&1))&1) for i,(j,d) in enumerate(rules))}
        assert len(C)<=4
        if len(C)==4:
            assert blocks(S,2)
            for y in C:
                for i,(j,_) in enumerate(rules):assert (y^(1<<i)^(1<<j)) in C
    print('one-probe decoders',total)

def adaptive():
    # Eight input bits, two adaptive probes per target. Check exact reveal mass.
    n=8
    orders=list(permutations(range(n)))
    def trace(y,i):
        j=(i+1)%n; k=(i+2+((y>>j)&1))%n
        return {i,j,k}, ((y>>j)^(y>>k))&1
    traces=[[trace(y,i) for i in range(n)] for y in range(1<<n)]
    for p in orders[::157]:
        mass=0
        for y,row in enumerate(traces):
            k=0;seen=set()
            for i in p:
                seen.add(i)
                A,g=row[i]
                if A<=seen:
                    if g != (y>>i)&1:break
                    k+=1
            else:mass+=1<<k
        assert mass==1<<n
    print('adaptive reveal orders',len(orders[::157]))

def sharp():
    # Delete one even parity vector from a single advice class.
    for b in (2,3,4):
        n=b*b; mask=(1<<b)-1
        def parity(y):
            return tuple(((y>>(j*b))&mask).bit_count()%2 for j in range(b))
        T={y for y in range(1<<n) if not any(parity(y)) and y}
        bad={y for y in T if any(y^(1<<i)^(1<<j) not in T for g in range(b) for i,j in combinations(range(g*b,(g+1)*b),2))}
        assert len(bad)==b*b*(b-1)//2
        print('b',b,'one hole, broken neighbors',len(bad))

if __name__=='__main__':
    check_graphs()
    small_decoders()
    adaptive()
    sharp()
