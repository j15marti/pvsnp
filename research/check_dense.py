"""Finite controls for alternating OTR-5 frames and the rank filter. Python 3."""
from itertools import product, combinations
from fractions import Fraction
from math import comb, log, exp
from random import Random
rng=Random(17)

def rank(rows):
    base={}
    for v in rows:
        while v:
            j=v.bit_length()
            if j not in base:
                base[j]=v
                break
            v ^=base[j]
    return len(base)

def ranks():
    counts=[comb(4,j) for j in range(5)]
    for a in product(range(16),repeat=4):
        h=[0]*5
        for b in range(16):
            r=rank([v^((1<<i)&b) for i,v in enumerate(a)])
            h[r]+=1
        for i in range(1,5):
            assert sum(h[i:])>=sum(counts[i:])
    print('All 65536 binary 4 by 4 matrices, 16 diagonal shifts each, passed.')
    assert 2*Fraction(3,4)**5<Fraction(1,2)
    assert Fraction(1,4)+Fraction(3,4)*Fraction(1,5)==Fraction(2,5)
    for a,b in product(range(2),repeat=2):
        for s,t in product(range(2),repeat=2):
            assert (a*b ^ ((a,b)==(s,t))) == ((a & (1-t))^(b & (1-s))^((1-s)&(1-t)))

def frame(B,guarded,active):
    x=2**B-1
    k=12+2*B
    D=2*k+9+4*(B+2)
    l=x-2*D-2*k-20
    assert l>0
    def bits(i):return format(i,'0%db'%B)
    def enc(a):return ''.join('10' if t=='0' else '01' for t in a)
    def head(i):return '0'+'1'*(k-3+i%2)+'0'*(2-i%2)
    labels={head(1),head(2)}
    guard='0'*k
    live=[i for i in range(l) if not guarded or (i+1)%(k-3)]
    def chunk():
        s=list(format(rng.getrandbits(l),'0%db'%l))
        if guarded:
            for i in range(k-4,l,k-3):s[i]='0'
        return ''.join(s)
    def block(i,W,z,f,g):
        out=head(i+1)
        u=head(i)+W+''.join(str(1-int(a)) for a in out)+'0'+str(z)+enc(f)+enc(g)+'01'
        assert len(u)==D
        return u
    def role(j):return '00'+bits(j)
    positions={}
    payload=[]
    targets={}
    off=0
    for i in range(1,x+1):
        lft,rgt=chunk(),chunk()
        seg=guard+lft+guard
        if i>3:
            pairs=[(0,live[0]),(0,live[-1]),(1,live[0]),(1,live[-1])]
            side,j=pairs[i-4] if i<8 else (rng.randrange(2),rng.choice(live))
            t=(3*k+l+2*D if side else k)+j
            targets[i]=int((lft,rgt)[side][j])
        for z in [0,1]:
            p=len(seg)+k
            positions[off+p]=(i,z)
            if i<=2: W,f,g=('11110' if z else '00000'),role(0),role(0)
            elif i==3: W,f,g='00010',role(1),role(2)
            else:
                dist=t-p-5 if side else p-1-t
                assert 0<=dist<=x
                W,f,g='01100' if active else '01010',('10' if side else '01')+bits(dist),role(3)
            seg+=block(i,W,z,f,g)
        seg+=guard+rgt+guard
        payload.append(seg)
        off+=len(seg)
    P=''.join(payload)+'0'*(2*x*x-off)
    assert len(P)==2*x*x
    starts={p for p in range(k,len(P)-4) if P[p-k:p] in labels}
    assert starts==set(positions) and P[-k:]=='0'*k
    for u,v in product([0,1],repeat=2):
        vs=[0,u,v,u*v]+[(targets[i]*active)^u*v for i in range(4,x+1)]
        for p,(i,z) in positions.items():
            q=p+5+k
            assert int(P[q+1])==z
            assert P[p+5:q].translate(str.maketrans('01','10'))==head(i+1)
            def val(pos):
                f=P[pos:pos+2*(B+2)][1::2]
                d=int(f[2:],2)
                if f[:2]=='00':return vs[d]
                return int(P[p-1-d if f[:2]=='01' else p+5+d])
            a=val(q+2)
            b=val(q+2+2*(B+2))
            w=int(P[p+2*a+b])
            assert (w==z)==(i<=2 or vs[i]==z)
    n=2*len(live)*(x-3)
    print('N',x+1+k+len(P),'guarded',guarded,'active',active,'data',n,'headers',len(starts))

def collision():
    # Compare the kernel-projection bound with every binary matrix on four digits.
    for M in product(range(16),repeat=4):
        r=rank(M)
        success=Fraction()
        for i,j in product([0,1],[2,3]):
            success+=Fraction(1,4*2**(rank(M+(1<<i,1<<j))-r))
        assert float(success)<=exp(-(4-r)/4)+1e-12
    print('All 65536 four-digit projection checks passed.')
if __name__=='__main__':
    ranks()
    collision()
    for B,g,a in product((9,10),(0,1),(0,1)):frame(B,g,a)


def survival(m,w,t):
    a,r=divmod(t,m)
    return Fraction(2*w-a,2*w)**(m-r)*Fraction(2*w-a-1,2*w)**r

def tests():
    for m,w in [(3,2),(3,3),(4,5)]:
        best=[Fraction(0)]*(m*w+1)
        for v in product(range(w+1),repeat=m):
            p=Fraction(1)
            for t in v:p*=Fraction(2*w-t,2*w)
            best[sum(v)]=max(p,best[sum(v)])
        assert best==[survival(m,w,t) for t in range(m*w+1)]
    # distinct 3-bit addresses, arbitrary remaining leaf in the pruned tree
    labels=[0,1,3,5,6]
    for D in range(32):
        for i in range(5):
            for j in range(5):
                hits=sum(((D>>i ^ D>>j ^ ((labels[i]^labels[j])&mask).bit_count())&1)==0
                         for mask in range(8))
                assert hits==(8 if i==j else 4)
    print('Balanced profile and 800 masked-leaf checks passed')
    for B in [9,10,12,16,20]:
        x=2**B-1; k=12+2*B; D=2*k+9+4*(B+2); l=x-2*D-2*k-20
        w=2*(l-l//(k-3)); m=x-3; N=x+1+k+2*x*x
        # stable search plus exact comparison near boundary for B<=12
        import math
        def score(t):
            b,r=divmod(t,m)
            return (m-r)*math.log1p(-b/(2*w))+r*math.log1p(-(b+1)/(2*w))
        low,high=0,2*w
        while high>low+1:
            mid=(low+high)//2
            if score(mid)>=-math.log(2):low=mid
            else:high=mid
        if B<=12: assert survival(m,w,low)>=Fraction(1,2)>survival(m,w,low+1)
        print('b,N,w,t,half,exact',B,N,w,low,m*(w-1)-low,m*(w-1))
if __name__=='__main__':tests()
