# B1: Clean-child mixed signed-record and sparse-median moment exclusion

UTC 2026-12-13 15:24:50. P versus NP OPEN. New unconditional implication about a hypothetical all-input exact QBF2 controller, not acquisition of that controller. The additional coverage premise is explicit: ordinary D/C/S compilation images must support pure (record-free) recursion. No blanket claim that compiled inputs are easy.

## 1. Intake, sources, and target

Read AGENTS.md, retrieved current README and unconditional.txt (relevant entries and recent tail through U2187), original U1895, U1916, U2004, U2160, U2174 and U2177; checked pnp CURRENT_HANDOFF M49-RCC and recent U2175/76, U2180–87 registry reports. Targeted review, not full independent recertification of the archive. U2174 is all-table but its compact C/S channels require lex order; U2177 allows long arbitrary-order tables by signed near/far records but charges every occurrence. The precise question is whether we can use both together without paying occurrence records at all the D/C/S descendants. Naively adding their moment inequalities is invalid: see section 4. Instead isolate the genuine compilation-image coverage needed for record-free child recursion, with the same G and the same original-scale resource charges.

Original proofs:
- U1895 https://github.com/j15marti/pvsnp/blob/fa38b9be907c8bbef654ac950b7aff0b001c9f68/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-12_232426Z_certified_smallness_stratified_median.md
- U1916 https://github.com/j15marti/pvsnp/blob/dd24f9330ec6981a7878d23dd7f0f3840cffb529/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_002026Z_global_anchor_minimum_prefix.md
- U2004 https://github.com/j15marti/pvsnp/blob/4c7b385633c65b5622ec9692fd6c8655e27690b2/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_041939Z_dyadic_cofactor_dictionary_templates.md
- U2160 https://github.com/j15marti/pvsnp/blob/b232673a6c7f3152687046b215d8c6be1d6d7935/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_132134Z_universal_seed_bank_sparse_qbf2.md
- U2174 https://github.com/j15marti/pvsnp/blob/57cabf3269dee2c0ef6bb35e310272a7e7ed1a23/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_142600Z_mixed_seed_moment_bootstrap.md
- U2177 https://github.com/j15marti/pvsnp/blob/6046044f1c5febea1870d11cc0c732b9ac8a2c1e/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_143341Z_near_far_signed_complete_stream.md
- pnp https://github.com/j15marti/pnp/blob/main/research/coordination/CURRENT_HANDOFF.md

Primary literature: MMW STOC 2019 https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf PDF indices 7 and 8 (Theorems 1.2, 4.1 and proof of 1.3) visually verified; FLMV https://lance.fortnow.com/papers/files/tst.pdf PDF index 4 opposite-polarity hierarchy proof verified; Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf PDF index 20 Theorem 5.2 bit-local robust QBF completeness verified; Chen et al https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70 primary abstract. Cheraghchi et al STACS 2021 https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.STACS.2021.23 primary abstract: one-tape and branching-program lower bounds at particular thresholds, not a same-model RAM lower bound. Classical recursive moment induction, union bounds and checkpoint verification credited. No bibliographic priority claim.

## 2. Pure-child mixed signed-record theorem (unconditional implication)

Fix one uniform exact deterministic ordinary G deciding robust explicit QBF2 on all genuine physical inputs, both source signs, with actual complete MCSP decision streams (canonical search allowed on D/C/S at the stated additional cost). Native word size O(log M), standard FLMV-compatible indexed memory, all actual emissions charged, every address once, each query complete before its reply, all close by halt; no free restart, source pointer or oracle wires. Cap g_i<=N_i=2^n_i, ordinary AND/OR/NOT basis, free constant wires, every gate counted, fixed padded code width L_i=Theta((n_i+g_i+1)log(n_i+g_i+2)); n_i=O(log M). D and F permit arbitrary addressed order and C and S require lex order. F is decision only here. Adaptive concurrency allowed, charged native T and simultaneous writable B include every retained handle, route, table, child buffer, code, output and scratch (recursion stack handled below).

There are two fixed uniformly implemented elimination modes, pure and mixed, both operating the SAME G on actual input. Mode and channel selection are paid deterministic rules based on mode, actual header and native state. The pure mode only permits D/C/S from U2174. The mixed mode also permits F from U2177. D/C/S compiled children always enter pure mode, regardless of parent's mode. F semantic children enter mixed mode. The pure coverage hypothesis is ONLY for actual physical images of the fixed D/C/S child compilers (including all allowed short query descriptors, not merely those from one selected source). On each such genuine source, G with pure channel selection has valid D/C/S coverage, exact native behavior, and the same bounds specified below. Mixed coverage is required on every genuine QBF2 source. No efficient membership test for compiler image is used: the mode bit is assigned at construction, a failed pure computation aborts. Pure coverage does not follow from robust completeness or PH collapse alone. Any needed changes to G's stream behavior require a proved implementation, not a mode flag that changes semantics.

D: explicit materialized complete table, one Sigma2 child for decision, O(L_i+1) for canonical search, soft-O(N_i) length. C: exact lex block merge, soft-O(N_i+L_i) children of soft-O(L_i) length. S: U2160 universal affine Toeplitz seed tape, soft-O(L_i^2) children of soft-O(L_i) length, soft-O(N_i L_i+L_i^3) local work, exact result or abort for any seed. F: U2177 signed near/far record with padded width
    R_i = soft-O(L_i+min(N_i,ceil(sqrt(N_i(L_i+1))))),
including address/label bits, ordinal and padding. A YES circuit agrees on every emitted address; NO near gives a legal code plus exact sparse error list with a FALSE equivalence child, NO far gives authenticated labeled sample with a FALSE nonfit child. A nearest feasible truth table at distance <=q gives a near record; otherwise q=min(N,ceil(sqrt(N(L+1)))) independent addresses and the union bound over <=2^L codes give an existing far sample. Neither nearestness nor random execution is required. One explicit QBF2 child of soft-O(R_i) length per NO, none needed for decision YES; pad/charge the upper bound regardless. Verification soft-O(N_i L_i+R_i) scan and construction, indexed record lookup; no source-dependent record acquisition charged as ordinary work because the entire record tape is quantified.

For fixed A>=1, B>=0, 0<epsilon<A and 0<=h<1, suppose in BOTH required modes on the specified genuine inputs (uniform over all lengths, fixed constants):
    W_A = sum_D(decision) N_i^A + sum_D(search)(L_i+1)N_i^A
          +sum_C (N_i+L_i)L_i^A +sum_S L_i^(A+2)
          +sum_F R_i^A <= M^(A-epsilon+o(1));
    T + sum_(S,F) N_i L_i <= M^(A+o(1));
    simultaneously live total writable bits <= M^(B+o(1));
    sum_F R_i <= M^(h+o(1)).
In pure mode the F sums are zero. Explicit child construction, routing, syntax, failed searches, immutable-tape address words and all output charged. Use padded deterministic width bounds and include full F record width in B (conservative). Soft-O absorbs polylog factors; fix rational positive slack and finite cutoff before lengths. For S use the good bank at each dyadic width, or enforce its selection cap and abort. The moment bound can use the listed padded per-stream costs, independent of the actual good seed's selected child identities; every D/C/S child has pure coverage by the image premise. F children, even if not such images, have mixed coverage.

Conclusion: both signs have exact ordinary two-block alternating verification with branch exponent, up to arbitrary fixed positive slack,
    E=max(h, 2(A-epsilon)/(A+2), (A+B)/2).
In particular A+B<2 excludes the controller unconditionally, since A<2 and h<1. This is an implication about the stated uniform controller, NOT an unconditional fast solver or a separation.

Proof: each S width at an input of length m satisfies L_i^(A+2)<=m^(A-epsilon+o(1)); the one length-only bank tape for all dyadic widths needed at root M and below has size H_S=M^(2(A-epsilon)/(A+2)+o(1)) by U2160 and U2174. Good banks exist simultaneously for ALL compact prefix descriptors at each width, including all later recursive frames, regardless of F choices; no source-specific seed construction. Write the bank once; no copies per frame.

Second immutable tape contains the F records in actual traversal order, including nested mixed descendants. At each F opening consume one padded length-delimited record, save its offset and handle, check syntax and recursively check its semantic child if required. The child is an actual ordinary compiled QBF2 input. Authenticate the record by checking actual stream emissions; deliver the claimed sign only at valid close. D/C/S children are processed by the pure interpreter and consume ZERO additional F records, even if numerous. No per-clean-node tape metadata, guessed routing or free table replay. Maintain one global occurrence cursor, paid in every complete checkpoint; a live concurrent record's offset is retained. Need not materialize the entire record bank in writable memory. For soundness arbitrary invalid tapes or clock/space/length overflow abort (never NO). At base cutoff exhaustive ordinary exact computation, no record needed.

Let H_F(m) bound total occurrence tape for a genuine mixed subexecution, with the shared good S banks held fixed. For any fixed r with h<r<1, local padded record mass is <=m^(h+o(1)). General-mode descendants are ONLY the F semantic children, with sum_j m_j<=soft-O(sum_F R_i)<=m^(h+o(1)). For integer m_j>=1, sum_j m_j^r<=sum_j m_j. Hence
    H_F(m)<=m^(h+o(1))+sum_F H_F(m_j).
Strong induction gives H_F(m)=O(m^r) with a finite cutoff and fixed multiplicative constant. Pure recursive subtrees contribute zero. This argument does not treat the time-moment sum as a record-mass sum. Both tapes are existentially written with known length caps, so total H exponent max(h,2(A-epsilon)/(A+2)) up to slack.

For time, across ALL children sum_j m_j^A<=soft-O(W_A)<=m^(A-epsilon/2) eventually, with max m_j<=m^(1-epsilon/(2A)). For any small tau>0, sum_j m_j^(A+tau)<=m^tau sum_j m_j^A<=m^(A+tau-epsilon/2). Local work O(m^(A+tau/2)) including all record handling, block merges, child compilation, S seed accesses, L_i^3 work (dominated by W_A as A>=1), allocation, failed queries and output. Both modes satisfy strong induction T_replay=O(m^(A+tau)); live parent state and one shrinking child's scratch give S_replay=O(m^(B+tau)). Recursion depth O(log log M) under fixed fractional decrease; root-address bit overhead polylog M charged in elementary interpreter steps, not copying immutable tapes. Use uniform fixed clocks with abort. Good tapes and genuine coverage give complete paths under relaxed clocks; arbitrary tapes cannot manufacture a completed false sign by strong induction on actual physical child lengths, because each earlier delivered exact oracle reply fixes the actual query stream until the next reply. U2160 completed outcomes exact independent of seed quality; F certificates require actual source matches and exact child truth, so no incorrect first reply can be delivered. Both modes have this soundness even without their coverage hypotheses.

Existentially guess both charged tapes and full mutable checkpoint configurations for an accepting replay of the desired source sign. Universally choose one transition interval, verify its ordinary deterministic trajectory and complete endpoints; check initial and final configurations and reject aborted outcome. Balance state-writing cost and segment work, soft-O(H_S+H_F+sqrt(T_replay*S_replay)). All tape offsets, recursion state, stack, source address, concurrent handles, and live code included. No oracle remains. NO recognizer complement and bit-local robust completeness (Williams Theorem 5.2) imply Sigma2 linear time in Pi2 sublinear time when E<1, contrary to FLMV Theorem 2.1. End proof.

## 3. Strict mixed numerical profile

Serialized decision streams, native t=7/5, B=11/20, A=7/5, epsilon=1/20, h=13/20. Mixed root may have:
- D: count exponent 21/20, table length exponent 1/5, code exponent <=1/10; arbitrary order. Moment 133/100=1.33; emitted volume exponent 1.25.
- F: count 1/10, table length 51/50=1.02, code width 2/25=.08, padded near/far width 11/20=.55. Arbitrary order. Moment 87/100=.87; record mass .65; local scan 6/5=1.2.
- Optional S: count 4/5, table length 7/20, code width 1/10; lex order. Moment 57/50=1.14, local scan 5/4=1.25.

These are simultaneously compatible with the physical emission budget 1.4 and serialized writable space .55. Pure child runs may use D/S with these exponents relative to their own physical input lengths, but MUST NOT need F. This is a hypothetical resource envelope, not an actual G or evidence of image coverage. All moment exponents <=A-epsilon=1.35. Generic seed bound 27/34=.7941176 (tighter actual .2), F tape .65, checkpoint score (1.4+.55)/2=39/40=.975. Strict margin .025. U2174 alone cannot handle the arbitrary-order F table longer than M (direct child not smaller; lex channels invalid). U2177 alone would charge at least one record bit per D occurrence, exponent 1.05>1. Here only F occurrences are charged on the input-specific tape, with no per-D occurrence proof records. Do not apply this numerical comparison to other possible algorithms or more favorable representations.

## 4. Red-team failure of naive composition

It is NOT enough to bound F mass per parent and the time moment across all children, then let every child recurse in mixed mode. At A=1.4, count exponent chi=1.05 and child physical length exponent d=.2, the ordinary time moment chi+A*d=1.33<A. Yet a proposed tape exponent r=.8 would receive chi+r*d=1.21>r if each such child consumes its allowed tape. Even one bit per child may consume exponent 1.05. This refutes that accounting implication for an unfolded occurrence-tape analysis, not a lower bound against sharing identical records or other representations. Nor does this exponent example establish an actual QBF2 controller. Pure child coverage is a necessary premise of THIS proof; alternatively one could impose a separate weighted tape moment on the genuinely record-using descendants, or supply an independently verified compact indexed proof generator. A syntactic tag alone cannot guarantee pure coverage, and the current result does not claim it can. Failed/invalid records never count as negative oracle replies.

Executed exact controls in Python: 32,081 integer partition checks (q=4..24, partitions of n<=q; parent size q^2, child lengths j, r=3/4, verify n+sum floor(j^(3/4))<=2q<=floor((q^2)^(3/4)), integer fourth roots). 495 exact rational grid controls of 2(A-epsilon)/(A+2)<1 when A+B<2. Numerical example and naive tape countercontrol verified by Fraction. Reproduction:
```python
from fractions import Fraction as Q
from itertools import product
A,B,h,eps=Q(7,5),Q(11,20),Q(13,20),Q(1,20)
D=Q(21,20)+A*Q(1,5)
F=Q(1,10)+A*Q(11,20)
S=Q(4,5)+(A+2)*Q(1,10)
assert max(D,F,S)<=A-eps
assert max(h,2*(A-eps)/(A+2),(A+B)/2)==Q(39,40)
assert Q(21,20)+A*Q(1,5)<A
assert Q(21,20)+Q(4,5)*Q(1,5)>Q(4,5)
def parts(n,lo=1):
    if n==0: yield (); return
    for j in range(lo,n+1):
        for p in parts(n-j,j): yield (j,)+p
def root4(x):
    lo,hi=0,x+1
    while hi-lo>1:
        mid=(hi+lo)//2
        if mid**4<=x: lo=mid
        else: hi=mid
    return lo
checks=0
for q in range(4,25):
    for n in range(q+1):
        for p in parts(n):
            assert n+sum(root4(j**3) for j in p)<=2*q<=root4(q**6)
            checks+=1
assert checks==32081
checks=0
for a,b,e in product(range(10,20),range(0,10),range(1,10)):
    a,b,e=Q(a,10),Q(b,10),Q(e,100)
    if a+b<2:
        assert 2*(a-e)/(a+2)<1
        checks+=1
assert checks==495
```
These checks are resource arithmetic, not executions of G or asymptotic PH solvers.

## 5. Independent LSC audit and sufficient lower-bound target

U1895's separating families Small test uses a power of the implicit code set, polynomially encoded linear hashes, and universal collision challenge with P^SAT membership/comparison. It is a single fixed Sigma3 language; |V|<=u implies Small(V,u), which implies |V|<=1.05u; adjacent binary search endpoints calibrate u<=|V|<=1.05u without assuming monotonicity or exact #SAT. A median satisfying both side tests at floor(.6u) exists and any admitted one has each strict side <=.63|V|. Duplicate semantic codes tied by code do not affect strict-side contraction after a genuine bit mismatch. The version descriptor (previous actual predictor, mismatch address, actual bit) is exact inductively, not a guessed source. For final-only minimum, unstratified medians contract relative to the SELECTION-EPOCH population, at most O(L) changes. At EOF the surviving cap-n predictor matches the complete actual input; search for minimum size and canonical code by fixed Sigma2 equivalence queries (pay prefix-extension tests). An empty version space detected by exact query remains empty, consume remaining bits at constant work and output NO. U1916's stronger online minimum uses extremal neighbors of global anchors and monotone size strata; not necessary for final-only. U2004 cofactor dictionaries are a valid restricted fast path but separated equality order gives exponential distinct cofactors; no universal admission inferred.

Word RAM w=Theta(n)>=n+1, aligned B_lane=2^floor(log2 n), standard Boolean word ops, shifts, addition, indexed words. Evaluate n-gate predictor on B_lane lanes in O(n) operations with paid input masks and O(n^2) gate-value bits, compare actual stream at one word step per bit up to a constant, recompute aligned block after changes (no replay). O(N/B_lane+L) blocks/epochs, O(N+poly(n)) ordinary local work, O(L^2) short fixed Sigma3 queries incl failed calls, raw query lengths poly(n). End output charged; finite tiny arities direct, polynomial scratch addresses fit the bounded words for large n. Worst update polynomial in n excluding oracle cost.

MARKED CONTRADICTION ASSUMPTION P=NP. Fix the actual deterministic polynomial-time algorithm for this one fixed tagged Sigma3 language before n varies. Charge every call, including acquisition, search, negative replies, and scratch, polynomial in n with arbitrary fixed exponent. Since only poly(n) calls occur in total, their cost is additive poly(n), not N times poly(n). Therefore one ordinary deterministic one-pass word RAM has T=O(N), S=poly(n) bits and worst update poly(n), on every complete table with exact final minimum circuit or NO. END MARKED ASSUMPTION.

Thus a lower bound excluding simultaneous O(N) total time and poly(log N) writable bits for exact cap-n DECISION-only lex streaming (for EVERY fixed polynomial-space exponent) suffices for P!=NP. MMW Thm1.3 already establishes a polynomial-update/poly-space search magnification; Thm4.1 linear-time function oracle uses frequent short merge calls, so ordinary elimination need not preserve total O(N). A fixed rate per-arriving-bit without buffering or pausing is a different model; not claimed here. One-tape and read-once branching-program results do not automatically give this word-RAM lower bound. State counting, cofactor divergence, and mandatory mistakes do not exclude the compact prefix replay algorithm.

## 6. Closure audit and next target

The mixed theorem extends the resource-exclusion side of U2174/U2177 to a combined arbitrary-order/lex interface, but no collapse-derived G has been constructed, not even on the pure compilation-image subdomain. The new weakest *for this composition* coverage target is a single actual ordinary all-input QBF2 controller admitting pure D/C/S routing on the exact physical D/C/S compiler images and mixed routing elsewhere, with W_A<=M^(A-epsilon+o(1)), A+B<2, F mass exponent h<1. For direct LSC, the decision-only lower bound just stated remains sufficient and open. Do not equate these two routes or assert either is logically the weakest possible separation theorem. The conditional LSC theorem uses ordinary circuits and word RAM; oracle-circuit generalizations need their own gate accounting and can relativize in suitable models. Neither the scoped exclusions nor seed-bank proof establishes a nonrelativizing separation; no natural-proofs constructivity/usefulness/largeness result or algebrization bypass. The actual same-model lower-bound technique must distinguish local PH-oracle augmented upper bounds (Chen et al). No ETH/SETH, cryptographic hardness, exact counting, or free oracle access assumed. No P versus NP resolution.
