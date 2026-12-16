# Injective tagged relative samplers: exact algebraic inversion versus bounded decoding

A3 CAS high circuit acquisition | subsequent run, independent initialization retained | directive V2026-12-14-0823PT and 0834/0839/0935/0943 supplements | intake 2026-12-16 00:05:29 UTC.

**Status: P versus NP remains open.** Finite scoped theorem below is unconditional; native acquisition and exclusion consequences are conditional on H = P=NP. No independent end-to-end certification.

## Coverage and selection

Read AGENTS.md, README openings in both repos, unconditional.txt header/corrections and relevant entries including U2807/U2809/U2276/U2918/U2986 and recent entries through U2994, original relevant passages, pnp CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex oracle-Levin proposition. Retrieved prior sampler and PIAC material. The following timestamps are UTC report identifiers and separately recorded completion-result timestamps (not asserted to be Git commit times). All 15 streams were accessed through actual mathematical passages, not only summaries; separate completed-result excerpts also obtained, truncated. A1/A2 were refreshed after intake. Some initial report identifiers preceded the rolling hour; latest available was used then refreshed as noted.

|Stream|Report ID time UTC|Completed-result time UTC|Content examined|
|---|---|---|---|
|A1|Dec16 00:02:13|Dec16 00:07:49|U2995 unique minimal Horn core and redundant symbolic proof|
|A2|Dec16 00:01:34|Dec16 00:09:40|U2996 tape-local periods, support-homogeneous cosets|
|A3|Dec15 23:09:17|Dec15 23:16:28|U2986 terminal minimax|
|A4|Dec15 23:12:17|Dec15 23:21:03|U2987 clocked receipt calibration|
|A5|Dec15 23:19:34|Dec15 23:25:42|U2988 causal suffix viability|
|B1|Dec15 23:24:34|Dec15 23:28:53|U2989 local marginal LP and dual|
|B2|Dec15 23:26:36|Dec15 23:31:35|U2990 modular permutation/potential|
|B3|Dec15 23:25:28|Dec15 23:33:29|U2991 local rank-one visibility|
|B4|Dec15 23:35:05|Dec15 23:37:47|U2992 affine native domination|
|B5|Dec15 23:38:37|Dec15 23:42:02|U2993 stable rank recognition|
|C1|Dec15 23:43|Dec15 23:44:00|relative circuit sampler, recognition gap|
|C2|Dec15 23:48:36|Dec15 23:57:09|growing-block compilation|
|C3|Dec15 23:50:01|Dec15 23:56:27|indexed interpolation phase depth|
|C4|Dec15 23:54:37|Dec15 23:59:35|shared-pool causal sampling|
|C5|Dec15 23:54:15|Dec16 00:00:52|U2994 stable pruning complexity|

A1 initial 23:08:12, A2 initial 23:05:13 (60m16s before intake by identifier, not proof of completion age). Full historical manuscripts and independent peer recertification not performed.

Choose U2807 native range as shortest inspected conditional endpoint, and extend C1's sampler and C2 U2809 systematic-graph moment construction to an injective nonsystematic tagged sampler. U2995 shows redundant symbolic proofs can bypass a hard minimum core; U2993/U2994 show generic compact strategy acquisition may require EXP-scale closure. CACC and PIAC fixed exponent crossing aE(k)<k remain alternatives; no ranking as a proven resolution. U2276's original frozen high verifier and selected portfolio reflection require their own source-specific quantitative hypotheses; no subcritical proof from coNP=P.

## 1. Finite theorem (unconditional scoped)

Let n be positive, 1<=b<m<=floor(n/2), u=m-b, K=2^b, M=2^u. Use polynomial-basis GF(2^n); embed m-bit seeds as the linear subspace V_m of the first m basis vectors, with b high seed bits the tag. Every tag has M seeds. Let tests be any fixed Boolean predicates of n-bit words with fewer than 2^(S+1) descriptions (including arbitrary finite deterministic interpretations). Fix integer R>0, Delta=u-R, delta=2^(-R). Put A=S+b+4, assume Delta>=16+4 ceil(log2 A), and k=max(1,ceil(4A/Delta)). Then there exists F over GF(2^n), degree <2k, injective on ALL seeds, such that for every tag t and every test C,

    |q_t(C)-p(C)| <= max(p(C),delta)/16,

where q_t is the fraction of seeds with tag t for which C(F(seed))=1 and p is uniform n-bit acceptance.

Proof: select 2k independent uniform field coefficients. At any set of at most 2k distinct field inputs, evaluations are independent uniform, by Vandermonde rank. For fixed tag/test let X count accepting seeds, mu=Mp. Expansion of the centered 2k moment has no surviving singleton-index terms. Terms with j distinct indices (j<=k) have absolute expected value at most p^j, since each multiplicity is >=2, and their number is at most M^j j^(2k). Consequently E[(X-mu)^(2k)] <= k*k^(2k)*max(1,mu)^k. Markov at max(mu,2^Delta)/16 gives failure <= k*(256 k^2/2^Delta)^k <= k*2^(-k Delta/2). Here k<=A, Delta>=16+4 log2 A and k Delta>=4A. Union over tags and tests gives <2^(S+b+1)*k*2^(-2A)<1/8. Pairwise independence also gives expected unordered colliding seed pairs binom(2^m,2)/2^n<1/2. Probability of at least one collision is at most this expectation. Union bound <1 proves existence. Explicit coefficient encoding has 2kn bits plus field modulus; no enumeration of seeds is implicit in the representation.

Credit standard limited-independence moments, U2809 and C1's previous relative sampler, not a literature-priority claim. The additional composition is simultaneous disjoint tag-fiber control, injectivity, and exact algebraic inversion below.

## 2. Information retention and bounded decoding

For a K-valued tag classifier P (possibly abstaining) whose equality tests C_t(y)=[P(y)=t] belong to the specified family, use uniform tag and uniform seed within it. If the relative guarantee has constant eta (1/16 above, 1/4 after acquisition below),

    Pr[P(F(seed))=tag] = K^(-1) sum_t q_t(C_t)
      <= (1+eta)/K + eta delta.

Indeed q_t<=p_t+eta max(p_t,delta)<= (1+eta)p_t+eta delta and sum p_t<=1. For randomized classifiers average over fixed tapes if each tape's tests satisfy the same cap. Disjointness per fixed tape is essential. Injectivity gives H(tag|output)=0 and I(tag;output)=b bits exactly. No conversion of this information-theoretic distinction into a general computational lower bound.

For the test of any one tag image, q_t=1 and p=M/2^n<=1/2. Therefore that image membership test cannot occur in the bounded family. The full-image membership test similarly has p=2^(m-n) and q_t=1. A sound negative test for the entire image has q_t=0, hence p<=eta delta; union over at most 2^B receipt choices gives density <=min(1,2^B eta delta). Credit prior C1/U2809 relative density analysis; not a new pointwise exclusion. A hardwired singleton outside the image has tiny density and is permitted.

## 3. Deterministic exact algebraic inverse and fiber count (unconditional)

For supplied dense explicit F, let e_i be the field-basis seed directions, V_i their first i-dimensional span, and L_i(Z)=product_{v in V_i}(Z-v). L_0=Z. By the coset decomposition V_(i+1)=V_i union (e_i+V_i), inductively

    L_(i+1)(Z)=L_i(Z)^2 + L_i(e_i)L_i(Z).

These are additive linearized polynomials in characteristic two, and squarefree since the roots in the product are distinct. For g=F-y nonconstant, compute r_0=Z mod g and r_(i+1)=(r_i^2+L_i(e_i) r_i) mod g. Evaluate all L_i(e_i) using the scalar recurrence in O(m^2) field operations. Then

    G=gcd(g,r_m)=gcd(g,L_m),   deg G=|{seed:F(seed)=y}|.

The monic gcd is squarefree. If F is injective on V_m, G has degree 0 or 1; the latter yields the unique seed from the constant coefficient of the monic linear factor, with its tag read from the basis coordinates. Constant g!=0 yields zero roots; identically zero yields 2^m and cannot occur for an injective map on a nontrivial seed space. For a tagged coset a+V_u, replace L_m by L_u(Z-a). Schoolbook modular arithmetic and Euclid give a conservative O((m+1)(d+1)^2+m^2) field-operation count for degree d=deg F (inversions counted as field operations), polynomial bit time in n,m,d including input and output. Explicit coefficient arrays and scalar data retained; no claim of sublinear physical space or a sharp bit-machine exponent. Nonmembership also has a Bezout certificate A*g+B*r_m=1 of polynomial coefficient size, with the recurrence authenticated; deterministic gcd is already sufficient. This applies to dense explicit polynomials only, not arbitrary succinct circuit polynomials.

## 4. Fixed-PH acquisition (unconditional complexity upper; deterministic acquisition conditional H)

Fix j independently of n. Tests are encoded bounded ordinary machines with at most j alternating blocks; total description including advice/label <=S bits, block widths and matrix running time bounded by unary cap X. Reject malformed encodings, fix quantifier and timeout semantics. Physical input includes all caps, n, tag and seed widths, R,k and complete field/coefficients. No free access to an oracle or truth table. For one tag/code, exact zero and deterministic upper-relative approximations within factor 1+e, e=1/128, for both p and q use Stockmeyer approximation relativized to the fixed-PH evaluation predicate, in FP with Sigma_(j+2) oracle. Normalize counts by their explicit binary domain sizes. Accept the candidate only if every tag/code obeys

    |p_hat-q_hat| <= max(p_hat,delta)/8,

and no pair of distinct seeds collide. Irreducible binary modulus checked by repeated squaring/gcd. With A0=max(p,delta), the exact 1/16 guarantee implies acceptance: difference estimate <= A0*(1/16+e*(2+1/16)) < A0/8. Conversely, letting D=|p-q|, acceptance implies D <= (1+e)A0/8+e*(2 A0+D), hence D<A0/4. Injectivity checked by universal pair of seed strings. Universal tag/code checking with deterministic Sigma_(j+2) oracle is in Pi_(j+3), and prefix extension for existence of a coefficient/modulus completion in Sigma_(j+4). Lexicographic search makes O(n(2k+1)) decisions on fully padded inputs. No exact #SAT, no runtime proportional to 1/delta, no expansion of all tags or seeds. Under H, choose one actual polynomial decider for this fixed prefix-extension language including universal interpreter overhead, and charge all query construction and copying, before choosing scales. Search always succeeds on valid parameters by section 1.

## 5. Same native range and exact cost (conditional H)

Use unchanged U2807 efficient clock-blind plain universal machine with public n,s, fixed-header raw payload, external W, and n-bit completed output. Set s=floor(n/2), ell=ceil(log2(n+2)), W=2^(ell^2), S=2^floor(sqrt(ell^3)), X=(S+n)^a for fixed integer a covering ordinary supplied-coefficient polynomial operations. All schedules computable by integer arithmetic. Use one fixed generator header of actual length D0, payload m=s-D0-1, b=floor(m/3), u=m-b, Delta=ceil(n^(3/4)), R=u-Delta. Derive m from raw payload length; the generator receives no hidden clock or free header length. For all sufficiently large n, R>b, Delta satisfies section 1, all programs have length <s, and the full test and coefficient caps are quasipolynomial in n. Fix the actual collapsed solver and interpreter exponent p before n is taken large. Cold generator, including canonical modulus/coefficients search, field arithmetic and printing, takes (X+n k+S+n)^O(p)=2^O(ell^1.5) time, polynomial in physical caps. Peak storage <= time; explicit query volume <= charged time; deterministic valid executions have no failure; CM <= coarse quadratic time bound including retained input and working bits. Native slack ell^2-O(ell^1.5) tends to infinity. Every raw seed prints F(seed) in time <W, and global injection gives 2^m distinct actual native outputs, partitioned into disjoint equal tag images. No coefficients stored in the short program.

Tag prediction under bounded tests of size S and matrix clock X is at most 5/(4*2^b)+2^(-R)/4, almost random guessing, despite exact information retention. Supplied-coefficient inversion is polynomial. There is no paradox: the full encoded coefficient witness may exceed S; uniform regeneration may exceed the test clock X, even though it fits W. With Delta=n^(.75)+O(1), raw coefficient budget is O(n(1+(S+b)/Delta))=O(S*n^.25); taking Delta=Theta(n) instead gives O(S) bits with weaker relative-density precision, not a proven strict encoding-cap crossing. The optimizer cannot assume a smaller representation.

**Decisive counterexample to range substitution.** The image of F is a subset of the full native range, not equal. Under H, a fixed short program can regenerate the same canonical F (the original generator header length D0 is now a fixed constant), then lex-select a word outside its image using the polynomial supplied-coefficient membership algorithm and NP prefix search. There are such words since m<n. Total cold time is again 2^O(ell^1.5)<W, so that word is a genuine native positive despite being outside the image. This proves that even exact algebraic nonmembership in the sampler cannot serve as a negative admission for the full native machine. No assumption of a free soundness oracle.

## 6. Joint collapse and cross-branch DAG

H=>PH=P and coNP=P, explicit bounded synthesis and prefix optimization (fixed PH); H=>E=NE, EXP=NEXP by time-constructible padding, charging the complete 2^O(d) or 2^poly(d) strings and polynomial simulation. Meyer (Williams survey Thm 5.5) gives H=>EXP not subset P/poly, hence NEXP not subset P/poly under EXP=NEXP. Direct proof of a stronger E consequence uses lex-first truth table of N=2^d bits outside all size cN/d bounded-fan-in circuits (or their constant relative Hamming neighborhoods for sufficiently small c and fixed error <1/2), by counting and fixed-PH prefix search on explicit tables. This is a separate E-scale construction. For this specific quasipolynomial-in-N native W, unary-W simulation and prefix search put its canonical nonmember bit language in EXP under H; do not infer E for it from padding. All five H* components retained, but none gives compact circuit upper bounds for those hard tables.

DAG: H* -> fixed-PH coefficient search -> native tagged image (proved conditionally); finite theorem -> tag invisibility and exact supplied-coefficient inversion (proved); native image complement -> native nonmembership (false, section 5). Independent H* -> hard EXP source (proved). Missing edge: H* -> at least one globally sound nonempty negative admission for the actual full range with fixed PH and paid subclock prefix selector. Then U2807 -> contradiction (conditional). For a fixed actual selector exponent p0 and physical admission cap B=2^floor(log2 W/(2p0)), polynomial cold cost with n/padding absorbed is W^(1/2+o(1))<W; existence not derived. For other native W, do not reuse the generator schedule without checking cold time.

Exhaustive branch split L = qualifying sound subclock negative admission exists: H* and L impossible by U2807; H* and not L currently consistent with all demonstrated constraints. Tag decoder within cap impossible on this same constructed source under H*, while its complement is consistent with above inversion/generation upper. FP=#P might remove approximate counting but supplies no source binding; its negation is not a contradiction from H. A1 U2995's redundant symbolic proof bypass is genuine for its constructed Horn source, not compulsory for this native machine. Alternative PIAC/CACC fixed-exponent crossing and planar constructive exchange not closed. No unconditional separation or unsupported closure odds.

## 7. Resource and oracle audits

|Resource|Applicable statement/model|Current crossing status|
|---|---|---|
|Time/space|Williams Thm4.11 SAT product in stated random-access model, historical FLMV and Lipton–Viglas small-space bounds|No same-machine SAT time-space upper established; generator time/space charged only for positive range|
|Information transfer|I(tag;output)=b, bounded classifier bound|No transfer to arbitrary communication, cell-probe or head moves|
|CM|pnp original cumulative live storage, explicit tournament input model|Upper coarse T^2; no compact-to-explicit lower transfer|
|Entropy/description|collision count, tag information; native <s program census|No lower bound on unrestricted time from Shannon entropy|
|Circuit size|Meyer conditional hard EXP, counting, Kannan fixed-k and algorithms-to-lower-bounds restricted hypotheses|No compulsory same-source small circuits; fixed-k bounds not universal NP separation|
|Oracle-Levin|FWLD Kt ordinary <= c(Kt^NP+1) with paid explicit queries under H|No unbounded ratio proved|
|Proof complexity/pebbling|U2276 selected portfolio and U2995 restricted source; no general succinct proof cap|No universal reflection, acquisition or matched graph restriction|
|Native clock|U2807 sound nonempty admission plus actual subclock selection|Strict conditional crossing; new sampler only generates positives|

Ordinary oracle audit: BGS gives oracles collapsing P^A and NP^A (e.g. PSPACE-complete A) and separating them. Finite moment, injection and algebraic inverse work for arbitrary specified tests including oracle-defined tests. Acquisition can relativize with matched oracle computations; an oracle-aided generator cannot be treated as an ordinary oracle-free native program. No nonrelativizing decisive implication proved. Algebraic oracle audit: AW Theorem 5.1 has NP^{tilde A} subset P^A for PSPACE-complete A with multilinear extension in PSPACE; Theorem 5.3 has NP^A not subset P^{tilde A} for another pair. Explicit univariate arithmetic here is not an algorithm to evaluate arbitrary algebraic oracles. Neither convention is bypassed. Natural proofs: the bounded tagged sampler property is not a constructive large useful property against all general polynomial circuits; no Razborov–Rudich bypass established. No ETH/SETH or cryptographic assumption.

## 8. Finite tests and next target

Executed exact finite-field/rational Python checks: subspace root tests 4092; fiber counts 22860; unique inverses 2753 (subset of fiber counts); collision expectation cases 5; moment bounds 1440; tag decoding cases 1196. All passed. These do not implement a collapsed solver, prove asymptotic separation or independently certify the full native interpreter.

Next: attempt redundant indexed symbolic non-emission proofs for the unchanged machine (not the sampled image), possibly retain both mismatch branches to avoid reconstructing source output bits, as in A1 U2995. Prove sound local rule checks and either compulsory actual negative coverage at an explicit cap or a new necessary cross-branch contradiction. In particular, do not replace temporal non-emission authentication by an exact but incomplete image-membership test.

## Sources

- U2807 original: https://github.com/j15marti/pvsnp/blob/eab09e171b804451ec9e03d9d73bde6d3df3acd1/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-15_084014Z_adaptive_negative_certificate_rank_saturation.md
- U2809 systematic graph sampler and fixed-PH acquisition: https://github.com/j15marti/pvsnp/blob/1b4228cea8841771199a69aabe9f14f5720a9fcb/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-15_084641Z_adaptive_implicit_exponential_graph_census.md
- C1 previous relative sampler: https://github.com/j15marti/pvsnp/blob/d87d063db03bb729bdfe9fc8b159420302d353ae/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-15_2343Z_adaptive_relative_circuit_sampler.md
- U2276: https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- A1 U2995: research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-16_000213Z_adaptive_horn_core_symbolic_separation.md
- A2 U2996: research/three_spine_agents/A2_cas_quantified_consistency/2026-12-16_000134Z_adaptive_partial_exposure_rank_compiler.md
- Stockmeyer, On Approximation Algorithms for #P, https://doi.org/10.1137/0214060 (fixed relative error deterministic PH-oracle approximation, exact zero).
- Schmidt, Siegel, Srinivasan, Chernoff-Hoeffding Bounds for Applications with Limited Independence, https://doi.org/10.1137/S089548019223872X (standard moment technique; explicit proof above).
- Williams, Algorithms for Circuits and Circuits for Algorithms, https://people.csail.mit.edu/rrw/ICM-survey.pdf Theorem 5.5 (Meyer conditional result).
- Williams, Alternation-Trading Proofs, https://people.csail.mit.edu/rrw/automated-lbs.pdf Theorem 4.11 (SAT time-space product in stated model); FLMV https://lance.fortnow.com/papers/files/tst.pdf.
- Baker, Gill, Solovay, https://doi.org/10.1137/0204037.
- Aaronson, Wigderson, https://www.scottaaronson.com/papers/alg.pdf Theorems 5.1 and 5.3.
- Murray, Williams, https://doi.org/10.1137/18M1195887 (easy-witness hypothesis not supplied here).
- pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex original scoped resource definitions.

No unconditional registry number assigned here pending concurrent index/overlap check. This is a scoped advance, not a proof of P!=NP or P=NP.
