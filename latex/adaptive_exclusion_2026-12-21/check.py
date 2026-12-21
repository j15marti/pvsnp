"""Finite checks of adaptive noisy exclusion moment and exact tail.
No claim of asymptotic evidence for NARE."""
import itertools
import math
import random
from fractions import Fraction

rng = random.Random(3476)
cases = 0
largest = 0.0
for B in range(2, 6):
    for K in (2, 3, 4):
        for q in range(B):
            for trial in range(12):
                # Per-target random decision trees; all actual probes distinct.
                def tree(i, left, remaining):
                    if left == 0 or (left < q and rng.random() < 0.2):
                        return ('leaf', rng.randrange(1 << K))
                    j = rng.choice(remaining)
                    rem = [x for x in remaining if x != j]
                    return ('query', j, [tree(i, left-1, rem) for _ in range(K)])
                trees = [tree(i, q, [j for j in range(B) if j != i]) for i in range(B)]
                def mask(t, F):
                    while t[0] == 'query':
                        t = t[2][F[t[1]]]
                    return t[1]
                numerators = []
                moments = [0.0, 0.0, 0.0]
                for F in itertools.product(range(K), repeat=B):
                    masks = [mask(t, F) for t in trees]
                    sizes = [v.bit_count() for v in masks]
                    H = sum(bool(v & (1 << x)) for v, x in zip(masks, F))
                    numerator = Fraction(sum(sizes), 2*K)-H
                    numerators.append(numerator)
                    moments[0] += 2**float(numerator/(q+1))
                    for h, lam in enumerate((0.5, 2), 1):
                        score = sum(-math.log2(1-a/K+(a/K)*2**(-lam)) for a in sizes)-lam*H
                        moments[h] += 2**(score/(q+1))
                total = K**B
                for v in moments:
                    largest = max(largest, v/total)
                    assert v <= total*(1+1e-12), (B,K,q,trial,v/total)
                # Exact integer Markov tail test, integer L.
                for L in range(5):
                    count = sum(v > (q+1)*L for v in numerators)
                    assert count*(2**L) <= total
                cases += 1

for q in range(5):
    B = 2*(q+1)
    good = 0
    for F in itertools.product((0,1), repeat=B):
        H = 0
        for i in range(B):
            group = range(i//(q+1)*(q+1), (i//(q+1)+1)*(q+1))
            pred = sum(F[j] for j in group if j != i) % 2
            H += F[i] == (1-pred)
        good += H == 0
    assert good * 2**(B//(q+1)) == 2**B
print(f'{cases} exhaustive random decoder systems; 3 moments each; exact integer tails passed.')
print(f'Maximum numerical moment: {largest:.12f}')
print('5 parity-group dependence controls passed.')
