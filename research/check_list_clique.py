"""Finite controls for list_clique.md. Run with Python 3, no dependencies."""
from itertools import product, combinations
from random import Random

def parity(v):
    return v.bit_count() & 1

def bits(v):
    while v:
        b = v & -v
        yield b
        v ^= b

def total(xs):
    out = 0
    for x in xs:
        out ^= x
    return out

def aff(row, values):
    return total(values[b.bit_length()-1] for b in bits(row))

# Affine operands use bit zero for the constant, then old inputs, missing
# pins and earlier products. A circuit is a list of pairs of such integers.
def evaluate(gates, n, raw):
    w = (raw << 1) | 1
    for i,(a,b) in enumerate(gates):
        w |= (parity(a & w) & parity(b & w)) << (n+1+i)
    return w

def slopes(gates, old, nx, anchor):
    v = [1] + [(anchor >> i)&1 for i in range(old)] + [2<<i for i in range(nx)]
    rows = []
    for a,b in gates:
        f = aff(a,v)
        rows.append(f>>1)
        v.append(aff(b,v) if f&1 else 0)
    return rows, v

def reserve(rows,b,r):
    cols = [sum(((v>>j)&1)<<i for i,v in enumerate(rows)) for j in range(2*b*r)]
    kept = 0
    basis = {}
    free = []
    for i in range(b):
        choices = []
        for side in range(2):
            temp = basis.copy()
            picked = 0
            deps = []
            for j in range((2*i+side)*r,(2*i+side+1)*r):
                val, mask = cols[j], 1<<j
                while val:
                    p = val.bit_length()
                    if p not in temp:
                        temp[p] = val, mask
                        picked |= 1<<j
                        break
                    y,z = temp[p]
                    val ^= y
                    mask ^= z
                if not val:
                    deps.append(mask)
                if picked.bit_count() == r-1:
                    break
            if picked.bit_count() == r-1:
                basis, kept = temp, kept|picked
                break
            choices.append((deps[0],deps[1],deps[0]^deps[1]))
        else:
            free.append((i,choices))
    return kept,free

def pivot(gates, old, nx, anchor, kept):
    n = old+nx
    original = evaluate(gates,n,anchor)
    rem = kept << (old+1)
    v = [1<<i for i in range(old+1)] + [(1<<i)&rem for i in range(old+1,n+1)]
    reduced = []
    for j,(a,b) in enumerate(gates):
        f,g = aff(a,v),aff(b,v)
        if (f|g)&rem:
            if not f&rem:
                a,b,f,g = b,a,g,f
            c = parity(a&original)
            bit = next(bits(f&rem))
            rewrite = f^c
            def sub(row):
                return row^rewrite if row&bit else row
            v = list(map(sub,v))
            v.append(sub(g) if c else 0)
            rem ^= bit
        else:
            reduced.append((f,g))
            v.append(1<<(n+len(reduced)))
    assert not rem and len(gates)-len(reduced)==kept.bit_count()
    for z in range(1<<old):
        w = evaluate(reduced,n,z)
        recovered = sum(parity(w&form)<<j for j,form in enumerate(v))
        raw = (recovered>>1)&((1<<n)-1)
        assert raw & ((1<<old)-1) == z and (raw>>old)&~kept == 0
        assert evaluate(gates,n,raw)==recovered
        if z==anchor:
            assert raw==anchor

def joint_failure(gates, out, b,r,old,anchor,free):
    # out is a list of L lists of b affine output masks.
    m = 1
    while 6**m <= len(out)*5**m:
        m += 1
    assert len(free)>=m
    for assignment in product(range(6),repeat=m):
        x = total(opts[y//3][y%3] for y,(_,opts) in zip(assignment,free))
        w = evaluate(gates,old+2*b*r,anchor|(x<<old))
        if all(any(parity(w&cand[i])!=y//3 for y,(i,_) in zip(assignment,free))
               for cand in out):
            mask = (1<<r)-1
            assert all(not ((x>>(2*i*r))&mask) or not ((x>>((2*i+1)*r))&mask)
                       for i in range(b))
            for y,(i,_) in zip(assignment,free):
                assert (x>>((2*i+y//3)*r))&mask
            return x
    raise AssertionError("list covers every assignment")

def test_circuits():
    rand = Random(3746)
    for k in range(300):
        b,r,old = 7,rand.randrange(2,6),3
        n = old+2*b*r
        randbits = rand.getrandbits
        anchor = randbits(old)
        count = rand.randrange(3*(r-1)+1) if k<200 else rand.randrange(2*b*r+1)
        gates = [(randbits(n+1+j),randbits(n+1+j)) for j in range(count)]
        rows,v = slopes(gates,old,n-old,anchor)
        kept,free = reserve(rows,b,r)
        pivot(gates,old,n-old,anchor,kept)
        for _,sides in free:
            for opts in sides:
                for x in opts:
                    assert all(not parity(row&x) for row in rows)
                    val = evaluate(gates,n,anchor|(x<<old))
                    assert val == sum(parity((1|(x<<1))&f)<<i for i,f in enumerate(v))
        if k<200:
            candidates=[[randbits(n+count+1) for _ in range(b)] for _ in range(2)]
            joint_failure(gates,candidates,b,r,old,anchor,free)
    print("300 arbitrary shared-circuit pivot checks, 200 two-candidate joint failures")

def test_character():
    # For two active pairs, all affine maps from eight row bits to two bits.
    trials=[]
    for a,b in product(range(6),repeat=2):
        x=1 | ((1+a%3)<<(1+2*(a//3))) | ((1+b%3)<<(5+2*(b//3)))
        trials.append((x,a//3,b//3))
    masks=[[sum((parity(x&row)==y[j])<<i for i,(x,*y) in enumerate(trials))
            for row in range(512)] for j in range(2)]
    maximum=max((x&y).bit_count() for x in masks[0] for y in masks[1])
    assert maximum==25
    print("262144 affine maps, maximum agreement 25/36")

def test_guards():
    tests=0
    for u in range(4,9):
        R=2*u
        # Complement adjacency. Old graph arbitrary, sampled deterministically.
        N=2*u+2*R
        a=lambda i: 2*u+2*(i%R)
        b=lambda i: a(i)+1
        H=[set() for _ in range(N)]
        def edge(i,j):
            H[i].add(j)
            H[j].add(i)
        for i,j in combinations(range(2*u),2):
            if (i*17+3*j)%5<2:
                edge(i,j)
        for i in range(2*u):
            edge(i,b(0))
            edge(i,b(1))
        for i in range(R):
            edge(a(i),b(i))
            edge(a(i),b(i+1))
        edge(b(0),b(1))
        assert min(N-1-len(row) for row in H)>=u+R
        winners=[]
        for mask in range(1<<R):
            chosen={a(i)+((mask>>i)&1) for i in range(R)}
            if all(not H[v]&chosen for v in chosen):
                winners.append(mask)
        assert winners==[0]
        for h in range(3):
            for pins in combinations(range(N),h):
                colors=[(len(H[v]),tuple((w==v,w in H[v]) for w in pins)) for v in range(N)]
                for j in range(4):
                    assert sum(colors[a(i)]==colors[b(i)] for i in range(R))>=R-2-2*j-(2*j+3)*h
                    tests+=1
                    table={}
                    colors=[table.setdefault((c,tuple(sorted(colors[w] for w in H[v]))),len(table))
                            for v,c in enumerate(colors)]
    print(tests,"local refinement and landmark checks")

if __name__=="__main__":
    test_character()
    test_circuits()
    test_guards()
