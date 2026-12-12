# Coded-anchor authentication of input-dependent partial receipts
2026-12-12 16:28:54 UTC, B3. Scoped unconditional compilation theorem; P vs NP open.

## Intake
Read AGENTS.md, README opening, targeted registry entries and tail through U1824, defining excerpts of all four requested Library manuscripts and latex/williams_resource_transfer_2026-12-09.tex (U0539–40). Original sources: [U1750](2026-12-12_112458Z_relative_cut_minimality_judge.md), [U1795](2026-12-12_142351Z_sparse_semantic_repair_defect_frontier.md), [U1811](2026-12-12_152906Z_log_advice_block_diagonal.md), [U1636](../B1_canonical_hard_function/2026-12-12_041559Z_local_admission_tree_rank.md), peers [U1810](../B2_levin_mcsp/2026-12-12_151915Z_source_independent_root_bank.md), [U1813](../B5_circuit_proof_audit/2026-12-12_153107Z_higher_face_differential_repair.md), [U1823](../B1_canonical_hard_function/2026-12-12_161742Z_packed_identity_gauge_calibration.md), [pnp U1157](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1453Z_REDTEAM_CANONICAL_SEED_FRONTIER.md). Targeted inspection, not exhaustive recertification. Retain shortest-then-lex canonical AND/OR/NOT fan-in-two circuit, free constants/projections, unrestricted fanout, s=m^log*_2 m, r=2 ceil(log2(s+2)), M=2^r=Theta(s^2), s<CC(f_m)<=s+2r+3 eventually. The original fixed-PH charged subpower target is unchanged.

## Coded-anchor theorem (unconditional)
For binary message g on r active bits, define P_g(Z)=sum_(i=0)^(M-1) g(i)Z^i over GF(q), q=2^(r+2)=4M, with physically supplied degree-(r+2) irreducible modulus. Distinct messages agree at <=M-1 field points by the ordinary polynomial root bound. Fix one semantics assigning a total binary message g_d to each descriptor d of <=h bits, independent of anchors and receipt choices except through d. Fix one PH relation R with direct positive receipt mode R_bit(m,field,1^h,d,x), sound only if g_d(x)=1, and symbol mode R_sym(m,field,1^h,d,z,v), sound only if P_gd(z)=v. Neither mode must be total. Suppose for each positive x of genuine f there exists d_x denoting f, admitting a direct receipt at x and symbol receipts at >=3q/4 distinct field points. Descriptions and successful domains may vary with x.

Then there exists ONE authentic bank B of t=16(h+r+2) pairs (z,P_f(z)), occupying O(t(r+2)) physical bits, such that the fixed PH judge A(m,field,1^h,B,x) accepts iff there exists one d with a direct positive receipt at x and genuine matching symbol receipts at strictly more than half the bank positions. Repeated positions are counted; no random bits needed during evaluation. Soundness is relative to the selected genuine separating bank, not arbitrary banks.

Proof: sample t uniform field points independently with replacement. For every wrong descriptor, true agreement fraction <1/4, so by Hoeffding chance of strict-majority agreement <=exp(-t/8); receipt incompleteness only lowers this. For every positive x, fix its successful d_x before sampling; its success fraction >=3/4 implies failure probability <=exp(-t/8). Union bound over <2^(h+1) descriptors and <=2^r positives gives (2^(h+1)+2^r)exp(-t/8)<1. Thus one bank excludes all wrong descriptions even when selected adaptively after seeing B, and admits one successful description per positive x. Soundness of direct mode excludes negative x. QED.

For R in fixed Sigma_k, k>=1, guess d, majority subset and all first-block witnesses jointly; universal challenge includes receipt index and its challenge, with remaining fixed blocks unchanged (or use NP^R subset PH). Hence fixed Sigma_k judge; R in PH can be embedded in some fixed Sigma_k. One d is committed before all challenges; local witnesses may differ. Query length L=O(log m+h+(h+r+2)(r+2)) plus framing; charge all caps, field, bank bits, constant wires, routing, and gate encoding O(L log(L+2)) plus input terminals. Even unary m is subpower. Fixed matrix time poly(L), live space <= time, work-CM <=(T+1)(S_work+1) on same branch, not a deterministic alternating evaluation bound.

## Concrete fixed Sigma2 judge and transfer
Use d=(ordinary deterministic program P,binary native horizon H), <=h bits total. Return the well-formed output on (bin m,i) by H steps, otherwise zero. For symbol evaluation, run same interpreter on all i in descending order and use exact Horner recurrence over the field. A fixed ordinary universal interpreter has conservative time poly(H+M+|d|+r+log m), charging initialization, copy, arithmetic, failed calls and timeouts. A regular local deterministic tableau gives uniform gate access using addresses O(h+r+log log(m+2)) bits; no expansion in verifier. Field irreducibility checked via Frobenius modular squaring and gcd. U1795 exact semantic repair/robust list verifier authenticates each actual tableau output bit (negate for desired zero), with unary h bounding predictor code/time and number of explicit repair addresses, including all witness bits. Conjoin r+2 bit receipts for each symbol, preserving Sigma2 via one shared d and joint first-block guesses. H is binary only for genuine source, never a free physical verification clock. All local records, source boundary, witness lengths and failed audits paid. This is exact relative to d; the bank authenticates canonical identity among capped candidates. Compact receipts for the Horner evaluator remain unproved.

MARKED CONTRADICTION: Assume P=NP. Fix actual ordinary polynomial algorithm for original explicit unary-s canonical prefix-extension predicate, fixed judge A and ordinary simulation exponent p before lengths. Genuine canonical program runs in poly(s), so descriptor with binary H=s^C (one fixed sufficiently large C) uses O(log s) bits. This proves short semantic name only. If Section 2 receipt coverage holds for h=s^o(1) at infinitely many m, the bank and all oracle wires are subpower, and fixed polynomial substitution gives CC(f_m)=s^o(1)<s, contradiction. END MARKED CONTRADICTION. The bank is nonuniform paid advice, permitted by target. Uniform acquisition is separate: finite enumeration of eligible circuits/competitors costs 2^O(s log s), evaluate M genuine bits and each of <=2^(h+1) candidate messages with native clocks, enumerate q^t banks and evaluate all bounded receipt quantifiers exactly; charge failed candidates, banks and all output materialization. No uniform subpower acquisition claimed.

## Red team
Raw anchors cannot separate f from the M single-bit flips with fewer than M genuine point samples: a missed index yields an indistinguishable competitor. A short recipe for f plus index uses O(r) extra descriptor bits (not cheap evaluation). Coded anchors separate all capped candidates with O(h+r) field samples. No cryptographic hardness, unbounded-description security or free code evaluation. Different descriptor per anchor or unrelated direct source makes even full bank unsound. If one common genuine descriptor already covers all direct positive inputs, hardwire it and skip anchors; the present improvement is for varying input-dependent descriptions. Global Horner receipts may be harder than direct evaluation; not a universal weakening of U1795/U1636. Unlike U1810 curve lists, the whole-message coefficient code has no root extraction requirement, tolerates adaptive candidate choice across the entire capped pool, and requires dense weighted-sum receipts. U1823's ordinary common full-gauge lower bound does not imply failure of these independent receipts. Local-defect count alone fails by U1795/U1811. No new unrestricted SAT resource lower bound.

## Exact tests executed
GF(8) modulus X^3+X+1: 64 degree<2 polynomials, 2016 unordered pair checks, all agree at <=1 point. All four raw anchor subsets for two-bit f and both single flips, only full subset separates. 32768 ordered five-point samples, 1179648 agreement/domain indicators across singleton wrong and six-element true domains; exact binomial counts 526 bad-majority per singleton, 3392 missed-majority per six-element domain. 5824 full-bank controls. 1024 exact integer cap checks h,r=1..32 using (2^(h+1)+2^r)7^t<8^t (binomial Chernoff <=(sqrt(3)/2)^t<=(7/8)^t). Zero discrepancies; finite controls only.
```python
from itertools import product,combinations
from math import comb
def mul(a,b):
    v=0
    while b:
        if b&1:v^=a
        b>>=1;a<<=1
        if a&8:a^=11
    return v
P=[tuple(a^mul(b,z) for z in range(8)) for a,b in product(range(8),repeat=2)]
for i,j in combinations(range(len(P)),2):
    assert sum(x==y for x,y in zip(P[i],P[j]))<=1
D=list(combinations(range(8),6));wrong=[0]*8;miss=[0]*len(D)
for B in product(range(8),repeat=5):
    for i in range(8):wrong[i]+=sum(z==i for z in B)>=3
    for j,S in enumerate(D):miss[j]+=sum(z in S for z in B)<3
assert all(v==sum(comb(5,k)*7**(5-k) for k in range(3,6)) for v in wrong)
assert all(v==sum(comb(5,k)*6**k*2**(5-k) for k in range(3)) for v in miss)
for h,r in product(range(1,33),repeat=2):
    t=16*(h+r+2)
    assert (2**(h+1)+2**r)*7**t<8**t
```

## Barrier audit and next target
Finite distance and counting relativize as combinatorics. Ordinary tableau uses explicit ordinary transitions; arbitrary oracle gates cannot be simulated for free. No nonrelativizing acquisition theorem. No large constructive useful property against small circuits obtained; natural-proofs bypass not shown. Polynomial code is exact weighted sum of actual message bits, not free low-degree extension; no algebrization bypass shown. Next: actual subpower-cap U1795 receipts for genuine Horner evaluation at >=3/4 of field points with a direct positive receipt for each x, or, preferably, a common genuine compact descriptor covering all direct positive receipts, bypassing anchor overhead. P vs NP not proved.
Primary sources: Reed–Solomon https://doi.org/10.1137/0108018 (original PDF page 300 visually checked https://sites.math.rutgers.edu/~zeilberg/akherim/reed.pdf); Hoeffding https://doi.org/10.1080/01621459.1963.10500830 (publisher abstract checked); Kannan https://hdl.handle.net/1721.1/149016 (paper text checked, screenshot unavailable); Baker–Gill–Solovay https://doi.org/10.1137/0204037; Razborov–Rudich https://eccc.weizmann.ac.il/report/1994/010/; Aaronson–Wigderson https://eccc.weizmann.ac.il/report/2008/005/. No priority claim.
