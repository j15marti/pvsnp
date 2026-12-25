from itertools import product
def rank(rows):
    basis={}
    for r in rows:
        while r:
            i=r.bit_length()
            if i not in basis:
                basis[i]=r
                break
            r^=basis[i]
    return len(basis)
def run(v,r,n):
    p=0
    out=0
    for i in range(n):
        u=((v>>i)&1)^p
        p=u if i==0 else p&u
        out|=(u&(r>>i))<<i
        out|=p<<(n+i)
    return out,p^((out&((1<<n)-1)).bit_count()%2)
for n in range(2,6):
    N=1<<n
    rows=[]
    for x,r in product(range(N),repeat=2):
        out,_=run(x,r,n)
        rows.append(1|(x<<1)|(r<<(1+n))|(out<<(1+2*n)))
    assert rank(rows)==4*n
    rows=[]
    corr=[0]*N
    for x,y,r in product(range(N),repeat=3):
        f=[run(x^(y&~b),r,n)[1] for b in range(N)]
        rows.append(1|(x<<1)|(y<<(1+n))|(r<<(1+2*n))|(sum(t<<b for b,t in enumerate(f))<<(1+3*n)))
        for b in range(N):
            corr[b]+=1-2*(f[0]^f[b])
    assert rank(rows)==1+3*n+N
    assert all(v==N**3>>b.bit_count() for b,v in enumerate(corr))
    print(n,2*n-1,N)
    rows=[]
    corr=[0]*N
    for x,y,r in product(range(N),repeat=3):
        f=[run((x&~b)|(y&b),r,n)[1] for b in range(N)]
        rows.append(1|(x<<1)|(y<<(1+n))|(r<<(1+2*n))|(sum(t<<b for b,t in enumerate(f))<<(1+3*n)))
        for b in range(N):
            corr[b]+=1-2*(f[0]^f[b])
    assert rank(rows)==1+3*n+N
    assert all(v==N**3>>b.bit_count() for b,v in enumerate(corr))
