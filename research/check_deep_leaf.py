"""Run python3 -I research/check_deep_leaf.py. Finite checks only.
Field and symbolic circuit helpers adapted from check_last_bank.py (U3855-58).
"""
from fractions import Fraction
from itertools import product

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


def pivot_leaves(gates,out,s,d):
    # Low s bits removable, next s retained, then the constant one.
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
    yield from rec(gates,out,[1<<i for i in range(s)],(1<<s)-1,0)


def evaluate(gs,ans,values,s):
    for i,(a,b) in enumerate(gs):
        if a is not None:
            values |= (parity(values&a)&parity(values&b)) << (2*s+1+i)
    return parity(values&ans),values



def deep(reset):
    # c=4, n=3, m=2. Retained core x,b. Mix the label x AND b into z.
    s = 11 if reset else 13
    one = 1<<(2*s)
    x,b = 1<<s,2<<s
    gates = []
    def gate(a,b):
        gates.append((a,b))
        return 1<<(2*s+len(gates))
    mix = gate(x,b)
    z = [1<<i for i in range(4)]
    z[0] ^= mix
    v = [0]*4
    for i,j in product(range(3),range(2)):
        p = (4<<s if reset else 1<<11)<<j
        v[i+j] ^= gate(1<<(8+i),p)
    w = [0]*4
    for i,j in product(range(4),repeat=2):
        label = gate(z[i],v[j])
        coeff = mul(1<<i,1<<j,4)
        for a in range(4):
            if coeff>>a&1:
                w[a] ^= label
    q = 0
    for j in range(4):
        q ^= gate(1<<(4+j),w[j])
    out = gate(x,one^b^q) if reset else q
    leaves = list(pivot_leaves(gates,out,s,s))
    assert sum(Fraction(1,1<<leaf[-1]) for leaf in leaves)==1
    # Check all points at test settings and every leaf at recovery.
    seen=set()
    total=0
    for gs,ans,bank,rem,d in leaves:
        assert sum(a is None for a,_ in gs)==d
        assert not any(a is not None and (a|b0)&rem for a,b0 in gs)
        for v0 in range(1<<rem.bit_count()):
            val=0
            for j,i in enumerate(i for i in range(s) if rem>>i&1):
                val |= ((v0>>j)&1)<<i
            y,labels = evaluate(gs,ans,one|x|val|((4<<s) if reset else 0),s)
            raw=sum(parity(row&labels)<<i for i,row in enumerate(bank))
            assert raw not in seen
            seen.add(raw)
            p=1 if reset else raw>>11
            assert y==int(reset)^parity((raw>>4)&15&mul(raw&15,poly((raw>>8)&7,p),4))
            total+=(-1)**y
        if reset:
            for u,h in product(range(2),repeat=2):
                y,_=evaluate(gs,ans,one|x*u|b*h,s)
                assert y==u*(1-h)
    exponent=7 if reset else 9
    assert len(seen)==1<<s
    assert Fraction(total,1<<s).denominator==1<<exponent
    assert max(t[-1] for t in leaves)>=exponent
    print("Reset" if reset else "Projection",len(seen),"points, denominator exponent",exponent,
          "maximum depth",max(t[-1] for t in leaves))


def hull_test():
    # D=1, q=2, all 256 verifier tables.
    for tab in range(256):
        sets=[[i for i in range(4) if tab>>(4*x+i)&1] for x in range(2)]
        hulls=[list(range(4)) if len(w)==3 else w for w in sets]
        peak=1
        for xi,u in product(range(2),range(4)):
            z=0
            for x,t,b in product(range(2),range(4),range(2)):
                answer=any(parity(t&w)==b for w in sets[x])
                z+=(-1)**(answer^b^parity(t&u)^(xi*x))
            coef=Fraction(z,16)
            assert coef==-sum(Fraction((-1)**(xi*x),2*len(h))
                              for x,h in enumerate(hulls) if u in h)
            peak=max(peak,coef.denominator)
        assert (peak==8)==bool(sum(len(h)==4 for h in hulls)%2)
    print("Hull identity and sharpness: 256 verifier tables")


def sensitivity():
    for c in (4,8,16,32):
        n,m=c//2+1,c//2
        def q(j,z,a,p):
            s=parity(j)
            tj=(j&~1)^(((1<<c)-1)*s)
            return parity(tj&mul(z,poly(a,p),c))
        assert q(1,1,1,1)==1
        for i,k in enumerate((c,c,n,m)):
            for bit in range(k):
                x=[1]*4
                x[i]^=1<<bit
                assert q(*x)==0
        # Two prefix bits, two payload bits, three witness bits.
        def decision(x,t,b,j,z,a,p):
            W = [7] if x==15 else range(8) if x==4 else [0] if x<4 else []
            return any(parity(t&w)^q(j,z,a,p)==b for w in W)
        pin=[15,0,1,1,1,1,1]
        assert decision(*pin)
        for i,k in enumerate((4,3,1,c,c,n,m)):
            for bit in range(k):
                x=pin.copy()
                x[i]^=1<<bit
                assert not decision(*x)
    for a,b in product(range(2),repeat=2):
        assert sum(y==(a&b) for y in (a,b,0))>=2
    print("All raw neighbors at four widths and two-sided mixture passed")


if __name__=="__main__":
    deep(True)
    deep(False)
    hull_test()
    sensitivity()
