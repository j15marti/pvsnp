"""Exact small-model checks for HC57. No dependencies."""
from fractions import Fraction as Q
from itertools import product


def avg(x):
    return sum(x,Q(0))/len(x)


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    vals=[Q(i,2) for i in range(-2,5)]
    K=8
    n=0
    for k in (1,2,3):
        for y in product(vals,repeat=k):
            for signs in product((0,1),repeat=k):
                ok=any((v>=Q(1,2))==bool(s) for v,s in zip(y,signs))
                penalty=Q(1)
                for v,s in zip(y,signs):
                    penalty*=(1-v if s else v)**2
                wt=1+64*K*penalty
                for g in vals+[1/wt]:
                    j=2*g-wt*g*g
                    assert j==1/wt-wt*(g-1/wt)**2
                    assert j<=int(ok)+Q(1,1+K)
                    n+=1
    print(n,"rounding and square checks")
    rows=[(1,i%2,i%2) for i in range(4)]
    tests=0
    for f in product(vals,repeat=4):
        wt=[1+64*K*(1-v)**2 for v in f]
        b=[avg(col) for col in zip(*rows)]
        H=[[avg([w*a[i]*a[j] for w,a in zip(wt,rows)]) for j in range(3)]
           for i in range(3)]
        even=1/avg(wt[::2])
        odd=1/avg(wt[1::2])
        for free in (-2,0,1):
            x=[even,odd-even-free,Q(free)]
            assert [sum(a*c for a,c in zip(row,x)) for row in H]==b
            predicted=sum(a*c for a,c in zip(x,b))
            g=[sum(a*c for a,c in zip(row,x)) for row in rows]
            assert predicted==avg([2*v-w*v*v for w,v in zip(wt,g)])
            assert predicted<=avg([1/w for w in wt])
            tests+=1
    print(tests,"singular Gram-system checks")
    print("Hypothesis M remains open.")


if __name__=="__main__":
    main()
