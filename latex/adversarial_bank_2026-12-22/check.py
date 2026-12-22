"""Finite checks of the format lemmas, not a test of the matched-run premise."""
import itertools
import math
import random

rng = random.Random(20261222)

def monomial_mask(m, n):
    return sum(1 << x for x in range(1 << n) if x & m == m)

def truth(anf, mm):
    result = 0
    for j, mask in enumerate(mm):
        if anf >> j & 1:
            result ^= mask
    return result

n = 4
mm = [monomial_mask(j, n) for j in range(1 << n)]
for a in range(1, 1 << (1 << n)):
    d = max(j.bit_count() for j in range(1 << n) if a >> j & 1)
    assert truth(a, mm).bit_count() >= 1 << (n - d)
print("Minimum distance: all 65,535 nonzero four-variable ANFs passed.")

n, k, D = 7, 3, 9
mm = [monomial_mask(j, n) for j in range(1 << n)]
allowed = [j for j in range(1 << n) if j.bit_count() <= k]
family = [0] + [
    truth(sum(rng.randrange(2) << j for j in allowed), mm)
    for _ in range((1 << D) - 1)
]
L = (D + 1) * (1 << k)
bank = [rng.randrange(1 << n) for _ in range(L)]
assert all(not f or any(f >> r & 1 for r in bank) for f in family)
print(f"Degree bank: {len(family)} fixed sections, {L} seeds, exact zero/nonzero tests passed.")

r, k = 4, 3
tags = [sum(1 << (j * r + a) for j, a in enumerate(t))
        for t in itertools.product(range(r), repeat=k)]
def H(i, t):
    return i & t == t
for t in tags:
    assert sum(H(i, t) for i in range(1 << (r * k))) == 1 << (r*k-k)
    assert next(i for i in range(1 << (r * k)) if H(i, t)) == t
    assert H((1 << (r * k)) - 1, t)
assert all(H(i, t) == (i == t) for i in tags for t in tags)
remaining = set(tags)
steps = 0
while remaining:
    t = min(remaining)
    i = next(i for i in range(1 << (r*k)) if H(i, t))
    remaining = {u for u in remaining if not H(i, u)}
    steps += 1
assert steps == r**k
print(f"Block control: rank {r**k}, {steps} exact prefix refinements, all-ones bank 1, density 1/{1<<k}.")

for q in range(1, 10):
    for t in range(1 << q):
        selector = lambda tag, seed: tag
        failure = lambda i, tag: int(i == tag)
        assert all(failure(selector(t, seed), t) == 1 for seed in (0, (1<<q)-1))
        assert sum(failure(i, t) for i in range(1 << q)) == 1
print("Point control: one tag-dependent check covers all tags through q=9.")

# A seed domain of 64 checks, dense on tags 0..55 and
# singleton tails on 56..63. Prefix selection can leave the sparse tail.
M = 64
def HH(i, t):
    return (i == t or i < 32) if t < 56 else (i == t)
def rank(masks):
    piv = {}
    for x in masks:
        while x:
            j = x.bit_length() - 1
            if j in piv:
                x ^= piv[j]
            else:
                piv[j] = x
                break
    return len(piv)
W = [t for t in range(M) if sum(HH(i, t) for i in range(M)) < M//2]
assert W == list(range(56,64))
rows = [sum(HH(i,t) << t for t in range(M)) for i in range(M)]
tail_rank = rank(sum(HH(i,t) << j for j,t in enumerate(W)) for i in range(M))
rem = [t for t in range(M) if not HH(0,t)]
steps = 0
while rem:
    t = rem[0]
    i = next(i for i in range(M) if HH(i,t))
    rem = [u for u in rem if not HH(i,u)]
    steps += 1
assert steps == tail_rank == 8
print(f"Hybrid: rank(full)={rank(rows)}, rank(tail)={tail_rank}, one bank check plus {steps} appends.")

# Rows use the low n bits for the coefficients and bit n for RHS.
def parity_affine(rows,n):
    piv = {}
    for row in rows:
        while row & ((1 << n) - 1):
            j = (row & ((1 << n)-1)).bit_length() - 1
            if j in piv:
                row ^= piv[j]
            else:
                piv[j] = row
                break
        else:
            if row:
                return 0
    return int(len(piv) == n)

def satisfies(rows,n,x):
    return all(((row & x).bit_count() & 1) == (row >> n) for row in rows)

n = 6
def system(m):
    return [rng.randrange(1 << (n+1)) for _ in range(m)]

families = [[system(rng.randrange(n+2)) for _ in range(rng.randrange(1,8))]
            for _ in range(128)]
families += [[[(1<<j) | (((i>>j)&1)<<n) for j in range(n)]]
             for i in range(1 << n)] # point indicators
hashes = [system(rng.randrange(1,n+2)) for _ in range(350)]
comparisons = 0
for terms in families:
    f = [x for x in range(1<<n)
         if sum(satisfies(term,n,x) for term in terms)&1]
    detected = False
    for hh in hashes:
        predicted = sum(parity_affine(term+hh,n) for term in terms)&1
        actual = sum(satisfies(hh,n,x) for x in f)&1
        assert predicted == actual
        detected |= bool(predicted)
        comparisons += 1
    assert detected == bool(f)
print(f"Dynamic parity: {len(families)} sections, {len(hashes)} hashes, {comparisons} exact parity comparisons.")

for q in range(8,21):
    M = 1 << q
    s = int(2**(q/3))
    assert s + 1 + M * math.log2(s) < M/2 * math.log2(M/2)
print("Permutation list count: sufficient strict inequality verified for q=8..20.")
print("All finite checks passed; no matched-run coverage or P vs NP separation tested.")
