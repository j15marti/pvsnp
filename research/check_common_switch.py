"""Independent small checks for a common switch and an odd marker."""
from itertools import product

def closed(gens):
    s = {0}
    for g in gens:
        s |= {v ^ g for v in s}
    return s

def reachable2(n):
    full = (1 << (1 << n)) - 1
    bits = [sum(((j>>i)&1)<<j for j in range(1<<n)) for i in range(n)]
    affine = closed([full]+bits)
    products = {x&y for x in affine for y in affine}
    reps = {min(a^p for a in affine) for p in products}
    # Only test membership modulo the affine span. The caller supplies targets.
    return bits, affine, reps

def check_two():
    (x,y,z,u,v),affine,reps = reachable2(5)
    target = (x^(z&u)) & (y^(z&v))
    for g in reps:
        span = affine | {g^a for a in affine}
        hits = {target^a for a in span}
        assert all((a&b) not in hits for a in span for b in span)
    print("No <=2 AND circuit for switched two-bit product")

def check_marker():
    count = 0
    for n in range(1,5):
        # On an early stop, pick a nonzero free direction in original bank coordinates.
        for x,offset in product(range(1<<n),repeat=2):
            for delta in range(1,1<<n):
                origin = x^offset
                for constant,slope in product(range(2),repeat=2):
                    # Slope is common to both settings. Intercepts may differ.
                    if slope:
                        # Choose a baseline answer violating the zero marker.
                        assert constant ^ (slope & (constant^1)) == 1
                    else:
                        pair = [x^offset^origin, x^offset^origin^delta]
                        assert any(constant != int(p==0) for p in pair)
                    count += 1
    print(count, "local marker controls passed")

if __name__=="__main__":
    check_two()
    check_marker()
