"""TR92-95 finite controls, Python 3.10 or later."""
from itertools import product, permutations
from fractions import Fraction as F

def column(succ,pred,weight,enabled):
    a=[0]*len(succ)
    for i,j in enumerate(succ):
        if j is not None and enabled[i] and enabled[j] and pred[j]==i:
            a[i]-=weight[i]
            a[j]+=weight[i]
    return a

def check():
    maps=list(product([None,0,1,2],repeat=3))
    count=0
    for s,p,mask in product(maps,maps,product([0,1],repeat=3)):
        a=column(s,p,[-1,2,3],mask)
        assert sum(a)==0
        assert all(mask[i] or not a[i] for i in range(3))
        count+=1
    print('masked link checks',count)
    count=0
    for r in product(range(-5,6),repeat=4):
        P=sum(max(i,0) for i in r)
        M=P-sum(r)
        for n in range(1,6):
            assert (P>0 and P*n>=(n+1)*M)==(sum(r)>0 and P+M<=(2*n+1)*sum(r))
            count+=1
    print('margin checks',count)
    count=0
    for d in product([-1,0,1],repeat=3):
        for i,j in product(range(-2,3),repeat=2):
            col=(i,j,-i-j)
            if not any(col):
                continue
            def norm(x):
                return sum(abs(v-x*w) for v,w in zip(d,col))
            opt=min(norm(F(v,w)) for v,w in zip(d,col) if w)
            assert opt<=min(norm(F(k,6)) for k in range(-12,13))
            count+=1
    print('one-column exact minimizers versus grid',count)
    count=0
    for labels in permutations(range(2,8)):
        paths=[[0,*labels[:3]],[1,*labels[3:]]]
        s,p=[None]*8,[None]*8
        d=[-1]+[0]*7
        for path in paths:
            d[path[-1]]=1
            for i,j in zip(path,path[1:]):
                s[i],p[j]=j,i
        a=column(s,p,[1]*8,[1]*8)
        assert [u-v for u,v in zip(d,a)]==[0,1,0,0,0,0,0,0]
        count+=1
    print('hidden path labelings',count)
    count=0
    for mask in range(256):
        def valid(m):
            return m & mask == m and all(sum((m>>e)&1 for e in range(8)
                        if ((e>>axis)&1)==bit)==1 for axis in range(3) for bit in (0,1))
        sizes=[1 if valid(m) else 2 for m in range(256)]
        for m in range(256):
            assert (sizes[m]>min(sizes))==(1 in sizes and not valid(m))
            count+=1
    print('balanced 2x2x2 hypergraph and candidate pairs (including degree four)',count)

if __name__=='__main__':
    check()
