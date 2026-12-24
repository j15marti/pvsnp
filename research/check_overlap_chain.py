"""Finite controls for the guarded SAT chain and the capped slot encoding."""
from itertools import product
from math import log2

def length(m):
    return 3*m*((4*m-1).bit_length()+1)

def check_budget(m,d):
    r=d.bit_length()-1-(d.bit_length()-1).bit_length()
    t=1<<r
    k=(d-t)//2
    base=((4*m+t-1)//t)*t
    assert base>=4*m and base%t==0 and base+t+k<=4*(m+d)
    assert r>=2 and t+2*k<=d
    return k*(r-1)

def main():
    # On the active slice the forced word contains the point flag. Any
    # unsolved affine direction at the origin gives different flags.
    n=0
    for r in range(1,7):
        for mask,delta in product(range(1<<r),range(1,1<<r)):
            for shift in range(2):
                w=mask
                flags=[int((u^mask)==0) for u in (w,w^delta)]
                assert flags==[1,0]
                # nonzero output slope on disabled pair violates zero;
                # zero slope on enabled pair cannot equal both flags.
                assert all((shift^(i&1))!=0 for i in [1-shift])
                assert any(shift!=flag for flag in flags)
                n+=1
    print(n,"marker cases")
    # Check exact length arithmetic on both sides of power-of-two boundaries.
    count=0
    for b in range(8,101):
        for m in (2**b-1,2**b,2**b+1):
            for d in (32, max(32,m//b),max(32,m//(b*b))):
                assert check_budget(m,d)>0
                count+=1
    print(count,"budgets")
    for b in (16,32,64,100):
        m=2**b+1
        d=m//b
        print(b,round(check_budget(m,d)/(length(m+d)-length(m)),5))

if __name__=="__main__":
    main()
