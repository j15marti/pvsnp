"""Finite diagnostics for shared_selector.md. Python 3.10+ with NumPy.
Run python3 -I research/check_shared_selector.py. Field helpers from U3860.
"""
from fractions import Fraction
from itertools import product
import numpy as np


def parity(x):
    return x.bit_count() & 1


def poly(x,y):
    z = 0
    while x:
        if x & 1:
            z ^= y
        x >>= 1
        y <<= 1
    return z


def mul(x,y,c):
    if c == 1:
        return x & y
    h = c//2
    mask = (1<<h)-1
    a,b = x&mask,x>>h
    d,e = y&mask,y>>h
    be = mul(b,e,h)
    # theta is the highest basis vector at each stage.
    low = mul(a,d,h)^mul(be,1<<(h-1),h)
    high = mul(a,e,h)^mul(b,d,h)^be
    return low | (high<<h)



def spectrum(table):
    a = [1-2*x for x in table]
    h = 1
    while h < len(a):
        for j in range(0,len(a),2*h):
            for i in range(j,j+h):
                a[i],a[i+h] = a[i]+a[i+h],a[i]-a[i+h]
        h *= 2
    return {i:Fraction(v,h).denominator.bit_length()-1
            for i,v in enumerate(a) if v}


def bits(t):
    return [(t>>i)&1 for i in range(4)]


def rule(f,x,y):
    return max(v+x*(i&1)+y*(i>>1) for i,v in spectrum(f).items())


def blocks():
    count=0
    for i,j in product(range(1,15),repeat=2):
        a,b=bits(i),bits(j)
        x,y=max(spectrum(a).values()),max(spectrum(b).values())
        for t in range(16):
            f=bits(t)
            tab=[f[u+2*v] for u,v in product(a,b)]
            g=max(spectrum(tab).values())
            assert g==rule(f,x,y)
            count+=1
    print("Independent composition tables:",count)


def walsh_exponent(a):
    # Exact integer Walsh transform. Largest table has 2^22 entries.
    h=1
    while h<a.size:
        r=a.reshape(-1,2,h)
        x,y=r[:,0,:],r[:,1,:]
        tmp=x-y
        x+=y
        y[:]=tmp
        h*=2
    v=int(np.bitwise_or.reduce(a.ravel()))
    assert v
    return h.bit_length()-(v&-v).bit_length()


def shared():
    for fixed in (True,False):
        pvals=[1] if fixed else range(4)
        private=[mul(z,poly(a,p),4) for z,a,p in product(range(16),range(8),pvals)]
        table=np.array([[parity(j&u) for u in private] for j in range(16)],dtype=np.int8)
        idx=table[:,:,None]+2*table[:,None,:]
        e=3 if fixed else 5
        for t in range(1,15):
            f=bits(t)
            signs=np.array([1-2*x for x in f],dtype=np.int32)
            assert walsh_exponent(signs[idx])==4+rule(f,e,e)
        print("Shared selector:",14,"outer bits tested at",idx.size,"points each")


def exceptions():
    # Enumerate annihilators as spans and all cosets. An early leaf has i<d.
    count=0
    for c in range(2,5):
        slopes={1+2*j for j in range(1<<c)}
        ambient=range(2<<c)
        spaces={frozenset([0])}
        for i in range(c+1):
            for w in spaces:
                assert len(w)==1<<i
                assert 2*len(slopes & w)<=1<<i
                if i<c:
                    for offset in ambient:
                        event=w|{offset^x for x in w}
                        assert len(slopes & event)<=1<<i
                        count+=1
            if i<c:
                spaces={frozenset(w|{v^x for x in w}) for w in spaces
                        for v in ambient if v not in w}
    for a,b in product(range(101),repeat=2):
        p,delta=Fraction(a,100),Fraction(b,100)
        if 3*p<=2+delta:
            continue
        alpha,beta=2*p-1-delta,1-p
        mix=1/(2-alpha-beta)
        assert 0<=mix<=1
        assert mix*alpha+1-mix==mix*(1-beta)==p/(2-p+delta)>Fraction(1,2)
    print("Early subspace/coset tests:",count)


def neighbours():
    for k in (1,2,3,4,5):
        def mask(j,blocks):
            tj=(j&~1)^(15*parity(j))
            return sum(parity(tj&mul(z,poly(a,p),4)) for z,a,p in blocks)%2
        blocks=[[1,1,1] for _ in range(k)]
        y=mask(1,blocks)
        for i in range(4):
            assert (mask(1^(1<<i),blocks)^y)==k%2
        for block in blocks:
            for a,n in enumerate((4,3,2)):
                for j in range(n):
                    block[a]^=1<<j
                    assert mask(1,blocks)!=y
                    block[a]^=1<<j
    print("Odd and even selector controls passed")


def pivot_leaves(gates,out,s,d,rem):
    # The chosen mask rem specifies removable pins.
    one = 1<<(2*s)
    def rec(gs,ans,bank,rem,depth):
        for i,(a,b) in enumerate(gs):
            if depth == d:
                break
            if a is None or not (a|b)&rem:
                continue
            if not a&rem:
                a,b = b,a
            bit = (a&rem)&-(a&rem)
            label = 1<<(2*s+1+i)
            for reply in (0,1):
                replacement = (a^bit) ^ (reply*one)
                def sub(x):
                    if x is None:
                        return None
                    if x&label:
                        x ^= label
                        if reply:
                            x ^= b
                    if x&bit:
                        x ^= bit^replacement
                    return x
                new = [(None,None) if t==i else (sub(l),sub(r))
                       for t,(l,r) in enumerate(gs)]
                yield from rec(new,sub(ans),list(map(sub,bank)),rem^bit,depth+1)
            return
        yield gs,ans,bank,rem,depth
    yield from rec(gates,out,[1<<i for i in range(s)],rem,0)


def evaluate(gs,ans,values,s):
    for i,(a,b) in enumerate(gs):
        if a is not None:
            values |= (parity(values&a)&parity(values&b)) << (2*s+1+i)
    return parity(values&ans),values



def recover(k,outer):
    # c=4, n=3, m=2, one physical J, k private blocks, symbolic core.
    s=6+9*k
    one=1<<(2*s)
    x,b=16,32
    gates=[]
    def gate(u,v):
        gates.append((u,v))
        return 1<<(2*s+len(gates))
    q=0
    blocks=[]
    for r in range(k):
        start=6+9*r
        blocks.append(start)
        z=[1<<(start+i) for i in range(4)]
        v=[0]*4
        for i,j in product(range(3),range(2)):
            v[i+j]^=gate(1<<(start+4+i),1<<(start+7+j))
        w=[0]*4
        for i,j in product(range(4),repeat=2):
            t=gate(z[i],v[j])
            for a in range(4):
                if mul(1<<i,1<<j,4)>>a&1:
                    w[a]^=t
        bit=0
        for j in range(4):
            bit^=gate(1<<j,w[j])
        if outer=="OR" and r:
            q^=bit^gate(q,bit)
        else:
            q^=bit
    out=gate(x,one^b^q)
    for r,start in enumerate(blocks):
        last=r==k-1
        d=7 if last else 3
        rem=(127<<start)|(15 if last else 0)
        gates,out,_,_,_=next(y for y in pivot_leaves(gates,out,s,d,rem) if y[-1]>=d)
        keep=~((511<<start)|rem)
        gates=[(a&keep,v&keep) if a is not None else (None,None) for a,v in gates]
        out&=keep
    assert sum(a is None for a,_ in gates)==4+3*k
    for u,h in product(range(2),repeat=2):
        assert evaluate(gates,out,one|x*u|b*h,s)[0]==u*(1-h)
    print(outer,k,"blocks recovered, pivots",4+3*k)


if __name__=="__main__":
    blocks()
    shared()
    exceptions()
    neighbours()
    for op in ("XOR","OR"):
        recover(5,op)
