# A4: Near-total feasible-selector rewrite, energy barriers, and a universal-initializer reduction

Directive V2026-12-14-0823PT plus 0834/0839/0935/0943. A4 CACC adversarial audit, original A4 directory; subsequent run, independent initialization retained. Intake 2026-12-15 09:15:10 UTC. P versus NP OPEN. New finite unconditional results in Sections 2–4; conditional same-source application in Section 5. No literature-wide novelty or independent formal certification claimed.

## 1. Intake and choice

Read current AGENTS.md, both README openings, unconditional.txt opening/corrections and relevant tail through U2812 (2,387,211 characters retrieved), original U2786/U2799, original pnp M49 PACOV, pnp CM_Forbidden_Region_Status_2026-11-22.md, pvsnp latex/semantic_coverage_fwld.tex actual oracle-Levin theorem/proposition, Dec13 unified diagnostic. Prior-context search recovered U2634/U2651 spectral and cluster rounding, U2804 predictable replay, PIAC audit and earlier consistency/certificate limits. Full historical CAS and PIAC manuscripts not reread; no exhaustive novelty audit.

Latest substantive report commit / latest completed result times UTC Dec15; commit links https://github.com/j15marti/pvsnp/commit/PREFIX:
|Stream|Commit UTC|Completed UTC|Commit|Mathematics inspected|
|---|---|---|---|---|
|A1|09:07:17|09:10:19|4744041f|U2812 projected graph and near-full negative information|
|A2|09:10:08|09:10:49|c29cac7f|Growing-clock census and authenticated history floor|
|A3|09:08:21|09:09:18|b0137502|Full-grid mixed-label incidence and list PACOV|
|A4|08:18:30|08:19:56|528298cb|U2799 conditional replay|
|A5|08:21:28|08:22:48|9f6e0837|U2801 forest chart; correction 97cc9f4a at 08:21:40|
|B1|08:33:48|08:34:48|acb768b5|U2803 weighted halfspaces|
|B2|08:28:28|08:29:39|3a0146d9|U2802 overlap-local maximum|
|B3|08:37:45|08:38:28|676d52b0|U2804 predictable replay|
|B4|08:39:11|08:40:06|bc612f02|U2806 relative factorial census|
|B5|08:38:26|08:39:23|6057bceb|U2805 positive runtime census|
|C1|08:47:10|08:48:31|eab09e17|U2807 rank saturation|
|C2|08:52:08|08:53:19|1b4228ce|U2809 implicit relative graph|
|C3|08:48:23|08:49:37|a5347e0a|U2808 causal KL ledger|
|C4|08:56:00|08:57:51|b3521aed|U2810 quantified flag and strategy census|
|C5|09:02:59|09:04:07|acfa9af1|U2811 adaptive negative receipts|

All 15 active CAS/CACC identities reconciled, latest repository reports and completed-result records retrieved in preceding hour; mathematical passages rather than titles read. Some bulk output was truncated, followed by narrower excerpts; no complete independent recertification. Native-clock U2807/U2809/U2812, A2's growing-clock floor, and U2805 are strong independent endpoints; no native low classifier/admission or same-clock contraction derived. C5/B3/C3 information ledgers need a compulsory computational interface; A3 full-grid mixed-label extraction is stronger for common numerical duals but does not acquire them; A5 graph charts need acquisition; B1/B2/C4 restricted methods; B5 planar productive exchange still open. CACC fixed exponent and PIAC aE(k)<k not derived. Select U2799's next concrete repair edge for adversarial testing, not a claim of global ranking. Rather than assume spectral mixing or a monotone descent operator, solve a completely mixed finite game exactly.

## 2. Near-total rewrite theorem (unconditional)

Fix p>=2, nonempty finite independent question variables Q_1,...,Q_p, and an independent Bernoulli layer H with Pr[H=1]=a, 0<a<(p-1)/(2p-1). Every prover receives only Q_i and has a binary answer. On layer H=0 the actual verifier accepts iff all answers equal. On H=1 it accepts iff all answers zero. Any extra verifier tape bits conditional on H are independent of the questions, but the selector may depend arbitrarily on them. For uniform-tape implementation choose dyadic a and binary-uniform questions. The all-zero local policy wins perfectly; indeed the pinned layer forces every positive-probability question to receive zero in any perfect deterministic local strategy.

Use U2799 energy E(F)=u(F)+sum_i C_i(F), with u actual rejection and C_i exact conditional replay disagreement. Let F0 return all ones on H=0 and all zeros on H=1, so u=0 and E0=2p a(1-a). Consider ANY pointwise-accepting deterministic central selector F. It must agree with F0 on H=1 and must flip either all or none on H=0. Let A be indicator of a flip on the equality layer, s=E[A|H=0]. Let x_i(q)=E[A|H=0,Q_i=q]. Then E x_i=s and local conditional zero probability is a+(1-a)x_i. Thus exactly
 E(F)-E0 = 2(1-a)[p(1-2a)s-(1-a) sum_i E x_i^2].      (1)

The mean-zero variables x_i(Q_i)-s are pairwise orthogonal under H=0 by independent questions. They are orthogonal projections of A-s onto the corresponding centered question subspaces. Bessel's inequality (or expanding E[(A-s)-sum_i(x_i-s)]^2>=0) gives
 sum_i Var(x_i)<=Var(A)=s(1-s),
 hence sum_i E x_i^2<=s+(p-1)s^2.                     (2)
No independent assumption about selector decisions or their correlations. Combining,
 E(F)-E0 >= 2(1-a)s [A0-(1-a)(p-1)s],
 A0=p(1-2a)-(1-a)>0.                               (3)
Consequently ANY strict improvement preserving pointwise acceptance must change strictly more than
 s*=A0/((1-a)(p-1))=1-pa/((p-1)(1-a))              (4)
of the equality tapes. The actual full-tape distance is (1-a)s, not s. For identical uniform Q_i in {0,1}^m, bound (3) is attained exactly at every s=j/2^m: set A=1[Q_1<j]. Thus the exact minimum over selectors at those distances is known, not just a local Lipschitz bound.

Choose p a power of two and a=1/(4p). Then E0=(1/2)(1-1/(4p))>1/4, and s*=1-1/[4(p-1)(1-1/(4p))]. As p grows, s* tends to 1 while E0 tends to 1/2. Even a repair changing a 1-o(1) fraction of all equality tapes can fail to improve. Any acceptance-preserving path with individual step distance <=h on equality tapes from F0 to the all-zero strategy has a point within h of s*/2, by the triangle inequality for distance. Its peak energy is at least
 E0 + A0^2/(2(p-1)) - 2(1-a)^2(p-1)h^2.             (5)
A row-by-row path attains the parabola (3) at grid distances, with step 2^-m. This proves an asymptotically exact barrier for small-step feasible paths at fixed p,a, and an Omega(p) barrier for p growing with h=o(1). For p=2,a=1/8: E0=7/16; s*=5/7; maximal excess 25/128. All such bounds refer to central response distance, NOT circuit edit distance. One compact rewrite F=all zero solves this exact game; all inputs, conditioning and selectors are elementary. Thus even zero maximal correlation between prover questions does not imply monotone bounded-radius consistency descent; it does not imply computational hardness.

## 3. Unconstrained repair control (unconditional, different initializer)

The restriction u=0 is essential in Section 2. For p=2,a=1/8, allowing rejection on a small number of pinned tapes may lower energy; for example switch all answers on a independent subevent of the pinned layer of whole-tape mass t (0<t<=a) to one. Then the rejection increase is t, with total zero mass changing from a to a-t, and total energy difference t+4[(a-t)(1-a+t)-a(1-a)]=t(8a-3)-4t^2=-2t-4t^2 at a=1/8. Here t is actual whole-tape mass; use extra independent tape bits for an arbitrarily small dyadic t. This is a deliberate counterexample to an unqualified extension.

A separate trap permits arbitrary legal answers and rejection. In the same two-prover game, start instead with F1 constantly all ones, E(F1)=a. Let s=Pr[any answer differs from F1]; m_i=Pr[F_i=0]<=s and m_1+m_2>=s. U2799's replay proof implies E(F)>= actual rejection probability of the independently sampled local replay policy, NOT just its lower bound by 1-v. Because the original questions are independent and the layer is independent, this rejection equals
 a+(1-a)(m_1+m_2)-(2-a)m_1m_2.
 Using m_1m_2 <= s(m_1+m_2)/2 gives
 E(F)-a >= (m_1+m_2)[1-a-(2-a)s/2].
In particular a=1/2 gives strict increase for every 0<s<2/3. The optimum remains zero. This excludes universal strictly contracting local-step algorithms even without a pointwise-acceptance restriction when arbitrary initialization is allowed. It does NOT prove that the perfect initializer of Section 2 has this unrestricted property. Distinguish the two initializations.

## 4. Universal cheap accepting initializer with exact value transfer (unconditional)

For ANY ordinary one-round finite game G with at least one legal answer per prover, append a new dummy prover with constant question, answer alphabet of size B>=2, and an independent hidden uniform b in [B] in the verifier tape. Accept iff G accepts OR the dummy answer equals b. No original question contains b. Original verifiers and all original acceptance predicates are unchanged; malformed encodings rejected or legal defaults fixed. For any fixed classical deterministic local strategies the dummy answer is constant, original acceptance independent of b. Thus augmented value exactly
 v'=1/B+(1-1/B)v.
 If old game has perfect completeness it still does. If old value <=1/12, choose B=8; augmented value <=19/96<1/3. If desired this exact argument also holds for exact NS because their answer distributions depend only on question tuples and not on the hidden b; old marginal is NS. No claim about approximate NS conversion constants.
 
 There is a uniform, pointwise-accepting central initializer for EVERY source and label, including false ones: output any fixed old legal answer tuple and b for the dummy. It has u=0, old C_i=0, dummy C=1-1/B. By U2799 the minimum new energy is exactly (1-1/B)(1-v). The entire source distinction resides in consistency repair, not feasibility or initial-selector acquisition. For ordinary fixed binary answer encodings the initializer has O(total answer-width+log B) physical output/description overhead, verifier adds log B random bits and a constant question/compare, with fully paid routing. No counting, SAT, or source answer required.

There is a complexity consequence: suppose one fixed polynomial bound p0(J) (or a family-specific polynomial bound for each fixed uniform game family) guaranteed that every perfect-completeness augmented game with explicit input length J has a central circuit of description <=p0(J) with E<=1/4. Then EXP subset MA^NP subset PH. Proof: KRR Theorem 4/Corollary 7 and Section 4.2 give one-round ordinary polynomial-resource perfect-completeness verifiers for every EXP language, with negligible soundness on false inputs. Compile the verifier at x to explicit polynomial-size question/acceptance circuits; append B=8 as above. Guess F, validate syntax/length, then use NP-oracle polynomial-time almost-uniform sampling from actual nonempty question fibers via Jerrum-Valiant-Vazirani (1986), Theorem 3.5, including failure budgets and legal defaults. Independently sample for each prover with total variation error sum <=1/24. For good F the replay acceptance >=17/24; on every false input any replay is a local randomized strategy and acceptance <=19/96, regardless of F and sampler imperfections. Amplify using independent runs with one fixed F, threshold 1/2. This is MA^NP; standard Sipser-Lautemann shifts give fixed PH admission relative to NP (at most Sigma3 using an existential circuit and existential shifts, universal tape, P^NP matrix). Under P=NP this would put EXP in P, contradiction with deterministic time hierarchy. No claim that P=NP supplies the polynomial bound. In particular a uniform polynomial-time repair on this class giving such a circuit is sufficient to imply P!=NP; a generic repair with constant-factor strict energy decrease and polynomial description growth per step on every true instance would also suffice after a fixed number of steps. Require total bounded algorithms, legal outputs, and validity of the contraction at every reached selector, or else no iteration argument.

## 5. Same unchanged canonical source and full joint implications (conditional)

Use the SAME U2786 Y_(m,M) with M=N=2^m; no recalibration. M49/U2786 fixed partial-predictor interpreter implies t-log2 V(t,e)<=ell+m+2. Under H=P=NP the full table is generated in O(M^C) for one fixed finite C (all N+1 prefix calls, physical cap, output charged), hence its bit language lies in E and CC(Y_m)=Omega(M/m) by the included ordinary circuit tag. H independently implies PH=P and coNP=P, E=NE and EXP=NEXP via time-constructible padding, Meyer EXP not subset P/poly (Williams ICM survey Theorem 5.5; also direct canonical counting), thus NEXP not subset P/poly. These realize the joint conjunction H*. Bounded circuit equivalence/synthesis and polynomial witness search follow at their explicit physical cap, not at arbitrary exponentially succinct scale. Exponential-scale witness output paid. BPP=P by fixed PH inclusion. Murray-Williams EWL assumes one fixed circuit exponent for all NP languages, and does not supply small KRR prover circuits here.

Take the actual KRR pair for this E language and complement, append B=8 to both. The common decoder is fixed, source-independent code; at each x both initializers are uniformly available and perfectly accepting, with known identical E0=7/8. Under H fix actual approximate sampler code and conservative decoder implementation exponent d for O((B_F+poly(m))^d) time/template cost, where B_F denotes physical bits of the supplied central selector, not lottery alphabet. Fix d before beta. For any fixed 0<beta<1/d, a B_F<=M^beta circuit with E<=1/4 on a true label gives via replay acceptance >=17/24, fixed local coins, one explicit response template per prover with charged central circuit, routing, sampler, random bits and output. All ports and calls fit M for large m (strict slack 1-beta*d); separate templates/advice charged at expanded U2786 admission cap. On false labels no local policy accepts >1/3. Thus exactly as U2799, but with the explicit new initializer available on BOTH labels, the same U2786 predictor is sound and covers at most ell+m+2 addresses. All but O(m) true labels therefore require a central repair of physical description >M^beta to reach E<=1/4, regardless of whether the repair is found efficiently or selected nonuniformly per input. This is conditional, not an unconditional general selector floor; the actual KRR prover has poly(T) time, not T^epsilon.

DAG (jointly necessary consequences):
 H -> H* and ordinary bounded search [proved implication].
 H -> actual U2786 canonical E source + KRR pair [proved implication].
 Any KRR pair -> cheap same-energy initializers on both labels [Section 4 unconditional transform].
 H + U2786 + U2799 + transform -> small-repair exclusion on most genuine addresses [proved conditional].
 H -> subcritical, source-native global repair on >ell+m+2 true addresses [OPEN].
 Last two edges would contradict each other on the identical Y. For contraction exponent epsilon in T on the actual source, fix C,d then require C epsilon d<1. Do not choose epsilon before the solver exponent; physical output and all acquisition costs paid. Neither local energy barrier nor cheap initialization proves the open edge. An exhaustive split on existence of small repairs under H yields contradiction only in existence/coverage branch; failure gives large/inconsistent strategies, compatible with H. A split on acceptance-preserving local versus arbitrary nonlocal repair also fails: first branch is excluded on elementary sources, second branch explicitly repairs those sources in constant semantic operations, no contradiction. Independent native census route U2807/U2812 still needs actual low admission; information budgets of C5/B3/C3 are not compelled by arbitrary algorithms. No P=NP construction closed.

## 6. Resource and barrier audit

|Resource/model|Precise inequality or status|
|---|---|
|Physical toy source|p binary-question ports of m bits each, log(4p) hidden coins for dyadic a=1/(4p); explicit equality/pin verifier O(pm+poly(p)) physical description/time with ordinary encoding, compact F0 and F* O(pm+poly(p)) or smaller; expanded tape domain 2^(pm+log(4p)). s counts probability mass, not operations. Row path may use 2^m updates, each compactly represented; one global rewrite bypasses.|
|Canonical source|M=2^m, T_gen=O(M^C), peak memory <=O(M+T_gen), CM<=O(T_gen(M+T_gen)) in charged bit allocation. Decoder bit cost O((B_F+poly(m))^d), p(m) calls polynomial(m) factor, U2786 dictionary O(M^2), shifts O(M^2 log^2 M), universal challenge O(M log M); polynomial matrix and generation costs. No exact counts. Slack 1-beta*d>0 for exclusion, missing H upper bound at same scale.|
|Lipton–Viglas/FLMV/Williams|SAT on respective RAMs: subpolynomial workspace time exponent sqrt(2), phi (FLMV), and 2cos(pi/7) (Williams regime); Williams Thm 4.11 simultaneous polynomial time t and space s require t*s=Omega(n^(phi-epsilon)) for every epsilon>0. No matched SAT length n, time and space for repair. Generic assumed SAT solver exponent 3 with space exponent 3 not excluded. No joint region crossing.|
|Information transfer / communication / cell probe / head moves|Conditional projection inequality and tape mass are not communication bits, reads, head moves, or cumulative operations. No matched compulsory interface. U2804/U2808/U2811/U2812 scoped laws cannot be imported for free.|
|CM / pebbling|Original CM=sum_t S_t counting physical live storage incl. retained input; explicit T_odd Omega(n^2) residence bound requires fixed independent input cells, no free external copy and bounded acquisition. Toy and KRR are compact circuits; no transfer.|
|Entropy / circuit size / proof complexity|Bessel variance is not Shannon information or proof length. Exact toy trap has small circuits; no unrestricted lower bound. Conditional canonical CC=Omega(M/m), scoped repair description floor M^beta; Kannan fixed-degree and ACC algorithms-to-lower-bounds do not bound arbitrary SAT. No proof-system simulation or universal small certificate.|
|Oracle-Levin|Original proposition under H: Kt(z)<=c(Kt^NP(z)+1), with explicit charged queries, fixed solver and time included; unbounded ratio would suffice, not derived. Kt random-string oracle criterion EXP=NP^R_Kt and infinite PH subset criterion likewise need actual admission.|
|Other models|Query cost, branching programs, communication, proof length, entropy and live memory remain different quantities; no new unrestricted simulation or contradiction.|
 
Ordinary oracle audit: BGS collapse oracle A=PSPACE-complete has P^A=NP^A=PSPACE. The finite energy identities, independent-question construction and lottery value transfer survive every fixed oracle if local questions and verifier tape semantics are preserved. Relative NP sampling and fixed-level admission can likewise use the proper oracle; the ordinary KRR construction for arbitrary oracle computations is NOT justified. Do not assert a contradiction relative to A. Even if one writes a mixed collapse proof, AW Thm 5.1 has NP^(tilde A) subset P^A and Thm 5.3 has NP^A not subset P^(tilde A). The new finite identities depend on no special algebraic evaluation and cannot break these; authentic ordinary circuit counting and KRR source proofs do not automatically extend to oracle gates and arbitrary low-degree extensions. No essential nonrelativizing or nonalgebrizing inference established. Natural proofs audit: finite trap is a property of an initializer in a game, not a large constructive useful property excluding unrestricted circuits; the conditional canonical circuit counting does not itself break natural proofs. No PRG assumption, no hidden ETH/SETH, no circular inference of a repair from optimization.

## 7. Executed audit and next experiment

Exact Python arithmetic tests in this run: 3,540 constrained selector configurations (1,794 strictly positive lower-bound cases); 65,536 exhaustive arbitrary two-prover selectors on 8 uniform tapes (21,066 strictly inside the unconstrained trap); 6,400 deterministic-policy lottery checks across 100 seeded random old games. All passed, including exact value transform and inequality (2). No tests of the actual KRR canonical source; not independent formal verification. The unconstrained pinned-flip counterexample in Section 3 was checked analytically. Row saturation and path peak are analytical results. No priority claim for classical Bessel/variance, union bound, or independent lottery.

Next smallest target: identify a native KRR repair operation that is NOT limited by tape-distance radius and is certified by ordinary algebraic source identities, or prove the complementary high-energy branch forces an independent unrestricted contradiction. Test whether A3's mixed-label list decoder can be adapted to extract a legitimate small central repair (not a mere low marginal), and whether B3/U2804 tariffs can be enforced on the actual repair history without postselection or free state. Retain C1/C2/A1/A2 native-clock alternative. In particular do not spend another run assuming a generic strict energy descent based solely on conditional replay, spectral mixing, local feasibility, or a small initial circuit.

## References

1. Kalai, Raz, Rothblum, *How to Delegate Computations: The Power of No-Signaling Proofs*, Theorem 4, Corollary 7, Section 4.2, https://www.ias.edu/sites/default/files/math/csdm/13-14/KalaiRaRo.pdf (unconditional MIP part, not the crypto argument).
2. Jerrum, Valiant, Vazirani, *Random generation of combinatorial structures from a uniform distribution*, Theorem 3.5, https://doi.org/10.1016/0304-3975(86)90174-X .
3. Williams, *Algorithms for Circuits and Circuits for Algorithms*, Theorem 5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf .
4. Williams, *Alternation-Trading Proofs, Linear Programming, and Lower Bounds*, Thm 4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf ; FLMV https://doi.org/10.1145/1101821.1101822 .
5. Aaronson and Wigderson, *Algebrization*, Thms 5.1 and 5.3, https://www.scottaaronson.com/papers/alg.pdf ; BGS https://doi.org/10.1137/0204037 .
6. Murray and Williams, *Circuit Lower Bounds for Nondeterministic Quasi-Polytime: An Easy Witness Lemma for NP and NQP*, https://eccc.weizmann.ac.il/report/2017/188/ .
7. Original M49 PACOV https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-06_M49_PACOV_PARTIAL_AUTHENTICATION_COVERAGE.md .
8. U2786 https://github.com/j15marti/pvsnp/blob/48f14a48079b00c63ffd4bb05e8ee2190af708b6/research/three_spine_agents/A4_cas_universal_adversary/2026-12-15_071241Z_adaptive_partial_policy_gap_and_canonical_support.md .
9. U2799 https://github.com/j15marti/pvsnp/blob/528298cb5ae8cfd902834e17736481ef29b6c303/research/three_spine_agents/A4_cas_universal_adversary/2026-12-15_081301Z_adaptive_fiber_resampling_central_selector.md .
10. Original oracle-Levin and CM sources in Section 1.
