"""Exact finite checks for CL56. No asymptotic claims are tested here."""
from fractions import Fraction as F
from itertools import product

def prob(x, n, r):
    return r**x.bit_count() * (1-r)**(n-x.bit_count())

n = 4
sets = range(1 << n)
events = []
for code in range(1 << len(sets)):
    family = [x for x in sets if code >> x & 1]
    if all(x & y != x or y in family for x in family for y in sets):
        events.append(family)
assert len(events) == 168
checks = 0
for beta in (F(1,16), F(1,8), F(1,4), F(1,3)):
    rho = (F(1,2)-beta)/(1-beta)
    theta = 2*rho
    assert 1/theta == (1-beta)/(1-2*beta)
    joint = {(y,r):F(0) for y,r in product(sets, repeat=2)}
    for r,z in product(sets, repeat=2):
        joint[r|z,r] += prob(r,n,rho)*prob(z,n,beta)
    for y in sets:
        assert sum(joint[y,r] for r in sets) == F(1,2**n)
        for r in sets:
            expected = prob(r,y.bit_count(),theta) if r & y == r else 0
            assert joint[y,r]*2**n == expected
        for event in events:
            cost = min((r.bit_count() for r in event if r & y == r),default=n+1)
            covered = sum(joint[y,r] for r in event)*2**n
            for t in range(n+1):
                assert covered >= theta**t * int(cost <= t)
                checks += 1
print(len(events), "upward families,", checks, "conditional coverage checks passed")

