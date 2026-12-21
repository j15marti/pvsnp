"""Finite checks for E54-E56. Python 3, standard library only."""
from itertools import product, combinations
from collections import Counter
from random import Random
rng = Random(54)

def basis(rows):
    pivots = {}
    ids = []
    for i, x in enumerate(rows):
        while x:
            j = x.bit_length()-1
            if j not in pivots:
                pivots[j] = x
                ids.append(i)
                break
            x ^= pivots[j]
    return ids

def skeleton(rows, width):
    I = basis(rows)
    J = basis([sum(((rows[i] >> j)&1)<<a for a,i in enumerate(I))
               for j in range(width)])
    assert len(I)==len(J)
    r = len(I)
    aug = [sum(((rows[i]>>j)&1)<<a for a,j in enumerate(J)) | (1<<(r+b))
           for b,i in enumerate(I)]
    for j in range(r):
        k = next(i for i in range(j,r) if aug[i]>>j&1)
        aug[j],aug[k] = aug[k],aug[j]
        for i in range(r):
            if i!=j and aug[i]>>j&1:
                aug[i] ^= aug[j]
    return I,J,[z>>r for z in aug]

def join(left, right, inv):
    out = []
    for row in left:
        value = 0
        for j, mask in enumerate(inv):
            if row>>j&1:
                for i,v in enumerate(right):
                    if mask>>i&1:
                        value ^= v
        out.append(value)
    return out

def expand(x, labels):
    return sum(((x>>i)&1)<<j for i,j in enumerate(labels))

def rebuild(f, labels, cuts, fixed=0):
    if not cuts or len(labels)<2:
        return f
    cut, corr = cuts[0]
    a = [i for i in labels if cut>>i&1]
    b = [i for i in labels if i not in a]
    if not a or not b:
        return rebuild(f, labels, cuts[1:],fixed)
    X = [expand(i,a) for i in range(1<<len(a))]
    Y = [expand(i,b) for i in range(1<<len(b))]
    def c(x,y):
        return corr>>(fixed|x|y)&1
    rows = [sum((f[x|y]^c(x,y))<<j for j,y in enumerate(Y)) for x in X]
    I,J,inv = skeleton(rows,len(Y))
    left = [0]*len(X)
    for l,j in enumerate(J):
        y = Y[j]
        col = rebuild({x:f[x|y] for x in X},a,cuts[1:],fixed|y)
        for i,x in enumerate(X):
            left[i] |= (col[x]^c(x,y))<<l
    right = []
    for i in I:
        x = X[i]
        row = rebuild({y:f[x|y] for y in Y},b,cuts[1:],fixed|x)
        right.append(sum((row[y]^c(x,y))<<j for j,y in enumerate(Y)))
    ans = join(left,right,inv)
    return {x|y:(ans[i]>>j&1)^c(x,y) for i,x in enumerate(X) for j,y in enumerate(Y)}

for z in range(65536):
    rows = [(z>>(4*i))&15 for i in range(4)]
    I,J,inv = skeleton(rows,4)
    assert join([sum(((v>>j)&1)<<i for i,j in enumerate(J)) for v in rows],
                [rows[i] for i in I],inv)==rows
entries = 0
for m in range(3,9):
    for trial in range(50):
        f = {x:rng.randrange(2) for x in range(1<<m)}
        cuts = [(sum(((i>>j)&1)<<i for i in range(m)),rng.getrandbits(1<<m))
                for j in range((m-1).bit_length())]
        if trial==0:
            cuts[0] = (cuts[0][0],sum(v<<x for x,v in f.items()))
        assert rebuild(f,list(range(m)),cuts)==f
        entries += len(f)
# Check the signature collision bound for all families on three coordinates.
count = 0
for mask in range(1,256):
    fam = [c for c in range(8) if mask>>c&1]
    for t in (1,2,3):
        for k in (2,3):
            bad = sum(max(Counter(tuple(c>>i&1 for c in cuts) for i in range(3)).values())>=k
                      for cuts in product(fam,repeat=t))
            assert bad <= 8*(2**(4-k))**t
            count += 1
print('4x4 matrices',65536,'recursive entries',entries,'family checks',count)
