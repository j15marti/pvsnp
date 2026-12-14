# A3: Implicit hashed union of canonical local repairs and a native trace-hazard floor
UTC iteration identifier 2026-12-14 16:10:45. P versus NP OPEN. Unconditional finite probability theorem, scoped conditional compiler and explicit diagnostic consequence. No claim of literature priority.

## 1. Intake and missing implication

Read current AGENTS.md, coordination directive and targeted unconditional registry entries and tail through U2562; opened original U2184, U2260, U2268, U2271, U2275, U2276, U2412, U2466, U2550, recent U2562, targeted pnp U1063 and the PIAC note opening plus the complete supplied operative PIAC model. This is selective review, not archive-wide recertification. U2556 and U2557 reviewed in index only. U2466 is the closest prior result: an explicit list of t independently sampled flip patches combined by union has a charged d+eta exponent and a first-active adaptive trace hazard guarantee. U2503/U2519/U2534 require neutral XOR repairs and pay parity/overlap issues. Here deduplicate canonical bounded local repairs by their complete physical support; a short common affine hash selects an implicitly exponential subset, and a fixed PH existential membership predicate decodes their UNION (not XOR superposition). This eliminates the materialized list, unrestricted parity and semantic private-neutrality requirements in this mode. Perfect completeness supplies ALL local repairs, but does not control their cross-trace hazards. The exact diagnostic consequence below concerns the literal actual source, not a new wrapper.

Original sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/commit/a45028e338330f343c71024f991490550969664c
- U2271 https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd
- U2275 https://github.com/j15marti/pvsnp/commit/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c
- U2276 https://github.com/j15marti/pvsnp/commit/5c80ea62c860c05519a40e77ffe22990749ed7ba
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2466 https://github.com/j15marti/pvsnp/blob/06d435eb2ffa6f1b67aafb4e2b8e8d43dada3631/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-14_094035Z_first_active_union_repair_pcp.md
- U2550 https://github.com/j15marti/pvsnp/commit/925f2879f6579bb21493d563143d26df949c3ecb
- U2562 https://github.com/j15marti/pvsnp/commit/f5cffee4941b418a15f6ecf9804e40ff75c0a1e0
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (same-realization charged channels only).
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Ben-Sasson, Goldreich, Harsha, Sudan and Vadhan, Short PCPs Verifiable in Polylogarithmic Time, https://people.seas.harvard.edu/~salil/research/polylogPCP.pdf, Theorems 2.5-2.6, pure-language specialization and PDF p5 visually checked. Michael Luby, A Simple Parallel Algorithm for the Maximal Independent Set Problem, SIAM J Comput 15(4):1036-1053, 1986, https://doi.org/10.1137/0215074 and https://courses.csail.mit.edu/6.852/08/papers/Luby.pdf, introductory pairwise-independence technique, printed p1037 visually checked. We use elementary affine hashing, union bounds and first-difference replay, not a PRAM implementation or a claimed new MIS algorithm. No exact count theorem is used.

## 2. Implicit hashed-union theorem (unconditional finite statement)

Let V be any finite adaptive static Boolean proof verifier, seed distribution mu, fixed deterministic baseline b and optional seed filter F. Use actual repeated-address-consistent replays. For each baseline-rejecting selected seed s choose a nonempty repair D_s of at most ell distinct addresses, if one exists, such that V with proof b XOR 1_{D_s} accepts on s. Require D_s to be contained in that successful actual trace (this restriction is optional for the probability proof, but convenient for existence). Canonical choice is minimum cardinality then lexicographically first sorted list of addresses. Seeds without such repair are uncovered. Let R be the repairable seeds. Let D be the set of DISTINCT support lists D_s, not a multiset over seeds. Canonical physical encoding of these lists is injective and fixed width w (pad with count and legal inert records). All repairs flip relative to the SAME b.

For a baseline-accepting seed s let T_s be its actual baseline trace and let H_s={D in D : D intersects T_s}. For a repairable seed s let T_s be its actual accepting trace using its canonical repair, and let H_s={D in D : D intersects (T_s minus D_s)}. Write h_s=|H_s|. In the second case D_s is not in H_s. Baseline-accepting seeds need not pass F. Let p0=mu(baseline accepting), lambda=mu(R), C=sum_{baseline accepting s} mu(s)h_s, and J=sum_{s in R}mu(s)h_s.

For any integer k>=0, p=2^(-k), choose a uniformly random binary k by w matrix A and k-bit shift c. Mark support D iff A enc(D)+c=0 over GF(2). At k=0 every support is marked. Each support has mark probability p and distinct supports have joint mark probability p^2, by independent uniform affine rows. The resulting ONE static proof is

    B_{A,c}(j)= b(j) XOR 1[exists marked D in D containing j].

Then there exists a single common hash seed (A,c), chosen BEFORE verifier randomness, for which actual acceptance is at least

    G(p)= sum_{baseline accepting s} mu(s) max(0,1-p h_s)
         + sum_{s in R} mu(s) max(0,p-p^2 h_s).

In particular G(p) >= p0 + p(lambda-C)-p^2 J. For p=1 the clipped bound counts exactly the mass of baseline-accepting or repairable seeds with h_s=0. These are sufficient score bounds, NOT upper bounds for the resulting proof or arbitrary compact proofs.

Proof. On a baseline-accepting seed, absence of marked hazard supports guarantees the union proof agrees with b at every actual read, so replay is identical. By the union bound this event has probability >=1-p h_s. On a repairable seed, if its own support is marked and none of H_s is marked, then every bit in its actual accepting trace agrees with b XOR 1_{D_s}. Addresses in D_s remain flipped regardless of overlapping marks (union is idempotent); any other actual trace address remains unflipped. First-difference induction on the adaptive execution, including repeats, gives acceptance. Probability of this event >=p-sum_{D in H_s} Pr[mark D_s and mark D]=p-p^2 h_s by distinct-list pairwise independence. Clip negative bounds to zero and average over actual seeds and the common hash. Some hash has at least the expected bound. QED.

No semantic global neutrality, pairwise disjointness, per-address overlap cap, common repair-incidence rank or exact parity population is required. The hazard bound uses actual traces, not an enumeration of all hypothetical paths. The hash is not a cryptographic commitment; its full physical seed is simply part of a common existential decoder input.

If V has a perfect static proof, every baseline-rejecting seed has a repair with support <= the actual query cap: copy the differing bits of the perfect proof on its actual accepting trace only. First-difference replay proves acceptance. Thus for F=all and ell >= query cap, lambda=1-p0 on every genuine FALSE of the actual perfectly complete U2412 PCP. This establishes local repair existence without acquiring the perfect proof or its full table; it does NOT establish the low hazard requirement. Example of strict architecture improvement over U2466's explicit list: N uniformly weighted unary constraints x_i=1, baseline zero and singleton repair family. At p=1 every repair is selected, B=1 and all constraints accept. Any explicit list of t members of THAT family has score <=t/N. No lower bound on arbitrary wide patches or circuit representations.

## 3. Physical fixed-PH decoder

Use a fixed padded interpreter language on complete explicit tuple (Vcode, descriptor, unary runtime cap, legal seed and address widths, baseline circuit b, optional filter circuit F, unary ell, physical hash matrix and shift, j). For arbitrary supplied codes, require legal deterministic clocked replay, and totalize malformed data by rejection. The interpreter runs ordinary bounded-time bit reads of the explicit baseline circuit; no proof-oracle cost is waived.

For a candidate sorted padded support D, checking nonempty size<=ell, actual baseline rejection, filter selection, successful replay under b XOR membership(D), and D contained in its reached address set is deterministic polynomial in this full input. Canonical(s,D) is this test plus the universal check of every smaller candidate D' (ordered cardinality then lex). The latter has a polynomial witness domain in the full padded tuple, not in an unpadded binary cap.

Membership of j in the marked union has fixed Sigma2 predicate:
    exists actual legal s,D:
        Canonical(s,D) AND j in D AND A enc(D)+c=0.
All support, seed and alternate-support bits paid. D is hashed by support, not owner seed, so duplicate repairs cannot increase the physical or probabilistic hazard population. XOR with the deterministic baseline gives a fixed PH total BIT language (e.g. Delta3). This is an ordinary finite quantifier construction, independent of the number of distinct supports. No sum of exponentially many parity bits or explicit enumeration of supports is involved.

Pseudocode:
    verify the complete interpreter input and mandatory caps
    base = Eval(b,j)
    hit = fixed PH predicate above on complete explicit tuple
    return base XOR hit

Complete input size N includes |b|+|F|, V code, unary clock, descriptor and widths, physical ell address records and hash matrix/shift k(w+1). In particular w=O((ell+1)(address_width+1)). For the actual V of U2412, clock and widths polylog M, choose ell equal to a fixed polylog upper query cap and k<=polylog M (constant k suffices for the illustrative bounds); all non-b,F terms are polylog M. Then N<=M^(d+o(1)) for max of complete b,F exponents d. For larger caps charge the product k*ell*address_width, not just max(k,ell). This is a bound on complete input length, not decoder time.

## 4. Literal high/low transfer and native hazard floor

MARKED CONTRADICTION ATTEMPT: ASSUME P=NP. First fix actual ordinary explicit QBF2 and Circuit-SAT algorithms and the actual fixed PH padded-interpreter BIT decision algorithm with a finite complete encoded circuitization exponent a_*. The latter is a single fixed language including code and unary clock, so it need not be chosen after any fractional cap. Choose rational A>1, 0<delta<beta<1 and the U2184 fixed families, then the actual U2412 proof-oracle V using the charged ordinary computation of Q1 truth on its binary descriptor. BGHSV gives perfect completeness and the actual gap soundness; the full source is generated before the fixed QBF2 decision in that source-language construction, not inside each local proof read. Fix its code and all actual query/clock caps. Choose rho,d with a_* d<rho and A rho<delta; allow strict rational slack. No unknown exponent is presumed small.

Hardwire a good common hash, the explicit baseline/filter and fixed interpreter data into the ordinary BIT circuit family. The resulting deterministic B has complete physical encoding <=M^(a_*d+o(1)). Existence of such a circuit does not imply an efficient search for a good hash/baseline; if algorithmically acquired its entire construction and search cost must be charged separately. The existential high root may supply the circuit directly. There is no hidden whole proof materialization.

Retain the literal U2412 H with cap rho and its deterministic-root sound low subset mode (U2419/U2466). For completeness, R_H:
    validate mandatory actual source, root encoding, padding and clock;
    u supplies y and full hypothetical adaptive transcripts at each actual amplified affine shift, with a legal receipt for every claimed one;
    replay fixed V on these transcripts at their actual addresses;
    accept with dummy z if any shifted replay accepts or any claimed-one receipt fails;
    otherwise z selects an actual reached claimed-zero occurrence and supplies a valid B(j,w)=1 receipt; accept iff genuine.
Mandatory failure rejects; optional malformed challenge handling follows the literal original conventions. All genuine choices selectable. U2412's first-difference proof gives family soundness for EVERY physical root, including nondeterministic malicious B: accepting static proof P_B(j)=exists w B(j,w) controls its genuine shift outcomes. The amplified shift cover exists for score>=2/3, and is impossible on TRUE sources. Whole B, actual shift generators, all witness slots, replay, failed work, routing, parsing and ordinary evaluation cost soft-O(M^rho) in the original bounded-word model; f=kappa=alpha=rho as upper exponents with strict slack.

Low L checks the actual complementary high code (reject all other codes), actual padded v and same mandatory checks/replays; if no immediate high acceptance, try every actual reached zero occurrence with the legal padded zero witness. Accept only on genuine R_H acceptance. For a deterministic B ignoring w, this covers every u at any winning root; for arbitrary malicious roots it is a sound underapproximation. No extra common c or SAT call is needed, one direct row of U2260. Thus q=rho with slack, e=max(delta,A rho), max(1,e)<A; low physical first-tape padding m^delta charged. This is the same H, not a different high accepting the repair structure on trust.

For each sufficiently large m of the actual fixed U2260 (L,complement H) progression, D'<=H<=1-D' implies D'=0 and actual Q1 FALSE. If G(p)>=2/3 for any eligible baseline/filter and physical hash width, the construction supplies a covered winning deterministic root and L accepts it, giving D'=1. Therefore on THIS actual progression, every eligible baseline/filter satisfies G(p)<2/3 for every eligible p. In particular choose F=all, p=1 and ell equal the actual polylog query cap. Perfect completeness makes every rejected baseline seed repairable. Consequently the actual PCP has a strict trace-hazard floor on every eligible compact baseline:

    mu{s: h_s >= 1} > 1/3,
    C+J > 1/3.

The second inequality follows from integer h_s and the first. This is a necessary structural condition on the actual literal V and its actual diagnostic progression conditional on the marked hypothesis and fixed resource contracts. It is not a lower bound on arbitrary local repair families, an unrestricted PCP circuit lower bound or evidence that P=NP is false. The new acquisition target is a baseline and canonical repair order/eligible filter (all charged) with G(p)>=2/3, or a proof that this hazard floor contradicts another collapse-derived property. The latter is not obtained. END MARKED CONTRADICTION ATTEMPT.

## 5. Decisive failed inference: canonical local repairs need not yield global coverage

For each i in [N] fresh tagged pair (x_i,y_i), test x_i OR y_i and NOT y_i, independently uniform over the 2N tests. Baseline all zero, and address order y_i before x_i. Each rejecting OR test has two singleton repairs; its canonical repair is {y_i}. Each negative unary test already accepts. Every rejecting seed is repairable, ell=1, and there is a simple perfect proof x_i=1,y_i=0. Nevertheless EVERY subset of the entire canonical support family gives exactly 1/2 acceptance: selecting {y_i} exchanges one accepted test for another. For this family h_s=0 on repaired seeds and h_s=1 on baseline-accepting seeds, so G(p)=1/2 for all p, attaining the bound. The failure is canonical choice relative to the common baseline, not the absence of any globally helpful local repair. Other order, filter, baseline or a different patch family can escape.

Conjoin the tagged independent module to the actual source PCP. The added verifier preserves perfect completeness and soundness and has only O(log N) extra seed/address bits and at most two added reads; taking a power of two N=2^(c bitlength(m)) with fixed integer c makes extra work polylog M. Restriction of any successful proof to old coordinates has at least the combined score, and extension by x=1,y=0 preserves the old score with soft-linear tag routing cost. If the old part starts at a perfect proof, any union of auxiliary canonical repairs still has score 1/2; edits to the old part cannot raise combined score above auxiliary score if only those auxiliary repairs are allowed. This counterexample is a modified V with its OWN H*/L* progression; it is not an identification of this pattern in the literal V. Thus locality and perfect completeness alone cannot yield the required hazard bound for the specified canonical-order architecture. The native floor in section 4 is on unmodified V and uses no such wrapper.

## 6. PIAC and U2276 audit

For the separate canonical hard-function source, a fixed padded BIT evaluator with actual exponent a_* and complete input exponent d(k) would give a deterministic static proof circuit exponent b(k)<=a_*d(k), only if the actual source PCP has sufficient hash-union coverage. A paid one-round protocol sends the entire circuit before randomness; with a fixed complete verifier-realization exponent t>=1, the audited sampled-strategy result gives E(k)<=(t+1)a_*d(k), hence the sufficient crossing a(t+1)a_*d(k)<k. The existence of hash advice is nonuniform and charged as part of the root. Neither d(k)/k nor source hazard coverage is obtained; no transfer of a nonuniform PIAC implication to the uniform CAS verifier.

U2276's optimistic low test is not established sound for all residuals. Cook-Reckhow qualitative polynomial proof existence under NP=coNP provides neither required subcritical physical refutation size nor fast checking; no reflection used. U2268 positive envelopes and U2271 directional owners remain alternative literal low interfaces, not assumed available. Here the deterministic subset low is directly sound against actual R_H. Finite diagonal and union steps may be compatible with appropriately charged relativized variants; ordinary PCP construction and BIT circuitization do not establish an oracle separation or nonalgebrization. No natural-proofs property, exact counting, ETH/SETH, cryptographic assumptions or deterministic FLMV/Williams resource crossing asserted.

## 7. Executed finite audit

Python seeded random (2563): 300 systems of 2-8 arbitrary binary adaptive decision trees on 4 Boolean addresses (depth 1-4, random early termination, repeated addresses allowed), random positive integer weights, random baseline and cap ell in 1..3. Enumerated the canonical accepting support with actual-trace containment; deduplicated supports; independently computed all actual hazard sets. Enumerated all affine hash matrices/offsets for k=0,1,2 on 4-bit support masks (1+32+1024 hash outcomes per system). Actual complete replay on the union checked every protected event. Compared exact rational expected scores to clipped and raw bounds.
- 317,100 hash outcomes
- 799,803 protected-trace checks
- 900 expectation comparisons, 441 strict
- 87 duplicate support merges
- 610 system/k pairs with a best hash beating the baseline
- 8,190 exhaustive decoy subsets for N=1..12
- zero discrepancies.
Reproducible core pseudocode:
    for each system, b, ell:
        D_s = first accepting support sorted by (popcount, mask), contained in replay trace
        family = distinct nonempty D_s
        for k in 0,1,2:
            for k affine rows over 4-bit masks plus offset:
                marked = {D in family : all rows vanish on D}
                union = OR of marked masks
                replay every seed on b XOR union
                assert protected baseline/repair events imply acceptance
            assert exact average score >= G(2^-k)
The experiments do not implement the efficient PCP, fixed PH interpreter or asymptotic resource profile.

## 8. Next smallest edge and limitations

Attempt to show that a compact source-authenticated repair selection on the ACTUAL U2412 PCP avoids the strict native hazard floor by exploiting shared trace dependencies, rather than improving rank or parity of private-neutral repairs. The all-local-repair acquisition has been established under marked collapse, and the implicit exponential union decoder is paid; the exact missing property is G(p)>=2/3 within the actual physical baseline/filter/order caps. Canonical minimum-support decoy shows why existential local SAT alone cannot prove it. The actual efficient PCP was not instantiated end-to-end. All repository review was targeted, no external formal verification or literature priority claimed. P versus NP OPEN.
