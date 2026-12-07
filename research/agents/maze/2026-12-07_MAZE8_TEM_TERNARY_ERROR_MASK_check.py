from itertools import product
from collections import Counter
from math import comb

def compile_mask(signs, h):
    # q disjoint path-incidence repetition-code blocks; distance h.
    q=len(signs); y=3+q*(h-1); gates=[]; clauses=[]; outputs=[]
    def add(a,b,fn):
        nonlocal y
        c=y; y+=1; gates.append((a,b,c,fn))
        for A,B in product(range(2),repeat=2):
            wrong=1-fn(A,B)
            clauses.append(tuple((j,1-v) for j,v in ((a,A),(b,B),(c,wrong))))
        return c
    for j,s in enumerate(signs):
        f1=add(0,1,lambda a,b,s=s:(a==s[0])*(b==s[1]))
        f=add(f1,2,lambda a,b,s=s:a*(b==s[2]))
        for i in range(h):
            terms=[3+j*(h-1)+p for p in range(h-1) if p in (i-1,i)]
            if i==0: terms.append(f)
            u=terms[0]
            for v in terms[1:]: u=add(u,v,lambda a,b:a^b)
            outputs.append(u)
    d0,d1=y,y+1
    for u in outputs:
        for a,b in product(range(2),repeat=2):
            clauses.append(((u,0),(d0,a),(d1,b)))
    assert all(len({i for i,_ in c})==3 for c in clauses)
    return y+2,gates,outputs,clauses

def check(signs,h):
    n,gates,outputs,clauses=compile_mask(signs,h)
    q=len(signs); a0=3+q*(h-1); t=len(gates)+len(outputs)
    checks=0; hist=[Counter() for _ in range(8)]; perfect=[0]*8
    for x in product(range(2),repeat=n-2):
        # dummy values are irrelevant to violation count; use one choice.
        xx=x+(0,1); err=[xx[c]^fn(xx[a],xx[b]) for a,b,c,fn in gates]
        z=[xx[u] for u in outputs]; Z=sum(err)+sum(z)
        assert Z==sum(not any(xx[i]==v for i,v in clause) for clause in clauses)
        k=sum(v<<i for i,v in enumerate(x[:3])); hist[k][Z]+=1; checks+=1
        perfect[k]+=Z==0
        if Z==0: assert all(tuple(x[:3])!=s for s in signs)
    for k,H in enumerate(hist):
        count=sum(H.values())
        for j in range(h):
            assert (1<<j)*sum(comb(z,j)*num for z,num in H.items() if z>=j)==count*comb(t,j)
            checks+=1
        x=tuple((k>>i)&1 for i in range(3))
        assert perfect[k]==(all(x!=s for s in signs))
        checks+=1
    return checks,Counter(lit for c in clauses for lit in c)

if __name__=='__main__':
    checks=0; profiles={}
    for signs,h in [(((0,0,0),),4),(((1,1,1),),4),(((0,0,0),(1,1,1)),3),(((1,0,1),(0,1,0)),3)]:
        k,p=check(signs,h); checks+=k
        key=(len(signs),h)
        if key in profiles: assert profiles[key]==p; checks+=1
        profiles[key]=p
    print('finite controls:',checks,'; failures: 0')
