"""Run python3 research/check_feedback_cost.py with assertions enabled."""
from itertools import product
from fractions import Fraction as F

def rank(xs):
    piv = {}
    for x in xs:
        while x:
            j = x.bit_length()-1
            if j not in piv:
                piv[j] = x
                break
            x ^= piv[j]
    return len(piv)

def par(a):
    return a.bit_count() & 1

def shifts(x, y, m):
    return par(x & y), par(x & (y >> (m-1)))

def vectors(n, m, policy):
    c = n+m-1
    cols = [0]*(1+n+c+n*c+n+c+1)
    for a,b in product(range(1<<n),range(1<<c)):
        z,l = shifts(a,b,m)
        w = policy(a,b,z,l)
        s,t = w^z,w^l
        X,Y = a^(-s & ((1<<n)-1)), b^(-t & ((1<<c)-1))
        vals = [1]+[(a>>i)&1 for i in range(n)]+[(b>>j)&1 for j in range(c)]
        for i,j in product(range(n),range(c)):
            p = (X>>i)&(Y>>j)&1
            d,e = (X>>i)&t,(Y>>j)&s
            assert p^d^e^(s&t) == ((a>>i)&(b>>j)&1)
            vals.append(p^d^e^(s&t))
        vals.extend((a>>i)&t for i in range(n))
        vals.extend((b>>j)&s for j in range(c))
        vals.append((s&t)^w)
        for j,q in enumerate(vals):
            cols[j] = (cols[j]<<1)|q
    return rank(cols)-1-n-c

def basis(h,d):
    p = h.bit_length()-1
    return [(1<<i) | (((h>>i)&1)<<p) for i in range(d) if i != p]

def restriction(mat, u, v, n, c):
    # Rows of the restriction to ker(u) x ker(v).
    rows = []
    for x in basis(u,n):
        val = 0
        for i in range(n):
            if x>>i & 1:
                val ^= (mat>>(i*c))&((1<<c)-1)
        rows.append(sum(par(y&val)<<j for j,y in enumerate(basis(v,c))))
    return rows

def main():
    tests = mixed = guesses = thresholds = sparse = 0
    for n in range(3,10):
        for m in range(2,n+1):
            c = n+m-1
            # Low-weight features include every bilinear plus affine term.
            samples = [(a,b) for a in range(1<<n) if a.bit_count()<=3
                        for b in range(1<<c) if a.bit_count()+b.bit_count()<=3] if n<=5 else []
            for a,b in samples:
                z,l = shifts(a,b,m)
                if a.bit_count()+b.bit_count()<=2:
                    assert (a if z^l else 0)==(a&(b^(b>>(m-1))))
            if n<=4:
                for u,v in product(range(1,1<<n),range(1,1<<c)):
                    rows,aug=[],[]
                    for a,b in samples:
                        if par(a&u)!=par(b&v):
                            continue
                        xy=sum((b<<(i*c)) for i in range(n) if a>>i&1)
                        row=(((xy<<n)|a)<<c|b)<<1|1
                        x,y=shifts(a,b,m)
                        rows.append(row)
                        aug.append((row<<1)|((x^y)&par(a&u)))
                    if rank(rows)==rank(aug):
                        Q=[(1<<i)|(1<<(i+m-1)) for i in range(n)]
                        assert len({Q[i]&~v for i in range(n) if u>>i&1})<=1
                        assert len({sum(((Q[i]>>j)&1)<<i for i in range(n))&~u
                                    for j in range(c) if v>>j&1})<=1
                    sparse+=1
    for n,m in [(3,2),(3,3),(4,2)]:
        c = n+m-1
        for b in (0,1):
            assert vectors(n,m,lambda a,y,z,l:b) == n*c+n+c+1
        assert vectors(n,m,lambda a,y,z,l:z) == n*c+n
        assert vectors(n,m,lambda a,y,z,l:l) == n*c+c
        for i in range(24):
            def choice(a,b,z,l):
                return par((i*179+b)*(a+3)) ^ (z&(i&1)) ^ (l&((i>>1)&1))
            assert vectors(n,m,choice) >= n*c+n
            tests += 1
        delta = sum(((1<<i)|(1<<(i+m-1)))<<(i*c) for i in range(n))
        for u,v in product(range(1,1<<n),range(1,1<<c)):
            mat = restriction(delta,u,v,n,c)
            assert rank(mat) >= n-2
            # Check every possible restricted coefficient matrix for n=3.
            if n==3:
                for z in range(1<<((n-1)*(c-1))):
                    h = [(z>>(i*(c-1)))&((1<<(c-1))-1) for i in range(n-1)]
                    r0,r1 = rank(h),rank([a^b for a,b in zip(h,mat)])
                    assert 2**(-r0)+2**(-r1) <= 1+2**(2-n)
                    mixed += 1
        for a,b in product(range(1<<n),range(1<<c)):
            z,l = shifts(a,b,m)
            t = z^l
            # Replace one A_i t product by a randomized affine gate.
            x = a&1
            right = sum(((v&x)^(u&t)^(u&v)) == (x&t) for u,v in product(range(2),repeat=2))
            assert right==3
            guesses += 1
    for n in range(6,17):
        for c in range(n+1,2*n):
            for v in range(c,c+3):
                amin = max(1,v-c)
                for a in range(amin,n+1):
                    for b in range(max(1,v-a),c+1):
                        frac = 1-F(1,2**a)-F(1,2**b)+F(1,2**v)
                        assert frac>=1-F(1,2**amin)-F(1,2**(v-amin))+F(1,2**v)
                        fail = frac*(1-F(1,2**(n-2)))/2-F(1,2**v)
                        if v==c+2:
                            assert 1-fail < F(2,3)
                        else:
                            assert (1-fail)/(1-F(1,2**c)) <= F(3,4)+F(3,2**n)
                        thresholds += 1
    print(dict(sparse=sparse,adaptive=tests, mixed=mixed, randomized=guesses, thresholds=thresholds))

if __name__ == "__main__":
    main()
