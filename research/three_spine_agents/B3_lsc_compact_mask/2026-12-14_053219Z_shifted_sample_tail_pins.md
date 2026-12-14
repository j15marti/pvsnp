# B3: Universal translated PIAC sample lists for the actual frozen-tail pin compiler
UTC run identifier 2026-12-14 05:32:19. P versus NP OPEN. Exact scoped quantified compilation and counterexample, not a new general algorithm or priority claim.

## 1. Intake and scope

Read current AGENTS.md, targeted README, coordination directive, current unconditional.txt relevant entries/corrections and tail through U2401, original U2184/U2260/U2268/U2271, relevant portions of U2275/U2276/U2373/U2391/U2398/U2401, pnp README and U1063. Read the supplied PIAC model through its sampling/cover argument; used the operative user-supplied remainder. This is targeted review, not recertification of all archived results. Remain on the literal U2373 H_C (a single fixed ordinary checker and high matrix on unchanged Q1). U2398 provides a fixed monotone graph variant, but its reverse coverage is not proved; do not switch H in the low proof. U2401 provides exact adversarial residual coefficient congruence, not an acquired source protocol.

Sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2373 https://github.com/j15marti/pvsnp/blob/e040e632393813df44f19936f956ba1d591d5baf/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_033348Z_certified_graph_selection_common_progression.md
- U2391 https://github.com/j15marti/pvsnp/blob/769bc91e60dcfd0b3a13bb0aad8f85075edcb2be/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-14_044510Z_late_sumcheck_quadrature_audit.md
- U2398 https://github.com/j15marti/pvsnp/blob/66eab6be77f0a29f930f86ef4b81f2f1c169dbb7/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_051232Z_fixed_universal_dual_rail_graph.md
- U2401 https://github.com/j15marti/pvsnp/blob/3fbc2cbdd242c246f658b326a0e39a707d83a9f6/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-14_052510Z_cacc_piac_coefficient_congruence.md
- PIAC model https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged construction only; obsolete general product boundary not reused).

Literature: Babai–Moran, Arthur–Merlin Games, JCSS 36 (1988), 254–276, DOI 10.1016/0022-0000(88)90028-1, https://crypto.cs.mcgill.ca/~crepeau/COMP647/2007/TOPIC01/AMgames-Babai-Moran.pdf (p257 visually checked: constant-round collapse); Hoeffding 1963 DOI 10.1080/01621459.1963.10500830, https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf (p14 visually checked; bounded independent-sample concentration); Lautemann, BPP and the polynomial hierarchy (1983), DOI 10.1016/0020-0190(83)90044-3 (bibliographic record checked). Credit classical translation/cover derandomization and constant-round AM containment. Here give a direct resource-explicit finite argument; no use of qualitative collapse of AM rounds to silently erase the compilation exponent.

## 2. Universal translated-list theorem (unconditional finite identity with a gap)

Fix a finite, physically padded public-coin game G for an exact Boolean predicate x, with messages w0,z1,w1,...,zt,wt and independent uniform z_i in F2^{R_i}. All legal domains padded cubes, and any malformed behavior enforced by its exact terminal verifier. Let V(x) be the true original optimum over causal strategies. Suppose YES V>=2/3 and NO V<=1/3. For each pre-challenge history h (including every dishonest prefix and all earlier actual seed words) let Q_i(h,z) be the ORIGINAL optimized continuation after z, not a sampled surrogate. For the FIXED context x define the translated class
  C_i^+ = { z -> Q_i(h,z+s) : every legal h, s in F2^{R_i} }.
For eta_i>0 with sum eta_i<=1/12, suppose C_i^+ has an eta_i/4 sup-norm cover with K_i^+ centers. Fixed uniform upper bounds on these covering numbers suffice; a net need not be generated. Take integer list lengths B_i>=2 with B_i >= (2/eta_i^2) ln(4t K_i^+), rounding up. Then exactly on promised YES/NO inputs:
  x YES iff for EVERY tuple of raw lists L_i of B_i full seed words,
       there EXISTS one vector of offsets s_i and ONE causal strategy on the translated sampled tree
       whose acceptance fraction is at least 1/2.
All offsets shared across the entire respective round, not separately chosen per node or leaf. The lists are universally quantified, not guessed advice.

Proof of YES (arbitrary lists). Fix an optimal honest causal original strategy. For independent uniformly chosen offsets s_i, at any fixed index path j_1,...,j_t the actual challenges L_i[j_i]+s_i are independent uniform. Play the original strategy on those actual challenge histories; ignore the unused sampled lists. The expected acceptance fraction, over offsets, equals V(x) by linearity, even with repeated seed values or cross-leaf correlations. Some one offset vector therefore reaches >=V(x). This supplies the required strategy for every raw list tuple.

Proof of NO. For each i select B_i independent uniform raw seeds. Clamp net centers to [0,1]. Hoeffding and a union bound give positive probability all net centers have empirical mean within eta_i/2 of their original mean (failure <=1/(2t)). For every translated actual row, transfer the estimate by at most twice eta_i/4. Thus there exist raw lists that simultaneously approximate ALL original rows for ALL offsets, including malicious prefixes. For any fixed offset vector, backwards max/average induction compares the sampled and original game values within sum eta_i; the sup-norm difference after a later prover maximum or a probability average cannot increase. At each challenge the bound applies to every actual reached history. These raw lists therefore defeat EVERY offset vector and EVERY causal strategy on NO: value <=1/3+1/12<1/2. Since the outer quantifier is universal, no deterministic procedure finding these lists is required. QED.

Perfect-completeness specialization: if YES V=1, every list already admits a perfect strategy and offsets are unnecessary. Use unshifted cover K_i instead; this avoids translation entropy. For general bounded-error completeness it is invalid simply to universally quantify ordinary PIAC lists without offsets (e.g. one round accepting exactly three of four seeds).

For shifted cover a generic upper bound is K_i^+ <= 2^{R_i} K_i, from translated centers of an unshifted net. A sharper structural bound is possible by U2401: in its exact GF(2) terminal polynomial representation replace z_i by raw z_i+s_i and treat s_i as an additional prefix word. The full joint residual coefficient rank d_i^+ then bounds K_i^+ <=2^{d_i^+} by exact suffix congruence under all later maxima/averages. This includes every dishonest prefix; ordinary rank of an honest transcript or arithmetic circuit is not enough. No automatic small d_i^+ asserted.

## 3. Ordinary compilation and quantifier ledger

Let N be the complete physical explicit leaf circuit plus all transcript/source description, parsing and access data needed to evaluate it, as in PIAC. The deterministic generator must actually produce this explicit circuit (or a smaller authenticated equivalent with separately proved source semantics); charge its complete worst-case work G including failures. Every R_i and prover port length is charged in N. Put L=product_i B_i and D=sum_i B_i R_i. The universal raw lists occupy D bits plus framing. Given them, build one ordinary Circuit-SAT query J: existentially assign the t shared offset words and the response variables at each appropriate observable raw challenge-prefix node. Merge identical observable raw prefixes (their translated prefixes are identical for every offset). w0 shared across all leaves. Duplicate leaves retain their exact multiplicity. Fixed raw list words are constants; actual shifted challenge bits use ordinary XOR gates. Copy the full leaf verifier on every leaf and compare the exact acceptance count to ceil(L/2). Sorting, routing, equality of prefix keys, explicit gate/wire indices, counters, threshold arithmetic, all witness ports and buffers are charged. For ordinary bounded-word random-access circuit construction these operations take soft-O(NL+D+G) time, space at most that time in bits up to log factors; J has soft-O(NL+D) physical bits. More expensive actual generators/simulations must be charged at their proven bound, not granted this bound automatically. Since N includes total seed widths, D<=NL. No exponentially long query through a pointer.

Now the theorem reads YES iff forall lists SAT(J). This is an exact deterministic universal admission with a fixed ordinary SAT decider substituted for the existential strategy search. It is NOT the nonuniform circuit result of PIAC: no list is hardwired as unverified advice, and the universal choices are paid. For fixed number of rounds, N<=M^(v+o(1)), G<=M^(g0+o(1)), log K_i^+<=M^(h_i+o(1)), fixed positive gap and constant eta_i, physical sampled query exponent lambda=v+sum_i h_i (or the corresponding actual B_i exponent). For varying round count keep exact product and all precision factors. Use a fixed ordinary Circuit-SAT evaluator with actual time exponent p. One branch costs at most soft-O(G+NL+D+J^p) and hence exponent max(g0,p*lambda). This does not presume a polynomial exponent independent of the input source. An explicit Tseitin circuit-to-CNF conversion is also possible with linear gate count and logarithmic labels.

## 4. Literal same-H U2271/U2373 transfer

Fix the actual U2373 H_C, including exact C, graph accessor, B(j,b,w), output receipt, root/choice caps and R_C. Do NOT change its high game. Its proof gives f=kappa=alpha=r_H and A*r_H<delta. In particular the universal supported signed gate and its receipt demand one genuine constant-arity forcing pattern, with actual independent parent receipt predicates B(j_parent,b_parent,w')=1. Keep all mandatory high validations and exact input-gate checks. Each forcing pattern is a constant row of U2260; each actual parent slot a conjunct. Construct an exact ordinary CNF of each actual parent receipt circuit (or use U2271's exact actual frozen tableau for R_C). Let c be one common batch pin program chosen before u. Generate the actual selected residual, authenticate literal IDs, occurrence agreement, no cross-block opposite unsafe directions exactly as in U2271. Replace ONLY its local SAT test by the universal translated-list theorem for a fixed source-authenticated protocol for SAT of this precise residual, with exact gap on EVERY admitted physical residual, including malicious c. If the protocol generator is permitted to fail/decline, reject on failure. Bounds must be uniform on admitted NO cases as well; claiming good covers only on honest YES contexts is insufficient. A supplied protocol without independently proved source correctness is not valid.

For fixed m,v,c,u and selected block, a YES residual passes EVERY list; an UNSAT residual has one universally selectable list tuple defeating all offset/strategy witnesses. Thus the substituted tests are exactly the old SAT tests at the level of universal acceptance. U2271's proof still glues the exact residuals, and U2260's independent dual table selects one failing test for each bad constant forcing row. No additional existential choice AFTER u occurs outside the ordinary SAT solver. Branch pseudocode:
  validate native root and actual challenge, code identity and all clocks;
  guess c in low initial block (already fixed before universal input);
  universally select u and independently a test per forcing row;
  for each constantly many actual rows:
      run direct native/occurrence/directional test if selected;
      otherwise construct actual selected residual, its fixed protocol and J from that row's selected lists;
      evaluate J by the fixed ordinary exact Circuit-SAT algorithm;
  accept iff some row's selected test succeeds; mandatory failures never pass.
For a direct full-receipt protocol without pins use the same construction with one block per parent and no pin-coverage premise.

Include complete batch pin work g, common physical size exponent r_c, setup g0, actual high f and alpha, local directional-test tapes, raw generation and all local sampled query lengths. With a constant number of forcing rows, sufficient
  q=max(f,alpha,r_c,g,g0,max_j p*lambda_j).
Here g includes actual block size, full ID sorting/authentication and complete failed generation; lambda_j includes all list/tape lengths and full J. The low exponent is e=max(delta,A*q). When q<1, U2260's original selector gives D'<=H_C<=1-D', genuine FALSE Q1 on the actual fixed (L,complement H_C) progression and every winning root misses this low coverage unless H_C itself misses. Complete H_C plus covered root on every required FALSE would contradict it. This exact transfer uses only uniform fixed code and actual source semantics. No nonuniform PIAC circuit implication is treated as a uniform verifier.

Limit: if N includes the whole explicit selected residual of length M^d (or full encoded B of size M^r_H), lambda>=d (or r_H), so this generic compilation does NOT improve the direct p*d (or p*r_H) ledger. It solves the nonuniform-list authentication issue, not the semantic contraction or actual high acquisition. No cheap source-aware small verifier has been acquired.

## 5. Explicit adversarial translation floor (unconditional)

Let t0>=2 and ell=ceil(log2(3 t0)), let R=t0*ell, and partition one raw random word into t0 disjoint ell-bit blocks. A deterministic verifier accepts iff at least one block is all zero. Its original optimum a=1-(1-2^-ell)^t0<=t0*2^-ell<=1/3. There is no prover before or after the challenge. Its unshifted optimized class consists of ONE function. Yet for EVERY raw list of B<=t0 seeds, assign offset block j equal to seed j's block j. Then every shifted seed has a zero block and the sampled optimum after allowing offsets is 1. Hence no choice of B<=t0 lists can certify this NO by the translated-list test. The necessary B is Omega(R/log R) in this explicit family. The verifier itself has O(R) gates. Every translation yields a distinct Boolean row: for a nonzero offset difference choose a changed block with initial zero and choose every other block neither zero nor that block's offset difference (ell>=2); after translation all blocks nonzero. Thus for epsilon<1/2 the exact covering number is 2^R, not 1. This refutes free reuse of the unshifted cover in the bounded-error translated construction. The perfect-completeness no-offset specialization can escape this particular floor.

Actual frozen-tail countertest: use the literal U2391 certified constant-zero AND graph on the genuine TRUE U2184 selector slice (a fixed sound U2373-format C allowing that graph; not a claim about all C). Its malicious output-only B makes both claimed positive parent predicates UNSAT. For any actual parent F, a uniform exact bounded-error protocol with one random round lets prover supply w', accepts A(z) OR (F(w') AND independent two-bit guard not 00). On SAT optimum >=3/4, on UNSAT optimum a<=1/3. Include full actual F(w') evaluation in N. On this actual malicious root, the wrong inference using raw unshifted cover=1 and B<=t0 after translating would make both UNSAT parent slots pass every list. This is a false admission of the modified low test, not of U2373. The exact theorem uses the translated entropy or a separately justified sound schedule. No generic lower bound for protocols, SAT or common pins follows.

## 6. Marked contradiction and next target

Assume P=NP. Fix the actual ordinary Circuit-SAT and other finite explicit-PH evaluators and their finite exponents before fractional scales. The direct honest protocol on each explicit parent residual can be chosen deterministic existential SAT (no randomness); this gives lambda equal to its ordinary explicit verifier size and simply reproduces p*d. Qualitative collapse gives no smaller actual source-authenticated protocol with subcritical lambda, no common cheap batch pin program, and no complete strict H_C. In particular nonuniform PIAC lists alone do not prove all-u common c soundness; this run repaired that one transfer issue without supplying the missing numerical crossing. END marked contradiction.

Next smallest target: on one actual winning H_C root per required FALSE source, prove a fixed protocol for its authentic selected pinned parent residuals with uniform adversarial translated-cover bounds and physical N*product B_i < M^(1/p-epsilon) for fixed epsilon>0, or find a cheaper exact deterministic pin mode. This is useful only if it reduces the explicit residual or avoids the p factor; simply wrapping a large explicit formula in a game cannot do so. First milestone remains complete high acquisition. No claim of progress deriving H_C from collapse.

Barrier audit: concentration, XOR shifts, finite tree expansion and directional gluing are elementary and relativize as combinatorial claims; explicit ordinary Circuit-SAT evaluation is charged, and no transfer to a symmetric oracle model with free oracle circuitry is asserted. U2383 warns against generic exponent erasure even with algebraic extensions. No established bypass of relativization, natural proofs or algebrization, no deterministic FLMV/Williams tradeoff inferred from this alternating diagnostic, no ETH/SETH, exact counting or cryptographic assumptions.

## 7. Executed finite audit (reproducible Python)

```python
from itertools import product
import random
rng=random.Random(2271)
def val(tab,L1,L2,s1=0,s2=0):
    return max(sum(max(sum(max(tab[a,z1^s1,b,z2^s2,c] for c in range(2))
        for z2 in L2) for b in range(2)) for z1 in L1)
        for a in range(2))/(len(L1)*len(L2))
ls=[t for k in (1,2) for t in product(range(2),repeat=k)]
checks=bad=unshifted=0
for _ in range(512):
    tab={h:rng.randrange(2) for h in product(range(2),repeat=5)}
    orig=val(tab,(0,1),(0,1))
    for L1,L2 in product(ls,repeat=2):
        q=max(val(tab,L1,L2,s1,s2) for s1,s2 in product(range(2),repeat=2))
        checks+=1;bad+=q<orig;unshifted+=val(tab,L1,L2)<orig
    assert min(max(val(tab,L1,L2,s1,s2) for s1,s2 in
        product(range(2),repeat=2)) for L1,L2 in
        product(list(product(range(2),repeat=2)),repeat=2))==orig
K,l=2,3; G=range(1<<(K*l)); mask=(1<<l)-1
def A(z): return any((z>>(i*l))&mask==0 for i in range(K))
assert sum(map(A,G))==15
pairs=0
for xs in product(G,repeat=K):
    s=sum(((x>>(i*l))&mask)<<(i*l) for i,x in enumerate(xs))
    assert all(A(x^s) for x in xs);pairs+=1
rows={tuple(A(x^s) for x in G) for s in G}
print(checks,bad,unshifted,pairs,len(rows))
```

Executed output: 512 randomly generated two-round Boolean games, 18,432 arbitrary list cases, zero shifted completeness failures, 200 unshifted cases below original optimum, all 512 uniform-length min-max equalities, all 4,096 raw two-seed pairs in the block-zero control shift into acceptance; 15/64 accepting original seeds, 64 distinct translated rows. Dyadic ratios are exactly representable in the test. Finite audit validates identities, not asymptotic acquisition. No benchmark of actual H_C was performed.


## 8. Peer comparison U2402 and direct high-budget consequence

After initial report creation, the registry advanced to U2402; read its original https://github.com/j15marti/pvsnp/blob/70dc780afb5add988594617498fff2584f7aa405/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_053109Z_piac_uniform_sampled_game_high.md and the U2304/U2305 registry entries. U2402 shifts the entire concatenated sample tape by a small subspace and obtains two orientations with (f,kappa,alpha)=(nu,rho,rho) or (nu+rho,0,rho). Credit that independent earlier result. This report instead uses roundwise COMMON translations, uniform approximation of all translated continuation rows, and the expectation-of-honest-strategy argument for arbitrary adversarial lists. Its explicit counterexample shows the extra translation entropy may be large, so there is no general domination or automatic reduction of U2402's budget.

The Section 2 theorem also gives a direct conditional high construction, distinct from the same-H low substitution of Section 4. IF one fixed ordinary source-correct public-coin gap protocol for NO on actual unchanged Q1(m) is acquired with uniform shifted-cover bounds, fix its explicit generator and raw list counts as above. Actual H_shift has dummy first tape, u=all raw lists (D bits), and z=all common round offsets plus the complete causal sampled strategy. Its deterministic R_H_shift checks actual fixed source, full syntax/clock, all translated leaves using one shared causal strategy and exact >=1/2 threshold. There are no actual random choices. On every genuine TRUE the NO proof of Section 2 gives one u defeating all z; on every gap-covered genuine FALSE the YES proof gives a z for every u. With lambda as in Section 3, generator exponent g0, D+1<=M^(rho+o(1)), obtain
   f=max(g0,lambda), kappa=0, alpha=rho<=lambda,
   q=max(g0,p*lambda)
for exact same-H low via Section 3's explicit SAT(J) on the already universally chosen u. Include actual source generation in g0. If needed a fixed strict slack absorbs polylog costs. This avoids U2402's extra factor M^rho in its small-first-tape orientation ONLY when the translated-cover sampling exponent stays suitably small; U2402 can be cheaper if translation ranks grow, and its original unshifted density proof applies without this added premise. For perfect completeness the no-offset variant uses original unshifted covers and also has dummy first tape. The high and low pair is fixed once the protocol and caps are fixed, before m; U2260's selected progression and q<1 imply the same exclusion when Af<beta. No high-complete protocol on Q1, small shifted-cover schedule or low crossing has been derived from P=NP. This is an explicitly scoped resource alternative and not the promised high acquisition.
