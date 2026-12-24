"""Exhaustive small controls for the pinned timeout note. Python 3.10+, no packages."""
from itertools import product
from functools import lru_cache

def check_estimates():
    # All attainable winners when estimates may range from half to twice truth.
    total = 0
    for m in range(1,9):
        for selected in range(1,2**m+1):
            for other in range(2**m-selected+1):
                if 4*selected >= other:
                    assert 5*other <= 4*(selected+other)
                    total += 1
        assert (2**m)*4**(4*m) < 5**(4*m)
    return total

def check_halving():
    # Inconsistent path with forced endpoints and two-way equality on each edge.
    # A candidate is a table for the four interior bits.
    paths = [(0,)+s+(1,) for s in product((0,1),repeat=4)]
    @lru_cache(None)
    def depth(mask):
        if not mask:
            return 0
        active = [i for i in range(16) if mask >> i & 1]
        prediction = [int(2*sum(paths[i][j] for i in active)>len(active)) for j in range(6)]
        u = next(j for j in range(5) if prediction[j] != prediction[j+1])
        child = [sum(1 << i for i in active if paths[i][u:u+2] == (v,v)) for v in (0,1)]
        assert all(2*c.bit_count() <= len(active) for c in child)
        return 1+max(map(depth,child))
    assert max(depth(m) for m in range(1<<16)) <= 5
    return depth.cache_info().currsize

def check_projection():
    # All ordered pairs of families on three columns. Common shattered subsets
    # need not have a common completion in the two families.
    S=[]
    for family in range(256):
        rows = [r for r in range(8) if family >> r & 1]
        S.append({U for U in range(8) if len({x&U for x in rows}) == 2**U.bit_count()})
    for a,b in product(range(256),repeat=2):
        assert len(S[a]&S[b]) >= a.bit_count()+b.bit_count()-8
    return 256**2

def check_masks():
    # Offsets on one side may depend on the entire other vector.
    # After that vector is fixed, masking the independent bits is a bijection.
    total=0
    for n in (1,2,3,4):
        for mask in range(1<<n):
            for family in range(1<<(1<<n)):
                shifted=sum(1<<(x^mask) for x in range(1<<n) if family>>x&1)
                assert shifted.bit_count()==family.bit_count()
                total+=1
    # A mask using its own varying vector can annihilate it.
    assert {x^x for x in range(16)}=={0}
    # No raw bit varies on both sides, but all paired parities vary jointly.
    for n in range(1,8):
        left = [(x,0) for x in range(1<<n)]
        right = [(0,y) for y in range(1<<n)]
        assert all(len({p[j] for p in left})==1 or len({p[j] for p in right})==1 for j in (0,1))
        assert {x^y for x,y in left} == {x^y for x,y in right} == set(range(1<<n))
    return total

def check_intervals():
    # A short chosen interval, enlarged on each side by the required gap,
    # can discard at most three longer separated intervals.
    tests=0
    for gap in range(1,6):
        for short in range(gap,9):
            for long in range(short,11):
                for x in range(-2*short,12*long+2*short):
                    overlaps=sum(max(x-gap,a)<min(x+short+gap,a+long)
                                 for a in range(0,12*(long+gap),long+gap))
                    assert overlaps<=3
                    tests+=1
    return tests

if __name__=="__main__":
    for test in (check_estimates,check_halving,check_projection,check_masks,check_intervals):
        print(test.__name__,test())
