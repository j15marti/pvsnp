"""Exact controls for the score, stopping bound and coordinate strategy."""
from fractions import Fraction as F
from itertools import product
def cross(n,t,R):
    # Choose the best per-round action adaptively, including abstention.
    # Each action satisfies win <= loss/R.
    v={x:F(x>=t) for x in range(-n,n+1)}
    for step in range(n,0,-1):
        actions=[(F(a,20),F(b,20)) for a in range(21)
                 for b in range(21-a) if R*a<=b]
        v={x:max([v[x]]+[w*v[x+1]+l*v[x-1]+(1-w-l)*v[x]
                         for w,l in actions]) if x<t else F(1)
           for x in range(1-step,step)}
    return v[0]
count=0
for R in (2,3,4,5,9):
    for n in range(1,9):
        for t in range(1,n+1):
            assert cross(n,t,R)<=F(1,R**t)
            count+=1
print(count,"adaptive crossing bounds")
count=0
for p in range(2,5):
    for x,y in product(range(1<<p),repeat=2):
        wins=(x & ~y).bit_count()
        for t in (1,2,3):
            successes=sum(all((x & ~y)>>i & 1 for i in choices)
                         for choices in product(range(p),repeat=t))
            assert F(successes,p**t)==F(wins,p)**t
            count+=1
print(count,"coordinate probabilities")
