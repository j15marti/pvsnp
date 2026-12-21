"""Finite checks for Online Prediction. Python 3.10+, no external packages.
These use exact counting for the toy learner, not an assumed SAT solver.
"""
from itertools import product, combinations
from math import log2

def can_cover(image,k,shifts):
    space=range(1<<k)
    return any(len({x^z for z in Z for x in image})==1<<k
               for Z in combinations(space,min(1<<k,shifts)))

def check_scores():
    total=0
    for m in range(1,4):
        for mask in range(1,1<<(1<<m)):
            T=[x for x in range(1<<m) if mask>>x&1]
            for k in range(m,-1,-1):
                if any(can_cover({sum((((x&r).bit_count()&1)<<j)
                                      for j,r in enumerate(rows)) for x in T},k,m+1)
                       for rows in product(range(1<<m),repeat=k)):
                    break
            assert log2(len(T))-1<=k<=log2(len(T))+log2(m+1)
            total+=1
    return total

def predict(hyp,D,i):
    eligible=[h for h in hyp if all(h[j]==y for j,y in D)]
    assert eligible
    return int(sum(h[i] for h in eligible)*2>len(eligible))

def check_replay():
    total=0
    for mask in range(1,256):
        H=[h for j,h in enumerate(product(range(2),repeat=3)) if mask>>j&1]
        for h in H:
            D=[]
            for i,y in enumerate(h):
                if predict(H,D,i)!=y:
                    D.append((i,y))
            assert len(D)<=log2(len(H))
            rebuilt=tuple(dict(D).get(i,predict(H,[(j,y) for j,y in D if j<i],i))
                          for i in range(3))
            assert rebuilt==h
            total+=1
    return total

def check_pairs():
    total=0
    for a,b in product(product('01*',repeat=4),repeat=2):
        agrees=all(x==y or '*' in (x,y) for x,y in zip(a,b))
        joint=any(all(x in ('*',v) and y in ('*',v) for x,y,v in zip(a,b,t))
                  for t in product('01',repeat=4))
        assert agrees==joint
        total+=1
    return total

if __name__=='__main__':
    print('exact shift-cover scores:',check_scores())
    print('ordered replay cases:',check_replay())
    print('compatibility pairs:',check_pairs())
    for s in range(1,10001):
        r=64*(s+1)**3
        assert 4*s*log2(2*(r*s+1))<=r
        assert (s+1)*(4*s-1)>4*s*s
    print('precision and mistake inequalities: 10000')
