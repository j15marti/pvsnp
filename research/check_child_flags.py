"""Exhaust bounded instances of the three output conventions."""
def rank(rows):
    basis = {}
    for x in rows:
        while x:
            i = x.bit_length()
            if i not in basis:
                basis[i] = x
                break
            x ^= basis[i]
    return len(basis)


def check(m, k, p):
    n, t = 1 << m, 1 << k
    seen = set()
    for f in range(n):
        for w in range(n):
            j = (f & w).bit_count() % 2
            # On prefix equality replace the high bits of F by p.
            a = (f >> k == p) * (((p & (w >> k)).bit_count()
                                 + (f & w & (t-1)).bit_count()) % 2)
            assert a == j * (f >> k == p)
            flags = [a]
            for i in reversed(range(k)):
                children = []
                for b in flags:
                    right = b & (f >> i)
                    children.extend((b ^ right, right))
                flags = children
            assert flags == [j * (f == p*t+z) for z in range(t)]
            if a:
                seen.add(f % t)
            # Use the last label as default, omit its test.
            zhat = t-1
            for z, bit in enumerate(flags[:-1]):
                if bit:
                    zhat ^= z ^ (t-1)
            assert not a or zhat == f % t
    assert len(seen) == t
    assert rank([t | z for z in seen]) == k+1
    return n*n


if __name__ == "__main__":
    print(sum(check(m,k,p) for m in range(2,7) for k in range(1,m)
              for p in range(1, 1 << (m-k))), "prefix/input cases")
