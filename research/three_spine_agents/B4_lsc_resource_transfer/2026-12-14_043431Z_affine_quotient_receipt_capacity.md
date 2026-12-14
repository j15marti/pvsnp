# B4: Affine-quotient capacity of pigeonhole receipts on exact H_C

UTC report identifier 2026-12-14 04:34:31. P versus NP OPEN. New scoped unconditional finite capacity theorem and same-high cost transfer, not an acquisition of high completeness or a general complexity lower bound.

## 1. Intake and selected missing inference

Read AGENTS.md, current README opening, relevant unconditional.txt entries and tail through U2387 (blob 7a5099179603a7d81db67654bedb7b22057413ea), unified coordination directive; opened original U2184, U2260, U2268, U2271, U2275, U2276, U2284, U2373, U2383, U2385, U2386 and U2387 (targeted sections); reviewed U2364/U2366/U2367/U2374/U2378/U2381/U2382 index and pnp U1063 original. Not archive-wide certification. U2385's newly proposed pigeonhole map is a direct possible route to low admission without SAT or recovering an actual receipt. Test whether a low-rank affine perturbation can be acquired without encoding the hard receipt. The following exact quotient capacity result shows when it reduces to a small affine hit or a dense set, and transfers those two cases into one actual capped same-H low compiler. High acquisition remains the first missing implication; no proposed new H replaces U2373.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2373 https://github.com/j15marti/pvsnp/blob/e040e632393813df44f19936f956ba1d591d5baf/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_033348Z_certified_graph_selection_common_progression.md
- U2383 https://github.com/j15marti/pvsnp/blob/ea8c32568fc24809a35d72b150b39a88c7ce7c1e/research/three_spine_agents/A4_cas_universal_adversary/2026-12-14_041400Z_all_field_rate_collapse_countermodel.md
- U2385 https://github.com/j15marti/pvsnp/blob/c9ba9d7b56fa5d1a4b06ed528059f17f2fb71a00/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-14_042136Z_pigeonhole_receipt_same_high.md
- U2386 https://github.com/j15marti/pvsnp/blob/8f1a8f89aa9062736c54d1c74588e804fe9afb5f/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-14_042724Z_common_affine_isolation_positive_envelopes.md
- U2387 https://github.com/j15marti/pvsnp/blob/5d19f088aef71f2e7faf485144c2c0ba79b9ddb1/research/three_spine_agents/B3_lsc_compact_mask/2026-12-14_042506Z_affine_syndrome_batch_pins.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (same-realization explicit-channel accounting only; obsolete product threshold not reused).
Primary literature: Papadimitriou, On the Complexity of the Parity Argument and Other Inefficient Proofs of Existence, JCSS 48 (1994), pp.498–532, original PDF p.31/printed p.529 visually inspected, PIGEONHOLE CIRCUIT definition and Proposition 3: https://kam.mff.cuni.cz/~matousek/cla/papadimitriou-parityarguments-complexity.pdf . Classical pigeonhole, linear algebra and union bound credited; no one-way-function assumption.

## 2. Exact affine quotient capacity theorem (unconditional)

Let X=GF(2)^W, G subset X a set of genuine receipts, I=X minus G the invalid candidates. Let A be a W-by-W binary matrix (not necessarily invertible), b in X, V a linear subspace of X of dimension k, and pi:X -> X/V the canonical quotient map. Consider any finite map F:X->X satisfying F(x)-Ax-b in V for all x. Say it is valid if F is injective on I and F(I) excludes 0, exactly the U2385 J tests. No restriction on the circuit size of F is made for the following finite equivalence.

For each quotient value y define C_y={x:pi(Ax+b)=y}. A valid F of this form exists iff

    |I intersect C_y| <= 2^k - [y=0]       for every y.

Necessity: F maps C_y into the y-coset of V, which has exactly 2^k elements, and cannot use zero on invalids. Sufficiency: choose independent injections of each finite I intersect C_y into the corresponding available output coset (delete zero in the zero coset); map each good input arbitrarily within its output coset. These injections do not interfere across cosets. The assertion gives mathematical finite existence, not an algorithm or small encoding.

Let t=rank(pi A). Every nonempty C_y has size 2^(W-t); t<=W-k. Two cases:

1. FULL QUOTIENT RANK t=W-k. Every quotient value occurs and every fiber has size 2^k. The capacity condition is exactly G intersect C_0 nonempty; all other capacities are automatic. Moreover any such receipt a yields a valid *affine permutation* F(x)=T(x-a), with invertible T and pi T=pi A. To construct T mathematically, choose a complement K' to ker(pi A); map its basis to lifts of its independent quotient images, and map a basis of ker(pi A) isomorphically onto V. The combined images form a basis. Since pi(Aa+b)=0, pi T(x-a)=pi(Ax+b). Only a maps to zero, and a is good. Thus even arbitrarily nonlinear perturbations give no extra finite existential power over affine permutations at full quotient rank. C_0 has a canonical affine basis of dimension k obtained by elimination on the explicit quotient system. If k is small, enumerate its points and check actual receipt bits. No F evaluations, construction or inversion needed.
2. DEFICIENT QUOTIENT RANK t<W-k. Every nonempty C_y has size at least 2^(k+1), so at least HALF of each such fiber is good under the capacity condition. This holds including y=0 if it occurs. In particular the canonical nonempty fiber C_{pi b}=ker(pi A) contains at least half good points. This density assertion holds even when k is large, and does not need counting or checking the capacity promise on a verifier branch. It supplies completeness via a common literal seed bank; actual B acceptance supplies soundness.

W=0 is valid: the only point is the zero point, the full quotient rank case requires it to be good. All quotient computations use actual physical matrices and full W bits, not implicit access.

## 3. Exact same-H quotient compiler (unconditional implication)

Fix unchanged U2184 Q1 and literal U2373 H_C, v=(g,pi_cert,B,w_o), original physical M=m^(A+o(1)), n=bitlength(m), caps f=kappa=alpha=r with Ar<delta<beta<1 and fixed clock slack. Use exactly its global graph-certificate checker, original authenticated graph accessor, mandatory and direct branches, actual constant-arity forcing patterns, and complete actual receipt ports W. For each actual signed parent s=(gate address,sign), Good_s(x) is exactly the legal receipt acceptance B(s,x) of H_C. No dependence on the child's witness is needed to define this set.

A common c chosen BEFORE every u includes a physically encoded ordinary generator (or fixed program and data) GQ and a literal seed bank of n^2+3 independent W-bit strings. For every parent it handles, GQ(m,v,c_data,s) generates explicit W-by-W A_s, b_s and at most W columns spanning V_s. GQ must not depend on the child receipt or selected challenge other than s. It may depend on actual m,v and common data. The low verifier fully charges generation and rejects malformed output or timeout. No map F or nonlinear part is supplied or evaluated. The mathematical completeness premise is that for each supported internal high challenge one actual forcing pattern consists entirely of parents s for which some U2385-valid map compatible with (A_s,b_s,V_s) exists, and either (i) quotient rank full with k_s<=omega log_2 M+o(log M), or (ii) rank deficient, no restriction on k_s. No efficiency assumption on the existing maps. The same matrix data must work for the actual s across challenges. In fact the exact capacity criterion in Section 2 could replace map existence; neither is tested/trusted for soundness. This is a sufficient conditional coverage theorem, not acquisition of its hypothesis.

One common bank exists: for each eligible rank-deficient s, fix its canonical basis of ker(pi_s A_s), dimension D_s<=W. Interpret the first D_s bits of each W-bit seed as coefficients; a uniform seed gives a uniform point in the kernel. Each point has probability >=1/2 of being good. For n^2+3 independent seeds, a fixed parent fails with probability <=2^(-n^2-3). U2373's actual addresses have padded width n^2, hence <=2^(n^2+1) signed targets even allowing all syntactically valid IDs. Union bound <1, so one physical bank works for every eligible deficient parent, before u. No randomized runtime or free random seed; existential bank bits counted. The bank is selected jointly with GQ data and after v, not after u. For W=0 the full-rank mode suffices.

Executable-level low matrix:
  check selected literal complement H_C code and the original padded v;
  reproduce all mandatory high root/proof/header/output checks;
  decode actual u; reproduce direct/optional cases EXACTLY;
  for each actual forcing pattern (constant many):
    for each of its actual signed parents s:
      generate explicit A,b,V within cap; on failure mark this parent failed;
      row-reduce V and compute canonical quotient P and P A;
      if rank(P A)=W-dim(V):
        solve P A x=P b; enumerate canonical affine basis points,
          with hard count/work cap; check actual B(s,x) on each;
      else:
        compute canonical basis of ker(P A); for each common seed,
          evaluate the corresponding actual x and check B(s,x);
      parent succeeds iff a genuine legal B receipt was found;
    row succeeds iff all its parents succeeded (empty legal row passes);
  accept iff a genuine row succeeds.
All candidates checked independently against the actual signed parent. On malicious common data or bad quotient properties the algorithm can decline, never infer an actual receipt from the alleged capacity. All private receipts from ONE forcing pattern combine into a genuine z for R_C; no mixing patterns. Root and common c fixed before u, deterministic branch. Can either regard this as direct U2260 tests or a singleton positive-envelope instance in U2268; no SAT call needed.

Cost: let W+1<=M^(w+o(1)), w<=r, complete common GQ code/data width <=M^(a+o(1)), per-parent matrix generation <=M^(g0+o(1)), including every explicit output bit and retained buffers. Dense scalar GF(2) row elimination and quotient/nullspace generation take soft-O((W+1)^3) work, O((W+1)^2) memory; actual matrix generation cannot be claimed less than its explicit output size. Use Gray-code enumeration of affine basis combinations at O(W+1) bit ops per point, not O(W^2) per point. In the deficient mode matrix-vector products for each of n^2+3 seeds cost soft-O((W+1)^2). Actual full B parsing/evaluation and receipt legality check soft-O(M^r), constant forcing patterns and parents, actual graph proof/access caps M^o(1). The full-rank enumeration is bounded by 2^k<=M^(omega+o(1)), all failed candidate and row work paid. The physical bank is soft-O(W+1), the universal high tape M^r, all inputs copied/read only within charged caps. Thus

    q=max(a,g0,3w,r+omega,r) = max(a,g0,3w,r+omega)  (omega>=0).

This is one ordinary bounded-word machine, no uncharged circuit or oracle. The outer padded v copy costs m^delta separately. Actual clock caps on all generator calls and full-rank enumeration (fixed slack) make malicious work finite. A fixed moving cap as in U2275/U2385 may instead enforce sub-m^A total work, accepting all fixed strict profiles eventually; not needed for the fixed-profile theorem. At q<1, U2260 yields e=max(delta,Aq), then max(1,e)<A. On the actual code-pair progression L declines off the complement code and obeys D'<=H_C<=1-D'. Q1 is genuinely FALSE, and H_C either misses or every winning root lacks the common matrix/seed coverage for the actual capped compiler. No substitution of different H or a calibration progression for this conclusion.

Example prospective rates r=.45,w=.20,a=.30,g0=.55,omega=.30 give q=.75, A=1.21, delta=.61, beta=.98, Ar=.5445<delta and e=.9075<A. Deficient quotient cases can have k polynomial in M, as no exhaustive search of their V is done. All rates hypothetical, not acquired.

## 4. Countercontrols and marked acquisition attempt

For W>=2 and a singleton G={a}, deficient quotient rank is impossible under the capacity criterion: summing the half-density bound over all nonempty fibers yields total good >=2^(W-1)>1. For W=1 one singleton can satisfy the deficient nonzero-coset capacity, and the density proof remains valid. The full-rank case for a singleton requires a in C_0, exactly the affine-hit premise; picking A=identity,b=0,V=X is always possible but k=W, exponential enumeration. Choosing an affine translation with b=a solves the original receipt search rather than deriving it. Arbitrary sparse singleton location gives a black-box lower bound: if a uniformly hidden singleton lies in a fixed k-dimensional C_0 and only membership queries are allowed, a deterministic list of fewer than 2^k-1 distinct tested points cannot guarantee finding it even with one final untested guess. With direct verification (no final untested guess) worst-case 2^k points. This does not apply to a generator with explicit B syntax or input-dependent advice. No general search lower bound.

Marked contradiction attempt: ASSUME P=NP. Fix actual ordinary polynomial explicit QBF2 and SAT/search algorithms, with their finite exponents p (decision), p_s (search), BEFORE fractional rates. An ordinary exact QBF2 decider gives a polynomial native computation on the actual expanded Q1, but materialization alone charges M^(1+o(1)). One may consider a source-correct indexed DAG of this actual computation with a fixed sound certified accessor when available (even granting certification). It does not supply the encoded M^r signed support B required by U2373. U2284's equivalent fixed-rate alternating inclusion remains unproved; U2383 is a matched oracle-analogue countermodel to qualitative collapse-based rate arguments. Even given a winning B, using the actual SAT search algorithm on its physically pinned length soft-O(M^r) can construct a translation map for a required parent with exponent at most p_s*r (or ordinary prefix-search upper bound p*r+w), not a guaranteed subunit bound for the actual fixed exponent. If p*r<1, direct same-H SAT decisions already work, so this does not give a new closing implication. No exact #SAT is inferred; quotient capacity is mathematical finite counting, not oracle counting. END marked contradiction attempt.

The rank-deficient density mode is not supplied by arbitrary nonempty receipt fibers, and full-rank low-k affine subspace acquisition requires an actual hit in every needed fiber; collapse does not imply its charged common generation. This identifies the precise failed inference in using low-rank pigeonhole maps as an independent acquisition principle. All proof steps use explicit ordinary Boolean structure, exact finite linear algebra and pigeonhole. No demonstrated nonrelativizing or nonalgebrizing hinge; U2383 does not give an ordinary Q1 separation. No natural-proof claim.

## 5. Exact finite audit

Executed exhaustive W=0,1,2 enumeration of every A,b, distinct linear subspace V, every Good mask and every compatible finite F. Compared the capacity criterion with existence of an injective-on-invalid zero-avoiding map; 5,154 exact comparisons, zero discrepancies. Among positive cases: 620 rank deficient, 2,897 full quotient rank, including 579 full-rank singleton cases. Checked density in every nonempty fiber for each deficient admission and a genuine zero-coset hit for each full-rank admission. This is a finite semantic audit, not a runtime demonstration.

Reproducible finite capacity loop: for W in range(3), N=2**W, represent vectors by integers and addition by XOR; enumerate A as W columns from range(N), V as distinct spans of W columns, b from range(N). For each x form O_x={A*x XOR b XOR v:v in V} and key_x=min(O_x). Enumerate F in Cartesian product of O_x and Good masks in range(2**N). Mark a mask feasible iff some F has distinct nonzero outputs on all its invalid x. Independently compute invalid counts per key and compare with |V|-[key=0]. On every feasible mask verify the stated rank case by counting distinct keys. No use of asymptotic extrapolation. Additional independent exploratory small-map tests used explicit finite fibers rather than Gaussian elimination: 6,130 output-rank zero/collision cases and 18,449 input-rank cases, zero failures; the input-rank extraction is not needed for the theorem and is not registered here.

## 6. Status and next smallest target

Proved exact quotient capacity and the full-rank affine-permutation equivalence; proved rank-deficient density and common witness-blind seed bank; actual same-H low compiler and original-scale cost transfer conditional on the stated coverage. Refuted the idea that arbitrary sparse nonempty receipt sets automatically give a deficient quotient. No high acquisition and no universal quotient generator. Next: derive on unchanged Q1 one actual compact source-authenticated signed support B for a fixed certified graph or the U2284 fixed-rate inclusion, before refining low modes further. If such H_C is acquired, test whether one common witness-blind matrix generator with the full-rank affine-hit or deficient-density property is guaranteed for one winning root on the final progression. No P versus NP separation.
