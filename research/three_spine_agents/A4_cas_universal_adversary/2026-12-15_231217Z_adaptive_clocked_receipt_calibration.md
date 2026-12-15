# A4 adversarial audit: binary-clock receipt calibration and native-range coexistence

Directive V2026-12-14-0823PT plus 0834/0839/0935/0943 additions. Subsequent run, A4 CACC adversarial audit (6b1ca3f2a3688191978a085f2dc16bf7). Intake 2026-12-15 23:12:17 UTC. P versus NP remains open. No independently audited separation.

## 1. Intake and selection

Read AGENTS.md, both repository README files, relevant unconditional.txt entries and correction header through U2985, Dec 13 unified diagnostic, actual U2807 proof at eab09e17, U0599 original QPC-1A/B (research/indexed_history_agents/10_circuit_hardness/2026-12-10_2040Z_BINARY_LENGTH_BIIMMUNITY_AND_CALIBRATED_COVERAGE.md), U2394 original (research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_045856Z_native_partial_prediction_discrepancy.md), pnp CM_Forbidden_Region_Status_2026-11-22.md and Additional_T5_Tq_Forbidden_Regions_2026-11-22.md, and pvsnp latex/semantic_coverage_fwld.tex (Oracle-Levin proposition). Prior-work retrieval and registry search for clocked predictors and calibration revealed the explicit quantified circuit predecessor; not an exhaustive novelty search.

Actual mathematical report patches retrieved for all 15 streams, with targeted theorem/proof sections reopened after bulk truncation. Separate recorded completed-result excerpts obtained for all 15; many truncated. UTC commit / recorded completion, December 15 (links https://github.com/j15marti/pvsnp/commit/PREFIX):

|Stream|UTC commit / completion|Commit prefix|Inspected mathematical focus|
|---|---|---|---|
|A1|23:10:12 / 23:11:56|6a69a209b7|U2985 full-projection 3x2 arithmetic, symbolic proof|
|A2|23:07:45 / 23:09:51|9e1fa08434|U2984 coalition-private affine fibers|
|A3|22:09:55 / 22:10:38|8645ccf83f|total successor closure|
|A4|22:19:08 / 22:20:12|0dd22f77df|U2972 closure cap equivalences|
|A5|22:24:24 / 22:25:22|54aae52ad8|U2974 causal leakage|
|B1|22:20:40 / 22:21:50|50a16ba36c|U2973 affine union-width|
|B2|22:33:37 / 22:34:44|e809def8a1|U2976 group reference|
|B3|22:27:50 / 22:28:49|e4f375b48d|U2975 reciprocal Fourier tariff|
|B4|22:44:14 / 22:45:17|91a46d3dc7|U2978 stochastic potential cap|
|B5|22:42:45 / 22:43:49|d6d05c805d|U2977 local variation rank|
|C1|22:46:51 / 22:48:00|074798a172|U2979 evaluated adjoints versus symbolic proof|
|C2|23:02:03 / 23:03:27|39c5fb427d|U2983 indexed recurrence proof|
|C3|22:53:00 / 22:54:09|350bcddb8a|U2980 factorized-grid query tradeoff|
|C4|22:58:34 / 22:59:25|c6a50e9fc6|U2981 final-message extraction|
|C5|23:01:01 / 23:01:59|d452782b77|U2982 local intersection lists|

14 reports within rolling 22:12:17–23:12:17 window; A3 older by 62m22s at commit, 61m39s at recorded completion, later run in progress at lookup. This is not evidence of inactivity. Not a full independent recertification of peer proofs. Historical full CAS/PIAC/CACC manuscripts not reconstructed.

Selection: U2807 remains shortest inspected *conditional* endpoint; U2972/U2978 show why broad evaluated closure/potential cap claims require extra class-wide assumptions. C1/C2/C4 and A1 give reasons to prioritize symbolic decision-only receipts over exact evaluated histories. A2/B5/C5 supply restricted compulsory local acquisition but not a useful sound native score. C3's query bound does not establish source-aware lower bounds. Test whether replacing a common strategy by independently chosen, possibly very long receipts for individual bits is a genuinely new bypass, and whether statistical hardness can distinguish native positives from negatives.

## 2. Unconditional clocked-description calibration

Let m>=1, N=2^m. Fix integers J>=0, d>=1 independently of N and native clock. Fix one ordinary effective binary description format, with all code, advice and framing charged. It includes pairs of explicit ordinary bounded-fan-in circuit tests and pairs of clocked quantified deterministic matrix machine tests. For the latter, each test has at most J alternating blocks, explicit binary descriptions of their widths, total quantified tape length <=N^d, and binary time cap <=N^d for an ordinary deterministic universal matrix evaluator on the actual input/tapes. Count all simulation, tape access, input and output work in this cap. No oracle or access to the candidate table unless paid through the code. Malformed tests and timeouts in the matrix reject. Quantifier domains and timeout semantics are part of the actual capped predicate; truncating an arbitrary alternating computation is not assumed to preserve soundness.

Input is m-bit address x (and public length parameters). Test b is a Boolean admission assertion for bit b. If exactly one test accepts, output its bit; if both or neither, abstain. Quantifiers and receipts may be chosen independently at every address. There need not be a common witness or a shared strategy. The format includes fixed programs with binary caps and any explicitly encoded nonuniform advice, and ordinary circuit pairs. For each valid encoded pair of length l<=N, let C be the number of nonabstentions and e the number of errors against table Y. Set

p(C,e)=2^(-C) sum_{i=0}^e binom(C,i), with p(0,0)=1,
tau(l)=l+2 ceil(log2(l+1))+4.

Define G=G_{J,d}(N) as all Y for which p(C,e)>=2^(-tau(l)) for every legal code of length 1<=l<=N.

**Theorem (unconditional).** |G|>= (15/16)2^N. Every sound coded partial predictor of length l<=N on every Y in G has C<=tau(l). If e/C<=eta<1/2 and C>0, C(1-h_2(eta))<=tau(l), where h_2 is binary entropy. This includes genuinely independent, separately quantified bit receipts with the actual caps above, rather than only shared circuit witnesses.

Proof. For fixed code, the output function and support are independent of uniformly random Y. Thus e is Bin(C,1/2). For any threshold u, the event p(C,e)<u is an initial interval in e with total probability at most u, including the empty interval. Union over at most 2^l codes at each length gives failure probability at most sum_{l>=1} 2^l 2^(-tau(l)) <= (1/16) sum_{l>=1} (l+1)^(-2) <1/16. For e=0 the tail is 2^(-C). For e/C<=eta the standard binomial volume bound gives p<=2^(-C(1-h_2(eta))). Combine with calibration. All comparisons in the property use exact integers; entropy is only a consequence, not a numerical verification procedure. QED.

Credit U0599 QPC-1A/B for exact binomial calibration of explicitly encoded quantified circuit pairs, U2394 for partial prediction discrepancy, and standard discrete tail counting. The extension here is to *binary-clock machine descriptions*, whose per-bit receipt tapes and time can be exponentially larger than their descriptions, and the interaction with the actual native range below. Not a priority claim for the elementary counting argument.

For fixed verifier code, J,d, binary cap and width parameters have encoded length O(log N) with a conventional explicit binary framing, including any binary source/clock parameters of O(log N) length. If its actual two admissions are globally sound for Y, then the fraction of the N bits for which ANY capped receipt exists is O(log N/N). This remains true with separate witnesses for each bit and even with enormous expanded polynomial-in-N budgets. Constant error strictly below 1/2 yields the same O(log N) coverage. Advice increases the complete code length; a constant covered fraction demands Omega(N) description or a violation of the stated caps/model/soundness. This does not assert a lower bound for a decision-only receipt whose semantics do not disclose source bits. No assumption about every individual witness length beyond the fixed cap is made.

Ordinary full-coverage circuit approximation at any fixed eta<1/2 on Y in G requires Omega(N/log N) gates: encode the circuit and its complement in a pair of O((g+m)log(g+m+2)) bits. If this length exceeds N the same gate lower bound follows; otherwise entropy calibration gives linear encoded length. Constants depend on eta and format.

## 3. Fixed PH checker and actual native-range coexistence

On explicit unary N and N-bit Y, checking a candidate code's predictions on all N addresses is polynomial time with a fixed Sigma_J^P oracle (P for J=0); complement queries handle either initial quantifier type. Charge all quantified bits and unary deterministic simulation bounds in each query, O(poly(N)) since J,d fixed. Count C,e by explicit enumeration of N outputs, not #SAT. Binomial integers have O(N) bits; compute sum and compare 2^tau times numerator with 2^C. A bad code exists in Sigma_{J+1}; G in Pi_{J+1}; prefix extension in Sigma_{J+2}. This is one fixed language for fixed J,d, independent of native-clock exponent a. No growing PH collapse.

Use the actual U2807 deterministic native interpreter U, with its fixed-header/raw-payload convention and efficient simulation. Public (N,s), s=floor(N/2), external W=N^a. H_{N,a} is its N-bit completed outputs from programs of length <s within W. At most 2^s-1 words, irrespective of run time. Assume H=(P=NP). PH collapses; fix one actual prefix-extension solver for G alone and its fully charged exponent p, with O(N^p) time per call on U, including interpreter overhead. Fix its program header length D, independent of a. THEN choose fixed integer a>p+1, with sufficient strict slack for initialization/output. For sufficiently large N let L=s-D-1. For every length-L prefix x which has a G extension, a program containing the header plus x (length s-1) queries the prefix-extension solver greedily, outputs the lex first G extension in O(N^{p+1}) native time, and halts. The prefix length is inferred from the raw payload; no native external clock is needed by the solver. No extension causes no completed output. At least (15/16)2^L prefixes are occupied by density, and distinct prefixes give distinct outputs. Hence

H => for all sufficiently large N, |G intersect H_{N,a}| >= (15/16)2^{s-D-1}.

Unconditionally for every a,

|G minus H_{N,a}| >= (15/16)2^N - (2^s-1).

Thus *the identical statistical partial-receipt hardness occurs on both native positives and native negatives* under H and the prescribed clock selection. Using G itself as a sound negative receipt fails. This is the same native machine and range, not an abstract alternative range. The argument is conditional on H and the stated efficient interpreter convention. It does not show every native positive is calibrated.

Define a distinct canonical source Y*_m as lex first G minus H_{N,a} for fixed J,d,a. Unary-W native membership is NP on explicitly padded input: guess short program and simulate for W steps. Its complement is coNP. Prefix existence for G minus H_{N,a} is fixed PH on the expanded input; polynomial-time after collapse, with a separate exponent p_a and all unary W costs charged. Greedy selection and table output are polynomial in N for fixed a, so microscopic bit language f(m,x)=Y*_m[x] (equivalently f(x) with m=|x|) belongs to E under H. Unconditionally the finite tables exist and obey the circuit/partial-receipt floors; the time-class membership is conditional. Thus under H there is an E language with Omega(2^m/m) circuit complexity even at any fixed constant error <1/2, and for each fixed admitted verifier format its sound independently witnessed bit claims cover at most O(m) addresses when its encoded parameters have length O(m). Source selection depends on J,d,a; do not exchange quantifiers or claim one table works for unbounded J,d.

**Correction for earlier lex-first target.** The lex first word outside H_{N,a} has binary numerical value <=|H_{N,a}|<=2^s-1, hence at least N-s leading zero bits. A tiny partial predictor that outputs zero on those addresses is sound with coverage >=N/2. Consequently the stronger partial hardness is not inherited by the original lex-first native nonmember. Y* is a different canonical choice in the same range complement. U2807 permits ANY negative, but other fixed-source proofs require a new source transfer.

## 4. Attempts, cross-branch DAG and exact unresolved edge

H* equivalent to H: P=NP => PH=P and coNP=P, padding with explicit lengths 2^{O(m)} and 2^{m^k} => E=NE and EXP=NEXP, respectively. Meyer (Williams survey Theorem 5.5) => EXP not subset P/poly, hence NEXP not subset P/poly. No reverse implications from EXP=NEXP alone. Fixed PH optimization/search, including bounded minimum equivalent explicit circuits, is polynomial on expanded inputs, not a size guarantee. BPP=P follows from BPP in Sigma2 intersect Pi2; exact #SAT is not inferred.

DAG:
- H* => fixed-PH prefix solver for G, proved conditional; => native-positive calibration with chosen a, proved conditional.
- Counting => G dense, G minus H nonempty, calibration and circuit floors, unconditional.
- H* + nonempty G minus H => separate canonical Y* in E, proved conditional; NEXP=EXP provides another membership, not an efficient microscopic bit algorithm.
- Proposed contraction: every native positive has a capped short predictor violating calibration. In conjunction with native-positive calibration this would yield contradiction. This proposed edge does NOT follow from H; in fact the established conditional coexistence rules it out under H. Native program time W cannot simply be shrunk into N^d caps, and taking d large before solving for p may move the native clock again.
- Alternative U2807 edge: one source-correct globally sound negative admission with actual fixed PH physical cap X=O(N^max(1,kappa)) (complete unary verifier bound, witness tape sizes, code and explicit labels charged) and actual fixed extension exponent C, selected before a, with 1+C max(1,kappa)<a, would yield native self-inclusion via greedy selection. OPEN: H* => existence of such nonempty admission on the actual H. U2807 endpoint is proved conditional. G is dense but cannot fill this role. Adding literal nonmembership verification with unary W violates the desired subclock charge.
- Exhaustive split on existence of the above sound subclock receipt: existence contradicts native self-inclusion; nonexistence is consistent with all proved consequences of H*. No win-win closure. Split instead on whether a receipt discloses bits: calibrated source imposes strict coverage floor on evaluated bit certificates, while symbolic decision-only certificates (e.g. C1's complementary arithmetic identity or C2's indexed recurrence proof) may entirely avoid evaluation; no generic lower bound for them and no compulsory sound receipt for actual native nonproduction. The bare fact that two copies of the same deterministic computation are equal illustrates why decision-only soundness need not encode bit values.

Comparison: U2972/U2978 caps exclude broad closure/potential routes under collapse, but do not establish a contradiction for H. KRR source-specific local charts require actual soundness/gap transfer, and U2980's query lower bound is not a syntax-aware transfer. CACC/PIAC fixed exponent crossing remains unproved. Constructive P=NP planar defect transport remains open. No new reason to prioritize one of those as a closed route.

Next experiment: seek an indexed symbolic exclusion derivation for actual short programs with authenticated local transitions, not queried output bit charts. Prove soundness for every admitted Y and every short p, then derive the complete physical size bound and nonemptiness before invoking U2807. A proof of some unrelated symbolic identity is insufficient.

## 5. Resource/model ledger

Physical scale N=2^m, microscopic m. G prefix oracle calls on O(N) explicit inputs, internal padded matrices polynomial N with exponent dependent on fixed J,d; actual compiled deterministic solver p includes all costs. N+1 calls, O(N^2) external query input bits, O(N^{p+1}) native time, space at most time plus input (coarse; no low-space guarantee), output N and failure charged. Native slack a-p-1>0 for positive selector. Separate negative selector has unary W input and potentially larger exponent; no subclock claim. No advice about Y or uncharged oracle computation.

|Resource|Applicable theorem/model|Actual bound / slack / exclusion|
|---|---|---|
|Time-space|FLMV random access SAT: for fixed 1<c<phi some b>0 excludes simultaneous time O(n^c), space O(n^b); Lipton–Viglas sqrt(2), Williams 2cos(pi/7) small-space limit; corrected general product bound phi|Actual selector has arbitrary fixed polynomial exponent and no matched low space or SAT reduction. No forbidden crossing.|
|Information transfer|Communication/cell-probe restricted split-input or query models, U2980|Counting receipt descriptions does not measure actual memory communication; no unrestricted transfer.|
|CM/head moves|Original pnp CM=sum_t S_t with physically live storage, incl input under its model; restricted residence or auxiliary-space results|Coarse CM<=T*S; bounded allocation O(NT+T^2). Head operations paid in p. No required lower-bound crossing.|
|Entropy|Binomial volume and description union|C(1-h2(eta))<=tau(l); not a thermodynamic/time bound.|
|Circuit size|Meyer conditional, Kannan fixed-k bounds, Williams ACC restricted|Same Y* Omega(N/log N) at fixed error; E membership compatible, no small general circuit consequence. Kannan has forall k exists language, not one shared exponent.|
|Oracle-Levin|Original charged Kt <= c(Kt^NP+1) under H|No unbounded ratio shown. Explicit queries paid.|
|Proof complexity / pebbling|Scoped local closure, query, pebbling models|Per-bit cap exclusion, no generic proof size/time or matched graph simulation.|

Joint feasible region remains nonempty: unrestricted polynomial solver exponents, large working memory, large ordinary circuits on microscopic scale. Taking limits of cap exponents cannot interchange fixed J,d, solver p and clock a. No ETH/SETH, cryptographic assumption or open separation used.

## 6. Barrier audit

Ordinary oracle: with a fixed A, allow matched A-oracle programs and descriptor tests, paying query lengths/writes and answer access. Counting is for fixed A and survives; the native prefix selection implication survives under P^A=NP^A. PSPACE-complete oracle gives a collapse countermodel. Use matched ordinary or oracle-circuit comparison, not an unrelativized Meyer theorem in the oracle setting. No essential nonrelativizing step established.

Algebraic oracle: Aaronson–Wigderson Definition 2.3 distinguishes algebrizing inclusion C^A subset D^tildeA from algebrizing separation C^tildeA not subset D^A. Their Theorem 5.1 supplies an extension/collapse countermodel NP^tildeA subset P^A (PSPACE oracle), while 5.3 gives NP^A not subset P^tildeA for another pair. For a fixed oracle and extension, with finite field encodings and charged access, counting works unchanged. In PSPACE collapse model extension queries may be simulated in PSPACE on explicit inputs. No indispensable inference violating the algebraic-oracle framework has been proved. Syntactic ordinary source access alone is not proof of either barrier break.

Natural proofs: the calibration is a large property; fixed PH verification becomes P-constructive only conditionally and usefulness here is against a bounded description/clock class, not an unconditional general circuit separation. No cryptographic assumption used and no conclusion that natural proofs barrier is circumvented. No circular assumption of compact actual receipt.

## 7. Finite controls and limitations

Exact integer/rational controls: 374 binomial p-value checks (C<=16, threshold exponent<=21), 8,199 exhaustive small ternary predictor/table checks (N<=6), 711 finite abstract native-range lex-first leading-zero checks (N=2..4). Zero assertion failures. These do not test the actual universal interpreter, KRR, asymptotic solver existence, or formal certification. No full independent peer audit. Results are scoped extensions of elementary description counting; novelty only relative to inspected project work.

## 8. Primary sources checked

1. Williams, Algorithms for Circuits and Circuits for Algorithms, Theorem 5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf (conditional Meyer statement and construction).
2. Aaronson and Wigderson, Algebrization: A New Barrier in Complexity Theory, Definition 2.3, Theorems 5.1 and 5.3, https://www.scottaaronson.com/papers/alg.pdf .
3. Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, https://arxiv.org/abs/1001.0746 (model and corrected product/small-space bounds).
4. Fortnow, Lipton, van Melkebeek and Viglas, Time-Space Lower Bounds for Satisfiability, JACM 52(6), 2005 (random-access model); Baker, Gill and Solovay, Relativizations of the P=?NP Question, SIAM J Comput 4(4), 1975.
5. U0599, U2394, U2807, U2972 and peer originals above. Classical binomial volume and union bound proved/used explicitly, not treated as new general results.

Status: unconditional calibration extension and lex-first limitation; conditional same-range coexistence and calibrated E source. No P versus NP closure, no nonrelativizing/nonalgebrizing separation.

## Post-intake peer refresh

A3's new U2986 report, commit 18b65a12b059eb091d37e1106bb7667e2777b042, intake 23:09:17 UTC, was published during this run and read through its actual proofs in Sections 2–5. It provides a sharp label/coordinate observation floor Mk>=2d+2 for terminal envelopes excluding a negative while covering native sparse and cosparse balls, and the explicit two-ball minimax binomial ratio. Its source-aware caveat is essential: arbitrary symbolic transitions need not expose individual output bits. A3's far-balanced canonical choice is a distinct range-complement source, as is Y* here. These results reinforce, but do not close, the symbolic source-authentication target. All 15 streams therefore have substantive mathematical coverage, including the A3 refresh; the intake window counts above are preserved.
