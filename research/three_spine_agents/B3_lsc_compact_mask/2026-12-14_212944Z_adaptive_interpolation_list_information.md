# B3 adaptive: interpolation-weighted thin-fiber information and direct PACOV calibration

Directive V2026-12-14-0823PT plus 0834/0839/0935/0943. Subsequent run, independent initialization U2570 retained. UTC intake identifier 2026-12-14 21:29:44. P versus NP OPEN. The interpolation double-count is classical; the new scope is simultaneous physical-code calibration with source-independent ordered variable fibers, errors and arbitrary t, and the source-authenticated thin-fiber crossing. No claim of bibliographic priority.

## 1. Intake and adaptive choice

Read current AGENTS.md, both README openings, relevant unconditional index head/corrections and tail through U2635, original U2624/25, U2628, U2632 including C5's exact U2616 source connection, pnp M49 PACOV-1..3, pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex Oracle-Levin proposition. Prior-chat and repo searches found M49 list/parity recovery, hash interpolation, rank weighted linear receipts, U1841, U2627/28/32, not this exact simultaneous variable-fiber calibration. Targeted, not archive-wide novelty audit. Full PIAC Library and historical CAS originals not reopened; operative contracts retained.

Actual proof passages retrieved, filename UTC snapshot 20:29:44–21:29:44; not scheduler completion times:
|Stream|UTC file|Passage|
|---|---|---|
|A1|20:58:03|U2631 near-linear inverse precision|
|A2|20:02:06 (87m38s old)|U2617 short 2CNF packing; also untimed SAT-guided residual-rank proof|
|A3|21:11:14|fixed-question separator and local NS slacks|
|A4|21:08:50|U2633 positive ticket routing|
|A5|21:11:20|U2634 spectral-excess block conditioning|
|B1|21:19:33|U2635 indexed affine gap amplification|
|B2|20:23 (about 67m old)|U2622 Walsh-local NS; also untimed relative-entropy group contraction|
|B3|20:32:10|U2624/25 rank-weighted receipts|
|B4|20:34:09|U2627 weighted curve scores|
|B5|20:35:59|U2626 Fourier-Strassen syndrome joins|
|C1|20:42:05|PZK canonical sparse parity quotient|
|C2|20:50:30|U2629 arbitrary linear-pin packing|
|C3|20:43:05|U2628 direct coherence|
|C4|20:51:38|U2630 finite-cone coupling|
|C5|21:04:48|U2632 centered relational coherence and exact source connection|
All 15 streams represented, 13 timestamped in window, two older fallbacks, not evidence of no further progress. Untimed files not assigned invented times. Bulk output truncated, selected missing proof sections separately retrieved. No scheduled-result bodies independently fetched, no full peer recertification.

Select PACOV direct physical-description endpoint. C5 U2632 full recall permits arbitrary variable lists, but its sufficient field threshold q>=2D/tau^2 can be excessive. Instead exploit univariate MDS t-wise interpolation for t as small as necessary. A1/A3/A4/B2 have native KRR/NS receipts but missing compact dual acquisition; A5/C1/C4 require actual marginal geometry; A2/B1/C2 require actual source conversion; B5's exact constructive algorithm needs acquired small branchwidth, not universally known. PIAC needs actual aE(k)<k and CAS both acquisitions. No claim of comparative proof proximity.

## 2. Finite interpolation count (unconditional)

Fix q=2^b, 1<=k<=q, R=kb. The source y ranges over ALL R-bit strings interpreted as the k field coefficients of P_y(X) of degree <k. A single physical code D of length ell specifies an arbitrary relation R_D(z,a) on F_q^2 independently of y; arbitrary computation allowed for the finite count. Invalid codes define empty relation. All advice and quantified ports counted. For each z define L_z={a:R_D(z,a)}, l_z=|L_z|. Sort the nonempty fibers by (l_z, canonical z), independent of y. For any prefix I of B sites and actual y write H=number of z in I with P_y(z) in L_z. Let e_t(I) be the t-th elementary symmetric polynomial of the l_z on I. For any integer 1<=t<=min(k,h), the number N_h of sources with H>=h satisfies

    N_h * binom(h,t) <= q^(k-t) e_t(I).                 (1)

Proof: count pairs (source, unordered t distinct matching sites). Each qualifying source contributes at least binom(h,t). On fixed t distinct sites the evaluation map F_q^k -> F_q^t has rank t by Vandermonde (first t coefficient columns invertible), so each allowed tuple of symbols has exactly q^(k-t) preimages. Summing products of list sizes proves (1). No decoding algorithm, field-query oracle, or assumed list-size theorem is needed. Unlike a pairwise coherence argument this retains arbitrary t, including t<k. For B<=k and full recall on I, equality holds for the number of compatible sources: q^(k-B) product_(z in I) l_z.

## 3. Simultaneous variable-fiber calibration (unconditional finite)

Fix S>=1, integer lambda>=1, and

    L=ceil(log2(S+1))+ceil(log2(q+1))+lambda.

At least 1-2^-lambda fraction of sources simultaneously satisfy, for every physical code D of length ell<=S, every nonempty ordered prefix I, and every 1<=t<=min(k,H),

    q^t binom(H,t) <= 2^(ell+L) e_t(I).                (2)

For a fixed D,I the bad event (some t violates (2)) is monotone in H: the t-domain expands and binom(H,t) increases. If nonempty, let h0 be the smallest bad H and choose one t0 witnessing it. By (1) and uniform source, the ENTIRE bad event has probability <2^(-ell-L). There is no union over source-dependent subsets of matched sites and no need to charge a separate t union. Union over <=q prefixes, <=2^ell physical codes per length and ell=0..S gives <=(S+1)q 2^-L<=2^-lambda. This fixes the code semantics before selection. Arbitrarily many erroneous candidates, abstentions (empty fibers) and unequal list sizes are permitted.

Full recall corollary: if actual P_y(z) lies in L_z at every z, take B=t<=k smallest fibers. H=t and e_t=product l_z. Therefore

    sum_(first t sites) log2(q/l_z) <= ell+L.           (3)

In particular if B_J sites have 1<=l_z<=J, for every J in [1,q] simultaneously,

    min(k,B_J) log2(q/J) <= ell+L.                      (4)

This needs neither full decoding nor k hits if the physical description is much smaller than R. For B_J<=k, the information bound is exact before union slack. In the noisy case let B be a prefix with every l_z<=J and H>=theta B. For H>=k, apply (2) at t=k and use binom(B,k)<= (e B/k)^k, binom(H,k)>=(H/k)^k:

    ell+L >= k log2(q theta/(e J)).                    (5)

For H<k use t<=H in (2); the bound is allowed to be vacuous. Exact integer (2), not a numerical logarithm, is the implemented calibration.

Red-team controls: singleton lists on exactly t<=k known sites and full lists elsewhere leave exactly q^(k-t) compatible polynomials. Thus one cannot replace min(k,B_J) by k at arbitrarily sparse coverage. Even b+1 possible symbols {0,e_1,...,e_b} (binary basis) have full affine span, so no nonzero linear measurement is forced although list information is b-log2(b+1). Direct lists extend U2624 linear receipts in this sense. An ordinary full-list relation has zero information and is consistent with any source. Choosing thin fibers after seeing the source without paying selection is invalid; the ordered list sizes are fixed by D alone. Classical RS interpolation/list counting credited, not claimed new.

## 4. New canonical source and precise source-bound conditional application

Marked assumption H*=P=NP AND PH=P AND E=NE AND EXP=NEXP AND EXP not subset P/poly. All follow from P=NP: coNP=P, PH collapse, fixed PH search and explicit bounded circuit-equivalence/minimization via Sigma2; unary clock padding yields E=NE and EXP=NEXP with all query/witness bits written; Meyer (Williams ICM Thm5.5, p17) gives EXP not subset P/poly (also NEXP not subset P/poly). No PSPACE or #SAT collapse. Murray-Williams requires one common circuit exponent for every NP language for its NP easy-witness theorem, not provided by H. BPP=P by fixed PH containment.

Fix d>=5 and actual fixed-level ordinary solvers/prefix search algorithms and finite exponents on complete padded inputs BEFORE scales. Encode D as fixed-depth ordinary quantified relation, full declared bits. Matrix evaluation for candidate source y,D: explicitly enumerate all q^2 (z,a) pairs, evaluate fixed Q_d membership, accumulate list sizes and the true-hit bit for each z, sort nonempty fibers, update e_t by e_t <- e_t+l_z e_(t-1) descending, update H and evaluate integer (2) on all prefix/t pairs. No exact #P assumption: q^2 enumeration paid. With unary q,k,R,S and field modulus on explicit input, the bad relation belongs to P^Sigma_d even without H. Quantify exists full y forall capped code D with this matrix and base code exclusions; fixed PH (conservative depth d+3 with polarity padding), not descriptor-size polynomial. Under H choose actual algorithms for these uniform languages, including explicit circuit evaluation and prefix search. Use S=R, lambda=2, k=2^m, b=ceil((1+xi)m), fixed rational xi>=0, q=2^b. Field modulus acquired by enumeration of monic candidates and ordinary irreducibility checking in 2^O(b); choose canonical first. Exact base descriptions <=R-4 excluded separately by counting at most 2^(R-3)-1 tables. Thus >1/2 fraction qualify jointly and lex-first exists. This is a NEW source, not claimed identical to U2624, U2628 or U2632. All table bits, code/advice, unary caps, sort, large integers, output and failure work charged.

For precise resource ledger let X be full padded query length, at least R+S+q. Fixed-d membership cost <=poly(S+b) under H. Matrix time <= q^2 poly(S+b)+ q k poly(R+S+b)+ poly(q+b+R) (Horner qk, sort, e_t <=q^(2k), binomial integers O(R+S+b) bits). Workspace may store q sizes and hit flags plus O(k(R+S+b)) DP bits, source, queries and membership solver scratch. All polynomial in X. Prefix query solver actual time <=X^a for a fixed a after ordinary bit-model conversion; <=R+1 calls plus field work and writing full X queries per call, T_total<=O((R+1) X^a)+2^O(b) enlarging a to include all construction; peak <=O(X+T_total); CM<=O(T_total(X+T_total)) in bounded allocation. No free input access. Since X=2^O(m), lex-first coefficients in E bit access on length m+ceil(log2 b) (invalid position zero, selected lengths strictly increasing). Graph language G(z,a)=[P_y(z)=a] in E on length 2b, invalid lengths totalized. Both are uniform under H, with uncontrolled exponential-time coefficient. Base exact code exclusion yields Omega(R/log R) ordinary bounded-fan-in gate lower bound. Padding cannot preserve a supposed smaller exponent automatically.

Transfer C5 U2632's actual construction to this NEW graph language: choose once its fixed deterministic E machine, ordinary indexed exact local tableau verifier V with perfect proof iff G(z,a). This is an exact static tableau; no constant PCP gap asserted. Use the previously scoped U2616 sound NO bank admission A(z,a)=exists P forall b_pin exists I forall t: not J_V(z,a,P,b_pin,I,t), with syntax and actual source replay. C5 verifies physical length soft-O((p+K+1)poly(m)) for p pins and <=K selected actual tests, including sorting and full occurrences. R_D(z,a)=not A padded Q_5, full recall because true symbol has perfect proof. Fix d>=5 and original graph verifier identity before testing acquisition; same R_D on all z,a. If one actually acquired p,K<=R^(1-eps), total ell=o(R) with polynomial m factors, AND B_J thin fibers, then (4) gives contradiction for

    min(k,B_J) log2(q/J) > ell+L.                       (6)

In particular J<=q^(1-eta), fixed eta>0, only B_J> (ell+L)/(eta*b) sufficient (when <=k). Full k-site coverage forces ell+L>=eta R. Example q=2^(2m), k=2^m, B_J=k, J=1; new exclusion is ell>=R-L at thin fraction 2^-m. U2632 centered bound with tau of order c/sqrt J asks q of order k J/c^2=2^(3m), not satisfied by this field at that calibration; (6) avoids that tariff. This comparison is between sufficient contracts on newly calibrated sources, not an inherited guarantee on old sources.

Attempt acquisition from H: fixed PH decides actual explicit admissibility and supports bounded search; expanded V has 2^O(m) constraints and exponent depends on source generator. No derivation that its compact pin/seed bank exists on even the threshold number of z. Generic locality/perfect completeness does not suffice: C5 guard-chain transformation preserves exact language and forces R_D to be full for K(p+1)<chain length. That is a different verifier, not a counterexample to the chosen literal V. Direct search on explicit y returns true symbols, but putting a distinct symbol at t independent sites takes tb bits plus addresses, matching the information budget. Hashes conveying t independent field labels cannot be free advice. Nonlinear list control above shows a route via arbitrary predicates rather than forced parity; it still does not acquire any. End marked assumption.

## 5. Implication DAG and win-win

H -> PH=P/coNP=P and actual fixed solver exponents [proved].
H -> E=NE, EXP=NEXP [proved padding]; H -> EXP and NEXP not subset P/poly [Meyer, proved conditional].
H + finite (2) -> NEW uniform E hard table, graph and source-fixed local tableau [proved conditional].
H + same source -> small Q_5 relation satisfying (6) [OPEN].
Finite (2) + relation satisfying (6) -> contradiction [proved].
Exhaustive branch L0=relation acquired or not: H+L0 impossible; H+not L0 gives a lower bound on this source-specific admission family, not unrestricted SAT. No second branch contradiction. Necessary conjunction has same source and same parameters but missing compact acquisition. No contraction of arbitrary actual SAT exponent c to 1+(c-1)/2 proved. Alternative native planar exact route remains conditional on universal productive width/reduction; CAS both acquisitions open; PIAC crossing open. Neither P=NP nor P!=NP proved.

## 6. Comprehensive model/resource audit

Original physical SAT scale X_sat distinct from padded source calibration X; resource vector above is for generator, not SAT solver.
|Region|Actual theorem/model|Applicability/slack|
|---|---|---|
|Williams|2013 Thm4.11 polynomial SAT time/space TS=Omega(X_sat^(phi-eps)) all eps>0; separate 2cos(pi/7) small-space bound; Thm5.1 fixed QBF_k small space|No same-machine upper pair; (T,S)=(X_sat^3,X_sat^2) compatible with these SAT constraints.|
|FLMV/Lipton-Viglas|Deterministic random-access SAT time exponent c<phi excludes appropriate positive small workspace exponent; historical sqrt2 subpoly-space bound|No matched small-workspace upper bound or near-linear reduction.|
|Information transfer|Patrascu-Demaine amortized randomized Omega(log n) for specified dynamic data structures/word models|List information is not a mandatory dynamic operation/cut count; no matched reduction.|
|CM and head moves|pnp original CM=sum live storage per microstep including still-needed input; explicit tournament residence Omega(X_sat^2) in its fixed-cell acquisition model|Generator CM upper stated above; not auxiliary workspace; no compact-source or unrestricted SAT/head-move transfer.|
|Entropy|Independent t evaluations have tb bits; (1) bounds compatible source cardinality|No justified entropy-to-time or physical energy relation.|
|Circuit size/Kannan|Counting lower bound on NEW source and Meyer conditional EXP consequence; Williams algorithms-to-lower-bounds restricted classes and easy-witness hypotheses|Strict crossing only (6). Ordinary minimizer does not guarantee small output. No universal exponent.|
|Oracle-Levin|Original FWLD proposition under H: Kt(y)<=c(Kt^NP(y)+1), fully charged explicit queries|Our uniformly generated y has Kt=O(m) under H (program plus log exponential time), not time-bounded incompressibility in Levin sense. No unbounded same-output ratio.|
|Proof complexity/query/pebbling/branch programs|C5 guard chains, C2 dual-distance and B5 branchwidth model bounds|No compulsory proof representation or unrestricted transition lower bound.|
Joint feasible region not excluded: large fixed polynomial time/space and their bounded allocation CM remain compatible. No false multiplication of independent extrema.

BGS ordinary relativization: fixed external oracle independent of y leaves finite interpolation and code count intact. P^A=NP^A (PSPACE-complete A) can support oracle-aware explicit padded source selection, but not compact acquisition. A free source-dependent oracle changes code semantics and invalidates counting. AW Def2.3 orientation: separation C^tildeA not subset D^A; inclusion C^A subset D^tildeA. AW Thm5.1 PSPACE-complete A and multilinear extension has NP^tildeA subset P^A; Thm5.3 has NP^A not subset P^tildeA. Interpolation of a specified explicit finite source is not a free algebraic-oracle evaluation; the combinatorics survive fixed oracle semantics. No indispensable inference proven to fail in these countermodels. Natural proofs: large property and constructivity under H, useful against capped codes; RR's conditional cryptographic hypothesis is not assumed under H. No barrier bypass claimed. Circularity: same-source relation is excluded by construction; asserting that H acquires it would be the missing implication, not a consequence of optimizing an explicit table.

## 7. Executed finite audit

Python exhaustive all 16^4=65,536 relations on GF(4)^2, k=2; every threshold J and every feasible h,t: 1,168,929 comparisons. Independent sorted-prefix audit of all same relations: 936,960 inequalities and 131,010 exact full-recall identities at B<=k. GF(8), k=3, 500 pseudorandom relations (seed 2636), all J,h,t: 49,082 inequalities. Total 2,285,981 exact checks, zero discrepancies. Code: enumerate all q^k coefficient tuples, compute polynomial by Horner with XOR and reduction by irreducible binary polynomial 0b111 or 0b1011; for each selected prefix accumulate hit histogram and e_t by descending DP; compare count*binom(h,t)<=q^(k-t)*e_t. Exact equality for full recall B<=k separately. Finite semantic checks, not a proof of asymptotic acquisition or independent certification.

Next smallest target: on the literal NEW exact graph verifier, establish sound candidate elimination reducing a field fiber to q^(1-eta) on more than (ell+L)/(eta b) distinct z, with ell=o(R). Alternatively transfer large-list failure to an established unrestricted bound on the same solver. Try actual source-specific algebraic constraints or positive no-signaling local receipts; neither generic guard-chain locality nor arbitrary optimum search suffices.

Primary sources reviewed: Guruswami–Sudan 1998 report https://eccc.weizmann.ac.il/eccc-reports/1998/TR98-043/index.html (related list decoding, not invoked); Brakensiek–Chen–Putterman–Zhang 2026 https://arxiv.org/abs/2607.19576 (list recovery context, abstract only, no capacity theorem invoked); Meyer in Williams https://people.csail.mit.edu/rrw/ICM-survey.pdf Thm5.5 p17 visual; Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf Thm4.11 visual and Thm5.1 text; FLMV https://lance.fortnow.com/papers/files/tst.pdf abstract; Murray–Williams https://eccc.weizmann.ac.il/report/2017/188/ abstract; BGS https://doi.org/10.1137/0204037 abstract; AW https://www.scottaaronson.com/papers/alg.pdf Thms5.1,5.3 visually checked; Patrascu–Demaine https://doi.org/10.1137/S0097539705447256 abstract. No ETH/SETH, no cryptographic premise. P versus NP OPEN.

## Publication refresh
Registry U2636 appeared during publication. Re-fetched actual A2 proof at https://github.com/j15marti/pvsnp/blob/590dab4831cb2151bbc431cda587d053fab2b94f/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-14_212726Z_adaptive_entropy_budgeted_provenance_packing.md (Sections 2–4). Its chain-rule deficit and random independent u-row restriction bound unit-bank fractional mass by omega_max K/(beta_L pi_L)+1/(L+1) even for arbitrary nonlinear conditioning of KL cost K, with a separate common-provenance requirement. This strengthens the negative evidence for generic pin-based candidate elimination but is not a lower bound for the literal graph verifier V or all admission forms. A2 filename 21:27:26 is now inside the rolling window: 14 of 15 streams have a retrieved timestamped report inside; B2 remains older fallback, its untimed report also read. No scheduled-result bodies retrieved. Registry entry U2637 committed at 0f43f05ef299fa2e7ed48d38a9cf11980ad6b6d6. No change to finite theorem or conditional crossing.
