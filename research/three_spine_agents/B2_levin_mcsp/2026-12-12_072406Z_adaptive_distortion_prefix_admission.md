# B2: Adaptive distortion-prefix admission (ADPA-1)
2026-12-12 07:24:06 UTC (iteration identifier). Scoped unconditional extension of U1674; conditional separation criterion only. P versus NP remains open. No priority claim for algorithmic rate distortion, enumerative coding, approximate counting or boosting.

## 1. Intake and fixed source
Read AGENTS.md, targeted current README, relevant entries and tail of unconditional.txt through U1687, relevant Williams transfer TeX (U0539–40), and all four requested Library manuscripts by exact title (484, 542, 484 and 492 lines, respectively, compact verification, indexed access, logstar lower bound and shortest circuit; inspected definitions and Levin/easy-witness sections). Read original U1658, U1672, U1674, U1603, newest peer U1687 and pnp U1150. Targeted review, not recertification of the entire index.
- U1674 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B2_levin_mcsp/2026-12-12_062548Z_rare_conditional_description_mixture.md
- U1672 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_062246Z_smooth_subset_entropy_patch.md
- U1658 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_053041Z_entropy_deficit_sparse_refutation.md
- U1603 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_023719Z_hardness_response_floor_and_weighted_patch.md
- U1687 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_071725Z_indexed_telescoping_parity_admission.md
- U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md
- U0539–40 https://github.com/j15marti/pvsnp/blob/main/latex/williams_resource_transfer_2026-12-09.tex

Keep g=log*_2 m, s=m^g, r=2 ceil(log2(s+2)), M=2^r=Theta(s^2), f_m the original shortest then lex-first circuit function with CC>s in the ordinary fan-in-two AND/OR/NOT model, free constants/projections and unrestricted fanout. Counting and one-bit threshold crossing give s<CC(f_m)<=s+2r+3. Its unary-s Sigma2 prefix construction costs poly(s), including expanded queries; the binary name alone does not confer subpower time. No source replacement.

## 2. Adaptive distortion-prefix theorem (unconditional)
Fix ONE deterministic decoder U, optionally with ONE fixed oracle B in PH. For physical descriptor theta, ordered D-tuple X, and a b-bit code p, it returns a center c_p in {0,1}^D and a radius t_p in [0,D]. Run within unary cap h including actual bit work, query formation, output, decoding and failed work. On malformed output or timeout return (0^D,D). A radius may vary with tuple and code. All common data, program delimiters and parameters are charged; b<=D. Let V(D,t)=sum_{j=0}^t binom(D,j). Choose K>=64, K<=M, D<=K/4, D(D-1)<=K/2, K0=ceil(K/2), integer u>=1. Assume EVERY K0-point subset has at least 1/u fraction of uniform ordered DISTINCT D-tuples with some p such that
  dist_H(c_p,f(X))<=t_p AND 64u * 2^b * V(D,t_p)<=2^D.       (AD)
No requirement that U outputs any correct full label word. U may be wrong on all other codes; radius and center choices must be made without true labels except explicitly charged descriptor data. This premise refers to actual f, not an independently guessed source. No uniform selection of a good code is assumed.

Then there exists one fixed PH language A and nonuniform A-oracle circuits with <K errors on the actual active cube and full charge poly(m+|theta|+r+D+h+u). Degree fixed by U,B, not by m or these caps. If B absent, replace A by ordinary circuits of charge poly(m+|theta|+r+D+h+u+2^b), EVEN when V(D,t) is exponential in D. This latter bound does not enumerate error masks.

Proof:
(a) For each X define a total finite-seed law q_X. Choose a uniform tag in [0,4u), a uniform b-bit p, and a uniform D-bit w. If tag !=0 output w; otherwise use the integer w modulo V(D,t_p) to unrank a mask of weight <=t_p in lexicographic order and XOR it with c_p. Every tag has the same 2^(b+D) seeds. Invalid binary tag encodings are excluded; all other seed values have defined outputs. Lex unranking uses Pascal binomial suffix counts of at most D+1 bits; computing V, remainder and mask is polynomial in D. No expanded Hamming ball, exact #P call or arbitrary truth-table gate. For every mask in the ball its conditional probability >=floor(2^D/V)/2^D>=1/(2V). Hence true-word likelihood R_X=2^D q_X(f(X)) is always >=1-1/(4u), and on AD-success it is >=2^D/(8u*2^b*V)>=8.
(b) Apply U1672's size-biased Bernoulli lift to the nonnegative success indicator (not to potentially negative log likelihood). For every K-smooth mu, the AD-success probability on iid D-tuples is >=1/(2u): the distinct event has probability >=3/4, the size-biased Bernoulli set has size >=K0 with conditional probability >=3/4, and averaging K0-subsets gives success >=1/u there. Thus E log2 R_X >=3/(2u)+log2(1-1/(4u))>=1/(2u), by ln(1-z)>=-2z and ln2>1/2. Use U1674's weighted likelihood argument directly: for true prefix conditionals p_i, the product equals q_X(f(X)), so E_{X,i} log2 p_i>=-1+1/(2uD), and Jensen gives mean success >=1/2+1/(8uD).
(c) With j=2uD, the actual U1658 Cartesian-power affine-hash counter applied to the finite seed sets extending the true prefix obtains a conditional prediction with loss <=1/(16j). Membership is in P^B, using the paid decoder, unranking and explicit seed. Inner existential hash hit is NP^(P^B); the prediction on a supplied context is fixed P^(NP^(P^B)) subset PH. Charge all explicit hash matrices, unary precision, seed bits, failed tests, query wires, and integer arithmetic as in U1658. Weak advantage >=1/(8j). The context contains authentic preceding labels, other coordinates, rank and coins, and is independent of fresh slot x. U1672's finite smooth minimax then yields an odd majority of O((r+1)j^2) contexts with <K errors; no K or M in charged circuit size. Context discovery, true labels and minimax selection are existential, not free uniform computation.
(d) New ordinary direct-count mode. Fix one code p and a requested output prefix v of length k. XOR v with the corresponding prefix of c_p to obtain the error-mask prefix. The mask ranks extending that prefix form a contiguous interval [a,a+l) in lex order. Compute a by walking the prefix, adding V(D-i,t_remaining) when a 1-branch skips the zero branch; l=V(D-k,t_remaining). If the prefix uses more than t_p ones, the interval is empty. Set Q=floor(2^D/V), R=2^D mod V. The EXACT number of w values whose output has prefix v is
    Q*l + max(0,min(a+l,R)-min(a,R)).
Proof: each rank has Q preimages, with one extra exactly on [0,R). Every integer has O(D) bits. Sum over all 2^b codes; uniform-tag contribution is (4u-1)*2^b*2^(D-k). Thus the numerator of the prefix probability is exactly computable in poly(D,h,|theta|,r,u,2^b) ordinary bit time if B absent; no enumeration of V, even when V=2^Theta(D). All codes, including failed ones, are counted. Conditional next-bit ratios of these integers can be sampled to additive error <=1/(64j) using a power-of-two threshold of O(log j) bits and cross multiplication. Hardwire coins and apply the same smooth minimax. Ordinary time-to-circuit conversion gives the stated fully charged polynomial bound. QED.

The exact weighted-likelihood condition in (b) can also be checked mathematically for weaker density premises, as in U1674. No claim that AD itself holds for f_m.

## 3. Marked contradiction and unconditional restricted exclusion
MARKED CONTRADICTION: assume P=NP. Fix U,B then the actual fixed A and its polynomial simulation exponent p before the length sequence. Take K=floor(s/4), assume on infinitely many original m that D+h+u+|theta|=s^o(1) and (AD) holds. All oracle gates and actual input widths are s^o(1); substitution gives ordinary size s^o(1). U1603 patch of e<K errors costs <=3e+O(r+2^ceil(r/3)) =3s/4+o(s), so CC(f_m)<s. Contradiction. END MARKED CONTRADICTION.
If B absent and additionally 2^b=s^o(1), part (d) and the same patch already contradict CC>s UNCONDITIONALLY. For every fixed ordinary decoder and common subpower parameter sequence with b=o(log s), some K0-subset therefore has AD-success density <1/u at all sufficiently large eligible lengths, even when admissible distortion volume is superpolynomial. This differs from enumerating the combined exact code of length b+ceil(log V), which may be too long. It is a representation-specific exclusion, not an unrestricted SAT lower bound.

Example budget: D=128,t=16,u=1, V=108536889338284019433. Largest integer b with 64*2^b*V<=2^128 is 55. Thus a 55-bit center code and up to 16 wrong labels suffice at the stated density; this is numerical slack, not demonstrated canonical compression.

## 4. Source-specific failed attempts and red-team
- A cheap constant or short subcircuit projection can have high accuracy under uniform samples without meeting AD on every large subset. Explicit control: for large s there are binom(M,3s)=2^(3s log2 s-O(s)) weight-3s tables, more than the at most 2^(2s log2 s+O(s)) ordinary <=s-gate circuits (r=O(log s)). Some hard table therefore has weight 3s, and first crossing while adding its ones gives a near-threshold hard table of weight <=3s. This is not necessarily f_m. Its constant-zero predictor is correct on all of a uniform D-tuple with probability >=1-3sD/M, near 1 when D=o(s). It fails on a sufficiently large subset of ones (weight >s/3-o(s) by U1603). Thus uniform average accuracy, even combined with the same gate-count shell, is insufficient.
- Tried deriving distortion centers from the canonical circuit by freezing a cut and recording its residual gate values. Short labels or small output cut do not bound the actual cost of producing cut values across X; explicit evaluation still reads the s-gate source. U1687's full exposed singleton prefix likewise already computes the hard function. No genuine compact source acquisition obtained. In a hypothetical successful construction the center may be query-dependent and imperfect; the radius must be accounted for. Radius D always covers truth but cannot pass the volume condition. A radius with no paid selection cannot be guessed for free (here decoder explicitly emits it).
- Strict interface relaxation for a fixed easy decoder: target all ones and a decoder always returning center with last bit zero and radius 1. It never emits the exact target, but AD succeeds with b=0 for sufficiently large D. An exact rank-augmented decoder could repair it, but naive enumeration of combined rank codes can be expensive. The new prefix count avoids that cost.
- No local truth-label authentication by a short digest. The theorem needs actual correct containment in a ball, not a verifier accepting a ball declaration. No independent witness mixing or counted proof multiplicity.
- Literature: Vereshchagin–Vitanyi, 2010, https://homepages.cwi.nl/~paulv/papers/rate.pdf (primary first page visually checked), develops individual-string rate distortion; the present result is a scoped charged composition with U1674, not a new general rate-distortion theorem. Kabanets–Kolokolova March 13 2026 https://eccc.weizmann.ac.il/report/2025/089/revision/1/download/ (abstract visually checked) requires E circuit hardness and GapMcKtP for deterministic conditional chain rule; even an applicable chain rule with full expanded time does not create subpower decoder h. Murray–Williams https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf (primary first page visually checked) needs a class-wide fixed exponent; qualitative collapse does not provide one. Allender et al. https://pages.cs.wisc.edu/~dieter/Research/r-kt.html distinguishes Levin Kt and KT; short name plus log expanded runtime does not bound actual h. Li's uniform S2E result https://eccc.weizmann.ac.il/report/2023/156/ (primary abstract) and U1150 use different source selection and polynomial expanded table cost; no fixed-level compact reduction of the original bit established. Explicit MCSP requires actual label string; checking centers does not prove AD for true labels. No ETH/SETH, crypto assumptions, free query access, changing PH level or free truth tables.
- Relativization audit: sampler, hash counting, minimax and patch arguments can relativize with corresponding oracle model; no demonstrated nonrelativizing semantic acquisition. No large constructive useful natural property for ordinary hard functions is produced, and no algebrization bypass is shown. Same-run deterministic bit evaluation (after any justified ordinary oracle substitution) has time polynomial in actual charged circuit description and original input, space O(T+input), CM O((T+1)(T+input+1)); no independent minima or Williams crossing. Before substitution this is an oracle-circuit result, not an ordinary runtime bound.

## 5. Exact tests
Executed exhaustive Python D=1..9, t=0..D, all prefixes; built lex masks, explicitly counted every modulo seed and compared interval formula. 18,378 exact prefix counts, 5,119 individual point-mass inequalities, zero discrepancies. Code:
```python
from math import comb
from collections import Counter
from fractions import Fraction
def V(n,t):
    return sum(comb(n,j) for j in range(min(n,t)+1)) if t>=0 else 0
def interval(D,t,p,k):
    a=0; rem=t
    for i in range(k):
        bit=(p>>(k-1-i))&1
        if bit:
            a+=V(D-i-1,rem); rem-=1
        if rem<0: return 0,0
    return a,a+V(D-k,rem)
checks=gain=0
for D in range(1,10):
    for t in range(D+1):
        masks=[x for x in range(1<<D) if x.bit_count()<=t]
        B=len(masks); q,r=divmod(1<<D,B)
        counts=Counter(masks[w%B] for w in range(1<<D))
        for k in range(D+1):
            for p in range(1<<k):
                lo,hi=interval(D,t,p,k)
                got=q*(hi-lo)+max(0,min(hi,r)-min(lo,r))
                want=sum(c for z,c in counts.items() if z>>(D-k)==p)
                assert got==want
                checks+=1
        for c in counts.values():
            assert Fraction(c,1<<D)>=Fraction(1,2*B)
            gain+=1
print(checks,gain)
```
Finite tests validate rank/count arithmetic only; no benchmark or canonical density established.

## 6. Next smallest target
For the actual f_m, one fixed clocked PH decoder of centers and radii, with D,h,u subpower, whose valid rate-distortion ball covers the true labels on >=1/u of ordered distinct batches in each K0 subset. Try U1673 authenticated parity on a subset of the positions, and test whether a short common decoder predicts enough additional positions to exceed Hamming-volume cost. One genuine relation alone can use U1674's simpler parity weak context instead; do not claim a numerical gain where that route dominates. Ordinary short-code decoders with b=o(log s) are now provably excluded under AD, so focus on larger subpower b or genuine fixed PH verification. No separation or universal compact coverage proved.