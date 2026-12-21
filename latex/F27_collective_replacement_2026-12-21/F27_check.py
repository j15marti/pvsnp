"""Deterministic finite tests. Run with python3 F27_check.py, assertions enabled."""
from itertools import product, permutations
def full(E,n):
    return all(len({(e[i],e[j]) for e in E})==n*n for i,j in ((0,1),(0,2),(1,2)))
def masks(n):
    for p in permutations(range(n)):
        for q in permutations(range(n)):
            yield {(i,p[i],q[i]) for i in range(n)}
def faces(m):
    n=m+3
    cells=set(product(range(n),repeat=3))
    old=set(product(range(m),repeat=3))
    W=[0]*m+[2,-1,-1]
    Z={e for e in cells if e.count(m)==3 or (e.count(m)==1 and sum(i<m for i in e)==2)}
    assert len(Z)==3*m*m+1
    T={e for e in cells-old-Z if sum(W[i] for i in e)>=0}
    R={e for e in cells if e.count(m)%2==0}
    assert full(R,n) and full(T|old,n)
    # Group matchings by their required free cells, then take upward closure.
    zindex={e:1<<j for j,e in enumerate(sorted(Z))}
    def table(B):
        t=bytearray(1<<len(Z))
        for M in match:
            if M<=B|Z:
                t[sum(zindex[e] for e in M&Z)]=1
        for j in zindex.values():
            for i in range(len(t)):
                if i&j:t[i]|=t[i^j]
        return t
    match=list(masks(n))
    assert table(R)==bytearray([0]+[1]*((1<<len(Z))-1))
    count=0
    for x in range(1<<len(old)):
        H={e for i,e in enumerate(sorted(old)) if x>>i&1}
        if not full(H,m):continue
        count+=1
        assert full(T|H,n)
        assert set(table(T|H))=={int(any(M<=H for M in masks(m)))}
    print('child',m,'promised',count,'target cases',count*(1<<len(Z)),'test cases',1<<len(Z))
def control():
    n=30
    # Three blocks give x,y,z. Worst case all 9 hits in any single block.
    assert n//3 > 3*3
    X=list(product(range(2),repeat=3))
    a=[tuple((i&1)^((i>>1&1)*x)^((i>>2&1)*y)^((i>>3&1)*z) for x,y,z in X) for i in range(16)]
    u=tuple(x*y for x,y,z in X)
    v=tuple(x*z for x,y,z in X)
    assert u not in a and v not in a and tuple(i^j for i,j in zip(u,v)) not in a
    assert all(x*(y^z)==(x*y)^(x*z) for x,y,z in X)
    print('coded control passed')
if __name__=='__main__':
    faces(2)
    control()

def sample_test():
    # Five prefix bits, two downstream context bits. Truth tables as integers.
    xs=list(product(range(2),repeat=7))
    one=(1<<len(xs))-1
    a,b,c,d,e,h,k=[sum(x[i]<<j for j,x in enumerate(xs)) for i in range(7)]
    def R(u,v):
        return (h&u)^(k&v)^(u&v)
    f=R(a&b,c&d)
    affine=[0]
    for m in [one,a,b,c,d,e]:
        affine += [z^m for z in affine]
    # h,k are held outside the chosen prefix dictionary. This explicitly
    # tests that dictionary. Full raw inputs can also be included as features.
    from itertools import combinations
    from functools import reduce
    from operator import and_
    cols=[f]
    for coeff,t in [(h,2),(k,2),(one,3)]:
        for j in range(t+1):
            cols.extend(reduce(and_,v,coeff) for v in combinations([a,b,c,d,e],j))
    piv={}
    mask=0
    for i in range(len(xs)):
        row=sum(((v>>i)&1)<<j for j,v in enumerate(cols))
        while row:
            t=row.bit_length()-1
            if t not in piv:
                piv[t]=row
                mask|=1<<i
                break
            row^=piv[t]
    trials=0
    for p in {l&r for l in affine for r in affine}:
        for u in affine:
            for v in affine:
                for i,j in [(0,0),(p,0),(0,p),(p,p)]:
                    err=f^R(u^i,v^j)
                    assert bool(err)==bool(err&mask)
                    trials+=1
    print('patch comparisons',trials,'basis rows',len(piv),'of',len(xs))
if __name__=='__main__':
    sample_test()
