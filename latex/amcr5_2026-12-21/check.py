#!/usr/bin/env python3
"""Exact finite audit for AMCR-5. No asymptotic lower-bound experiment."""
from fractions import Fraction
from itertools import product
from math import exp, log
from pathlib import Path
import csv
import random

def threshold(s):
    return s + 2 * s.bit_length() + 4

def profile_accuracy(bits, p):
    return sum(q if b else 4-q for b, q in zip(bits, p))

def main():
    rows = []
    # Every table on 4 bits. Profiles are finite toy data, not all programs.
    L, m = 16, 4
    rng = random.Random(20261221)
    masks = [(0, (0,) * L), (1, (1,) * L)]
    profiles = [(0,) * L, (4,) * L]
    for i in range(12):
        s = 3 + i % 2
        masks.append((s, tuple(rng.randrange(2) for _ in range(L))))
        profiles.append(tuple(rng.randrange(5) for _ in range(L)))
    good = 0
    first = None
    observed_bad = [0] * len(masks)
    for bits in product((0,1), repeat=L):
        bad = False
        for i, (s, mask) in enumerate(masks):
            vals = [b for b, take in zip(bits, mask) if take]
            violation = len(vals) >= threshold(s) and len(set(vals)) == 1
            observed_bad[i] += violation
            bad |= violation
        # low promised threshold 1/2+1/(2m); multiply by 4L exactly
        max_score = max(profile_accuracy(bits,p) for p in profiles)
        if not bad and Fraction(max_score,4*L) <= Fraction(1,2)+Fraction(1,2*m):
            good += 1
            if first is None:
                first = bits
    assert first is not None
    for (s, mask), obs in zip(masks, observed_bad):
        k = sum(mask)
        expect = 2 * (1 << (L-k)) if k >= threshold(s) else 0
        assert obs == expect
    rows.append(("finite_tables",L,2**L,good,"toy canonical feasibility; no universal-machine enumeration"))
    rows.append(("mask_event_counts",L,len(masks),len(masks),"exact 2^(1-k) for tested masks"))
    rows.append(("first_table_max_accuracy",L,len(profiles),str(Fraction(max(profile_accuracy(first,p) for p in profiles),4*L)),"randomized profile probabilities quarter-valued"))
    for m in range(12,61):
        L = 1 << m
        B = L // (16*m*m)
        log_union = (B+1)*log(2) - L/(2*m*m)
        assert log_union < log(0.25)
    rows.append(("union_bound_m12_to60","12..60",49,49,"randomized union contribution <1/4"))
    bound = sum((Fraction(2**s, 2**(threshold(s)-1)) for s in range(100)), Fraction(0))
    assert bound < Fraction(1,4)
    rows.append(("mask_union_prefix","0..99",100,str(bound),"finite sum <1/4; analytic infinite bound in paper"))
    # Minimum-gate semantic identity: no zero-gate wire or constant is AND.
    u = (0,0,1,1)
    v = (0,1,0,1)
    no_gate = {(0,)*4,(1,)*4,u,v}
    for b in (0,1):
        f = tuple(b & a & c for a,c in zip(u,v))
        assert (f in no_gate) == (b == 0)
    rows.append(("zero_or_one_gate",2,2,2,"free constants and AND gate"))
    # Model arithmetic: compare exponent boundary for exact online work.
    count = 0
    for d in range(1,21):
        for kappa in range(1,5):
            for b,t in product(range(21),repeat=2):
                assert ((b<d and t<kappa*d) == (max(Fraction(b),Fraction(t,kappa))<d))
                count += 1
    rows.append(("exponent_boundary",20,count,count,"strict boundary only"))
    dst = Path(__file__).with_name("Ledger.csv")
    with dst.open("w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(("operation","scale","tests","result","scope"))
        writer.writerows(rows)
    for row in rows:
        print(*row,sep=" | ")

if __name__ == "__main__":
    main()
