"""Run python3 research/check_shared_feedback.py with assertions enabled.
Finite controls for shared feedback, pivot completion and affine requests.
"""
from random import Random
from itertools import product

rng = Random(3844)

def parity(x):
    return x.bit_count() & 1

def bits(x):
    while x:
        i=(x&-x).bit_length()-1
        yield i
        x &= x-1

def echelon(rows):
    p={}
    for x in rows:
        while x:
            i=(x&-x).bit_length()-1
            if i not in p:
                p[i]=x
                break
            x ^= p[i]
    return p

def rank(rows):
    return len(echelon(rows))

def xor(xs):
    r=0
    for x in xs:
        r ^= x
    return r

def dot(rows,x):
    return sum(parity(v&x)<<i for i,v in enumerate(rows))

def matching(edges):
    g={}
    for i,j in edges:
        g.setdefault(i,[]).append(j)
    m={}
    def add(i,seen):
        for j in g[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in m or add(m[j],seen):
                m[j]=i
                return True
        return False
    for i in g:
        add(i,set())
    return sorted((i,j) for j,i in m.items())

def complete(piv,columns,base=0):
    # Flattened matrices are row-major with the earliest bit least significant.
    pairs=matching([divmod(j,columns) for j in piv])
    def row(x,i):
        return (x>>(columns*i))&((1<<columns)-1)
    restrict=sum(1<<j for _,j in pairs)
    directions=[piv[i*columns+j] for i,j in pairs]
    mat=[row(d,i)&restrict for (i,_),d in zip(pairs,directions)]
    assert rank(mat)==len(pairs)
    x=base
    for l,(i,_) in enumerate(pairs):
        for candidate in [x,x^directions[l]]:
            mat[l]=row(candidate,i)&restrict
            if rank(mat)==len(pairs):
                x=candidate
                break
        else:
            raise AssertionError("lost minor")
    assert rank(row(x,i)&restrict for i,_ in pairs)==len(pairs)
    return x,len(pairs)

def decode(x,n,c,r):
    width=c+n
    b=[(x>>(i*width))&((1<<c)-1) for i in range(r)]
    a=[(x>>((i+r)*width+c))&((1<<n)-1) for i in range(r)]
    return a,b

def pack(n,c,r,a,b):
    return sum((b[i]<<(i*(n+c)))|(a[i]<<((i+r)*(n+c)+c)) for i in range(r))

def z(a,b,j):
    return parity(a&(b>>j))

def checks():
    minors=cubes=realizations=requests=systems=0
    for _ in range(600):
        h=rng.randrange(1,12)
        l=rng.randrange(1,12)
        p=echelon(rng.getrandbits(h*l) for _ in range(rng.randrange(1,h*l+1)))
        complete(p,l,rng.getrandbits(h*l))
        minors+=1
    for n,r in [(3,1),(5,2),(7,3),(11,5)]:
        c=n+2*r-1
        for _ in range(60):
            rows=[pack(n,c,r,[rng.getrandbits(n) for _ in range(r)],
                             [rng.getrandbits(c) for _ in range(r)]) for _ in range(r*c+4)]
            piv=echelon(rows)
            if len(piv)<=r*c:
                continue
            x,t=complete(piv,c+n)
            a,b=decode(x,n,c,r)
            assert rank(a)+rank(b)>=t>r
            # Find an intersecting image and both restricted directions.
            def fibers(mat,length):
                out={}
                for i in range(1<<length):
                    out.setdefault(dot(mat,i),i)
                    if len(out)==2**rank(mat):
                        break
                return out
            left,right=fibers(a,n),fibers(b,c)
            v=next(iter((left.keys() & right.keys())-{0}))
            def q(i,j):
                return xor(z(i,j,2*d)^z(i,j,2*d+1) for d in bits(v))
            # Unit vectors adjusted on pivot columns span each kernel.
            U=[(1<<i)^left[dot(a,1<<i)] for i in range(n)]
            V=[(1<<j)^right[dot(b,1<<j)] for j in range(c)]
            i,j=next((i,j) for i,j in product(U,V) if q(i,j))
            assert dot(a,i)==dot(b,j)==0
            assert xor(q(left[v]^s,right[v]^t) for s,t in product((0,i),(0,j)))==1
            cubes+=1
        for _ in range(45):
            # Near-full pure second-bank relation spaces restricted off even shifts.
            codim=rng.randrange(c-n)
            even=sum(1<<(2*j) for j in range(r))
            gaps=[rng.getrandbits(r*c) for _ in range(codim)]
            chosen=[]
            for j in range(r):
                # Project free bits into the nullspace of the codimension constraints.
                mask=((1<<c)-1)^even
                eq=echelon((v>>(c*j))&mask for v in gaps)
                for i in bits(mask):
                    if i in eq:
                        continue
                    val=1<<i
                    for l in sorted(eq,reverse=True):
                        val|=parity(val&eq[l])<<l
                    if rank(chosen+[val])>len(chosen):
                        chosen.append(val)
                        break
                assert len(chosen)==j+1
                assert all(parity(g&(chosen[j]<<(c*j)))==0 for g in gaps)
            sent=next(b0 for b0 in range(1<<c) if not b0&even and dot(chosen,b0)==(1<<r)-1)
            sigma=rng.randrange(1<<r)
            for w in range(1<<r):
                B=sent^sum(1<<(2*j) for j in bits(w^sigma))
                assert dot(chosen,B)==(1<<r)-1
                assert sum((z(1,B,2*j)^((sigma>>j)&1))<<j for j in range(r))==w
                requests+=1
    n,c,r=5,8,2
    for A,B,w in product(range(1<<n),range(1<<c),range(1<<r)):
        for j in range(r):
            s=(w>>j&1)^z(A,B,2*j)
            t=(w>>j&1)^z(A,B,2*j+1)
            for shift in (2*j,2*j+1):
                for i in range(n):
                    u=(A>>i&1)^s
                    v=(B>>(i+shift)&1)^t
                    assert ((u&v)^(u&t)^(s&v)^(s&t))==((A>>i)&(B>>(i+shift))&1)
        realizations+=1
    for mode in ('free','pinned','adaptive','parity'):
        columns=[]
        for A,B in product(range(1<<n),range(1<<c)):
            w=sum(z(A,B,2*j)<<j for j in range(r)) if mode=='free' else (
                0 if mode=='pinned' else rng.randrange(4) if mode=='adaptive' else 3*rng.randrange(2))
            row=1|(A<<1)|(B<<(n+1))
            for i in range(n):
                row=(row<<c)|(B if A>>i&1 else 0)
            for j in range(r):
                s=(w>>j&1)^z(A,B,2*j)
                t=(w>>j&1)^z(A,B,2*j+1)
                row=(((row<<n)|(A if t else 0))<<c)|(B if s else 0)
            columns.append(row)
        cost=rank(columns)-1-n-c
        assert cost>=n*c+n*r
        if mode=='free':
            assert cost==n*c+n*r
        if mode in ('pinned','parity'):
            assert cost>=n*c+n*r+c-n
        systems+=1
    print(dict(minors=minors,intersections=cubes,requests=requests,bank_witness_triples=realizations,systems=systems))

if __name__=='__main__':
    checks()
