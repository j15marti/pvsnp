"""Exact finite checks for HC59. Run with Python 3 and the standard library."""
from fractions import Fraction as F
from itertools import product

def outer(row):
    a,b = row
    return a*a,a*b,b*b

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def psd(t):
    a,b,c=t
    return a>=0 and c>=0 and a*c>=b*b

def verify(rows):
    n=len(rows)
    blocks=list(map(outer,rows))
    a,b,c=h=tuple(map(sum,zip(*blocks)))
    det=a*c-b*b
    # Pseudoinverse of sum of the blocks, contracted with a symmetric block.
    if det:
        rank=2
        inv=[F(v,det) for v in (c,-2*b,a)]
    elif a+c:
        rank=1
        inv=[F(v,(a+c)**2) for v in (a,2*b,c)]
    else:
        rank=0
        inv=[F(0)]*3
    leverage=[dot(inv,t) for t in blocks]
    assert sum(leverage)==rank
    cum=F(0)
    prev=0
    qs=[]
    for ell,t in zip(leverage,blocks):
        cum+=F(1,2*n)+ell/(2*rank) if rank else F(1,n)
        end=int(2*n*cum)
        q=F(end-prev,2*n)
        prev=end
        qs.append(q)
        assert q>=F(1,2*n) and ell<=2*rank*q
        assert psd([2*rank*q*x-y for x,y in zip(h,t)])
    assert sum(qs)==1
    for x in (-2,F(1,3),1):
        y=[(u*x+v)**2 for u,v in rows]
        assert sum(q*(v/(n*q)) for v,q in zip(y,qs))==F(sum(y),n)
    return rank

if __name__=='__main__':
    counts=[0]*3
    choices=list(product((-1,0,1),repeat=2))
    for rows in product(choices,repeat=4):
        counts[verify(rows)]+=1
    print("Ranks 0,1,2:",counts)
    for r in range(2,42,2):
        n=2**r
        v=2**(r//2)
        x=1+F(v,n)
        assert ((n-1)*(1-x)**2+(1+v-x)**2)/n==1-F(1,n)
        assert F(1,4)+F(1,2*n)>=F(1,4)
    assert (1-F(11,10))**2==F(1,100)
    print("20 singleton variances and one two-clause check passed")
