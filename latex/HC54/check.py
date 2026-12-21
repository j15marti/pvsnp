"""Finite controls for HC54. Python 3, no dependencies."""
from itertools import product
from fractions import Fraction as F
from math import prod, exp
def bit(x,i):
    return (x>>i)&1

# D is uniform. For every tuple and position compute joint probability
# under uniform choice among marked positions and compare with the
# corresponding coefficient for a uniform position with active law Q.
cases=0
for k in range(1,6):
    for q in (F(0),F(1,3),F(1,2),F(1)):
        delta=F(1,4)
        for x in range(1<<k):
            weights=[F(0)]*k
            for mask in range(1,1<<k):
                count=mask.bit_count()
                if 8*count < k*delta:
                    continue
                law=[q if bit(x,i) else 1-q for i in range(k)]
                mass=prod(delta*p if bit(mask,i) else F(1,2)-delta*p
                          for i,p in enumerate(law))
                for i in range(k):
                    if bit(mask,i):
                        weights[i]+=mass/count
            for i,v in enumerate(weights):
                assert v<=8*law[i]*F(1,2)**(k-1)/k
                cases+=1
print(cases,"selection coefficients")
# Reconvergent binary gates with correlated cut outputs.
tests=0
for k in range(1,9):
    for a,b in product((0,1),repeat=2):
        real=[a&b]
        for j in range(1,k):
            real.append(real[-1] ^ (a if j%2 else b))
        def valid(v):
            return v[0]==(a&b) and all(v[j]==(v[j-1]^(a if j%2 else b))
                                         for j in range(1,k))
        full=[v for v in product((0,1),repeat=k) if valid(v)]
        assert full==[tuple(real)]
        for n in range(k+1):
            keep=[v for v in product((0,1),repeat=k) if sum(v)<=n]
            y=any(v[-1] and valid(v) for v in keep)
            assert int(y!=real[-1])<=int(tuple(real) not in keep)
            tests+=1
print(tests,"transcript comparisons")
for h in range(2,101):
    assert exp(-49*2*(h+1)/128)<2**(-h-1)
print("99 tail checks. Hypothesis Z is open.")
