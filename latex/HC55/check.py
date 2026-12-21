"""Run with Python 3. Uses small parameters for exact mixture tests."""
from fractions import Fraction as F
from itertools import product
from math import comb, exp, log, ceil
from collections import defaultdict

def thinning(t, B, q):
    # D uniform on two symbols. Enumerate mark patterns, aggregating
    # unneeded coordinates analytically and verifying conditional laws.
    delta=F(7,8*t)
    M,N=4*t*B,3*B
    R=(F(1,2)-delta*q)/(1-delta)
    assert 0<=R<=1
    states={(0,()):F(1)}
    for _ in range(M):
        nxt=defaultdict(F)
        for (count,seq),mass in states.items():
            for mark,p,prob in [(1,delta,q),(0,1-delta,R)]:
                for bit in [0,1]:
                    out=seq+(bit,) if mark and count<N else seq
                    nxt[count+mark,out]+=mass*p*(prob if bit else 1-prob)
        states=nxt
    total=0
    for (count,seq),mass in states.items():
        assert mass==comb(M,count)*delta**count*(1-delta)**(M-count)*q**sum(seq)*(1-q)**(len(seq)-sum(seq))
        total+=mass
    assert total==1

def main():
    count=0
    for t in (1,2,3):
        for B in (1,2):
            for q in [F(1,2),F(3,7),F(4,7)]:
                thinning(t,B,q)
                count+=1
    print(count,'exact thinning controls')
    cases=0
    for h,H,n in product(range(1,21),(1,32,2000,1000000),(1,10,100)):
        e=F(1,2**h)
        B=ceil(128*(H+n)/e**2)
        target=-B*e**2/64
        assert -F(B,28)<target-1
        assert H*log(2)-float(3*B*e**2/32)<float(target)-1
        assert 2*F(int(3*B*e/8),3*B)<=e/4
        assert 1-2*F(21,16*3)==F(1,8)
        cases+=1
    print(cases,'margin and edit checks')
    print('Hypothesis W remains open.')
if __name__=='__main__':
    main()
