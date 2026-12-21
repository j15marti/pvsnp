"""Exhaustive finite checks for the Toeplitz argument. Python 3, no dependencies."""
from collections import Counter

def apply(seed,v,d):
    return sum((((seed >> i) & reverse(v,d)).bit_count() & 1)<<i for i in range(d))

def reverse(v,d):
    return int(format(v,'0%db'%d)[::-1],2)

def check(d):
    seeds=range(1<<(2*d-1))
    for v in range(1,1<<d):
        assert Counter(apply(a,v,d) for a in seeds)=={b:1<<(d-1) for b in range(1<<d)}
    for a in seeds:
        for r in range(1,d):
            for v in range(1,1<<(r+1)):
                if all(((a>>i)&reverse(v,r+1)).bit_count()%2==0 for i in range(2*d-1-r)):
                    assert apply(a,v,d)==0
    print(d,len(seeds),len(seeds)*((1<<d)-1),'pairs OK')
for d in range(1,7):
    check(d)
