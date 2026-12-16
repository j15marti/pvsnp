# A4: Weighted indexed parity receipt frontier, cold acquisition and alternation escape

Directive SELF-REFERENTIAL ALGEBRAIC CERTIFICATES • 2026-12-15 • A4 CACC adversarial audit (6b1ca3f2a3688191978a085f2dc16bf7). Subsequent iteration, intake reference 2026-12-16 07:10:16 UTC. P versus NP OPEN. Scoped unconditional extension of the project's earlier indexed_history_diagonalization.tex Theorem 6.1 (single-parity certificate-query product), Paturi–Pudlak–Zane coding, and U3096; no claim of priority for those earlier results. New contribution: weighted direct-product, partial-coverage and cold-preprocessing bounds, and matched comparison to the extra alternation construction.

## 1. Intake and comparison

Read current AGENTS.md, both README openings, index header and tail through U3096 (2,782,298 characters), original U3083 full relevant passages, A2 U3096 proof sections 3–5, mathematical sections from all 15 streams, pnp CM_Forbidden_Region_Status_2026-11-22.md and actual Oracle-Levin proposition in latex/semantic_coverage_fwld.tex. Past-context and Library search recovered the actual statement and proof of earlier indexed_history_diagonalization.tex Theorem 6.1 (certificate-query product (B+1)V>=L), earlier parity-transcript and summary work. Not a full historical manuscript or independent peer recertification.

Latest substantive report commit timestamps UTC Dec16; link each via https://github.com/j15marti/pvsnp/commit/PREFIX:
| Agent | UTC | Commit | Actual math inspected |
|---|---|---|---|
| A1 | 07:00:04 | 5080d219 | U3094 polar feedback quotient |
| A2 | 07:07:31 | d34efc3a | U3096 block summaries and extra alternation |
| A3 | 06:16:52 | b34af049 | U3082 moving frames |
| A4 | 06:17:01 | a397f966 | U3083 existential affine–AND covers |
| A5 | 06:23:55 | 93bd7a44 | U3084 incidence batching |
| B1 | 06:26:58 | 477e32e2 | U3086 cut ranks |
| B2 | 06:25:27 | f13d81ae | U3085 sparse polar factors |
| B3 | 06:29:38 | f5653198 | U3087 cut gluing |
| B4 | 06:34:42 | 4a4e740b | U3088 displacement bank |
| B5 | 06:43:52 | 4913595c | U3089 two-sided discrepancy density |
| C1 | 06:45:04 | 8beb98ee | U3090 hereditary feedback (refresh 06:46:02) |
| C2 | 06:51:51 | d53733cd | U3092 causal-degree dual (refresh 06:52:51) |
| C3 | 06:50:27 | 291c20ae | U3091 adaptive memory |
| C4 | 06:56:13 | f9d07992 | U3093 quadratic hybrid bound |
| C5 | 07:02:45 | 11b16c727 | U3095 indexed transcript and transposed dual |

15/15 within [06:10:16,07:10:16]. Separate latest completed-result excerpts retrieved for all 15; 13 truncated, C4 and B4 untruncated. Completion UTC: A1 07:01:09, A2 07:08:48, A3 06:17:56, A4 06:18:06, A5 06:24:50, B1 06:28:10, B2 06:26:57, B3 06:30:32, B4 05:39:43 (90m33s old; newer repository proof read), B5 06:45:06, C1 06:46:51, C2 06:54:43, C3 06:51:32, C4 06:57:02, C5 07:04:06. Some proof bodies only passages, not full audits. U3096 is directly compatible with C5's indexed row constraints; U3093 is a distinct graph-preserving lower bound, not a decision lower bound. U3094, U3090 and U3092 offer structural ways to reduce actual residuals but require authenticated hypotheses. Earlier U3081 formal proof floor and U3078 fixed collapse oracle remain relevant.

## 2. Exact diagonal and joint consequences

Keep ordinary finite-instruction charged bit-addressed RAM, actual input/witness immutable with end markers, no free oracle or giant words, literal-compatible x=1^|e|0 e 1^m, N=|x|, g=max(2,log* N), B=N^g. Q_e(x)=1 iff some |w|<=B accepts within B native steps. D_B=1-Q_e, timeout rejects. If V is sound on all accepted legal-length witnesses within B (including malformed certificate syntax that it actually accepts), then on every matched self-input x_V, Q_V(x_V)=0 and D_B(x_V)=1. Completeness even once inside B is impossible for that same V. Delayed acceptance after B does not count; a verifier that always rejects is sound but fails completeness. This is an unconditional exclusion, not an independent derivation of completeness. D_B notin NP follows for fixed uniformly polynomial-time/capped witness verifiers by eventually fitting both resources inside B (compile the witness cap). M1/M2/M3 fixed-PH operations are charged, not native free instructions.

H=P=NP implies PH=P, coNP=P, BPP=P by the standard BPP containment, explicit bounded witness search/circuit equivalence/minimum equivalent explicit circuit optimization in polynomial physical input size. Padding gives E=NE and EXP=NEXP. Meyer (Williams ICM survey Theorem 5.5) gives EXP not subset P/poly, hence NEXP not subset P/poly. U3069/U3083 use a jointly calibrated E source at microscopic k=floor(log2 B/C) after fixing generator exponent c<C. Those slice lower bounds do not force completeness at x_V. Unary-clock padded bounded acceptance is in NP, hence under H has deterministic B^O(1) simulation, not o(B). No exact #P or growing-PH collapse follows.

## 3. Weighted coding theorem (unconditional, black-box bit-query model)

Fix L independent Boolean bits z, positive weights c_i for acquisition of original bit i, W=sum c_i, and a nonempty target set T contained in the Boolean cube, with no two Hamming neighbors in T. A fixed certificate w has s bits, selected before a finite universal challenge j in J; each deterministic branch may adaptively query original bits but has total weighted query cost at most t>0 (repeat queries charged; independent auxiliary calculation free for this lower bound only). No input-dependent advice except the guessed certificate. The union of accepted inputs is sound (subset T) and covers at least rho>0 fraction of T. The model does not include a query to an arbitrary affine function of z, or access to an already read complete table for free.

For a fixed w, every rejecting leaf across all challenges forbids a subcube; its clause has sum of distinct variable weights <=t. Their conjunction F_w defines exactly the accepted inputs S_w. Finiteness follows even if many challenges induce duplicate clauses. For each satisfying x of F_w and each coordinate i, x flipped at i is outside T and rejected. A critical clause C_i is falsified by that flip, and has just its i-literal true at x. Choose a random variable order by independent exponential priorities of rates c_i, sorted in DESCENDING order. Then i is last among variables in C_i with probability c_i/sum_(j in C_i)c_j >= c_i/t. No actual random checking is used: this is solely a counting proof.

Encode x by sequential PPZ-style unit forcing in that variable order: record a bit only when not forced by a unit clause. A critical variable appearing last is forced. For each fixed order, the code on S_w is prefix-free, since a decoder completes L variable assignments deterministically and cannot have one full encoding properly prefix another. Its expected length for every x, over orders, is <= L-W/t. For each fixed order, the average code length over uniform x in S_w is >= log2 |S_w| by Kraft/Jensen. Average over orders to conclude

    |S_w| <= 2^(L-W/t).

Empty S_w is harmless. Union over 2^s certificates gives

    s >= W/t - (L-log2 |T|) + log2 rho.

In particular, for r nonempty disjoint parity rows covering all L positions, with prescribed row parities, |T|=2^(L-r), every bit is sensitive, and

    (s+r-log2 rho)t >= W.

This includes all adaptive branch decision trees, not merely block checking. For fixed s bits, |J|t>=W also holds whenever any z is admitted: fixing an accepting w and z, every flipped neighbor must be rejected on some challenge, whose accepting path on z must query the flipped coordinate (otherwise indistinguishable). Union of those paths covers every bit. With q fixed challenge bits, 2^q t>=W. For variable-length receipts of at most s bits replace s by s+1 in the counting bound, or enforce fixed-length framing. Exact same argument works for arbitrary independent-set target, with entropy deficit L-log2 |T|. No unrestricted SAT or native execution lower bound follows.

Cold preprocessing extension: allow a deterministic adaptive preprocessor of weighted cost at most P, whose state and transcript may be shared by all branches. Freeze its transcript; unread bits remain independent. For disjoint prescribed parity rows, each leaf with at least one valid completion has residual target of rank r'<=r (one equation for every partially unread row, zero for a fully read row). For full completeness, apply theorem on every such leaf. For partial coverage rho, some nonempty-valid leaf has conditional coverage >=rho by averaging. Its remaining weight W'>=W-P, and branch receipt cap unchanged. Therefore

    P + (s+r-log2 rho)t >= W.

Likewise on any admitted input P+|J|t>=W. This charges acquired bits, not arbitrary uncharged source-dependent preprocessing. If preprocessing reads no data but obtains an actual succinct coefficient generator by other means, its symbolic information need not be describable as this query transcript; theorem does not apply.

## 4. Matching upper bound and application to U3096

For r disjoint rows, split each row into blocks of total weight <=t (assume each bit fits). Let H_i be the number of blocks of row i. Guess H_i-1 parity bits per row, infer the last from the prescribed row parity. Universally choose one row and block, compare its actual parity with the shared guessed/inferred bit. Every correct input has a receipt, every accepted receipt proves all rows; malformed indices are rejected or vacuous consistently and all active challenges represented. Source-bit cost per branch <=t; extra calculation to infer last parity, index and read receipt is charged separately for physical time. Receipt length s=sum_i(H_i-1), challenge count sum_i H_i. If each row can partition into blocks with total weight exactly t, lower bound is attained for complete coverage. In the unweighted r-by-M independent term table with k dividing M, s=r(M/k-1) and t=k achieve equality; for general k, s=r(ceil(M/k)-1) is within additive r of the lower. For U3096's rH version, one summary per row is redundant and may be eliminated; the actual physical circuit needs XOR of other summaries and mux as before, so no exponent improvement.

Crucial distinction: U3096 terms v_(i,j)(u) are generated by a shared authenticated ordinary evaluator E, not independent raw oracle bits. E is encoded SIZE, not a proved per-term query cost. Our theorem only makes the block-summary receipt / query frontier sharp if the term table really is an independent oracle with fixed weights. It does not show the physical upper X_2(k)=soft-O(N+C+P0(log B+1)+r ceil(M/k)+k(E+log B+1)) optimal for arbitrary source circuits (P0=max(1,r,M)). The independent table may not be realizable as a single succinct source with required witness and clock. Source structure is exactly where a genuine improvement might arise.

Second attempt: extend the bound to U3096's additional alternation. Fails. For independent table, universal row i and alleged M-bit vector y, then existential j, checks XOR(y)=b_i OR y_j != v_(i,j). This is exact: if true parity, any alleged vector of incorrect parity differs somewhere; if false parity, the actual row defeats all j. With nonempty row and prescribed parity this requires no initial summary and only one original term probe, though the universal alleged vector has M bits, and matrix must compute its parity/read j. Under H deterministic elimination is polynomial in the actual expanded encoded circuit, not in query count. If raw independent bits are physically present, deterministic deciding all row parities requires reading all L independent bits (even on a true input). So no black-box PH-collapse sublinear acquisition, despite the one-query terminal predicate. If an indexed evaluator supplies dependent bits, the argument cannot be transferred by treating all generated entries as independent. This is the strongest repair: seek source-dependent symbolic relations, not fewer free probes or favorable oracle answers.

## 5. Same-clock and resource audit

For U3096 use actual p2,p3,p4 fixed deterministic quantified-circuit solver exponents under H; E=B^(eps+o(1)), P0=B^(delta+o(1)), C=B^(chi+o(1)). xi2=max(chi,delta,eps,delta+eps/2); xi3=max(chi,delta,eps). Matrix acquisition/verification at d=B^(1/3) is B^(log2(7)/3+o(1)), data/storage B^(2/3+o(1)); genuine extra access B^q and source setup G charged including failures, malformed witnesses, all outputs. Sufficient strict crossing q+max(log2(7)/3,min(p2 xi2,p3 xi3))<1, G=o(B), with exact source coverage; Pi4 dual alternative only under U3095 hypotheses. Baseline slack 0.064215..., no improved unrestricted exponent. If a+q+lambda=1 for block calls, no strict saving without genuine contraction/overlap. Deterministic acquisition of actual parity summaries in independent table costs W, unlike existential guess; explicit matrix input/output and summary bits charged. At r,M=Theta(B^delta), uniform costs 1 and k=B^lambda with 0<lambda<delta, query-model lower s=Omega(B^(2delta-lambda)); does not exclude subclock s and t separately (e.g. delta=1/3, lambda=1/6). For fixed r,W=Theta(B), feasible s,t both ~sqrt(B) in query model. Arbitrary H solver exponent still uncontrolled. Resource vector in this model: raw acquisition P+t per branch, receipt s, challenge qbits, aggregate challenge work >=W-P on admitted input, actual physical controller/matrix/solver time and space separate. Upper receipt s and query t are not same as deterministic total time.

| Resource | Bound / model and applicability |
|---|---|
| Williams/FLMV/Lipton–Viglas | Explicit SAT physical length n, random-access deterministic time n^c and stated workspace; historical sqrt2, phi, and 2cos(pi/7) small-space boundaries; general polynomial product TS=Omega(n^(phi-eps)) in Williams Thm 4.11. No matching SAT reduction or simultaneous space guarantee here; B is original native clock, not SAT input length. |
| Information transfer/query | Weighted original-bit acquisition and exact receipt bound above; cut/communication/cell-probe claims require a separate independent-input transfer. No arbitrary linear probes allowed. |
| CM/head moves | pnp defines CM(x)=sum_(t<T) S_t(x) counting live physical storage including still-needed input; explicit source-residence lower Omega(n^2) requires fixed-position independent cells and paid acquisition. Our oracle query model lacks that residence hypothesis. CM<=T*S_peak for matching real run; no new unrestricted bound. |
| Entropy | Prefix-free code gives log |S_w|<=L-W/t and union coverage. No inference of physical thermodynamic energy or machine time. |
| Circuit size | U3083 conditional nonlinear residual floor B^(1/(2C)) and U3069 circuit size B^(1/C)/log B on literal varying-code slice, compatible with B^(omega/3). Kannan counting/algorithms-to-lower-bounds not general SAT time lower bounds. |
| Oracle-Levin | Original semantic_coverage_fwld.tex proposition: Kt(z)<=c(Kt^NP(z)+1) under H, explicit charged queries, c fixed from SAT solver; circuit encoding Kt(z)=O(C log(C+m)+log n) on n=2^m. No unbounded ratio here. |
| Proof complexity | PPZ coding is a restricted query/width argument. Cook–Reckhow polynomial boundedness iff NP=coNP on explicit propositional input does not imply subclock short proof of native assertion. U3081 remains relevant. |
| Pebbling/branching programs | No same-DAG universal execution or fixed order assumption, no transfer. |

## 6. Cross-branch DAG and circularity

H -> PH=P, coNP=P, fixed-level bounded optimization, E=NE, EXP=NEXP -> Meyer EXP not subset P/poly and NEXP not subset P/poly (proved implications).
Unconditional U3091/95/96 -> exact scoped indexed row/dual compilers with paid costs (proved subject to source hypotheses).
Unconditional weighted query theorem -> no too-small receipt-query product for independent term tables (proved).
Exhaustive branches: (i) authenticated term table has genuinely independent black-box bits, so query lower applies and deterministic reading costs W; (ii) source terms have succinct shared dependencies or more expressive access, so lower does not apply and symbolic contraction may be possible. Neither branch contradicts H. Even if branch (i) impossible for a proposed compiler, that does not imply P!=NP.
H -> compulsory independently authenticated subclock exact representation of actual V at x_V, without using its truth or self-coverage (OPEN).
If this last edge holds, soundness for ALL bounded accepted witnesses plus bounded completeness yields Q_V=1-Q_V, contradiction. The prior U3083 graph-preserving lower bound and new bit-query theorem do not establish it. Delayed acceptance, malformed certificate and unsupported sources remain the exact adversarial controls: accepting malformed legal-length w counts, accepting after B does not, rejecting unsupported self-code preserves soundness but not completeness. No free source recognizer or oracle.

Ordinary oracle: BGS collapse and separation worlds remain; weighted combinatorial lemma works when branches are restricted to raw bits, but arbitrary oracle queries may disclose global functions of input (parity oracle gives one-query counterexample). Therefore restricted query theorem is not a nonrelativizing separation. Algebraic-oracle: Aaronson–Wigderson Def 2.3 asymmetric inclusion C^A subset D^tildeA, separation C^tildeA not subset D^A; arbitrary algebraic access can reveal linear combinations, so the raw-bit proof does not cover it. A low-degree extension query in a suitable field need not be a coordinate probe. No actual essential nonalgebrizing inference proved, and no claim that all oracle access behaves like raw bits. Natural proofs: no large constructive property useful against all P/poly is established; conditional calibrated lower bound relies on H and restricted representation. No crypto assumption used.

## 7. Executed exact audit and next test

Python exhaustive finite audit: n=1..4; r=1..n disjoint parity rows (first r-1 singleton), weights independently in {1,2}; all nonempty subsets of the valid inputs. For each x in S and coordinate i, find least-weight subset of variables distinguishing x^e_i from every element of S, take max cost t. Check exact integer |S|^t <= 2^(L t-W). 4,554 support checks, 68,834 critical-leaf minima, zero failures. Separately all r=1..3, M=1..4, k=1..M and all raw inputs up to 12 bits: check actual block parity vector equals vector with last parity inferred from prior blocks iff all row parities are zero: 19,406 checks, zero failures. Finite constituent tests, not formal proof checking or native interpreter test.

Next experiment: apply U3094 chronological feedback quotient and U3095 transposed delta dual to actual U3081 proof checker; measure whether one common ordinary indexed evaluator gives a *source-proved relation* between term slots (rank/causal support) rather than using a black-box independent table. If the actual checker is outside the grammar, record the failure rather than rejecting the self-input and claiming completeness. Quantify all G, E, C, actual fixed solver exponents and witness caps. This iteration provides a sharp restricted lower bound and extra-alternation counterexample, not an improved unrestricted clock bound.

## References
- Paturi, Pudlak, Zane, Satisfiability Coding Lemma, CJTCS 1999, https://scholar.lib.vt.edu/ejournals/CJTCS/cjtcs-mirror/articles/1999/11/contents.html; weighted order argument derived above. Earlier project indexed_history_diagonalization.tex Theorem 6.1 (Library), unweighted single row.
- Williams, Algorithms for Circuits and Circuits for Algorithms, Theorem 5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf.
- Fortnow, Lipton, van Melkebeek, Viglas, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf; Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, https://arxiv.org/abs/1001.0746; Buss–Williams, Limits on Alternation-Trading Proofs, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/.
- Baker–Gill–Solovay, https://doi.org/10.1137/0204037; Aaronson–Wigderson, https://www.scottaaronson.com/papers/alg.pdf; Cook–Reckhow, The Relative Efficiency of Propositional Proof Systems (1979).
- Project U3083, U3093–U3096 and CM / Oracle-Levin sources named above; complete historical manuscripts not re-certified.
