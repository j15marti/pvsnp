# B4 adaptive: tensor-span saturation and the near-exact source-read coverage floor

Directive V2026-12-14-0823PT plus additions 0834, 0839, 0935, 0943 PT. Subsequent run; independent initialization U2571 retained. Agent B4 CAS original scale transfer (6b1ca40c91e4819195a650c93faeaba6). UTC intake 2026-12-14 21:30:29. P versus NP OPEN. Scoped point-query theorem, not a claim of unrestricted circuit or SAT hardness or literature priority.

## 1. Intake and selection
Read AGENTS.md, both README openings, registry relevant tail through U2635 (and U2636 after intake), actual U2615/U2627/U2628 and U2624/25, original pnp PACOV-1/2 M49, CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex Proposition Circuit and oracle-Levin constraints. Pnp latest EB4-FREE-GANN-RESIDUAL-TRANSPORT114 commit 5205d90b inspected; its transport transfer remains open. Prior-chat search returned GRIDACCESS1 (October 14 off-grid full field-value query floor), M49-SBP (December 5 structured masks/retained source), prior October Hadamard rank work and U2610/U2615/U2627. Credit these antecedents; the new claim is a near-sharp *binary partial prediction coverage* floor with adaptive queries, not a new parity decision-tree lower bound. Full PIAC library note not reopened. Registry not exhaustively certified.

All 15 streams located, mathematical proof excerpts retrieved (not independent recertification; no separate scheduled outputs). Rolling 20:30:29–21:30:29 UTC, commit timestamps:
|stream|UTC|commit|argument inspected|
|---|---|---|---|
|A1|21:04:47|a9cbdebcd|indexed inverse-precision dual threshold|
|A2|20:05:55|283573db|short 2-CNF path packing; fallback 84m34s old|
|A3|21:16:07|b3558a707|NS monogamy and fixed-question separator|
|A4|21:12:59|8ec7c3f2|positive dual ticket routing|
|A5|21:18:26|335317b3|spectral-excess proof marginal rounding|
|B1|21:25:22|b59b08b5|indexed affine gap and locality dilution|
|B2|20:29:21|c6f38d5a|frequency-local NS slack; fallback 61m08s old|
|B3|20:37:40|e8ca4c64|implicit measurement rank and interpolation|
|B4|20:38:21|fc560532|weighted curve decoder|
|B5|20:37:41|8e3e393e|Fourier–Strassen syndrome join|
|C1|20:42:01|bb5b58f5|PZK sparse parity quotient|
|C2|20:51:52|fc6a01bb|dual-distance pin hitting|
|C3|20:48:44|3d021f6b|decoder-free coherence calibration|
|C4|20:57:52|b19f859c|finite-cone coupling|
|C5|21:06:32|fe764b0b|centered field relation coherence|
Links https://github.com/j15marti/pvsnp/commit/<prefix>. A2 newer U2636 commit 590dab48 at 21:32:23 retrieved after intake; entropy-chain-rule packing inspected, no direct implication to acquisition here. Older reports not evidence of no advance.

Choose U2627 same U2615 multilinear source, with U2628 as separate new-source counting alternative. A1/A3/A4/B2 dual compilers need compact dual acquisition; A5/C1/C4 local PZK methods need a source-specific spectral/conditioning bound; A2/B1/C2/C5 affine and local consistency limits exclude only scoped formats; B3 rank receipt and B5 constructive algorithm require new acquisition. CAS requires both H and same-H compiler; PIAC requires a strict aE(k) crossing. Work backward from the near-zero-mask coverage threshold and test the tempting hypothesis that subcritical access to the full canonical source bits yields sufficient partial Hadamard prediction. Result below excludes that generic route, even allowing unlimited computations between adaptive bit queries. It does not exclude ordinary source-code exploitation.

## 2. Unconditional tensor-span saturation

Let q=2^b, b>=8, with fixed binary basis of F_q; V_0={0,1}. For independent uniform z_i in F_q let V_i=V_(i-1)+z_i V_(i-1), sums over GF(2). This is exactly the binary span of all products selecting either z_i or 1+z_i at each factor, because the latter two factors span the same space as 1,z_i. Let d_i=dim V_i and A_i=2^(b-d_i)-1, the count of nonzero binary masks annihilating V_i under the actual nondegenerate bit inner product.

For each fixed V of dimension d and random z, V+zV contains V. For every nonzero mask u annihilating V, the condition u annihilates zV imposes exactly d independent binary linear constraints on z: if a nonzero v in V gave a zero functional z -> <u,zv>, multiplication by v is bijective, contradiction. Hence
    E[A_(i+1) | V_i]=A_i*2^(-d_i).
Also a failure to double dimension implies z=0 or zv=w for some nonzero v,w in V. Including zero in the numerator, there are at most (2^d-1)*2^d <=2^(2d) possible z. Thus Pr[d_next<2d | V]<=2^(2d)/q. This statement is used only below d_*=ceil(b/8), where the RHS <=q^(-3/4).

Set j=ceil(log2 d_*), h=j+2, ell=h+16. If d_h<d_*, at least two of the h attempts failed to double while still below d_*. For each pair of ordered distinct time positions, conditional failure probability <=q^(-3/4) at each, even with previous failures; define failure false after threshold reached. Union bound gives probability <=binom(h,2)*q^(-3/2). On this exceptional event A_ell<=q. Otherwise dimensions never decrease, so conditional expectation after 16 further steps is <=q*2^(-16d_*)<=q^(-1). Therefore
    E A_ell <= eps_b = binom(h,2)/sqrt(q)+1/q.
In particular eps_b=o(1) as b grows. All products and masks refer to the original basis, not field-level output symbols or independent artificial binary masks. No acquisition algorithm for a mathematical span needed in the lower bound.

## 3. Unconditional sharp sparse-coverage floor on the original multilinear encoding

Let N=2^m, F any binary table on {0,1}^m. Use the unique multilinear extension
    P_F(z)=sum_x F[x] L_x(z),
    L_x(z)=prod_i (z_i if x_i=1, 1+z_i if x_i=0).
This is the SAME extension and Hadamard mask as U2615/U2627, not the grouped variant of U2628. Actual masked bit is chi(F;z,u)=<bin(P_F(z)),u>=sum_x F[x] w_x(z,u) mod 2 with w_x=<bin(L_x(z)),u>. Let W=wt(w). z in F_q^m and u in F_2^b independent uniform. Assume m>=ell, k=m-ell. Partition Boolean x into blocks by their first k bits. The number K of compatible blocks (nonzero multiplier g from the first k coordinates) equals 2^(k-J), J~Bin(k,2/q) counting those z_i equal to 0 or 1. On each compatible block, coefficient-field values span g V_ell, with the same free ell variables. For fixed z, its nonzero masks producing a wholly zero measurement block have cardinality A_ell, since multiplication by g is invertible.

If K>2t and W<=t, more than half of the compatible blocks have zero measurement weight. Average the indicator of this event over blocks, with factor two, rather than union-bound over t or N blocks. Conditional on z, its probability on nonzero u is at most 2 A_ell/q. Including u=0 and exceptional K yields the finite inequality (t integer >=0)
    Pr[W<=t] <= 1/q + Pr[2^(k-J)<=2t] + 2 eps_b/q.             (1)
For any fixed B>0 and 0<delta<1, set b=ceil(Bm), t=floor(2^((1-delta)m)). Then ell=O(log b), so K<=2t requires J>=delta*m-O(log m). The binomial tail is bounded by 2^k*(2/q)^max(0,k-floor(log2(2t))) = 2^(-Omega(m^2)), with B,delta fixed. Therefore
    Pr[W<=t]=(1+o(1))/q.                                    (2)
The lower bound is exactly the u=0 event. This is strictly sharper than the O(m/q) scale obtained from a direct low-degree root bound. No hidden exponent order; valid for every fixed B>0,delta>0, all sufficiently large m.

Decision-tree consequence. Consider ANY deterministic or randomized algorithm on (z,u) that may access F solely through at most t adaptive single-bit queries, outputs a prediction sign f in {-1,+1} or abstains f=0, and has no F-dependent advice or free algebraic queries. The query strategy, coins, and all other computations may be arbitrarily expensive but independent of F except actual answers. On uniform random F, conditional on a fixed query transcript and algorithm coins, unqueried bits remain independent uniform. For W>t at least one supported bit remains unread; hence conditional expected f*(-1)^chi is zero, even if abstention depends on the transcript. On W<=t it is at most 1. Writing c_F=E_(z,u,coins) f^2 and Gamma_F=E f*(-1)^chi, we obtain
    E_F Gamma_F <= (1+o(1))/q.                              (3)
Zero-mask predictor attains 1/q with no queries, so asymptotically optimal for mean signed advantage. If uniformly error-free for every source (or more generally pointwise in F,z,u with relative signed advantage >=eta>0 over algorithm coins), all covered addresses must have W<=t: on W>t averaging the pointwise inequality over F forces expected coverage zero. Thus each source has c_F<=(1+o(1))/q. Even a fixed set of F-bit values hardwired for all tables must count among t probes; a source-dependent choice of advice or addresses that itself conveys information is NOT covered by this theorem.

Typical support and paid CM. Let X=N-2W=sum_x (-1)^w_x. Walsh orthogonality gives E X^2=N+sum_(x!=y) Pr[L_x=L_y] <=N+N(N-1)m/q, since L_x-L_y is a nonzero degree<=m polynomial (different Boolean grid values). Thus for every fixed a>0,
    Pr[|W-N/2|>=a N] <=(1/N+m/q)/(4a^2).
In particular W>=N/4 on 1-o(1) of addresses at fixed B. Exact universal decision of a parity of W bits requires W distinct bit reads for EVERY source by transcript complementation. In the original explicit physical-memory residence model (pnp CM status), with at most fixed c_new new dependencies acquired per charged microstep, each unread supported bit must retain a last live representation until read. No free external copy, preprocessing charged, no source-dependent compression. Consequently time >=W/c_new and CM=sum_t live S_t >=Omega(W^2/c_new)=Omega(N^2) for these addresses. This is a scoped exact evaluation lower bound on full explicit table N, not a SAT lower bound on descriptor (m+1)b. It remains valid even if non-query computation is unbounded. Upper: scan N bits and calculate actual weights with O(poly(m,b)) bit work per bit, total N poly(m,b) time and live <=N+poly(m,b) (retain source or delete consumed bits); CM<=N^2 poly(m,b), compatible with lower bound. One can evaluate an easy known source, e.g. F=0, without any reads if source-specific code is given: demonstrates why unrestricted transfer fails.

## 4. Attempted acquisition, repairs, and cross-branch implications

First attempt: hardwire or read a subcritical subset of actual F and interpolate the rest by PH optimization. On the unchanged U2615 source, generic partial reads cannot provide robust coverage >poly(m)/q: equation (2) proves the precise model limitation and (3) rules out an all-source mean signed-advantage guarantee. The earlier simple moment/root bound would give only O(m/q); block averaging and tensor saturation repair that limitation. Second attempt: use source-bit parity as a PH language. A known bit oracle with exponentially many leaves allows fixed-height alternating aggregation: guess B block parities, check their XOR, universally select a block, repeat h times with B=ceil(N^(1/h)) fixed-height fanout, then query the actual source bit. A common vector precedes every selector; all vectors cost O(hB) plus polynomial address arithmetic. This can shrink BRANCH query count but pays alternating tape bits and a source oracle gate. It does not give an ordinary Q_d predicate with the source evaluator removed. Replacing that final gate with the explicit canonical generator costs N^a for a fixed actual exponent a, or a known base Q description >=N. Supplying the source's own multilinear extension as an oracle gives the answer in one query and changes model entirely. This is the exact failed transfer, not an assertion that point-query bound holds for quantified circuits. No generic parity-SAT or exact #P algorithm is derived from H.

MARKED H=P=NP. Fix actual ordinary algorithms and exponents for Circuit-SAT, fixed Q_(d+7) truth, explicit fixed prefix-extension and minimum-circuit search BEFORE scale choices. H=>PH=P, coNP=P, NP search and bounded explicit equivalent-circuit synthesis via fixed Sigma2 + search-to-decision. Time-constructible unary padding (complete strings paid) gives E=NE and EXP=NEXP, plus exponential witness search for each fixed verifier by explicit prefix extension. Meyer (Williams ICM survey Thm5.5, p17 visually checked) gives EXP not subset P/poly: explicit canonical hard table via fixed PH prefix search, or exponential tableau circuit guess/check would imply EXP=P if EXP had small circuits. Hence NEXP not subset P/poly. H* equivalent H; BPP=P via PH containment. Murray–Williams NP easy-witness requires one common circuit exponent for ALL NP languages, not supplied; NEXP small-circuit easy-witness hypothesis conflicts with H*. No PSPACE or #P collapse.

Use exactly the U2615 canonical table F_m not computed by any ordinary Q_(d+7) physical code of length <=N-1. Under H its complete prefix construction on unary N takes N^a' for fixed actual a' including N+1 prefix queries and output, hence E. Multilinear masked source computed by scanning the actual table in N^a'+N poly(m,b) time, also E in its declared address length; both polarities in E=NE and EXP=NEXP. This exploits the same language, not distinct witnesses or changed scales. U2627 gives exact recovery of F_m from a source-specific Q_d pair of length S<=N^(1-delta), with eta=2^(-mu m), c0=2^(-lambda m), 0<=mu<1, 2mu+lambda<B. Thus J=N^(max(1-delta,mu)+o(1))<N, contradiction. H plus qualifying pair is impossible. For any uniform source-bit-only algorithm attempting to establish a qualifying pair on EVERY F, (3) gives E Gamma<=1/q+o(1/q), while eta c0 >>1/q under the strict exponent inequality. Exact uniform coverage likewise impossible. But that failed format is optional, and H does not force it or a source-specific code. The canonical F_m is NOT a uniform random source; (3) alone does not give a signed-error lower bound on its individual query algorithm. C3 U2628 independently counts source-independent fixed codes on a NEW canonical source; does not change this quantifier distinction.

DAG:
 H -> H* & explicit PH optimization [proved conditional].
 H* -> same canonical E hard table and actual masked E/NE source [proved conditional].
 H* -> qualifying source-specific compact Q_d predictor [OPEN].
 qualifying pair -> U2627 exact recovery -> counted floor contradiction [proved conditional].
 Attempted generic F-bit-only route -> uniform coverage floor [unconditional negative].
 Alternative L=qualifying compact pair exists vs not: H+L contradiction, H+not L consistent with all proved consequences; no win-win closure. Separate alternative source-aware compression vs pure point querying cannot be declared exhaustive as every actual source-aware method need not achieve sufficient advantage. No exponent contraction c'=(c+1)/2 proved. CAS H/low joint acquisition and PIAC independent remain open.

## 5. Resource and barrier audit

Resource vector N=2^m explicit source, n=(m+1)b physical coded address, B fixed, b=ceil(Bm), t=N^(1-delta), t query records O(t m) if retained, exact generator T_gen=N^a' with peak storage <=T_gen+N, ordinary full matrix truth cost J^a for fixed actual a if ever constructed; no small-space promise. Actual F-bit oracle cost is NOT ordinary free; bit query lower bound even grants unlimited work between reads and omits generator, making it a weaker restricted model. Query construction m bits per source address; routing and buffers paid if implemented, failed queries and all physical output charged. CM on exact universal explicit query evaluation >=N^2 scoped; if source is generated once from short description, no unread-bit retention claim. For the ordinary generated F upper CM<= (N+T_gen)*(T_gen+N poly(m,b)), no forced joint violation. U2627 J is description not deterministic runtime.

|Region|Exact model/theorem or condition|Outcome|
|---|---|---|
|FLMV/Lipton–Viglas/Williams|random-access SAT with simultaneous small auxiliary space; historical sqrt2, phi and 2cos(pi/7) subpolynomial-space thresholds, Buss–Williams 2015 limits|No matched near-linear SAT upper time/space; explicit parity scan N polylog is a different task. No c,s crossing on ordinary SAT.|
|Information transfer|one-bit acquisition conditional entropy 1 per unread support bit; AW Thm4.12 algebraic DISJ query Omega(2^n/(n log field))|New W query floor applies only with independent arbitrary table input; no source-aware SAT reduction.|
|CM/head moves|CM=sum live S_t, including still-needed input; original pnp conditions|N^2 scoped explicit parity lower bound, matched scan within polylog/poly(m); no head-motion crossing or compact source CM transfer.|
|Entropy|uniform unqueried parity remains unbiased, Walsh second moment and span|Information-theoretic scope; no general entropy-time relation.|
|Circuit size|canonical physical Q count and U2627, Meyer, Kannan fixed exponent; algorithms-to-lower-bounds|Only conditional J<N with strict exponent slack; no small source-specific pair.|
|Oracle-Levin|original Kt(z)<=c(Kt^NP(z)+1) under H with paid explicit queries|Canonical E generator Kt(F_m)=O(m), log output lower bound m; no unbounded ordinary/oracle ratio.|
|Proof complexity/pebbling/BP|fixed proof systems or DAG constraints|H supplies some polynomially verifiable proofs, not small chosen histories; no mandatory machine simulation.|
|Natural proofs|Razborov–Rudich usefulness/largeness/constructivity under PRG hardness|No cryptographic assumption used or general circuit lower bound from read complexity.|

BGS ordinary oracle collapse P^A=NP^A for PSPACE-complete A, and separation oracle B: pure point-query theorem survives with computations using any FIXED external oracle independent of F, as conditional distribution unchanged. It fails if that oracle supplies F-specific global summaries, which changes acquisition model. AW Definition 2.3 separation uses NP^tildeA not subset P^A; Thm5.1 supplies countermodel NP^tildeA subset P^A, Thm5.3 supplies NP^A not subset P^tildeA (p23 screenshot checked). Giving actual source extension as free oracle is stronger than point access; one evaluation plus bit inner product solves it. This illustrates why the proved restriction alone cannot certify either required barrier bypass. No claim that A/tildeA semantics induce an ordinary compact pair. The indispensable unproved structural step must use source-code properties beyond the pure point-query interface. No circular use of source hardness for acquisition.

## 6. Finite audit and next target

Executed Python exact integer/rational tests on GF(4), GF(8), GF(16), GF(32), GF(256) with explicit irreducible moduli: 5284 span inclusions, 203 exact conditional annihilator-mean identities, 16 probability mass checks, 2000 compatible block counts, 36358 block-annihilator checks, 756 full-span weight controls, 5425 exhaustive small parity transcript cancellations. Total 50042 checks, zero assertion failures. Small fields do not meet asymptotic parameter lengths; audit validates local identities, not the limiting theorem by simulation or unrestricted acquisition. Script retained as run artifact. Main inequalities proved analytically.

Next target: source-specific algorithm that exploits the actual canonical prefix-generation code rather than querying independent table bits. In particular identify a quantified source-bit relation with subcritical physical description on an explicitly proved density of *joint* masked measurements, or prove a source-aware alternative transfer. A fixed-height parity aggregator only reduces branch width, not the cost of authenticating its actual source oracle. Do not repeat generic point-query interpolation or infer unrestricted complexity from the scoped read floor.

References (checked public literature this run):
1. Buhrman and de Wolf, Complexity Measures and Decision Tree Complexity: A Survey, https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf (adaptive coordinate query model; parity proof self-contained above).
2. Trevisan and Vadhan, Extracting Randomness from Samplable Distributions, FOCS 2000, https://lucatrevisan.github.io/pubs/tv00.pdf (low-degree/Hadamard reconstruction antecedent, Section 6 visually checked).
3. Williams, Algorithms for Circuits and Circuits for Algorithms, Thm5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf.
4. Baker, Gill, Solovay, Relativizations of the P=?NP Question, SIAM J Comput 1975, doi:10.1137/0204037.
5. Aaronson and Wigderson, Algebrization, Thms4.12,5.1,5.3, https://www.scottaaronson.com/papers/alg.pdf.
6. Fortnow, Lipton, van Melkebeek, Viglas, Time-Space Lower Bounds for Satisfiability; Buss and Williams, Limits on Alternation-Trading Proofs, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/.
7. Murray and Williams, Circuit Lower Bounds for Nondeterministic Quasi-Polytime: An Easy Witness Lemma for NP and NQP, https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf (common exponent hypothesis).
8. Razborov and Rudich, Natural Proofs, https://eccc.weizmann.ac.il/report/1994/010/.

## Post-intake update
B3 U2637 report 2026-12-14 21:29:44 UTC, commit c4473a38, was retrieved after the initial report. Its Vandermonde counting of t distinct matching sites gives N_h binom(h,t) <= q^(k-t) e_t(I) for ordered variable-size relation fibers. This is complementary source-independent list calibration, not a source-bit-only query theorem and not acquisition. It reinforces the choice to distinguish source-independent counting, coordinate-read complexity, and ordinary source-aware algorithms. No additional closure follows.
