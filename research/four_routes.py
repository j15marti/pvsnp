"""Four-coordinate routing model. Sources (j,e) mean B[j] XOR e, or e for j=-1."""
from itertools import product

def compile_nand(n, gates, output):
    # Wire indices 1..n, then gates in topological order.
    zero, one = (-1,0), (-1,1)
    rows = [(0,one,one)]
    rows += [(i,zero,(0,0)) for i in range(1,n+1)]
    for j,k in gates:
        assert 1 <= j < len(rows) and 1 <= k < len(rows)
        rows.append((j,(0,0),(k,1)))
    assert 1 <= output < len(rows)
    rows.append((len(rows),(output,1),zero))
    return rows

def value(row,a,b):
    j,e = row[1+a[row[0]]]
    return e if j==-1 else b[j]^e

def route(rows,a,b):
    return tuple(value(r,a,b) for r in rows)

def complete(rows,a,omit):
    if omit=='route':
        return a,a,a
    if omit=='BC':
        return a,a,route(rows,a,a)
    assert omit=='AB'
    b=[]
    for r in rows:
        b.append(value(r,a,b))
    return a,tuple(b),tuple(b)

def check(n,gates,o):
    rows=compile_nand(n,gates,o)
    m=len(rows)
    found=set()
    for a in product(range(2),repeat=m):
        for omit in ('AB','BC','route'):
            _,b,c=complete(rows,a,omit)
            assert (a==b)+(b==c)+(c==route(rows,a,b))>=2
        if a==route(rows,a,a):
            after=route(rows,a,(0,)+a[1:])
            delta=tuple(u^v for u,v in zip(a,after))
            assert delta[1:n+1]==a[1:n+1]
            assert a[1:n+1] not in found
            found.add(a[1:n+1])
    expected=set()
    for x in product(range(2),repeat=n):
        w=[1,*x]
        for j,k in gates:
            w.append(1^w[j]*w[k])
        if w[o]:
            expected.add(x)
    assert expected==found
    print('sites',m,'pair count',2**m,'solutions',len(found))
if __name__=='__main__':
    check(2,[(1,2)],3)
    check(2,[(1,2),(3,3)],4)
    check(2,[(1,1),(1,3),(4,4)],5)
    check(8,[(1,1),(1,9)],10)
