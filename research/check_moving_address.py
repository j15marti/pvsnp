"""Finite controls for hidden-address elimination. Python 3, no dependencies."""
from itertools import product

def main():
    count = 0
    for r in range(2, 5):
        n = 1 << r
        for mask in range(1, n):
            pivot = mask & -mask
            for branch in (0, 1):
                face = [x for x in range(n) if (x & mask).bit_count()%2 == branch]
                assert len({x & ~pivot for x in face}) == n//2
                for a in face:
                    assert sum(x == a for x in face) == 1
                    count += 1
    print("retained point tests", count)
    # Full raw range even though every translated address lies in a small ball.
    for r in range(2, 8):
        n = 1 << r
        pairs = [(x,x^(1<<j)) for x in range(n) for j in range(r)]
        assert len({a for x,a in pairs}) == n
        for i in range(r):
            for j in range(i):
                m = (1<<i)|(1<<j)
                assert all((x^a)&m != m for x,a in pairs)
    # Exhaustive descriptor-to-address maps, including repeated addresses.
    for r in (2,3):
        for addr in product(range(1<<r),repeat=4):
            for mask in range(1,1<<r):
                counts = [sum((a&mask)==v for a in addr)
                          for v in range(1<<r) if v&mask==v]
                assert min(counts)*len(counts) <= 4
    print("translation and residual error controls passed")

if __name__ == "__main__":
    main()
