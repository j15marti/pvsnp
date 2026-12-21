from base import pairs
from itertools import combinations

def rank(rows):
    basis={}
    for x in rows:
        while x:
            j=x.bit_length()
            if j not in basis:
                basis[j]=x
                break
            x^=basis[j]
    return len(basis)

def product(a,v,d):
    w=int(format(v,'0%db'%d)[::-1],2)
    return sum((((a>>i)&w).bit_count()%2)<<i for i in range(d))

def test(m):
    d=1<<m
    n=2*d-1
    half=(1<<(d//2))-1
    v1,v2=half,(half<<(d//2))^1
    assert rank(product(1<<j,v1,d)|(product(1<<j,v2,d)<<d) for j in range(n))==n
    print("Verified stacked selector rank",n)
    prior=set(range(1<<n))
    joint=prior
    incumbents=[]
    for s in range(5):
        candidates=pairs(m,s)
        scores=[0]*(1<<n)
        for v,ps in candidates.items():
            lookup=[d-min((y^p).bit_count() for p in ps) for y in range(1<<d)]
            vr=int(format(v,'0%db'%d)[::-1],2)
            parity=[(i&vr).bit_count()%2 for i in range(1<<d)]
            for a in range(1<<n):
                y=sum(parity[(a>>i)&((1<<d)-1)]<<i for i in range(d))
                scores[a]=max(scores[a],lookup[y])
        M=min(scores)
        opt={a for a,b in enumerate(scores) if b==M}
        joint=joint&opt
        h=0
        z=scores
        while len(z)>1:
            z=[max(z[i],z[i+1]) for i in range(0,len(z),2)]
            if min(z)>M:break
            h+=1
        print('m s M minimizers adjacent cumulative prefix',m,s,M,len(opt),len(opt&prior),len(joint),h,flush=True)
        incumbents.append(opt)
        prior=opt
    print('all pairs',[(i,j,len(x&y)) for (i,x),(j,y) in combinations(enumerate(incumbents),2)])
for m in (2,3):
    test(m)

def corner_checks():
    for m in (2,3):
        d=1<<m
        for h in range(d+1):
            for v in range(1<<(d-1),1<<d):
                images=[product(1<<j,v,d) for j in range(h)]
                assert all(x<1<<h for x in images)
                assert rank(images)==h
    print("corner checks passed")

def walk_checks():
    for d in range(1,13):
        for c in range(1,d+1):
            hits=end=0
            for path in range(1<<d):
                v=peak=0
                for i in range(d):
                    v+=1 if path>>i&1 else -1
                    peak=max(peak,v)
                hits+=peak>=c
                end+=v>=c
            assert hits<=2*end
    print("walk checks passed")
corner_checks()
walk_checks()
