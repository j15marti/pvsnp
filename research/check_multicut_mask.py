"""Checks for multicut_mask.md. Use Python 3.10+ with assertions enabled."""
from itertools import product, combinations
from fractions import Fraction as Q
from random import Random

def mult(a,b,t):
    mod={2:7,4:19,8:0x11b}[t]
    s=0
    while b:
        if b & 1:
            s ^= a
        b >>= 1
        a <<= 1
        if a >> t:
            a ^= mod
    return s

def Bj(z,t,j):
    a,b=z % (1<<t), z>>t
    return (a ^ mult(b,1<<j,t)) | ((a ^ mult(b,1<<((j+1)%t),t))<<t)

def moments():
    for t in (2,4,8):
        for j in range(t):
            assert len({Bj(z,t,j) for z in range(1<<(2*t))})==1<<(2*t)
        for y in range(t):
            # The additive projection of a is absorbed in uniform r.
            hist=[0]*(t+1)
            for b,r in product(range(1<<t),range(t)):
                z=sum((r^(Bj(b<<t,t,j)&y))==j for j in range(t))
                hist[z]+=1
            total=sum(hist)
            assert sum(i*v for i,v in enumerate(hist))==total
            assert Q(sum(i*i*v for i,v in enumerate(hist)),total)==2-Q(1,2**y.bit_count())
            assert hist[0]*2 < total

def graph(t, labels, xs,r):
    # Local vertex labels. Build the edge set and enumerate capacity candidates.
    l=t.bit_length()-1
    n=2*t
    pairs=n+l
    fillers=list(range(8*t,10*t+l-1))
    cols=list(range(10*t+l-1,11*t+l-1))
    assert cols[-1]<12*t
    edges=set(combinations(range(8*t),2))
    for i in range(pairs):
        edges.discard((2*i,2*i+1))
    for i in range(l):
        for b in (0,1):
            edges.discard((2*i+b,2*(n+i)+1-b))
    edges.update(combinations(fillers,2))
    edges.update(product(range(8*t),fillers))
    edges.update(product(fillers,cols))
    for j,c in enumerate(cols):
        edges.update((v,c) for v in range(2*pairs,8*t))
        for i in range(l):
            edges.add((2*(n+i)+((labels[j]>>i)&1),c))
        for i in range(n):
            for b in (0,1):
                if 1^b^((r>>i)&1)^((xs[j]>>i)&1):
                    edges.add((2*i+b,c))
    result=[]
    for j,c in enumerate(cols):
        options=[[v for v in (2*i,2*i+1) if (v,c) in edges] for i in range(pairs)]
        for pick in product(*options):
            vertices=list(pick)+list(range(2*pairs,8*t))+fillers+[c]
            assert len(vertices)==8*t
            if all(e in edges for e in combinations(vertices,2)):
                result.append((j,sum((v&1)<<i for i,v in enumerate(pick[:n]))))
    return result

def graphs():
    for z,y,r in product(range(16),repeat=3):
        xs=[Bj(z,2,j)&y for j in range(2)]
        assert graph(2,[0,1],xs,r)==[(j,x^r) for j,x in enumerate(xs) if ((x^r)&1)==j]
    rng=Random(3894)
    choices=[]
    for _ in range(128):
        a=rng.randrange(16)
        y=rng.randrange(256)|3
        r=(rng.randrange(256)&~3)|(a&3)
        xs=[Bj(a|16,4,j)&y for j in range(4)]
        masks=graph(4,[1,2,0,3],xs,r)
        assert [j for j,_ in masks[:3]]==[0,1,2]
        choices.append(masks)
    for edges in range(512):
        pairs={(j,k) for j,_ in choices[0] for k,_ in choices[1]
               if j<3 and k<3 and (edges>>(3*j+k))&1}
        assert len(pairs)==edges.bit_count()
    # All 2-block compatibility maps. Explicitly test the ability to
    # complete each compatible choice after arbitrary bank assignments.
    for edges in range(512):
        bank=[(rng.randrange(16),rng.randrange(256)|3,rng.randrange(256)&~3)
              for _ in range(2)]
        for I in range(9):
            if not (edges>>I)&1:
                continue
            for (a,y,r),j in zip(bank,divmod(I,3)):
                shift=(1<<j)|(1<<(4+j+1))
                w=(r|(a&3)) ^ (((a|(a<<4))^shift)&y)
                assert w&3 == [1,2,0][j]
                assert w==(r|(a&3))^(Bj(a|16,4,j)&y)
    for j in range(3):
        for a in range(256):
            assert (Bj(a|256,8,j)>>12)==(a>>4)
    # Mixed second differences in the forced option 0 test form the identity.
    for t in (4,8):
        l=t.bit_length()-1
        def tail(a,y):
            return (Bj(a|(1<<t),t,0)&y)>>l
        for s in range(l,2*t):
            a=1<<(s%t)
            y=1<<s
            assert (tail(0,0)^tail(a,0)^tail(0,y)^tail(a,y))==1<<(s-l)

def replay():
    # Two t=2 blocks with data z and all-one controls.
    # Phase 0 queries both polarities, emits one early label for block 0,
    # and retains one mixed data bit. Phase 1 rereads block 0 data,
    # emits the first label of block 1 and clears state. Phase 2
    # reads the two data banks. Test the two weighted counts on actual paths.
    good=0
    for order in ((0,1),(1,0)):
        lhs=rhs=0
        for z0,z1,r0,r1 in product(range(16),repeat=4):
            za,zb=(z0,z1) if order[0]==0 else (z1,z0)
            ra,rb=(r0,r1) if order[0]==0 else (r1,r0)
            # Public cuts, one joint state bit at first cut, no second state.
            state=(za^zb)&1
            e0=(ra&1)^state
            e1=(rb&1)^((za>>1)&1)
            # Suffix only reads low bits, with conditional extra read.
            u,v=za&1,zb&1
            extra=(za>>1)&1 if u else 0
            wa=e0|((ra^(u<<1)^(extra<<2))&14)
            wb=e1|((rb^(v<<2))&14)
            if wa!=ra^Bj(za,2,wa&1) or wb!=rb^Bj(zb,2,wb&1):
                continue
            good+=1
            A,h,S,R,I=2,2,1,3+u,8
            lhs+=Q(2)**(A-h)
            rhs+=Q(2)**(I-A-S-R)
        assert 0<lhs<=65536 and 0<rhs<=65536
    print("interleaved successful paths",good)
    # At zero saved bits with all-one controls on public-column data,
    # the matching pair construction saturates both counts.
    for x,r in product(range(16),repeat=2):
        early=(x&3)^(x>>2)
        late=(r&3)^(r>>2)
        assert ((early|(late<<2))==x^r)==((r&3)==x>>2)

def weighted():
    # Exact weighted counts for all fixed output guesses in one feedback block.
    counts=[0]*16
    for z,y,r in product(range(16),repeat=3):
        for j in range(2):
            x=Bj(z,2,j)&y
            w=x^r
            if (w&1)==j:
                counts[w]+=Q(256,3**(4-x.bit_count()))
    assert counts==[4096]*16
    # With no data/polarity reads or state, split the constant guess
    # into early/late bits. For independent blocks the moments factor.
    for early in range(5):
        assert Q(2)**(-early)*counts[0] <= 4096
    for d in range(10):
        assert min(Q(2)**a+Q(2)**(d-a) for a in range(-10,21)) == 2**(d//2)+2**((d+1)//2)

if __name__=="__main__":
    moments()
    graphs()
    replay()
    weighted()
    print("U3890-U3894 checks passed")
