"""Simultaneous clean-run attack on addressed rows, Python 3.10+.
Affine masks use constant at bit 0, then data, one-hot address and gates.
Outputs are b first-endpoint membership bits. Verify full witnesses separately.
"""
from itertools import combinations,product
from random import Random

def pin(i): return 1<<(1+i)

def apply(mask,table):
    value=0
    while mask:
        v=mask&-mask
        value^=table[v.bit_length()-1]
        mask^=v
    return value

def attack(a,b,r,gates,out):
    n=2*a*b*r
    allj=(1<<a)-1
    vals=[allj]+[0]*n+[1<<j for j in range(a)]
    for l,h in gates:
        vals.append(apply(l,vals)&apply(h,vals))
    ans=[apply(v,vals) for v in out]
    slopes=[0]*(1+n+a)
    chosen=[]
    for j in range(a):
        for i in range(b):
            e=1-((ans[i]>>j)&1)
            for k in range(r):
                pos=(2*(j*b+i)+e)*r+k
                slopes[1+pos]=1<<len(chosen)
                chosen.append(pos)
    constraints=[]
    mixed=0
    for l,h in gates:
        x,y=apply(l,vals),apply(h,vals)
        u,v=apply(l,slopes),apply(h,slopes)
        if x in (0,allj):
            constraints.append(u)
            slope=v if x else 0
        elif y in (0,allj):
            constraints.append(v)
            slope=u if y else 0
        elif (x^y) in (0,allj):
            constraints.append(u^v)
            slope=0 if x^y else u
        else:
            constraints.extend([u,v])
            slope=0
            mixed+=1
        slopes.append(slope)
    constraints.extend(apply(v,slopes) for v in out)
    piv={}
    for row in constraints:
        while row:
            p=row.bit_length()-1
            if p not in piv:
                piv[p]=row
                break
            row^=piv[p]
    if len(piv)==len(chosen): return mixed,None
    z=1<<next(i for i in range(len(chosen)) if i not in piv)
    for p in sorted(piv):
        z|=((z&piv[p]).bit_count()%2)<<p
    assert all((z&v).bit_count()%2==0 for v in constraints)
    data=sum(1<<pos for i,pos in enumerate(chosen) if z>>i&1)
    j=((data&-data).bit_length()-1)//(2*b*r)
    state=1|(data<<1)|pin(n+j)
    for i,(l,h) in enumerate(gates):
        state|=pin(n+a+i)*(((l&state).bit_count()*(h&state).bit_count())%2)
    got=[(v&state).bit_count()%2 for v in out]
    assert got==[(v>>j)&1 for v in ans]
    assert any((data>>((2*(j*b+i)+1-v)*r))&((1<<r)-1) for i,v in enumerate(got))
    return mixed,(j,data,[1-v for v in got])

def solve(a,b,r):
    gates=[]
    def mul(l,h):
        gates.append((l,h))
        return pin(2*a*b*r+a+len(gates)-1)
    out=[]
    for i in range(b):
        def clean(j):
            y=1^pin(2*(j*b+i)*r)
            for t in range(1,r): y=mul(y,1^pin(2*(j*b+i)*r+t))
            return y
        x=clean(0)
        for j in range(1,a):
            x^=mul(pin(2*a*b*r+j),x^clean(j))
        out.append(x)
    return gates,out

def test():
    rng=Random(7)
    runs=0
    for a,b,r in product(range(2,6),range(1,5),range(1,5)):
        g,y=solve(a,b,r)
        assert len(g)==a*b*r-b and attack(a,b,r,g,y)==(0,None)
        for _ in range(20):
            m=2*a*b*r+a
            s=rng.randrange(a*b*r-b)
            gs=[tuple(rng.randrange(pin(m+j)) for _ in range(2)) for j in range(s)]
            out=[rng.randrange(pin(m+s)) for _ in range(b)]
            mixed,f=attack(a,b,r,gs,out)
            if a==2: assert mixed==0
            assert f is not None or s+mixed+b>=a*b*r
            runs+=1
    print(runs,"random circuit tests and 64 matching constructions passed")
    graphs=0
    for a,b,r,h in [(2,2,1,1),(2,1,2,2),(3,1,1,1)]:
        n=h+a*r+2*b
        for rows in product(range(1+2*((1<<r)-1)),repeat=a*b):
            for j in range(a):
                guard=set(range(h))
                cores=[set(range(h+i*r,h+(i+1)*r)) for i in range(a)]
                pairs=[set(range(h+a*r+2*i,h+a*r+2*i+2)) for i in range(b)]
                edges=set(combinations(range(n),2))
                def remove(x,y): edges.discard(tuple(sorted((x,y))))
                for pair in pairs: remove(*pair)
                for i,core in enumerate(cores):
                    for v in core:
                        for other in cores[:i]:
                            for w in other: remove(v,w)
                        if i!=j:
                            for w in guard: remove(v,w)
                        for t,pair in enumerate(pairs):
                            z=rows[i*b+t]
                            if z and ((1+(z-1)//2)>>(v-min(core)))&1:
                                remove(v,sorted(pair)[(z-1)%2])
                wins=[set(w) for w in combinations(range(n),h+r+b)
                      if set(combinations(w,2))<=edges]
                assert wins and all(guard|cores[j]<=w for w in wins)
                graphs+=1
    print(graphs,"graph/address checks passed")
if __name__=="__main__": test()
