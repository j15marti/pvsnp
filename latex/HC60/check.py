"""Exact finite checks for HC60. Standard Python 3 only."""
from itertools import product
from collections import Counter
from fractions import Fraction as F

def masks(p):
    # F_4 via X^2=X+1, F_9 via X^2=-1.
    assert p in (2,3)
    field=list(product(range(p), repeat=2))
    def step(y,z,b):
        a,c=y
        u,v=z
        return ((a*u+(-1 if p==3 else 1)*c*v+b[0])%p,
                (a*v+c*u+(p==2)*c*v+b[1])%p)
    points=list(product((0,1),repeat=2))
    out=Counter()
    for coeff in product(field,repeat=4):
        values=[]
        for z in points:
            y=(0,0)
            for b in coeff:
                y=step(y,z,b)
            values.append((1,-1,0)[y[0]])
        out[tuple(values)]+=1
    assert len(out)==p**4 and set(out.values())=={p**4}
    return out

def check(p):
    dist=masks(p)
    nu=F(2,p)
    total=sum(dist.values())
    tested=0
    for w in product(range(-2,3),repeat=4):
        norm=sum(x*x for x in w)
        if not norm:
            continue
        loss=Counter()
        for row,n in dist.items():
            loss[sum(a*b for a,b in zip(w,row))**2]+=n
        s=sum(v*n for v,n in loss.items())
        fourth=sum(v*v*n for v,n in loss.items())
        assert s==total*nu*norm
        assert fourth==total*(3*nu**2*norm**2+(nu-3*nu**2)*sum(x**4 for x in w))
        assert fourth<=3*total*nu**2*norm**2
        # Full family replicated 1024 times. Delete the worst 1/1024.
        left=total
        remain=1024*s
        for v in sorted(loss,reverse=True):
            remove=min(left,1024*loss[v])
            remain-=remove*v
            left-=remove
        assert left==0 and remain>=F(7,8)*1024*s
        tested+=1
    print("p =",p,"polynomials",total,"vector checks",tested)
    return tested

if __name__=="__main__":
    count=sum(check(p) for p in [2,3])
    x=F(11,101)
    q=(1-x)**2+(1-10*x)**2
    assert q==F(81,101) and F(2,3)<q<F(27,32)*(1-F(1,2**10))**2
    print(count,"vector checks and one exact control passed")
