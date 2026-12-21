"""Numerical margin checks only. Run with Python 3."""
from math import exp, log1p, log2, ceil
for h in range(2,31):
    eta=2**(-h)
    w=8<<h
    for t in (1,2,3,7,32,1000,10**8):
        assert exp(-2*(h+1))<eta
        assert exp(w*log1p(-eta/2)) < 1/16
        assert exp(-exp(w*log1p(eta/2))) < 1/16
        L=ceil(log2(4*t))|1
        assert 2**(-L)<=1/(4*t)
print("203 parameter checks passed")
