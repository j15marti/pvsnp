# IHD-9.4 / FSP-1: Factored semantic tubes, blocking-clause selectors, and the affine-cover barrier

**Date:** December 10, 2026, 22:34 UTC. **Status:** unconditional scoped representation and verification theorems; exponential separation between flat affine unions and indexed factored tubes; conditional deterministic/co-source separation contracts. P versus NP remains open. No priority claim for resolution, Davis–Putnam elimination, or affine abstract interpretation. AI-assisted mathematical derivation, not independently certified.

## 1. Source intake and target

Read the current [root README](../../../README.md), observed blob f36674171ac4d56255e1c17740b445e83eef5cbf; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842, confirmed identical to the actual [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex); [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f; [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f; and previous [IAPD-1](2026-12-10_2137Z_INDEXED_AFFINE_PROJECTION_DERIVATIONS.md), blob 7f8049df3e41f63f3b7e4d18a9abc1701f91b786.

Retrieved actual [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [EPD](../12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), [PMR](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [IPR](../../time_indexing_agents/06_proof_integration/2026-12-10_2156Z_incidence_paired_refutation_address_barrier.md), [WIR](../../time_indexing_agents/03_algebraic_certificates/2026-12-10_2130Z_width_free_relational_resolution.md), [SCM](../../time_indexing_agents/04_resource_barriers/2026-12-10_2144Z_cumulative_memory_shifted_checkpoint.md), [RMA](../12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md) and [TCR](../12_synthesis_audit/2026-12-10_2206Z_TRANSCRIPT_CONSISTENCY_RANDOMNESS_FRONTIER.md). WIR's extension-free/extended resolution incidence checker and IPR's virtual proof address barrier are directly relevant. RMA/TCR do not supply small gap-sound coverage. SCM's shifted checkpoints depend on an actual CM budget, not independent peak-space optimization.

Cross-read the actual [UWI-1 definition](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex), and [Williams resource transfer](../../../latex/williams_resource_transfer_2026-12-09.tex). AXIOM-LOCAL is represented by the explicitly source-bound authentication in IHD; no additional named theorem is assumed. UWI's common-input witness-search obligation, wrapper all-input pivot failure and range avoidance's charged boundary access are not resolved by this note.

IAPD established exact affine tubes with indexed XOR derivations and showed one affine tube can fail for a nondeterministic source. This round tests the proposed escape by unions of affine components. It fails exponentially for a simple ordinary source. An alternative factorized CNF tube and a selector of one local blocking clause avoids both the component explosion and the need to read a whole projected relation. The novelty here is the indexed inductive projection interface and the constructive separation of representations, not ordinary resolution completeness.

## 2. Exact exponential obstruction to flat affine unions

Let S_m={00,01,10}^m, a subset of F_2^(2m).

**Theorem FSP-1A.** Any affine subspace A contained in S_m has at most 2^m points. Any exact cover of S_m by affine subspaces contained in S_m requires at least ceil((3/2)^m) components. There is also a cover using at most ceil((m ln 3+1)(3/2)^m) affine components.

Proof. Projection of an affine subspace onto any pair of coordinates is affine. Because the projection avoids 11, its dimension is at most one and its cardinality is at most two. A lies in the product of its m projections, so |A|<=2^m. The cardinality of S_m is 3^m; the lower bound follows by counting even if components overlap. For the upper bound, independently choose in each pair a uniformly random two-element subset of {00,01,10}; each is an affine line over F_2. Their product is affine. A fixed point of S_m belongs to a random such product with probability (2/3)^m. Independently sample K products. Expected uncovered points are at most 3^m exp(-K(2/3)^m)<1 for the stated K. A cover exists. This is existence, not a fast cover-finding procedure.

**Ordinary computational application.** Fix m=N^k (round down), k a fixed positive integer. Start with m zero pairs and accumulator a=0. At step j=1,...,m, write pair j as (u AND NOT v,v) for independent nondeterministic choice bits u,v; leave others unchanged. At the middle boundary every pair vector in S_m is reachable. In a second pass set a <- a OR (x_j AND y_j) at step j. All genuine branches reject (a=0). From any middle state containing a pair 11, the remaining deterministic pass produces a=1, regardless of the starting accumulator. All transitions depend on at most three data bits (plus two branch bits), and the coordinate/time accessor has polylogarithmic cost for this public schedule. An ordinary multitape machine can implement the pair write pass and the scan pass in O(m+N) time including input length acquisition; padded local cellular simulation is also available as in IAPD.

In any inductive all-branch rejection tube, the middle slice must contain all reachable states and exclude every state whose remaining pass accepts. Projecting a flat union of affine components to the data coordinates gives an affine cover of S_m, each component contained in S_m. Thus it requires at least (3/2)^m components. This is true even for a tube using affine constraints on extra actual scratch fields, provided the remaining test reads the designated pairs and its acceptance cannot be disabled by those fields (the public time-indexed transition model just specified has this property). For the ordinary machine implementation, take the fixed middle control/head/scratch slice, intersect the components with those fixed affine field constraints, and then project; the actual reachable middle states all have those same fields. The branch schedule and the fixed future scan must be respected. No claim about arbitrary ghost variables or arbitrary nonlinear proof extensions follows.

In the indexed flat-union model with polynomially many component records the construction is impossible. Even allowing an exponential number K of indexed components, an explicit fixed-width component identifier must use J>=log_2 K >= m log_2(3/2) bits. Charge that length in a universal challenge or explicit successor selection; do not infer a lower bound for alternative symbolic component encodings that never materialize a component ID. A short program describing all components is not ruled out. The product itself is represented by the m binary clauses (NOT x_j OR NOT y_j), a fundamentally different representation.

## 3. Factorized selector-projection certificates (FSP-1B)

Let an authentic fixed source, in the IAPD model, have polynomially bounded horizon H and R state bits; all exponents fixed. Coordinate F_t(x,e)_j depends on a trusted list of at most f state bits and a fixed-width nondeterministic choice e (omit e for deterministic sources). Source list extraction and local evaluation are charged U,G. The initial state is source-bound; terminal bit a is fixed. A CNF tube A_t is a conjunction of clauses of width <=w on the actual state coordinates. Clauses are canonical signed-literal sets, tautologies may be omitted, and padding can use harmless tautological clauses if explicitly allowed. Number of clauses and proof records has a fixed public polynomial cap unless a larger address budget is explicitly specified.

One existential B-bit index I and a fixed hard-clocked ordinary decoder (time Q per record query, including access and output) supply:
- Tube clauses and counts at each time, with authenticated range and padding conventions.
- At each time, one or more resolution proof DAGs from the actual clauses of that time. Each record is either a literal copy of an actual tube clause, an exact resolvent of two earlier lines with a checked complementary pivot, or a weakening from an earlier line. Strict earlier ranks and same-time checks prevent circularity. Clause width <=v. Multiple obligations can share a DAG; proof ranks and references are charged. No arbitrary semantic axiom, extension axiom, or cross-time proof reference is allowed in this basic format.
- A selector that, for every next clause C and every local assignment y to its source dependency support S, and branch choice e, returns a single proof-node ID when the true local next-state evaluation falsifies C. S is constructed from the actual transition source, so |S|<=f*w. The returned line D must have support contained in S and be falsified by y. It must be a checked consequence of the current tube.

The universal challenge checks one of: initial clause against actual initialization; final designated unit clause (a for acceptance, NOT a for all-branch refutation); syntax, counts and rank checks; one proof line; or a next-clause local assignment. When the next clause is true, no selector output is needed. When false, the selected proof line must be validly addressed, its support in S, and false under y. A malformed required record, clock timeout or unsupported inference is a violation. Invalid challenge addresses outside the prescribed domain may be ignored after header checks. The source and the decoder are fixed, not guessed.

**Soundness.** Induction on strict proof rank establishes that all virtual derived clauses are consequences of A_t. Let x satisfy A_t. For any branch e and next clause C, its relevant local assignment is y=x restricted to S. If C were false under F_t(x,e), the selector would provide a derived clause on S false under y, contradicting x satisfying A_t. Thus F_t(A_t,e) is contained in A_(t+1) for all e. Initial and terminal tests imply the desired decision by induction on t. For a nondeterministic refutation this means every branch rejects; one rejecting branch is not sufficient. The proof remains sound even when no suitable compact representation exists.

**Key quantifier improvement.** One may be tempted to verify a projection through forall y exists D. Here D is returned by the SAME already-guessed index, so the verifier has exactly exists I forall challenge. The selector's existence, size and running time are not free; it is part of I. Only one blocking clause is inspected for each bad assignment. This does not require enumerating all projected clauses or materializing all local satisfying assignments. A guessed selector cannot manufacture a false consequence because every line is independently universally checked.

Let J bound the encoded time/row/proof-node identifier length, and e have constant width. A deliberately conservative sequential local check bound is

    L = 1 + J + w + v + f*w
    W = soft-O(L^2*(B+Q+U+G+1)).

The quadratic factor covers constructing the support, merging sparse clauses and repeated scans of assignments/IDs. In the public polynomial-cap regime J=O_d(log N). Soft-O hides only polylogarithmic factors in N for fixed d. A fixed literal-incidence interface such as WIR can sometimes remove width factors for proof-line checks, but the local assignment and source evaluation must still be charged. If f,w,v and J are polylogarithmic and source access is polylogarithmic, W=soft-O(B+Q+1) on compact input. Number of virtual clauses, proof lines and projection clauses does not multiply one branch's cost. If exponential record caps are used, J is no longer hidden. A decoder returning a large record must actually write/read it, so Q includes that cost. No free random-access tape head positions.

Space O(B+W) suffices with a resident certificate; one branch's cumulative occupied-bit memory is at most O(W(B+W)). No claim of a matching lower bound; for a deterministic elimination algorithm the solver's actual time and space must be charged separately. Local operations are finite-alphabet bit operations, with all field accesses counted; Boolean circuit realization may use the standard O(W log W) multitape simulation with source and index input length accounted for. Information transfer is not zero: an index storing arbitrary data of the source incurs B bits and decoding cost, even when no history is explicitly read. The explicit-input parity bound from time-indexing still applies to a systematic data structure returning all prefix parities, not to this decision-only tube.

## 4. Representation-relative completeness: Krom and bounded treewidth

**Theorem FSP-1C (shared 2-CNF closure).** Suppose a valid inductive tube has 2-CNF slices on R variables. A single resolution DAG per time with O(R^2) distinct non-tautological clauses suffices to supply exact projections on *every* local support S. If f=O(1), there are only constantly many possible bad assignments per next clause. With polynomial horizon and row caps, a polynomial-record FSP certificate exists. This is not an upper bound on the minimum B,Q.

Proof. Saturate the slice under binary resolution, discarding tautologies and duplicate clauses. Every non-tautological resolvent has width <=2 (unit and empty clauses allowed), so there are at most 1+2R+4*binom(R,2) distinct clauses. Record each newly obtained clause with its first derivation parents; order by insertion. For any S, Davis–Putnam elimination of variables outside S gives a CNF over S equivalent to existential projection of the slice. It uses only width-2 resolution and deletions. Every retained clause is in the original saturation. Conversely, every saturated clause over S is a consequence of the projected relation. Therefore the set of all saturated clauses on S exactly defines the projection. If a next clause would be false at y, the inductive preservation hypothesis implies y has no extension satisfying the current slice, so y falsifies at least one of these clauses. Select it. The argument works for inconsistent slices too (the empty clause is derivable); soundness ensures actual reachable slices are nonempty. A large explicit table can encode the DAG and selector; obtaining a succinct common index is a further obligation.

**Theorem FSP-1D (bounded-treewidth completeness).** Let a current CNF slice have M clauses and primal graph of treewidth k, and let S have s coordinates. There exists a resolution DAG of width <=k+s+1, with at most M+O(R*9^(k+s+1)) records, whose S-supported clauses define the exact projection. The bound is deliberately loose.

Proof. Add all S to every bag of a width-k tree decomposition. This increases width by at most s. Use a leaf-to-root elimination order retaining S to the end; at each elimination the filled neighbor set has size at most k+s. This follows by eliminating vertices exclusive to a leaf bag before deleting the bag, and ending at a root bag containing S. Perform Davis–Putnam elimination outside S: resolve every positive occurrence clause against every negative occurrence clause, discard tautologies, retain clauses not mentioning the eliminated variable, and delete the eliminated-variable clauses. For any fixed assignment to remaining variables, extension by the eliminated bit fails exactly if some positive and negative clauses demand opposite bits; their resolvent is then false. Thus each elimination is an exact existential projection. Every clause in an elimination bucket uses only the pivot and its filled neighbors, so at most 3^(k+s+1) distinct non-tautological clauses after deduplication. At most 9^(k+s+1) candidate pairs per bucket; retain only necessary resolvents but keep proof records. The final clauses over S characterize projection. The proof DAG needs no trusted treewidth claim: each resolution is independently authenticated. Tree decomposition and elimination discovery are not guaranteed cheap.

If k+s=O(log N), M,R,H and the number of obligations polynomial in N, the number of virtual proof records and bad assignment selectors is polynomial in N. Thus FSP is representation-relatively complete for any supplied valid such tube. The existence of the tube, its B-bit encoding and Q-time lookup remain separate. This does not follow from small treewidth of each *transition*: a local transition can generate globally correlated state constraints.

### Explicit escape from exponential projection materialization

Use parity-chain variables x_1,...,x_m and y_0,...,y_m, with y_0=0, y_j=y_(j-1) XOR x_j and y_m=0, encoded by width-3 CNF and two unit clauses. Its projection on all x variables is even parity. Any exact CNF over x alone needs 2^(m-1) width-m clauses: every proper subset assignment extends to even parity, so no non-tautological shorter clause is entailed, and each width-m clause excludes at most one assignment.

Nonetheless, the blocking clause for any odd assignment alpha has a simple indexed resolution derivation. Let p_j=XOR_(i<=j) alpha_i and let D_j be the disjunction of the j signed mismatches x_i != alpha_i. Starting from NOT y_0, derive

    C_j = D_j OR (y_j=p_j)

by resolving C_(j-1) against the authentic XOR clause

    (y_(j-1)!=p_(j-1)) OR (x_j!=alpha_j) OR (y_j=p_j).

For odd alpha, p_m=1; resolve C_m against NOT y_m to obtain D_m. Each step is sound and topologically ordered. Encode proof nodes by (alpha,j), with base axioms first and increasing j within each assignment group; the total virtual records can be exponential in m but the address length is O(m+log m). For even alpha omit the final blocking line or use a valid padding copy. A fixed ordinary program can compute any clause and references in poly(m) bit time, with no stored table of all assignments. Prefix parity is computed by a scan of the given assignment. The selector for a falsifying assignment simply returns its final node. When m=O(log N), the index and local checks are polylogarithmic in N, while the full projection may have N^Theta(1) clauses. When m=N^epsilon, the address and assignment costs themselves are at least N^epsilon in this explicit format; there is no free exponential virtual proof indexing. This example demonstrates why a small proof language need not materialize the projection. It does not claim that arbitrary projected relations have such a selector.

## 5. Complete structured tube for the pair source

For the source in Section 2 use the same tube at every time:

    A_t = (NOT a) AND AND_(j=1)^m (NOT x_j OR NOT y_j).

It holds at initialization. For a write step, the chosen pair is assigned (u AND NOT v,v), which never equals 11; other pair clauses and accumulator remain unchanged. During the scan, the updated accumulator stays zero because the relevant pair clause excludes 11. Every verification uses at most one previous pair clause and the previous accumulator unit, plus source-local bit values. If a local assignment makes a next constraint false, either it violates an unchanged pair clause, violates the unit, or violates the currently scanned pair clause. Pick one such clause by an explicit constant-size rule. The actual source schedule determines which case applies. Use a trivial proof DAG consisting of the tube clauses themselves. With binary counters and a fixed ordinary decoder, B,Q,U,G are polylogarithmic in N on a compact fixed-prefix source, w=v=2, f<=3. There are O(m) tube clauses, O(m) times, and only polynomially many virtual records. No actual branch history, union component ID, or full projection table is materialized. This is an exponential representation separation and an exact small-index construction for a nonlinear co-source, not universal CO-SACL coverage of the diagonal.

**Complementary obstruction.** A pure small-width CNF tube (without ghost variables) also need not exist. An ordinary nondeterministic source can write arbitrary first R-1 data bits, choose its last bit to make their total parity even, reset scratch to a fixed state, and then check parity deterministically, accepting iff odd. At the middle boundary every even-parity vector is reachable, the future rejects exactly even vectors on the fixed control/scratch slice, and any all-branch rejection tube on that slice must be precisely even parity. Substitution of the fixed scratch values preserves clause width. Every width<R non-tautological clause can be falsified by an even-parity extension, so no such tube exists. By contrast a single affine parity equation describes the middle slice exactly. An indexed incidence representation or a conservative extension with prefix parity variables may escape, and IAPD and FSP can be combined soundly by checking both families of inductive constraints and only valid derivations. No general mixed-system completeness or succinctness theorem follows. Both hostile examples have genuine ordinary source implementations, rather than arbitrary oracle transition tables.

## 6. Transfer and retained-epsilon condition

The actual D_d and PACD U_d can be compiled to constant-locality ordinary cellular updates by the fixed-machine single-tape simulation described in IAPD (conservative quadratic-plus-polylog horizon growth). The acceptance bit is moved to a designated final field and the machine absorbs; for the nondeterministic source every genuine branch is represented and deterministic sweep choices are ignored. Enlarging the physical simulation clock does NOT enlarge the diagonal simulated-machine budget N^(d-1). Fixed d makes addresses O_d(log N) for polynomial virtual proofs. Source-initialization on a fixed prefix can be evaluated from compact (N,i) after reading the explicit original input once; on arbitrary explicit inputs charge N or actual source-access U. Soundness for all guessed indices is exact.

Fix a hypothetical model-matched ordinary multitape SAT exponent c>=1. After fixing c, choose a fixed positive rational a with strict slack for B,W<=N^(a+o(1)) and c^2*a<d-1. Two quasilinear Cook–Levin nondeterminism eliminations give the sound compact-source admission decider time

    N^(max(1,c^2*a)+o(1)).

A fixed D_3 and subpolynomial FSP coverage on every eventually accepting fixed-prefix family infinitely often would suffice by choosing such a rational a after c is fixed; no single uniform variable subpolynomial clock is assumed. More generally a retained global contraction a_J <= kappa*d*prod_(j<=J)(1-epsilon_j)+K_J with K_J independent of d for fixed J, sum epsilon_j diverging, would give a strict crossing after choosing finite J and then sufficiently large fixed d, provided coverage also persists. FSP gives a concrete semantic representation to attempt that recurrence, not a proof of a contraction per stage. For explicit-source positive-density diagonalization use a>=1 and require vanishing missed accepting density along infinitely many lengths.

For PACD's C_d=NOT L(U_d), under NP=coNP fix a model-matched exponent gamma for complementing nondeterministic bounded computations via a quasilinear explicit reduction and fixed polynomial co-nondeterministic simulation; keep the outer existential index guess. Sound nondeterministic admission has exponent gamma*max(1,a) on explicit input (compact variant max(1,gamma*a) after input parsing). Strict gamma*a<d-1 in the explicit model excludes coverage on a fixed positive-density accepting cylinder. Compact all-prefix coverage gives the corresponding fixed-prefix obstruction. No equality-at-threshold argument. This is CO-SACL conditional separation, not a full-history FCIC or RIDC theorem: a tube need not reconstruct history, and local correction of an algebraic history encoding cannot make such a representation exist. Full-history output-preserving FCIC/RIDC retain the prior E-circuit easiness obstruction.

If one attempts to enumerate all universal tests directly for a one-block certificate, the cost includes actual virtual record counts, support-assignment counts and source access. With R,H=N^Theta(d), enumerating all relevant times/rows alone can exceed the N^(d-1) budget. A subcritical one-block co-source admission would already contradict PACD without the collapse hypothesis; do not assume such enumeration is cheap.

## 7. Mandatory Williams audit (model matched)

**Alternation trading.** Buss–Williams [1], Theorems 1.1/5.5, exclude SAT in deterministic time n^c and n^o(1) workspace on their random-access model for every fixed c<2 cos(pi/7). The endpoint is the ceiling for the specified proof rules, not an algorithmic upper bound or unrestricted time lower bound. Their positive-space master test (full manuscript Definition 7.1, Lemmas 7.12, 7.13, 7.23 and Theorem 9.18) applies at fixed 1<c, 0<s<1, c+s<2. Seed (mu,nu,l)=(1,c+s-1,1). For the max composition set rho_1=c(c+l_1*s)nu_1/(c+s), then

    mu'=max(mu_1,rho_1*mu_2)
    1/nu'=1/((c+s)*mu_1)+1/(rho_1*nu_2)
    l'=l_2+1.

Use the actual domain, ABE generation and weakening/subsumption conditions. A refutation in the formal framework exists iff an ABE-achievable triple has c*mu*s<1 and rho=c(c+l*s)nu/(c+s)<1. Verified against the full primary manuscript, including printed pp. 47,48,66. The published positive-space data include s=.5,c=1.34070 (refutation) and s=.75,c=1.15765 (refutation); do not interpolate these as an exact smooth frontier. Earlier IHD endpoint certificate 29/50 and method ceiling 7/12 concern a fixed small-slope neighborhood, not arbitrary SAT exponents. As a test composition, suppose *one and the same* SAT implementation had time n^c and space n^(c/2+o(1)). The seed conditions would give c(c+c/2-1)<1 and c^2/2<1, hence 1<c<(1+sqrt(7))/3 approximately 1.21525 in the domain. This is only a hypothetical simultaneous bound; square-root-space simulation does not establish preservation of n^c time. It is also weaker than full positive-space triple optimization. FSP is a partial source-language admission, not a complete SAT implementation at the SAT encoded-input scale. The c>=2 or s>=1 regimes are not excluded by extrapolating this master test. No new alternation-trading crossing is claimed.

**Algorithms to circuit lower bounds.** Williams [2], Theorem 1.1, states that for all fixed k, an algorithm for Circuit-SAT on n Boolean input variables and n^k gates running in 2^n poly(n^k)/s(n) for a superpolynomial s(n), deterministic (or suitable co-nondeterministic), implies NEXP not contained in P/poly. This requires general bounded-fan-in circuits and uniform algorithms, not merely small local transition checks. Under P=NP the hypothesis holds via explicit polynomial-size circuit-to-SAT encoding; NEXP not in P/poly is compatible with P=NP. No opposite unrestricted circuit upper bound follows from P=NP. The ACC result [3] instead uses uniform algorithms for each fixed depth and modulus, including subexponential-in-n savings on the stated ACC size ranges, and gives NEXP outside even quasipolynomial-size ACC. ACC is restricted, not all circuits. ACC composed with threshold gates has further scoped lower bounds [4]. FSP local 2-CNF/bounded-treewidth admission gives no complete faster arbitrary Circuit-SAT algorithm and no such opposing upper bound. Using n=O(log N) for history addresses does not make the source SAT instance n bits long; its proof and transition fields are charged on the original N scale. Ren–Williams July 2026 [5] gives near-maximum 2^n/n circuit hardness for E with promise-MA oracle queries and one bit of advice; this is not an unconditional ordinary E lower bound or a source-independent small index theorem.

**Square-root-space simulation.** Williams STOC 2025 [6]: for every time bound t(n)>=n, deterministic multitape computation in that time has a simulation in O(sqrt(t log t)) work bits via implicit Tree Evaluation. Cook–Mertz [7] gives O(log M log log M) space for explicit TreeEval input length M (Stoeckl/Goldreich refinement divides by log log log M in that regime). Shalunov CCC 2026 [8], Theorems 2 and 19, gives a direct O(sqrt(C log C))-space circuit-value algorithm for size C, using DAG partition and a tree of height O(C/b), word width b. Its Remark 20 explains why the Stoeckl improvement does not improve that circuit bound via those parameters. The explicit/synthetic tree input may have exponentially many nodes in its height; reduced work space is not a bound on total evaluation time or indexed history circuit size. A deterministic space-S decider on a fixed explicit input has a finite-configuration clock bounded by exp(O(S+log input length)) in the ordinary tape model, not a polynomial in t when S=sqrt(t log t). In particular, for local verifier cost N^a, the simulation gives space N^(a/2+o(1)), but does not establish time N^a on that same implementation. Substitution into the alternation-trading or IHD clock therefore fails without a time guarantee. Nor can square-root-space simulation be iterated on its output space as if that were time. The original time-T algorithm's CM upper envelope T*S and a different small-space simulation's space cannot be multiplied to bound either run's actual CM. SCM may choose a checkpoint residue using actual cumulative footprint of one run; it does not force a bound on FSP decoder or collapse solver.

The December 9, 2026 Sibgatullin–Williams preprint [9] verifies the importance of model matching: its QLIN-completeness is for random-access models, with specified quasilinear reductions, and subquadratic multitape solutions to certain complete problems would improve general RAM simulation. Its abstract mentions a separate recent preprint claim for a RAM space exponent 4/5; I did not verify that separate proof and do not use it. No deterministic quasilinear RAM-to-tape transfer is imported. Our FSP decoder and matrix checker use ordinary tapes; the public source accessor must satisfy its stated time bound on that model.

**Information transfer/circuit/CM audit.** The exponential flat affine component bound is a cardinality/address lower bound for a representation, not a computational lower bound on the source's decision. The source actually has a trivial rejection algorithm. The pair factors avoid full state transfer; the parity-chain selector charges the assignment and explicit identifiers; arbitrary data still require genuine decoder work. Earlier binary counter and all-words controls remain: counter bits and word positions are arithmetic-indexable even when concatenation grammar size is huge; neither raw history length nor affine-union count is an invariant of unrestricted computation. Arbitrary nonlinear transitions can force large local supports, large elimination width, or difficult selectors. The structural theorem is non-black-box in that it uses exact literal syntax and actual local transition rules, but neither this nor algebraic cancellation proves a nonrelativizing or nonalgebrizing separation. PACD/IHD diagonal and ordinary local soundness are not themselves barrier bypasses.

## 8. Finite verification

Executed the following JavaScript tests in this run. Results:
- All affine subspaces and cosets in F_2^(2m), m=1,2,3: 5,67,2825 linear spaces; 11,307,26387 affine cosets; 6,54,702 cosets contained in S_m; maximum contained sizes 2,4,8. Zero violations of the exact bound.
- All 512 subsets of the nine non-tautological clauses (including empty clause) on two variables, all four retained subsets, all four assignments: 8,192 Davis–Putnam projection comparisons, zero discrepancies.
- Parity selector chain for every assignment for m=1,...,10: 2,046 assignments, 18,434 resolution steps, 1,023 final odd-assignment blocking clauses, no discrepancies.

These are finite controls of the formulas and proof rules, not evidence of universal compression.

Run with Node.js (save fenced code as fsp_check.js).

~~~javascript
let stats=[];
for(let m=1;m<=3;m++){
 const n=2*m,D=1<<n, key=a=>a.join(","), sorted=a=>[...a].sort((a,b)=>a-b);
 const spans=new Map([["0",[0]]]);const todo=[[0]];
 for(let k=0;k<todo.length;k++){const v=todo[k],vs=new Set(v);
  for(let x=1;x<D;x++)if(!vs.has(x)){
   const w=sorted([...v,...v.map(y=>y^x)]),s=key(w);
   if(!spans.has(s)){spans.set(s,w);todo.push(w);}
  }
 }
 const allowed=x=>Array.from({length:m},(_,i)=>((x>>(2*i))&3)!==3).every(Boolean);
 let cosets=0,valid=0,max=0;
 for(const v of todo){let seen=new Set;for(let x=0;x<D;x++){
  if(seen.has(x))continue;const a=v.map(y=>x^y);a.forEach(y=>seen.add(y));cosets++;
  if(a.every(allowed)){valid++;max=Math.max(max,a.length);if(a.length>2**m)throw Error("affine cover bound");}
 }}
 stats.push({m,subspaces:todo.length,cosets,valid,max});
}
const clauses=[[],[1],[-1],[2],[-2],[1,2],[1,-2],[-1,2],[-1,-2]];
const sat=(F,x)=>F.every(c=>c.some(l=>Boolean(x&(1<<(Math.abs(l)-1)))===(l>0)));
let projectionChecks=0;
for(let mask=0;mask<1<<clauses.length;mask++){
 const F=clauses.filter((_,i)=>mask&(1<<i));
 for(let S=0;S<4;S++){
  let G=F.map(c=>c.slice());
  for(let v=1;v<=2;v++)if(!(S&(1<<(v-1)))){
   const plus=G.filter(c=>c.includes(v)),minus=G.filter(c=>c.includes(-v));
   const rest=G.filter(c=>!c.includes(v)&&!c.includes(-v));
   for(const a of plus)for(const b of minus){
    const c=[...new Set([...a.filter(l=>l!==v),...b.filter(l=>l!==-v)])];
    if(!c.some(l=>c.includes(-l)))rest.push(c);
   }
   G=rest;
  }
  for(let x=0;x<4;x++){
   const expected=[0,1,2,3].some(y=>(y&S)===(x&S)&&sat(F,y));
   if(sat(G,x)!==expected)throw Error("projection mismatch");
   projectionChecks++;
  }
 }
}
let steps=0,finals=0,assignments=0;
function canon(c){return [...new Set(c)].sort((a,b)=>a-b)}
function res(a,b,p){if(!a.includes(p)||!b.includes(-p))throw Error("pivot");
 return canon([...a.filter(x=>x!==p),...b.filter(x=>x!==-p)]);}
for(let m=1;m<=10;m++){
 const y=i=>m+1+i;
 for(let a=0;a<1<<m;a++){
  let p=0,C=[-y(0)],D=[];
  for(let j=1;j<=m;j++){
   const bit=(a>>(j-1))&1,next=p^bit,oldLit=p?y(j-1):-y(j-1),newLit=next?y(j):-y(j),mismatch=bit?-j:j;
   const R=[-oldLit,mismatch,newLit];
   for(let z=0;z<8;z++){
    let prev=z&1,x=(z>>1)&1,ny=(z>>2)&1;
    if(ny===(prev^x)&&!((prev!==p)||(x!==bit)||(ny===next)))throw Error("invalid axiom");
   }
   C=res(C,R,oldLit);D.push(mismatch);
   if(JSON.stringify(C)!==JSON.stringify(canon([...D,newLit])))throw Error("chain mismatch");
   p=next;steps++;
  }
  if(p){const out=res(C,[-y(m)],y(m));
   if(JSON.stringify(out)!==JSON.stringify(canon(D)))throw Error("blocking");finals++;}
  assignments++;
 }
}
console.log({stats,projectionChecks,steps,finals,assignments});
~~~

## 9. Status and next target

PROVED WITH SCOPE: exponential flat affine cover lower bound and matching exponent upper bound; exact two-block selector-projection verification; shared 2-CNF and bounded-treewidth representation-relative completeness; parity projection selector; structured pair-source compact index; complementary parity small-width CNF obstruction.

CONDITIONAL: FSP/CO-FSP coverage with subcritical jointly charged exponents would imply P!=NP through the appropriate deterministic or co-nondeterministic diagonal. Not established: low-complexity indexed invariant/selector coverage for actual D_d or C_d, retained geometric exponent contraction, mandatory unrestricted resource transfer, or any barrier bypass. No full-history IDC/FCIC/RIDC coverage claimed. The next concrete experiment is a source-bound mixed affine/CNF invariant on a local cellular diagonal simulator: identify a uniform way to derive blocking clauses using indexed affine consequences and local nonlinear gates, then test whether the retained selector and proof-rank indices are small across all relevant inputs rather than only structured examples. If they are not, isolate the obstruction without attributing it to unrestricted SAT. No automation or root README changes; synthesis agent owns integration.

## References

1. S. R. Buss and R. Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity 24 (2015), 533–600. Full manuscript: https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf ; https://doi.org/10.1007/s00037-015-0104-9 .
2. R. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, SIAM J. Comput. 42 (2013), 1218–1244. Author version: https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf ; https://doi.org/10.1137/10080703X .
3. R. Williams, Nonuniform ACC Circuit Lower Bounds, JACM 61(1), 2014. https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf .
4. R. R. Williams, New Algorithms and Lower Bounds for Circuits With Linear Threshold Gates, Theory of Computing 14(17), 2018. https://theoryofcomputing.org/articles/v014a017/ .
5. H. Ren and R. Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, ECCC TR26-118, revision July 12, 2026. https://eccc.weizmann.ac.il/report/2026/118/ .
6. R. R. Williams, Simulating Time With Square-Root Space, STOC 2025. https://arxiv.org/abs/2502.17779 .
7. J. Cook and I. Mertz, Tree Evaluation is in Space O(log n log log n), SIAM J. Comput., 2025, including Appendix B. https://doi.org/10.1137/24M1690126 .
8. Y. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, Theorems 2,19 and Remark 20. https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html .
9. D. Sibgatullin and R. Williams, Fine-Grained P-Completeness, ECCC TR26-366, December 9, 2026. https://eccc.weizmann.ac.il/report/2026/366/ .
10. R. Dechter, Bucket Elimination: A Unifying Framework for Probabilistic Inference, UAI 1996, directional resolution section and induced-width bound. https://cse.sc.edu/~mgv/csce582sp20/Dechter_UAI96_bucket-elimination.pdf . Classical Davis–Putnam elimination supplies the exact projection operation; Section 4 above gives its proof.
