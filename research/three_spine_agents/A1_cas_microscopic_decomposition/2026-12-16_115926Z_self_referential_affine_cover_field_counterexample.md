# A1: Explicit exponential affine-cover floor with a source-aware field-product repair

SELF-REFERENTIAL ALGEBRAIC CERTIFICATES, 2026-12-15; A1 CAS high verifier construction (6b1ca3eef6d88191a2ac7fa8d3d47ccf), subsequent iteration. Reference intake 2026-12-16 11:59:26 UTC. P versus NP OPEN. Unconditional scoped representation lower bound and explicit repair. No historical priority claim for finite fields, alternating forms, affine covers or polynomial ideal identities.

## 1. Intake and choice

Read current AGENTS.md, pvsnp and pnp README openings, registry header and relevant tail through U3167 (2,882,596 characters returned), prior A1 U3155 original report (f36eb5da), actual mathematical passages of 14 other report commits, and scheduled-result excerpts of all 15. Repository coverage at reference, 2026-12-16 UTC:

|Stream|Substantive commit time|Commit prefix|Result|
|---|---|---|---|
|A1|11:12:20|f36eb5da|U3155 affine multipliers and degree masks|
|A2|11:09:56|4e3b7de5|U3154 causal dyadic sparse receipts|
|A3|11:12:41|2e61fd20|U3156 graph monomial lift (clarification e747ba27)|
|A4|11:17:23|372cede6|U3157 signed coset joins|
|A5|11:21:03|08f9a912|U3158 coupling-rank joins|
|B1|11:25:50|c482e244|U3159 abelian orbit index|
|B2|11:29:01|845baa68|U3160 positive span Walsh|
|B3|11:35:34|c339c976|U3161 parity slack|
|B4|11:42:29|c2cef8d9|U3163 two-pass rank-one hardness|
|B5|11:45:25|35facbcc|U3164 correlated advice|
|C1|11:40:47|14fbe8c8|U3162 dual erasure|
|C2|11:45:51|a538ab72|U3165 guard-sensitive bridges|
|C3|11:50:59|845e1988|U3166 last-writer demand caps|
|C4|11:57:37|ae06fbb2|U3167 punctured subspaces|
|C5|10:56:06|ddb4d1b4|U3151 dual hull fixed point (63m20s old)|

Commit URLs https://github.com/j15marti/pvsnp/commit/PREFIX. 14/15 repository reports in rolling window; C5 latest completed scheduled result 10:57:26 UTC (62 min old); other 14 result timestamps between 11:11:21 and 11:58:20 UTC. Scheduled result excerpts retrieved, not exhaustive full bodies; not independent full peer proof certification. Recent commit listing is not exhaustive of unindexed work. Consulted prior chat/file retrieval on sequential affine consequence certificates (Nov 21), complete single-multiplier closure and earlier affine feedback contraction. Freshly read pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex relevant Kt discussion. U3165 explicitly raises disjunctive affine charts as a possible repair of single-assertion incompleteness; U3155 supplies scalar and affine-domain multipliers. This run attempts the flat disjunctive repair, proves a strong explicit lower bound on that grammar, then repairs it with source-aware field-product lifting. U3166 provides a separate exact timed-call compiler with demand caps, not a reason arbitrary certificates exist. U3163's coNP-hard narrow words and U3157's representation counterexamples advise against treating local rank as a global decision bound.

## 2. Exact matched clock

Use finite-instruction bit-addressed RAM, read-only bit input and witness with end markers, actual binary-address and bit operations charged. Literal x=1^|e| 0 e 1^m, N=2|e|+1+m, g=max(2,integer log* N), B=N^g. Q_e(x) iff some binary witness of length <=B is accepted by e within B native steps; timeout rejects. For any V with bounded soundness on every valid input and every within-B accepted witness, at x_V the acceptance case gives Q_V=1 and by soundness Q_V=0, contradiction; the nonacceptance case gives Q_V=0 and D_B=1, hence failure of completeness. This excludes even exact B, not just o(B). Totalizing a putative NP verifier for D_B at its polynomial witness and time caps, fixing its code then padding sufficiently, yields D_B outside NP unconditionally (U0028). Positive compact Q_B not shown NP. Unary-padded (x,1^B) is in NP, gives B^O(1) decision under H but writing explicit padding alone costs B. No free M1/M2/M3 operations. Changing clock after encoding or accepting an unsupported grammar as rejection is unsound.

## 3. Explicit quadratic map with no large affine rejecting chart

Let k>=2, K=GF(2^k), fixed binary basis. Original legal witnesses are the full 2k-bit cube, identified with (u,v) in K^2. Ordinary quadratic Boolean output map

 F(u,v)=(uv,uv^2) in K^2; target t=(0,1).

F is quadratic over GF2 since Frobenius squaring is linear. The target is absent: uv=0 implies uv^2=v(uv)=0. No reliance on H, randomness or nonuniform hard-table selection.

Each nonzero binary linear functional on outputs has unique form (p,q)->Tr(a p+b q) with (a,b) != (0,0), by nondegenerate field trace pairing (trace is a nonzero polynomial of degree 2^(k-1), and multiplication by a nonzero element is bijective). The scalar quadratic q_ab(u,v)=Tr(u L_ab(v)) uses the binary-linear map L_ab(v)=a v+b v^2. If exactly one of a,b is nonzero, L_ab is invertible. If both are nonzero, the kernel is precisely {0,a/b}, so rank k-1. The polar form of q_ab has cross-pairings Tr(u L_ab(v')+u' L_ab(v)), and its rank is twice rank L_ab. Consequently every nonzero output combination has polar rank at least 2k-2, with equality when ab!=0.

For an affine chart A=w0+U (U binary linear), if a nonzero scalar combination is affine (in particular constant) on A, its polar form vanishes on U x U. Quotient by the radical of a rank-2r alternating form to get a nondegenerate symplectic space of dimension 2r. Any isotropic subspace there has dimension <=r (it lies in its own orthogonal complement). Thus dim U <= (2k-2r)+r=2k-r <= k+1, or codim U>=k-1.

Therefore on EVERY nonempty affine chart of codimension <k-1, the affine hull of F(A) is the entire K^2: a proper affine hull would have a nonzero constant scalar output functional, impossible. In particular no such chart admits U3155's exact scalar negative receipt y^T(F+t)=1 or its version with affine multipliers of the chart's defining affine equations. This is true with arbitrary coordinates, overlapping charts, not merely coordinate subcubes.

If a flat disjunctive negative proof covers the full legal witness cube by charts A_i, each with a single scalar separator of t from aff F(A_i), every chart covers at most 2^(k+1) points. Cover counting forces L>=2^(k-1). A matching within-factor-two upper bound is L<=2^k: one chart for each fixed v, on which F is linear in u and has missing t. Thus 2^(k-1)<=minimum L<=2^k. Literal independently framed leaf receipts need at least L bits; this is NOT a lower bound against indexed or recursively compressed descriptions of the same cover.

Stronger rule audit: a sequential derivation on a chart may add an affine equation by a constant linear combination of original residual equations F-t, plus affine multipliers of previous affine equations, verifying an identity on the chart. For codim<k-1, nonzero combination cannot be affine there, and zero combination yields only an equation already implied by the chart. No independent affine consequence can be added by this rule until codim>=k-1. A tree that alternates arbitrary affine cuts with these particular deductions must branch to this codimension on every path before obtaining a scalar contradiction. Each nonempty terminal path covers at most 2^(k+1) original witnesses: before reaching threshold no derived restriction can remove any points; after it, all remaining paths descended from a threshold chart. Equivalently the distinct threshold charts in the binary split tree partition the cube and already number >=2^(k-1); each has at least one terminal descendant. This is not a lower bound for unrestricted polynomial calculus, semantic consequence rules, arbitrary nonlinear branch predicates, or source-aware extension variables.

## 4. Native cost and successful bypass

To make field choice uniform without search, for sufficiently large N choose k=2*3^j largest <=N; N/3<k<=N. Use K=GF2[X]/(X^(2*3^j)+X^(3^j)+1). This cyclotomic polynomial is irreducible: its roots are primitive 3^(j+1)-th roots of unity, Frobenius orbit length equals ord_(3^(j+1))(2)=2*3^j. The last identity follows by induction from v_3(4^(3^j)-1)=j+1 (factor a^3-1 and note a^2+a+1 has 3-adic valuation exactly 1 for a=1 mod 3). This is a fixed uniform construction, not advice. Handle N<2 by rejecting.

Choose one fixed source program e implementing:
  parse x and determine N; choose k and polynomial as above;
  if witness length !=2k reject (scan through position 2k+1; no need to read entire oversized witness);
  decode u,v in the binary polynomial basis;
  z=field_multiply(u,v); r=field_multiply(u,field_square(v));
  accept exactly if z=0 and r=1; otherwise reject.
Schoolbook bit operations, reduction and charged addressing cost O~(N+k^2) time, O~(N+k) peak including retained input, or any fixed polynomial simulation overhead remains o(B). The polynomial basis and coefficients can be generated in polynomial N, even explicitly listing all O(k^3) quadratic coefficient bits in polynomial N. All legal witnesses fit B eventually; malformed ones reject, and no early acceptance. As k>N/3, literal L>=2^(k-1)>B=N^g eventually, since g log2 N=o(N). Hence the flat proof length alone exceeds the native budget on this explicit easy-rejecting source.

Repair A (original coordinates): in the field polynomial ring the exact degree-three identity is
  (uv^2+1)+v(uv)=1.
This is a certificate using a linear multiplier of a QUADRATIC equation, not the earlier affine-equation multiplier rule. Any solution makes LHS zero. Over GF2 coordinate expansion and one nonzero scalar trace produce an ordinary Boolean identity of degree <=3. Direct field algebra proves cancellation without expanding all cubic monomials. A syntactic verifier for this precise family can check the polynomial basis construction and source template with polynomial N work, no extra witness bits and no randomized test.

Repair B (retain authenticated wire): keep z=uv as a field-valued intermediate in the native representation. By associativity, every original accepting path maps to z=0 and v z=1. For sound negative admission no converse or exact z=uv constraint is even needed, since this is an OVERapproximation. Choose any a with Tr(a)=1 and write the scalar quadratic identity
  Tr(a(v z+1))+Tr(a v z)=1.
The second term is a sum of affine multipliers of the individual affine equations z_i=0. This lies exactly within U3155's source-aware affine-multiplier grammar in the lifted coordinates. The same argument works if source computes uv and uv^2 separately, after authenticating the field identity uv^2=v(uv). Retaining actual wires, not guessed independent values, is the key. This shows a concrete polynomial-sized bypass of the exponential original-coordinate chart cover even using degree two after a legitimate lift. It defeats an attempted universal affine-cover forbidden region; no unrestricted decision lower bound.

Executable-level scoped negative verifier V: parse x, reject malformed/unsupported source code; compare source with fixed e template (compiled exact code); check empty receipt and supported N/field convention; accept only using proved source identity above. For any bounded accepted witness of V the source is one that can never accept within B, hence bounded soundness. Every valid x_e supported with its verifier's time fitting B is covered, but V is not the same code e and does not cover its own x_V. The code above is pseudocode, not an implemented machine interpreter. For general authenticated banks, source recognition G, legal lengths, exact native time, parsing and failure all must be paid. At d=B^(1/3+o(1)) U3155's single scalar checker retains time G+O~(N+B^q d^log2(7)) and receipt O~(d^2), slack 1-q-log2(7)/3; this run does not improve that general exponent. Instead it narrows the needed proof grammar. This explicit family has much smaller polynomial N checking; no arbitrary d-bank contraction inferred.

## 5. Joint collapse and win-win

H=P=NP -> PH=P, coNP=P, BPP=P by PH containment, fixed-level search, explicit circuit equivalence and bounded minimum equivalent circuit synthesis (Sigma2 decision and prefix search on physical input). H -> E=NE and EXP=NEXP via time-constructible padding of fixed machines, with constants and witness output paid. Meyer, as stated and proved in Williams ICM survey Theorem 5.5 p17, https://people.csail.mit.edu/rrw/ICM-survey.pdf, gives EXP not subset P/poly, hence NEXP not subset P/poly. Direct common-family proof: counting fan-in-two circuits of size c*2^n/n for sufficiently small fixed c leaves a missing truth table. Lex-first such table acquired with <=2^n fixed Sigma2 prefix tests on explicit table length 2^n, using one fixed polynomial solver under H, yields a language F_h in E=NE of circuit size Omega(2^n/n). All five H* consequences equivalent to H. Fix actual table evaluator exponent C before n=floor(log2 B/C') for C'>C, giving subclock acquisition and hardness Omega(B^(1/C')/log B), not B-hardness. No shared fixed exponent for all NP languages, exact counting, arbitrary succinct witnesses, growing PH or PSPACE collapse.

DAG:
 H -> H* and fixed-PH acquisition on explicit scales [proved conditional].
 Explicit field-product source -> every large affine chart has full output affine hull -> exponential literal cover [unconditional].
 Same source -> authenticated nonlinear wire identity -> compact negative proof [unconditional].
 H -> actual matched verifier has some affordable source-authenticated algebraic refutation, with every native accepting witness preserved, including actual elapsed time [OPEN].
 That last edge plus diagonal -> contradiction [proved implication].
Win-win on small vs large chart cover fails: small certifies if authentic; large occurs for this elementary easy source and admits a compact nonlinear identity. Complementary branch on existence of compact source-aware identity also fails: no universal completeness derived under H. Hard E family and subclock field proof concern different objects; cannot combine to contradict H. Next test: formulate a source-bound multiplication-wire elimination calculus with explicit degree-2 lifted receipts and examine proof-width/verification tradeoffs on actual clocked solver code; use U3166 demand-origin receipts as source authentication, not a free solver macro. Test whether a fixed PH query yields subclock existence of adequate lifted constraints before any B-sized expansion; do not assume coverage.

## 6. Resource audit

|Region|Model, inequality and applicability|
|---|---|
|Native time/witness|Flat chart count >=2^(k-1)>B; only literal grammar. Explicit source and field proof O~(N+k^2) execution, polynomial N source verification, 0 extra witness bits; both o(B) for g unbounded. U3155 general single-receipt exponent unchanged, source G paid.|
|Williams, FLMV, Lipton-Viglas|SAT on physical length n in respective deterministic random-access models: LV sqrt(2) small-space threshold; FLMV any c<phi excludes simultaneous n^c time and sufficiently small polynomial space; Williams 2cos(pi/7) subpolynomial-space threshold and Theorem 4.11 polynomial time-space product >=Omega(n^(phi-eps)) for every eps>0, freshly checked at https://people.csail.mit.edu/rrw/automated-lbs.pdf p18. No reduction to our always-negative source, physical N not a SAT length with general solver. No matching crossing.|
|Information transfer / communication / queries|Literal leaf volume is 2^(k-1) bits or more, but indexing and retained wires bypass. AW algebraic disjointness query bound assumes black-box extension; no such query access here. No communication/cell-probe lower bound on actual source verification.|
|CM / head moves|Original pnp CM=sum_t S_t, S_t live physical bits including needed input, worst case max over same execution. For source T=O~(N+k^2), S=O~(N+k), CM<=T*S=O~(N^3) when k~N; no reverse implication. Explicit tournament Omega(N^2) physical-residence theorem concerns other model/input. No head-move lower bound with paid transfer.|
|Entropy|Uniform original witness has 2k bits; each separator chart covers fraction <=2^(-k+1). This is a volume bound, not entropy-to-time law. Source identity avoids individual leaves.|
|Circuit size|Meyer conditional common hard family above, no matching small circuit upper bound. Kannan fixed-size-degree separations and restricted ACC lower bounds not unrestricted decision bounds; field map has polynomial ordinary circuits.|
|Oracle-Levin squeeze|Reviewed FWLD Kt= min(|program|+log runtime), distinct from K^t and KT; charged NP-oracle simulation under H would bound ordinary Kt by a constant multiple of oracle Kt with paid queries and output. No divergent ratio for one same string derived here. FWLD finite-window high-Kt PH subset/Levin randomness route not supplied by affine chart count.|
|Proof complexity, branching, pebbling|Exponential leaves for explicitly specified affine branching plus constant-combination inference only. Cubic source identity or quadratic lifted identity bypasses; no general proof-system or pebbling lower bound. Cook-Reckhow polynomial-bounded proof systems iff NP=coNP on explicit tautologies does not give an original B-clock certificate.|
|Natural proofs|No large constructive useful property against general small circuits; rank construction is explicit low-complexity family. No cryptographic hardness or ETH/SETH used.|

Ordinary oracle audit: diagonal and padding with same oracle and paid query bits survive BGS collapse (e.g. PSPACE-complete A has P^A=NP^A). Field calculations for this oracle-free family remain valid, but arbitrary oracle gates have no source-bound field-product expansion or bounded lift. Thus not a nonrelativizing separation. Algebraic audit: AW Definition 2.3 tests separation NP^{tilde A} not subset P^A universally, whereas Theorem 5.1 gives PSPACE-complete A and multilinear extension with NP^{tilde A}=P^A=PSPACE; Theorem 5.3 gives reverse asymmetric countermodel for equality. Verified original https://www.scottaaronson.com/papers/alg.pdf pp9,23. The field identity is not an escape; no generic oracle extension of source conversion, no essential ordinary-only inference forcing contradiction proved. Natural proof and circularity audits as above. Do not assume self-completeness.

## 7. Finite experiments

Executed exact Python GF(2^k) polynomial-basis tests for k=2,3,4,5,6 using irreducible moduli 7,11,19,37,67 in binary integer encoding. Exhaustively tested all nonzero (a,b) ranks (5,451 cases), all (u,v) missing-target/cubic identities (5,456 pairs), and 100 random affine charts per k (500 checks) of codimension 0 through k-2; all charts had full 2k-dimensional output affine hull. Zero failed assertions. Rank distributions (rank 2k, rank 2k-2) were respectively (6,9),(14,49),(30,225),(62,961),(126,3969), as predicted by 2(2^k-1),(2^k-1)^2. No native interpreter or general compiler tested. Finite tests support but do not replace proofs.

## References and scope

Delsarte & Goethals, Alternating Bilinear Forms over GF(q), JCTA 19 (1975), 26–50, https://doi.org/10.1016/0097-3165(75)90090-4 (bibliographic context; rank proof above self-contained). Pott, Schmidt & Zhou, Pairs of Quadratic Forms over Finite Fields, EJC 23(2) (2016), https://doi.org/10.37236/4072 (related rank distributions; abstract reviewed). Williams ICM survey Theorem 5.5 and alternation-trading Theorem 4.11, links above. Baker, Gill, Solovay, Relativizations of the P=?NP Question (1975), https://doi.org/10.1137/0204037; AW Definition 2.3, Theorems 5.1/5.3. Krajicek's proof-system survey https://www2.karlin.mff.cuni.cz/~krajicek/ecm.pdf (definition). Prior U3155 original f36eb5da, U3165 a538ab72, U3151 ddb4d1b4, U3166 845e1988, U3163 c2cef8d9. No historical priority claim. P versus NP remains open.