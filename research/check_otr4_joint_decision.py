"""Exhaustive small controls for the algorithm and circuit decision bound."""
from itertools import product
def parity(x):
    return x.bit_count() % 2
def z(u,v,r,m):
    return sum(parity(u & (v>>i))<<i for i in range(m+1))
def response(d,c,m):
    w=prev=0
    for i in range(m):
        a=((c>>i)&1)^prev
        prev=(d>>(2*i+a))&1
        w|=prev<<i
    return w
def check():
    r,m=4,2
    for mask in range(1,1<<(m+1)):
        bias=sum((-1)**parity(mask & z(u,v,r,m))
                 for u,v in product(range(1<<r),range(1<<(r+m))))
        assert bias==1<<(r+m)
    for d,c in product(range(1<<(2*m)),[1,2,3]):
        w=response(d,c,m)
        mask=1|((c^w)<<1)
        count=sum(parity(mask & z(u,v,r,m))
                  for u,v in product(range(1<<r),range(1<<(r+m))))
        assert count==480
    # Every affine hyperplane for r=4,m=2 contains a common NO.
    zeros=[u|(v<<r) for u,v in product(range(1<<r),range(1<<(r+m)))
           if not z(u,v,r,m)]
    for a in range(1,1<<(2*r+m)):
        assert {parity(a&x) for x in zeros}=={0,1}
    print('7 biases, 48 branch counts and 2046 affine hyperplanes passed')
if __name__=='__main__':
    check()
