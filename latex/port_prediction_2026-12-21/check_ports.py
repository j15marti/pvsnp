"""Exhaustive finite checks. Python 3.10+, standard library only."""
from itertools import product,combinations
def nae(*x):
    return len(set(x))>1

def test_formula():
    for a,b,c,z in product(range(2),repeat=4):
        assert any(nae(a,b,t) and nae(1-t,c,z) for t in range(2)) == bool((a^z) or (b^z) or (c^z))

def test_graph():
    # The repeated clause NAE(a,b,c), twice. Three 4-cycles and four triangles.
    E=[(4*i+j,4*i+(j+1)%4) for i in range(3) for j in range(4)]
    for j in range(4):
        k=12+3*j
        E.extend((k+i,k+(i+1)%3) for i in range(3))
        E.extend((4*i+j,k+i) for i in range(3))
    assert all(sum(v in e for e in E)==3 for v in range(24))
    # All choices that could attain the sum of component bounds.
    count=0
    for x in product(range(2),repeat=3):
        found=False
        for y in product(range(3),repeat=4):
            S={4*i+2*j+x[i] for i in range(3) for j in range(2)}
            S.update(12+3*i+y[i] for i in range(4))
            if all(a not in S or b not in S for a,b in E):
                found=True
                count+=1
                assert tuple(int(4*i+1 in S) for i in range(3))==x
        assert found==nae(*x)
    return count

def test_paths():
    count=0
    for l in range(1,7):
        for a,b in product(range(2),repeat=2):
            def feasible(t):
                x=(a,)+t+(b,)
                return not any(u*v for u,v in zip(x,x[1:]))
            assert max(sum(t) for t in product(range(2),repeat=2*l) if feasible(t))==l-a*b
            count+=1
    return count

def test_core():
    # Cyclic 2-factor with opposite bipartition chords. One subdivided
    # edge on each of two cycles. Enumerate all connector availability masks.
    E=[(s+i,s+(i+1)%6) for s in [0,6] for i in range(5)]
    E.extend((i,6+i) for i in range(6))
    E.extend([(5,12),(12,0),(11,13),(13,6)])
    for mask in range(4):
        allowed=list(range(12))+[12+i for i in range(2) if mask>>i&1]
        def ok(S):
            return all(a not in S or b not in S for a,b in E)
        assert any(map(ok,combinations(allowed,6)))
        assert not any(map(ok,combinations(allowed,7)))
if __name__=='__main__':
    test_formula()
    test_core()
    print('16 clause assignments, 4 availability masks,',test_graph(),'optimal sets,',test_paths(),'path boundaries passed')
