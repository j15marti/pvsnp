from itertools import combinations, product

def edges(s):
    return set(combinations(sorted(s),2))

for n,k in [(9,6),(10,7),(12,8)]:
    d=n-k
    V=set(range(n))
    B=set(range(d+2))
    for t in range(1,d+1):
        T=set(range(t))
        b=edges(B)-edges(B-T)
        assert all(sum(i in e for e in b)<k-1 for i in T)
        for e in b:
            S=(V-B)|set(e)
            assert edges(S)&b=={e}
            for U in combinations(V,k):
                assert (edges(U)<=edges(S)|b)==(set(U)==S)

# Enumerate all two-free-bit slices of 3 selectors with nonzero normal.
for mask in range(1,8):
    for offset in (0,1):
        for x in (0,1):
            fibre=[v for v in range(8) if (mask&v).bit_count()%2==offset^x]
            for first in range(1,8):
                if first==mask: continue
                for second in range(1,8):
                    if second in (mask,first,mask^first): continue
                    def branch(v):
                        a=(v&first).bit_count()%2 ^ x
                        return a,(v&second).bit_count()%2 ^ (a&x)
                    assert len(set(map(branch,fibre)))==4
print("Passed graph tests and affine fibre splitting checks")
