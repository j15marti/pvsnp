# AARC-1: Adaptive affine-rank calibration and the limits of projected feasibility

December 11, 2026, 02:42 UTC (December 10 Pacific), circuit-hardness track.

**Status:** proved finite adaptive linear-query calibration, a deterministic conditional-description reconstruction lemma, and a counterexample to canonical minimality from all proper linear projections. Conditional compact-source exponent inequalities and a new sufficient separation contract are established for the specified models. The coverage premise, unrestricted transfer, and P versus NP remain open. No priority claim for affine decision trees or counting, and no independent referee certification.

## 1. Actual source intake

Retrieved the current [root README](../../../README.md), observed blob c0b6aded66e95af422ba651ae320c786c733c28d; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842, identical to the actual [pnp original](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex); [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f. Reviewed the relevant definitions, local history checks, fixed-prefix diagonalization, circuit characterization, systematic parity and cut-accounting sections. The exact-history verifier needs every transition bound to the actual source; an information predictor is not itself such a verifier.

Read actual [AFC-1](2026-12-11_0142Z_ADAPTIVE_FRESH_BIT_CALIBRATION.md), 601100b0eaf90cec868adade486a7b38472e9113, and [MPRC-1](2026-12-10_2345Z_MATROID_PACKED_RELATIONAL_COVERAGE.md), ac8e09e65e10dea34f65481734a027c603e556ef. AFC permits adaptive coordinate disclosure; MPRC handles static dense parity rows with a dependency-packing parameter. This report combines the two in a stronger online model. It counts rank increase, not total parity query count or total algebraic identity count.

Read actual [RRQ](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0133Z_reverse_rank_quotient_interpolation.md), b04cc07c717b06fbfdc3dec7c4def6785747de8b; [SPR](../../time_indexing_agents/05_magnification_witnesses/2026-12-11_0053Z_seeded_prefix_refutation.md), e662ebf7000d7b3e6b36834f857275c6443bcee0; [PMR](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), 15e7a5eec90215245c27ead2222b0a80256c7e9a; [AMFA](../08_robust_algebraic/2026-12-11_0127Z_RIDC_AFFINE_MARGINAL_FLOW_ADMISSION.md), 9bdb4af7d32c9c30737dab1cd4f3e900ad82c378; [RPI](../07_fixed_clock/2026-12-11_0118Z_RUN_POWER_INVARIANT_EQUIVALENCE.md), d72c7d60e2284d11455093dd1e35cbdd839d6e74; and the new [AIPI](../../time_indexing_agents/06_proof_integration/2026-12-11_adversary_indexed_protocol_interpolation.md), 6562b653da53413bec4ca2bac8acfd7854bd3422, and [SMA](../12_synthesis_audit/2026-12-11_020935Z_SPECTRAL_MAJORANT_ADMISSION.md), 9f019bbaa5e4cc77cee4515cabac3031c20bfea9. RRQ eliminates dependent quotient columns in a quantified game, not information still unknown about a canonical table. AMFA and SMA authenticate specified exact or statistical semantic conditions; neither implies canonical table prediction. AIPI extracts a separator from an honest protocol and charges legal-prefix recovery. RPI shows that augmenting universal regular-invariant coverage with run powers inherits E-wide circuit easiness. These are pertinent source passages, not independent certification of all earlier proofs.

Cross-read actual pnp [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), fd1d0645bbf2f8bd45abc1e0637dcd414e31d16c, [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), e14759637cb21b97dbad63e8d835e5e6f9210311, [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), d9f60ff186acf96a2d438987202ba5f1709db120, [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI still needs one common input against a short-program portfolio; the double-wrapper contraction has a stated hostile near-parent residual; the range-avoidance construction pays explicit configuration width and clock padding. AXIOM-LOCAL search recovered the IHD source discussing source-bound authentication, not a separate proof of universal contraction. No root README or other track changed.

## 2. Model: adaptive parity access with charged side messages

Fix rational 0<alpha<1, integers a,p>=1, independent of n. Let L=2^n, k=2^floor(alpha*n), and let the target family consist of the L/k disjoint k-bit blocks and the entire L-bit table. There are M=L/k+1 targets. A target I has dimension m=|I|, either k or L; when I is the whole table there is no free outside information. A table U is in F_2^L. A protocol description P of length 1<=ell<=L declares h,r,s with 1<=h<=m, 0<=r<=h, 0<=s<=L. It is supplied a fixed selector of at most a*n bits and an arbitrary s-bit side message z (padding allowed). A target, selector and message can all be chosen with hindsight. This is an existential allowance, not a construction guarantee.

Grant authentic outside-I bits and adaptive parity queries on all L coordinates. The code fixes the coefficient vector v for the next query BEFORE getting its answer. It either INSPECTS (no scored prediction) or FORECASTS a bit before the authentic parity is returned. The coefficient vector can be dense; it may be defined by a charged circuit producing coefficient j on input j and current explicit state. It can depend arbitrarily on all previously permitted feedback. No other source-dependent responses, timings, witness choices, nonlinear information or access to hidden target bits are allowed without charging them in z or the description. Online side messages of fixed total bit budget s are also covered if their arrival times/lengths are prescribed or determined by the receiver's known transcript: fix their concatenation, pad and replay. Otherwise encode the additional schedule information. External choices of coefficient rows must similarly be charged.

For analysis fix the outside table. Each parity becomes an affine equation on the m unknown target coordinates; its constant offset is determined by the fixed outside. Track the linear span W of projected coefficient rows of ALL previous queries, both inspections and forecasts. A query is innovative precisely when its projected coefficient vector lies outside W. The referee increments the rank only for such a row. Only innovative FORECASTS are scored; dependent parity forecasts can always be recovered from known equations, and their number is not fresh information. A hit is reaching h innovative forecasts with at most r errors among the first h. Abort/timeout or malformed code fails. Define q as innovative inspections up to this stopping point and R=dim W. Exactly R=q+h for a hit. Duplicate queries may take time but do not grow rank.

For calibration use the fixed clocked interpreter of AFC, extended by a coefficient-bit output port. State width, circuit gates/wiring, code, all label interfaces and all advice are charged in ell. Ordinary deterministic control may evaluate ordinary Boolean circuit labels. The second interpreter also permits deterministic truth labels of existential Boolean circuits on the current explicit state, with quantified input widths and wiring charged. A label does not return an arbitrary satisfying assignment or choose unrecorded queries. At most L^p interpreter steps/referee operations per run; each such operation is evaluated in polynomial(L) time with at most ordinary NP queries in the existential version. The referee explicitly expands rows, computes authentic parity, projects and maintains rank on the explicit table. This generous referee is for the counting model; it is NOT an ordinary fast algorithm that can acquire those parities for free. Any proposed physical implementation must pay for generating, reading and authenticating its actual replies. Rank flags, if furnished, depend only on the coefficient transcript and fixed target, not on hidden target values.

## 3. AARC-1A: adaptive affine innovation law

Fix P,I,selector,z,outside. Sample the target bits X uniformly in F_2^m. Given a possible complete history of authentic replies (including all inspection and forecast feedback), the next coefficient row and predicted bit are determined. The conditional target distribution is uniform on the nonempty affine solution set of the equations corresponding to that history. Proof is induction: deterministic decisions impose no new condition beyond the replies; a new reply intersects the current affine space with one affine hyperplane. A dependent projected row is already constant on the space. An innovative row is nonconstant on it, and splits it exactly in half. Therefore every innovative reply is a fair bit conditional on the entire preceding history, including all adaptive row choices. The same is true of an innovative forecast error, since the forecast bit is committed first.

For a fixed h, complete the sequence of forecast errors by fictitious independent fair bits if the protocol aborts before h. This does not turn any aborted run into a hit. The completed sequence consists of independent fair bits: condition on the history before each next actual forecast or termination, and use the fair split or a fresh fictitious bit. Thus

    Pr[hit | fixed outside, selector, z] <= V(h,r)/2^h,
    V(h,r)=sum_{j=0}^r binom(h,j).                            (1)

No bound on the number of prior innovative inspections is necessary for (1). Of course they reduce how many innovative forecasts are possible, since R<=m. Fixing the message before sampling is crucial; conditioning on its being a correct summary could destroy the affine uniformity.

Union over all retrospectively allowed targets, selectors and side messages gives

    Pr[exists hit for fixed code P] <= min(1,M*2^(an+s)*V(h,r)/2^h).   (2)

This covers arbitrary adaptive order and dense parities, with no fixed bounded-width or matroid partition restriction. It differs from a static collection of labels: only rank increase at the actual instant of commitment counts. If there are multiple proposed target subsets rather than the specified family, their encoded choice count must enter (2). If a whole-table protocol visits several regions in arbitrary order, the single global span counts all innovations across those regions, without summing separate block bounds or asserting independence between block hit events.

## 4. AARC-1B: canonical finite calibration and conditional language membership

Call U good if for every valid binary code P of length ell<=L that hits, the following exact integer inequality holds:

    2^(ell+s) * 16*(ell+1)^2 * M * 2^(an) * V(h,r) >= 2^h.    (3)

For any code violating the numerical threshold, (2) gives hit probability <2^(-ell)/(16*(ell+1)^2). At most 2^ell codes have that length. Summing over ell gives probability of a violation less than 1/16. Thus a good table exists for every n, simultaneously for all code-declared budgets h,r,s; longer descriptions are already bigger than the rank being bounded. The result is unconditional and finite.

Taking logarithms of (3) gives

    ell+s+2 log_2(ell+1)+4+log_2 M+an >= h-log_2 V(h,r).

For eta=r/h<1/2, the standard binomial entropy bound yields

    ell+s+O(n) >= h*(1-H_2(eta)) >= h*(1-2eta)^2/(2 ln 2).  (4)

The O(n) constant depends only on the fixed parameters, since ell<=L and M<=L+1. In particular exact forecasts obey ell+s+O(n)>=h. For a protocol that reaches full rank m, q=m-h, so

    q >= m-(ell+s+O(n))/(1-H_2(eta)).                        (5)

Equation (5) is a minimum number of innovative unscored disclosures, even if each disclosure is a dense global parity, not a minimum number of raw coordinate reads. More generally replace m by actual final R; the identical bound holds with R-q=h. A protocol that reaches only small R need not learn most of the table. No unrestricted decision algorithm is required to reach any particular R.

Select the lexicographically first good table separately for ordinary and existential-label interpreters (U^O_n, U^X_n). On expanded input scale L, testing a violation of (3) guesses the code, target, selector and side message and checks integer arithmetic on O(L+poly(n))-bit quantities plus a clocked run. For ordinary labels this is NP; for existential labels it is NP^NP, since the referee's explicit data and each ordinary quantified circuit input can be formed in polynomial(L) time. Excluding violations and checking lexicographic minimality adds only fixed quantifier blocks over explicit L-bit tables. A canonical bit language on padded input (1^L,j) is therefore in fixed PH, in both polarities. In particular:

* Under P=NP, U^O_j is computable in E on n-bit addresses, by constructing the unary padding then running the fixed polynomial(L) algorithm.
* Under NP=coNP, the PH collapses to NP; both bit polarities of U^X_j are in NE, by the same explicit expansion then nondeterministic computation. Thus the bit language is in NE intersect coNE.

These are conditional memberships, not unconditional E or NE hardness results. The polynomial exponent for selection on expanded inputs is not bounded independently of interpreter clock or collapse exponent. The construction does not compute the table at poly(n) cost. It is against the fixed clocked syntax, not every arbitrarily slow program with a short description.

## 5. AARC-1C: exact conditional-description reconstruction

For a deterministic successful run stopped at h innovative forecasts, give the decoder the fixed outside table, target, selector, side message, P, q innovative inspection replies in chronological order, an enumerative code for the h forecast errors of weight <=r, and m-R additional bits. The decoder simulates the transcript. A dependent row has a uniquely implied reply obtained from known independent rows and their replies. On an innovative inspection consume the next supplied inspection bit; on an innovative forecast XOR the forecast with the next error bit. This reproduces the row-selection and decision transcript without reading any hidden target bits. At stopping, row reduction gives an affine space of dimension m-R, so the final m-R bits select its free coordinates in a canonical order. Self-delimiting parameters and the selector cost O(n). Since q+(m-R)=m-h, for deterministic clocked ordinary protocols,

    Kt(X | outside,n,I) <= ell+s+(m-h)+ceil(log_2 V(h,r))+O(n).  (6)

Here Kt is description length plus log runtime on a fixed ordinary multitape interpreter, with explicit outside table as conditional input; simulation and Gaussian elimination are polynomial(L). Under P=NP the existential-label interpreter also admits this deterministic reconstruction on the expanded scale. Under NP=coNP alone no deterministic reconstruction bound for existential labels is asserted. The acquisition of outside data is not free in any physical compact-source algorithm. The equation explains why the information saving depends on innovative forecasts and not on the number of identities inferred within the known span.

Sharp controls: with s=m bits supplied as the actual target, all m standard basis parities can be forecast exactly, consistent with (4). With q independent inspections, one can forecast all 2^q-1 nonzero rows in their span without any fresh forecast at all. Forecasting the zero row is also trivial. If authentic nonlinear functions of X can be queried without counting their output bits, (1) fails: a free query returning X reveals everything. A nonlinear one-bit summary may be genuinely useful; its bit is charged in s rather than called an affine innovation. If a prover may choose unrecorded row addresses depending on the true X, the addresses themselves carry information. The stated interface excludes this.

## 6. AARC-1D: counterexample to canonical parity by proper-projection feasibility

Consider m>=2 and the feasible sets

    F_0=F_2^m \ {0^m},
    F_1=F_2^m \ {0^(m-1)1}.

For EVERY linear map A:F_2^m -> F_2^t of rank <m, the images A(F_0) and A(F_1) are both im(A). Each nonempty fiber of A contains 2^(m-rank A)>=2 points; deleting one point cannot empty it. The same holds for affine maps by translation. Hence all joint linear-marginal feasibility questions of rank strictly less than m, including arbitrary dense ones and adaptively selected maps, have exactly the same answers on the two sets. Their lexicographic minima differ, however: min F_0=0^(m-1)1 and min F_1=0^m. In particular the last-coordinate parity of the minimum differs. This proves a strict limitation of this specified black-box projection-only interface, not a general lower bound on canonical selection. A rank-m membership question, a source-aware certificate, or a multiplicity query can distinguish the sets. Exact counts differ on the affected fiber; treating such counts as free would be a different model.

Application attempt: RRQ's suffix translation invariance can drop redundant quantified choices once the actual payoff factors through the quotient. PMR authenticates a supplied paired identity; AMFA checks signed-square flow under its source constraints; SPR identifies a first-dead prefix with authentic labels. None implies that the feasibility of every proper affine projection determines the lex-first table's parity. The counterexample rules out that specific proposed substitution even if projection feasibility is solved without computational cost. It does not refute source-aware proofs of canonical minimality, joint rank-m certification, or a new efficient multiplicity certificate.

## 7. Conditional compact-source transfer and closing contract

For each fixed canonical bit language just constructed, under the corresponding collapse embed it into a fixed mixed prefix of D_d or PACD's C_d, respectively, using N(w)=2^(A*n)+int(w)*2^((A-1)n) for |w|=n and a sufficiently large fixed integer A>=2. Thus log_2 N=A*n+O(1). The decoder of a compact descriptor recovers n and w by binary arithmetic. The encoded machine scans its unary source in soft-O(N), then decides the E bit language (D_d: rejects exactly on its ones), or nondeterministically accepts exactly the complement bit language (C_d, NE/coNE case). Choose A after the fixed expanded-scale exponent is known so the simulation fits below N^(d-1), d>=3, with slack. A fixed prefix follows from the existing enumeration convention; finitely many small lengths are immaterial. This is a mixed-prefix hard-table construction, not the assertion that this is the same eventually accepting self-admission prefix used by FCIC. For a full-table predictor the n-bit coefficient coordinate selects a canonical length by this formula. For local source checking only a validated compact descriptor is used, not an opaque free oracle to the unary input or table.

Assume deterministic SAT time O(x^c) on explicit bit-length x, ordinary multitape, c>=1 fixed. Consider a proposed feedback protocol with fixed positive rational beta chosen after c; all compact state, initial advice other than s, coefficient/accessor code, per-output-bit matrix clock, witness length and deterministic transition microstep costs are bounded by N^(beta+o(1)). At most a constant collection of label types, each with at most two quantifier blocks and a deterministic matrix. Separate deterministic state transitions from individual Boolean labels (one label per microstep); many output bits must either be produced by a charged multioutput computation or by separate charged microsteps. The number of steps after this refinement must fit the fixed L^p calibration clock. All calls see only explicit state, selector, public compact source and index, not unqueried U bits. On the compact descriptor scale, quasilinear Cook-Levin with explicit unary time cap, followed by two eliminations, yields deterministic label time N^(c^2*beta+o(1)); Pippenger-Fischer circuitization with O(T log T) gates and wiring encoding gives total fixed collection description ell<=N^(c^2*beta+o(1)). No uniform construction of the nonuniform code is required for the counting argument. Actual acquisition is separately charged. For one block replace c^2 by c. The physical explicit unary-input admission cost additionally includes one soft-O(N) scan outside these compact calls; it is not part of the compact code bound, nor is the scan free.

Under NP=coNP let gamma be a fixed exponent for nondeterministically deciding UNSAT of an explicit formula. A two-block existential-universal label is compiled by substituting the nondeterministic UNSAT verifier for the inner negated NP condition and merging existential guesses. Encode its whole verifier as an existential circuit, with input and witness widths and encoded wiring charged, giving ell<=N^(gamma*beta+o(1)). A universal-existential label is handled by encoding its complement and negating the deterministic truth-label port. This is one slowdown for these particular two-block labels, NOT for arbitrary unbounded alternations. For a fixed higher PH depth, only the unspecified corresponding fixed polynomial exponent follows from the collapse. Neither compiler changes the authentic-feedback interface. There is no claim of a fast deterministic simulation of a truth label under NP=coNP.

Suppose a hit occurs along infinitely many n with h>=2^(rho*n), s<=2^(sigma*n+o(n)), delta=1-2r/h>=2^(-tau*n), rho>2tau and rho<=1. Equation (4) forces

    max(A*c^2*beta,sigma) >= rho-2*tau        (P=NP, two blocks)
    max(A*c*beta,sigma)   >= rho-2*tau        (P=NP, one block)
    max(A*gamma*beta,sigma) >= rho-2*tau      (NP=coNP, co-source labels). (7)

Any strict violation bounds ell below L eventually, so the code length cutoff in the canonical definition cannot invalidate the contradiction. Constants A,c,gamma,p are fixed before n tends to infinity, and the same hit subsequence is used throughout. If the proposed per-microstep bound is N^o(1) on an infinite sequence, choose a positive rational beta small enough AFTER the collapse exponent and padding constant are fixed, using that sequence. No uniform subpolynomial clock or unbounded exponent is assumed.

**AARC-N contract:** For the fixed existential-interpreter canonical table, construct one ordinary fixed-PH feedback protocol in the stated causal information interface, with poly(n)-size state, label computations and coefficient descriptions, poly(n)-bit total extra side information, the fixed L^p clock, and hits on one target with exponentially many innovative forecasts and inverse-polynomial advantage infinitely often. Every reply beyond the explicitly granted referee access must be paid or independently source-authenticated; no oracle collapse. Under NP=coNP all fixed-PH bit labels on those explicit compact inputs compile to poly(n)-length existential circuits (using negation where needed). Equation (4) contradicts the hit. Thus AARC-N implies NP != coNP and P != NP. An analogous ordinary-interpreter P route follows under P=NP. This is a sufficient separation contract, not its proof. These are new canonical targets, not proved logically weaker than every prior target. A protocol that needs arbitrary adaptive dense feedback is more general as an interface than AFC's coordinate feedback, while its scored coverage condition is precisely rank novelty.

**Challenge to completing the proof:** prove actual compact, source-bound forecast coverage with high rank novelty, or avoid the need for such forecasts entirely by a uniform exact semantic admission theorem for D_d/C_d. No result establishes that unrestricted SAT solvers have to output fresh forecasts, complete histories, or a separator. In particular a one-bit admission verifier may bypass the recovery interface. Even P=NP only supplies polynomial(L) expanded canonical selection, with uncontrolled exponent, not compact n-scale forecasting. Proper-projection feasibility alone cannot supply canonical minimality (Section 6). A plausible next experiment is a source-aware rank-increasing canonical-prefix extension certificate, with its independent disclosures and global consistency accounted for before any collapse simulation.

**Factor pushing an algorithm into a forbidden region:** (4)-(7) concern code-description bits plus charged leakage on the stated bounded-clock linear-query protocol, on compact address scale n and padded source scale N. The strict inequalities in (7) give proved CONDITIONAL crossings for such successful compilers. They are not ordinary SAT time bounds. In a serial bit interface with actual distinct replies, q innovative inspections require at least q response bits (or at least q/w transfers with w-bit packets), plus generation/validation costs; preloaded replies are charged as description or message, not new forecasts. Counting rank does not assert that a particular deterministic canonical source has Shannon entropy q conditional on its program. To get a workspace lower bound, separately prove a cut with 2^q admissible distinguishable reply transcripts that must remain distinguishable, with no reread or regeneration; then state at that cut has at least q bits. To get a cumulative-memory bound q*t, additionally require retention throughout t charged steps. Neither follows from (4) for arbitrary computations; CM and circuit moves are not interchangeable with code size. The earlier systematic parity bit-probe tradeoff is distinct: a dense parity oracle cannot be silently granted in its raw-coordinate model.

Retained-epsilon composition: a chain of forecast contractions must preserve rank novelty after ALL preceding inspections, summaries and stages. If it guarantees h fresh ranks and total side width s on a common length sequence, (4) applies to the combined code and transcript; separate per-stage high coverage with independent copies of the same rank cannot be multiplied. No such retained novelty theorem was obtained. Full-history indexed decoding remains equivalent to ordinary circuit size at exponent scale on compact sources (fixed decoder, encoded advice and quasilinear circuit simulations, no uniform construction assumed); the present partial protocol is not a full circuit-size bound on arbitrary E languages.

## 8. Mandatory Williams audit

1. Alternation trading. In the explicit-input random-access time/space model of Buss-Williams [1], for any fixed c0<2 cos(pi/7) (about 1.8019377) simultaneous deterministic SAT time x^(c0+o(1)) and subpolynomial work space x^o(1) are excluded. The zero-space limit is also a ceiling for the specified alternation-trading rules, not a universal ceiling on lower-bound techniques or a bound on the fastest possible algorithm. For positive space exponent e, the exact master test of full manuscript Theorem 9.18 is existence of an ABE-triple (mu,nu,l) with

       R=c0*(c0+l*e)*nu/(c0+e)<1,   c0*mu*e<1.

   Starting achievable triple (1,c0+e-1,1) and the allowed A/B/E operations are as in that paper. Lemma 7.23 composes two achievable triples using R1=c0*(c0+l1*e)*nu1/(c0+e),
       mu'=max(mu1,R1*mu2),
       1/nu'=1/((c0+e)*mu1)+1/(R1*nu2),
       l'=l2+1.
   Both strict conditions are necessary for the stated refutation; I checked the rendered primary manuscript pages 44 and 66 (PDF indices 43 and 65). AARC has no simultaneous unrestricted SAT time-space pair, so there is no new application of these rules. Replacing the actual SAT exponent by an index lookup exponent or treating the frontier as an algorithmic existence curve would be invalid. Retained epsilon, co-source and cumulative-memory pressure must be proved on the same implementation.

2. Algorithm-to-circuit-lower-bounds. In Williams's general Circuit-SAT theorem [2], for every fixed k, a uniform deterministic (or the permitted co-nondeterministic) algorithm for n-variable, n^k-gate general circuits with time 2^n*poly(n^k)/s(n), for superpolynomial s, implies NEXP not subset P/poly; the stronger all-m-gate 2^((1-delta)n)*poly(m) bound for fixed delta>0 gives exponential circuit-size hardness for a language in E^NP (Theorems 1.1-1.2 of the checked preprint). P=NP would supply the fast general Circuit-SAT algorithm, but the resulting NEXP lower bound is consistent with P=NP; padding yields NEXP=EXP, not EXP subset P/poly. The ACC theorem [3] establishes NEXP not subset polynomial-size ACC, and for fixed depth and modulus an E^NP size lower bound with a positive exponent in the exponent of n. The circuit-class restrictions are essential; neither gives AARC coverage. The Murray-Williams easy-witness result [4] assumes a common fixed k circuit bound for all NP languages, not merely P=NP, and does not supply subpolynomial advice on the N scale or poly(n) witnesses for the exponential canonical selection. Ren-Williams [5] gives near-maximal circuit hardness for E with promise-MA queries and one advice bit; the uncharged removal of those resources is not justified. No ETH/SETH assumption used. General circuit SAT under collapse gives a circuit-hardness consequence, not an independent contradiction.

3. Space simulation. Williams STOC 2025 [6] gives for every ordinary multitape deterministic t(n)>=n time computation a simulation in O(sqrt(t log t)) workspace, uniformly for the corresponding machine; no matched equal-time or reduced-time guarantee is stated by this inclusion. Shalunov CCC 2026 [7], Theorem 2, gives O(sqrt(g log g)) evaluation space for explicitly encoded bounded-fan-in g-gate circuits on their given inputs, not an O(sqrt(g)) size or time circuitization. For the compact code exponent a0 in (7), applying those results to a label evaluator does not replace a0 by a0/2 in the description bound. Nor can one use the original time and separately optimized workspace as the same algorithm. The newer Sibgatullin-Williams October 2, 2026 preprint [8] generalizes space simulation through a strengthened parallel external-memory model with free input and arbitrary subsets of memory per charged block exchange; it also gives O(sqrt(g log g)) space for specified unbounded-fan-in g-gate circuit evaluation. Dense wire counts and input access still matter for encoded description and actual bit costs. This improvement does not give an AARC contraction. The December 9 fine-grained P-completeness preprint [9] gives quasilinear reductions for RAMs and some multitape reductions, not generic quasilinear deterministic RAM simulation or an exponent-free compact canonical-selection compiler. No newly established time-space or CM crossing.

4. Nonrelativization and nonalgebrization. AARC is an elementary affine decision-tree/counting argument; cf. the affine transcript geometry in [10]. Conditioning is on actual explicit feedback; a hidden source oracle would change the input and the proof. Counting and canonical PH selection, by themselves, offer no barrier bypass. The exact algebraic reconstruction of RIDC must still be authenticated against every actual transition, and AARC does not supply its existence. No claim of nonrelativizing or nonalgebrizing closure.

## 9. Executed finite checks (JavaScript, no dependencies)

The exhaustive test covers all 24 actions (eight projected vectors including zero, each in inspection/forecast-0/forecast-1 mode), all adaptive two-step trees with distinct actions chosen for either first reply, all 8 target assignments, and all proper linear subspaces for dimensions 2 through 4 in the deletion example. It checks binomial-tail upper bounds including aborted/insufficient forecasts, affine fiber sizes, and the exact rank ledger. It does not enumerate all longer protocols or establish the asymptotic theorem independently.

Results: 13,824 policies; 110,592 runs; 69,120 tail assertions; 110,592 affine-fiber assertions; 110,592 reconstruction consistency assertions; 85 proper row subspaces; 1,192 deletion/projection checks; zero discrepancies.

```js
function parity(v){let z=0;while(v){z^=v&1;v>>=1;}return z;}
function extend(span,v){return span.includes(v)?span:[...span,...span.map(w=>w^v)];}
const acts=Array.from({length:24},(_,i)=>({v:i%8,mode:Math.floor(i/8)}));
let policies=0, runs=0, tails=0, leaves=0, recon=0, projection=0, subspaces=0;
for(const root of acts)for(const a0 of acts)for(const a1 of acts){
  policies++;let records=[];
  for(let x=0;x<8;x++){
    let span=[0],e=[],obs=[],key="",q=0;
    for(let t=0;t<2;t++){
      let a=t===0?root:(Number(key[0])?a1:a0),b=parity(a.v&x),fresh=!span.includes(a.v);
      key+=String(b);
      if(fresh){span=extend(span,a.v);obs.push([a.v,b]);if(a.mode===0)q++;else e.push((a.mode-1)^b);}
    }
    records.push({x,key,rank:Math.log2(span.length),obs,e,q});runs++;
  }
  for(let h=1;h<=2;h++)for(let r=0;r<=h;r++){
    let hit=records.filter(z=>z.e.length>=h&&z.e.slice(0,h).reduce((a,b)=>a+b,0)<=r).length;
    let ball=h===1?r+1:[1,3,4][r];
    if(hit>ball*2**(3-h))throw Error("tail");tails++;
  }
  for(let z of records){
    let fiber=records.filter(y=>y.key===z.key);
    if(fiber.length!==2**(3-z.rank))throw Error("leaf");leaves++;
    let sols=Array.from({length:8},(_,i)=>i).filter(y=>z.obs.every(([v,b])=>parity(v&y)===b));
    if(sols.length!==fiber.length||!sols.includes(z.x)||z.q+z.e.length!==z.rank)throw Error("reconstruct");recon++;
  }
}
for(let k=2;k<=4;k++){
 const all=1<<k,spaces=new Map([["0",[0]]]);
 for(let v=1;v<all;v++)for(let W of [...spaces.values()]){
  let next=extend(W,v).sort((a,b)=>a-b);spaces.set(next.join(","),next);
 }
 for(let W of spaces.values()){
  if(W.length===all)continue;subspaces++;
  let basis=[],span=[0];for(let v of W){if(!span.includes(v)){basis.push(v);span=extend(span,v);}}
  for(let missing=0;missing<all;missing++){
   const im=new Set();for(let x=0;x<all;x++)if(x!==missing)im.add(basis.map(v=>parity(v&x)).join(""));
   if(im.size!==W.length)throw Error("projection");projection++;
  }
 }
}
console.log({policies,runs,tails,leaves,recon,subspaces,projection,discrepancies:0});
```

## 10. Handoff

AARC strengthens the available information-transfer accounting to adaptive dense parity disclosures and forecasts, including arbitrary separately charged nonlinear summaries and whole-table rank. The proper-projection counterexample is the substantive negative result for the proposed canonical-feasibility shortcut. Keep the exact history and co-source diagonal implications separate; none of these results establishes FCIC-1, RIDC-1, IDC-1, SACL, or their coverage assumptions. Do not add an unrestricted SAT forbidden-region crossing to the registry. Next attempt: authenticate canonical minimality on a rank-increasing affine quotient using source-specific constraints, rather than projection feasibility alone, and compare the cost of an honest AIPI recovery transcript against (4). Seek an actual coverage theorem or a counterexample to it. Root README integration belongs to the synthesis track.

## References

1. Buss SR, Williams R. Limits on Alternation-Trading Proofs for Time-Space Lower Bounds. Computational Complexity 24 (2015). [DOI](https://doi.org/10.1007/s00037-015-0104-9); [full manuscript and Lemma 7.23, Theorem 9.18](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf).
2. Williams R. Improving Exhaustive Search Implies Superpolynomial Lower Bounds. SIAM J Comput (2013). [DOI](https://doi.org/10.1137/10080703X); [preprint Theorems 1.1-1.2](https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf).
3. Williams R. Nonuniform ACC Circuit Lower Bounds. J ACM (2014). [DOI](https://doi.org/10.1145/2559903); [author manuscript](https://people.csail.mit.edu/rrw/acc-lbs.pdf).
4. Murray CD, Williams R. Circuit Lower Bounds for Nondeterministic Quasi-polytime from a New Easy Witness Lemma. SIAM J Comput (2020). [DOI](https://doi.org/10.1137/18M1195887).
5. Ren H, Williams R. Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries. [ECCC TR26-118, revision July 12, 2026](https://eccc.weizmann.ac.il/report/2026/118/).
6. Williams RR. Simulating Time With Square-Root Space. STOC 2025. [DOI](https://doi.org/10.1145/3717823.3718225); [arXiv](https://arxiv.org/abs/2502.17779).
7. Shalunov Y. Improved Bounds on the Space Complexity of Circuit Evaluation. CCC 2026. [Primary HTML, Theorem 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html).
8. Sibgatullin D, Williams R. Space-Efficient Simulations Beyond Multitape Turing Machines. [ECCC TR26-223, October 2, 2026](https://eccc.weizmann.ac.il/report/2026/223/).
9. Sibgatullin D, Williams R. Fine-Grained P-Completeness. [ECCC TR26-366, December 9, 2026](https://eccc.weizmann.ac.il/report/2026/366/).
10. Direct Sums for Parity Decision Trees. CCC 2025. [Primary proceedings, affine transcript geometry in Section 5.1](https://drops.dagstuhl.de/storage/00lipics/lipics-vol339-ccc2025/html/LIPIcs.CCC.2025.16/LIPIcs.CCC.2025.16.html).
11. Pippenger N, Fischer MJ. Relations Among Complexity Measures. J ACM (1979). [DOI](https://doi.org/10.1145/322123.322138).
12. Schnorr CP. Satisfiability Is Quasilinear Complete in NQL. J ACM (1978). [DOI](https://doi.org/10.1145/322047.322060).
