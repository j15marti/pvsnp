# B3: Pathwise Fourier-overlap likelihood and a linear-distance sparse-spectrum code

UTC run identifier 2026-12-15 10:23:58. Directive V2026-12-14-0823PT, subsequent adaptive run, B3 CAS directional gluing (6b1ca40bcfd0819187b07eaca590d40d). Independent initialization was completed in earlier runs under this directive; no reset. P versus NP OPEN. Unconditional scoped finite theorem, conditional E source generation, no literature-priority claim.

## 1. Intake, comparison, and source identity

Read AGENTS.md, both repository README openings, unconditional.txt through U2828 (14,581 lines; relevant records and corrections inspected), the Dec 13 2130Z coordination directive, original U2271 and U2412 sections, U2817 and U2821 proofs, pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex. Retrieved PIAC library excerpts (explicit aE(k)<k and endpoint/coverage conditions; not the complete manuscript). Latest reports from the 15 registered A/B/C directories were located using directory trees, not just the index, then actual theorem/proof passages and hostile controls retrieved. As of intake 10:23:58Z, timestamps (UTC, 2026-12-15) and topics:

| Stream | Latest report | Assessment |
|---|---|---|
| A1 | 09:58:49 | U2823 translated information sets and annihilator hitting; small annihilator acquisition missing |
| A2 | 10:00:36 | U2825 paid fixed-wire strategy sharing; compact strategy missing |
| A3 | 10:04:56 | U2826 atomic penalty norm; nonlinear atom bypasses parity dictionary |
| A4 | 10:12:19 | U2827 bundled label selector; universal compact repair equivalent to EXP subset P/poly |
| A5 | 10:17:42 | U2828 common flag compiler; parity counting and PSPACE-hard indexed path lift |
| B1 | 09:22:07 | U2815 syndrome rank; 61m51s old fallback |
| B2 | 09:27:48 | U2816 realized-pattern Gram; polynomial rank and bank not guaranteed |
| B3 | 09:30:02 | U2817 sequential beta mixture |
| B4 | 09:29:13 | local checkpoint census, newer unindexed report; authentic compact checkpoints missing |
| B5 | 09:31:03 | U2818 randomized range boundary; no exact PP collapse |
| C1 | 09:40:44 | U2819 weighted affine negative receipts; rank coverage missing |
| C2 | 09:46:29 | U2820 productive receipt opacity; sparse self-indexed diagonal |
| C3 | 09:50:46 | U2821 nonlinear spectral ledger, span penalty |
| C4 | 09:51:11 | U2822 rank-to-circuit affine chart rigidity; no converse |
| C5 | 10:00:12 | U2824 indexed equal-output transport opacity |

14 in rolling hour, one fallback. Targeted passage review, not whole-archive or independent end-to-end recertification; separate scheduled-result bodies not retrieved. Relevant original reports (repository relative, prefix research/three_spine_agents/):
- B3_lsc_compact_mask/2026-12-15_093002Z_adaptive_sequential_syndrome_mixture.md (U2817)
- C3_cas_speedup_space/2026-12-15_095046Z_adaptive_nonlinear_spectral_rank_ledger.md (U2821)
- C3_cas_speedup_space/2026-12-15_084314Z_adaptive_causal_affine_information_ledger.md (U2808)
- B1_lsc_conditional_synthesis/2026-12-15_092207Z_adaptive_syndrome_rank_access.md (U2815)
- A4_cas_universal_adversary/2026-12-15_101219Z_adaptive_bundled_selector_circuit_equivalence.md (U2827)
- C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md (U2271)
- A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md (U2412)
- C1_cas_recursive_contraction/2026-12-15_084014Z_adaptive_negative_certificate_rank_saturation.md (U2807).
Full source filenames for other streams are located by their unique timestamps above.

Independent choice: the same-clock negative-admission route remains the most direct contradiction endpoint, but C1/C2/C5 show opacity and no rank completeness. A4 proves a universal compact repair premise cannot be derived under H without solving the problem itself. B1/B3/C3 have precise finite information endpoints and an identifiable technical weakness: U2821 charges the dimension of the span of the low-frequency intersections, which can be the entire target rank even when the intersection is extremely sparse. Replace span with actual intersection cardinality by comparing genuine and simulated transcripts. This is a different change-of-measure construction, not another assumption of native acquisition. Then test a linear-distance code for which the two penalties differ by a linear amount.

## 2. Exact adaptive Fourier-overlap theorem (unconditional)

Let X be uniform in F2^M. Fix a complete deterministic policy D, or freeze all independent random coins. The policy makes a bounded finite number of operations, possibly terminates adaptively, and can retain every previous reply. An unscored observation of X is an arbitrary Boolean function determined by the visible history; a scored operation chooses a parity row v in F2^M and a prediction bit before the true parity reply v dot X is revealed. No free hidden source access; all side channels must be charged. Rows may be dependent and chosen after earlier replies. More general visible-history stochastic kernels can be allowed by freezing their outcomes in a transcript and including their probabilities. Let K be the total number of scored replies, E the number of errors, R the span of the scored rows, r=dim R. Here R is a row space, not a verification seed.

For any terminating transcript h, define f_h(x) as the product of indicators for all UNSCORED observation outcomes on that frozen path, without imposing scored parity constraints. All functions in the product are fixed by h, including those chosen after previous scored answers. If f_h is identically zero the transcript is irrelevant. Let hat f(v)=2^-M sum_x f(x)(-1)^(v dot x), and let
  Lambda_h = |R intersect supp(hat f_h)|,
  L_h = sum_{v in R} |hat f_h(v)| / hat f_h(0).
Thus 1<=L_h<=Lambda_h. The exact bound is
  E_genuine [2^r / (L_h (K+1) binom(K,E))] <= 1.
It remains true replacing L_h by Lambda_h or any pathwise upper bound. All logarithms below base 2.

Proof: define a fake process that samples the same uniform source, evaluates every unscored observation genuinely on that source along the evolving path, but generates each scored reply as an independent fair coin. Same policy, prediction before reply, same visible auxiliary kernels. For a fixed h with positive f mean, let c_h denote the product of any visible-only kernel probabilities, and let V be the K-by-M matrix of scored rows and b the vector of scored replies. Then
  Q_fake(h)=c_h 2^-K hat f(0);
  P_genuine(h)=c_h E_X f(X) 1[VX=b].
If b is inconsistent with row dependencies, P=0. Otherwise take any x0 with Vx0=b. Orthogonality gives 1[Vx=b]=2^-r sum_{v in R} (-1)^(v dot (x+x0)). Thus the EXACT ratio is
  P(h)/Q(h)=2^(K-r) sum_{v in R} (-1)^(v dot x0) hat f(v)/hat f(0)
  <= 2^(K-r) L_h <= 2^(K-r) Lambda_h.
The bounds use f>=0. Zero-probability fake leaves also have zero genuine probability.

Under Q, for each fixed e in [0,1], the score product over replies of 2e for an error and 2(1-e) for a correct prediction is a mean-one nonnegative martingale: conditional on history the next error bit is fair. Unscored steps do not change the product. At bounded stopping its expectation is one; integrate e uniformly, giving exactly 2^K/((K+1)binom(K,E)), via the beta integral. For unbounded almost-sure finite stopping, Fatou yields <=1, but all computational applications here use bounded execution. Multiply by the density-ratio bound and sum over leaves to obtain the displayed genuine inequality. K=0 is valid; r=0, L_h=1 then score=1. Dependent or zero rows are charged via K-r rather than incorrectly treating their genuine replies as independent. This proof is global and does not require genuine conditional source fibers to be affine.

Corollary: if each unscored observation on a path has Fourier support in A+B_(b_i) for a FIXED common frequency subspace A, B_j the Hamming ball of radius j in F2^M, and sum b_i<=t, then the product f_h has support in A+B_t. (Constants are in A.) This follows by Fourier multiplication/convolution, since A is linear. Consequently
  Lambda_h <= |R intersect (A+B_t)|.
If all scored rows belong to a public code C, this is <=|C intersect (A+B_t)|. Even when the latter set spans all of C, only log of its cardinality, not the span dimension, is charged. This is a distinct refinement of U2821 Section 3, not a claim that its valid span argument was wrong. Source-dependent A requires charging its complete selection in D.

### 2.1 Stochastic acquisition and postselection

For the actual process P with source X, initially independent public seed S (or charge its joint divergence), auxiliary initial code Z, and later messages A_i, define genuine reference Q0: sample independent uniform X and independent S with its actual marginal; sample Z from its actual marginal independently; replace each hidden auxiliary message kernel by its actual conditional kernel given only visible history. All genuine unscored/scored observations are evaluated on X. Denote B=D(P_X||U), Psi=sum_i I_P(A_i;X,S | visible history including Z and any currently disclosed observations). The KL chain rule on the FULL execution including hidden X,S gives
  D(P||Q0)=B+I_P(Z;X,S)+Psi
when X,S initially independent and all other mechanics identical. With initially dependent X,S replace B by D(P_(X,S)||U_X P_S). Randomized visible kernels are included; their factors cancel at leaves in the finite proof. Condition on complete independent seed and Z under Q0; still allow visible-only stochastic kernels. The finite theorem applies with identical fixed envelopes, or actual L_h per path. By the variational KL inequality applied to the logarithm of the positive score,
  B+I(Z;X,S)+Psi >= E_P[r-log Lambda_h-log((K+1)binom(K,E))].
For fixed K and mean error eps, concavity of h2 and binom(K,E)<=2^(K h2(E/K)) give >= E_P r - E_P log Lambda_h - K h2(eps)-log(K+1). Can replace Lambda_h by L_h. Do not condition away hidden future seeds or assume repeated information independent. All auxiliary kernels and failure/timeout policies charged; a claimed successful receipt can be tested only on actual terminated paths with a declared scoring convention.

For fixed deterministic descriptions of length l<=Smax, Markov on genuine score and union over at most 2^l descriptions imply that except fraction (Smax+1)2^-b of uniform sources, all such actual executions obey
  r-log Lambda_h-log((K+1)binom(K,E)) <= l+b.
This permits arbitrary postselection of the whole code. Include independent coin strings if they are selected adversarially; no free oracle, hidden state or address advice. This is a finite probabilistic exclusion, not a computational lower bound without a compulsory interface.

## 3. Sparse overlap with full span and linear minimum distance (unconditional existence)

For all sufficiently large M set k=floor(M/1000), t=floor(0.14M). Independently choose k binary rows of length M with Bernoulli(0.1) coordinates. By Hoeffding, probability any basis row has weight outside [0.06M,0.14M] is at most 2k exp(-0.0032M) (integer rounding harmless, interpret interval by integer comparisons). For each sum of l>=2 distinct rows, each coordinate is Bernoulli((1-0.8^l)/2), at least 0.18, independently over columns. Probability its weight <=0.14M is <=exp(-0.0032M). Union over fewer than 2^k sums: total failure <= (2k+2^k)exp(-0.0032M), tending to zero since ln2/1000<0.0032. Thus there exists a full rank [M,k,d] code with d>=0.06M and
  C intersect B_t = {0,g_1,...,g_k}.
In particular dim span(C intersect B_t)=k but |C intersect B_t|=k+1. A=0. For predicting the complete independent basis with K=r=k, unscored Fourier-degree budget <=t, eps bounded strictly below 1/2, Section 2 gives
  B+I(Z;X,S)+Psi >= k(1-h2(eps))-2 log(k+1)=Omega(M).
The earlier U2821 span floor is vacuous here (penalty k). This establishes a linear-scale improvement for codes of positive rate and positive relative distance, not merely the degenerate full cube example. The raw table is M bits; the explicitly supplied code has kM bits. A bounded local observation is not free as a computational operation: evaluating a predicate of b input bits requires paid source acquisition and computation. Degree alone need not imply b physical reads. This distinction is essential.

## 4. Conditional simultaneous canonical source, attempted transfer and counterexamples

Assume H=P=NP and fix actual deciders/exponents for the fixed prefix-existence languages before selecting asymptotic parameters. A generator matrix satisfying Section 3 is existentially quantified over kM bits, with a universal k-bit coefficient vector checking all nonbasis sums and polynomial-time weight tests. Lexicographic prefix extension is one fixed Sigma2 language, physical length poly(M); retrieve kM bits with polynomially many calls. Under H this yields the same explicit G_M in polynomial(M) time, hence exponential in m=log2 M. No degree-independent exponent is needed for this scoped generation. Next restrict decoder D to one fully specified uniform interpreter, time cap M^a (fixed a, unary cap), code length Smax=M^beta with beta<1, scored rows given by explicit code coefficients, unscored observations supplied with syntactically validated raw-coordinate sets and explicit local evaluation, cumulative declared degree cap t; malformed/timeout convention explicit. Verify actual run in polynomial(M) time, not by computing Fourier spectra. Use the uniform safe upper bound k+1. For every D length l<=Smax require the Section 2 deterministic inequality with Lambda replaced by k+1 (equivalently compare integer products, no floating arithmetic), b=ceil(log2(Smax+1))+3. Uniform counting excludes <=1/8 of X. Also demand distance >=M/4 from every ordinary circuit on m inputs with <=M^0.9 gates (fixed fan-in basis). Counting encodings and Hamming ball volume excludes 2^(O(M^0.9 log M)+M h2(1/4)-M)=o(1). The joint property is universally checked on explicit X by polynomial(M) bounded computations. Lex first qualifying X has a fixed Sigma2 prefix language with physical input poly(M); H makes it polynomial(M), including M prefix queries, matrix acquisition, framing, explicit computations and output. Consequently the language of bits X_(2^m)[i] lies in E under H, hence NE, EXP and NEXP, and the same source has robust ordinary circuit floor >2^(0.9m). This is a newly calibrated source, NOT the actual U2412 R_H source. No compact source evaluator follows; its proved time is 2^O(m), not poly(m).

A possible two-branch interface argument: for a raw-coordinate evaluator that predicts the independent code basis, either the cumulative local declared dependence budget exceeds t (linear in M, actual acquisition cost only if physically paid), or hidden code/auxiliary information is Omega(M) for a constant error gap. Thus neither branch supplies a sublinear *combined declared interface budget*. This is compatible with polynomial time on the explicit M-bit source, and with polynomial time in an explicit kM-bit matrix. It does NOT prove a superpolynomial time or circuit lower bound for SAT. At the compact m-bit scale, the generator and source acquisition cost 2^O(m); H supplies no uniformly cheaper algorithm. Free dense parity access can set A=C and Lambda=2^k, making the bound vacuous; e.g. unscored acquisition of all basis parities trivially predicts every target. Repeated rows have r< K; fake process generates independent answers but the exact 2^(K-r) density penalty correctly removes false amplification. A low-rank/source-independent SAT decision predicate can have no decision-essential parity rows at all. These are counterexamples to generic native transfer, not counterexamples to P=NP. A4's label extraction supplies an objective-sensitive interface for a *constructed bundled game*, but the code labels and that game are not automatically the same U2412 tableau. A5's flag/path proof further rules out assuming efficient global existential lift from bounded local overlaps. No compact batch pin circuit satisfying U2271 caps g,d_j p_j was obtained.

## 5. Implication DAG and cross-scale / win-win audit

Proved collapse-dependent edges:
  H -> PH=P, coNP=P, fixed PH search and bounded explicit equivalence/minimization.
  H -> E=NE and EXP=NEXP via standard time-constructible padding; polynomial padded witness search costs polynomial in the padded length (e.g. T^O(1) for a fixed verifier, not poly(log T)).
  H -> EXP not subset P/poly (Meyer, Williams survey Thm 5.5); thus NEXP not subset P/poly. H* is equivalent to H.
  H -> canonical G,X in E, with robust circuit hardness and same-source finite interface exclusion (Section 4).
Unconditional scoped edges:
  fixed genuine interface -> Fourier-overlap score -> entropy/resource lower bound; low degree vs high degree dichotomy above.
  U2271 pinned local SAT + no cross-block opposite unsafe directions -> global SAT (on actual declared blocks, not acquired).
  U2260 actual high+sound low with joint coverage/caps -> contradiction.
Open edges:
  H* -> source-authenticated common pin/replay circuit for actual R_H with the needed spectral envelope, independent decision-essential rows and strict paid caps.
  H* -> compulsory representation transfer from explicit source information to original compact n-bit SAT resource.
  H* -> U2807 sound nonempty negative admission under same native clock (alternate endpoint).
A4/U2827 compact repair vs no compact repair is exhaustive: compact universal repair gives EXP subset P/poly and contradicts H*; no compact repair is exactly compatible with H*, not a contradiction. Likewise low spectral overlap vs high overlap: restricted low information is excluded; high overlap/large state may be legal for a polynomial SAT solver. A1's dense annihilator existence does not give small description; C2/C5 productive opacity defeats universal per-program receipt assumptions. PIAC's alternative short-input family requires aE(k)<k after fixing solver a; no such E(k) or paid continuation cover established. Strongest direct target remains U2807 negative admission or U2260 same-high low coverage; further restricted lower-bound strengthening useful only with actual source transfer. No P=NP algorithm found either.

## 6. Resource vector, strict slack, and barriers

Let explicit source length N_phys >= M (>=kM when G explicit), compact address length m=log M; let fixed SAT solver have time N_phys^c and workspace <=O(N_phys^c) on a charged bit model; do not infer simultaneous subpolynomial workspace. Under H the chosen G,X constructor uses M^O(1) time and space, pays matrix/word output and all prefix calls. Per bounded receipt all decoding, routing, raw observations, score rows, query bits, authentication, timeouts, retained replies, output and verifier evaluation are charged. The info theorem only bounds hidden information and syntactic degree in its model; it does not establish physical duration of storage or circuit size of a decoder.

| Region/source | Exact model / lower constraint | Derived scale and slack |
|---|---|---|
| FLMV, JACM 2005, https://lance.fortnow.com/papers/files/tst.pdf | random-access TMs, SAT; every fixed c<phi has positive excluded workspace exponent; nondeterministic variant c<sqrt2, Lipton–Viglas precursor | H arbitrary fixed c, no matching small-space bound |
| Williams, https://people.csail.mit.edu/rrw/automated-lbs.pdf Thm 4.11, 5.1 | SAT simultaneous polynomial time/space exponents c+d<phi excluded in stated RAM model; 2cos(pi/7) at subpolynomial space; fixed k QBF inequality c^3/k-c^2-2c+k<0 for n^o(1) space | no matched c+d or fixed k crossing; no extrapolation |
| Information transfer / cell probe | Section 2 inequality, Larsen https://www.cs.au.dk/~larsen/papers/poly_eval.pdf static polynomial eval; Wang–Yin https://arxiv.org/abs/1404.5743 certificate model | strict linear gap for same calibrated source if hidden budget o(M) and t<=.14M; H permits >=M |
| Entropy | KL and beta mixture, uniform source; nonuniform deficit explicitly paid | Omega(M) lower bound only restricted interface, no thermodynamic time inference |
| CM, pnp CM status note | CM(x)=sum_t S_t physical live storage incl still-needed input; explicit resident tournament Omega(N_phys^2); separate aux model | T<=N_phys^c permits CM=O(N_phys T+T^2), no peak-to-duration reversal; compact input transfer absent |
| Head moves | ordinary tapes, at most constant new bits per microstep in resident model | no compulsory tape layout for general RAM/solver |
| General circuits | counting, Meyer conditional E/EXP floor; Kannan fixed exponent; Murray–Williams https://eccc.weizmann.ac.il/report/2017/188/ assumes one universal fixed circuit exponent for NP/NQP for easy witness | same X floor >M^.9, E construction still exponential in m; no poly(m) upper or fixed exponent for NP |
| Oracle-Levin / FWLD | actual U time, same range of short codes, native cap and all query/output/simulation cost; original semantic_coverage_fwld.tex and U2807 | no sound nonempty subclock admission; no unbounded matched ratio |
| Proof complexity/pebbling/branching programs | restricted representations; Cook–Reckhow NP=coNP supplies existence of polynomial proofs, not arbitrary system simulation or short succinct history | no mandatory restricted proof/pebbling layout |
| Hierarchy / space simulation | time hierarchy needs fixed effective faster time on same language/model; Williams square-root space simulation for multitape time T does not preserve T | H no exponent contraction, cannot combine improved space with old time |

Joint feasible allocation explicit source: T=M^O(1), S=M^O(1), read all M bits, compute and store k parities in O(Mk), then answer exactly; even ordinary bit implementation and full explicit code paid, so no forced universal crossing. Recurrence contracting c to 1+(c-1)/2 is not proved. Boundary t=.14M yields linear gap for the sparse overlap code, but allowing A=C or large t invalidates the gap rather than implying a contradiction.

Ordinary oracle audit: BGS 1975 https://doi.org/10.1137/0204037 gives recursive equality/separation worlds, e.g. PSPACE-complete oracle gives P^A=NP^A. Finite Fourier likelihood applies with identical restricted physical observation interfaces, and arbitrary dense oracle queries can break the envelope; the unrestricted optimizer can use such queries. Ordinary hard circuits cannot be identified with circuits with A gates. AW Def 2.3 and Thm 5.1/5.3 https://www.scottaaronson.com/papers/alg.pdf: separation would require NP^Atilde not subset P^A for every extension pair; PSPACE-complete A with its multilinear extension refutes that. Inclusion would require NP^A subset P^Atilde for all pairs; Thm 5.3 refutes it. Our essential finite estimate holds for fixed X and actual spectral access, not arbitrary algebraic-oracle operations; dense field-linear combinations already give an explicit failure of the envelope premise. No essential nonalgebrizing closing inference established. Natural proofs: truth-table counting and restricted-interface tests are not a proved efficient constructive useful large property against all polynomial-size circuits; no cryptographic assumption or generic natural-proofs bypass claimed. Circularity: H yields bounded search, not the small objects; the hypothetical mandatory interface remains separate.

Literature: Williams survey https://people.csail.mit.edu/rrw/ICM-survey.pdf Thm 5.5, printed p17 visually verified, with proof via collapse at exponential scale; Williams alternation-trading pp A:19,A:21 visually checked; AW p23 visually checked. BGS primary abstract, FLMV primary abstract, Murray–Williams primary abstract, Larsen and Wang–Yin model statements checked. Fourier basics credited O'Donnell, Analysis of Boolean Functions, https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf §1.5; Hoeffding 1963 DOI 10.1080/01621459.1963.10500830; classical beta mixture/KL and U2817/U2808/U2821 credited. No claim of priority for likelihood-ratio or coding techniques. Williams self-improvement ECCC TR23-082 https://eccc.weizmann.ac.il/report/2023/082/ gives conditional speedups with specific parameterized hypotheses, not generic exponent shrink from H.

## 7. Executed finite audit

Exact rational enumeration, random seed 28172821, 400 bounded adaptive trees on M=2..6, depth <=7, arbitrary nonlinear functions of two affine forms, dependent and zero scored rows, adaptive stopping. At 11,788 terminal leaves checked exact genuine/fake density expansion and the overlap inequality (23,576 checks). Checked 400 complete tree probability normalizations and exact beta score inequalities; all passed. 145 leaves had actual overlap cardinality strictly smaller than its span size. Three independent finite biased-code controls M=4000,k=8 each had exactly 9 low-weight words; basis weight ranges 388..426,387..448,363..428, nonbasis minima 702,713,676 respectively (threshold 560). All controls passed. No numerical tolerance needed. These tests are finite checks of the identities and examples, not proof of asymptotic or native computational results; analytic proof above.

## 8. Exact next target

Attempt a decision-essential label extraction on the actual U2412 matrix R_H, not a replacement bundled game: identify a common authenticated family of independent parity rows and prove low/high spectral-overlap branches force incompatible *same-original-scale* resources, or explicitly produce a sound nonempty subclock negative receipt for U2807. The immediate test is whether the actual verifier's one-sign receipt relation has an unavoidable nonlinear observation factorization even when all dense parity evaluations, auxiliary acquisition, and branch-dependent sources are charged. If not, retire this as an unrestricted proof route and pursue same-clock negative admission rather than further interface lower bounds. No independent complete proof, no closure, no change to schedules.
