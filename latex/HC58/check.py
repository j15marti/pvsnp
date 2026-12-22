"""Finite exact checks for HC58. Run with Python 3."""
from fractions import Fraction as Q
from itertools import product

def check_transfer():
    values = [Q(x, 2) for x in range(-2, 6)]
    count = 0
    for f in product(values, repeat=2):
        for signs in product((-1, 1), repeat=3):
            clauses = [list(zip((0, 1, 0), signs)), [(1, -1)], [(0, 1), (1, 1)]]
            ys = [[sg*(2*f[i]-1) for i, sg in clause] for clause in clauses]
            passes = all(any((f[i] >= Q(1, 2)) == (sg == 1)
                             for i, sg in clause) for clause in clauses)
            for g, k in product(values, (Q(1), Q(4), Q(101))):
                terms = []
                for row in ys:
                    p, rhs, slack = Q(1), Q(0), Q(0)
                    for y in row:
                        rhs += 2*k*(g*p)**2*y
                        slack += k*(g*p*y)**2
                        p *= 1-y
                    terms.append((k*(g*p)**2, rhs, slack))
                cost = sum(t[0] for t in terms)
                reward = 1-(1-g)**2-cost-1/(k+1)
                old = 2*g-g*g-sum(t[0]*64/(4**len(row)) for t,row in zip(terms,ys))
                assert old-1/(k+1) <= reward <= int(passes)
                for charge, rhs, slack in terms:
                    u = slack+(k+1)*(g-1/(k+1))**2+cost-charge
                    assert u >= 0 and reward+u == rhs
                count += 1
    return count

def rank(rows):
    a = [list(map(Q,row)) for row in rows]
    j = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(j,len(a)) if a[i][col]),None)
        if pivot is None:
            continue
        a[j], a[pivot] = a[pivot], a[j]
        a[j] = [v/a[j][col] for v in a[j]]
        for i in range(j+1,len(a)):
            a[i] = [u-a[i][col]*v for u,v in zip(a[i],a[j])]
        j += 1
    return j

def check_residual():
    count = 0
    for a in product((-1,0,1),repeat=3):
        for b in product((-1,0,1),repeat=3):
            # three columns a, 2a, -a, including the all-zero rank case
            rows = [(u,2*u,-u,v) for u,v in zip(a,b)]
            feasible = rank(rows) == rank([r[:-1] for r in rows])
            h = sum(u*u for u in a)
            dot = sum(u*v for u,v in zip(a,b))
            x = Q(dot,h) if h else Q(0)
            residual = sum(v*v for v in b)-dot*x
            assert residual == sum((u*x-v)**2 for u,v in zip(a,b))
            assert (residual == 0) == feasible
            count += 1
    return count

if __name__ == "__main__":
    print(check_transfer(), "transfer and rounding cases")
    print(check_residual(), "singular residual cases")
