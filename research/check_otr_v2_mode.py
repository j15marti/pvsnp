"""Fixed OTR-345-v2 decoder. Python 3, no dependencies."""
from itertools import product, combinations
def width(m):
    return max(1,(m-1).bit_length())

def build(u,gates):
    r=u+len(gates)
    assert u>0 and all(0<=min(j,k)<=max(j,k)<u+i and 0<=f<16
                       for i,(j,k,f) in enumerate(gates))
    a,t,s=r,r+1,r+2
    on=[(i,i,12) for i in range(u)]+gates+[(a,a,15),(r-1,s,1),(t,t,12)]+[(a,a,12)]*r
    m=len(on)
    S='0'*(2*m+4)
    for i,(j,k,f) in enumerate(on):
        S+=''.join(format(v,'0%db'%width(m)) for v in (a,a,a,j,k))
        S+=format(15 if i==a else 0,'04b')+format(f,'04b')
    return S,m

def parse(S,m):
    d=width(m)
    assert m>=1 and set(S)<={'0','1'} and S.startswith('0'*(2*m+4))
    assert len(S)==2*m+4+m*(5*d+8)
    records=[]
    for i in range(2*m+4,len(S),5*d+8):
        p=[int(S[i+j*d:i+(j+1)*d],2) for j in range(5)]
        assert max(p)<m
        records.append((p,[int(S[i+5*d+j:i+5*d+j+4],2) for j in (0,4)]))
    return records

def F(records,X):
    def read(p,T):
        h=X[p[0]]
        return T[h]>>(2*X[p[1+2*h]]+X[p[2+2*h]])&1
    return tuple(read(*r) for r in records)

def masks(S,words):
    return {k:{2*i+b for i,b in enumerate(w)} for k,w in zip((3,4,5),words)}

def errors(S,m,W):
    rec=parse(S,m)
    assert set(W)=={3,4,5}
    for k,starts in W.items():
        assert len(starts)==m
        for j in starts:
            assert 0<=j<2*m and j+k<=len(S) and S[j:j+k]=='0'*k
            assert j^1 not in starts
    X=tuple(int(2*i+1 in W[3]) for i in range(m))
    out=F(rec,X)
    return [(k,j) for k in W for j in W[k]
            if (j%2)!=(out[j//2] if k==5 else int((j|1) in W[k+1]))]

if __name__=='__main__':
    for f in range(16):
        S,m=build(2,[(0,1,f)])
        rec=parse(S,m)
        initial=masks(S,[(0,)*m]*3)
        assert errors(S,m,initial)==[(5,6)]
        hits=0
        for X in product(range(2),repeat=m):
            if F(rec,X)!=X:continue
            W=masks(S,[X]*3)
            assert not errors(S,m,W)
            assert sum(len(initial[k]^W[k]) for k in W)>=3*m-3
            hits+=1
        assert hits==f.bit_count()
    print('16 circuits passed, 8192 logical assignments')
    S,m=build(1,[])
    rec=parse(S,m)
    words=list(product(range(2),repeat=m))
    cnt=[0]*8
    for X,Y,Z in product(words,repeat=3):
        good=(X==Y)+2*(Y==Z)+4*(Z==F(rec,X))
        for i in range(8):
            cnt[i]+=int(i&good==i)
    assert cnt==[32768,1024,1024,32,1024,32,32,1]
    print(cnt)
