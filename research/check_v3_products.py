from itertools import combinations
from math import comb
def rank(rows):
    p={}
    for x in rows:
        while x:
            i=x.bit_length()
            if i in p: x^=p[i]
            else:
                p[i]=x
                break
    return len(p)
def check(d,F):
    states=range(1<<d)
    mono=lambda a:sum(1<<x for x in states if x&a==a)
    A=[mono(0)]+[mono(1<<j) for j in range(d)]
    L=[mono(a) for a in F]
    ans=[0]*(len(F)+1)
    for T in range(1<<(1<<d)):
        if T.bit_count()<=ans[0]:continue
        a=rank([x&T for x in A])
        b=rank([x&T for x in A+L])
        ans[b-a]=max(ans[b-a],T.bit_count())
    for i in range(1,len(ans)):ans[i]=max(ans[i],ans[i-1])
    exact=[]
    for q in range(len(F)+1):
        exact.append(max(sum(all(x&f!=f for f in omit) for x in states) for omit in combinations(F,len(F)-q)))
    assert ans==exact
    print(d,F,ans)
check(4,[3,5,6,9,10,12])
check(4,[3,5,9])
check(4,[3,6,12,9])
check(4,[3,5,6,7,9,10,11])
for d in range(2,8):
    P=list(combinations(range(d),2))
    best=[0]*(len(P)+1)
    for mask in range(1<<len(P)):
        if d>6: break
        val=sum(all(mask>>i&1 or (x>>a&1)*(x>>b&1)==0 for i,(a,b) in enumerate(P)) for x in range(1<<d))
        q=mask.bit_count()
        best[q]=max(best[q],val)
    if d>6:break
    for q,v in enumerate(best):
        a=max(i for i in range(1,d+1) if comb(i,2)<=q)
        b=q-comb(a,2)
        assert v==2**a+2**b+d-a-1
    print(d,best)
