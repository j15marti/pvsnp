"""Finite controls for TR88 through TR91, Python 3.10+."""
from itertools import product, permutations

def subsets(s):
    return [frozenset(x for i,x in enumerate(s) if mask >> i & 1)
            for mask in range(1 << len(s))]

def pairings():
    families = subsets(range(4))
    tests = 0
    for x,y in product(families, repeat=2):
        for p in subsets(x):
            for image in permutations(y,len(p)):
                f = dict(zip(p,image))
                g = dict(zip(image,p))
                assert all(g[f[i]] == i for i in p)
                assert all(f[g[i]] == i for i in image)
                a,b = len(x-p),len(y-set(image))
                assert a-b == len(x)-len(y)
                if a and 3*a >= 4*b:
                    assert len(x)>len(y)
                tests += 1
    print("partial bijections",tests)

def hashes():
    # Toy parameters m=4, L=2, h=1, H=4.
    # The two g maps cover all targets by translation.
    f = [lambda x: x&1, lambda x: (x>>1)&1]
    g = [lambda x: x,lambda x:x^8]
    isolates = [s for s in subsets(range(16)) if all(
        any(all(t==x or fun(t)!=fun(x) for t in s) for fun in f) for x in s)]
    covers = [u for u in subsets(range(16)) if
              len({fun(x) for fun in g for x in u}) == 16]
    assert isolates and covers and max(map(len,isolates)) < min(map(len,covers))
    print("isolated sets, covering sets",len(isolates),len(covers))
    # Check pairwise independence exhaustively on 3-bit inputs, 2-bit outputs.
    for x,y in permutations(range(8),2):
        hist = [0]*16
        for a,b,c in product(range(8),range(8),range(4)):
            def h(z):
                return c ^ ((a&z).bit_count()%2) ^ (2*((b&z).bit_count()%2))
            hist[4*h(x)+h(y)] += 1
        assert hist == [16]*16
    print("ordered distinct pairs",56)

def clocks():
    lengths = set()
    for c,m in product(range(2,33),range(1,33)):
        n = (2*c+1) << (m*c)
        v = (n & -n).bit_length()-1
        assert ((n>>v)-1)//2 == c and v//c == m and v%c == 0
        assert n not in lengths
        lengths.add(n)
    print("clock encodings",len(lengths))
    for n in range(1,13):
        records = set(range(2**(n+1)))
        paired = records-{0}
        assert records-paired == {0} and len(paired)>n
    print("unit gaps",12)

if __name__ == "__main__":
    pairings()
    hashes()
    clocks()
