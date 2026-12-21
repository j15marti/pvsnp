"""Small exhaustive controls for TR72-75. Python 3.10 or later."""
from itertools import combinations

def support(v):
    while v:
        bit=v & -v
        yield bit.bit_length()-1
        v-=bit

def mul(a,b):
    result=0
    for i in support(b):
        result ^= a<<i
    return result

def project(b,F,Q,v,d):
    # b has 4d positions. The base index is 2d.
    a=(mul(b,F)>>(d+1))&((1<<(2*d-1))-1)
    y=(mul(a,v)>>(d-1))&((1<<d)-1)
    g=mul(mul(F,Q),v)
    lo=Q.bit_length()-1
    mask=((1<<d)-1)^((1<<lo)-1)
    assert (mul(y,Q)&mask)==((mul(b,g)>>(2*d))&mask)

def windows():
    count=0
    d=4
    for b in [1<<j for j in range(4*d)]:
        for F in range(1,8):
            for Q in range(1,8):
                for v in range(1,1<<d):
                    project(b,F,Q,v,d)
                    count+=1
    return count

def universal():
    count=0
    for k in range(1,5):
        catalog=[1+(1<<j) for j in range(1,k+1)]
        catalog+=list(range(1,1<<(k+1),2))
        F=1
        for p in catalog:
            F=mul(F,p)
        for p in catalog:
            quotient=0
            rest=F
            while rest.bit_length()>=p.bit_length():
                pos=rest.bit_length()-p.bit_length()
                quotient^=1<<pos
                rest^=p<<pos
            assert rest==0
            for v in range(1,256):
                assert mul(F,v)==mul(quotient,mul(p,v))
                count+=1
    return count

def escape():
    K=32
    B=8
    d=2097152
    points=[B*(2*K*K*i+i*i) for i in range(K)]
    assert max(points)<d//2
    diffs=[x-y for x in points for y in points if x!=y]
    assert len(set(diffs))==K*(K-1)
    v=((1<<(d//2))-1)^sum(1<<p for p in points)
    count=0
    for size in (1,2,3):
        for tail in combinations([1,2,5,8,64,16392,16408,32800,4096],size-1):
            Q=1+sum(1<<t for t in tail)
            for F in range(1,1<<(B//2)):
                assert 2*mul(mul(v,F),Q).bit_count()>=K-size*(size-1)-2*size*size
                count+=1
    return count

if __name__=='__main__':
    print('window identities',windows())
    print('catalog products',universal())
    print('escape cases',escape())
