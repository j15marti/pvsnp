# B3: Clause-parity normal form and indexed triangular admission

Directive V2026-12-14-0823PT, supplements 0834/0839/0935/0943. Subsequent run; prior independent initialization retained. B3 CAS directional gluing, 2026-12-15 UTC. P versus NP OPEN. New scoped finite normal form and certificate interface; conditional robust hard-family exclusion. No claim of literature priority, independent formal certification, or a separation.

## 1. Intake and choice

Read AGENTS.md, both repository README openings, unconditional index and selected corrections and originals U2184, U2260, U2271, U2807, U2828, U2540, U0584, U2858, December 13 unified diagnostic, original pnp CM_Forbidden_Region_Status_2026-11-22.md, and original Oracle-Levin proposition in pvsnp latex/semantic_coverage_fwld.tex. Targeted past-context retrieval and repository search for affine guard, join, backward pruning and prior proof certificates. U2540 already treats tree joins; do not rebrand that result. U0584 already supplies coefficient-wise XOR-DAG verification of state implications; reuse it here in a different satisfiability admission. Credit classical affine separation and Gaussian elimination. No exhaustive novelty search.

Actual mathematical proof passages inspected from the latest completed reports in all 15 streams at intake. UTC commit times December 15, all within the rolling 60-minute window 13:28:38–14:28:38. Link prefix https://github.com/j15marti/pvsnp/commit/ :
|Agent|UTC|Commit prefix|Content inspected|
|---|---|---|---|
|A1|14:25:35|4eef321f|Determinant-degree tariff, anchored verifier|
|A2|14:17:14|b75ac4cc|Implicit posterior strategy lists|
|A3|14:20:23|1722b054|Incompatible tensor layouts|
|A4|14:21:13|3e662e4b|Nonnegative native contour saturation|
|A5|14:22:30|462ae389|Crossing cancellation, near-planar counting|
|B1|14:26:18|fa443b91|Weighted posterior projection-density compiler|
|B2|14:27:48|2f6b3112|Cyclic sign matching, labeled coupling|
|B3|13:39:30|dbf0d78b|Ordered Helly gluing U2858|
|B4|13:37:59|4577cf28|Signed envelope and high-only scaling|
|B5|13:40:35|a24672e7|Honest transcript feature entropy|
|C1|13:53:31|2b0d1f01|Smooth hard core|
|C2|13:56:41|d0efd631|Clipped conditional correlation|
|C3|13:51:25|9328e91e|Postselected information product|
|C4|14:03:27|183f6379|Rational moments, flat-spectrum projection|
|C5|14:05:01|490dcefa|Indexed coupling budgets|

Targeted proof/counterexample inspection, not independent recertification of all claims. Some correction follow-ups located but not fully reviewed. Separate scheduled-result bodies and complete PIAC manuscript not independently obtained. U2807 remains shortest inspected conditional contradiction: sound nonempty subclock negative admission. B4 high-only scaling can remove the separate low-acquisition condition if its actual high caps and A>max(1,p beta) hold; high still unacquired. A1 rank verifier needs authentic source-to-rank construction; A2/B1/C2 local strategy compilers need actual posterior/correlation hypotheses; C5 coupling still needs compatible subrelation; A3/C4 need structure. CACC/UECC and PIAC fixed-exponent gaps and constructive planar exchange remain unresolved. This run attempts a direct replacement of local SAT tests in U2858 by a uniform algebraic certificate, then tests the strongest possible acquisition claim.

## 2. Clause-parity normal form (unconditional finite theorem)

Let F be a CNF on N ordered Boolean variables, with tautological clauses removed and duplicate literals merged; an empty clause makes F unsatisfiable. For each nonempty clause C on distinct variables J, let n_j=1 for a negated literal and 0 otherwise, so its literal truth is x_j XOR n_j and its unique falsifying tuple on J is n. Choose a nonempty I subset J and impose the parity equation

  XOR_{j in I} x_j = 1 XOR XOR_{j in I} n_j.

Every solution satisfies C. Conversely, let S be any nonempty affine flat contained in SAT(F). Its projection onto J is a nonempty affine flat not containing n. Write projection a+V; since n+a is outside V, some linear functional annihilates V and takes value 1 on n+a. Its nonempty support I gives exactly the displayed clause equation, satisfied throughout S. Choose one such equation per clause. Their common solution flat contains S and is contained in SAT(F).

Hence for satisfiable F,

  maximum dimension of an affine flat in SAT(F)
  = N - minimum rank(A) over consistent one-row-per-clause selections A x=b.

Proof: one direction follows from the normal form, the other from the dimension of a consistent linear system. For F with no clauses, empty row selection and rank zero. UNSAT iff no consistent selection exists. This is not a polynomial algorithm for minimizing rank: the choice of subsets and global consistency are essential. Under P=NP, an explicit unary rank-cap selection is NP (guess masks, perform Gaussian elimination), hence search and optimization at the fully expanded scale are polynomial. No compression guarantee follows.

Monotone CNF control: the dimension is exactly N-tau, where tau is the minimum hitting-set size of the clause supports. Any affine flat of dimension d has d coordinates forming an information set (projection onto all d coordinates is surjective). No full clause support can be inside this information set because the all-zero tuple on that support would violate the clause. Thus its complement hits every clause. Conversely pin a hitting set to one and leave other variables free. This yields a precise finite equivalence; not a general resource lower bound. Equality triangle x=y=z, previously a false negative of scalar directional gluing in every order, has rank-two chart x2=x1, x3=x1; every equality clause follows from these, without any pins. Large rank alone does not imply long description (copy chains).

## 3. Indexed triangular XOR certificate

Consider a fixed finite bit/record-indexed genuine CNF. Supply a single deterministic chart generator for the following records. Native ordered variable IDs and all proof IDs have charged finite address widths. Each active pivot i has augmented row (a_i,b_i), coefficient a_ii=1 and a_ij=0 for j>i. At most one row per native pivot, inactive IDs have no obligation. Each proof node is either zero, a reference to an active base row, or XOR of two strictly earlier proof nodes. The generator gives node headers and individual augmented coefficients. Each actual nonempty, nontautological clause has a nonempty selected literal subset and a root node claimed to be its parity row from section 2. All genuine clauses selectable. Tautologies may be skipped only after exact authentication; empty clauses reject.

Universal challenges check:
- pivot coefficient, strict upper zeros, bit/range and row metadata;
- node header, legality and earlier ranks, and each augmented coefficient (including RHS) against its declared rule;
- every actual clause, nonempty valid subset and root, and equality of every augmented coefficient to that exact selected parity row.

Repeated calls use one deterministic generator with identical source and arguments. Malformed records, overflow and timeouts reject; only non-real padding challenges may be inert. Source clause is genuinely decoded, not chosen by generator. No global consistency or rank oracle.

Soundness: ascending variable order solves all active rows simultaneously, assigning free variables arbitrarily; coefficient conditions ensure each pivot is uniquely determined by already assigned coordinates. Induction on proof-node order shows every proved row follows from the base system, including its RHS. Every clause has a parity equation implying it. Therefore the base system defines a nonempty affine subflat of genuine solutions. This avoids executing the possibly huge ascending solve during verification.

Finite completeness: any satisfying assignment yields singleton unit rows and each clause selects a true literal. More generally any affine solution flat gives an echelon basis with last nonzero pivot and XOR derivations for all selected clause rows; at most polynomial expanded proof records suffice. This asserts finite explicit completeness, not compact indexed completeness. Coefficients, RHS, masks, row and node count, routing, and evaluation costs are paid. Distinction from U0584: that result uses coefficient-wise row derivations for transition entailment; the present base is consistent by triangularity and each clause is directly admitted by one parity row. The clause selection normal form identifies exactly which affine solution flats this architecture can cover.

## 4. Same-source U2260 low interface (conditional application)

Keep unchanged U2184 Q1(m), M=m^(A+o(1)), first tape v length floor(m^delta), actual H=exists v forall u exists z R_H(m,v,u,z), caps Af<beta, A*kappa<delta, actual universal length M^alpha. The actual frozen tail R_H has the genuine ordinary indexed Cook-Levin CNF used in U2271, fixed polynomial virtual horizon, ordinary constant-width clause records, native IDs. No change of decision problem or code-dependent substitution.

One common c of M^(r+o(1)) physical bits before u describes the deterministic chart generator for every genuine u and each native challenge. Fixed polynomial virtual count bound gives O(log M) address width (pay full widths if larger). Charge setup, source decoding, scanning c/v/u as needed, all local queries, row metadata, clause mask, coefficient output, malformed branches and timeouts by M^(g+o(1)); absorb all setup in g. No full tableau expansion, no SAT oracle. For bounded clause width each branch uses a constant number of chart calls plus polylog address work. For growing widths charge actual output/loops. Universal challenge has width M^(alpha+o(1))+polylog M. Direct K=1 U2260 portfolio gives

  q=max(r,alpha,g), e=max(delta,A q).

Unlike U2858, there is no local SAT exponent p*d or joined-block multiplicity eta. The one-sided admission is sound for EVERY generator, not only a genuine witness. Coverage requires one c per winning v working for all u, not forall u exists c. With q<1 and actual high caps, the existing diagonal progression gives D'<=H<=1-D', so the genuine Q1 is FALSE and either H misses it or every winning v lacks a covered chart. The implication is proved, but collapse has not supplied the actual H or the common chart. No numerical cap is claimed attained. This also cannot replace the source-specific negative admission of U2807 by an arbitrary easy CNF.

## 5. Hostile tests: chart verification vs acquisition

5a. Succinct copy recurrence, unconditional control. A source circuit f maps a-bit configurations to a-bit configurations, h maps to a bit, and binary T specifies a horizon. Encode x_(0,c)=h(c) and x_(t,c)=x_(t-1,f(c)). Triangular rows are the native equalities and initial units, indexed by t,c. Their coefficient and clause-root charts are polynomial-time in compact source length, even though the value x_(T,c0)=h(f^T(c0)) is PSPACE-complete: iterate with polynomial workspace; hardness follows from absorbing halting configurations of a fixed deterministic polynomial-space decider, with 2^poly(n) time bound. Chronological variable order ensures triangularity. No output pin in this easy-chart control.

Add the terminal unit x_(T,c0)=1. Under P=NP, a universal polynomial-size ordinary chart for every positive instance of this succinct family would imply P=PSPACE: existential chart and universal local challenge admission is fixed Sigma2 on the unary cap, then collapse. Conversely P=PSPACE supplies all bits via iteration and a uniform singleton unit chart for positive instances. Credit analogous history chart boundary U2828; no claim PSPACE differs from P. This illustrates the difference between proving the recurrence consistent and proving its required endpoint.

5b. Stronger conditional hard-family exclusion on an actual deterministic tableau. Assume H0=P=NP. At input length m put Ntab=2^m, s=floor(2^(0.9m)). Count ordinary bounded-fan-in circuits of <=s gates: <=2^O(s log(s+m))=2^o(Ntab). Each Hamming ball of radius floor(Ntab/4) has size <=2^(H2(1/4) Ntab), H2(1/4)<1. Thus tables farther than Ntab/4 from every such circuit exist for all sufficiently large m. Choose lex-first table with that property. Prefix feasibility is fixed Sigma2 at physical scale Ntab: existential table completion, universal padded legal candidate code, deterministically evaluate all 2^m inputs and count disagreements. Invalid codes treated inert; exact arithmetic, full explicit table and circuit code and iteration costs polynomial Ntab. Under H0 one fixed solver and prefix-selection routine gives a uniform E language L whose table is robustly hard. This is the usual conditional counting/optimization idea related to Meyer, strengthened here only as a calibration for the chart test; no claim of original hardness technique.

Fix the actual deterministic E machine for L before selecting chart scales. For each m-bit x take genuine deterministic computation tableau F_(m,x) with padded 2^O(m) clock and bounded-width actual transition constraints. Ordinary finite-radius TM simulation, initialization x, eventual decision returned to designated cell and absorbing halt can be encoded by standard local CNF clauses; native time/cell/track IDs O(m) bits and each clause decoded in poly(m) time from x and address. Fixed source size at most 2^O(m). The terminal accepting unit gives SAT iff L(x)=1.

For a fixed ordinary chart representation and deterministic polynomial-time local verifier at complete physical size m+B (e.g. bounded fan-in circuit generators with complete encoding <=B), define A(x,1^B) by existence of a legal chart, universal local challenge. This is a single uniform fixed Sigma2 language, sound A<=L, even allowing DIFFERENT charts for every x. Under H0 fix its ordinary polynomial-time decider and circuitization; for some finite a and constant, each length m and fixed B has an ordinary Boolean circuit for A of size O((m+B+2)^a), hardwiring unary cap. Now choose eta>0 with a eta<0.9 and set B=2^floor(eta m). Eventually circuit size <s. Therefore the table for A disagrees with L on >Ntab/4 inputs, all false negatives by soundness. Consequently

  more than 2^m/4 accepting inputs x lack ANY admitted chart of this cap.

This conditional statement is on the SAME canonical hard L and its actual accepting tableaux. It does not use distinct existential witnesses or a free oracle. It excludes generic subexponential-chart acquisition under collapse for some ordinary deterministic tableaux. It does not show these are the fixed U2184 R_H, and does not give P!=NP. Indeed the no-chart branch is compatible with the hard E consequence of H0. Do not use the robust hard table itself as an U2807 negative source: it can be printed in polynomial time in its expanded length n=Ntab, so lies in the clock-positive range for W(n)=2^(n^gamma), as U2850 explains.

## 6. Joint consequence DAG and win-win audit

H0 => PH=P, coNP=P, fixed-PH search/optimization and BPP=P (fixed level containment). Padding fixed exponential nondeterministic times to explicit unary lengths and paying simulation/witness search gives E=NE and EXP=NEXP. Section 5b constructs E not subset P/poly under H0, implying Meyer's conditional EXP not subset P/poly and by EXP=NEXP also NEXP not subset P/poly. Thus all five H* consequences are established under H0 and used at their proper scales; not additional assumptions. No exact #P, PSPACE collapse or growing PH collapse inferred.

DAG:
H0 -> H* -> fixed-PH chart admission [proved under H0].
H* -> robust hard E source -> same actual tableau cap-exclusion [proved under H0].
H* -> actual complete high H within Af<beta and A*kappa<delta [OPEN].
H* -> one covered winning root, common c before u, q<1 [OPEN].
Both last branches + section 4 -> U2260 contradiction [proved implication].
Alternative H* + sound nonempty subclock negative admission -> U2807 contradiction [proved implication, acquisition OPEN].
B4 high-only bypass can remove chart acquisition if actual high caps attained and its scale condition holds [conditional; high acquisition OPEN].

Exhaustive branch on actual common chart: if available and actual H complete within caps, contradiction; if absent, no contradiction. Section 5b proves absence for some other actual deterministic tableaux under H0, so generic chart compression cannot close the missing edge. Attempted backward feasibility by explicit elimination (Dechter induced width) pays potentially full intermediate support and growing virtual work; ordered small local widths alone not enough. A5 counting and A3 incompatible layouts further prevent assuming small global chart. No genuine complementary crossing. Next target: actual source-specific high acquisition (B4 high-only / A1 anchored rank with authentic source and strict original scale), or a parity chart for the ACTUAL R_H with fixed c, all u, g<1 and r<1; no further generic chart lower bounds unless they constrain that actual source.

## 7. Resource ledger and barrier audit

Resource vector for one branch in section 4: time and writable workspace <=M^(q+o(1)), conservative cumulative work-memory <=M^(2q+o(1)), charged sequential head movement <=time in bit model, actual chart physical bits M^(r+o(1)), source/read/reply bits and proof addresses charged within g. Virtual CNF is not resident. No claim of ordinary deterministic explicit SAT algorithm with these exponents.
|Region|Established hypothesis/inequality|Current applicability|
|---|---|---|
|Williams Thm 4.11|Explicit SAT random-access model, polynomial T,S: TS=Omega(N^(phi-eps)) for each fixed eps>0|Chart is alternating branch, different physical scale; no strict crossing. H allows arbitrary fixed exponent.|
|FLMV / Lipton-Viglas|For each c<phi in relevant range some positive d excludes simultaneous SAT T=N^c,S=N^d; historical sqrt2 small-space threshold|No matched explicit deterministic machine. Subpoly-space 2cos(pi/7) is distinct from general product theorem.|
|Information transfer / communication / cell probe|U2841 separated inputs, U2850 masked extension/query, rank constraints in their models|No compulsory independent cut, bounded-query or cell-probe simulation for actual R_H. Rank is not communication automatically.|
|CM / head moves|Original CM=sum_t live S_t, physical input included in stated residence model; explicit OR-AND family Omega(N^2)|Chart virtual source not resident; work-CM bound cannot be compared to physical-input CM. No matched head-move lower bound.|
|Entropy|Affine dimension / Shannon source entropy distinct from description length|Copy recurrence can have large rank and short description; no compulsory information acquisition or physical energy transfer.|
|Circuit size|Counting and robust hard E construction under H; Kannan fixed polynomial-size exclusion at fixed PH level; algorithms-to-lower-bounds under restricted circuit models|Matched chart decision circuit contradiction only with coverage in section 5b. No fixed-exponent unrestricted compiler.|
|Oracle-Levin squeeze|Under H, charged explicit NP queries yield Kt(z)<=c(Kt^NP(z)+1); fixed simulator and same output|No unbounded ratio proved. Native positive hard table does not yield a negative admission.|
|Proof complexity / branching programs / pebbling|Restricted proof systems, width and graph layouts have scoped lower bounds|No mandatory representation for unrestricted SAT. Chart verification alone cannot bound proof acquisition.|
|Time hierarchy|P != EXP unconditional; PSPACE control cannot be used as such|Actual robust E hardness conditional, no uniform polynomial solver for E deduced.|

Ordinary oracle audit: finite affine separation and triangular proof checks hold for explicitly supplied ordinary finite CNFs independently of computational model. Under arbitrary oracle A, a PSPACE-complete A gives P^A=NP^A, and BGS also gives an oracle separation. An oracle gate of growing arity need not have a polynomial bounded-width ordinary explicit CNF; replacing it by an authentic ordinary local tableau would require a separate simulation. Finite theorem alone does not provide it. No indispensable nonrelativizing acquisition proved.

Algebraic oracle audit: Aaronson-Wigderson Thm 5.1 gives A,tilde A with NP^{tilde A} subset P^A, Thm 5.3 gives A,tilde A with NP^A not subset P^{tilde A}; these are asymmetric extensions. GF(2) rows checking ordinary Boolean clauses do not establish either required oracle transfer. No nonalgebrizing step proved. Natural proofs: the chart property is a sufficient source-specific certificate, not a demonstrated large constructive property useful against all small general circuits. No cryptographic assumption. Circularity: do not infer compact chart from minimization or from desired q. No proof of either P=NP or P!=NP.

## 8. Finite tests executed

Exact maximum affine dimension vs minimum consistent clause-rank selection: 1,060 comparisons. Affine clause separation: 25,980. Monotone hitting-set equality: 438. Consistent row selection vs triangular solution: 171,304. Copy-path controls: 750. Honest indexed chart examples: 1,500; nonemptiness and implication: 1,500; single RHS tampering rejections: 1,500. Total 204,032 exact comparisons, zero discrepancies. Small explicit Boolean systems and copy controls, not independent formal certification or a test of asymptotic hard family acquisition. Analytical proof carries the universal claims; finite tests alone do not.

## 9. Sources and next target

Original project proofs (commit-pinned):
- U2184 https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3
- U2260 https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265
- U2271 https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd
- U2807 https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1
- U2858 https://github.com/j15marti/pvsnp/commit/dbf0d78b559c2b69b76f73c6d830e8a97d7afdae
- U2828 https://github.com/j15marti/pvsnp/commit/2408b31f32e9ee33e09d9f041aefb5d9a4c38deb
- U2540 https://github.com/j15marti/pvsnp/commit/1c39b47df9f8289ad121f5ab975daaa274366d05
- U0584 https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/indexed_history_agents/09_dependency_fast_forward/2026-12-10_2338Z_INDEXED_HYBRID_AFFINE_CLAUSE_TUBES.md

Primary literature searched: Williams, Algorithms for Circuits and Circuits for Algorithms, ICM 2014, Theorem 5.5 (conditional Meyer): https://people.csail.mit.edu/rrw/ICM-survey.pdf ; Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Theorem 4.11: https://people.csail.mit.edu/rrw/automated-lbs.pdf ; Fortnow-Lipton-van Melkebeek-Viglas, Time-space lower bounds for satisfiability; Baker-Gill-Solovay, https://doi.org/10.1137/0204037 ; Aaronson-Wigderson, https://www.scottaaronson.com/papers/alg.pdf (Thms 5.1,5.3); Dechter, Bucket Elimination: A Unifying Framework for Reasoning, induced-width bound; Papadimitriou-Yannakakis, A Note on Succinct Representations of Graphs; Murray-Williams, strong circuit lower bounds from weak algorithms (fixed-exponent/easy-witness caveats). Also searched affine normality and coding lemma literature; no novelty priority asserted. No inference from PCP, KRR or easy-witness alone to compact actual charts.

Decisive open edge is actual high admission, or source-specific common all-u chart acquisition with fully charged q<1, not generic affine normal form. Prioritize an authentic high-only rank/receipt construction before adding further restricted lower bounds. Independent verification and both barrier audits remain unclosed.
