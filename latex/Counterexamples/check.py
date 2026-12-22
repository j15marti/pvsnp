"""Small checks for Counterexamples.tex. No asymptotic theorem is inferred."""
from itertools import product

def bit(x):
    return x.bit_count() & 1

def fibers():
    count = 0
    for m in range(1, 4):
        for k in range(1, 4):
            for rows in product(range(1 << k), repeat=m):
                cols = [sum(((v >> j) & 1) << i for i,v in enumerate(rows)) for j in range(k)]
                image = {sum(bit(v & u) << i for i,v in enumerate(rows)) for u in range(1 << k)}
                null = [d for d in range(1 << m) if all(not bit(d & c) for c in cols)]
                for shift in range(1 << m):
                    predicted = {v for v in range(1 << m) if all(bit((v ^ shift) & d) == 0 for d in null)}
                    assert predicted == {v ^ shift for v in image}
                    count += 1
    return count

def extensions():
    count = 0
    # Two old bits, two child rows, all possible old winning sets.
    # Bit u+4b of a row indicates acceptance of (u,b).
    mask = 15
    for f in range(256):
        for g in range(256):
            projected = (f & g & mask) | ((f & g) >> 4)
            bad = 0
            for a,b in product((f,g), repeat=2):
                bad |= (~a) & (~(b >> 4)) & mask
            for old in range(16):
                assert (old & bad == 0) == (old & ~projected == 0)
                count += 1
    return count

def diagonal():
    count = 0
    # Each block is SAT exactly when its proposed proof has an error.
    # Test soundness of own-block and global modes, including mixtures.
    for k in range(1,9):
        allbits = (1 << k)-1
        for valid in range(1 << k):
            sat = valid ^ allbits
            for glob in range(1 << k):
                sound = ((valid & ~glob & ~sat) == 0
                         and ((valid & glob) == 0 or sat == allbits))
                if sound:
                    assert valid == 0 and sat == allbits
                count += 1
    return count

def polys():
    count=0
    for k in range(1,4):
        for coeffs in product((0,1), repeat=1 << k):
            def ev(c,x):
                return sum(a for S,a in enumerate(c) if S & x == S) & 1
            for i in range(k):
                j = 1 << i
                out=[(coeffs[S] ^ coeffs[S ^ j]) if S & j else 0 for S in range(1<<k)]
                for x in range(1 << k):
                    assert ev(out,x) == ev(coeffs,x)*bool(x & j)
                    for b in (0,1):
                        sub=[0 if S & j else coeffs[S] ^ (b & coeffs[S|j]) for S in range(1<<k)]
                        assert ev(sub,x) == ev(coeffs,(x & ~j) | (b << i))
                    count+=1
    return count

def examples():
    count=0
    for r in range(1,6):
        def q(x):
            return bit((x & (x >> 1)) & sum(1 << (2*i) for i in range(r)))
        assert sum(1-q(x) for x in range(1<<(2*r))) == (1 << (2*r-1))+(1 << (r-1))
        for x in range(1 << (2*r)):
            if x:
                assert any(q(x)^q(1<<j)^q(x^(1<<j)) for j in range(2*r))
            count+=1
    for k in range(1,6):
        for T in range(1<<k):
            for z in range(1<<k):
                y=0
                for i in range(k):
                    x=(T>>i)&1
                    a=(z>>i)&1
                    nxt = [b for b in (0,1) if all((y!=u or x!=v or b==(u^v^a))
                            for u,v in product((0,1),repeat=2))]
                    assert len(nxt)==1
                    y=nxt[0]
                assert y==bit(T^z)
                count+=1
    return count

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions.")
    for name,test in [("Affine images",fibers), ("Extensions",extensions),
                      ("Abstract soundness",diagonal),("Polynomial identities",polys),
                      ("Quadratic and parity controls",examples)]:
        print(f"{name} | {test():,} cases passed")
    print("Finite checks only. No collapse or asymptotic size bound is tested.")
