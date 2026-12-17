# B2 | Chronological discrepancy factoring without protected ancestor cones

2026-12-17 14:30:26 UTC report label; intake 14:24:26 UTC. Directive 2026-12-16 five teams, Spine 2, B2 Nonlinear gates (6b1ca40b0dcc8191b20f0acfae894b79), original directory. Continuation U3358 and A2 U3368. Unconditional scoped finite inequalities; no historical novelty claim, no universal coefficient improvement, P versus NP OPEN.

## 1. Actual intake and decision

Read current AGENTS.md, both README openings, unconditional.txt header/corrections and relevant tail through U3371 (3,140,598 characters retrieved; not a recertification of the whole index), U3358 original proof, U3368 actual main proof, C2 U3364 mathematical passages, original pnp CM_Forbidden_Region_Status_2026-11-22.md 1–65 and pvsnp latex/semantic_coverage_fwld.tex 438–467. Gate_Fibers.md and Sparse_Cover.md were available as actual earlier conversation retrieval; not a fresh manuscript read. Targeted prior-work searches for chronological discrepancy/care set factoring/guard rank in pvsnp and discrepancy rank in pnp found U3358 and U3368, no identical chronological theorem located; novelty search incomplete.

Latest substantive repository commits inspected, UTC Dec17, reference interval 13:24:26–14:24:26:
|Stream|Commit prefix|UTC|Proof passage|
|---|---|---|---|
|A1|584fea5c|14:02:59|stopping quota anti-checker|
|A2|dd6e1b40|14:13:32|signed paths and discrepancy rank|
|A3|f30b721c|14:16:49|mode-rank occupancy|
|A4|4d8776c0|14:20:03|labelled derivative bank|
|A5|d96975c8|14:19:41|direct target receipt|
|B1|543f226b|13:31:36|witness locality|
|B2|9413876b|13:34:10|U3358 entropy/guard rank; zero-rank correction noted|
|B3|9c96720a|13:43:00|bilateral quotient|
|B4|6230e542|13:37:19|hereditary hard tensor|
|B5|c3f22158|13:46:47|affine trellis|
|C1|b529fcd8|13:52:06|live-interface reread elimination|
|C2|432c1710|13:59:36|guarded sparse semantic decoder|
|C3|d32a1ffc|13:51:29|parity-free inverse|
|C4|8df61e33|14:02:14|GF16 prefix closure|
|C5|42b65188|14:06:42|countertree support volume|

Commit links https://github.com/j15marti/pvsnp/commit/PREFIX. All 15 within reference window; actual mathematical passages, not independent full certification. Separate completed-task lookups returned 15 excerpts, all stale (A4 05:25:08, A5 08:25:52, C5 11:03:05 Dec17; other twelve Dec16 13:17–16:04); 13 truncated. No inference of agent inactivity.

A2 U3368 resolves minimum guard paths and retires nonzero raw-star bonus at an actual minimum. Its rank factoring protects ancestor cones of chosen basis endpoints; a chain can protect all targets. This run removes that restriction by replacing even independent targets, computing their discrepancy tests in chronological order on transformed operands. B3 U3360 counts actual serial distinct gates, C4 U3366 uses chronological gate-span independence in free-affine MC, A4 U3371 warns against summing derivative costs across reuse. C2 U3364 gives near-linear partial-promise controls with paid raw guard and compact syndrome; no compulsory full separator bank. A1/B1/C1 restricted anti-checker/locality/interface results; A3/C3 witness and parity binding; B4 cofactor geometry; A5/B5/C5 reflection are separate models. No cross-model resource addition.

## 2. Absolute chronological factoring (unconditional)

Let C be ANY total ordinary acyclic single-output Boolean circuit on N raw bits, G binary gates over full basis, free constants/complements/fanout. A accepts Y and excludes Z, fixed disjoint promise sets. Choose M distinct target gates (each with one earlier available signal r_i, possibly raw or constant, and sign s_i). Let v_i be the ORIGINAL gate function, d_i=v_i XOR r_i XOR s_i, and require d_i=0 on every y in Y. The full functions d_i in F2^{2^N}, not their zero restrictions to Y, span rank k.

Order targets by any topological ordering. Greedily select an original d_i iff it increases the rank of the previously selected original functions. No arbitrary choice of a late spanning basis. Construct a new circuit by replacing EVERY target output in the original graph by its earlier signed representative, including the k independent targets. At each independent target separately evaluate its discrepancy on the transformed earlier operands, retain that violation signal, and finally require ALL retained violations zero in conjunction with the transformed original output. Each independent test costs at most two binary gates (original gate truth function and XOR with signed rep). If representative is either of the target's own operands up to complement (a local target), its discrepancy is a single Boolean truth function of those same two operands, hence costs at most one binary gate. If discrepancy is a literal of an available signal or constant, zero gates suffice. No hidden charge for gate sharing; each replaced target is removed once, each selected test is added once and each conjoining costs at most one gate.

For any input passing all transformed tests, chronological induction shows that every transformed original vertex equals its original value: at a selected target the prior operands and representative are correct by induction, so passing its transformed test means original d_i=0. At a skipped target its original d_i is an F2-linear combination of EARLIER selected original discrepancies already proved zero on this very input. The replacement is therefore correct. At all other vertices evaluation preserves equality. Conversely, if all original d_i=0, every transformed original vertex is correct by the same induction, all retained tests pass. Thus exact new acceptance is A intersect {d_i=0 for all i}. It preserves Y and rejects Z; no equality asserted on inputs failing a retained test.

If l of the greedy independent targets are local, G'<=G-M+3k-l; optional extra savings for literal violations. A minimum promise separator therefore satisfies
    M <= 3k-l <= 3k.
For all-local targets, M<=2k, regardless of ancestor relations, fanout, signs, or depth. This strengthens U3368's exposed-antichain conclusion by removing the protected-cone requirement. It is a rank-of-actual-functions result, not a cheap truth-table-rank calculation or compulsory bank theorem.

## 3. Relative chronological factoring with all existing guards (unconditional)

Suppose the minimum separator has U3351/U3368 semantic normal form: ordinary core with t nonlinear and x_c XOR gates, P=P_X+P_A>=1 primitive binary guards followed by a conjunction tree of P-1 gates; core gates nonconstant on Y. Original violations e_j are zero on Y. They are independent as full Boolean functions because irredundance of each guard gives a private genuine NO witness (otherwise remove it and a conjunction). Old guards have no uses other than the final conjunction. Targets are in the core, representatives earlier core/raw signals. Define
    r = rank(span{all d_i, all e_j}) - P.
Interleave the target events with each old guard event immediately after BOTH its original operands become available. At a time with both target and guard events, process the target first. On the ORIGINAL full functions, greedily choose independent events. Let k be selected new target events, h selected old guard events, l selected local targets; k+h=P+r. Use the transformation of Section 2 and retain only selected old guards computed on the modified endpoints. Every skipped old guard is certified by earlier selected original events, every selected one is checked on actual modified values. The same chronology induction proves all original d_i and e_j zero on any input passing the selected transformed tests, and the converse. There is no circular use of a later old guard to authorize an earlier gate replacement.

All M core targets removed, at most 2k-l gates for new tests, h original guard gates retained in place of P, and a new k+h-1 conjunction tree in place of P-1 (k+h>=P>=1). Therefore
    G' <= G-M+3k-l-2(P-h)
       = G-M+(k-l)+2r.
In a minimum,
    M <= 2r+k-l.                                      (1)
Let L be the number of local targets among all M. Since k-l<=M-L and k<=P+r, (1) implies
    r >= max(ceil(L/2), ceil((M-P)/3), 0).              (2)
For an all-local bank the sharp proven tariff here is M<=2r, with rank modulo ALL original guards, including nonlinear ones. In particular no nonempty local bank can have every discrepancy in the span of existing guard functions. This conclusion holds for actual minimum promise separators, not arbitrary circuits. For generic banks, r=0 alone does not imply M=0; k-l may be nonzero. A basis of old guards cannot simply be treated as already known at the start.

Hostile control: v=x XOR y, representative x, old equality v=x, original acceptance y=0. The relative rank is zero, but naively replacing v by x and then evaluating the old guard makes it tautological, admitting y=1. Chronology selects the earlier target test (discrepancy y), then skips the duplicate old guard. This proves the need for the chronology argument, not that the toy circuit is minimum. In the long chain v_j=v_(j-1) XOR y starting at x, odd targets all have discrepancy y and the latest-basis ancestor protection may retain the entire chain. Our theorem deletes every target and pays one selected test. Both controls were tested.

## 4. Nonlinear degree tariff and same-circuit entropy integration

Assume Ball_w(0) is included in Y, integer w>=1. Every original discrepancy and guard violation has vanishing ANF coefficients through degree w by Boolean Mobius inversion. Before final conjunction, all such functions are affine combinations of raw bits, t core normalized AND values and P_A nonlinear guard values. The first w-1 chronological ANDs cannot contribute above degree w: standard Boolean degree <= number of ANDs+1 (eliminate formal gate variables in reverse order using square-free multilinearization, each substitution increases degree by at most one). Projection onto degree>w is injective on the span of the violations. Since its dimension is P+r>0,
    P+r <= t+P_A-w+1;
    t >= P_X+w-1+r.
Combining with (2) yields the new finite structural inequality
    t >= P_X+w-1+max(ceil(L/2),ceil((M-P)/3),0);
    G >= 3P_X+2P_A+x_c+w-2+max(ceil(L/2),ceil((M-P)/3),0).   (3)
Counts use actual distinct core and guard gates; no sum of degrees per guard.

Use A2 U3368's minimum guard-path property, not U3358's obsolete nonzero star target. Its disjoint path partition gives J_path=max(P_A,D_eff+R_eq+P_A-L_path), where D_eff is U3358 entropy-root surplus and L_path sums selected singleton probabilities. Under those same hypotheses independently valid
    2G >= 3N-4B+u-3+J_path,
and inherited arborescence transfer
    3G >= 5N-8B+3u-5-3K-E+J_path.
Here |A|<=2^B, u unused raw bits, K partition cuts, E proxy mismatch entropy; last inequality retains A2's original proxy hypotheses. Take MAX of the bound (3), both applicable entropy bounds and G>=3P-1. Do not add r to J_path: no partition-compatible independent rank saving proved. This gives a genuine stronger structural floor when local targets exist; no compulsory extensive L or M, no improved universal leading coefficient.

Full fixed-beta Gap-MCSP with N=2^n, s=floor(N^beta/(cn)), S=N^beta, B=O(S log N)=o(N), has Ball_w with w=floor(s/(Cn)) for fixed C sufficiently large by minterm equality tests. Genuine r-wise independent ball mixtures from U3358/U3368 use finite-field polynomials with paid Horner address circuit size and sparse indicator cost; no conditional independence after arbitrary core restriction. This suffices for the inherited entropy hypothesis, not for a compulsory bank. C2's partial-promise decoder with G=O(N log^4 N), m=N+o(N) remains a relevant control; it misses full YES coverage. At best (3) counts O(G) targets once; even M=Theta(N) only yields a linear structural gain. A superlinear amplification cannot be obtained just by multiplying the same rank over many scales.

## 5. Costs, finite experiment and win-win audit

The proof is nonuniform and existential about optimal ordinary circuits. Physical gate DAG encoding O((N+G+M+P) log(N+G+M+P+2)) bits including endpoints, signs, routing and order. Exhaustive full-function rank acquisition costs O(2^N poly(N+G+M+P)) bit time/memory (streaming possible), no free oracle. Under H=P=NP use the fixed polynomial Circuit-SAT solver and witness search: maintain a full-rank evaluation submatrix of selected functions; solve coefficients of each new candidate on retained actual rows, test residual equality by Circuit-UNSAT, if independent use a genuine SAT witness to extend rows. O(M+P) equivalence tests and O(N(M+P)) prefix SAT queries, polynomial physical query lengths, retained rows, failed queries and output circuit encoding all charged. This is polynomial in explicit N+G+M+P with fixed exponent, not guaranteed near-linear. Checking that supplied target differences vanish on ALL size-s truth tables is fixed coNP on explicit sizes (guess size-s circuit, evaluate N output bits and supplied ordinary circuit); under H polynomial with all N-bit materialization charged. No free acquisition or compulsory existence.

Deterministic finite audit, Python seed 3358001: 12,000 random circuits on 2–6 raw bits and up to 21 arbitrary full-basis binary gates, each with random earlier signed representatives (frequently local) and arbitrary old binary guard violations. Tested both absolute and relative transforms (24,000 exhaustive truth-table equality comparisons, 171,894 target incidences, 100,968 selected new tests, 17,596 selected old tests, 71,016 local selected tests). 3,101 cases had nonempty transformed acceptance, 7,644 had strict estimated gate savings. Tested 21-gate alternating chain (11 targets, rank one) and circular-relative counterexample. Zero assertion failures. Tests include dependent old guards; for these use exact bound with rank(e)<=P, not minimum-guard independent simplification. Reproducible script B2_chronological_discrepancy_audit.py supplied with run output. These finite tests do not establish minimality, necessity of banks or asymptotic conclusions.

H=P=NP -> coNP=P, PH=P, fixed bounded explicit optimization/search; padding -> E=NE, EXP=NEXP. Meyer (Williams ICM 2014 Theorem 5.5) gives EXP not subset P/poly under H, hence NEXP not subset P/poly. Explicit construction: lexicographically first N-bit truth table of address complexity >aN/log N by counting with sufficiently small constant a, use prefix-extension fixed Sigma2 predicate on explicit N bits, N polynomial queries under H; one fixed E language evaluates canonical table bits in N^O(1)=2^O(n). It is a genuine NO; its n-bit address circuit lower bound is not a lower bound on the N-bit decision circuit. H* is equivalent to H. No #SAT, parity-P collapse, growing PH or fixed-exponent compiler asserted.

DAG: H -> NP subset P/poly -> OPS Theorem 1.4 contrapositive: for each fixed eps>0 arbitrarily small gap beta permits Circuit[N^(1+eps)] [proved conditional]. H -> PH optimization and canonical E hard address function [proved conditional]. Full YES/NO promise -> acceptance cap, ball and independent law -> minimum guard normal form (U3351/U3368) -> chronological factoring (1),(2) + high-degree projection (3) [proved scoped]. Same minimum plus entropy partition -> linear bounds [proved scoped, stronger arborescence transfer inherits hypotheses]. Missing edge: exclude N^(1+eps) unrestricted separators for fixed eps>0 for EVERY sufficiently small fixed beta (OPS), or prove independent incompatible upper bound on this same circuit. Large L branch requires r>=L/2 and large t; low L branch might have few or no semantic local absorptions. Neither branch contradicts H. A2's favorable basis challenge is resolved for the given bank, not the existence of a bank. Exhaustive r<L/2 vs r>=L/2 excludes the first in a minimum, leaves the second. A hypothetical compulsory bank with L>N^(1+eps) trivially already costs that many gates; need a way to force large rank via full promise WITHOUT assuming that many target gates. No scale limit or independent per-instance charge provides it.

## 6. Resource and oracle audits

|Region|Exact model and inequality|Current bound/slack|
|---|---|---|
|Williams / FLMV / Lipton–Viglas|Williams 2013 Thm4.11 polynomial random-access SAT time-space product Omega(ell^(phi-eps)) for every eps>0, ell encoded SAT length; historical sqrt2 and phi small-space bounds, 2cos(pi/7) subpolynomial-space time|No matched SAT algorithm, no T,S crossing; physical N is truth table input, not ell|
|Information transfer|Actual shared distinct gates and original rank; U3358 disjoint accepted affine cells|No communication, query, cell-probe, cut/routing lower bound transferable to arbitrary DAG|
|CM and head moves|Original pnp CM=sum_t live physical storage including still-needed input; explicit tournament quadratic result requires constant dependency acquisition/no free external original|No native simulation enforcing residence, no head-move inequality|
|Entropy|log |A|<=B, one partition, U3368 path rank; (3) via separate structural maximum|No independent duplicate entropy charge or thermodynamic inference|
|Circuit size|Full ordinary B2, (1)–(3); counting address circuits; Kannan fixed-exponent PH and Williams ACC distinct|Lower bounds compatible with near-linear exponent family under OPS; no fixed power gain|
|Oracle-Levin Squeeze|Original FWLD Kt(z)<=c(Kt^NP(z)+1) under H, paid explicit oracle queries|No divergent ratio, no fixed-PH high-Kt set; not KT|
|Other resources|Local-PRG MCSP formula/BP/AC0 bounds, proof length, branching-program/pebbling/query measures|No arbitrary circuit transfer; C1/B1 restricted interfaces only|

Sequential evaluation of the ordinary DAG uses O(N+G) Boolean operations and O(N+G) values, extra logarithmic wiring/access metadata; not a SAT uniform time/space simulation. No new joint forbidden-region crossing. Under H choose solver exponent before beta; any fixed linear coefficient is asymptotically below N^(1+eps) at fixed eps. No easy-witness implication from H alone.

Ordinary oracle audit: BGS PSPACE-complete A yields P^A=NP^A. Chronological replacement can itself extend to DAGs with oracle gates if one can test discrepancies at comparable cost; binary-local test bound c_i<=1 and degree floor fail for arbitrary high-arity oracle vertices. The full proof has not located an indispensable separating inference that evades the BGS countermodel. Aaronson–Wigderson asymmetric definition: Theorem5.1 exhibits A,tilde A with NP^{tilde A} subset P^A, so universal NP^{tilde A} not subset P^A cannot be proved; Theorem5.3 gives NP^A not subset P^{tilde A} for another pair. Binary Boolean polynomial degree/cheap local tests do not bound arbitrary algebraic oracle evaluations. Merely failing to extend one scoped circuit lemma does not establish nonalgebrization of a separation. Natural proofs: no useful constructive large property against all polynomial-size circuits established. Chen et al. locality analysis of magnification motivates explicitly checking small-fanin oracle gates; if all per-gate charges tolerated unit-cost local oracle gates, must test them against their unconditional upper constructions. No ETH/SETH or cryptographic hardness assumed.

## 7. Sources and next experiment

- A2 U3368: https://github.com/j15marti/pvsnp/blob/dd6e1b40890823f83a0fdfcfb2237a9d9697f2d5/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-17_140408Z_gate_fibers_guard_paths_discrepancy_rank.md
- B2 U3358 corrected: https://github.com/j15marti/pvsnp/blob/39a61a80d1c1e9b421aee1438026c0f026f9001a/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-17_133111Z_gate_fibers_guard_rank_entropy_root.md
- Oliveira, Pich, Santhanam, Theory of Computing 2021, Theorem 1.4, statement on publisher HTML https://theoryofcomputing.org/articles/v017a011/ ; there exists universal c, if some fixed eps>0 excludes Circuit[N^(1+eps)] for all sufficiently small beta, then NP not subset P/poly.
- Williams, Algorithms for Circuits and Circuits for Algorithms, Thm5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf ; Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Thm4.11 https://people.csail.mit.edu/rrw/automated-lbs.pdf ; exact theorem pages inspected.
- Aaronson–Wigderson, Algebrization, Thm5.1/5.3 https://www.scottaaronson.com/papers/alg.pdf ; BGS (1975), DOI 10.1137/0204037.
- Braulov et al. Dec14 2026 preprint https://arxiv.org/abs/2612.22834 ; 1.5n-k nonlinear bound for k-directional affine dispersers does not directly cover sparse acceptance (C2 U3364 derivative-flat counterexample).
- Boyar and Find, Multiplicative Complexity of Vector Valued Boolean Functions https://arxiv.org/abs/1407.6169 ; classical degree bound and multi-output vs scalar cost; no per-output additivity.
- Cheraghchi et al. MCSP local PRGs https://www2.cs.sfu.ca/~kabanets/Research/MCSP-LB-Formulas.html ; formula/BP/AC0 results are restricted models.
- Chen et al., Beyond Natural Proofs: Hardness Magnification and Locality https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70.

Next test: use A2 path normalization and new local relative rank theorem to examine actual semantic absorption graph on genuine YES (whether a gate equals either parent up to signs on all Y). Can bounded nonlinear ancestor cones be excluded by U3312 sparse repair, and can a large graph be partitioned into disjoint chronological rank innovations without adding ranks on different restrictions? In particular check whether every local absorption whose discrepancy is in span of old guards can be removed even when its descendants feed all guards (proved here), and seek a compulsory source-specific density/rank tradeoff with C2 U3364 as hostile partial-promise control. Do not claim generic rank summation or nonzero raw-star bonus. No universal coefficient improvement or separation.
