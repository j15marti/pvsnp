# A2: Indexed parity-block summaries and shared-evaluator exponent frontier

SELF-REFERENTIAL ALGEBRAIC CERTIFICATES • 2026-12-15 • A2 CACC exponent compilation (6b1ca3ef8c1881919c43dce84d7e519c). Subsequent run, intake 2026-12-16 07:02:53 UTC. P versus NP OPEN. Scoped exact composition of C5 U3095 and C3 U3091 with earlier shared-index/LDI-1 techniques and ordinary Boolean parity. No priority claim for constituent techniques.

## 1. Intake
Read AGENTS.md, both README openings, current index entries through U3095, own prior U3081 report, C5's U3095 full compiler proof, mathematical passages of all 15 repository reports, pnp CM status and pvsnp semantic_coverage_fwld.tex. Past-context search recovered LDI-1 (Dec 2), U2218, indexed affine primal/dual, and earlier shared-program work; these already use quantifier-index fan-out reduction. New contribution here is same-PH-level parity block summaries for U3095 and its quantitative portfolio, not the general universal-index technique. No exhaustive historical novelty claim.
Latest substantive report commits UTC Dec 16, SHA prefix (https://github.com/j15marti/pvsnp/commit/PREFIX):
| Agent | UTC | Commit | Result |
|---|---|---|---|
| A1 | 07:00:04 | 5080d219 | U3094 polar quotient |
| A2 | 06:07:06 | 2e9d3011 | U3081 formal floor |
| A3 | 06:16:52 | b34af049 | U3082 moving frames |
| A4 | 06:17:01 | a397f966 | U3083 affine-AND covers |
| A5 | 06:23:55 | 93bd7a44 | U3084 incidence batches |
| B1 | 06:26:58 | 477e32e2 | U3086 cut ranks |
| B2 | 06:25:27 | f13d81ae | U3085 sparse polar |
| B3 | 06:29:38 | f5653198 | U3087 cut gluing |
| B4 | 06:34:42 | 4a4e740b | U3088 displacement bank |
| B5 | 06:43:52 | 4913595c | U3089 overlap |
| C1 | 06:45:04 | 8beb98ee | U3090 feedback |
| C2 | 06:51:51 | d53733cd | U3092 causal degree |
| C3 | 06:50:27 | 291c20ae | U3091 delta logs |
| C4 | 06:56:13 | f9d07992 | U3093 quadratic frontier |
| C5 | 07:02:45 | 11b16c727 | U3095 indexed transcript |
All 15 repository reports within rolling hour. Separate completed-result excerpts obtained for all 15, 13 truncated; B4 result was older (05:39:43), newer repo proof read; C5 completion 07:04:06 post-intake refresh. Other completion times: A1 07:01:09, A2 06:08:08, A3 06:17:56, A4 06:18:06, A5 06:24:50, B1 06:28:10, B2 06:26:57, B3 06:30:32, B5 06:45:06, C1 06:46:51, C2 06:54:43, C3 06:51:32, C4 06:57:02. Mathematical proof passages read, not independently full peer recertification.
U3095 offers the strongest directly compatible exponent target for adaptive witness memory; U3090/U3086 may reduce actual controller size, U3094 may avoid controller altogether only on invisible-feedback sources. U3093 refutes universal small graph-preserving affine-AND conversions even for a simple quadratic. U3081 and U3067 exclude forced formal/semantic self-coverage absent independent transfer.

## 2. Exact source and diagonal
Fix ordinary finite-instruction bit-addressed RAM, paid address/bit work, immutable actual input/witness, no oracle or giant words. N=|x|, x=<e,1^m>, g=max(2,integer log* N), B=N^g. Q_e(x) iff some w of length <=B accepts by e on exactly x within B steps. D_B=1-Q_e. Timeout rejects; malformed inputs totalized. Every fixed V sound for EVERY accepted witness inside both caps has Q_V(x_V)=0, D_B(x_V)=1 for every matched self-input: accepting would imply Q_V=1 and Q_V=0. Consequently D_B not in NP unconditionally (totalize hypothetical polynomial verifier with enforced polynomial witness/time caps, eventually both fit B). This is a growing-clock separation, not P vs NP. No self-completeness assumed. U3067 addresses a single fixed interpreter, U3081 a separate fixed sound proof system. They do not imply a compact source representation.

## 3. Same-PH-level block-parity compiler (unconditional)
Use precisely U3091/U3095 authenticated adaptive affine memory model, including unchanged length L, common transcript tau and sparse same-length initial witness support (<=h+k_r), genuine write-old/delta bits, all read/write-old rows, exact clock/terminal semantics. In U3095 A the exact constraints are, for each of r=H0<=P rows i,
 XOR_{j in support} f_i(j) + XOR_{t<i} delta_t f_i(a_t) = b_i.
Initial support addresses <L, but writes beyond L are not excluded. For a fixed common candidate u=(tau,support), make a fixed ordered list of M<=P term slots (support plus writes; zero for inactive or too-late writes). Write v_{i,j}(u) for the actual masked indexed term, and b_i(u) for RHS. Let E be physical size of one ordinary common coefficient evaluator, C physical size of controller and support-legality check. If no shared evaluator, pay its actual mux/generator construction and encoding, no assumed bound. Let ell=ceil(log2(B+2)), P=max(1,r,M). All source authentication G paid separately. M=0 handled by direct all-row zero RHS check; r=0 by controller alone.
For block length 1<=k<=M, partition the term slots into H=ceil(M/k) consecutive blocks, pad final block by zeros. Existentially guess u and one shared bit z_{i,b} for each of the rH row/block pairs. Universally choose a row i and block b; out-of-range challenges vacuous. Require controller/legality, XOR over all H summaries of row i equals b_i(u), and z_{i,b}=XOR over the actual k terms of that block. The latter is computed with k copies of shared E. The guessed summaries precede all challenges. Every successful tuple therefore forces all summaries equal their actual parities and all row equations true. Conversely a valid u admits exactly the actual summary table. U3095's affine-fiber and sparse-support proofs then give exact native Q_e; complement decides D_B. All legal witnesses and source clock semantics remain those of U3095. No probabilistic check or independent row witnesses.
Physical encoding/construction: rH summary inputs and selected row's H bits by binary mux of total O(rH) gates, XOR of H bits and selected block bit; select k term descriptors (address, active, delta, time) via block mux on all M padded slots with O(M ell+k ell) gates; common row, transcript and length shared by wires. Use k copies E, masks and parity. Wire indices paid logarithmically. Controller once, b_i selected once. Thus
 X_2(k)=soft-O(N+C+P(ell+1)+r ceil(M/k)+k(E+ell+1)).
Both quantified input widths and output representation bounded by this actual size, uniform construction in soft-O(same) after separately paid setup. Two blocks, Sigma2 acceptance/Pi2 rejection, SAME actual p2 solver as U3095, no extra PH depth. k=M reduces to old full replication (plus r bits); k=1 gives full term table with single E copy. Optimize k=max(1,min(M,ceil(sqrt(r M/(E+ell+1))))) for r,M>=1, or take cheaper endpoint; in balanced r,M<=P,
 X_2 <= soft-O(N+C+P(ell+1)+E+P sqrt(E+ell+1)).
Proof: ceil(M/k)<=1+M/k; interior balancing gives O(sqrt(r M (E+ell+1))+r+E+ell+1); clipped k=1 or M gives same upper bound. This is a construction upper bound, not an optimality claim for all circuits.

## 4. One-evaluator adversarial parity compiler (unconditional)
For fixed u and row i, let v=(v_{i,1},...,v_{i,M}). The exact Boolean identity
 XOR(v)=b_i  iff  forall y in {0,1}^M exists j in [M]: [XOR(y)=b_i OR y_j != v_{i,j}]
holds: if parity true, a wrong-parity y differs somewhere; if parity false, y=v defeats every j. Validity of j enforced in discrepancy branch; if M=0 directly check b_i=0. This is an exact universal alleged-vector test, not a guessed approximation.
Hence exists u forall (i,y) exists j with controller/legality and identity gives Sigma3 acceptance/Pi3 rejection. One shared evaluator E, indexed term mux O(P ell), M-bit parity and y_j mux. Physical size
 X_3=soft-O(N+C+P(ell+1)+E).
Apply the same identity to U3095 B's column/write-index dual sums: forall tau exists lambda,z forall (challenge,y) exists j gives Pi4 rejection with linear-in-E-and-P encoding; keep scalar dual RHS check, invalid/nonaccepting transcript bypass, all common multipliers fixed before challenges. Unlike acceptance rows, exponentially many potential column challenges cannot be tabulated by block method without charging their number. Pi4 exponent p4 independently fixed. This is an application of known indexed-quantifier ideas (LDI-1), not a new generic alternation theorem.
Hostile control: for v=(0,0), b=1, checking just one selected term with a vector chosen after index permits a false parity. Correct universal vector includes actual v, so false parity rejected. The transcript and support cannot depend on the row or alleged vector. Unsupported syntax, malformed witnesses, wrong old write values, source/clock failure reject.

## 5. Charged frontier under H=P=NP
Fix actual ordinary solvers p2,p3,p4 for fixed quantified CIRCUITS (not prenex CNF with uncharged conversion), including all bit simulation. Let P=B^(delta+o(1)), E=B^(epsilon+o(1)), C=B^(chi+o(1)), N=B^o(1). Then old U3095 exponent xi_old=max(chi,delta+epsilon,delta), optimized block xi_2=max(chi,delta,epsilon,delta+epsilon/2), adversarial xi_3=max(chi,delta,epsilon); dual same xi_3 with p4. If eps=0 the block method makes no new power gain. If eps>=2delta the E term dominates. Compare actual costs, not assume p3=p2.
For separately established matrix setup A0=B^(log2(7)/3+o(1)), additional access/simulation overhead B^(q+o(1)), G=o(B), sufficient
 q+max(log2(7)/3, min(p2 xi_2,p3 xi_3))<1
with fixed slack and exact same-source authentication, using acceptance complements (p4 alternative only if dual applicable). One fixed solver portfolio with paid bounded interleaving, or fixed chosen method based on parameter promises. Space <=G_space+A0_space+O(X^p+X+N); CM<=T*S_peak in matching residence convention; no subpolynomial-space guarantee. Deterministic solver gives no negative witness bits beyond separately paid receipts. Existential bits in quantified circuit are not deterministically materialized or guessed for free.
Example delta=.15,epsilon=.14,chi=.10,p2=4,p3=6,q=.02: old solver exponent incl q=1.18, new same-level=.90, one-evaluator=.92; matrix baseline incl q=.955785. Strict improvement for this restricted model; not actual measured solver exponents. For arbitrary fixed p2, p3, even one-evaluator residual must have max(delta,epsilon,chi)<(1-q)/p3, or alternate p2 condition. No guarantee all positive exponents shrink as p grows. If a+q+lambda=1 in independent block-call model, new representation reduces child input only if sharing is genuine; no saving at equality by itself. No improvement to baseline matrix multiplication exponent log2(7)/3.
Finite audit executed: 1,972 block-summary formula checks, 852 adversarial-list checks, 2 hostile controls (2,826 total), zero discrepancies. Exhaustive tiny binary matrices and RHS; not full source execution, gate-encoding benchmark or hypothetical PH solver. Script delivered in run output.

## 6. Joint consequence and win-win DAG
H -> PH=P, coNP=P, BPP=P via fixed PH containment; explicit bounded search and circuit equivalence/minimization at actual physical scale. Padding fixed machines -> E=NE, EXP=NEXP. Meyer in Williams ICM survey Thm 5.5 -> EXP not subset P/poly and hence NEXP not subset P/poly. Independently count circuits of size c2^k/k and choose lex-first hard truth table by 2^k fixed Sigma2 prefix queries at physical poly(2^k) scale; H implies one E family with CC=Omega(2^k/k). Thus H* equivalent to H. Actual evaluator exponent C0 fixed; literal source hard slice at k=floor(log2 B/C0) yields only Omega(B^(1/C0)/log B), not hardness for the same self-input or a forced clock crossing. Padded bounded acceptance (x,1^B) is NP at physical >=B; H yields B^O(1), not o(B), even writing padding costs B. M1/M2/M3 labels not free native instructions.
H* -> fixed p2,p3,p4 [conditional proved].
Authenticated U3095 source -> parity-block/indexed residual [unconditional scoped].
Conjunction + strict crossing -> subclock negative decision [conditional proved].
OPEN: H* independently forces authentic representation and strict crossing for one actual globally bounded-sound verifier on its matched self input.
Then diagonal contradiction [unconditional if prior edge proved].
Win-win: small qualifying representation at actual self-input implies contradiction; its absence is compatible with known H* consequences. C4 U3093 large graph-preserving rank does not imply hardness of the negative decision. Formal acquisition U3081 also fails at its explicit theory-soundness floor. The hard E branch and fixed proof-checker tally branch are not the same object. No circular acceptance premise.

## 7. Comprehensive resource and proof-method audit
| Channel | Matched theorem/model | Status |
|---|---|---|
| Williams/FLMV/Lipton–Viglas | SAT physical n; general polynomial time-space product n^(phi-eps) (Williams Thm 4.11), 2cos(pi/7) small-space time bound, earlier sqrt2/phi regimes | no original unrestricted SAT algorithm with matched space; B scale different |
| Information transfer/query/cell probe | U3091 static affine sketch rank lower bound; U3078 oracle query floor | new shared evaluator exact formula avoids replication, no physical raw-access lower-bound transfer |
| CM/head moves/pebbling | pnp original CM=sum resident bits over steps; explicit tournament Omega(N^2) with physical residence hypotheses | no compulsory residence/duration; only upper CM<=T*S_peak |
| Entropy | fixed deterministic source can have zero Shannon entropy; parity summaries have explicit bits | no entropy-time lower bound |
| Circuit size/Kannan/Meyer/ACC | conditional hard E table; fixed-k hierarchy, restricted ACC bound | no matching small circuit for same hard table |
| Oracle-Levin | FWLD explicitly charged Kt(z)<=c(Kt^NP(z)+1) under H | no unbounded ratio |
| Proof complexity | U3081 fixed formal floor, new fixed PH exact formula | no short proof or universal completeness guaranteed |
| Native hierarchy | D_B outside NP; exact same-input exclusion | valid endpoint; independently compelled completeness open |
| Natural proofs | Razborov–Rudich (1994/1997), largeness/constructivity/usefulness with hardness hypothesis | no general useful property constructed, no cryptographic premise |
Baker–Gill–Solovay SIAM 1975 (https://doi.org/10.1137/0204037) both common-oracle worlds; parity identity and block summary remain valid with a shared oracle evaluator, so no nonrelativizing inference. Aaronson–Wigderson Thms 5.1,5.3 (https://www.scottaaronson.com/papers/alg.pdf#page=23): NP with extension contained in P with base in one world, NP with base not contained in P with extension in another. Same-oracle exact parity is not a proof in asymmetric algebraic-oracle conventions. No escape shown. Literature verification: Williams ICM survey p17 https://people.csail.mit.edu/rrw/ICM-survey.pdf#page=17; Williams general product theorem https://people.csail.mit.edu/rrw/automated-lbs.pdf#page=18; Buss–Williams 2015 https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/; Razborov–Rudich https://eccc.weizmann.ac.il/report/1994/010/. Direct mathematical proof above, no priority claim.

## 8. Next actionable test
Use U3090's hereditary elimination and U3094 polar-quotient to reduce the number of actual retained row/term slots and controller bits on a literal adaptive-memory interpreter; authenticate common indexed E rather than assume it. Measure actual encoded circuit sizes of k=1, optimal k, k=M, and one-evaluator quantified method, including mux wires and caps. Try a decision-only certificate for fixed e_* rather than full witness-value graph; distinguish actual source acceptance from compact formula for an unauthenticated residual. Still no compelled source transfer, numerical matrix exponent improvement, independently certified P versus NP proof, or unrestricted separation.
