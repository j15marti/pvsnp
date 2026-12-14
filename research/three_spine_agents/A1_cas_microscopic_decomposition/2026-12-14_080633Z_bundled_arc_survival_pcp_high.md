# CAS-A1: Bounded-round bundled arc-survival for literal PCP high
UTC iteration identifier 2026-12-14 08:06:33. P versus NP OPEN. Unconditional finite approximation theorem and conditional acquisition implication. No literature-priority claim.

## 1. Intake and scope
Read AGENTS.md, current registry introduction/corrections and relevant tail through U2439, coordination directive, original U2184/U2260/U2268/U2271, U2275/U2276 registry diagnostics, original U2412/U2419/U2439, U2428 registry statement and historical pnp U1063 charged-channel recurrence. Shared PIAC note read in full. Review targeted; not archive-wide recertification. U2428 positive closure assumes a compatible reference assignment, Boolean polarity/pins and a meet-closed residual, with an ambiguity loss otherwise. U2439 uses bounded paths for 2-CNF. Here use bounded synchronous generalized arc pruning on common finite-domain bundles. No globally compatible reference assignment is necessary: a surviving local domain mass suffices, and one round of minima yields the static proof. This is not a construction of the missing compact bundle layout.
Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2419 https://github.com/j15marti/pvsnp/blob/0f936cc0aea38ea9dfcea63c29d804c4b9ae3ec8/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_063925Z_pcp_occurrence_majority_repair.md
- U2428 https://github.com/j15marti/pvsnp/blob/ef3cca7f2a25f3423646c0dbd58373d14f8fb9e5/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_070901Z_pcp_bounded_round_positive_closure.md
- U2439 https://github.com/j15marti/pvsnp/blob/34b2c108dbb69679df23df36819a889a40bbc417/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_075602Z_bounded_directed_implication_pcp.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged explicit queries only).
Primary literature: Jeavons and Cooper, Tractable Constraints on Ordered Domains, AI 79(2):327–339 (1995), Oxford record https://ora.ox.ac.uk/objects/uuid%3A2afa1264-e1fe-42d3-a113-aeb147f7a02f (bibliographic record; full text not inspected); Feder and Vardi, The Computational Structure of Monotone Monadic SNP and Constraint Satisfaction, https://doi.org/10.1137/S0097539794266766 (publisher abstract checked); Ben-Sasson et al., Short PCPs Verifiable in Polylogarithmic Time, https://people.seas.harvard.edu/~salil/research/polylogPCP.pdf, Theorems 2.5/2.6 text and PDF page 5 image checked. Classical generalized arc consistency and coordinatewise minimum closure credited. The finite quantitative claim below is self-contained.

## 2. Bounded-round survival theorem (unconditional finite statement)
Let X be a finite set of bundle IDs, each with the same ordered finite alphabet [b]={0,...,b-1}, b>=2. Each selected seed s has one scope S_s of at most h distinct IDs and a relation R_s subset [b]^(S_s) closed under coordinatewise minimum. Declined seeds contribute zero. Empty scopes may be allowed, but select them only if their relation contains the empty tuple. Seeds have arbitrary fixed probability weights summing to one over all seeds. No global satisfiability assumption.

Initialize D_0(x)=[b]. In synchronous round t+1 intersect D_t(x) with the projection onto x of R_s intersect product_{y in S_s} D_t(y) for EVERY selected s with x in S_s. All projections are computed from the SAME previous round. Domains only shrink; empty domains remain empty. Let lambda_R be the probability mass of selected seeds with every scope domain nonempty at round R. For t=0,...,R-1 define the total static label A_t(x)=min D_t(x) if nonempty, otherwise 0.

For every surviving seed, if all its coordinate minima are unchanged from round t to t+1, its A_t tuple belongs to R_s. Indeed each unchanged minimum is in the next domain, so there is a supporting tuple in the current restricted relation attaining that minimum. The coordinatewise minimum of these at most h supporting tuples belongs to R_s by closure. It equals exactly A_t on the scope, because every support lies within the current domains. No agreement between the support witnesses is assumed.

Every surviving variable's minimum increases at most b-1 times in R rounds. Thus each surviving seed fails at most |S_s|(b-1) of those R static assignments. Averaging with the actual seed weights yields ONE common round t with
  Pr_s[selected and A_t|S_s in R_s] >= lambda_R - ((b-1)/R) E_s[1_surviving |S_s|]
  >= lambda_R*(1-h*(b-1)/R).
In particular choose R=12h(b-1) for h>=1. lambda_R>=3/4 suffices for score >=11/16 > 2/3 (even the weaker additive bound suffices). If the full selected system has a global satisfying assignment, each of its values survives every round, so lambda_R equals selected mass. However full global consistency is not necessary. No actual traversal over all variables/constraints is needed in the decoder described below. This is not an unrestricted SAT algorithm.

## 3. Actual-source binding and bounded deletion receipts
Keep literal U2412 V on binary m, unchanged U2184 Q1, M=m^(A+o(1)), with perfect completeness if obtained from the actual marked-collapse exponential-time language and soundness <=1/3 on genuine TRUE sources against every static proof. Fix constants b,h,R before any fractional scale. One common physical K contains ordinary serialized circuit descriptions for: (i) total address mapping j -> (bundle ID x, slot l), (ii) a total Boolean decoding rule bit(x,l,a) for each alphabet value a, (iii) a seed-template generator on m,s returning decline or at most h distinct actual bundle IDs with a full constant-size relation table. All address/ID/seed widths and ordinary verifier time are polylog M. Use fixed formats and total bounded circuit evaluation, rejecting malformed template output. Aliases are permitted, because each total bundle assignment still defines ONE static proof P(j)=bit(x,l,A(x)) for the actual mapping. No oracle is used by these circuits.

Filter templates deterministically for min closure, scope legality, and nonempty nullary relation. Authenticate source sufficiency by a fixed coNP predicate on the COMPLETE explicit (m,K,s): there is no counterexample consisting of a label for each template bundle and each actually reached bundle of a rejecting adaptive V replay, consistent on identical bundle IDs, satisfying the template and producing rejection under actual decoded bits. A counterexample is an ordinary polynomial-size witness: replay V, compute every actual mapping and decoded answer, enforce identical labels for repeated IDs, and test the table. It extends arbitrarily to a total bundle labeling. Conversely any total assignment violating sufficiency provides this witness. Thus every retained template implies actual V acceptance for any static label assignment satisfying it, including when K is malicious. Filter decisions need not be enumerated over seeds.

Define the fixed PH language DEL(m,K,t,x,a) for a in [b], 0<=t<=R, meaning a not in D_t(x) for the FULL filtered system. Its existential certificate is a bounded derivation tree. A node (t,x,a) with t>0 either cites a prior deletion (t-1,x,a), or an actual retained seed s containing x and, for each allowed tuple in R_s whose x coordinate is a, names a coordinate y whose proposed value is deleted at round t-1, and supplies the corresponding child receipt. No tuple can be omitted. If no such tuples exist, the list is empty. No deletion is allowed at t=0. Exact induction gives both directions. A tree has at most (b^h+2)^(R+1) nodes, a parameter-only constant. All referenced seed indices, bundle IDs, tuple lists and tree syntax are physical polylog M bits per node; the common K is provided in full. Validate each cited seed by coNP sufficiency, using one universally challenged node and possible counterexample. All other tests are deterministic polynomial time on the full encoding. Thus DEL is one fixed Sigma2P language, not a PH predicate on a short pointer to the global CSP. No global consistency iteration, exact counting or whole proof table supplied.

For a fixed t and x, evaluate DEL for all b alphabet values. Return the least nondeleted value, or 0 if all deleted. This makes a deterministic total static label decoder even if the full system is inconsistent. Hardwire ONE common t chosen by the finite averaging theorem. B(j,w) ignores w and returns the actual decoded proof bit for the computed label. K and m are hardwired into B; their bits and all circuit gates, ports and routing are paid. No claim of an efficient uniform search for K or t.

## 4. Marked contradiction attempt and literal H/L transfer
ASSUME P=NP. Fix actual polynomial-time explicit QBF2 and Circuit-SAT solvers. As in U2412, the actual fixed descriptor language m -> [Q1(m) FALSE] is in E by full source materialization and explicit QBF2 evaluation; BGH+05 Thm 2.5 with empty implicit input supplies a fixed efficient perfect-completeness PCP V. Freeze V, template formats and b,h,R. Then fix an actual ordinary DEL decider and encoded circuitization bound a>=1 including parsing, gates and wire indices, BEFORE selecting fractional d and rho. Suppose |K|<=M^(d+o(1)). The circuit B above has full physical encoding <=M^(a*d+o(1)) (polylog for polylog K), absorbing finite b and tree constants. If lambda_R>=3/4 it has actual static acceptance >=2/3, so the exact U2412 amplified shift generators exist. Choose rho with a*d<rho and A*rho<delta<beta<1<A.

The high H is unchanged U2412, not a new game for each K. R_H(m,v,u,z):
1. Validate actual B, common shift generators, fixed encodings, widths, clocks and source.
2. u supplies amplified coin seed and hypothetical transcripts for all shifts, plus witnesses for claimed ones. Replay actual adaptive V with each supplied transcript and compute reached addresses.
3. Accept immediately if any replay accepts or any claimed-one receipt fails.
4. Otherwise z selects an actually reached claimed-zero occurrence and provides a genuine B witness. Accept iff B at this address/witness returns one.
All mandatory validation failures reject; legal padding as in U2412. Exact first-difference proof gives family soundness for all B including malicious nondeterministic circuits. On the constructed deterministic B and true shift cover every u accepts. Complete branch, entire first tape, universal tape exponents f=kappa=alpha=rho with strict slack (polylog factors for amplification/replay); actual physical root B and shifts both paid.

Literal U2419 low compiler freezes same v,u, repeats all mandatory/immediate checks, otherwise evaluates actual B at the legal all-zero witness for each reached claimed zero; accepts iff one succeeds. Sound for every B because it provides a genuine allowed high response; complete on the deterministic roots just constructed. Common c empty, q=rho; e=max(delta,A*rho). No SAT exponent is hidden in low. U2260 on actual fixed (L,complement H) progression forces D'=0 and genuine FALSE. A compact K satisfying lambda_R>=3/4 on such a sufficiently large source would force high and low admission, contradicting D'=0. Thus on that progression no eligible K can have that survival mass, under the stated evaluator premises and strict caps. This is an exclusion of the acquisition contract, not a contradiction from collapse alone.

P=NP acquires the fixed explicit DEL evaluator and actual source V, not a compact common bundle layout/template generator giving lambda_R>=3/4 on the final sources. Generic PCP constraints do not have to admit min-closed sufficient subrelations with adequate coverage. END MARKED CONTRADICTION.

## 5. Countercontrols and strict scope
(a) A 3-bit exactly-one relation has no signed Boolean meet closure under any common polarity (all eight flips checked; analytically, its three distinct codewords differ pairwise in two coordinates, and meet closure on three incomparable/pairwise Hamming-distance-two points would require a least point below the other two, which after translation forces the other two to have disjoint two-bit supports in only three positions). A single ternary bundle with one-hot decoding makes the unary full-alphabet relation min-closed without pins. Disjoint one-hot bundles with equality of ternary labels likewise fit, so this interface differs from raw Boolean min closure. The common bundle map must be physically supplied; arbitrary overlapping one-hot triples cannot simply be declared disjoint.
(b) Three-color disequality remains non-min-closed under ANY two independently chosen total orders on three colors: pick a color not maximal in either order, choose a greater color in each respective coordinate, and take the coordinatewise min of (a,b) and (c,a), yielding forbidden (a,a). Full domains are arc-consistent on a single disequality edge, even with a satisfying assignment. Thus survival alone cannot guarantee min rounding for arbitrary relations. A separate source-gap-preserving verifier variant can append a dummy disjoint three-color inequality check (one-hot labels), with perfect completeness preserved and soundness no larger. This is a countercontrol to automatic use of the whole local relation, NOT an impossibility theorem for the literal V or sufficient subrelations.
(c) Inconsistent equality chain with endpoint pins 0 and 1, length 2R+5 variables, all constraints have nonempty scope domains at round R, yet no globally satisfying assignment exists. The rounded assignments violate just one of 2R+6 constraints. This demonstrates why the survival theorem permits inconsistent full systems and why no exact global SAT conclusion follows.

## 6. Executed finite tests
Python exhaustive tests: enumerate all 512 ternary binary relations; 230 min-closed. Test every ordered pair (52,900) on scopes (x,y),(y,z) for R=12; 2,055 globally inconsistent. For all 1,220,280 surviving seed-round cases, check that unchanged minima imply the actual relation and failures are bounded by the minimum increments. Assert max score >= lambda_R*(1-4/R) for each pair. Zero discrepancies. Also test eight signed one-hot orientations and conflicting chain (29 variables, 30 constraints, all 13 tested rounds score 29/30). These are finite arithmetic and semantic tests, not evidence of asymptotic compact K acquisition.
Reproduction core:
```python
from itertools import product
Q=range(3); pairs=list(product(Q,repeat=2))
rels=[]
for mask in range(512):
    r={p for i,p in enumerate(pairs) if mask>>i&1}
    if all(tuple(map(min,a,b)) in r for a in r for b in r):
        rels.append(r)
for r1,r2 in product(rels,repeat=2):
    cs=[((0,1),r1),((1,2),r2)]
    D=12; ds=[set(Q) for _ in range(3)]; hist=[]
    for t in range(D+1):
        hist.append([set(d) for d in ds]); nd=[set(d) for d in ds]
        for sc,r in cs:
            valid=[a for a in r if all(a[j] in ds[i] for j,i in enumerate(sc))]
            for j,i in enumerate(sc): nd[i]&={a[j] for a in valid}
        ds=nd
    mins=[[min(d) if d else 0 for d in x] for x in hist]
    good=[(sc,r) for sc,r in cs if all(hist[-1][i] for i in sc)]
    for sc,r in good:
        failures=0
        for t in range(D):
            if tuple(mins[t][i] for i in sc) not in r:
                failures+=1
                assert any(mins[t][i]!=mins[t+1][i] for i in sc)
        assert failures<=sum(mins[-1][i]-mins[0][i] for i in sc)
    scores=[sum(tuple(mins[t][i] for i in sc) in r for sc,r in cs)/len(cs) for t in range(D)]
    assert max(scores)+1e-12>=len(good)/2*(1-4/D)
```

## 7. PIAC and barriers
The shared PIAC nonuniform sampled-game theorem does not supply K. For the SEPARATE canonical bit source, under collapse the actual source is in E on (1^k,binary n,x) using the explicit table algorithm; a separately fixed efficient PCP is available. If a common b,h format and actual fixed DEL circuitization exponent a0 admit K of size n^(d(k)+o(1)) for every YES input with lambda_R>=3/4, then deterministic B has size n^(a0*d(k)+o(1)). One ordinary public-coin round commits B then verifies actual PCP with paid circuit evaluation. With fixed syntax and direct circuitization of the local computation including B, full leaf and prechallenge widths have exponent a0*d(k) with arbitrarily small slack (or use a larger fixed exponent for all evaluation overhead). PIAC sampling then gives E(k)<=2*a0*d(k) with that overhead included in a0. A strict 2*a_SAT*a0*d(k)<k would suffice. This is a separate conditional transfer, not an attained PIAC protocol or a transfer of nonuniform sample advice into a uniform verifier. No such K acquired.
Classical local consistency, min closure, bounded receipts and explicit PH evaluation do not establish a nonrelativizing/algebrizing hinge. The source PCP is a theorem for ordinary machines; no free arbitrary oracle PCP simulation asserted. No deterministic FLMV/Williams claim.

## 8. Remaining edge
Prove compact common source-authenticated bundle/seed-template descriptions with lambda_R>=3/4 on all required genuine FALSE U2184 sources (or sufficiently large actual final-pair progression) and a*d<delta/A for the already fixed ordinary evaluator. A promising narrowly stated next target is a bounded-size alphabet/coordinate layout for actual efficient PCP algebraic tests with a min-closed sufficient subrelation, not the raw whole relation. The present run establishes a quantitative finite-domain survival compiler, not that these algebraic constraints acquire its premise. High acquisition remains open and P versus NP remains OPEN.
