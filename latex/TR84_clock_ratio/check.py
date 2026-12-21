"""TR84-87 finite checks. Python 3.10+. Uses no external packages."""
from functools import cache
from itertools import combinations
from math import comb,factorial

def D(u):
    return u*(u+2)

def number(m,b):
    @cache
    def count(j,h):
        u=m+2+j
        a=D(u)-D(u-h)
        return u*u+sum(comb(a,t)*count(j+t,t) for t in range(1,min(a,b-j)+1))
    return count(0,m+2)

def subset(n,k,r):
    assert 0<=r<comb(n,k)
    ans=[]
    for i in range(n):
        if not k: break
        t=comb(n-i-1,k-1)
        if r<t:
            ans.append(i)
            k-=1
        else:
            r-=t
    return ans

def unrank(m,b,index):
    @cache
    def count(j,h):
        u=m+2+j
        a=D(u)-D(u-h)
        return u*u+sum(comb(a,t)*count(j+t,t) for t in range(1,min(a,b-j)+1))
    j,h=0,m+2
    result=[]
    assert 0<=index<count(j,h)
    while True:
        u=m+2+j
        if index<u*u:
            return tuple(result),divmod(index,u)
        index-=u*u
        choices=[('N',x) for x in range(u-h,u)]
        choices.extend((op,x,y) for op in ('A','O') for y in range(u-h,u) for x in range(y+1))
        a=len(choices)
        assert a==D(u)-D(u-h)
        for t in range(1,min(a,b-j)+1):
            sub=count(j+t,t)
            if index>=comb(a,t)*sub:
                index-=comb(a,t)*sub
            else:
                rank,index=divmod(index,sub)
                result.append(tuple(choices[i] for i in subset(a,t,rank)))
                j,h=j+t,t
                break
        else: raise ValueError('index outside enumeration')

def eval_pair(m,obj):
    levels,(x,y)=obj
    d=1<<m
    mask=(1<<d)-1
    w=[0,mask]+[sum(((i>>j)&1)<<i for i in range(d)) for j in range(m)]
    for layer in levels:
        for gate in layer:
            op,a=gate[:2]
            w.append(mask^w[a] if op=='N' else w[a]&w[gate[2]] if op=='A' else w[a]|w[gate[2]])
    return w[x],w[y]

def tables():
    for m,b,expected in [(2,0,8),(2,1,26),(2,2,48),(3,1,60),(3,2,216)]:
        d=1<<m
        n=number(m,b)
        objs={unrank(m,b,i) for i in range(n)}
        assert len(objs)==n
        pairs={eval_pair(m,o) for o in objs}
        legal=sum(d<=3*v.bit_count()<=2*d for v,p in pairs)
        assert legal==expected
        print('m, budget, descriptions, legal distinct pairs:',m,b,n,legal)

def product(seed,v,d):
    return [
        sum((seed>>(d-1+i-j))&1 for j in range(d) if v>>j&1)%2 for i in range(d)]
def reconstruct(d,v,lo,out,free):
    first=(v&-v).bit_length()-1
    positions=[d-1+i-first for i in range(lo,lo+len(out))]
    seed=sum(((free>>i)&1)<<pos for i,pos in enumerate(j for j in range(2*d-1) if j not in positions))
    for i,pos in enumerate(positions):
        bit=out[i]^product(seed,v,d)[lo+i]
        seed|=bit<<pos
    return seed

def pivots():
    total=0
    for d in (2,4):
        for v in range(1,1<<d):
            first=(v&-v).bit_length()-1
            for lo,hi in combinations(range(d+1),2):
                start=d-1+lo-first
                free=[i for i in range(2*d-1) if not start<=i<start+hi-lo]
                for seed in range(1<<(2*d-1)):
                    bits=sum(((seed>>j)&1)<<i for i,j in enumerate(free))
                    out=product(seed,v,d)[lo:hi]
                    assert reconstruct(d,v,lo,out,bits)==seed
                    total+=1
    print('pivot reconstructions:',total)

def tail():
    checks=0
    for n in range(1,13):
        for w in range(n+1):
            assert [tuple(subset(n,w,i)) for i in range(comb(n,w))]==list(combinations(range(n),w))
            checks+=comb(n,w)
    print('match patterns:',checks)
if __name__=='__main__':
    tables()
    pivots()
    tail()

def savings(m):
    from math import log2
    b=1<<(2*m//5)
    u=sum((m+2+j)**2*D(m+2+j)**j//factorial(j) for j in range(b+1))
    c=number(m,b)
    print('m, b, log2(U/C):',m,b,round(log2(u)-log2(c),4))
if __name__=='__main__':
    for m in (8,10,12,15,17,18,20):
        savings(m)
