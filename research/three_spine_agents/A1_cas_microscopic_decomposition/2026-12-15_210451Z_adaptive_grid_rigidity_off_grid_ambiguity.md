# A1 — Exact KRR grid rigidity, backward mass propagation, and off-grid ambiguity

2026-12-15 21:04:51 UTC intake. Subsequent run, independent initialization retained. Directive V2026-12-14-0823PT and supplements 0834/0839/0935/0943. **P versus NP remains OPEN.** No independent end-to-end certification.

## 1. Intake and selection

Read both README openings, pvsnp AGENTS.md, unconditional.txt header and relevant entries/tail through U2955, original U2184 (4da02ad), U2807 (eab09e), prior U2942, Dec 13 coordination, pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex. Prior-work search identified U2872, U2884, U2950 and U2954. Reviewed actual mathematical passages from all 15 research streams (including separately retrieved completed-result excerpts, some truncated). This is targeted mathematical review, not full recertification. UTC commit / completed-result times on Dec 15:

|Agent|Commit UTC|SHA prefix|Completed UTC|Relevant topic|
|---|---|---|---|---|
|A1|20:03:45|684956ef|20:04:45|coalition capacity|
|A2|20:09:20|eb8cafd2|20:10:35|linear noise rank lag|
|A3|20:10:57|efc1feb1|20:11:40|isolated KRR line fibers|
|A4|20:19:51|a9f52e1c|20:21:01|nonlinear noise|
|A5|20:20:29|1b2b724b|20:21:36|bit-score antidiagonal|
|B1|20:28:13|9ea5d7ed|20:29:09|shifted radix wiring|
|B2|20:24:57|9083e04b|20:26:04|policy syndrome|
|B3|20:33:15|301b8673|20:34:06|chain noncomposition|
|B4|20:41:24|f69acee3|20:42:32|linear seed kernel|
|B5|20:38:47|571dbfa9|20:40:01|line masks|
|C1|20:47:04|7d840d7b|20:48:32|cubic seed compiler|
|C2|20:57:39|fe834892|20:58:52|cubical support failure|
|C3|20:53:35|c8ffeeb9|20:54:21|robust honest-source sampler hardness|
|C4|20:56:25|2c01a3f0|20:57:57|signed character separator|
|C5|21:00:08|52aec50e|21:01:30|coefficient-free root-list transfer|

Commit links: https://github.com/j15marti/pvsnp/commit/PREFIX (replace PREFIX by table entry). Fourteen reports in rolling hour at intake; previous A1 commit 61m06s old, completion 60m06s old. None treated as missing/no advance. Full PIAC manuscript and native interpreter integration not completed.

Selection: merge C3's robust canonical native nonmember and C5's coefficient-free reconstruction with the actual KRR base verifier. A3 and C2 expose limitations of singleton injectivity and cubical closure. B4/C1 establish conditional chart compilers, not chart acquisition. B3 shows chain consistency cannot simply be composed. A2/A4/B2/B5 constrain repairs; A5 diagonal estimates need source authentication. C4/B1 give efficient supplied-structure computation, not universal coverage. U2807 remains the shortest inspected conditional endpoint. CACC/Kannan exponent transfer and PIAC still lack strict original-scale crossing; pnp planar route still needs universal productive hereditary exchange and charged discovery. No globally strongest spine claimed.

## 2. Backward mass propagation for the actual KRR base sum-check

Primary source: Kalai–Raz–Rothblum, How to Delegate Computations: The Power of No-Signaling Proofs, ECCC TR13-183 revision 1, https://eccc.weizmann.ac.il/report/2013/183/revision/1/download/ , printed pp28–32 (clause LDE, generating-function recurrence, actual tests), 80–81 (port embedding). We use the base oracle-PCP with authentic coefficient oracle. Its subsequent augmentation and oracle elimination have additional hypotheses; no claim about arbitrary strategies in the final game.

Let F be GF(q), H the h distinct grid elements corresponding to exponents 0,...,h-1, q>=h. KRR uses ell=3d+3. Its actual partial-sum polynomials satisfy
P_i(a,t,b)=sum_{j=0}^{h-1} P_{i-1}(a,H_j,b)t^j,
where a has i-1 field coordinates and b has ell-i. P_ell is fixed zero. Work with normalized distributions on the actual query rows, projectively consistent with singleton distributions; exact no-signaling implies this after the standard symmetrization. Allow each row-to-singleton marginal to differ by TV <=delta. Actual repeated queries are a set. Let p_i(z) denote singleton probability of P_i(z) !=0, e_i(a,b) the failure probability of the literal recurrence check on the corresponding joint row distribution. Set alpha=q/(q-h+1).

For a given j, if P_{i-1}(a,H_j,b) is nonzero and the test passes, the univariate output polynomial is nonzero of degree <h; at least q-h+1 of its q evaluations are nonzero. Taking expectations on this one joint row and transferring marginals gives
p_{i-1}(a,H_j,b) <= e_i(a,b)+alpha E_t p_i(a,t,b)+(1+alpha)delta.
No hypothetical global coupling of different rows is used. The universal factor alpha is sharp: choose a degree h-1 polynomial having h-1 distinct roots and nonzero leading coefficient (or mix with zero). This is an application of the Reed–Solomon minimum-distance identity, not a new coding theorem.

For any fixed z in H^ell, define A_i=E_{a in F^i} p_i(a,z_{i+1},...,z_ell), A_0=p_0(z), A_ell=0, and E_i the mean of e_i over a in F^{i-1} with fixed suffix z_{i+1..ell}. Then
A_{i-1}<=E_i+alpha A_i+(1+alpha)delta,
and
p_0(z)<=sum_{i=1}^ell alpha^(i-1) E_i+(1+alpha)delta sum_{i=0}^{ell-1}alpha^i.
If the uniform-row rejection rate is at most eps_i, then E_i<=q^(ell-i) eps_i. If all eps_i<=eps and q>h,
p_0(z)<=eps q^(ell-1)/(1-1/(q-h+1))+(1+alpha)delta sum_{i=0}^{ell-1}alpha^i.
Uniform test averages here refer to the literal rows, not arbitrary postselected full verifier tapes. For exact projectivity these equal the averages of the corresponding tests in the actual repeated independent sampling; when transferring approximate projectivity, add its TV cost. With q much larger than ell*h, alpha^ell=1+O(ell*h/q). Perfect acceptance and exact consistency imply P0(z)=0 with probability one at every grid point. This does not require affine charts or singleton-injective winning rows.

Test 7 with actual coefficient Phi=1 at a clause-grid address imposes P0(z)=prod_{j=1}^3(X(i_j)-b_j); hence at least one literal is satisfied. At exact perfection all grid clauses hold locally almost surely. Pins force the specified inputs. A deterministic Boolean gate's CNF includes the clause forbidding its actual predecessor values together with an incorrect output (equivalently an implication from the actual Boolean inputs to the correct output). If singleton input values are pinned, projectivity implies these same values almost surely in that clause row; P0=0 and Test 7 force the correct gate value. Induction over the DAG gives deterministic singleton values for ALL actual circuit gate addresses, including designated output gates. For repeated inputs deduplicate; NOT and input pins use their actual padded clauses. The proof allows arbitrary normalized exact NS distributions, not only affine distributions. It assumes authentic coefficient values and the specified deterministic circuit CNF with input pins. It does not assert uniqueness of off-grid proof symbols. KRR already uses source-correctness arguments; credit their soundness framework rather than claiming priority.

Quantitative caveat: if Test 7 uniform row failure <=eps7, its fixed-grid row failure <=q^ell eps7, plus any explicitly charged coefficient-oracle error. Combine with the P0 bound and marginal TV cost. With a uniform bound B on these row failure probabilities including P0, gate singleton error is <=B+sum of predecessor errors for exact projectivity (plus <=3delta for binary gates when transferring approximate marginals). Unrolling pays ancestor path multiplicity, not merely number of gates. This can be exponential in depth. It is not a polynomial robust bound for all circuits; see U2884 and KRR's own augmentation addressing this issue.

## 3. Actual off-grid ambiguity counterexample

Let X be the canonical gate-assignment LDE on F^d, individual degree <h, and assume d>=2,h>=2. Define L(T)=prod_{a in H}(T-a). For any lambda in F^d define
X_lambda(x)=X(x)+sum_{j=1}^d lambda_j L(x_j).
These are distinct for distinct lambda, agree on the entire grid, and have total degree <dh since max(d(h-1),h)<dh. The actual base Test 1 tests total degree on lines, not individual degree <h. Thus it accepts these alternative assignments.

Using the SAME actual nonzero clause LDE Phi, define
P0_lambda(z)=Phi(z) prod_{j=1}^3 (X_lambda(i_j)-b_j).
Individual degrees are <=2h-1 on address coordinates and <=h on sign coordinates (h>=2); hence total degree <2ell*h. Define each P_i_lambda by the literal recurrence in Section 2. Replacing a coordinate with a generating function gives degree <h there and leaves all other individual degree bounds unchanged. Thus the actual base degree tests accept these P_i as well. P0_lambda vanishes on H^ell because the gate assignment on the grid satisfies the original CNF and non-clause grid entries have Phi=0. Consequently P_ell_lambda=0 identically. All base tests pass for these genuine deterministic proof functions. No substitution of a different source or coefficient oracle occurs. Assume q is large enough for the stated KRR degree tests, as in the actual parameters.

For uniform shared lambda, this is a perfect classical/NS strategy. At each off-grid x at least one L(x_j) is nonzero, so X_lambda(x) is uniform on F. Write theta=(h/q)^d. Its agreement with canonical X at uniformly sampled x is EXACTLY
theta+(1-theta)/q.
For a uniform z with Phi(z)!=0 and all three i_j off-grid, the product is a degree-three polynomial in lambda with nonzero top homogeneous part (product of three nonzero linear forms in a polynomial ring over a field). Subtracting the canonical product leaves a nonzero polynomial of degree 3. Schwartz–Zippel gives agreement probability <=3/q. The excluded z have probability at most deg(Phi)/q+3theta. Hence agreement with canonical P0 is at most
(deg(Phi)+3)/q+3theta.
Even a perfect base strategy need not give high honest off-grid agreement. In actual KRR parameter scales q=Theta((log G)^10), h=Theta(log G), d=O(log G/log log G), this is O((log G)^-8) for P0, and near 1/q for X. For the C3 hard source log G=Theta(m), neither rate reaches C3's constant agreement threshold nor the sufficient C5 U2955 inverse-polynomial reconstruction thresholds m^-2 or m^-3. This is a counterexample to the missing acceptance-to-canonical-agreement inference, not a refutation of the decoders themselves. U2872's affine-ensemble determinism does not imply canonical off-grid uniqueness under these actual base tests. The augmented/final oracle-free verifier may enforce additional conditions; this counterexample is NOT asserted for it without a separate proof.

## 4. Same-source conditional circuit consequence and alternative extraction

Assume H*=P=NP. Follow C3 c8ffeeb9: N=2^m, s=floor(N/2), W=N^w for fixed w, same clock-blind ordinary U. |H_W|<2^s. For sufficiently small fixed kappa, circuits of <=kappa*N/m gates have at most 2^(N/8) encodings. Union of radius floor(N/4) Hamming balls of their truth tables has size <=2^((1/8+H_2(1/4))N)<2^N-2^s eventually. Lex first z outside both that union and H_W exists. Prefix existence is one fixed Sigma2 predicate on physical input including explicit prefix, unary N and W; candidate truth table and circuit/program checks have ordinary polynomial cost on this scale. Fix actual collapse solver exponent p>=1 before selecting w. Generate z in O((N+1)(N+W)^p) including full output, not subclock. For fixed w this gives its bit language f in E and circuit complexity >kappa*N/m. This is the same source and robust hardness as C3, not a new choice after seeing a sampler.

P=NP => coNP=P and PH=P, explicit bounded synthesis/equivalence in P. Padding gives E=NE and EXP=NEXP. The same hard f in E certifies EXP not subset P/poly, hence NEXP not subset P/poly. This directly illustrates Meyer's conditional lower bound (Williams ICM survey Thm5.5).

Use C3's fixed ordinary padded deterministic computation of z with logspace-indexed local tableau and designated output gates; output address i(a) computable in poly(m) with fixed constants. If an ordinary central finite-seed sampler circuit of size C implements perfect exact full-domain NS responses to the actual base PCP with authentic coefficient values, Section 2 yields direct extraction:
    input a
    compute gate-grid address i(a)
    query one fixed port at i(a), other legal questions fixed
    run sampler at a fixed supported finite random seed
    return the answer at that port
The random port injection/symmetrization of KRR preserves singleton marginals: deterministic symmetrized marginal at an address forces every port marginal there to be deterministic. Full Cartesian NS lets other port questions be fixed; if a sampler is promised only on actual tapes, a separate paid conditional tape construction is required (do not assume it). With full-domain assumption the fixed seed is valid because every supported seed yields the same pinned answer. Routing/input/seed/output sizes and field arithmetic are included in C+poly(m). Thus C>=kappa*N/m-poly(m) under H*. This bypasses canonical off-grid agreement entirely. Approximate output-grid error <=1/4 averaged over a and randomness also implies a fixed seed of Hamming distance <=floor(N/4), giving the same robust circuit exclusion. Section 2 does not establish such accuracy at cheap precision for arbitrary approximate strategies. No general exact-NS sampling-law checker in PH inferred; probability equality can involve exact counting.

## 5. DAG and acquisition decision

Proved under H*: PH=P, E=NE, EXP=NEXP, hard same-source f, explicit synthesis with paid caps.
Proved scoped unconditional: perfect authentic base NS => correct grid values; perfect base strategy need NOT agree with canonical off-grid proof.
Proved conditional: small ordinary perfect full-domain source sampler => circuit for same f => contradiction.
Open: H* => compact authenticated source sampler, or a decision-only sound nonempty native negative admission with actual subclock resources.
U2807: for one fixed-PH ordinary sound nonempty admission to complement of H_W, lex prefix selection with actual O((N+1)X^p)<W and fixed program description <s yields self-inclusion contradiction. X includes explicit prefix, unary caps and verifier input; no free oracle. The selection endpoint is proved conditional on these premises. The above circuit bound is exponential in m but only near-linear in N, hence compatible with a W=N^w budget. Exhaustive compact-sampler/no-compact-sampler split: first branch contradicts H*, second is consistent with the established hardness. No second contradiction. Decision-only certificate bypass still viable but unproved. Generic coalition compression, affine chart acquisition and canonical-agreement inference cannot be used without new source-specific proof.

Actual U2184 high can be written exists dummy forall x exists y: not B_m(x,y), with R_H literal source relation, correct semantics on original diagnostic and genuine-FALSE coverage at the expanded scale. Its straightforward evaluation pays the original source clock m^A; no proof of Af<beta with beta<1<A. Dummy first tape meets the width bound only. Compact witness/strategy/decision admission acquisition remains open; no new universal Sigma3 high asserted.

## 6. Resource and barrier audit

Physical native output N, original hard-language input m, W=N^w; actual KRR field/tape widths polynomial in m, G=2^O(m) for fixed w,p, explicit truth table N. Source generation exponent 1+wp for w>=1, exceeds w; cannot use it as subclock acquisition. The local row proof reads up to h coefficients plus q evaluations, field encoding and routing charged, polynomial in q,d,ell,log q; no full proof materialization hidden. Explicit perturbation evaluates X and L then P0; generation of all P_i by repeated finite sums can cost h^ell times source evaluation and is not claimed compact. Sampler circuit lower bound includes input, seed, output and routing overhead. Actual compact sampler construction, retained state, failed acquisitions, source checks, and final oracle-elimination verification remain unbounded. No resource vector for a nonexistent machine.

|Region/model|Applicable established constraint|This run|
|---|---|---|
|Williams, random access SAT|TS >= n^(phi-o(1)) in stated general time-space product model; stronger 2cos(pi/7) time exponent in subpolynomial space regime|No matched simultaneous solver bound.|
|FLMV/Lipton–Viglas|Alternation-trading time-space exclusions under their specified machine/space assumptions|No transfer from PCP sampler.|
|Information transfer/communication/cell probe|Row marginal inequality and circuit extraction, not a general physical cut theorem|No compulsory superpoly transfer.|
|CM/head moves|Project CM=sum live physical cells over time incl still-needed input; explicit T_odd Omega(N²) scoped|No transfer from explicit physical input to succinct source.|
|Entropy|Counting Hamming balls and program ranges|No time law.|
|Circuit size|Conditional same f >kappa*N/m gates|Sampler exclusion at poly(m) scale, no general SAT circuit lower bound.|
|Oracle-Levin|Under P=NP, Kt<=c(Kt^NP+1) for fixed explicitly charged simulation|No unbounded ratio derived.|
|Proof complexity/pebbling/branching programs|Path-multiplicity error bound is not an unrestricted proof-size/pebbling lower bound|No matched crossing.|

Oracle audit: BGS supplies oracles with P^A=NP^A (e.g. PSPACE-complete). The row and grid arguments depend only on supplied finite evaluated relations; they persist with relative source access when appropriately charged, and supply no contradiction in such a world. Aaronson–Wigderson Def. 2.3, Thms 5.1 and 5.3 exhibit the asymmetric algebraic-oracle inclusion NP^tildeA subset P^A for a suitable oracle, and NP^A not subset P^tildeA for another. Ordinary source syntax and polynomial identities alone do not supply an indispensable nonalgebrizing step. Ordinary-circuit hardness does not imply relative-circuit hardness without a transfer lemma. Neither barrier has been overcome. Natural-proofs audit: counting existence/lex choice uses explicit exponential-scale inputs and conditional solvers, no constructive large useful property against all general polynomial circuits is established. No cryptographic hardness, ETH/SETH, exact #SAT, or common compact strategies inferred from collapse.

Next target: source-authenticated decision-only admission not requiring a complete source sampler, or derive a charged grid-only accuracy theorem for the actual augmented/final verifier and a compact acquisition theorem. Explicitly test both branches against U2807 at identical N,W. Stop pursuing canonical off-grid agreement as a necessary consequence of base acceptance.

## 7. Finite validation and references

Executed exact finite checks: 2,903 polynomial coefficient-vector support checks, 61,952 grid product zero checks, 556 off-grid agreement checks, zero failed assertions (65,411 total). Small prime fields and toy clause systems verify identities, not the entire actual KRR augmented protocol; toy parameters do not satisfy all asymptotic KRR degree-test settings. Analytic proofs above, not finite evidence, carry the general statements.

References:
1. Kalai, Raz, Rothblum, How to Delegate Computations: The Power of No-Signaling Proofs, ECCC TR13-183 rev1, printed pp28–32,80–81, https://eccc.weizmann.ac.il/report/2013/183/revision/1/download/
2. Williams, Algorithms for Circuits and Circuits for Algorithms, Thm5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf
3. Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, Thm4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf
4. Fortnow, Lipton, van Melkebeek, Viglas, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf
5. Aaronson, Wigderson, Algebrization, Def.2.3 and Thms5.1,5.3, https://www.scottaaronson.com/papers/alg.pdf
6. Baker, Gill, Solovay, Relativizations of the P=?NP Question, https://doi.org/10.1137/0204037
7. C3 robust source sampler hardness https://github.com/j15marti/pvsnp/commit/c8ffeeb9 ; C5 U2955 https://github.com/j15marti/pvsnp/commit/52aec50e ; U2807 https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1 .
