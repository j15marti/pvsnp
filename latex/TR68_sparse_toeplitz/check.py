"""Exhaustive checks on toy parameters for TR68. No external packages."""
from itertools import combinations, product
from math import prod
def balance():
    count=0
    for p in (3,5,7,11):
        low=32
        for block in range(4):
            for x in range(16):
                base=(16*block+x)*low
                result=[base+((b-base)%p)+p*z for b in range(p) for z in range(low//p)]
                assert sorted(result)==list(range(base,base+p*(low//p)))
                for y in result:
                    for offset in range(-64,65):
                        assert (y+offset)//low-base//low in (offset//low,offset//low+1)
                        assert ((y+offset)%p==y%p)==(offset%p==0)
                        count+=1
    return count
def chunks():
    count=0
    # Four chunks of two bits. Two chunks live, two selected by other label.
    for live in combinations(range(4),2):
        fixed=sorted(set(range(4))-set(live))
        for values in product(range(4),repeat=2):
            base=sum(x<<(2*i) for x,i in zip(values,fixed))
            for delta in range(256):
                for u in range(16):
                    x=base+sum(((u>>(2*j))&3)<<(2*i) for j,i in enumerate(live))
                    for i in fixed:
                        pos=2*i
                        carry=((x % (1<<pos))+(delta % (1<<pos)))>>pos
                        assert ((x+delta)>>pos)&3==(((base>>pos)+(delta>>pos)+carry)&3)
                        count+=1
    return count
def periods():
    # A nonzero offset below the product of two distinct primes
    # cannot disable both labels.
    primes=(11,13,17,19,23,29,31,37)
    assert prod(primes[:2])>128
    for shifts in combinations(range(1,128),2):
        bad=[p for p in primes if any(j%p==0 for j in shifts)]
        assert len(bad)<=2
    return 127*126//2
print('balance and offset checks',balance())
print('fixed chunk carry checks',chunks())
print('two-offset sets',periods())
