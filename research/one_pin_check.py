"""Exhaustive small checks for the GCR-7 one-pin theorem. Python 3."""
from itertools import product, combinations_with_replacement

def compile_rows(clauses,n):
    h=(len(clauses)-1).bit_length()+2
    w=n+1+2*h
    w+=1-w%2
    rows=[]
    def emit(t,g):
        rows.append((t,g))
    def cx(t,c):
        assert t!=c
        a=[(t+i)%w for i in range((c-t)%w)]
        for i in a+a[-2::-1]+a[1:]+a[-2:0:-1]:
            emit(i,'C')
    def swap(i,j):
        cx(i,j);cx(j,i);cx(i,j)
    def tof(t,b,c):
        assert len({t,b,c})==3
        start=len(rows)
        p,q=(t+1)%w,(t+2)%w
        if b!=p:
            swap(b,p)
            if c==p:c=b
        if c!=q:swap(c,q)
        undo=rows[start:][::-1]
        emit(t,'T')
        rows.extend(undo)
    def toggle(tree,t,free):
        if isinstance(tree,int):
            cx(t,abs(tree))
            if tree<0:emit(t,'N')
            return
        if len(tree)==1:
            toggle(tree[0],t,free);emit(t,'N')
            return
        l,r=tree
        b,c=free[:2]
        start=len(rows)
        toggle(l,b,free[2:])
        left=rows[start:];del rows[start:]
        start=len(rows)
        toggle(r,c,free[2:])
        right=rows[start:]
        # traverse all four corners, restoring borrowed bits
        tof(t,b,c); rows.extend(left); tof(t,b,c)
        rows.extend(right); tof(t,b,c); rows.extend(left); tof(t,b,c)
    def tree(xs):
        if len(xs)==1:return xs[0]
        j=len(xs)//2
        return tree(xs[:j]),tree(xs[j:])
    # NOT nodes represented as singleton tuples
    toggle(tree([(tree([-i for i in c]),) for c in clauses]),0,list(range(n+1,w)))
    for i in range(1,w):cx(0,i)
    return w,rows

def solve(w,rows):
    # An integer encodes an affine equation equal to zero, bit w is the constant.
    one=1<<w
    def reduce_system(system):
        basis={}
        for v in system:
            for i in sorted(basis):
                if v>>i&1:v^=basis[i]
            if v==one:return None
            if not v:continue
            j=(v&-v).bit_length()-1
            for i in basis:
                if basis[i]>>j&1:basis[i]^=v
            basis[j]=v
        return tuple(sorted(basis.values()))
    live={(2*one-1,)}
    for t,g in reversed(rows):
        nxt=set()
        b,c=1<<((t+1)%w),1<<((t+2)%w)
        for system in live:
            if not any(v>>t&1 for v in system):
                nxt.add(system);continue
            choices=[(one,())] if g=='N' else [(b,())]
            if g=='T':choices=[(0,(b,)),(c,(b^one,))]
            for term,extra in choices:
                z=reduce_system([v^term if v>>t&1 else v for v in system]+list(extra))
                if z is not None:nxt.add(z)
        live=nxt
    return any(reduce_system(system+(1,)) is not None for system in live)

def check(cs,n):
    w,rows=compile_rows(cs,n)
    # one Python integer per lane packs all 2**w inputs
    mask=(1<<(1<<w))-1
    orig=[sum(((x>>i)&1)<<x for x in range(1<<w)) for i in range(w)]
    a=orig.copy()
    def run(seq):
        for t,g in seq:
            b,c=a[(t+1)%w],a[(t+2)%w]
            a[t]^={'C':b,'T':b&c,'N':mask}[g]
    run(rows)
    assert a[1:]==orig[1:]
    parity=0
    for x in a:parity^=x
    expected=mask
    for clause in cs:
        z=0
        for j in clause:z|=orig[abs(j)]^(mask if j<0 else 0)
        expected&=z
    assert parity==expected^orig[0]
    if n==2 and cs in [((1,),),((1,),(-1,)),((1,2),(-1,2))]:
        assert solve(w,rows)==bool(expected)
    run(reversed(rows))
    assert a==orig
    return 1<<w

if __name__=='__main__':
    literals=(-2,-1,1,2)
    clauses=[x for k in range(1,4) for x in combinations_with_replacement(literals,k)]
    cases=[(c,) for c in clauses]+list(combinations_with_replacement(clauses,2))
    cases.extend([((1,),(-1,),(1,2)),((1,-2),(-1,2),(2,),(-1,))])
    import random
    rng=random.Random(3710)
    for w in (3,5,7):
        for _ in range(100):
            rows=[(rng.randrange(w),rng.choice('CNT')) for _ in range(20)]
            def accepts(x):
                for t,g in rows:
                    b,c=(x>>((t+1)%w))&1,(x>>((t+2)%w))&1
                    x^={'N':1,'C':b,'T':b&c}[g]<<t
                return x.bit_count()%2
            assert solve(w,rows)==any(accepts(x) for x in range(0,1<<w,2))
    print(len(cases),sum(check(cs,2) for cs in cases))
