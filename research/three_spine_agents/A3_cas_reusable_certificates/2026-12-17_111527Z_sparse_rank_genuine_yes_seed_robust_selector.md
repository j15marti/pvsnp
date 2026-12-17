# A3 | Genuine-YES marked-seed inversion and robust shared-selector error floor

Directive: five teams, 2026-12-16, Spine 3, witness recovery. A3 (6b1ca3f045708191af65f3484d0a0cc4). Continuation of U3310; P versus NP OPEN. Intake 2026-12-17 11:03:31 UTC; report 11:15:27 UTC. Theorems below are scoped, not unrestricted MCSP search-to-decision or a priority claim.

## 1. Intake and source audit

Read AGENTS.md, both repository README openings, index header/corrections/relevant tail through U3320 (3,075,566 characters retrieved, not all historical proofs), previous A3 U3310 actual proof (59bf1a28), B3 U3316 (735ab6b4), C3 U3318 (7e7efacf), C3 U3287 (bed4ade0), A1 U3274 actual extraction proof; pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex 438–467. Root Sparse_Cover.md returned 404; recovered all 49 lines from Library libfile_2bf4df83a7f08191b5c3fe02fbeac372. Both repository searches for sparse selector failure returned no commits; targeted searches for U3287/U3274 recovered related results; no comprehensive novelty audit.

Latest located substantive commit timestamps UTC Dec17, actual mathematical passages sampled (not full independent recertification):
A1 10:13:19, refreshed 11:09:38 fdfe36ac U3320 field-multiplier hard basis/local-global acquisition;
A2 10:12:37 ec086e00 U3306 fractional matching;
A3 10:20:05 59bf1a28 U3310 partial hidden selector;
A4 10:13:44 cbcb89df U3308 nested restriction;
A5 10:20:53 43dad98f U3309 finite-stage reflection;
B1 10:24:36 76f091e7 U3311 histogram trades;
B2 10:39:02 fc9a5566 U3312 sparse repair;
B3 10:49:32 735ab6b4 U3316 hidden separator;
B4 10:39:14 8eace0c4 U3313 cut-copy;
B5 10:43:59 f16e0c56 U3314 observability;
C1 10:59:34 14c6c1d6 U3317 splice mask;
C2 10:48:23 0cde59b04 U3315 tensor parity;
C3 11:01:57 7e7efacf U3318 genuine-gap oracle mark;
C4 09:57:13, refreshed 11:08:27 7ca0b8ab U3319 GF16 flats;
C5 11:01:31 e108f520 keyed observability.
Commit URLs https://github.com/j15marti/pvsnp/commit/PREFIX . At intake 14/15 in rolling hour, C4 66m18s old; C4 refreshed afterward. Separate saved-result retrieval succeeded 15/15, 13 truncated; C5 11:03:05 fresh, A4 05:25:08, A5 08:25:52, other 12 Dec16 13:17–16:04 UTC. No inactivity inference; repository proof evidence takes precedence.

C3 U3318 varies a gap completion to hide one marked accepted gap table. Here the decider is held fixed and the recovered object is a seed for a supplied source-independent generator, even for a genuine YES target. B3 U3316 freezes hidden-block residuals, while U3310 checks chronological residuals after partial hidden selection. Both give a nonzero polynomial whose zeros include all successful sparse inputs. That common property is the source of the second theorem. A1 U3274 provides the explicit syntax inversion comparison, C3 U3287 the entropy-efficient sparse generator. B2 U3312 repairs reachable sketches but does not acquire the required seed. Other teams' cut/field/observability results concern different interfaces; no additive gate charge inferred.

## 2. Genuine-YES marked seed theorem (unconditional)

Fix 0<beta<1 rational, c sufficiently large fixed, N=2^n, s=floor(N^beta/(cn)), w=floor(s/n), and sufficiently large n with 1<=w<=N/n^4. All weight<=w tables are genuine YES. Work in ordinary acyclic fan-in-two Boolean gates, free constants/complements/fanout. M counts nonlinear gates separately.

Use C3 U3287's explicitly constructible exact Ball_w generator G0 with r raw bits, r<=w log2(N/w)+4w and ordinary size O(N+w n^4)=O(N). Cardinality forces r>=log2 V(N,w), so r=Theta(w log(N/w))=Theta(N^beta/n) for the original radius. C3's construction uses entropy-efficient packed support and HR reverse routing, not free output generation.

For v in {0,1}^r define G_v(a,z), a one-bit raw input and z in {0,1}^r:
- a=0: output G0(z) if nonzero, otherwise e_1.
- a=1: output zero if z=v, otherwise e_1.

All seed assignments are sound; the full image is exactly Ball_w. Every nonzero original output persists in branch 0, zero attained uniquely at (1,v). b=r+1<N for large N. Nonzero test OR tree, equality on r bits and output mux cost O(N+r), giving ordinary size O(N). One programmable circuit per fixed v; no external modes and no unknown truth-table input in generation. Mark v stored as explicit constants in that circuit.

Hold any valid Gap-MCSP decider D fixed, even across all queried lengths and all v, and permit arbitrary adaptive use of D. A classical algorithm that only accesses unknown G_v by point evaluations (even full N-bit replies), uses p bits of v-dependent advice, at most Q generator queries and a list of at most R full candidate seeds, with success probability >=1-epsilon for every v at finding the unique seed of zero, obeys

    2^p (Q+R) >= (1-epsilon) 2^r.

Proof: use baseline B equal to G_v except that branch 1 always emits e_1. Fix common random coins and one advice string. Follow baseline transcript, including all D calls; at most Q different marks queried. For all other marks the identical transcript gives the same list, containing at most R possible correct seeds. Union over the 2^p advice strings, average over uniform v and coins. Worst-case success gives displayed inequality. Deterministic exact case epsilon=0. Offline generator queries count in Q and any generator-specific auxiliary information counts in p. With polynomial Q,R, fixed epsilon<1, p>=r-O(log N). No advice and R=1 requires Q>=2^r-1 deterministically. All direct queries D(G_v(seed)) and D(0) are genuine YES; any other promise-safe queries to the same D do not reveal mark information on the common transcript. D arbitrary gap behavior fixed, not a change of source.

This is NOT a lower bound for recovering any small address circuit for zero (which is trivial). It is source-bound inversion of an actual joint generator. Full point responses are charged NQ bits if materialized, queries bQ, advice p, list emission bR; inequality holds even if local work unrestricted. No claim that p advice bits are automatically Sparse_Cover external modes.

Explicit syntax countercontrol. With actual wrapper syntax, v is directly available from equality literal polarities. For an arbitrary sparse y use A1 U3274's exact capped extraction O(N+w n^7)=O(N), then U3287 canonical packing poly(n) per support slot (sorting/packing O(w n^3)). For zero output (1,v), otherwise (0,z) with G0(z)=y. Overflow rejects arbitrary nonsparse inputs, never silently treats them as legal. This yields ordinary O(N) circuit for a common valid seed, no oracle or adaptivity. Lower for any ordinary fan-in-two selector S:{0,1}^N -> {0,1}^b correct on Ball_w: 0 and e_i have different seeds for every i, so every input is essential. Prune unused gates; each undirected component of used DAG must have an output, hence number components <=b. With G_S gates and N input vertices, pin count 2G_S>=N+G_S-b (extra constant vertices only strengthen). Thus G_S>=N-b. Theta(N) is exact power order for this family, not a nonlinear gate lower nor a coefficient optimality claim.

Algebraic countercontrol. Give access to multilinear extension of the first output coordinate over GF(4), with nonbinary alpha. On a=1 the output is 1+prod_j l_j(z_j), where l_j(z)=z if v_j=1, 1+z otherwise. Query all z_j=alpha except z_i=0. All other factors are nonzero, so output equals 1 iff v_i=1. Exactly r queries recover v. Thus this Boolean point-query lower is not invariant under algebraic access. No assertion about arbitrary algebraic-oracle separation.

## 3. Robust shared-selector theorem (unconditional)

Fix one ordinary XOR/AND generator G with b<N raw bits, M actual binary ANDs, q=b+M, full Ball_w coverage. Output affine in formal raw/AND coordinates; 0 and units imply row rank N, k=q-N>=0. U3310's raw-first chart extends output rows by t raw rows and k-t actual AND rows in chronological order. All unselected coordinates are affine in y and earlier selected coordinates. For fixed hidden raw values, evaluate selected ANDs and check each unselected AND residual. Exactly valid executions satisfy all residuals by topological induction.

Let an actual shared selector compute H candidates for ell specified independent hidden raw coordinates (0<=ell<=t) with m ANDs. A table succeeds iff at least one entire candidate extends to one actual seed. Permit errors on E tables inside Ball_w. Choose any omitted y0 (exists since b<N). For each candidate j evaluated at y0 and each of 2^(t-ell) assignments to remaining raw chart bits, fix one violated residual. As a function of y and formal selected values, degree <=k-t+2: at most k-t chronological AND evaluations and one checked product, Boolean reverse substitution increases degree at most one per gate. Product of these H 2^(t-ell) factors equals 1 at y0 and vanishes on every successful y in Ball_w. Substitute actual selector once, reversing its m AND substitutions; resulting nonzero Boolean multilinear P has degree <=

    D=m+H(k-t+2)2^(t-ell).

For B3 U3316, an analogous product freezes one infeasible local block per actual selected separator candidate. With L candidates and maximum local dimension h, its degree cap is D=m+3L V(h,2), or D=m+L(h+2) if all local residuals are affine in local coordinates. These use that theorem's actual decomposition and same selector, not unrelated witness bits.

Lemma: any nonzero multilinear Boolean polynomial of degree d<=w has at least V(N-d,w-d) nonzero evaluations on Ball_w. Choose support I of a degree-d monomial with coefficient 1. For every outside assignment of weight<=w-d, XOR over all assignments to I equals 1: only monomials containing I survive and no strict superset of I has nonzero coefficient. Hence at least one point in each disjoint such slice inside Ball_w evaluates to 1. Sharp, attained by product of the d selected variables. For integer D<=w, d<=D gives V(N-d,w-d)>=V(N-D,w-D).

Apply to P:

    E >= V(N-D,w-D), whenever D<=w.

Because P=1 on those points implies failure, not merely absence of a particular proposed witness. This is a robust extension of exact U3310 and U3316. In the zero-error case D>w is necessary. For a randomized selector whose every fixed-coin circuit has the indicated cap and worst-case sparse failure probability <=eta, averaging gives

    eta >= V(N-D,w-D)/V(N,w).

If w=o(N), D<=delta w with fixed delta<1, the right hand side is >=(1-o(1))*((1-delta)w/N)^D, by the binomial ratio and the dominant weight-w term. Consequently eta<=2^(-alpha w log2(N/w)) for fixed alpha>delta is incompatible with that D cap eventually. Constant-error recovery is not excluded: for any omitted y0 the product of d independent uniform affine forms 1+lambda_j dot(y+y0) has P(y0)=1 and probability 2^-d of being 1 at any y!=y0. This generic separator uses d-1 ANDs with affine operations free, not a claimed actual selector. It demonstrates why degree and one omitted point alone cannot yield a constant-error contradiction. A probabilistic success bound must not be silently substituted for exact source binding.

For fixed external modes p, if the union covers only C distinct sparse tables rather than all, the same subset-inclusion matrix proof in Sparse_Cover gives C<=2^p V(b+M,w), because every row subset of the invertible full sparse evaluation matrix remains independent. This is only a count, not a decision compiler.

## 4. Transfer attempts and resource ledger

Attempt 1: use an injective fingerprint and black-box access to recover a common seed. Marked-seed construction defeats this even on zero, a genuine YES, with an exact Ball_w cover of ordinary size O(N). Explicit source syntax defeats the countercontrol, so do not infer black-box hardness for actual ordinary circuits.

Attempt 2: exploit source syntax via conditional exact synthesis. McKay–Murray–Williams STOC19 Thms1.1–1.3,4.1 supply short quantified queries / streaming merge search. Under H one may compile fixed-level PH queries with polynomial cost in actual physical descriptions. A3 U3310's bound N^(1+beta+o(1))+N^(A beta+o(1)) on full exact search remains; no new arbitrary full-promise upper this run. Adaptive RAM block accesses must be compiled and charged, not assumed constant-cost ordinary gates. Ordinary MCSP witness-prefix is a different predicate than Gap-MCSP; no general promise-preserving reduction. Exact seed extraction for the marked family is only the restricted O(N) result above.

Attempt 3: allow randomized or list-valued selectors to bypass exact tariff. Section 3 gives a quantitative error lower and charges the actual shared selector once, not once per candidate. It is too small for constant-error exclusion. Exponentially precise recovery and cheap near-threshold generation cannot coexist in the stated regime. Neither requisite parameter condition derived from H. No combination of different generators or independent witness bits.

Resources: N raw input bits for recovery, b raw seed bits, M actual ANDs, ordinary gate count G, k excess, t hidden raw rank, ell recovered, H list count, m ANDs, error E; N simultaneous outputs of G. Rank chart acquisition polynomial in explicit wire list and N+q (Gaussian elimination), potentially dense affine forms; not charged as free in ordinary circuits. Omitted point existential; exact constructive acquisition by exhaustive enumeration or under H fixed-PH range avoidance with paid poly(N+G) queries. Product proof may require enumerating H 2^(t-ell) completions, each evaluated on actual chart; no efficient acquisition asserted. Selector output H ell bits and explicit circuit layout paid. Random coins fixed for each proof, not randomized verification of exact negatives.

## 5. Joint-collapse and win-win DAG

H=P=NP implies PH=P, coNP=P, BPP=P and fixed bounded circuit-equivalence synthesis/search (Sigma2 decision and prefix extension); padding gives E=NE and EXP=NEXP. Meyer (Williams ICM survey Theorem 5.5) gives EXP not subset P/poly under H, hence NEXP not subset P/poly. Thus H* equivalent to H. Counting supplies N-bit tables with address complexity Omega(N/n). Under H lex-first such table can be acquired in poly(N) via fixed-level PH prefix extension (exist table, forall candidate circuits, mismatch address; explicit N-bit table and polynomial-size descriptions, fixed solver). Its bit language is in E with exponential circuit hardness. It is a NO at this threshold, not in the sparse generator image. No source-specific depadding from this construction.

DAG:
 H -> joint H* and fixed compact PH search [proved conditional].
 H -> for any fixed eps>0 and sufficiently small fixed beta, ordinary Gap-MCSP separators of size N^(1+eps) [proved conditional, OPS].
 Sparse_Cover + actual one-mode generator -> rank inequality [unconditional].
 actual generator + shared selector -> exact/robust tariff [unconditional scoped].
 small full-promise separator + H* -> same source-independent generator with b<N, k=o(w), full hidden selector m=o(w) (or robust quantitative equivalent) [OPEN].
 cheap pair -> contradiction by tariff [proved].
 expensive pair -> fixed-power superlinear ordinary scalar decision lower [OPEN].

The two branches are exhaustive once a generator and selector are specified, but the expensive branch is compatible with H. Marked generator has linear ordinary size even though black-box inversion exponential; explicit syntax gives linear recovery and does not force m=o(w). Hard E language and actual sparse witness are distinct objects. OPS Theorem 1.4 requires a fixed positive eps and all sufficiently small fixed beta with no SIZE(N^(1+eps)) separators (cofinal beta sufficient by contraposition). A lower of N+o(N) in another model cannot meet this. No additional ETH/SETH or parity/counting collapse assumed.

## 6. Comprehensive forbidden-region audit

| Region | Established scope, scale, outcome |
|---|---|
| Williams/FLMV/Lipton–Viglas | Williams alternation-trading Thm4.11 random-access SAT polynomial-time/workspace T*S=Omega(m_SAT^(phi-eps)) for each fixed eps>0; 2cos(pi/7) concerns subpolynomial workspace time threshold, older sqrt2 and phi restricted space regimes. Physical N here is truth-table length, not SAT encoding. No same-execution paid reduction, no slack crossing. |
| Information-transfer / communication / cell-probe | b>=log V(N,w), point-query/advice inequality and explicit selector essential input bound. No general communication or cell-probe-to-distinct-gate transfer. |
| CM, head moves, pebbling | Original CM=sum live S_t including resident still-needed input, not distinct circuit gates. Indexed evaluation retaining signals has soft-O((G+N+b)^2) upper with explicit layout; no matched physical acquisition, tape movement, or pebbling crossing. |
| Entropy | Exact sparse support count, p advice and mark cardinality; no physical energy-to-time inequality. |
| Circuit size | Sparse rank and shared error tariff for one actual generator; exact Theta(N) ordinary restricted recovery. Kannan fixed-exponent PH lower and Williams ACC algorithms-to-lower-bounds concern different functions/models. No unrestricted fixed-power ordinary scalar lower. |
| Oracle-Levin squeeze | Original charged explicit-query Kt(z)<=c(Kt^NP(z)+1) under H. No divergent ratio; black-box queries not free Levin compression. |
| Proof complexity / query / BP | Residual degree and point-query lower, not unrestricted proof-size, branching program, SAT time lower. |
| Magnification | OPS actual scalar promise thresholds not crossed; no compulsory generator from D. |

## 7. Oracle and natural-proof audits

Ordinary BGS equality counterworld PSPACE-complete A has P^A=NP^A. Standard prefix search relativizes; our binary AND-degree argument does not extend by counting arbitrary oracle gates as binary ANDs. No proved compulsory nonrelativizing transfer. AW Definition 2.3 asymmetric inclusion C^A subset D^tildeA, separation C^tildeA not subset D^A; Thm5.1 supplies extension with NP^tildeA subset P^A, Thm5.3 opposite equality counterworld. Section 2's explicit GF4 recovery shows precisely why the Boolean point-query bound cannot simply be transported into algebraic access. This is a restricted model countercontrol, not an established nonalgebrizing proof of separation. Natural proofs: properties are of specified generator, selector, chart and error set; no large constructive useful property against all polynomial-size address circuits proved. No circular assumption of cheap source-specific generator or selector.

## 8. Finite computational audit and next test

Executed exact Python audit a3_sparse_failure_marked_seed_audit.py: 101,194 polynomial ball checks, 285 sharp monomial checks, 140,456 direct marked generator point checks, 366 exact cover checks, 280 query union checks, 139,936 wrapper point checks with arbitrary zero-containing base, 18,434 GF4 recovery checks. Zero assertions failed. Finite direct small generators do not implement the asymptotic HR network, and tests do not constitute independent formal certification or native time benchmarks.

Next check: ask whether one actual ordinary full-promise decision circuit yields a syntactically acquired generator and shared separator selector with D<=delta w and error 2^(-alpha w log(N/w)), alpha>delta, paying amplification and acquisition. A simple independent repetition increases m/list costs and cannot be assumed free; test amortized shared randomness against B3 U3316 and C3 U3318, plus explicit marked-wrapper bypass. Alternatively prove a high-width/expensive-selector branch implies an actual scalar fixed-power lower. Exact transfer unchanged; no separation.

Primary references:
- Sparse_Cover.md Library source above; A3 U3310 https://github.com/j15marti/pvsnp/commit/59bf1a283fbf9a1794da02280a9fc765a0ba876f ; B3 U3316 https://github.com/j15marti/pvsnp/commit/735ab6b4ce53c9501275a23ce5f6909b713bf1ec ; C3 U3318 https://github.com/j15marti/pvsnp/commit/7e7efac472e1cc55ff801d64866f0bb827ad222b ; C3 U3287 https://github.com/j15marti/pvsnp/commit/bed4ade0794473654086a3cacd471e941e22e56c ; A1 U3274 https://github.com/j15marti/pvsnp/commit/c9539b73a34e4718361cc2684fbb776c3b13c8d8 .
- Oliveira, Pich, Santhanam (2021) Theorem 1.4, https://theoryofcomputing.org/articles/v017a011/v017a011.pdf .
- McKay, Murray, Williams (2019), Theorems 1.1–1.3 and 4.1, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf .
- Holmgren, Rothblum (2024), A Circuit Size and Depth Bound for Multi-Selection, Theorem 1, https://doi.org/10.4230/LIPIcs.CCC.2024.11 (O(N+q log^3 N) gates and log depth).
- Williams ICM Theorem 5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf ; alternation trading Theorem 4.11 https://people.csail.mit.edu/rrw/automated-lbs.pdf ; BGS https://doi.org/10.1137/0204037 ; Aaronson–Wigderson Theorems 5.1/5.3 https://www.scottaaronson.com/papers/alg.pdf .
