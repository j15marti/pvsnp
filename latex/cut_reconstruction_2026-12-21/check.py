"""Independent finite tests of corrected cut reconstruction and projection. Python 3.10+."""
import itertools, random, json
rng=random.Random(46051)

def basis(rows):
    # Each pivot stores its row and coordinates in selected original rows.
    piv={}; chosen=[]; coords=[]
    for i,a in enumerate(rows):
        u=a; z=0
        while u:
            j=u.bit_length()-1
            if j not in piv:
                e=1<<len(chosen); chosen.append(i)
                piv[j]=(u,z^e); z=e
                break
            b,c=piv[j]; u^=b; z^=c
        coords.append(z)
    return chosen,coords

def reconstruct(f,m,cuts,corr):
    # MSB-first prefix order. Precompute residual row bases for each cut.
    B={0:[0]}; M={}
    for i in cuts:
        w=1<<(m-i)
        rows=[sum((f[(p*w)+v]^corr[i][p*w+v])<<v for v in range(w)) for p in range(1<<i)]
        B[i],M[i]=basis(rows)
    for x in range(1<<m):
        t=cuts[-1]; vals=[f[(p<<(m-t))+(x%(1<<(m-t)))] for p in B[t]]
        for a,b in reversed(list(zip([0]+cuts,cuts))):
            w=1<<(m-b); v=x%w; u=(x//w)%(1<<(b-a))
            mask=sum((y^corr[b][p*w+v])<<j for j,(p,y) in enumerate(zip(B[b],vals)))
            def read(p):
                q=(p<<(b-a))+u
                return corr[b][q*w+v]^((mask&M[b][q]).bit_count()%2)
            vals=[read(p) for p in B[a]]
        assert vals==[f[x]]

def test_glue():
    out=[]
    for m,N in [(2,16),(3,256),(4,65536),(6,100),(8,60),(10,20)]:
        for i in range(N):
            z=i if m<=4 else rng.getrandbits(1<<m)
            f=[(z>>j)&1 for j in range(1<<m)]
            cuts=sorted(rng.sample(range(1,m),rng.randrange(1,m)))
            corr={t:(f if (i+t)%7==0 else [rng.randrange(2) for _ in f]) for t in cuts}
            reconstruct(f,m,cuts,corr)
        out.append([m,N,N*(1<<m)])
    return out

def test_projection():
    counts=[0]*4
    for z in range(512):
        A=[(z>>(3*i))&7 for i in range(3)]
        R=len(basis(A)[0]);counts[R]+=1
        def row(u):
            return (A[0] if u&1 else 0)^(A[1] if u&2 else 0)^(A[2] if u&4 else 0)
        H=[[(-1)**((row(u)&v).bit_count()) for v in range(8)] for u in range(8)]
        for u in range(8):
            for v in range(8):
                assert sum(a*b for a,b in zip(H[u],H[v]))==8*(row(u)==row(v))
            assert sum(row(u)==row(v) for v in range(8))==2**(3-R)
    return counts

def test_bias():
    # GF(16) with x^4+x+1 and the low coefficient functional.
    def mul(x,y):
        p=0
        for _ in range(4):
            if y&1:p^=x
            y>>=1;x<<=1
            if x&16:x^=19
        return p
    samples=[]
    for a,b in itertools.product(range(16),repeat=2):
        y=b;w=0
        for j in range(4):
            w|=(y&1)<<j; y=mul(a,y)
        samples.append(w)
    bias=[abs(sum((-1)**((x&mask).bit_count()) for x in samples)) for mask in range(1,16)]
    assert max(bias)<=3*16
    return [len(samples),len(bias),max(bias)]
def controls():
    out=[]
    for k in range(1,11):
        n=1<<k
        # Equality truth table at the split is identity, rank 2^k.
        assert len(basis([1<<i for i in range(n)])[0])==n
        # Correct by equality XOR parity of the left argument, leaving rank one.
        assert len(basis([(n-1)*(i.bit_count()%2) for i in range(n)])[0])==1
        out.append([2*k,n,1,5*k-1])
    return out
if __name__=='__main__':
    print(json.dumps([test_glue(),test_projection(),test_bias(),controls()]))
