# RIDC-2: robust code evaluation, a systematic probe obstruction, and a branching-width sufficient condition

**Date:** 2026-12-10 11:26 Pacific. **Status:** scoped mathematical results; conditional separation criterion only. P versus NP remains open. No ETH/SETH, cryptographic assumption, or claim of literature priority.

## 1. Continuity and model

Read the current pvsnp README (blob 6a2190638200afc0974b97ae194804ec5384ef6a), [IHD manuscript](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842), [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), and [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f). Read the matching [pnp IHD source](https://github.com/j15marti/pnp/blob/d8767b01f52bdaa406ff45a2102207f5d71c5fb2/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex), [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range avoidance handoff](../../sequential_handoffs/2026-12-06_CVE_PAF_prefix_avoidance_frontier.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/semantic_coverage_fwld.tex) source excerpts. AXIOM-LOCAL source-bound authentication is described in IHD; no separate source located by this search. Searches for new track-directory reports and RIDC-1 returned no hits, which is not evidence that no reports exist. No changes to root README or other tracks.

Keep separate: (i) existence of an index; (ii) construction; (iii) code-coordinate evaluation; (iv) local correction; (v) exact source authentication; (vi) admission. UWI's bounded-program portfolio is not an indexing theorem. DOUBLE-WRAPPER's scoped guard removal is not an all-input contraction. The SACL semantic-acceptance route need not recover arbitrary output fields, unlike RIDC.

For fixed d, an ordinary deterministic fixed-tape machine D_d takes input x_{i,N}=1^i0^{N-i}, simulates M_i for N^{d-1} steps, and flips the result (accepts on timeout), with O(N^d) total time and padded absorbing halts. Use compact (N,i) source after an explicit input scan. Encode its history bits as h on m=O_d(log N) binary address bits, zero-padding invalid addresses. The source model is sequential multitape bit time. All query code, stored advice, field arithmetic, parsing and repeated scans are charged.

## 2. Exact robust correction: audited RIDC transfer

Let ell=ceil(log_2(m+1)), r=2^ell, k=ceil(m/ell). Pad to k ell bits and view h as a Boolean table on [r]^k, [r]={0,...,r-1}, with length L=r^k. In prime field F_p, choose p>=8(D+1) and p<=16(D+1), where D=k(r-1); existence follows from Bertrand's postulate, and the least qualifying prime can be found by trial division in poly(m) bit time. Thus p=poly(m), k log p=O(m). Define the tensor Lagrange extension

\[
P_h(y)=\sum_{u\in[r]^k} h(u)\prod_{j=1}^k \lambda_{u_j}(y_j),
\qquad
\lambda_a(X)=\prod_{v\in[r],v\ne a}\frac{X-v}{a-v}.
\]

Individual degrees <r, total degree <=D. Uniqueness on the grid follows from the one-variable root bound applied inductively. A fixed total approximate evaluator G with certificate I, charged size B and query time Q, is correct on >=31/32 of F_p^k. This is an existence promise, not an assertion that G or its correctness is efficiently discoverable.

For any target a, choose v uniformly from F_p^k (including zero), evaluate G(a+t v) for all t!=0. Each queried point is marginally uniform; independence of points on one line is NOT required. Let e=floor((p-1)/4). Expected errors <=(p-1)/32. Markov gives P(errors>e)<=1/8 since e+1>(p-1)/4. Restriction P_h(a+t v) has degree <=D, and D+2e<p-1. Unique Reed-Solomon decoding recovers it on this event's complement. Berlekamp-Welch may be implemented by solving the linear equations A(t)=G(a+t v)E(t) with deg A<=D+e, monic E of degree e, then dividing and explicitly checking distance. Existence for <=e errors follows by filling the error-locator polynomial to degree e; uniqueness follows from the root bound on the difference of two candidate degree-D polynomials. If no valid polynomial is returned, output a fixed field symbol. All linear algebra and arithmetic is poly(m); there is no exponential interpolation of the whole table. Success at each target is >=7/8.

Take R odd independent directions, R>=8(k log_2 p+1). At any fixed target, majority failure probability is at most 2^R(1/8)^{R/2}=2^{-R/2}, by union over subsets of at least R/2 bad trials. Union over p^k targets proves existence of a *single* list correct simultaneously at all targets. Its description uses O((k log p)^2)=O(m^2) bits. The list depends on h,G and N, is charged inside the guessed certificate, and is not a fixed public hitting set or an efficiently constructed list. Majority of field symbols, with a fixed default when absent, gives exact evaluations at grid targets. For every malformed index or timeout, the decoder is total with a defined failure response, and its authentication will reject unless it nevertheless reconstructs the genuine accepting history.

The corrected index has B'=B+poly(m), Q'=(B+Q+1)poly(m), including input copies and all R(p-1) evaluations. (Reading the original unary source is not free; the decoder receives only its compact canonical description here.) Thus exponents are preserved. This is a specialization of classical Reed-Muller local correction, not a new coding theorem. The extra nonuniform direction list is legitimate because admission existentially guesses it. There is no need to verify the promise of 31/32 agreement or low degree of G: verify the resulting exact decoded history against the genuine initial configuration, all local transitions, field/coordinate bounds, and final accepting state. Universal absence of violations forces every padded configuration inductively. A false algebraic evaluator cannot yield an accepted certificate for a rejecting source. No PCP verifier soundness probability is substituted for this exact test.

### Compact-source fixed-clock implication (conditional)

Under P=NP choose a finite uniform exponent gamma>=1 for eliminating nondeterminism via the fixed NP bounded-acceptance language with unary clock; this avoids relying on a numerical SAT exponent when a particular encoding/model is not verified. If a model-matched quasilinear Cook-Levin reduction holds, gamma may be replaced by the SAT exponent up to strict slack. Fix a positive rational a with gamma^2 a<2, chosen AFTER gamma. For a fixed decoder with corrected resources <=N^a (absorbing polylog and smaller fixed exponent slack), use a clocked violation test on compact (N,i,I), with time N^{a+o(1)}. Universal failure test is eliminated in N^{gamma a+o(1)}; existential index guess and that test are eliminated in N^{gamma^2 a+o(1)}. The compact input has size O(log N), so padding by a unary N^a clock is legitimate even when a<1 relative to N. The explicit source scan is charged once, outside both reductions: total N^{max(1,gamma^2 a)+o(1)}=o(N^2).

For d=3, diagonalize against this fixed admission decider (including any quasilinear universal-simulation overhead). Its index i* is fixed. Soundness forces D_3(x_{i*,N})=1 and admission=0 for every sufficiently large N. If a fixed approximate evaluator with charged B,Q=N^{o(1)} exists infinitely often on every eventually accepting fixed-prefix family, choose an exponent below a and include its direction list. This contradicts the admission failure on the same family. Hence RIDC-1 implies FCIC-1 implies P!=NP. The small approximate evaluator's existence remains open. No reliance on a nonconstructible subpolynomial verifier clock or simultaneous good lengths across different prefixes.

## 3. NEW SCOPED THEOREM: robust encoding cannot universally be a cheap systematic black-box wrapper

The previous parity bound concerned prefix queries or two-block exact certificates. Here the obstruction is a general property of constant-distance encodings, even when only approximate encoded-coordinate answers are required.

**Theorem (RCP, robust code-probe tradeoff).** Let C:{0,1}^L -> Sigma^Omega be a code of relative minimum Hamming distance delta>0, with a finite coordinate set Omega. Suppose for every source table h there exists B bits of auxiliary advice I(h) such that a single deterministic query algorithm A^{h}(I(h),y) can probe at most v arbitrary individual bits of h and agrees with C(h)_y on at least 1-epsilon fraction of uniformly chosen y in Omega. Allow unlimited uncharged local computation and free access to advice for this lower bound, but no other source-dependent input. If epsilon<delta/2 and B+2<=L, then

\[
v\ \ge\ \frac34(\delta-2\epsilon)
               \left\lfloor\frac{L}{B+2}\right\rfloor.
\]

In particular for all B,v>=0 (including B+2>L),

\[
(B+2)(v+1)\ge \frac38(\delta-2\epsilon)L.
\]

It also holds for randomized A if agreement is averaged jointly over query coordinates and independent random coins and v bounds each run. If certificates are variable length <=B, use a fixed padded encoding with B+1 bits or change B+2 to B+3; theorem as stated uses fixed B-bit strings.

**Proof.** Choose one good advice I(h) per h, with arbitrary hindsight. Partition the first (B+2) floor(L/(B+2)) bits into disjoint blocks of k0=B+2 bits. For any block, condition on all bits outside it and choose its content uniformly. There are 2^{k0} possible tables and at most 2^B advice values. At most 2^B tables have an advice value unique in this restricted fiber. Thus with probability at least 3/4 over uniform h there exists h'!=h differing only in this block and having I(h')=I(h). By linearity of expectation some fixed h has at least (3/4) floor(L/k0) such blocks; choose one distinct neighbor h'_j for each.

For each neighbor, their codewords differ on >=delta fraction of y. Since the two approximate answers each fail on <=epsilon fraction, the algorithms' outputs differ on >=delta-2epsilon fraction (also over shared coins in the randomized variant). Couple the deterministic query transcripts on h and h'_j with the same advice, y and coins. Until a queried bit inside the differing block, all responses coincide. If the outputs differ, the execution on h must query that block. Therefore for uniform y (and coins), its expected number of distinct hit blocks is at least (delta-2epsilon) times the number of neighbors. Each probe hits at most one disjoint block, so the expectation is <=v. This proves the first inequality. If k0<=L, floor(L/k0)>=L/(2k0); if k0>L the product lower bound is immediate. QED.

**Corollary (RM systematic barrier).** Distinct Boolean grid tables have distinct interpolation polynomials, so Schwartz-Zippel bounds their agreement on F_p^k by D/p<=1/8. Thus delta>=7/8. With epsilon=1/32, delta-2epsilon>=13/16, and

\[
v\ge \frac{39}{64}\left\lfloor\frac{L}{B+2}\right\rfloor,
\quad (B+2)(v+1)\ge \frac{39}{128} L.
\]

Any universal systematic wrapper accessing an arbitrary source history table solely by individual bit queries must pay max(B+2,v+1)=Omega(sqrt(L)). At L=N^{lambda+o(1)}, nonnegative fixed exponents b,q for advice and probes obey b+q>=lambda and max(b,q)>=lambda/2. Even if each original history query were free except for one probe, this rules out subpolynomial total query time and advice on that arbitrary-table model.

There is a stronger zero-advice control specific to tensor interpolation. For y with no coordinate in the interpolation grid, all L coefficients of h(u) are nonzero. Such y have probability >=1-kr/p>=3/4 (r>=2, p>=8(D+1)). On uniform independent h, any adaptive query with v<L leaves an unread independent fair bit. Condition on a decision-tree leaf and all other unread bits: the two possible correct field outputs are distinct, so success is <=1/2. Averaged over y and h (and independent coins), success <=5/8. Hence without advice no universal wrapper with v<L can attain 31/32 accuracy for every h. This is not a lower bound on an evaluator that knows and exploits the source code.

**Scope firewall.** These are *systematic black-box* bit-probe lower bounds for a full arbitrary-table family, not a lower bound for a particular generated diagonal history. On fixed prefix x_{i,N}, the history contains no independent L-bit source choice. Its short generating program, arithmetic identities or code-specific dependencies can bypass this argument. In particular one must not replace L by the horizon solely because the deterministic history has L bit addresses. This is exactly the distinction made in the prior explicit-input parity and information-transfer lemmas. No circuit-size, CM or SAT lower bound follows without a new model-matched mandatory transfer. If the advice is materialized on charged tapes, B bits of storage and their processing costs are additional; the theorem already holds even when advice access is made free.

## 4. NEW CONSTRUCTIVE THEOREM: algebraic indexing from small ordered branching width

A positive mechanism avoids the black-box obstruction by exploiting the actual structure of a Boolean history function.

Suppose h on [r]^k is given by a deterministic layered ordered read-once branching program (r-way, one chunk per layer, in a fixed or explicitly encoded permutation order), width W, initial state s0, and accepting terminal set. Pad smaller layers to W states. At layer j, state s and symbol a select successor T_j(s,a). Let A_{j,a} be the W by W 0/1 transition matrix, with one 1 in each row. Write e_s0 as a row vector and f as the column of accepting terminal bits. Then

\[
P_h(y)= e_{s_0}^{\mathrm{row}}
 \prod_{j=1}^k \left(\sum_{a=0}^{r-1}
                 \lambda_a(y_j) A_{j,a}\right) f ,
\]

where the first factor is the initial-state row vector. If the order is permuted, use the matching coordinate in each factor.

**Proof.** Distributivity expands the matrix product into a sum over all chunk strings u. The scalar e^{row}_{s0} A_{1,u1}...A_{k,uk} f equals h(u), because the branching program follows exactly one path. The associated scalar factor is the tensor Lagrange weight. The result is exactly the unique interpolation polynomial in Section 2. It is not just an arithmetic polynomial agreeing on Boolean inputs with uncontrolled formal degree.

Store the successor table with O(k r W log(W+1)) bits, plus O(k log k+W) bits for order and terminal data. Compute all r Lagrange weights at a layer in poly(m) field bit time. From the current vector, emit one record (destination, weight) per state and symbol, each weight equal to the current state's mass times lambda_a(y_j). On fixed multitape TMs, sort these O(rW) records by destination via sequential merge passes, then accumulate equal destinations and write the dense next vector in order. Reading transition tables, sorting, field operations, moving between layers and all scratch tapes are charged. With standard sequential mergesort this takes O(k r W poly(m,log(W+1))) bit time and comparable or smaller storage. Alternatively repeated scans give the conservative bound O(k r W^2 poly(m,log(W+1))), still sufficient for W=N^{o(1)}. No uncharged matrix powers or random access.

For fixed d and W<=N^{w+o(1)} with fixed w, using the sorting implementation both B and Q are N^{w+o(1)} (for fixed w; polynomial factors in log N). Consequently a history with subpolynomial branching width admits an exact algebraic evaluator of subpolynomial cost. It also admits a direct Boolean index; this algebraic theorem shows that robust extension does not impose extra polynomial exponent on this *structured* class. A branch program may be guessed, not found quickly. Its size and the field decoder are charged and its final result must pass exact source authentication.

**BW-FCIC (open):** there exists a fixed universal decoder for the above representation such that every eventually accepting fixed prefix of D_3 has its padded history represented by such a subpolynomial-width read-once branching program on infinitely many N. Permutation/order and all states are in the guessed description. BW-FCIC implies RIDC-1 (100% agreement), hence P!=NP by Section 2. It is a sufficient new structural hypothesis, not a proven property of D_3. Requiring this width for all arbitrary computations is implausibly strong.

**Hostile control: time-major ordering.** For an m0-bit time coordinate t and m0-bit address j, consider h(t,j)=1 iff t=j. This can occur as a moving one-hot marker history on an ordinary tape; at selected constant-rate times its 1 is at the current address. Each of the 2^{m0} prefixes t gives a different residual equality predicate in j, so any ordered deterministic branching program reading all t bits before j bits has width >=2^{m0}. Padding or constant-factor rescaling the times can be handled by restricting the queried coordinates, or simply use the explicit equality function as the control. Yet equality has an O(m0)-size Boolean circuit and a constant-width branching program when bits are interleaved. Its exact binary-grid extension also factorizes as product over pairs of ((1-X)(1-Y)+XY), and grouped-grid equality of matching chunks similarly factors as product over pairs of sum_a lambda_a(X)lambda_a(Y). Thus large width for one ordering does not imply general algebraic-index hardness. Read-once order optimization is a genuine obligation; Bryant's OBDD work emphasizes the same order sensitivity. No universal width bound or transfer is claimed.

## 5. Further stress test: even a small Boolean evaluator need not give a cheap extension by a black-box reduction

The polynomial extension is a weighted sum over all Boolean addresses. For the binary grid r=2 over an odd prime, any Boolean circuit F on n inputs has extension

\[
P_F(1/2,\ldots,1/2)=2^{-n}\#\{x:F(x)=1\}\pmod p.
\]

If a *uniform* transformation could take arbitrary explicit Boolean circuits and primes p=poly(n) and evaluate this extension in time poly(circuit size,n,p), then evaluate at enough distinct polynomial-size odd primes and use CRT until their product exceeds 2^n. One can enumerate a polynomial number of primes in a polynomial range (standard elementary prime bounds suffice), so exact #SAT would be in FP. This is a conditional complexity consequence, not an unconditional impossibility. It concerns a uniform transformation on explicit circuits and multiple fields; it does not refute nonuniform existential RIDC, nor automatically apply to the exact grouped-grid fixed-prime scheme in Section 2. Do not assume P=NP gives FP=#P, or that small Boolean circuits can be arithmetized into the multilinear extension without expanding degrees and coefficient computations. The branching-program identity supplies an explicit exception where weighted model counting is easy.

## 6. Literature and nonrelativization audit

- S. Yekhanin, Locally Decodable Codes, Section 2.2, Proposition 2.5 and its proof, [survey PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/LDC_now.pdf), p. 13 of printed body (PDF page 17). Checked rendered proof: line sampling, marginal uniformity, Markov and Reed-Solomon decoding. Our direction-list union bound is charged to existential advice and tailored to exact IHD admission.
- P. Gemmell and M. Sudan, [Highly Resilient Correctors for Polynomials](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1992/6146.html), 1992. Stronger program correction exists; it does not construct a small approximate evaluator of a given history.
- R. E. Bryant, [Graph-Based Algorithms for Boolean Function Manipulation](https://doi.org/10.1109/TC.1986.1676819), IEEE Transactions on Computers 35(8):677-691, 1986. Ordered decision diagrams and order-dependent representation sizes. The weighted transition identity above is proved directly.
- H. Ren and R. Williams, [Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries](https://eccc.weizmann.ac.il/report/2026/118/), revised July 12, 2026. Their near-maximum lower bound is for E^{prMA}/1, with PCP and range avoidance. It is not an ordinary E lower bound or a universal small history evaluator. Promise-oracle and advice cannot be silently dropped.
- S. A. Cook, Short Propositional Formulas Represent Nondeterministic Computations, IPL 26:269-270, 1988. We use the model-independent unary-clock slowdown parameter unless a quasilinear construction with actual encoded bit length is justified.

The code-distance lower bound is black-box and relativizes at that scope. The weighted branching program formula exploits an ordinary explicit representation, but no universal width theorem is established and the mere use of algebra does not prove nonrelativization/nonalgebrization. The conditional exact-authentication implication uses ordinary local transitions; the source-preserving upper bound is the missing nonrelativizing hinge. No claim of a barrier bypass, natural-proof utility/constructivity theorem, or unconditional general circuit lower bound.

## 7. Proof-status ledger and handoff

| Claim | Status |
|---|---|
| Robust local correction, charged deterministic list, exact source binding | proved with scope; classical correction specialized to IHD |
| Compact-source fixed-rational-exponent RIDC => FCIC => separation | conditional implication proved |
| RCP robust systematic advice/probe inequality | proved with explicit arbitrary-table model |
| Tensor RM specialization and zero-advice obstruction | proved |
| Weighted branching program exact extension and charged evaluation | proved with supplied representation |
| BW-FCIC => RIDC | conditional implication proved |
| Universal subpolynomial width or approximate evaluator for D_3 | OPEN |
| P versus NP | OPEN |

**Next concrete target:** characterize the smallest order-independent tensor-network width needed for a source-bound diagonal history, including temporal/address interleaving and the distinction between arbitrary source code and fixed prefix. Try a time-unrolled transition network with boundary compression and prove exact weighted contraction with subpolynomial treewidth or find a fixed-prefix counterexample in that representation. The systematic code-probe barrier forbids treating local encoding as a cheap black-box transformation of an arbitrary table. Consider the semantic-acceptance route if full history recovery proves unnecessarily strong. No finite experiment is needed for the analytic results here; no numerical or formal verification beyond proof audit is claimed.
