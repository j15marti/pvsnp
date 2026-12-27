#!/usr/bin/env python3
"""Finite checks of modular coordinate, CRT, and same-point identities.
This is not a polynomial-time unrestricted SAT evaluator: enumeration is deliberate.
"""
from itertools import product
import math
import random
from functools import reduce

def mul8(a,b):
    out=0
    while b:
        if b&1: out^=a
        b>>=1; a<<=1
        if a&8: a^=0b1011
    return out

def valid(formula,x):
    return all(any(x[abs(i)-1] == int(i>0) for i in clause) for clause in formula)

def eval_set(W,r,add,mul,zero=0,start=(),return_coords=False):
    total=zero
    counts=[0,0,0]
    for w in W:
        if w[:len(start)]!=start: continue
        z=1
        for bit,v in zip(w,r):
            if bit: z=mul(z,v)
        total=add(total,z)
        if return_coords:
            for j in range(3): counts[j]+=(z>>j)&1
    if return_coords:
        return total,counts
    return total

def recover(W,r,add,mul):
    val=eval_set(W,r,add,mul)
    calls=1
    if not val: return None,calls
    prefix=()
    for _ in r:
        left=eval_set(W,r,add,mul,start=prefix+(0,))
        calls+=1
        if left:
            val=left
            prefix+=(0,)
        else:
            prefix+=(1,)
        # On a right choice, the parent equals the right value because left=0.
        assert val==eval_set(W,r,add,mul,start=prefix)
        assert val!=0
    assert prefix in W
    return prefix,calls

def crt(res,primes):
    M=math.prod(primes)
    return sum(a*(M//p)*pow(M//p,-1,p) for a,p in zip(res,primes))%M

def test():
    rng=random.Random(20261227)
    all_x=list(product((0,1),repeat=5))
    primes=[5,7,11]
    coordinate_checks=prefix_checks=crt_checks=0
    for _ in range(200):
        formula=[tuple(rng.choice((-1,1))*rng.randint(1,5)
                       for _ in range(3)) for __ in range(rng.randint(0,15))]
        W=[x for x in all_x if valid(formula,x)]
        a=[rng.randrange(8) for _ in range(5)]
        v,c=eval_set(W,a,lambda x,y:x^y,mul8,return_coords=True)
        assert v==sum((k%2)<<j for j,k in enumerate(c))
        coordinate_checks+=1
        witness,calls=recover(W,a,lambda x,y:x^y,mul8)
        assert calls<=6 and (witness is None or valid(formula,witness))
        prefix_checks+=1
        for p in primes:
            r=[rng.randrange(p) for _ in range(5)]
            witness,calls=recover(W,r,lambda x,y:(x+y)%p,lambda x,y:(x*y)%p)
            assert calls<=6 and (witness is None or valid(formula,witness))
            prefix_checks+=1
        residues=[eval_set(W,[1]*5,lambda x,y:(x+y)%p,lambda x,y:(x*y)%p)
                  for p in primes]
        assert crt(residues,primes)==len(W)
        crt_checks+=1
    # Exhaustive random-point lower bound for every multilinear 0/1 polynomial in 3 vars.
    X=list(product((0,1),repeat=3))
    grid=list(product(range(3),repeat=3))
    sharp=0
    for mask in range(1,1<<len(X)):
        W=[x for i,x in enumerate(X) if mask>>i&1]
        nz=sum(bool(eval_set(W,r,lambda a,b:(a+b)%3,lambda a,b:(a*b)%3))
               for r in grid)
        assert nz>=8  # (1-1/3)^3 * 3^3
        if nz==8: sharp+=1
    assert sum(bool(eval_set(X,r,lambda a,b:(a+b)%3,lambda a,b:(a*b)%3))
               for r in grid)==8
    # Unit-clause contradiction: ordinary arithmetic is not the multilinear extension.
    assert (2*(1-2))%3 != 0
    print("GF(8) coordinate reductions:",coordinate_checks)
    print("same-point prefix recovery trials:",prefix_checks)
    print("CRT reconstructions:",crt_checks)
    print("random-point bound: 255 nonzero polynomials, sharp cases:",sharp)

if __name__=='__main__': test()
