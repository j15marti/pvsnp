"""Finite mechanism checks for CL60-64. These do not test asymptotic constants."""
from itertools import product
from fractions import Fraction as F

# Each of three events is any Boolean table on an adjacent pair of bits.
# The triangle has fractional matching weights 1/2.
triangle = 0
for a,b,c in product(range(16), repeat=3):
    hits = sum(((a >> (2*x+y)) & (b >> (2*y+z)) & (c >> (2*z+x))) & 1
               for x,y,z in product(range(2),repeat=3))
    assert hits**2 <= a.bit_count()*b.bit_count()*c.bit_count()
    triangle += 1

# One shared pin, three private banks of length three.
# An allowed toy image uses the first two ordered private positions.
# The shared pin supplies an additional way to accept.
def address(x, i, w):
    s = 0
    for j in range(i):
        a = (x >> (1+3*j)) & 7
        first = (a >> (2 if s else 0)) & 1
        second = (a >> 1) & 1
        s = (s & first) ^ (w[j] & second)
    return s

def image(x,i,w):
    return (6 if address(x,i,w) else 3) << (1+3*i)

def accepts(x):
    return (x & 1) or any((x & image(x,i,w)) == image(x,i,w)
                          for i in range(3) for w in product(range(2),repeat=i))

cases = 0
for r in range(1024):
    masks = []
    for i in range(3):
        for w in product(range(2),repeat=i):
            mask = image(r,i,w)
            assert address(r,i,w) == address(r|mask,i,w)
            assert accepts(r|mask)
            cases += 1
        masks.append(mask)
    assert sum(masks) == (masks[0]|masks[1]|masks[2])
    assert not (sum(masks)&1)

# Exact thinning and joint probability for all conditioning patterns on 4 bits.
checks = 0
for beta in (F(1,16),F(1,8),F(1,4)):
    rho = (F(1,2)-beta)/(1-beta)
    theta = 2*rho
    def mass(x,t):
        return t**x.bit_count()*(1-t)**(4-x.bit_count())
    for y,h in product(range(16),repeat=2):
        if h & ~y:
            continue
        val = sum(mass(r,rho)*mass(z,beta) for r,z in product(range(16),repeat=2)
                  if (r|z)==y and (r&h)==h)
        assert val == theta**h.bit_count()/16
        checks += 1
# Repetition control for the all-zero rejection event.
for p in range(2,9):
    assert sum(all(x==0 for _ in range(p)) for x in range(1<<p)) == 1
print(triangle, "triangle tests,", cases, "address tests,", checks,
      "thinning tests and 7 repetition controls passed")

