"""Common-kernel forced cube. Python 3.10+, no dependencies."""
from itertools import product
from random import Random

def reservoir(b,r,cols):
    assert len(cols)==2*b*r and r>0
    base={}
    fixed={}
    free={}
    for i in range(b):
        both=[]
        for e in range(2):
            trial=base.copy()
            for j in range(r):
                k=(2*i+e)*r+j
                x,y=cols[k],1<<k
                while x:
                    p=x.bit_length()
                    if p not in trial:
                        trial[p]=(x,y)
                        break
                    a,c=trial[p]
                    x^=a
                    y^=c
                if not x:
                    both.append(y)
                    break
            else:
                fixed[i]=e
                base=trial
                break
        else:
            free[i]=both
    assert len(base)==r*len(fixed)
    return fixed,free

def sample(free,z):
    out=0
    for vectors,choice in zip(free.values(),z):
        out^=vectors[choice]
    return out

def test():
    rng=Random(53)
    matrices=graphs=0
    for b in range(1,7):
        for r in range(1,6):
            for d in range(b*r+2):
                for _ in range(4):
                    cols=[rng.getrandbits(d) for _ in range(2*b*r)]
                    fixed,free=reservoir(b,r,cols)
                    assert len(free)>=b-d//r
                    matrices+=1
                    mask=(1<<r)-1
                    for z in product(range(2),repeat=len(free)):
                        graphs+=1
                        x=sample(free,z)
                        value=0
                        for j,c in enumerate(cols):
                            if x>>j&1: value^=c
                        assert not value
                        for i,e in fixed.items():
                            assert not x>>((2*i+1-e)*r)&mask
                        for i,e in zip(free,z):
                            assert x>>((2*i+e)*r)&mask
                            assert not x>>((2*i+1-e)*r)&mask
                        delta=x^sample(free,[0]*len(z))
                        for (u,v),e in zip(free.values(),z):
                            if e: delta^=u^v
                        assert not delta
    print(matrices,"matrices,",graphs,"YES graphs passed")

if __name__=="__main__": test()
