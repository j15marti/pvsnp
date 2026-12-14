# B5: Constant-query fixed-proof gap does not survive late batch responses

UTC iteration identifier 2026-12-14 00:35:31. P versus NP OPEN. Failed high-acquisition inference on an actual fixed-code slice of unchanged U2184, with a scoped unconditional counterexample. Not a construction of the required H.

## 1. Intake and target

Read current AGENTS.md, targeted current README opening, unified directive, relevant unconditional.txt entries and latest tail through U2327. Opened original U2184, U2260, U2268, U2271, U2275, U2276, U2320, U2323, U2326 and relevant pnp U1063; other recent peer results reviewed through their registry statements rather than independently recertified. U2320's high-arity polynomial counterexample leaves a plausible proposed repair: replace it with a genuine constant-query binary constraint system with a constant fixed-proof gap, and demand one consistent response across a large batch. This repair fails too, even for exact batch SAT and linear-sized batches. This directly tests the high-acquisition inference from PCP under collapse, not a new closing framework.

Sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2320 https://github.com/j15marti/pvsnp/blob/5179164ea4eba68dcc624697dd0f735e0dff8a79/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_235603Z_dense_response_gap_and_polynomial_batch_audit.md
- U2323 https://github.com/j15marti/pvsnp/blob/e84546946e2914baf870aad57716ee00e30b50ae/research/three_spine_agents/A4_cas_universal_adversary/2026-12-14_001023Z_affine_batch_binding_rank.md
- U2326 https://github.com/j15marti/pvsnp/blob/8532e958d38c5234a27af392ff983d5afc4d3867/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-14_002651Z_exact_budget_positive_envelope_search.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged fractional channels only; no obsolete general SAT boundary reused).

Primary literature visually checked: Louis Golowich, New Explicit Constant-Degree Lossless Expanders, SODA 2024, https://arxiv.org/pdf/2306.07551 , Theorem 2, Definition 4, Claim 15 (printed pp.2,3,7); Dinur, The PCP Theorem by Gap Amplification, https://www.cs.toronto.edu/~toni/Courses/PCP/handouts/pcp-dinur.pdf , printed p.2, Theorem 1.1 with proof fixed before coins. Classical expansion, binary entropy counting and parity-chain encoding credited. No literature priority claim.

## 2. Unconditional constant-arity batch counterexample

Fix one infinite explicit family of simple left-D-regular bipartite lossless expanders G=(L,R,E) using Golowich Theorem 2 with |R|/|L| in (1/3,1/2), loss epsilon=1/4 and fixed positive rational expansion cutoff mu (decrease the supplied constant if necessary). Choose constant D>=3. Let N=|L|, K=|R|. Total graph order n=N+K. Let A be its N-by-K binary incidence matrix (arithmetic mod 2). Use the fixed ordinary polynomial-time graph generator of Definition 4 on valid sizes. No promise of every size or strongly explicit access is needed.

**Theorem.** For each graph in the family at sufficiently large size, (i) for EVERY y in F2^N and every subset J of at most floor(mu*N) distinct rows, A_J x=y_J has a solution; (ii) there exists y* such that for EVERY x, at least N/16 rows of Ax=y* are violated. Moreover, replace every D-XOR by D-2 three-bit XOR equations with private auxiliary bits. Every batch of at most floor(mu*N) of these genuine ternary constraints is jointly satisfiable for EVERY y, even with one complete common response for the batch, whereas for y* every complete fixed proof violates at least a fraction 1/[16(D-2)] of all ternary constraints. Batch size is a positive constant fraction of both proof length and constraint count; no high-arity polynomial evaluation.

Proof (i). Every nonempty set S of <=mu*N left vertices has more than D|S|/2 distinct neighbors, because loss is 1/4. Some neighbor occurs exactly once among its edges; otherwise the distinct count would be <=D|S|/2. Hence the XOR of rows in S is nonzero. Any selected <=mu*N rows are independent over F2, so their map onto the selected RHS is surjective. This works for every RHS, not just a chosen bad vector.

Proof (ii). The image of A has <=2^K<=2^(N/2) vectors. The radius-floor(N/16) binary Hamming ball has size <=2^(N H_2(1/16)), where H_2 is binary entropy and H_2(1/16)<1/2. Their union has <2^N vectors. A vector y* outside this union has distance >floor(N/16) from the image. No search for y* is assumed.

For D>=4, encode row x_1 XOR ... XOR x_D=y_i by x_1 XOR x_2 XOR a_1=0; a_{j-1} XOR x_{j+1} XOR a_j=0 for 2<=j<=D-3; a_{D-3} XOR x_{D-1} XOR x_D=y_i. For D=3 the single equation suffices. These D-2 equations have D-3 private auxiliary bits. Their XOR is exactly the original row. If the row is satisfied, successive prefix parities give a satisfying auxiliary assignment; if violated, any auxiliary assignment violates at least one equation. Thus the gap follows for every fixed full proof. A selected batch touches at most as many original rows as its size; solve those original rows using (i), set their private auxiliaries by prefix parities, extend arbitrary others. This gives one fully consistent response for every selected constraint, even when selected constraints overlap. QED.

For fixed y*, independent uniform ternary checks on a globally fixed proof have all-pass probability <=(1-1/[16(D-2)])^B for B checks. If a proof may be selected after seeing a batch of B<=mu*N, all-pass probability becomes exactly ONE, including sampling with replacement. Thus the failure is not an artifact of high arity or too few samples. This statement neither refutes the PCP theorem nor asserts the output of every specific PCP reduction has these properties.

## 3. Exact embedding into unchanged U2184 Q1 and failed high acquisition

Keep the actual A_scale>1, 0<delta<beta<1, fixed decoders, physical M=m^(A_scale+o(1)), selector nu_2(m) and bounded original interpreter. The incidence matrix A above is not the physical expansion exponent A_scale. Fix the graph generator, its finite polynomial exponent C>=2 including actual bounded-word simulation, serialization and all ternary-gadget generation, before choosing rational c with 0<c<1, C*c<beta, c<delta. Define n(m)=floor(m^c) by exact integer arithmetic. Fix ONE ordinary low Sigma2 code L_X(m,v), ignoring supplied v, with matrix:
    G = capped explicit graph generator on n(m);
    if invalid graph encoding or cap failure: return 0;
    first existential tape: y of N bits (padded to n(m));
    universal tape: one assignment X to all original and private ternary variables;
    return 1 iff some actual ternary constraint of F_y(X) fails.
All legal tapes have fixed O(n(m)) widths with constants determined by D and unused bits ignored. Use deterministic full constraint scan, not an oracle. On valid graph sizes L_X=1 by section 2. Fix dummy Pi3 code B0 and its actual index j of pair (L_X,B0). This is a code in the ORIGINAL U2184 enumeration, no alteration of either source decoder or generator. On m with nu_2(m)=j and valid graph order n(m), the original identity Q1 TRUE iff exists v L_X(m,v) holds (actual low clock m^A_scale with strict slack). The set of valid graph orders is infinite. The sequence floor(m^c) along the fixed arithmetic progression eventually increases by at most one at each step and tends to infinity, so attains every sufficiently large integer, including the valid sizes. This proves infinitely many actual TRUE parameters on this fixed progression, NOT positive density of the valid-size subset. On off-size inputs the bounded program is totalized; no need to prove graph expansion there.

The genuine native complement of D' on these sources is
    forall y exists X: every actual ternary constraint F_y(X) is satisfied.
Attempt the proposed cheap high by replacing the full conjunction by the selected batch:
    H_batch(m) = exists dummy forall (y,J) exists X:
        reject off exact selected code; build actual capped graph and gadget list;
        validate mandatory encoding/caps;
        for legal J of <=floor(mu*N) genuine constraint indices:
             return AND of actual selected ternary checks on the SAME X.
Optional padded/malformed batch indices can pass only after mandatory checks; every valid batch is selectable. For any valid graph size all y and J have a genuine X, by section 2. Thus this candidate accepts EVERY selected valid-size source, all of which are genuinely TRUE. It is not family-sound. One may instead construct a literal explicit SAT instance for that batch and run even an exact SAT solver; every such instance really is SAT, so this cannot repair the false admission.

Resource ledger for the candidate on its entire capped domain: graph construction, all physical bit/word input work, padded universal tape y,J, full existential assignment X, genuine index validation, resets and actual selected clause checks fit O(n(m)^C polylog m) after choosing C large enough before c. Batch indices cost O(n(m) log n(m)) physically; all ternary records are materialized in this conservative realization. Therefore kappa=0 (dummy), alpha<=c/A_scale, f<=Cc/A_scale up to subpower, Af<beta and A*kappa<delta. No short pointer treated as a SAT query. If the universal-machine interface has to read the ignored low v, this cost m^delta is confined to the low L_X simulation, within m^A_scale; no v is read by H_batch. Space at most full work times log m. No unrestricted time-space lower bound. These are actual attainable upper bounds for an UNSOUND candidate, not a successful high H.

## 4. Collapse attempt, repair and precise open edge

MARKED CONTRADICTION: assume P=NP. Fix actual ordinary polynomial SAT and QBF2 algorithms with their actual finite exponents before choosing fractional scales. In the tempting high route, generate a fixed-proof gap encoding, reveal a short/linear batch, and have a late response or an exact SAT evaluator authenticate its joint feasibility. Section 3 shows the inference from a constant fixed-proof gap to a gap on existential batch feasibility is invalid, even for 3-XOR, even for linearly many sampled constraints, even with full actual source reconstruction and exact feasibility. The same counterexample survives replacing response search by a fixed ordinary polynomial SAT evaluator: choose c after the actual exponent and enlarge C to cover it; all batches remain truly satisfiable. The far target y* is a genuine universally selected tape, not an algorithmically found vector or an exponentially long free descriptor. END MARKED CONTRADICTION.

On this particular code slice one can reject cheaply by the dimension inequality rank(A)<=K<N, or use full global Gaussian elimination; no complexity hardness of this linear calibration asserted. A general high verifier must instead enforce actual global proof binding across batches or acquire an independently sound source-correct gap after the late existential quantifier. Neither follows from qualitative collapse. U2323 gives a scoped affine-binding criterion for a fixed RHS, not a general binding mechanism for arbitrary native responses varying with y. Pinning one complete response independently of y would change the native dependency. In particular do not silently move a y-dependent proof to the first existential tape.

Baseline H_native on whole unchanged Q1: dummy first tape; universally choose actual full first D' tape; existentially choose actual full second D' tape; run the negated actual clocked D' matrix. Sound/complete, kappa=0, f=1 upper bound and alpha<=1; fails Af<beta. Collapse-based explicit decision has exponent max(1,p2) for its actual QBF2 solver, not a subunit bound. U2284 fixed-rate inclusion remains open.

Same-H low: for a fixed genuinely sound H satisfying high caps, U2268/U2271 remain correct conditional interfaces, and U2260 gives D'<=H<=1-D' on the final pair. U2326/U2327 refine exact low search and clustered repair but do not acquire H. Our H_batch fails soundness, so even trivial low acceptance of it would not satisfy U2260. No use of the calibration progression as final jointly fixed code progression.

Next smallest target: for the actual high protocol, independently prove a sound source-linked global binding of late responses (or a direct quantitative ordinary high construction), including the common first-tape width, all challenge widths, and actual branch work. Only after that establish same-H common-c low coverage. An exact P=NP evaluator of small batch residuals is not sufficient; the semantic implication from those residuals to the actual native existential response is the missing claim.

Barriers: linear algebra, expansion and fixed-proof quantifier audit do not establish an ordinary P vs NP separation. No general lower bound against PCPs, nonlinear binding, arbitrary algorithms, or exact QBF decision. Finite reasoning is compatible with matched oracle access; no relativization or algebrization bypass proved, no natural-proofs largeness/usefulness theorem. No ETH/SETH, crypto, exact counting from collapse, or uncharged oracle. Counting is mathematical existence, not a paid algorithm for finding y*.

## 5. Finite exact tests

Executed Python, independent of the asymptotic expander construction. A 14-by-6 matrix with the first 14 distinct weight-three rows in lexicographic combination order has rank 6 and minimum dependent row-subset size 4. Every projection onto <=3 rows is surjective: 470 batch projection checks, logically covering 7,700,480 RHS/batch pairs. Enumerated all 16,384 RHS and computed exact distance to all 64 image words; distance histogram {0:64,1:896,2:5440,3:9344,4:640}, far target integer 211 has distance 4, so fixed-proof maximum 10/14, yet every 3-row batch satisfiable. Exhaustively tested all 21,840 configurations of ternary chain encodings for D=3..8, each minimum gadget violation equals original parity violation. No discrepancies. These are small algebraic checks, not implementation of the asymptotic explicit expander or full U2184 compiler.

Reproduction:
```python
from itertools import combinations, product
from collections import Counter
r=6
rows=[sum(1<<i for i in p) for p in combinations(range(r),3)][:14]
n=len(rows)
C={sum(((a&row).bit_count()&1)<<i for i,row in enumerate(rows)) for a in range(1<<r)}
local=0
for b in range(4):
    for J in combinations(range(n),b):
        projected={sum(((v>>j)&1)<<i for i,j in enumerate(J)) for v in C}
        assert len(projected)==1<<b
        local+=1
hist=Counter(min((y^v).bit_count() for v in C) for y in range(1<<n))
g=next(b for b in range(1,n+1) if any(
    len({sum(((v>>j)&1)<<i for i,j in enumerate(J)) for v in C})<1<<b
    for J in combinations(range(n),b)))
assert (local,g,len(C))==(470,4,64)
assert hist=={0:64,1:896,2:5440,3:9344,4:640}
assert min((211^v).bit_count() for v in C)==4
count=0
for d in range(3,9):
    for x in product(range(2),repeat=d):
        for y in (0,1):
            best=d
            for a in product(range(2),repeat=d-3):
                if d==3:
                    bad=int((x[0]^x[1]^x[2])!=y)
                else:
                    bad=int((x[0]^x[1]^a[0])!=0)
                    for j in range(1,d-3):
                        bad+=int((a[j-1]^x[j+1]^a[j])!=0)
                    bad+=int((a[-1]^x[-2]^x[-1])!=y)
                best=min(best,bad); count+=1
            assert best==(sum(x)%2!=y)
assert count==21840
```

Status: high acquisition OPEN; same-H low acquisition OPEN; conditional diagonal unchanged. P versus NP OPEN.
