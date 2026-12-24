"""Finite controls for otr_random_cost.md. Python 3.10+, standard library."""
from itertools import product, combinations
from collections import Counter
from random import Random
from math import comb

rng = Random(3453751)

def bit(x, i):
    return (x >> i) & 1

def parity(x):
    return x.bit_count() & 1

def Q(n, x):
    return sum((bit(x, i) & bit(x, j)) << e
               for e, (i, j) in enumerate(combinations(range(n), 2)))

# Three data sites, one AND correction on the third. Extra sites implement
# witness t, o=(t XOR theta_2), latch u=(NOT o) AND (NOT v), v=u.
def layout(theta, a, b):
    c = a ^ b ^ theta
    types = [('seed',0,0),('seed',1,1),('edge',0,1),
             ('id',3,3),('xor',3,2),('latch',4,6),('id',5,5)]
    def evaluate(x,y,z):
        states = []
        flags = [True]*3
        for i,(kind,j,k) in enumerate(types):
            source = y if kind == 'edge' else x
            p,q = bit(source,j),bit(source,k)
            u,v,w = bit(x,i),bit(y,i),bit(z,i)
            corr = p*q if kind == 'edge' else 0
            flags[0] &= v == (u ^ bit(a,i) ^ corr)
            flags[1] &= w == (v ^ bit(b,i) ^ corr)
            f = bit(c,i) if i<3 else {'id':p,'xor':p^q,'latch':(1-p)*(1-q)}[kind]
            flags[2] &= w == f
            states += [u,p,0,v,q,0,w,0,0]
        return flags, states
    return c, evaluate

def controls():
    views = [[Counter() for _ in range(3)] for _ in range(8)]
    n = 0
    for theta,a,b in product(range(8),repeat=3):
        c, evaluate = layout(theta,a,b)
        for j,v in enumerate(combinations((a,b,c),2)):
            views[theta][j][v] += 1
        t = 1 ^ bit(theta,2)
        x = theta | (t<<3) | (1<<4)
        e = bit(theta^a,0)*bit(theta^a,1)
        y = x ^ a ^ (e<<2)
        z = x ^ a ^ b
        flags, word = evaluate(x,y,z)
        assert all(flags)
        # 1-based 34 windows (1,4), 45 (2,5), 35 (5,1).
        for i in range(7):
            w=word[9*i:9*i+9]
            assert len(w)==9 and (w[2],w[5],w[7],w[8])==(0,0,0,0)
            l,r=w[:3],w[3:7]
            d = l[1]*r[1] if i==2 else 0
            assert r[0] == l[0]^bit(a,i)^d
            l,r=w[1:5],w[4:9]
            d = l[0]*l[3] if i==2 else 0
            assert r[2] == l[2]^bit(b,i)^d
            l,r=w[4:7],w[:5]
            p,q=r[1],l[0]
            assert l[2] == (bit(c,i) if i<3 else (p if i in (3,6)
                              else p^q if i==4 else (1-p)*(1-q)))
        # Independently enumerate the fixed-point test on the 4 nondata sites.
        hits = []
        for tail in range(16):
            xx = theta | (tail<<3)
            yy, zz = xx^a^(e<<2), xx^a^b
            if all(evaluate(xx,yy,zz)[0]):
                hits.append(xx)
        assert hits == [x]
        n += 1
    assert all(v == views[0] for v in views)
    # Unrestricted three-site block, all masks and all three registers.
    totals = Counter()
    for theta,a,b in product(range(8),repeat=3):
        counts=Counter()
        for x,y,z in product(range(8),repeat=3):
            delta = bit(y,0)*bit(y,1)<<2
            h = (y==x^a^delta,z==y^b^delta,z==theta^a^b)
            for i in range(1,8):
                if all(h[j] for j in range(3) if bit(i,j)):
                    counts[i]+=1
            if all(h):
                assert x==theta
        assert [counts[i] for i in range(1,8)] == [64,64,8,64,8,8,1]
        totals.update(counts)
    print("Share triples, unique verifier lifts, pair-private views:", n,n,n*3)

def echelon(rows, mask):
    # Rows are affine forms over constant 1, parameters, coins and gate labels.
    # Eliminate highest gate first. Dependencies remain in earlier labels only.
    piv = {}
    residual = []
    for f in rows:
        while f & mask:
            k = 1 << ((f & mask).bit_length()-1)
            if k not in piv:
                piv[k] = f ^ k
                break
            f ^= piv[k] | k
        else:
            residual.append(f)
    return piv, residual

def substitute(f, replacements):
    for k in sorted(replacements,reverse=True):
        if k & f:
            f ^= k | replacements[k]
    return f

def run(raw, gates):
    for k, (u,v) in gates.items():
        raw |= (parity(raw & u)*parity(raw & v))*k
    return raw

def solve_targets(data, gates, out, solve):
    x = run(data, gates)
    return all(not parity(row & x) for row in out) and parity(solve & x)

def pivot_trials():
    # Specialized correction targets are zero. Check accepted executions,
    # conditional coin parametrization, and the size drop, including
    # products of earlier eliminated labels inside surviving gates.
    R=5
    coins=((1<<R)-1)<<3
    start=3+R
    rescued=successes=checked=0
    for _ in range(400):
        g=rng.randrange(3,10)
        d=rng.randrange(4)
        labels=[1<<j for j in range(start,start+g)]
        gates={k:(rng.randrange(k),rng.randrange(k)) for k in labels}
        marked=sorted(rng.sample(labels,3-d))
        rows=[k|rng.randrange(k) for k in marked]
        rows.extend((1<<(3+i))|rng.randrange(1<<(3+i)) for i in range(d))
        for _ in range(10):
            i,j=rng.sample(range(3),2)
            rows[i]^=rows[j]
        solve=rng.getrandbits(start+g)
        piv, deps=echelon(rows,sum(labels))
        assert len(piv)==3-d
        cp, rem=echelon(deps,coins)
        assert len(cp)==d and not rem
        sub = lambda f: substitute(substitute(f,piv),cp)
        small={k:(sub(u),sub(v)) for k,(u,v) in gates.items() if k not in piv}
        assert len(small)==g-3+d
        assert all(max(pair)<k for k,pair in small.items())
        for theta in range(4):
            old=kept=new=0
            for noise in range(1<<R):
                raw=1 | (theta<<1) | (noise<<3)
                passed=solve_targets(raw,gates,rows,solve)
                on=all(not parity(f & raw) for f in deps)
                sliced=parity(run(raw,small) & sub(solve))
                if passed:
                    assert on and sliced
                old+=passed
                kept+=on
                new+=sliced
                checked+=1
            assert kept==1<<(R-d)
            assert new >= old*(1<<d)
            successes+=old
            rescued+=new-old*(1<<d)
    print("Pivot and coin cases, originally valid, additional after substitution:",
          checked,successes,rescued)

def random_boundary():
    # Two factors, one product. Free circuit choice can randomize an
    # affine approximation. Fair bit inputs to an affine circuit cannot.
    rates = []
    for f in range(16):
        counts = [sum(parity(f & (1|(x<<1)|(r<<3)))==Q(2,x)
                      for r in (0,1)) for x in range(4)]
        rates.append(min(counts))
    assert max(rates)==1
    for x in range(4):
        assert sum((Q(2,x^s)==0) for s in range(4))==3
    # Complete graph beta at probability 1/2 for k>=4.
    for k in range(4,101):
        d=comb(k-1,2)
        for s in [d-1,d]:
            a=max(j for j in range(1,k+1) if comb(j,2)<=s)
            b=s-comb(a,2)
            assert (2**a+2**b+k-a-1 >= 2**(k-1)) == (s==d)
    print("Randomization boundary and 97 half-success thresholds passed")

def dense_tables():
    # Actual length-27 OTR graph of predicates on three data sites.
    # Evaluate every pair of windows including overlap consistency on the
    # input words. Test each individual family on all marker/copy-valid words.
    theta,a,b=6,5,1
    c=theta^a^b
    windows=[(k,i) for k in (3,4,5) for i in range(28-k)]
    special={}
    for i in range(3):
        j=9*i
        for f,u,v in [(34,(3,j),(4,j+3)),(45,(4,j+1),(5,j+4)),(35,(3,j+4),(5,j))]:
            special[u,v]=(f,i)
    def rule(u,v,l,r):
        for (k,j),w in ((u,l),(v,r)):
            if any(w[t] for t in range(k) if (j+t)%9 in (2,5,7,8)):
                return False
        if (u,v) not in special:
            return True
        f,i=special[u,v]
        if f==34:
            return r[0]==(l[0]^bit(a,i)^(l[1]*r[1] if i==2 else 0))
        if f==45:
            return r[2]==(l[2]^bit(b,i)^(l[0]*l[3] if i==2 else 0))
        return l[2]==bit(c,i)
    # Equalities between positions are checked separately. Verify that
    # windows for placing every equality exist at every length.
    copies=[(j+off,j) for j in (0,9) for off in (1,4)]+[(19,3),(22,12)]
    for k in (3,4,5):
        for i,j in copies:
            assert any(s<=i<s+k and t<=j<t+k and s!=t
                       for s in range(28-k) for t in range(28-k))
    counts=Counter()
    for x,y,z in product(range(8),repeat=3):
        bits=[]
        for i in range(3):
            p,q=(bit(y,0),bit(y,1)) if i==2 else (bit(x,i),bit(x,i))
            bits.extend([bit(x,i),p,0,bit(y,i),q,0,bit(z,i),0,0])
        assert all(bits[i]==bits[j] for i,j in copies)
        w={(k,j):bits[j:j+k] for k,j in windows}
        bad={10*u[0]+v[0] for u,v in combinations(windows,2)
             if not rule(u,v,w[u],w[v])}
        for subset in range(8):
            if all(not bit(subset,j) or f not in bad for j,f in enumerate((34,45,35))):
                counts[subset]+=1
    assert [counts[i] for i in range(8)]==[512,64,64,8,64,8,8,1]
    print("Dense window-pair evaluations:",512*comb(len(windows),2))

if __name__=='__main__':
    controls()
    dense_tables()
    pivot_trials()
    random_boundary()
