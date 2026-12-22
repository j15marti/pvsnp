"""Finite checks of CL46 constants, CL47 deletion loss and CL49 scales.
No simulation of an unrestricted circuit lower bound."""
from fractions import Fraction as F
from itertools import product

delta = F(1, 2048)
eps = F(1, 32768)
lam = F(1, 2**24)
assert (1-delta)/(1+delta) < 1-eps
assert 2*F(1, 2**20) < eps
assert lam*2**30/16 == 4
assert F(1,4)-2*F(1,16) == F(1,8)
for j in range(2, 101):
    assert F(j,2**j-1) <= F(2,3)
for t in range(3,101):
    q = F(1,t)
    r = q/(1-q)
    def score(x,y):
        return x*(1-y)-r*(1-x)*y
    for z,w in product([0,delta,delta/2], repeat=2):
        v = (1+z-w)/2
        assert score(q,v)==q*(w-z)
        assert F(49,100) <= 1-v+r*v <= 1
    for x,y,i,h in product([0,1],repeat=4):
        assert abs(score(x,y)-score(i,h)) <= abs(x-i)+(i+r)*abs(y-h)
        assert abs(score(x,y)-score(i,h)) <= 2
print("Exact rational checks passed.")
print("s, ratio of us^2 to u^(3/2)/s for u=2^s")
for s in (32,64,128,256):
    print(s,F(s**3,2**(s//2)))
