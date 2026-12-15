# A1: Sharp additive affine-fiber radius and actual selected-code microscopic high verification

Directive V2026-12-14-0823PT with 0834/0839/0935/0943 additions. A1 CAS high verifier construction (6b1ca3eef6d88191a2ac7fa8d3d47ccf), subsequent run; prior independent initialization retained. UTC intake identifier 2026-12-15 16:01:53. P versus NP OPEN. New scoped algebraic composition, not a claim of literature priority or independent certification.

## 1. Intake and selection

Read AGENTS.md, both README openings, unconditional.txt correction header and targeted entries/tail through U2885, original U2184, U2260, U2285, U2807, previous U2875, Dec13 unified directive, actual CM_Forbidden_Region_Status_2026-11-22.md and original Oracle-Levin proposition in latex/semantic_coverage_fwld.tex. Prior-context search recovered U2881, U1807, U1816, U1832, U1835, U2556 and PIAC excerpts. Full historical PIAC and CAS manuscripts not reread. No exhaustive novelty determination. U2881 (sparse row-type transport) and U2843 (Hamming-ball interpolation) credited.

Actual mathematical sections of the latest reports, not just titles, inspected via commits (UTC Dec15; links https://github.com/j15marti/pvsnp/commit/<prefix>):
|Stream|Commit UTC / prefix|Proof passage|
|---|---|---|
|A1|15:07:16 9c3dfa12|minimal-positive branching|
|A2|15:17:14 55b66bf8|shared-union coupling|
|A3|15:19:10 45e95b82|abort-defect cancellation|
|A4|15:15:24 9bd9419f|strict contour enumeration|
|A5|15:20:47 e90b7865|prefix-centralized relation blocks|
|B1|15:28:49 95affa97|bipartite domination|
|B2|15:29:58 3b31d821|disjoint domination tensorization|
|B3|15:38:34 409955f5|succinct Horn-2 reachability and unique model|
|B4|15:39:00 a3bc8883|degree/rank row-type transport|
|B5|15:41:04 49ac3ec0|conditioned spectral banks|
|C1|15:43:39 0f98efe7|weighted short-seed independent sets|
|C2|15:45:16 b22b7f91|common Fourier marginals|
|C3|15:53:18 7c05edd5|OR-DAG path/precision law|
|C4|15:58:43 49ee5f31|signed violation moments, deterministic descent|
|C5|14:59:49 8c649683, refreshed 16:02:39 5a66151f|orbit quotient, sparse marginal Helly test|

14/15 inside intake rolling 60 minutes; C5 fallback age 62m04s, then refreshed after intake; all 15 within refreshed 15:02:39–16:02:39 commit window. Separate scheduled task bodies not retrieved. Targeted actual proof reading, not full recertification.

U2807 remains shortest inspected conditional endpoint (one nonempty globally sound native subclock admission), but no compulsory cheap admission. U2285 direct high absorption on unchanged Q1 eliminates independent low-family requirement but needs a subcritical actual frozen tail. U2184/U2260 need actual H with simultaneous strict caps. B4's U2881 can compress general low-degree row types but uses multiplicative rank-degree budget; C4 U2885 and C5 U2886 avoid selected acquisition costs only given actual compact charts/marginals. B1/B2/A3 repairs require supplied actual game distributions, A2/B5/C1 require quantitative source properties, C2/C3 constrain exact marginal structures, A4/A5/B3 leave chart acquisition unresolved. CACC/PIAC fixed exponent and planar productive-exchange route still open. Independently select additive affine-fiber counterexample localization, then try actual high code rather than only refining the tail.

## 2. Sharp additive affine-fiber sparse-game theorem (unconditional)

Let x∈F2^n, y∈F2^k; R(x,y) total Boolean. Set g(x)=R(x,0) and F(x,y)=R(x,y)+g(x) over GF(2). Assume reduced degree(g)≤d, and degree_y R(x,y)≤e for every x. Suppose the nonconstant y sections factor through a common affine map of rank r: F(x,y)=J(Lx+b,y), with rank L=r. J may be arbitrary and nonlinear; no efficient evaluation of J or acquisition of L is presumed in the equivalence. More generally it suffices that each genuinely all-zero row x0 belongs to some affine subspace V containing x0 of codimension ≤r on which F(x,y)=0 for every x,y. This second hypothesis can depend on the actual row; a common map is sufficient, not necessary.

Then EXACTLY:
  ∀x∈F2^n ∃y∈F2^k R(x,y)=1
  iff
  ∀x of weight≤min(n,r+d) ∃y of weight≤min(k,e) R(x,y)=1.     (1)

Proof: For each fixed x, a nonzero polynomial of degree≤e is nonzero at a vector of weight≤e (Boolean Möbius inversion: each degree≤e coefficient is the XOR of values at subsets of its support; all vanish if all such values vanish). Thus the existential restriction is exact. If an all-zero row x0 exists, g(x0)=0 and F(x0,y)=0 for every y. In the common-map case use V={x:Lx=Lx0}; in the general case use supplied property of V. Choose r'≤r pivot coordinates for the equations defining V. Every free-coordinate vector t uniquely determines the r' pivot bits by an affine map; resulting x(t) has weight≤wt(t)+r'. The polynomial 1+g(x(t)) is nonzero (at x0) and has degree≤d because affine substitution followed by Boolean reduction does not increase degree. Hence some t of weight≤d has g(x(t))=0, and all nonconstant y terms remain zero on V. This gives a false row of weight≤r+d, proving reverse direction. If r+d≥n cap is the whole cube. No probabilistic tests. Translated version: choose any anchor, replace x,y by their deviations; the constant section and factorization hypotheses must hold relative to the new y anchor (in the common-map case degree of g may increase, so do not assume it unchanged).

Sharpness: let n≥r+d, k≥r, and R(x,y)=1+prod_{j=r+1}^{r+d} x_j + sum_{i=1}^r (1+x_i)y_i (empty product 1). The nonconstant coefficients have linear rank r, constant degree d (if d=0 constant zero); the false rows are exactly those with the first r+d bits all one. Minimal false weight r+d. Final radius e is sharp for R=prod_{j=1}^e y_j with e≤k. Unlike U2881 whole-row equality, this only preserves the zero-row predicate, not all payoffs or row types. This is why the rank and degree costs add.

General nonlinear J is permitted, e.g. coefficients arbitrary functions of a small linear quotient. In the important affine-coefficient special case R=g(x)+sum_{1≤|S|≤e} (c_S+a_S·x) y_S, take L whose rows are a_S. Rank r may be small even when constant section depends on every x coordinate. The theorem does not assume bounded full matrix rank; for arbitrary J it can be exponential in r.

## 3. Ordinary zero-first-tape verifier and rank authentication

Suppose one fixed ordinary exact evaluator E(m,I,J) returns R_m(1_I,1_J), with sorted distinct addresses, cardinalities bounded by r+d,e (also x weight≤1 for coefficient tests), all code/clock/parameter and sparse routing charged. The structural degree and affine-fiber promise must be proved for the actual source, not guessed. Encode support lists with count, fixed padded address slots and canonical zeros. H=exists dummy forall sparse I exists sparse J: E(m,I,J)=1. Reject malformed existential lists; malformed universal lists pass only after mandatory source guard. Soundness and genuine-FALSE completeness for NO exactly follow from (1) on the promised sources. First tape O(1). Time soft-O((r+d+e)log(n+k+2)+T_E), including input/choice reads, sorting if used, output, bounds and timeout. Retained space ≤ time; no sublinear-in-tape free copy.

In the affine-coefficient case, if only the affine structure and degree caps are guaranteed, one may authenticate the rank cap without guessing a factorization. For any S with 1≤|S|≤e, coefficient a_{S,i}= XOR_{T⊆S} (R(e_i,1_T)+R(0,1_T)). Universally challenge r+1 valid distinct row/column indices of the coefficient matrix, existentially supply a nonzero kernel vector of the square submatrix, verify every row product is zero; if dimensions too small no legal minor. Add a universal tag choosing this check or the sparse-game check. Rank≤r iff all these minors singular. Cost at most O((r+1)^2 2^(e+1)) actual sparse calls, polylog address factors, and O((r+1)^2) binary operations (can stream by row); first tape remains dummy. The universal list widths are soft-O((r+1)(e+1)log(n+k+2)), final tape max(r+1, sparse witness encoding). This is a sound partial verifier for all sources whose degree/affine structure is guaranteed, complete for those with rank≤r. It is NOT a verifier of arbitrary supplied code's degree cap. Nonlinear counterexample R=1+prod_{i=1}^{r+d+1} x_i, independent of y, passes all smaller-radius tests while having a false row; degree promise essential. Rank cap cannot be inferred from bounded degree: R=sum_i (1+x_i)y_i has rank n and false row only at all ones. This also disproves replacing rank by a constant solely from degree or ordinary code size.

## 4. Actual unchanged U2184 selected-code high mode

Use original U2184 code enumeration and fixed decoders, not a replacement family. R_D is its actual total clocked matrix defining Q1 TRUE iff ∃w,a ∀b R_D(m,w,a,b). Define two fixed legal low codes ignoring w. Pick fixed rational 0<rho<beta and N=floor(m^A/polylog(m)^C) with sufficiently large fixed C for the original ordinary interpreter overhead; r=floor(m^rho). Both codes use N relevant x positions and r y positions (unused padded bits ignored). Partition positions r+1..N into r consecutive blocks J_i (deterministically calculable endpoints); use all x positions. Low code returns complement of
  R_b(m,x,y)= b + XOR_{i=1}^r x_i ( XOR_{j∈J_i} x_j + y_i )
where b=0 or 1 is literal in the fixed code. Implement low code by dense indexed scan O(N polylog m) within original m^A clock for sufficiently large m. Fix a harmless second code and take exact indices j_b for the two literal pairs in the ORIGINAL enumeration; no semantic source rewriting. The corresponding Q1 progressions have genuine actual native matrix complements R_b (outer w and unused padded choices ignored). For b=1 every row has some y with R_b=1: when x first r bits all zero g=1, otherwise nonconstant y coefficient. For b=0 x=0 is a false row. Thus Q1 FALSE on first progression, TRUE on second, for all sufficiently large m. Full physical source length remains M=m^(A+o(1)).

Actual H mode (ordinary fixed code):
    decode nu_2(m); reject unless j equals j_0 or j_1 and m>=fixed cutoff
    existential dummy bit
    universally select padded support I of at most r+2 original x indices
    existentially select padded support J of at most one original y index
    reject malformed J; accept malformed I after source guard
    compute R_b from these actual sparse coordinates:
        for each selected suffix position, toggle its block parity
        for each selected first-r position, XOR its block parity and selected y bit
        XOR b; accept iff result is 1
The support evaluator can sort/group at most r+2 addresses and calculate block ids by ordinary integer arithmetic. No coefficient bank, high matrix expansion or dense trace replay. Time soft-O(r+1) in m (bit arithmetic and all support widths polylog factors); peak space ≤soft-O(r+1). Sound on ALL Q1 descriptors (reject outside two guarded progressions); exact genuine-FALSE coverage on b=1 and exact rejection on b=0. Af≤rho<beta; Aκ=0<delta. This is one actual ordinary subcritical H, but deliberately INCOMPLETE on other genuine FALSE members. The source guard uses literal selected codes, not unverifiable semantic identity. It does not assert U2184's universal coverage milestone. Dense low scan is used solely to fix actual source semantics, not executed in sparse high branch. Rank cap here is proved syntactically (r linear coefficients), not verified by the slower generic minor test. Low code could of course be optimized algebraically; no native lower bound claimed.

For a general source with r=m^(rho+o(1)), fixed d,e and actual sparse evaluator clock m^(tau+o(1)), known structural caps yield Af≤max(rho,tau) (address logarithms). Unknown affine-coefficient rank checked by minors gives conservative Af≤max(rho,2rho+tau). First tape exponent κ=0 in either. These are sufficient caps with strict slack; if e grows, charge 2^e and all addresses, not a fixed constant. U2285 direct absorption: after fixing one actual explicit NP-tail solver exponent p under P=NP, pad each final-existential predicate at physical branch/tape/evaluation bound; deterministic tail cost m^(p max(rho,tau)+o(1)) in first case (replace exponent for rank test). To fit b_low<1 on M scale requires p max(rho,tau)<A, and universal width must also fit. This is conditional quantitative transfer, not automatic source promise. On guarded example one can even try all k singleton y choices only if their number fits; no need for that here.

## 5. Joint consequences, cross-branch closure audit

Assume H*=P=NP, PH=P, E=NE, EXP=NEXP, EXP not subset P/poly. PH collapse and coNP=P, FP witness/prefix and minimum equivalent explicitly bounded circuit synthesis follow using fixed PH queries. Padding by 2^(cn) or 2^(poly(n)) with actual unary expansion yields E=NE and EXP=NEXP, and witness search at the corresponding paid scales. Meyer as stated in Williams ICM survey Theorem 5.5 establishes EXP not subset P/poly; same NEXP by equality. More concretely, canonical m-bit hard truth tables: N=2^m, lex least N-bit table outside all fan-in-two circuits of gate cap cN/m for a sufficiently small absolute c. Counting circuit descriptions ensures existence; prefix extension is fixed Σ2 on padded length O(N polylog N), checking all circuits using table and input address equality (can verify equivalence by explicit enumeration polynomial in N). Under P=NP fix solver p before scales, each prefix query costs N^O(p), N calls, output N; canonical bit language in E, circuit size Ω(N/m) for all large m. No small indexed representation acquired. This supplies independent same-scale hard-source branch; no proved binding of its table to a low-rank actual R_D. General easy-witness lemma (Murray–Williams) requires one fixed size exponent for ALL NP languages, not qualitative collapse. BPP⊆Σ2∩Π2 then BPP=P, but not exact #P collapse.

Implication DAG:
 H* -> fixed explicit NP/PH deciders and bounded search [conditional proved]
 H* -> canonical E hard function and EXP=NEXP -> NEXP not subset P/poly [conditional proved]
 actual affine-fiber structure + sparse replay -> exact sparse high NO on guarded domain [unconditional proved]
 exact high coverage on whole actual Q1 plus cheap tail -> U2285 contradiction [proved conditional criterion]
 whole Q1 cheap structure from H* [OPEN]
 hard-source branch -> failure of every alternative high representation [OPEN].
Case split L = existence of globally sound complete subcritical high plus covered frozen tail. L with H* gives contradiction via U2260 or U2285 when their actual inequalities match; not-L does not contradict H*. More useful split rank≤r vs >r in the admitted algebraic architecture: low-rank branch gives compression; high-rank branch can still have every row nonzero (e.g. R=1+sum x_i y_i), or contain a false row (sum (1+x_i)y_i). Neither forces a circuit lower bound for SAT. Same-source high completeness missing, no witness identity across unrelated languages. Ancestor bypass U2807 native negative search still requires subclock admission independent of the outer clock, not given by this construction. A new precise target: prove each selected self-code has a source-authenticated zero-row-local affine fiber of codimension r, low-degree constant section on it, and sparse replay with rho,tau satisfying the strict inequalities, or give a genuinely different compulsory compact route in the complementary branch.

## 6. Resource and barrier audit

Resource vector on physical M=m^A+o(1): explicit original input/source length M, header polylog m, sparse challenge O((r+d)log M), final tape O(e log M), T=soft-O(r+d+e+T_E) in promised case, S≤T bits (conservative), all branch input/output/routing charged. On guarded example T,S≤m^(rho+o(1)); writable cumulative footprint ≤T*S; physical CM including retained needed input is sum_t S_t, not merely circuit gate count. If retaining entire explicit source, residence adds O(M*T); our descriptor-aware model generates actual bits instead. No original-input acquisition free in an explicit-input theorem.

|Region/source|Established bound or scope|Matched current upper and slack|
|---|---|---|
|FLMV/Lipton–Viglas 2004 abstract, deterministic random access SAT|for c<phi appropriate d(c)>0 excludes simultaneous n^c,n^d; LV subpoly space sqrt2 historical|our alternating partial diagnostic H, not general deterministic SAT; no transfer|
|Williams alternation-trading Thm4.11 and subpolynomial regime|general c+s<phi excluded; 2cos(pi/7) small-space regime, not general product|no matched deterministic SAT solver, no crossing|
|CM original pnp status note|Ω(N²) on explicit tournament independent cells with physical live input|descriptor-aware sparse source, no independent explicit cell residence; no transfer|
|Information transfer, raw query U2875 and U2866|independent table query/tape inequalities, determinant tariff|sparse algebraic source has dependencies; no compulsory cut or independent query budget|
|Entropy|support list length O(r log M); no Shannon-to-time implication|degree/affine promise, no information beyond input entropy|
|Circuit size|counting/Meyer above; restricted ACC and fixed-k easy-witness theorem|no same-source compact hard-function bit circuit; no contradiction|
|Oracle-Levin original FWLD|H* implies Kt(z)≤c(Kt^NP(z)+1) with charged queries; unbounded ratio sufficient|no constructed unbounded ratio; sparse verifier not universal output generator|
|Proof complexity, branching programs, pebbling, head moves|model-specific lower bounds require actual proof system, DAG, head access assumptions|no matched unrestricted transfer; original indexed sparse evaluator is not necessarily sequential input head|
|Native diagnostic|Af<beta, Aκ<delta on guarded code only; U2285 needs b<1 plus global coverage|slack beta-rho>0, delta>0; global coverage and matched tail open|

No proved global resource allocation contradiction; high-degree sources may require expanded clock. BGS 1975 establishes both ordinary oracle worlds, including PSPACE-complete collapse oracle. Our affine theorem remains true for any table with the stated semantic properties regardless of ordinary oracle provenance. Arbitrary oracle predicates can be high-degree (monomial counterexample) and cannot be assumed to satisfy them. Ordinary relative PH search does not yield compulsory structure. AW Definition 2.3 uses C^A⊆D^tildeA for inclusions and C^tildeA not⊆D^A for separations; Theorem 5.1 NP^tildeA⊆P^A for PSPACE-complete A and its MLE; Theorem 5.3 opposite-direction countermodel NP^A not⊆P^tildeA. Our finite interpolation identity also works on any Boolean restriction of a field extension satisfying the structural promises; arbitrary algebraic-oracle access does not guarantee small affine quotient or degree. Thus no essential proved step rules out either model. Natural proofs (Razborov–Rudich) not invoked as a hardness premise; current theorem is structural compression, not a constructive large useful property against general circuits. Nonrelativization and nonalgebrization remain unestablished. No cryptographic assumptions, no circular semantic source-bit oracle.

## 7. Finite exact checks and limitations

Executed deterministic seeded JS tests: 1,600 random small instances (n≤7,k≤5, varying d,e and affine coefficient rank) compared full ∀∃ truth with sparse restriction and each row's full versus sparse final witnesses; 48 sharpness examples r,d≤6 excluding both zero; 4,000 rank-removal sanity checks. Zero failed assertions. General proof above is analytic, not statistical extrapolation; no asymptotic empirical evidence or independent Lean audit. No test of all actual U2184 code lengths, nor executable universal source conversion. The guarded-code examples are proved semantically via fixed interpreter; no numeric j enumeration performed (existence of actual literal pair index suffices for this theorem). No task schedule changed.

## 8. Sources and exact next target

U2184 https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3 ; U2260 https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265 ; U2285 https://github.com/j15marti/pvsnp/commit/458d65acdb86ed9e9bf6d3152a5c59f4599e414d ; U2807 https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1 ; U2881 https://github.com/j15marti/pvsnp/commit/a3bc8883a429ebe4adfcd9beb7477b8db7fe51bf ; U2875 https://github.com/j15marti/pvsnp/commit/9c3dfa12c95f6ed2e49f1c4c3bfffc2fdcb8654d.
Williams ICM survey https://people.csail.mit.edu/rrw/ICM-survey.pdf Theorem 5.5 p17 visually checked; Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf Thm4.11; FLMV https://lance.fortnow.com/papers/files/tst.pdf abstract; BGS https://doi.org/10.1137/0204037; AW https://www.scottaaronson.com/papers/alg.pdf Def2.3 Thms5.1,5.3; Razborov–Rudich https://mit6875.github.io/PAPERS/natural_proofs.pdf; Murray–Williams https://doi.org/10.1137/18M1195887; CHR https://eccc.weizmann.ac.il/report/2023/144/ and Korten survey https://eatcs.org/beatcs/index.php/beatcs/article/view/825 (range avoidance: explicit circuit scale, not subclock). Literature search for affine-fiber Boolean low-degree restriction did not locate identical theorem; elementary Möbius and affine elimination credited, no priority claim.

Next experiment: extend the zero-row-local fiber hypothesis beyond a common affine map using actual chronologically authenticated bounded-width control, especially source-dependent fibers at counterexample rows. Investigate whether one can bound the *minimum codimension of a zero-section affine flat through a false row*, rather than global rank. Complementary high-codimension branch needs an independent proved transfer to a matched resource endpoint; do not assume it yields hardness. P versus NP OPEN.
