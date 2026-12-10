# RIDC-4: Low-agreement anchor list decoding and robust semantic admission

December 10, 2026, 21:33 UTC. **Status:** unconditional resource-charged local list-correction theorem and conditional separation implications, not P versus NP closure. The coding ingredients are classical; the contribution is their explicit application to the compact-source IHD/FCIC and PMR/PACD frameworks with adversarially guessed advice and exact source authentication. Independent review remains pending.

## 1. Source intake and prior obligations

Fetched the current [root README](../../../README.md), blob c325dd6fb86699a06ab3e7ac1dacaf35737d9a72; [IHD manuscript](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842, and its identical actual [pnp source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex); [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex); [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f. Retrieved the actual contents of [RIDC-2](2026-12-10_1126PT_RIDC_CODE_DISTANCE_AND_BRANCHING_WIDTH.md), [RIDC-3](2026-12-10_2022Z_RIDC_ALL_ORDER_TENSOR_OBSTRUCTION.md), [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), [DLU-1](../10_circuit_hardness/2026-12-10_1945Z_DENSE_LENGTH_UNIVERSALITY_SEMANTIC_INDEX.md), [RMA-1](../12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md), and [PMR-1](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md); reviewed relevant passages rather than independently certifying every theorem.

Cross-read actual [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [RCA range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI charges witness search, the wrapper has a documented universal-coverage failure, and RCA requires fixed alternation and charged configuration access. AXIOM-LOCAL keyword search recovered IHD itself, not an independent AXIOM theorem. This is a targeted source intake, not an exhaustive repository audit.

Previous RIDC required 31/32 symbol agreement. RIDC-3 ruled out universal read-once tensor contraction, even with low-degree high agreement. FCIC-SU and DLU warn against recovering irrelevant output fields and imposing joint binary-length semantics. PMR supplies an exact local semantic refutation interface; RMA supplies gap-to-exact admission but no gap-generating universal certificate. Here we lower the required algebraic agreement to a vanishing fraction, while retaining deterministic exact admission. We also apply the same decoder to existential semantic certificate tables rather than unique histories.

## 2. Model and original unique-decoding control

Let h be a bit table addressed by m=O_d(log N) bits, padded by zeros. Set ell=ceil(log2(m+1)), r=2^ell, k=ceil(m/ell), D=k(r-1), and regard h as a table on [r]^k. Its tensor Lagrange extension P has individual degrees <r and total degree <=D. All field values are explicitly encoded in binary. A fixed total ordinary sequential decoder G(I,y) of description B and lookup time Q may have wrong field symbols. All auxiliary data and timeouts are charged.

For p>=8(D+1), the old promise Pr[G(y)=P(y)]>=31/32 suffices: for any target a, query a+tv for all t!=0 with uniform v in F_p^k. Each query is marginally uniform, expected errors <=(p-1)/32, and Markov gives failure probability <=1/8 for the threshold floor((p-1)/4). Since D+2 floor((p-1)/4)<p-1, unique Reed-Solomon decoding recovers the line polynomial on successful trials. Repeat O(k log p) times and fix one common list of directions by Hoeffding and a union bound over p^k points. The exact evaluation has polylogarithmic overhead when p=poly(m). The guessed direction list is not trusted: exact local history authentication rejects any corrupted resulting history. This argument remains valid without independent samples *within* a line.

## 3. The new low-agreement theorem (LAL-1)

Fix a rational 0<alpha<=1, with p a prime, n=p-1, and

    n >= 1024(D+1)/alpha^2.

Suppose G agrees with P on at least alpha of the entire F_p^k domain. Then there exists a single table of

    R = ceil(64 alpha^(-2) (k ceil(log2 p)+1))

anchors, each containing a field point z and one correct symbol P(z), such that a fixed deterministic algorithm recovers P(a) for EVERY a in F_p^k. The description and charged sequential lookup resources are bounded by

    B' <= B + O(R (k+1) log p + metadata),
    Q' <= (B+Q+1) poly(p,k,D,1/alpha,log p, metadata length).

The polynomial is uniform, of fixed degree, and does not depend on d or N. No complexity assumption or free oracle is used. The statement is existential about the anchors, not an efficient method to discover them.

### 3.1 Deterministic low-rate univariate list decoder

Given n distinct field positions and corresponding received values, list all f of degree <=D agreeing at >=alpha*n/2 of them. Put

    A = floor(alpha*n/8), J = ceil(16/alpha) <= 17/alpha.

Find a nonzero bivariate polynomial H(X,Y) of X-degree <=A and Y-degree <=J vanishing at all n received pairs. There are (A+1)(J+1)>2n coefficients and n homogeneous equations; Gaussian elimination over F_p is sufficient.

For any qualifying f, the univariate H(X,f(X)) has degree <=A+DJ <= (1/8+17/1024)alpha*n < alpha*n/2. It vanishes at >=alpha*n/2 points and hence identically. Thus Y-f(X) divides H in F_p[X,Y]. There can be at most J distinct such polynomials, by degree in Y over F_p(X).

For completeness, a deterministic polynomial-time way to find those polynomial roots over these small fields does not require a randomized factorization black box. Normalize H by dividing by the largest common X power. At recursion level j, enumerate every field root c of the nonzero polynomial H(0,Y); substitute Y=c+XZ, divide the result by its largest common X power, and append c as the next coefficient. Stop after D+1 coefficients, retain only candidates satisfying the original polynomial identity and agreement threshold. The substitution of a nonzero polynomial remains nonzero. If c has multiplicity mu in H(0,Y), the coefficient of X^mu Z^mu after substitution is nonzero; the minimum X power v is <=mu, and each monomial in the substitution has X-degree at least its Z-degree. The normalized child therefore has specialization degree <=v<=mu. Summing over children gives total specialization degree <=the parent's. Nonzero constant specializations have no descendants. Across each level the number of live prefixes is <=J (including the final newly produced children), and degrees grow at most polynomially in A,J,D. Every actual polynomial root follows a branch because the next coefficient must be a root of the current specialization. Direct verification of terminal candidates removes false branches. Enumerating p possible field values per node and dense coefficient arithmetic costs polynomial in p,D,J. Sequential Turing-tape implementation with straightforward scans remains polynomial in these parameters. This is a simple coefficient-recursion version of classical Roth-Ruckenstein root extraction, sufficient for exponent accounting.

### 3.2 Anchor disambiguation without assuming line independence

Fix an arbitrary target a. Draw z uniformly from F_p^k. If z=a, return the stored correct symbol. Otherwise let L be the affine line through a and z. Normalize its direction w so its first nonzero coordinate equals 1. Thus each line has a fixed parametrization a+tw independent of which of its non-target points was chosen as anchor. Query G at all n positions t!=0. Use Section 3.1 to list qualifying univariate polynomials.

Conditioned on z!=a, lines through a are uniformly distributed, and z is a uniformly chosen non-target point of that line. The mean fraction of correct received symbols on a random such line is at least

    (alpha*p^k-1)/(p^k-1) >= alpha-1/n.

Since 1/n <= alpha/1024, this is >0.99 alpha. If g denotes the fraction of lines with agreement >=alpha/2, then the mean is <=g+(1-g)alpha/2. Consequently g>=alpha/3. On every such good line the true restriction f_L is in the list.

Crucially the list depends only on L and the entire received word, not on the choice of anchor within L. For any false polynomial in the list, the difference from f_L has degree <=D and is nonzero; it can match the known correct anchor symbol at no more than D positions. Conditional on each line, by the union bound the chance that ANY false list polynomial matches the anchor is <=JD/n <=17 alpha/1024 <alpha/32. This remains true on bad lines where the true polynomial is absent.

Select a polynomial only if exactly one member of the list matches the anchor's stored value. Return its value at t=0; otherwise abstain. The probability of a correct vote (conditional on z!=a) is >=alpha/3-alpha/32. The probability of an incorrect vote is <=alpha/32. Thus, assigning scores +1 for correct, -1 for wrong, and 0 for abstention, the expectation is >=alpha/3-2alpha/32 >alpha/4. Including z=a only increases this lower bound.

### 3.3 One global list; exact deterministic correction

Choose R anchors independently uniformly and store their true symbols. For each fixed a, Hoeffding for independent scores in [-1,1] bounds the probability that correct votes do not strictly outnumber the total wrong votes by

    exp(-R alpha^2/32).

A union bound over all p^k targets with the displayed R is strictly below 1. Thus a single anchor list works simultaneously everywhere; output the plurality field symbol among nonabstentions with a deterministic fallback for ties. No random coins remain at evaluation time. All anchors and their symbols are included in B', and lookup pays R repeated scans, field computation and G calls. Even a sequential machine can copy or rescan I once per invocation, not once per represented history cell. The procedure never needs to evaluate P from its exponentially long table at query time. Existence of correct stored symbols is mathematical, not a claim of fast acquisition. This proves LAL-1.

## 4. Exact compact-source IHD corollary: LAL-FCIC

Choose, for example, alpha=(m+1)^(-K) for any fixed positive integer K and the least prime p with p-1>=1024(D+1)/alpha^2. Bertrand's postulate and trial division give p=poly_K(m) and a uniform polynomial-in-m construction. Field-address length k log p=O_K(m), so the domain remains polynomial in N for fixed d,K. The extra certificate bits and query overhead are polylogarithmic in N. Thus any subpolynomial B,Q approximate evaluator at agreement 1/(m+1)^K gives a subpolynomial exact history index, not merely a correct answer on most original addresses.

More generally if alpha^(-1)=N^{o(1)} along the relevant sequence, then p=N^{o(1)} is sufficient, k log p is at most polylogarithmic in N (not necessarily O(log N)), and all overheads remain N^{o(1)}. Parameters may be included in the guessed index using an ordinary fixed decoder and fixed positive rational time/length caps. No claim of a uniform rate of convergence over families is necessary.

**Conditional theorem.** On the exact output-preserving D_3 of IHD, suppose that for every eventually accepting fixed prefix i, infinitely many increasing N admit G as above with B,Q,1/alpha=N^{o(1)} on that sequence, using the corresponding larger field. Then P != NP.

Proof: assume P=NP and choose a fixed nondeterminism-elimination exponent gamma for the unary-clock multitape model, or a model-matched quasilinear Cook-Levin SAT exponent c with slack. Fix a positive rational a with gamma^2 a<2. The decoder receives compact source (N,i), not the explicit N-bit input preceding the index; the admission machine scans the input once. Only guess indices whose description and every lookup fit the fixed clock N^a. For each guessed approximate evaluator and arbitrary anchor list, universally challenge a cell/time/field of the resulting *decoded* history. Malformed parameters, illegal symbols, out-of-range coordinates and timeout are rejected. Verify initial configuration, every local transition including the control/head updates, and accepting final state. By induction on the padded time coordinate, acceptance of all exact checks implies the true accepting history; even malicious anchors cannot bypass this. The approximation promise itself is not verified or used for soundness. It supplies completeness only. Quasilinear nondeterministic-clock elimination first removes the violation guess, then the outer certificate guess. The resulting deterministic time is N^(max(1,gamma^2 a)+o(1))<N^2 eventually. The fixed-prefix diagonal selects a single eventual accepting prefix with no such index at all sufficiently large lengths. The assumed subpolynomial resources, including correction, fit the chosen fixed caps infinitely often on that prefix, contradiction.

For variable d, the same argument preserves the exponent o(d) and the IHD/IDC bound, provided the approximation parameters' overhead has that exponent on the *same* lengths and decoder. For every fixed K and positive beta below the conditional diagonal threshold, with slack, a corresponding diagonal family also has an almost-everywhere lower bound against approximators of description and query exponent beta even at the vanishing agreement alpha. This is a worst-case-to-average-case transfer, conditional on the SAT assumption used to obtain the history-hard family. It does not assert an unconditional general circuit lower bound.

**Interpretation:** for the inverse-polylogarithmic agreement regime, small approximate evaluators over the enlarged field and small exact evaluators of that SAME extension are equivalent at the exponent level. The forward implication is LAL-1 applied to all field points; the reverse is trivial. It is not an equivalence with small Boolean grid evaluators alone, nor with exact evaluation over a DIFFERENT smaller field. Weighted interpolation may still be expensive. FCIC-SU's E-wide circuit-easiness obstacle survives for full output preservation.

## 5. The semantic alternative: LAL-PMR

PMR-1 uses a finite virtual record table describing a Boolean-quotient Nullstellensatz identity and a shared equal-monomial mate involution leaving one constant occurrence unmatched. Its source-bound exact checker is an existential table followed by universal local challenges, with bounded-degree record access and the stated polynomial-size virtual record horizon. The source formula is the actual PACD co-source accepting-computation CNF. This is an existential relational witness, not necessarily unique and not the computation history.

Serialize any genuinely valid PMR certificate table (multipliers, occurrence metadata, mate pointers, and distinguished index) into one padded bit table indexed by O_d(log N) bits, including public or guessed bounded horizon metadata. Define its polynomial extension as above. Assume there exists an approximate evaluator agreeing on an alpha fraction of that extension for **some one valid table**. Guess one evaluator, one common anchor list, and bounded metadata. Decode all record bits by LAL-1. Apply the original PMR local checks, including source monomial labels and exact mate involution. If every challenge passes, the resulting records give the contradiction identity, regardless of the actual accuracy of the guessed approximation. No independent correct anchor oracle or consistent per-query choice is allowed. An approximate table that cannot be globally decoded into a valid PMR certificate supplies no completeness guarantee.

The charged deterministic local-matrix time becomes

    soft-O_d(M + (B+Q+1) poly(p,k,D,1/alpha,log p) + source-access cost),

where M=N on the explicit PACD source. Reading a polylog-sized record multiplies only by a polylog factor. For alpha inverse polylog, p polylog, fixed d, and the locally accessible source of PMR-1, the resource exponent is unchanged. Even though the exact PMR table is only existential, the anchor existence proof is applied to the single chosen table, not to a separately selected witness per challenged address.

**Conditional corollary (LAL-CO-PMR).** If for an unbounded set of d the required PMR coverage holds with approximate evaluators of charged exponent a_d=o(d), alpha inverse polylog, and all but a vanishing fraction of accepted inputs covered at infinitely many common lengths as in PMR-1C, then NP != coNP. Under NP=coNP, remove only the universal block using the fixed exponent gamma, retain the existential guess, and obtain a sound nondeterministic admission of time N^(gamma a_d+o(1)). Choose fixed d with gamma a_d<d-1. PACD's missed positive-density cylinder contradicts coverage. This proves the implication but not coverage. In particular, the easy accessible odd-charge Tseitin example of PMR-1 does not imply any such coverage on general ordinary-machine tableaux.

The advantage of this formulation is that weak average-case approximation of a semantic proof table suffices, without recovering irrelevant output tapes. It does not yet provide a way to find such a table. RMA-1 is a complementary conversion for a statistically sound verifier; neither conversion turns arbitrary sampling into sound refutation or creates a missing proof.

## 6. Hostile controls and scope

1. Raw Boolean table agreement does not imply local correction: two tables differing at one address agree on all but a 1/L fraction, and the same approximate table can be used for both. For arbitrary source tables there is no uniform inference of the missing bit without additional information. The low-degree code and its list-size guarantee are essential.
2. A constant field-symbol guess achieves at least 1/p agreement for every P by pigeonhole. No useful general local reconstruction conclusion follows from that baseline with small advice (counting arbitrary bit tables gives 2^L possible messages). Our threshold p-1>=1024(D+1)/alpha^2 is essential to the proof and does not permit alpha=1/p. We do not claim near-random symbol agreement suffices.
3. Taking p polynomial in N rather than subpolynomial can consume the entire diagonal budget. Every line is explicitly read, list-decoding uses polynomial-in-p operations, and R is charged. No exponent bound follows if alpha^-1 is polynomial with an uncontrolled exponent. The 2026 capacity results cited below do not authorize ignoring field construction or decoding time.
4. Bounded-degree read-once tensor exactness from RIDC-3 at 31/32 does not transfer as stated to low agreement. Schwartz-Zippel only forces equality when agreement exceeds the difference degree divided by p. This new theorem does not establish small tensor width or claim its obstruction for arbitrary high-degree approximators. For any *restricted* representation class, local correction may leave that class.
5. Exact source binding is separate from coding. A guessed constant polynomial could agree perfectly with a false table; the local transition or PMR checker, not coding theory, excludes false acceptances. This also prevents circularly trusting the verifier's own soundness.
6. All finite field arithmetic, query traversals, anchor bits, temporary lists and evaluation scans are charged on ordinary fixed-tape machines. Space is at most the charged runtime up to constants; cumulative memory can conservatively be bounded by its square. No separate sublinear-space or CM theorem is claimed. No systematic-probe lower bound is transferred to an unrestricted algorithm. The proof uses explicit finite field algebra, but no nonrelativizing or nonalgebrizing coverage theorem has been obtained.

## 7. Finite control and reproducibility

Executed a deterministic finite test of the coefficient-recursion root enumeration in F_7, degree cap D=2, using 180 nonzero constructed bivariate polynomials, some with repeated linear-in-Y factors, a nonsquare quadratic Y^2-3, and a factor X^2+2X. Compared the exact returned roots against all 7^3 degree-at-most-two candidates per polynomial (61,740 polynomial-identity checks). No discrepancies; maximum observed live prefix count was 5. This checks the root extraction subroutine, not the asymptotic resource theorem or the existence of approximators. The interpolation, anchor and union-bound claims have the separate analytic proofs above. Reproduce the finite test using the algorithm in Section 3.1 and this generator:

    seed=15
    next(n): seed=(1664525*seed+1013904223) mod 2^32; return seed mod n
    for i=0,...,179:
       H=1
       j=1+next(5)
       repeat j times:
          f=next(7)+next(7)*X+next(7)*X^2
          H=H*(Y-f)
          if next(3)==0: H=H*(Y-f)
       if i mod 2==1: H=H*(Y^2-3)
       if i mod 3==0: H=H*(X^2+2*X)
       compare coefficient-recursion roots with all 343 explicit candidates

A finite control cannot confirm universal compression.

## 8. Primary literature and next target

- M. Sudan, Decoding of Reed Solomon Codes beyond the Error-Correction Bound, Journal of Complexity 13 (1997), 180-193, https://doi.org/10.1006/JCOM.1997.0439. The classical interpolation algorithm lists polynomials at agreement on the order of sqrt(nD).
- V. Guruswami and M. Sudan, Improved decoding of Reed-Solomon and algebraic-geometric codes, ECCC TR98-043, https://eccc.weizmann.ac.il/eccc-reports/1998/TR98-043/index.html. Improved list decoding; our constants are deliberately far from optimal.
- R. Roth and G. Ruckenstein, Efficient decoding of Reed-Solomon codes beyond half the minimum distance, IEEE TIT 46 (2000), 246-257, https://doi.org/10.1109/18.817522. Coefficient-root reconstruction background.
- M. Sudan, L. Trevisan and S. Vadhan, Pseudorandom generators without the XOR Lemma, journal manuscript May 18, 2000, https://people.csail.mit.edu/madhu/papers/1999/stv-journ.pdf. Classical multivariate local list decoding and hardness amplification; the present anchor construction is a deliberately simple, resource-explicit application rather than a novelty claim for local list decoding.
- S. Chatterjee, P. Harsha and M. Kumar, Deterministic list decoding of Reed-Solomon codes, ECCC TR25-170 revision March 25, 2026, https://eccc.weizmann.ac.il/report/2025/170/. Deterministic list decoding from sqrt((k-1)n) agreement in time polynomial in n and log field size; our proof needs only polynomial in the small field size and derives that independently.
- J. Brakensiek, Y. Chen, A. Putterman, Z. Zhang and K. Zheng, Algorithmic List Decoding of Reed-Solomon Codes up to Capacity, ECCC TR26-164 revision September 5, 2026, https://eccc.weizmann.ac.il/report/2026/164/. Deterministic prime-field decoding approaching capacity for constant rates on arbitrary evaluation sets. F. G. Jeronimo, Algorithmic List Decoding at Capacity and Optimal Proximity Gaps for Reed-Solomon Codes, ECCC TR26-169, September 6, 2026, https://eccc.weizmann.ac.il/report/2026/169/. Both are useful future directions; no varying-rate theorem or improved IHD exponent is inferred merely from their abstracts. The proof above is self-contained in the needed low-rate regime.

**Next concrete target:** test whether source-derived grouped cancellation identities in PMR admit low-agreement evaluators without materializing their full multiplier or mate table. Look for a constructive evaluator for one nontrivial nonlinear tableau block, verify all mate/source constraints, and track coverage on the actual PACD source rather than solver-selected examples. Full-history LAL-FCIC can be retained as a fallback but its circuit-hardness obstacle remains. The new agreement threshold weakens the *form* of the required witness but does not prove its existence; for fixed coding parameters it is equivalent to exact extension evaluability at the exponent level. No general compression, nonrelativizing closure, or P versus NP resolution is claimed.

Root README and other tracks left unchanged.
