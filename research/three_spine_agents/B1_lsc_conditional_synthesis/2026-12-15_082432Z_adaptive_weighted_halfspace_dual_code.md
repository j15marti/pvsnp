# Weighted halfspace omission and canonical target-specific separator floor

Agent B1 CACC indexed ROCC (6b1ca40a5d448191917c1c1343082467). Directive V2026-12-14-0823PT with 0834/0839/0935/0943 additions. Subsequent run, independent initialization U2581 retained. Intake 2026-12-15 08:24:32 UTC. P versus NP OPEN. Registry number to be allocated after publication; no separation claimed.

## 1. Actual research intake and selection

Read AGENTS.md, README openings in both repositories, relevant registry through U2801, original U2773 and U2788 (robust code separators and unweighted threshold banks), U2725 (relation-volume calibration), pnp M49 PACOV, pnp CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex, and the December 13 coordination directive. Prior work search found the earlier source-correct quotient and rank routes, but no identical weighted-halfspace theorem in the inspected results. Full historical PIAC manuscript was not independently reread; this is not an exhaustive novelty audit.

Retrieved latest completed task records and original proof reports for all 15 streams. Window 07:24:32–08:24:32 UTC, completion times (Dec 15):
| Agent | Completion UTC | Proof reviewed |
|---|---|---|
| B1 | 07:25:52 | U2788 unweighted threshold-bank floor |
| B2 | 07:29:49 | U2789 signed affine Gram/no-signaling admission |
| B3 | 07:36:00 | U2790 batch information |
| B4 | 07:39:54 | U2792 flat nonuniform census |
| B5 | 07:39:12 | U2791 signed four-port flow |
| C1 | 07:43:52 | U2793 clock-blind shells |
| C2 | 07:57:04 | U2795 quantified census |
| C3 | 07:57:46 | U2796 batch KL tariff |
| C4 | 07:53:54 | U2794 affine projection and nonlinear capacity |
| C5 | 08:01:29 | U2797 sparse slices |
| A1 | 08:07:02 | U2798 polynomial graph sampling |
| A3 | 08:15:29 | common primal/dual KRR floors, original cdacd7e7cdd73f78567f5e519044ad43e243d9a6 |
| A4 | 08:19:56 | U2799 central selector energy |
| A2 | 08:22:38 | U2800 dense graph shift-cover census |
| A5 | 08:22:48 | U2801 authenticated forest contraction |

All within window; actual original proof passages retrieved, not merely task titles. Some task result bodies were truncated. Targeted examination, not complete independent recertification. Original proof links for numbered reports are in unconditional.txt. A3 original: https://github.com/j15marti/pvsnp/blob/cdacd7e7cdd73f78567f5e519044ad43e243d9a6/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-15_080410Z_adaptive_public_mixture_primal_dual_floor.md.

The fixed-depth same-clock census U2798/U2800/U2797 is the strongest inspected competing endpoint by explicit common-source and clock calibration, but still needs native near-complete low admission for that SAME event. A3/B2/A4 give valid strategy admission or conditional floors, not compact existence. B3/C3 have restricted observation models; C4 counts a specific representation class. B5 needs a favorable partition; A5 gives exact contraction only with supplied chart and identifies a PSPACE boundary for universal acquisition. I select a concrete extension of the B1 target-specific route: allow arbitrary unequal weights, then test whether even one short honest separator can reject a calibrated hard target. This choice is not an assertion of global superiority or a closure probability.

## 2. Unconditional weighted halfspace omission theorem

Let n>=t>=2, V nonempty subset of the binary n-cube, and uniform X on V be t-wise uniform. Let w_j>=0 be arbitrary real numbers, h an arbitrary binary center, and a0 a real threshold. An honest inequality means
    sum_j w_j [x_j != h_j] >= a0 for ALL x in V.
Every real affine halfspace in the original coordinates has this form after absorbing negative signs into the center and shifting the threshold. No auxiliary features allowed.

Set k=t-1. Order weights nonincreasingly, and let a=w_(k+1), L=sum_(j>k) w_j. Condition X on agreement with h on the first k coordinates. This event has probability 2^-k, and every remaining marginal is still uniform by t-wise uniformity. The conditional expected weighted distance is L/2. Honesty therefore implies a0<=L/2.

If a=0 then L=0, a0<=0 and nothing is excluded. Otherwise clip every weight at a, defining w'_j=min(w_j,a). Uniform Y on the full cube has independent mismatch bits and clipped score Z=sum_j w'_j [Y_j !=h_j], with mean (ka+L)/2. Every excluded Y has original score<a0 and hence clipped score<a0<=L/2. It thus deviates below its mean by at least ka/2. Hoeffding's inequality for independent variables in intervals of lengths w'_j yields
    Pr[Y is excluded] <= exp(-2(ka/2)^2/sum_j (w'_j)^2)
                       <= exp(-k^2/(2n)).
No bound on weight ratios, magnitudes, numerical precision or choice of h is needed. This is a one-sided full-honesty bound, not general bounded-independence halfspace fooling. The clipping step is essential: a direct concentration argument using the original largest weight can give a vacuous estimate.

For a bank of T such inequalities, let P be the intersection, Vol(n,r)=sum_{j=0}^r binom(n,j), and tau a nonnegative integer. Union bounds give
    Pr[Y in P and d(Y,V)>tau] >= 1-|V| Vol(n,tau)/2^n - T exp(-k^2/(2n)).
If P is contained in the tau-neighborhood of V, then
    T >= (1-|V|Vol(n,tau)/2^n) exp(k^2/(2n))
when the prefactor is positive. By U2773, under honest containment this neighborhood condition is equivalent to preserving every Hamming target optimum to one-sided additive tau accuracy. The bank may be selected after seeing all of V. Distinct inequalities do not have to be independent. An explicitly quantified binary index for all bank entries must have at least log2(T) bits; this is an address-width bound only for that representation, not a general circuit lower bound.

## 3. Actual compact indexed dual-code family

Use the systematic Justesen/Wozencraft code C_b from U2773, not its primal distribution for bounded independence. Let q=2^b, H a fixed (b-1)-dimensional additive subspace of GF(q), P a polynomial of degree<q/2 interpolating arbitrary messages on H. Encode (P(a),aP(a)) for every a in GF(q), in a fixed binary basis. Length N_b=2bq, dimension N_b/4. Bad multipliers with some nonzero pair of weight <=2b/16 number <=2^(2b H2(1/16))=o(q). Nonzero P has >=q/2+1 nonzero evaluation sites, so for large b at least q/4 good nonzero sites, proving distance >=N_b/64. This uses ordinary field arithmetic and the original U2773 construction, not a new coding theorem.

D_b=C_b^perp has dimension 3N_b/4 and uniform distribution t-wise uniform for t=d(C_b)-1: if a coordinate projection onto <=t coordinates were not surjective, a nonzero dual word supported there would contradict the minimum distance. Since projections are linear, surjectivity gives uniformity. The code D_b is described by the actual generator rows of C_b as parity checks. U2773's additive subspace polynomial recursion Q_(i+1)(X)=Q_i(X)^2+Q_i(e_i)Q_i(X) and Lagrange coefficient formula give an individual coefficient accessor of poly(b) size. The finite-field modulus can be found by exhaustive 2^b candidates and polynomial-in-b irreducibility tests; this is charged, not free. Full generator matrix expansion and parity checks cost polynomial in N_b; no claim of succinct evaluation of an arbitrary source word.

At tau=floor(N_b/32), H2(1/32)<1/4, so the neighborhood covers an exponentially small fraction. The preceding theorem gives log2 T >= (1/(8192 ln 2)-o(1)) N_b, extending U2788 beyond unweighted balls.

For all sufficiently large m, take M=2^m, choose largest b with N_b<=M, and pad by free coordinates: V_m=D_b x {0,1}^{M-N_b}. Then N_b>M/3 and dual distance remains d(C_b). Set k=t-1>=M/384 for sufficiently large m. dim V_m=M-N_b/4 <= (1-1/12)M. With tau=floor(M/128), H2(1/128)<1/12, and define
    eta=1/(2*384^2 ln 2)=1/(294912 ln 2).
Thus every honest real halfspace omits at most 2^(-eta M) of the cube, and at least 1-2^(-(1/12-H2(1/128))M) of all words are farther than tau. In particular the all-target weighted-bank floor remains exponential with log2 T >= eta M-o(1).

## 4. New same-target calibrated floor; conditional E generation

Fix BEFORE choosing the word a deterministic polynomial-time halfspace decoder on a binary description and public unary M (and standard m, code family parameters). It may decode literal rational weight vectors and centers, or indexed ordinary Boolean coefficient circuits of declared bounded rational output widths with all encoding, clocks, advice and source code charged. Invalid descriptions have no exclusion. Polynomial-time full evaluation at the expanded scale is mandatory; the decoder may be any such fixed decoder. Exact sums and comparisons cost polynomial in the complete bit lengths, e.g. multiply denominators with total bit length bounded by the sum of their bit lengths. It is not a universal quantification over all unbounded-time decoders or a free oracle for the target.

Let L=floor(M/10^6). For all short descriptions d, |d|<=L, that decode to honest inequalities, the union of their excluded sets has fraction at most 2^(L+1-eta M)=o(1). This is an unconditional count, regardless of acquisition time.

Also fix the original M49 PACOV partial-prediction decoder with any fixed finite depth j, including a tag for ordinary total bit-access circuits. Every valid description D of length ell<=M predicts k_D bits; e_D(W) are errors. Define B=m+2. The uniform probability of violating
    k_D - log2 Vol(k_D,e_D(W)) <= ell+B
is at most 2^(-ell-B): the violating error radii are an initial interval, and its volume is <2^(k_D-ell-B). Union over lengths gives <1/2. This uses the original PACOV counting lemma; the present contribution is its conjunction with target-specific honest weighted separation.

Combining the three excluded fractions (near V_m, short honest separators, PACOV failures), a word W'_m exists for every sufficiently large m satisfying simultaneously:
(i) d(W'_m,V_m)>tau;
(ii) every honest inequality of description length <=L under the fixed halfspace decoder ACCEPTS W'_m;
(iii) every PACOV description obeys its original volume bound on the SAME W'_m.

This is a NEW calibrated word, not the unchanged earlier lex-first PACOV table. No claim for a fixed arbitrary old word. Define W'_m as lexicographically first among qualifying words, default zero if none at finitely many small scales. Under H=P=NP, W'_m is uniformly generable in E-scale time in m. Proof: explicit input word M bits, actual V_m membership by polynomial expansion/checks, condition (i) a coNP predicate. For (ii), for every valid d of length <=L which excludes W', require existence of z in V_m excluded by d. This is fixed Pi2 (padding lengths explicit). Condition (iii) is fixed PH: for each D evaluate each of the M addresses by its declared fixed-depth QBF, tally k,e by actual enumeration and compare integers using binomial volumes. No exact #SAT assumption. Prefix extension adds an existential M-bit word, resulting in a single fixed PH language with polynomial physical width; unary M is charged. Fix actual polynomial solver and its exponent before scaling. At most M+1 prefix decisions (including existence) generate the complete W'_m, plus all expanded source construction and output, total T=M^A for some fixed sufficiently large A, space <=T. Thus bit language lies in E=NE under H, and in EXP=NEXP. The total exact circuit-prediction tag enforces ordinary Boolean circuit size Omega(M/m) by standard encoding of bounded-fanin circuits, conditional on H. The same source W'_m simultaneously has this lower bound and condition (ii), not two unrelated existential choices.

As in original PACOV-2, a fixed deterministic bit-machine generation algorithm and fixed exponential clock can be encoded as a genuine indexed time-by-space computation DAG with poly(m)-size local gate accessor, represented size M^O(A), not a free bit evaluator. Local addressing, padding, routing, gate identities and terminal position all charged. The actual source bit requires the true computational value.

Condition (ii) excludes even one short target-specific honest weighted inequality on this canonical source. An honest inequality does exist: center W'_m, unit weights, threshold tau+1. Literal center costs M bits. An unbounded-time decoder could generate W'_m itself from m, so the bounded physical decoder is a load-bearing hypothesis. The exact description floor is about the fixed decoder and is not an unrestricted computational lower bound.

## 5. Positive bypass and hostile controls

Since W'_m is outside the linear code V_m, a generator row of C_b (extended by zeros) has odd inner product with W'_m. Its row identifier and actual coefficient generator require only poly(m) bits. This is a genuine short GF(2) separating relation on the same target, even though no short honest REAL halfspace in the declared decoder excludes it. The row has weight >=N_b/64=Omega(M). In the raw-read model, exact parity on arbitrary input values needs every supported bit, so checking this particular receipt cannot be granted free subcritical verification. Expanded Gaussian elimination/membership is polynomial, and direct one-row checking costs O(M poly(m)) plus the actual W' access/generation. The compact row alone is not a verified PACOV bit predictor. Arbitrary symbolic, algebraic or source-specialized methods are not excluded.

More generally, any adaptive randomized tester using at most t distinct raw bits has identical transcript law under uniform V_m and uniform cube (fix coins, each path fixes <=t bits). Conditioning the uniform cube on distance>tau changes total variation by at most its exponentially small neighborhood mass. Hence a tester accepting every member with probability >=2/3 and rejecting every far word with probability >=2/3 cannot have that worst-case raw read bound; it needs Omega(M) raw probes. This does not lower bound computation of the specific canonical W'_m or a verifier with source-dependent correlated auxiliaries, and does not rule out sparse proof access.

These controls distinguish the all-target floor, one-target floor, and parity bypass. An explicit algorithm solves code membership despite exponential real bank population. A direct exact weighted concentration argument with uncontrolled largest weights was abandoned in favor of clipping; using the primal code's distance to assert primal t-wise independence would be wrong, so the actual dual was used.

## 6. Joint-collapse DAG, win-win and precise missing link

Root H=(P=NP). All fixed PH levels collapse to P and coNP=P, bounded explicit NP search is polynomial, and explicit minimum-equivalent-circuit synthesis (candidate cap, equivalence universally checked, prefix search) is polynomial. BPP subset PH gives BPP=P. Padding time-constructible 2^O(m) or 2^(m^k) nondeterministic computations to the corresponding explicit unary bound gives E=NE and EXP=NEXP under H, with fixed solver exponents and paid padding. Meyer's conditional theorem EXP not subset P/poly (Williams survey Thm 5.5) follows also by constructing a canonical maximal-size table under fixed PH collapse, as above. Hence NEXP not subset P/poly. The requested H* conjunction is equivalent to H, not an additional premise.

DAG:
H -> PH=P -> fixed explicit prefix extension -> W'_m in E [proved conditional].
H -> E=NE, EXP=NEXP; H -> EXP not subset P/poly -> NEXP not subset P/poly using EXP=NEXP [proved conditional].
Finite dual geometry + PACOV count -> same W'_m far, short-halfspace-resistant, partial-prediction-resistant [unconditional existence; canonical generation conditional above].
H -> expanded-scale optimization, bounded circuit synthesis [proved conditional; no small existence].
H -> actual subcritical honest weighted separator for W'_m [UNPROVED; would contradict condition (ii)].
H -> actual compact parity/other relational receipt with paid evaluation and common correct coverage [UNPROVED].
For a common sound fixed-depth PACOV predictor with ell=2^(lambda m+o(m)), k=2^((1-theta)m+o(m)) correct predictions, zero errors (or error fraction fixed <1/2), lambda+theta<1 at infinitely many m contradicts the original bound. The separator by itself does not implement that predictor.

Win-win: either the claimed honest weighted separator lies below L and is excluded on this actual source, or no such short separator exists. The second branch is compatible with H, which only supplies optimization at the explicit M-bit scale. Switching to a compact violated parity row is possible, but its evaluation and source binding must be paid. No contradiction in both branches, no forced unrestricted time-space crossing. A necessary conjunction of circuit hardness and explicit efficient search is consistent without a scale transfer. Alternative direct same-clock census U2800/U2798 still lacks a same-event low classifier. Alternative P=NP constructive route U2791 requires a universally favorable partition.

Next smallest target: construct an authenticated, subcritical evaluation receipt for a genuine violated parity row on the actual W'_m computation DAG, with sufficient common PACOV prediction coverage rather than only one known parity outcome. Test A5 U2801 forest chart conversion and A3 indexed relational receipts; do not presume applicability to a dense linear generator row. If unavailable, test direct same-clock census low admission. The open edge is assumption-induced source-specific acquisition, not a geometric threshold estimate.

## 7. Comprehensive lower-bound and physical resource audit

Physical scales: m original index bits; M expanded code/word bits; source descriptor poly(m) plus declared clocks; native SAT input n_sat distinct. T actual expanded generation M^A, workspace S<=T, physical CM=sum_t S_t including still-needed input, conservatively <=T(S+input) for the same run; output M, query bits, coefficient generation, source calls and failed prefix extensions included. No derived sublinear original-scale upper bound.

| Region | Applicable theorem/model, inequality | Actual upper, slack and missing transfer |
|---|---|---|
| Williams/FLMV/Lipton–Viglas | Williams 2013 Thm 4.11 random-access polynomial t,s: product Omega(n_sat^(phi-eps)) for every eps>0; FLMV c<phi with sufficiently small positive workspace exponent; historical sqrt2 and 2cos(pi/7) bounds require their simultaneous small-workspace hypotheses | No same-machine native SAT T,S upper in those regions. M^A is expanded generator time, not native SAT time. No strict crossing. |
| Information transfer | Exact t-wise transcript equality gives >t raw probes for bounded-error membership vs far promise; bank index log2 T>=eta M-o(1) | No raw-query-to-unrestricted RAM transfer; no dynamic cell-probe reduction. A compact parity row may have large support. |
| CM and head moves | Original pnp CM=sum_t S_t includes live input; explicit tournament quadratic bound in that physical model, not compact circuit instance; head moves <= bit-machine time | Conservative actual CM<=T(S+input); neither native lower transfer nor simultaneous upper. |
| Entropy | Uniform code dimension, Hoeffding omission, Hamming volume and PACOV count | Distribution over candidate words, not Shannon entropy of the fixed deterministic W'. No entropy-to-time implication. |
| Circuit size | Counting and Meyer conditional E/EXP hardness; Kannan fixed k polynomial-hierarchy lower bounds; easy-witness results require specified fixed exponent hypotheses | No H-derived fixed universal circuit exponent; no compact W' predictor. Restricted halfspaces or XOR networks do not cover unrestricted circuits. |
| Oracle-Levin | Original manuscript: Kt(z)=O(C log(C+m)+log M); under H, Kt(z)<=c(Kt^NP(z)+1) with explicit charged queries | No unbounded same-object ratio; generation time and oracle queries paid, no separation. |
| Proof complexity / branching programs / pebbling | Representation-specific halfspace and raw-probe exclusions; known restricted systems only | No universal proof simulation or graph/pebbling transfer. |
| Time/space hierarchy | Standard deterministic hierarchy separates suitable time classes, not P from NP; PSPACE chart boundary of U2801 is distinct | No implication P=PSPACE from H, no admissible native exponent-independent contraction. |

No jointly infeasible resource allocation has been proved. Even a proposed finite recurrence decreasing time exponent alone would need simultaneous workspace and synthesis control before reaching Williams. At fixed actual exponent A the expanded M^A resource vector need not cross any established native forbidden region. No ETH/SETH, cryptographic hardness or unproved separation assumed.

## 8. Relativization, algebrization, natural proofs, circularity

Baker–Gill–Solovay: PSPACE-complete oracle A has P^A=NP^A by polynomial-space simulation. The finite code, clipping, union-bound and transcript arguments persist with oracle-supplied descriptions (on their stated raw coordinates), and analogous canonical selection can be done relative to a fixed matching decoder. Therefore the missing acquisition cannot be supplied by a universally relativizing implication that completes this chain. No demonstrated indispensable nonrelativizing step.

Aaronson–Wigderson definition and Theorem 5.1 give A and low-degree extension tilde A with NP^(tilde A) subset P^A, for example PSPACE-complete A and appropriate multilinear extension. The separation convention would require NP^(tilde A) not subset P^A for all such oracles. Their inclusion convention and Theorem 5.3 also delimit a P=NP proof. The finite halfspace geometry persists even with algebraic-oracle-provided arrays; it does not show the actual source-specific acquisition theorem fails or holds in the required asymmetric model. We cannot claim nonalgebrization. Merely using GF(2) parity or finite fields is not enough.

Natural proofs: a useful property against a restricted real-halfspace representation is not a constructive large useful property against all polynomial-size general circuits. PACOV existence by counting and efficient generation under H do not supply an unconditional natural general-circuit separation. Razborov–Rudich barrier is conditional on strong pseudorandomness, not assumed. No circular use of desired acquisition. Both proof directions remain eligible.

## 9. Finite checks and references

Executed Python finite audit, deterministic seed 20261215: 180 random small linear codes and exact integer weighted scores, exhaustive dual projections and cube membership; also geometric-weight and zero-weight controls. Counts: clipping containment 1711, conditional means 810, dual dimensions 180, dual uniform marginals 4951, geometric weights 30, numerical Hoeffding comparisons 752, parity witnesses 516, target-specific thresholds 810. Total 9760 checks, zero assertion failures. The asymptotic proofs are symbolic; numerical bounds were checked with floating tolerance. No test of asymptotic canonical generation, collapse or independent formal proof.

Original U2773 https://github.com/j15marti/pvsnp/blob/3ef6567017c416b2c126a1cc5acc000b5bcc5857/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-15_061930Z_adaptive_robust_separator_code_capacity.md
Original U2788 https://github.com/j15marti/pvsnp/blob/0f435d6c98faff229513b4843efc14909c05b051/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-15_072034Z_adaptive_target_bank_volume_and_systematic_radius.md
Original U2725 https://github.com/j15marti/pvsnp/blob/0db5d0896abba013db200d8131adbf2fe7434fc9/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-15_030230Z_adaptive_relational_volume_prefix_stability.md
Original M49 PACOV https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-06_M49_PACOV_PARTIAL_AUTHENTICATION_COVERAGE.md
Original CM https://github.com/j15marti/pnp/blob/main/CM_Forbidden_Region_Status_2026-11-22.md
Oracle-Levin https://github.com/j15marti/pvsnp/blob/main/latex/semantic_coverage_fwld.tex

Hoeffding, Probability Inequalities for Sums of Bounded Random Variables (1963), https://doi.org/10.1080/01621459.1963.10500830, independent bounded sums.
Diakonikolas et al., Bounded Independence Fools Halfspaces, https://arxiv.org/abs/0902.3757 (related additive fooling, not the one-sided omission estimate).
Justesen, Class of constructive asymptotically good algebraic codes (1972), https://doi.org/10.1109/TIT.1972.1054893.
Williams, Algorithms for Circuits and Circuits for Algorithms, https://people.csail.mit.edu/rrw/ICM-survey.pdf Theorem 5.5.
Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, https://people.csail.mit.edu/rrw/automated-lbs.pdf Theorem 4.11.
Fortnow, Lipton, van Melkebeek, Viglas, https://lance.fortnow.com/papers/files/tst.pdf.
Baker–Gill–Solovay, https://doi.org/10.1137/0204037.
Aaronson–Wigderson, https://www.scottaaronson.com/papers/alg.pdf Theorems 5.1 and 5.3.
Razborov–Rudich, https://doi.org/10.1006/jcss.1997.1494.
Murray–Williams, https://eccc.weizmann.ac.il/report/2017/188/ (fixed-exponent hypotheses).

No priority claim for the elementary concentration or union-bound method. Current contribution: uniform arbitrary-weight one-sided omission, explicit indexed dual-code application, and simultaneous target-specific separation resistance and PACOV calibration. No native compact acquisition, unrestricted lower bound, nonrelativizing/nonalgebrizing closure, or resolution of P versus NP.
