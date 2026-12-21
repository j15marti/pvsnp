"""HC52 finite arithmetic and repeated-query controls. Python 3."""
from math import ceil, log, exp
from itertools import product
for b in range(2, 18):
    for t in (1, 2, 7, 100, 2**20):
        eta = 2.0**(-b)
        delta = 1/(4*t)
        k = 8*t*(b+1)
        assert (1-delta)**k < eta
        m = ceil(8*eta**(-2)*log(4*t)) | 1
        assert exp(-m*eta**2/8) <= delta*(1+1e-12)
        assert 2*t*delta == 0.5
for a,b in product((0,1), repeat=2):
    assert (a^a)==0
    assert sum(x^y for x,y in product((a,b),repeat=2)) == 2*(a!=b)
print("80 parameter cases and 4 repeated-query controls passed")
