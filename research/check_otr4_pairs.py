"""Finite controls for the paired OTR construction. Python 3."""
from itertools import product
from math import comb
def bits(n):
    return product(range(2), repeat=n)
def main():
    for k in range(1,6):
        hist=[0]*(k+1)
        for y in bits(2*k):
            prev=0
            errors=0
            for i in range(k):
                guess=prev^(i%2)
                errors+=int(y[2*i]==y[2*i+1]!=guess)
                prev=guess
            hist[errors]+=1
        assert hist==[comb(k,j)*3**(k-j) for j in range(k+1)]
        print(k,hist)
    h=16
    # Four disjoint weight-two shifts, sufficient for the tiny one-probe check.
    t=[int(i in (3,11)) for i in range(h+3)]
    hist={}
    for x in bits(h):
        if sum(x)%2: continue
        y=tuple(sum(t[i+j]*x[j] for j in range(h))%2 for i in range(4))
        for j in range(h):
            key=(j,x[j],y)
            hist[key]=hist.get(key,0)+1
    assert len(hist)==h*2*16 and set(hist.values())=={1024}
    for y in bits(4):
        for x in bits(4):
            for c in bits(2):
                legal=[w for w in bits(2) if all(w[i]==(y[a]^x[a])
                       for i in range(2) for a in [2*i+(c[i]^(w[i-1] if i else 0))])]
                assert len(legal)==1
    print('One-probe uniformity and 1024 controlled recurrences passed')
if __name__=='__main__':
    main()
