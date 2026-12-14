# B3 adaptive: systematic MDS source-read moments and joint PACOV calibration

Directive V2026-12-14-0823PT + 0834/0839/0935/0943. Subsequent run; U2570 initialization retained. UTC intake identifier 2026-12-14 22:25:46. P versus NP OPEN. New scoped extension of U2646/U2643, using systematic rather than binary coefficient storage. Classical MDS independence and moment methods credited, no bibliographic priority claim.

## 1. Intake and competing routes

Read AGENTS.md, README opening, unconditional index relevant entries/corrections and tail through U2651, original U2637, U2643 and U2646 proof passages, pnp README and CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex oracle-Levin proposition. Prior-chat search found September 29 MDS interpolation limits, October 18 systematic Reed–Solomon recovery and advice costs, December 7 systematic read/cache tradeoffs, recent U2643/2646 and U2638. Those do not transfer a bounded-read receipt to arbitrary ordinary SAT. No full PIAC library reopening or full historic CAS re-audit this run.

Directory snapshot and actual proof passages, file timestamps in UTC, window 21:25:46–22:25:46 (not independently verified completion times):
| Stream | UTC | Actual proof passage |
|---|---|---|
| A1 | 22:03:07 | Normalization-credit ticket cancellation |
| A2 | 22:05:18 | RHS-blind weighted repair and Poisson packing |
| A3 | 22:04:26 | Weighted question-slice bound/revelation tax |
| A4 | 22:11:46 | Indexed local split trees and leaf slots |
| A5 | 22:19:55 | Full cluster residual-scope spectral rounding |
| B1 | 22:16:01 | Signed Cayley Parseval exact gap transfer |
| B2 | 21:51:25 | Nonlinear syndrome graph circulation and height dual |
| B3 | 21:29:44 | U2637 interpolation-weighted variable lists |
| B4 | 21:30:29 | Tensor-span saturation and original read floor |
| B5 | 21:31:37 | Native planar punctured prism matching |
| C1 | 21:42:40 | Scope collision slope rounding |
| C2 | 21:43:39 | Multi-violation Poisson fractional packing |
| C3 | 21:48:50 | U2643 trace moment adaptive advice/read tradeoff |
| C4 | 21:48:02 | Robust errors-and-erasures field correction |
| C5 | 21:55:24 | U2646 centered read/ambiguity moments |

All 15 original directory streams represented by selected proof sections in window, no scheduled-task result bodies fetched, not full independent peer recertification. Select direct PACOV counting endpoint; improve C5's moment cap, not assert a new acquisition. A1/A3/A4/B2 no-signaling dual acquisition is not implied by compact local games; A5/C1/C4 need actual proof geometry; A2/B1/C2 need source conversion; B5 solves its special native matching subclass not all planar SAT. CAS both acquisitions remain open. PIAC still needs actual aE(k)<k. No claim of comparative proximity beyond this scoped endpoint.

## 2. Unconditional finite systematic MDS centered moment

Let q=2^b, 1<=k<q, fixed field and k distinct systematic sites s_1,...,s_k. Let Y=(Y_1,...,Y_k) uniformly random in F_q^k, physical source length R=kb bits. P_Y is the unique degree<k polynomial with P_Y(s_i)=Y_i. Q=q-k and Z=F_q minus systematic sites. The systematic storage is essential: not the binary monomial coefficient source of U2646. The change of coordinates is invertible but may cost linear source reads per new coordinate; no transfer of old read budget is claimed.

For fixed physical code/advice D independently of Y, let R_D(Y,z,a) in [0,1], z in Z, a in F_q. For each fixed z,a assume it is a sum of functions each depending on at most d systematic SYMBOL coordinates of Y (real product-coordinate interaction degree <=d; no limitation on number or coefficient size for finite theorem). Define

    G_Y(z) = R_D(Y,z,P_Y(z)) - (1/q) sum_a R_D(Y,z,a),
    Gamma_D(Y) = E_(z uniform Z) G_Y(z).

For every positive even h satisfying

    h(d+1) <= k,                                             (1)

we have

    E_Y Gamma_D(Y)^h <= Pr[h iid Z draws have no singleton]
                      <= binom(h,h/2) ((h-1)/Q)^(h/2).       (2)

Consequently for any tau>0 and all complete codes of length <=S, including ANY source-dependent choice of code/advice after observing Y,

    Pr_Y[exists D: |Gamma_D(Y)| >= tau]
    <= min(1, 2^(S+1) binom(h,h/2) ((h-1)/Q)^(h/2) tau^(-h)). (3)

Proof: any k distinct evaluations of degree<k polynomials are jointly uniform by Vandermonde; any smaller selection is also jointly uniform. Expand h factors as sums over a_i of R_D(Y,z_i,a_i)*(1[P_Y(z_i)=a_i]-1/q). Expand each R into its d-coordinate terms. Every product of R terms depends on at most hd systematic sites. Together with the <=h distinct nonsystematic evaluations these sites total <=k by (1). Therefore the evaluation variables are independent uniform and independent of the product of R terms. If any z_i occurs only once, its centered indicator has expectation zero independently of all other factors. Thus every singleton tuple cancels EXACTLY, including separate source reads for each a_i and z_i, with no assumption of a common transcript over all q candidates. Remaining tuples have product of G factors bounded in absolute value by 1. If no singleton, at least h/2 arrivals are repeats. For each fixed selection of h/2 repeat positions the successive conditional probabilities are <=(h-1)/Q, proving occupancy union bound. Even h permits Markov on absolute value. Union over <=2^(S+1) strings proves (3). Invalid codes totalized to zero. No uniformity or clock assumption needed for this finite count if qualifying semantics fixed before source selection.

Adaptive symbol reads: any complete deterministic adaptive depth-d tree is a sum over its leaves of cylinder indicators times leaf outputs; each cylinder uses <=d coordinates, even if addresses vary adaptively and repeats occur. Randomized finite mixtures preserve degree. Reading a bit is bounded above by revealing its whole containing symbol, so a d-bit-read algorithm also qualifies, not conversely. Bounded ambiguity extension credited to U2646: for fixed z,a each witness verification reads <=t coordinates and at most B witnesses accept for EVERY source and pair. Exact inclusion-exclusion truncated at B expresses the existential indicator as a sum of products of at most B witness indicators, so d<=Bt. Global ambiguity is essential. This theorem has h(d+1)<=k, linear in h, rather than U2646's roughly h^2 d b<N for binary monomial coefficients. If compared at N=kb bits, the new source yields h(d+1)<=N/b, without the second moment-factor h; the change of source model is explicit, not a strengthening for the unchanged binary-coefficient representation.

Full recall: for Boolean R with actual field value always admitted, Gamma=1-E_z |L_z(Y)|/q. If fraction c of Z has list size <=J, Gamma>=c(1-J/q). No list decoding, no exact counting oracle, no multiplication by SAT solver exponent needed for this finite exclusion.

## 3. Second route, stronger in shared-transcript mode

If a single depth-d symbol-read algorithm returns the ENTIRE list at each z (not separate transcripts per candidate), choose h distinct nonsystematic sites uniformly without replacement, 1<=h<=min(Q,k/(d+1)). Fix the sites and the full joint read transcript, which is a cylinder on <=hd systematic coordinates. Actual h evaluations remain jointly independent uniform. The probability all h returned lists have size <=J and contain the true symbols is <=(J/q)^h. If a source has full recall and >=B0>=h thin sites, the conditional probability of choosing only thin sites is >= binom(B0,h)/binom(Q,h). Thus

    Pr_Y[full recall and B_J>=B0] <= (J/q)^h binom(Q,h)/binom(B0,h).

Union over complete codes multiplies by <=2^(S+1). This finite bound pays no separate site selection code. If the algorithm materializes the entire list, its output cost is charged; cannot replace separate candidate reads by shared reads for free. In particular do not apply this stronger estimate to U2616 without a shared-transcript proof. The centered moment (2) remains the robust mode for distinct candidate transcripts.

## 4. Joint new canonical source and actual crossing

Marked H=P=NP. PH=P, coNP=P, ordinary fixed-PH witness search, explicit circuit equivalence/minimization by Sigma2 decision plus prefix search follow. E=NE and EXP=NEXP follow by time-constructible unary padding with explicit clocks and physical lengths paid; Meyer (Williams survey Theorem 5.5 p17) gives EXP not subset P/poly, hence NEXP not subset P/poly. BPP=P follows from fixed-PH containment. No exact #SAT or PSPACE=P follows. Murray-Williams easy-witness theorem requires a single n^c circuit cap for every NP language, not just each with its own exponent. This is H* jointly, not a new assumption.

Fix actual ordinary algorithms for the finitely many fixed-level languages described below and their finite exponents BEFORE choosing asymptotic scales. For calibration use a fixed clocked universal bit-machine read interface: ordinary code length <=S including all advice, each run on actual (z,a) receives only source coordinates through charged symbol reads, at most d total reads, time cap W given unary, invalid/timeout outputs zero. Universal simulator can implement a symbol read by scanning complete R-bit explicit table, cost poly(R,b,W,S), no free acquisition. For optional B-ambiguous existential codes, a witness length bound W, per-check clock W, and universal qualification over all source tables, pairs and B+1 distinct witnesses, all written, suffice; B unary, Bt<=d. Qualification is coNP, and truth of each candidate relation is NP, so the score calculation is in a fixed PH level on complete explicit parameters. Use d fixed by scale as unary integer, no growing PH level.

Fix k=2^m, m positive even, b=3m, q=k^3, Q=q-k, d=floor(sqrt(k)), h=largest even <=k/(d+1), S=floor(h*m/2), tau=1/(2 sqrt(k)). Field basis fixed by first irreducible degree-b binary polynomial (enumeration 2^O(b) and standard finite-field test); systematic sites first k in canonical order. For sufficiently large m, (3) tends to zero: log2 RHS/h <= S/h+1/h+1+(log2(h-1)-log2 Q)/2+log2(1/tau) = -m/4+O(1). Thus >3/4 fraction of sources eventually simultaneously exclude all such clocked D. Code bound can be increased with strict slack; choose the simple fixed scale. Set W=k^w for an arbitrary fixed positive integer w chosen before m; no guarantee actual generator fits W.

To preserve U2637 as a second jointly necessary bound ON THE SAME NEW SOURCE, add its source-independent fixed-depth relation calibration, with S0=R, lambda=3. Uniform systematic values correspond bijectively to uniform coefficient vectors, so U2637 holds for >=7/8 fraction; its ordinary description exclusion applies equally to systematic table if separately included (<=R-4-bit ordinary circuit/table bit-access codes represent <1/8 fraction). Intersection nonempty. This is not inherited on earlier lex-first tables; choose the lexicographically first SYSTEMATIC table in the intersection. For all sufficiently large even m it exists. For small m totalize with zero if no candidate. This keeps both bounds on one exact chosen source.

For fixed y,D compute P_Y(z) by ordinary interpolation (poly(R,b) per z, even naive Lagrange), enumerate all Q*q pairs and simulate each explicit relation, accumulate integer numerator q*sum_z R(y,z,P_Y(z)) - sum_(z,a) R(y,z,a); compare against tau*q*Q exactly (rational tau for even m). No exact #P: all q^2 evaluations paid, and all code/candidate bits and flags written. U2637 test uses its explicit sort and integer elementary-symmetric recurrence (read original Section 4). Fixed-depth relation membership is fixed QBF on explicit encodings; qualification and score checks combined in fixed PH. Thus existence of a qualifying y extending a prefix, universal over capped D, with full table and unary q,k,R,S0,S,W, is one fixed PH language. Under H, prefix search outputs canonical y in <=R+1 calls to actual ordinary polynomial algorithm. Let X be full padded query length >=q+R+W+S0, actual fixed exponent A large enough for all simulation, enumeration, input writing, field work and membership. T_gen<=O((R+1)X^A)+2^O(b); S_gen<=O(T_gen+X), physical CM<=O(T_gen(T_gen+X)). Since X=2^O(m) for fixed w, canonical graph G(z,a)=[z nonsystematic and P_Y(z)=a] belongs to E on length 2b, with selected even m and invalid lengths totalized. Systematic table bit-access also in E on m+ceil(log2 b) input bits with invalid bit indices zero (these lengths strictly increase). Exact code exclusion gives Omega(R/log R) ordinary circuit gates on those lengths. No uncontrolled exponent is set equal to w. Any actual predictor computation must pay cost of sourcing its reads; this is separate from the statistical read bound.

On this source, a full-recall code length <=S, <=d symbol reads per candidate and lists <=q/2 on fraction >=k^(-1/2) of nonsystematic sites yields Gamma>=tau, contradiction by (3). More generally b=B_f m with fixed B_f>1, d=k^(delta+o(1)), h≈k/(d+1), tau=k^(-eta+o(1)), 0<=delta<1, eta<(B_f-1+delta)/2, permits S=o(h log k) or any strict constant below the log slack. Thus description/advice exponent sigma plus read/semantic-degree exponent delta <1 suffices, rather than 2sigma+delta<1 in U2646's binary coefficient sufficient budget (ambiguity adds its exponent to delta). This is a new source family, no claim of same access to earlier coefficients. Source-independent fixed-depth relation still has U2637 direct thin-fiber criterion, whether or not it has low semantic degree.

Attempted H acquisition: ordinary exact evaluation can read all k symbols and output singleton lists using a short program. This violates d; minimum circuit synthesis or PH search may use all R bits or large quantified witnesses. A fixed short program recomputing the canonical table may exceed W; its existence does not imply a clocked description in the calibrated class. U2616 source-authenticated pin bank remains a potential source-independent quantified relation; no acquisition of sufficient coverage nor low semantic degree. The full proof/advice source cannot be silently replaced by an MDS read oracle. End marked H.

## 5. Red-team and finite audit

- Systematic sites must be excluded: one symbol read gives exact prediction there. For any nonsystematic z each Lagrange coefficient is nonzero; universal exact field evaluation via raw source bits requires reading every one of R bits (each bit affects the field output by a nonzero amount). With fixed-position physical input cells, constant new dependencies per microstep, no external uncharged copy, the original pnp CM definition yields Omega(R^2) input residence, not auxiliary workspace or SAT.
- Condition (1) matters. k=2, d=1, h=2, use two systematic symbols Y0,Y1. At any nonsystematic z write P(z)=lambda_z Y0+mu_z Y1 with both multipliers nonzero. Singleton list {lambda_z Y0} uses one read, G_z=1[Y1=0]-1/q, so distinct-z covariance=(1/q)(1-1/q)>0, unlike cancellation under (1).
- Per-branch reads alone fail: existentially guess entire table W', universally check one selected coordinate W'_i=Y_i and check claimed polynomial evaluation against W'. This uses one source read per branch but R(y,z,a)=[P_Y(z)=a], Gamma=1-1/q. Full R-bit existential witness and arithmetic paid. OR can have high interaction degree despite one read per branch. Thus bounded ambiguity or other proved semantic degree needed, not arbitrary PH collapse.
- Extra source-dependent oracle supplying P_Y(z) in one query defeats read model immediately, not an unrestricted algorithm counterexample.

Executed Python/Numpy exact finite tests: GF(8) modulus x^3+x+1, k=4, systematic sites 0,1,2,3, all 4096 source tables. Verified all 70 choices of 4 evaluation sites have each value vector once. Seed RNG 2715. For 400 random per-(z,a) one-symbol-read Boolean relations (each chooses one of 4 coordinates and a random 8-entry bit table), all 6 distinct-site products have exact zero integer sum for centered numerator 8R(y,z,P)-sum_a R(y,z,a): 2400 checks (also checked means). For 100 random zero-read relations, tested all 216 singleton-containing ordered 4-tuples out of 256 and exact fourth-moment occupancy bound (40 non-singleton tuples): 21600 cancellations and 100 bounds. Total principal checks 24170, zero discrepancies. This is not an asymptotic solver test. Analytic k=2 covariance and existential replay controls above.

## 6. Implication DAG and win-win

H -> H* and ordinary fixed-level solvers [proved].
H* + finite MDS and U2637 counting -> one new uniform E source with both calibrated lower bounds [proved conditional].
H* -> existence of its source-authenticated compact qualifying D with strict signed coverage [OPEN].
Same source + such D -> contradiction [proved].
Exhaustive D or not-D: H+D impossible; H+not-D forces one of large description, large degree/read count, missing full recall/coverage, or clock violation in this representation. No theorem transfers that disjunction to an unrestricted SAT solver. Cannot conclude H false. Source-blind counting and source-aware moment bounds are simultaneously necessary for this new source; no independently proved conflicting upper bound. No c -> 1+(c-1)/2 resource contraction.

## 7. Comprehensive resource audit and barrier conventions

Let n_sat be physical explicit SAT length, unrelated to R or X except through a paid reduction (none established). Resource vector for generator above; for an admitted ordinary read code evaluation T<=poly(W,R,b,S) including scans, S_peak<=O(T+R), CM<=T(T+R), head moves<=T on sequential bit model, information from raw reads<=db bits, code/advice<=S bits. For optional quantified codes physical quantifier tapes and truth computation on padded explicit inputs polynomial under H with uncontrolled exponent. No deterministic T,S claims from alternating branch time alone.
| Region | Exact applicable model/theorem | Matching bounds/slack |
|---|---|---|
| FLMV/Lipton–Viglas | Deterministic random-access SAT c<phi excludes a suitable positive small workspace d(c); historical sqrt2 regime | No same SAT algorithm with such workspace. |
| Williams 2013 Theorem 4.11 | Polynomial SAT t,s on stated random-access model: TS=Omega(n_sat^(phi-epsilon)) all eps>0; 2cos(pi/7) separate small-space regime; Buss-Williams limit | Polynomial pair n_sat^3,n_sat^2 consistent; square-root-space simulation 2025/2026 multitape does not preserve time. |
| Information transfer | Patrascu-Demaine amortized randomized Omega(log n) on specified dynamic problems/cell-probe model; MDS independence on static systematic reads | No dynamic reduction or mandatory raw-source interface for arbitrary SAT. |
| CM/head moves | pnp original CM=sum live storage over charged steps including still-needed input, explicit fixed-cell tournament and present exact field-eval read model Omega(R^2) | No source-to-SAT transfer, generator upper polynomial in X; no auxiliary CM inference. |
| Entropy | Uniform Y has R bits; <=hd symbols plus h distinct evaluations independent under (1); finite tail (3) | No general time/energy lower bound from entropy; advice selection paid. |
| Circuit size | Counting Omega(R/log R), Kannan fixed-exponent PH bounds, Meyer H=>EXP not subset P/poly; Williams algorithms-to-lower-bounds restricted classes | Same-source ordinary/quantified crossing requires unproved D; no general SAT circuit upper exponent crossing. |
| Oracle-Levin | pvsnp semantic_coverage_fwld.tex: Kt(y)<=c(Kt^NP(y)+1) under H, explicit oracle queries, fixed solver | No unbounded ratio; generator program runtime charged by log; read-bound is different. |
| Proof complexity, branching programs, pebbling, query | Restricted representations may have lower bounds; exact source-evaluation read floor proved above | No mandatory restricted representation for actual SAT; circuit optimization not compression. |

Ordinary BGS: recursive A,B with P^A=NP^A, P^B!=NP^B. For fixed additional oracle independent of random Y, the finite theorem remains true when all dependence on Y stays in read ports; in a PSPACE-complete oracle collapse this only yields a relative hard source for restricted circuits, not a contradiction. If oracle supplies source-dependent evaluations, restricted-access premise fails. AW Theorem 5.1 exists (A,Atilde) with NP^Atilde subset P^A (PSPACE-complete A); Theorem 5.3 exists with NP^A not subset P^Atilde. One source polynomial evaluation oracle is an interface counterexample, not an analysis proving the missing H=>D fails exactly in the AW model. The necessary nonrelativizing AND nonalgebrizing step is still unproved. Natural-proofs audit: finite property large and excludes specified descriptions; recognition uses universal code tests and H, not unconditional truth-table polynomial constructivity; no cryptographic hardness assumed, no claim of bypass. Canonical selection before D avoids circularity only inside fixed explicit caps; no bound forcing D into cap.

## 8. Literature and next target

Primary statements checked:
- Schmidt, Siegel, Srinivasan, Chernoff–Hoeffding Bounds for Applications with Limited Independence, SIAM DM 1995, https://doi.org/10.1137/S089548019223872X (moment context; own proof above).
- Guruswami, Rudra, Limits to List Decoding Reed-Solomon Codes, IEEE IT 2006, https://doi.org/10.1109/TIT.2006.878164 (list-recovery limitations; no decoding step used here).
- Williams, Algorithms for Circuits and Circuits for Algorithms, Theorem 5.5 and surrounding proof, https://people.csail.mit.edu/rrw/ICM-survey.pdf#page=17 .
- Murray-Williams, Easy Witness Lemma for NP and NQP, https://eccc.weizmann.ac.il/report/2017/188/ .
- Williams, Alternation-Trading Proofs, Theorem 4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf#page=18 .
- FLMV, https://lance.fortnow.com/papers/files/tst.pdf ; Buss-Williams, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/samCCC-cr.pdf ; Williams square-root space, https://arxiv.org/abs/2502.17779 .
- Patrascu-Demaine, https://arxiv.org/abs/cs/0502041 .
- Baker-Gill-Solovay, https://doi.org/10.1137/0204037 ; Aaronson-Wigderson Thm 5.1, 5.3, https://www.scottaaronson.com/papers/alg.pdf#page=23 ; Razborov-Rudich, https://eccc.weizmann.ac.il/report/1994/010/ .
- Prior proofs U2637, U2643, U2646 as indexed; no novelty claim for classical MDS independence.

Next smallest target: on this fixed E graph source, prove from H actual source-authenticated candidate elimination with error-free full recall and thin fraction k^-eta while complete code/advice exponent sigma plus global semantic degree exponent delta <1. For U2616-style quantified receipts, investigate a genuine bounded-ambiguity conversion or source-independent relation whose U2637 thin-fiber count suffices. Any conversion from binary coefficient reads to systematic symbols must pay interpolation costs; any separate per-candidate reads must not be replaced by shared-transcript reads without proof. No complete proof of either P=NP or P!=NP.
