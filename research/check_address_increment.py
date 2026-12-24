"""Check a shared point table, affine terminal obstruction and slot budgets."""
from itertools import product
from math import log2, ceil

def slots(n):
    return n//(3*n.bit_length())

def budget(n,l):
    b=n.bit_length()-1
    r=b-2*ceil(log2(b))
    k=(slots(n)-slots(l)-(1<<r))//2
    assert r>=2 and k>0
    assert (1<<(l.bit_length()-1)) <= (1<<(b-1))
    assert (1<<r)+k <= (1<<(b-1))
    assert slots(l)+(1<<r)+2*k<=slots(n)
    return k*(r-1)

def main():
    for q in range(2,6):
        for a in range(1<<q):
            value=(a==0)
            for y in (0,1):
                assert ((not value or y) and (value or not y))==(y==value)
    print("table equivalences passed")
    # All ordered independent triples in two 2-bit address blocks.
    count=0
    for a,b,c in product(range(1,16),repeat=3):
        if a==b or c in (a,b,a^b): continue
        for shift in (0,2):
            proj=lambda v:(v>>shift)&3
            pair=next(((u,v) for u,v in ((a,b),(a,c),(b,c))
                       if proj(u) and proj(v) and proj(u)!=proj(v)),None)
            if pair:
                u,v=pair
                assert sum(proj(w)==0 for w in (0,u,v,u^v))==1
                break
        else: raise AssertionError("rank bound failed")
        count+=1
    print(count,"mixed terminal bases passed")
    for b in range(16,81):
        for n in (1<<b,(1<<(b+1))-1):
            for l in (2,n//4,n//2):
                budget(n,l)
    print("390 slot budgets passed")
    for b in (20,40,80):
        n=1<<b
        print(b,round(budget(n,n//4)/n,6))
if __name__=="__main__": main()
