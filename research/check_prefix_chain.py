"""Finite checks for prefix_chain.md. Python 3.10+, no dependencies."""
from itertools import product,combinations
from math import comb

def rank(rows):
    basis={}
    for x in rows:
        while x:
            i=x.bit_length()-1
            if i not in basis:
                basis[i]=x
                break
            x ^= basis[i]
    return len(basis)

def dot(a,b):
    return (a & b).bit_count() & 1

def tail(x,y,masks):
    f=dot(x[-1],y[-1])
    for i in reversed(range(len(x)-1)):
        f=dot(x[i],y[i]) ^ (masks[i]&f)
    return f

def coeff(x,masks,widths):
    row=offset=0
    take=1
    for v,b,w in zip(x,list(masks)+[1],widths):
        row |= (take*v)<<offset
        offset+=w
        take &= b
    return row

def check_prefix():
    cases=0
    for d in range(1,5):
        for widths in product((1,2),repeat=d):
            rows=[]
            for x in product(*(range(1<<m) for m in widths)):
                masks=[a&1 for a in x[:-1]]
                row=coeff(x,masks,widths)
                rows.append(row)
                for z in range(1<<sum(widths)):
                    y=[(z>>sum(widths[:i]))% (1<<m) for i,m in enumerate(widths)]
                    assert dot(row,z)==tail(x,y,masks)
                    cases+=1
            assert rank(rows)==sum(widths)
    print('prefix evaluations:',cases)

def stops(r):
    events=[(1<<i)|(1<<j) for i,j in combinations(range(r),2)]
    events += [1<<i for i in range(r)]
    d=len(events)+1
    codes=events+[0]
    for i,c in enumerate(codes):
        assert next((j for j,e in enumerate(events) if c&e==e),d-1)==i
    return d

def check_shared():
    for r in range(1,13):
        d=stops(r)
        assert d==1+r+comb(r,2)
    for m in range(1,5):
        for d in range(2,8):
            for delta in [0,1,m]:
                # Translated windows in one physical Y bank.
                D=[[1<<(i*delta+j) for j in range(m)] for i in range(d)]
                rows=[]
                for s in range(d):
                    for x in range(1<<m):
                        row=0
                        for i in range(s+1):
                            for j,col in enumerate(D[i]):
                                if x>>j&1: row ^= col
                        rows.append(row)
                assert rank(rows)==rank(sum(D,[]))==m+(d-1)*delta
    print('quadratic stops r=1..12 and 84 shared layouts passed')

def check_last():
    total=0
    for m in (1,2,3):
        slopes=[]
        for w in range(1<<(2*m)):
            q=dot(w,(w>>m)&((1<<m)-1))
            slopes.append(w)
            for a,t in product(range(1<<(2*m)),(0,1)):
                assert (q^(dot(w,a)&t))==(q if not t else q^dot(w,a))
                total+=1
        assert rank(slopes)==2*m
    print('terminal gate cases:',total)

def check_witness():
    count=0
    for r in range(1,6):
        k=max(2,r)
        for s in range(1<<r):
            w={2*i+((s>>i)&1) for i in range(k)}
            edges=set(combinations(sorted(w),2))
            assert [v for v in combinations(range(2*k),k)
                    if all(e in edges for e in combinations(v,2))]==[tuple(sorted(w))]
            assert sum((2*i+1 in w)<<i for i in range(r))==s
            count+=1
    print('unique clique codes:',count)

if __name__=='__main__':
    check_prefix()
    check_last()
    check_shared()
    check_witness()
