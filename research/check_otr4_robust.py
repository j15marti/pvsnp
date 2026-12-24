"""Small local checks for the OTR-4 robust compiler. No PCP generator required."""
from itertools import product
from math import comb,log2
def J(a,b,c,s):
    return a*b ^ a*c ^ b*c ^ s*a*b*c
def D(a,s,h=1):
    return J(a,h,h,s)
def check_feedback():
    for o in range(2):
        plain=[(t,q) for t,q in product(range(2),repeat=2)
               if t==D(o,o) and q==D(t,q)]
        routed=[q for q in range(2) if q==(D(q,1)^(o if q else 0))]
        assert plain==([(0,1)] if o else [])
        assert routed==([1] if o else [])
    # H=0. Private output site and routed feedback triple.
    for x in product(range(2),repeat=6):
        a,b,c,q,v,w=x
        e=(a!=b)+(b!=c)+(c!=0)+(q!=v)+(v!=w)+(w!=(b if q else 0))
        assert sum(x)<=6*e
def check_products():
    for h,x,y in product(range(2),repeat=3):
        for l,s,a,t,b,c,z in product(range(2),repeat=7):
            u=h if x else l
            v=h if y else l
            want=(J(h,h,h,h),D(u,u,h),D(s,s,h),D(v,v,h),D(t,t,h),D(a,b,h),D(c,c,h))
            actual=(l,s,a,t,b,c,z)
            if h and z!=x*y:assert actual!=want
            if not h:assert not any(want)
def check_bound():
    p=.01
    rate=-.25*log2(.75)+p*log2(p)+(1-p)*log2(1-p)
    assert rate>.0229
    for d in range(1,401):
        volume=sum(comb(d,i) for i in range(d//100+1))
        assert log2(volume)+(d-3*d//4)*log2(.75)<=-.0229*d
    print('feedback, dormant, private products and volumes passed',rate)
if __name__=='__main__':
    check_feedback()
    check_products()
    check_bound()
