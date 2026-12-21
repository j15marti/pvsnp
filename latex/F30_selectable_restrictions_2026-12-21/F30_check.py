"""Run python3 F30_check.py with assertions enabled. Standard library only."""
from itertools import product
from functools import lru_cache

def full(edges,n):
    return all(len({(e[i],e[j]) for e in edges})==n*n for i,j in ((0,1),(0,2),(1,2)))

def pm(edges,n):
    rows=[[(1<<j,1<<k) for i,j,k in edges if i==x] for x in range(n)]
    rows.sort(key=len)
    @lru_cache(None)
    def visit(i,Y,Z):
        if i==n:return True
        return any(visit(i+1,Y|y,Z|z) for y,z in rows[i] if not (Y&y or Z&z))
    return visit(0,0,0)

def check(m):
    n=m+3
    cells=set(product(range(n),repeat=3))
    old=set(product(range(m),repeat=3))
    pos,hi,guard=m,m-1,m-2
    active=list(range(m-2))
    free={e for e in cells if e.count(pos)==1 and all(i==pos or i in active for i in e)}
    assert len(free)==3*(m-2)**2
    wt=[0]*m+[2,-1,-1]
    target={e for e in cells-old-free if sum(wt[i] for i in e)>=0}
    Hyes={(i,(i+j)%m,j) for i in range(m) for j in range(m)}|{(i,i,i) for i in range(m)}
    Hno={e for e in old if 0 in e}
    for H,expected in [(Hyes,True),(Hno,False)]:
        assert full(H,m) and pm(H,m)==expected
        assert full(H|target,n)
        assert pm(H|target,n)==pm(H|target|free,n)==expected
    testwt=[0]*(m-1)+[2,0,-1,-1]
    shell={e for e in cells if any(testwt[i] for i in e) and sum(testwt[i] for i in e)>=0}
    for e in sorted(free):
        axis=e.index(pos)
        g=tuple(guard if i==axis else pos for i in range(3))
        rest=[[v for v in active+[guard,pos] if v not in (e[i],g[i])] for i in range(3)]
        fixed=shell|{g}|set(zip(*rest))
        assert not fixed&free and full(fixed,n)
        assert pm(fixed|{e},n)
        assert not pm(fixed|(free-{e}),n)
    print('side',n,'selector tests',len(free),'extremes',2*len(free),'gap',3*m*m+1-len(free))

def rank(vals):
    piv={}
    for v in vals:
        while v:
            j=v.bit_length()
            if j not in piv:
                piv[j]=v
                break
            v^=piv[j]
    return len(piv)

def pivot_control(k):
    # Prefix p_i=w_i*x_i, q_i=(x_i+p_i)*y_i. Evaluate on all x,y
    # of weight at most 2, an exact sample for quadratic polynomials.
    pts=[i for i in range(1<<(2*k)) if i.bit_count()<=2]
    var=[sum(((x>>j)&1)<<i for i,x in enumerate(pts)) for j in range(2*k)]
    aff=[(1<<len(pts))-1]+var
    hist={}
    for mask in range(1<<k):
        p=[var[i] if mask>>i&1 else 0 for i in range(k)]
        q=[(var[i]^p[i])&var[i+k] for i in range(k)]
        d=rank(aff+q)-rank(aff)
        assert d==k-mask.bit_count()
        hist[d]=hist.get(d,0)+1
    print('prefix probe rank histogram',sorted(hist.items()))

def slopes(h):
    # Row masks on the free second halves of the inner products.
    rows1=[]
    for x in range(1<<(3*h)):
        a,b,c=[(x>>s)&((1<<h)-1) for s in (0,h,2*h)]
        rows1.extend([a|(b<<h),a|(c<<(2*h))])
    rows2=[u for a in range(1<<(2*h)) for u in (a,a<<(2*h))]
    assert rank(rows1)==3*h and rank(rows2)==4*h
    print('h',h,'slope ranks',rank(rows1),rank(rows2))
if __name__=='__main__':
    for m in [4,5,6,8]:check(m)
    pivot_control(8)
    for h in range(1,5):slopes(h)
