"""Round-trip the circuit, interval match rank, free bits and mask.
The public finite test parameters do not include machine header bits."""
from math import comb, factorial
from random import Random
from check import D, number, unrank, eval_pair, subset

def threshold(m,b,n):
    U=sum((m+2+j)**2*D(m+2+j)**j//factorial(j) for j in range(b+1))
    total=0
    for k in range(n,-1,-1):
        c=comb(n,k)
        if (total+c)*U>=1<<n:
            return k+1,total
        total+=c
    raise AssertionError

def unpack(rank,n,k):
    for w in range(k,n+1):
        c=comb(n,w)
        if rank<c:
            return set(subset(n,w,rank))
        rank-=c
    raise ValueError

def pack(indices,n,k):
    w=len(indices)
    assert w>=k
    rank=sum(comb(n,t) for t in range(k,w))
    for i in range(n):
        if not w:break
        if i in indices:
            w-=1
        else:
            rank+=comb(n-1-i,w-1)
    return rank

def solve(m,b,lo,n,k,rank,mask,free,code):
    d=1<<m
    v,p=eval_pair(m,unrank(m,b,rank))
    matches=unpack(code,n,k)
    cols=[j for j in range(d) if (v>>j)&1]
    start=d-1+lo-cols[0]
    y=(free&((1<<start)-1))|((free>>start)<<(start+n))
    for i in range(lo,lo+n):
        bit=((p>>i)&1)^(i-lo not in matches)
        for j in cols[1:]:
            bit^=(y>>(d-1+i-j))&1
        y|=bit<<(d-1+i-cols[0])
    return y^mask

def main():
    rng=Random(84)
    m,b,lo,n=9,8,17,450
    d=1<<m
    k,H=threshold(m,b,n)
    assert k<=n
    C=number(m,b)
    for t in range(24):
        while True:
            rank=rng.randrange(C)
            v,p=eval_pair(m,unrank(m,b,rank))
            if d<=3*v.bit_count()<=2*d:break
        mask=rng.getrandbits(2*d-1)
        code=[0,H-1,rng.randrange(H)][t%3]
        free=rng.getrandbits(2*d-1-n)
        seed=solve(m,b,lo,n,k,rank,mask,free,code)
        masked=seed^mask
        rev=int(format(v,'0%db'%d)[::-1],2)
        correct={i-lo for i in range(lo,lo+n)
                 if (((masked>>i)&rev).bit_count()&1)==((p>>i)&1)}
        assert len(correct)>=k
        start=d-1+lo-((v&-v).bit_length()-1)
        saved=(masked&((1<<start)-1))|((masked>>(start+n))<<start)
        assert (pack(correct,n,k),saved)==(code,free)
        assert solve(m,b,lo,n,k,rank,mask,saved,pack(correct,n,k))==seed
    print('24 successful round trips; m,b,n,k:',m,b,n,k)
if __name__=='__main__':
    main()
