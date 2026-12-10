# RRCOV-1: Rank-calibrated relational coverage, including certificates that never disclose individual values

December 10, 2026, 21:45 UTC. **Status:** unconditional finite counting/linear-algebra theorem, explicit canonical hard-table construction in fixed PH on the expanded scale, conditional circuit and relational-coverage obstructions under P=NP and NP=coNP. Two new sufficient but unproved separation contracts. P versus NP remains open. AI-assisted derivation, not an independent referee report or priority claim.

## 1. Intake and target

Retrieved the latest [README](../../../README.md) (observed blob c325dd6fb86699a06ab3e7ac1dacaf35737d9a72), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842; identical blob in the actual [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), and [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex). Retrieved [EPD-1](../12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), [RMA-1](../12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md), [PMR-1](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [GDR-1](../07_fixed_clock/2026-12-10_2112Z_GUARDED_DUAL_REFLECTION_LADDER.md), [RIDC-3](../08_robust_algebraic/2026-12-10_2022Z_RIDC_ALL_ORDER_TENSOR_OBSTRUCTION.md), [TDQ-1](../09_dependency_fast_forward/2026-12-10_2034Z_TIME_VARYING_DUAL_SEMANTIC_QUOTIENT.md), [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), and the previous track's [DLU-1](2026-12-10_1945Z_DENSE_LENGTH_UNIVERSALITY_SEMANTIC_INDEX.md) and [BIA/QPC-1](2026-12-10_2040Z_BINARY_LENGTH_BIIMMUNITY_AND_CALIBRATED_COVERAGE.md).

The first two track iterations established the shared binary-length circuit obstruction and sparse admission/pointwise calibrated prediction. This round targets the possibility of avoiding all value recovery by certifying only relations among outcomes. PMR and TDQ motivate relational representations but do not force cross-source independent constraints; RMA's statistical gap is not an automatic basis-accuracy guarantee; EPD and GDR preserve the missing exact coverage obligation.

Cross-read actual [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex), and [Williams resource transfer](../../../latex/williams_resource_transfer_2026-12-09.tex). AXIOM-LOCAL was recovered through IHD's source-bound verification discussion; keyword search returned no independent universal AXIOM contraction theorem. UWI's short-program portfolio only verifies actual witnesses; DOUBLE-WRAPPER has a documented nonaffine near-parent obstruction; RCA charges actual width and fixed depth. None supplies independent semantic-relation coverage. Scope: relevant sections of long manuscripts were inspected, not an independent line-by-line certification of all prior work.

## 2. A compact relation model

Let n>=1, L=2^n, and T in F_2^L be a truth table. Plant T_0,...,T_(n-1)=0. A query is a canonical sorted list of distinct table coordinates of length 1 through n, using fixed padding and a length field; its encoding has O(n^2) bits. Identify the query with its indicator row v in F_2^L. Its desired answer is <v,T> over F_2. More generally any publicly specified affine equation can be put into this format by moving its known offset to the right side, provided its support is at most n. Duplicate coordinates cancel before charging independent rows; the zero row supplies no information.

For a fixed integer k>=0, encode a pair of quantified Boolean circuits P0,P1 with the query as free input and at most k alternating blocks each. The output is b if exactly Pb is true, abstention otherwise, including conflicts. Invalid queries are ignored. k=0 means ordinary deterministic circuits. For k=1 we may restrict both circuits to existential-only quantified circuits. A valid code has total encoded length ell between 1 and L, with gate wiring, free-input metadata, quantified variables, and advice all counted. At most 2^ell strings have length ell. The encoding is a fixed conventional gate-list encoding with explicit polynomial-size evaluation for ordinary circuits and ordinary PH evaluation for fixed k. No circuit can consult the unknown T for free. The code may be selected nonuniformly with complete hindsight of T.

Let A(P) be the set of answered rows. Project each row away from the n planted coordinates, obtaining pi(v). Denote by r(P) the F_2 rank of all projected answered rows. Choose a canonical ordered basis by traversing valid query encodings in lexicographic order, accepting the first projected row independent of the rows previously accepted. The basis and its predicted bits depend only on P, not on T. Let e(P,T) be the number of wrong predicted parity values on that basis. Define

    p(r,e) = 2^(-r) sum_(j=0)^e binom(r,j),
    t(ell) = ell + 2 ceil(log2(ell+1)) + 4.

Use p(0,0)=1. This is a one-sided calibration of the error count on a specific independent basis, NOT the error rate on all covered queries.

## 3. Unconditional rank calibration

**Theorem RRCOV-1A.** For every n and fixed k there exists a table T extending the planted zeros for which every valid predictor code P of length ell<=L satisfies

    p(r(P),e(P,T)) >= 2^(-t(ell)).

Proof. Select the L-n unplanted bits uniformly and independently. For a fixed P its r independent projected rows define a surjective linear map F_2^(L-n) -> F_2^r. Their true labels are jointly uniform independent bits, irrespective of the predictions. Thus e has the exact Bin(r,1/2) law. For any u in [0,1], the probability that its binomial lower-tail p-value is strictly less than u is at most u: the allowed error counts form an initial segment whose mass is less than u, or the segment is empty. Union bound over codes:

    Pr[any violation] <= sum_(ell=1)^L 2^ell 2^(-t(ell))
                       <= (1/16) sum_(ell>=1) (ell+1)^(-2) < 1.

Consequently a table simultaneously satisfies every bound. No independence across predictors is needed. This is the previous pointwise calibration with independent linear constraints replacing individual table coordinates. QED.

**Corollary 1 (exact semantic relation bound).** On this table any globally sound predictor obeys

    r(P) <= t(ell).

Proof: soundness makes e=0, so p(r,0)=2^(-r). QED. This holds even if the code certifies no individual bit, only equalities, differences, or higher parities.

**Corollary 2 (robust independent-basis bound).** If e/r<=eta<1/2 and r>0,

    r(P) [1-H_2(eta)] <= t(ell).

Proof: the standard binomial entropy upper bound gives p(r,e)<=2^(-r[1-H_2(eta)]); combine both inequalities. The canonical basis must be fixed independently of T, not chosen after seeing which answers happen to be correct. QED.

**Corollary 3 (sparse support and coverage).** Suppose every answered normalized row has weight at most w<=n. Then the union S of the original table coordinates occurring in any answered row satisfies

    |S| <= n + w*r(P) <= n + w*t(ell)   (sound case).

Every projected row is a linear combination of basis rows, so its support is inside their union of at most w*r positions; reinsert the n possible planted positions. This is a coordinate-participation bound, not a count of repeated queries or a claim that the participating values were individually disclosed.

Furthermore the number C_w of distinct answered normalized rows of weight at most w satisfies

    C_w <= sum_(j=0)^w binom(r(P)+n,j).

To prove this, let U be the span of the full answered rows. The rank-nullity formula gives dim U<=r+n. A coordinate information set of size dim U exists by row reduction; projection onto those coordinates is injective on U and cannot increase Hamming weight. Count possible projected vectors of weight <=w. Thus C_w is polynomial in ell+n for each fixed w; for growing w it can be much larger and the rank/support formulation is the correct invariant.

For pair-only predictions the full rows are edge incidences of a graph G. In each connected component of size s, a spanning tree gives s-1 independent incidences; every additional edge is their path sum. Therefore full rank equals |V|-components, where V consists of nonisolated vertices. Since each such component has size at least two, |V|<=2 full rank. Our projected bound also gives |V|<=n+2r, which accounts for planted anchors. Disjoint pairs can convey no individual value when no anchor is known, so this obstruction applies strictly beyond the form of pointwise admission. The exact soundness implication does not require recovering a value from the relation.

## 4. Canonical construction and fixed-level accounting

Let H_k^rank be the language whose length-n truth table is the lexicographically first T satisfying Theorem 1A and the planted zeros, for the fixed code class k. This definition is independent of any collapse solver. It is recursive by finite exhaustive search. Do not identify this new table with QPC-1's previously chosen table; it has a different defining predicate.

On the expanded input scale include 1^L, a candidate T or prefix, and bounded-size circuit code explicitly. To compute the canonical basis without enumerating all n-coordinate lists (which could cost L^n), retain at most L explicit L-bit vectors. Given a basis and a prefix of a query encoding, the question whether a valid defined query extending that prefix has a projected row outside the current span is in Sigma_(k+1)^P for k>=0. Guess the O(n^2)-bit query, test rank by ordinary polynomial-time elimination on the explicit matrix, and decide the two k-block predicates using at most a fixed-level PH oracle. For k=0 this is simply NP. Invalid or duplicate indices, padding and canonical order are tested. Greedy lexicographic prefix search plus the existential extension test finds the next independent row, or proves none exists, in polynomially many oracle calls. Repeating at most L times yields exactly the canonical lex greedy basis: a formerly dependent earlier query remains dependent when the span grows. Evaluate its predictions and count errors against the explicit T in polynomial expanded time. Compare

    2^t(ell) * sum_(j=0)^e binom(r,j) >= 2^r

with exact integers of O(L+log L) bits. Thus testing calibration for one code lies in P^(Sigma_(k+1)^P). A bad-code predicate is in Sigma_(k+2)^P. The existence of a satisfying extension of a table prefix lies in Sigma_(k+3)^P. All indices here are fixed, not growing with n; for k=1 the same conservative bound holds for the existential-pair restriction.

A bit of the lex-first table can be obtained via at most L greedy prefix-extension calls on instances of size poly(L); generation, output and rank computation are charged. Consequently H_k^rank is in E with a fixed Sigma_(k+3)^P oracle, unconditionally as an oracle-class statement, and under P=NP it is in ordinary E. In particular:

    P=NP => H_0^rank in E.

Under the weaker assumption NP=coNP the entire fixed PH collapses to NP=coNP. Instead of assuming a deterministic polynomial-time selector, consider the predicate on (1^L,T) that T satisfies the calibration and no lexicographically smaller T' does. This is in a fixed PH level (one may explicitly quantify T' and the bad-code witnesses); hence under NP=coNP it is in NP. On n-bit input x, an ordinary nondeterministic exponential-time machine guesses T of length L and a certificate for this predicate, verifies it, and reads T_x. Because the valid lex-first table is unique, the same procedure with the opposite final bit recognizes the complement. It follows that

    NP=coNP => H_k^rank in NE intersect coNE,

where NE=NTIME(2^{O(n)}). This does NOT put the language in E under NP=coNP alone. Resource accounting uses unary L and an ordinary fixed-tape bit model; even polynomial overhead in L is still single exponential in n. All workspace, rank computation, certificate generation where deterministic, and oracle elimination are charged. No independent space, CM or cut bound is inferred.

**Near-maximal Boolean circuit complexity.** H_0^rank's table at every sufficiently large n has ordinary circuit size Omega(2^n/n), unconditionally as a property of the canonical table. Otherwise encode a total pointwise predictor with query length O(n^2), invoking the alleged circuit on each singleton, answering both polarities via complementary circuits, abstaining on longer lists. Its rank is L-n, and its complete encoded length is O((s+n^2)log(s+n^2+2)). If ell>L this already forces s=Omega(L/n); if ell<=L the rank inequality forces ell=Omega(L), again giving the lower bound. The corresponding ordinary E membership is conditional on P=NP. This is a counting/selection argument in the Kannan tradition, not a new unconditional E lower bound.

## 5. Two sufficient separation contracts with no value disclosure

**RLC-P (rank-large compact PH certification).** For H_0^rank, construct one fixed sound partial relation predictor with fixed PH predicates for both parities, polynomial-in-n free query and witness/challenge/branch resources, whose projected rank exceeds n^j for every fixed j along an increasing sequence (equivalently log(max(2,r))/log n -> infinity along that sequence). Its soundness is against the canonical table, not merely an internally consistent choice of table. Then P!=NP.

Proof: under P=NP the two fixed PH predicates have ordinary uniform polynomial-time deciders on the encoded tuple query. Circuitize for length n with Pippenger-Fischer or ordinary polynomial simulation, with any explicitly supplied polynomial advice hardwired and counted. Their joint ordinary gate-list length is n^{O(1)}, fitting ell<=L eventually. RRCOV-1A implies r<=t(ell)=n^{O(1)} at every sufficiently large n, contradicting the sequence. QED.

The same conclusion follows from a sound fixed PH pair-only predictor involving superpolynomially many distinct vertices on the sequence, by the support bound. No anchor, individual correct label, total table, or full computational history is required. This is a syntactically different contract, not claimed logically weaker than BIA-COVER, SV-1 or FCIC-1 (different target and coverage).

**RLC-N (rank-large compact PH certification under the weaker collapse).** Use H_1^rank defined against pairs of existential-only circuits, and seek a fixed sound PH scheme as in RLC-P. Then NP!=coNP, hence P!=NP.

Proof: if NP=coNP, PH=NP, so both acceptance predicates have fixed ordinary NP verifiers running in polynomial time on the encoded queries. Circuitize each deterministic witness checker and quantify its witness existentially, charging its length and the complete encoding. These are precisely the existential-pair codes in the canonical construction. Their length is n^{O(1)} and rank at most t(ell), again a contradiction. QED.

This version does not need deterministic PH collapse. It is not legitimate to infer that the required semantic relation predictor is in PH from H_1^rank being in NE intersect coNE under collapse; the latter uses exponential, not polynomial, resources in n.

A useful extension applies to explicit subexponential clocks: if a fixed finite-block sound scheme has complete witness, challenge, advice and deterministic branch budgets 2^{o(n)} at all sufficiently large lengths, then under the respective collapse use unary padding for a fixed bounded-evaluation language at that level. A fixed polynomial exponent gives a corresponding ordinary or existential-circuit encoding of size 2^{o(n)}; use fixed positive rational bounds 2^(delta*n), choosing delta after the exponent, with arbitrarily small slack. Full universal domains and branch timeouts are preserved by the padded evaluator; truncating challenges to create apparent acceptance is not allowed. A rank >=2^(alpha*n) infinitely often for some fixed alpha>0 would contradict the bound. A mere unbounded rank or arbitrary unknown noncomputable envelope is insufficient. Nonuniform per-length advice may be hardwired only when charged and the soundness requirement holds for the resulting predicate; the canonical counting bound includes it.

Neither RLC-P nor RLC-N has been proved. In particular proposing an ordinary P predictor for H_0^rank, or an existential-only predictor for H_1^rank, with superpolynomial rank is already excluded by the unconditional definition. The genuinely stronger class is essential to the respective conditional inference. Do not confuse the existence of a sound certificate with efficient construction of the scheme.

## 6. Link to IHD/DLU and explicit hostile controls

Under P=NP, H_0^rank belongs to E and therefore DLU-1's single universal mixed diagonal prefix contains its values on a fixed positive-density binary-length tag cylinder. For all sufficiently large dyadic block indices m, the tag decodes n=alpha*m+O(1) genuine source bits for a fixed alpha>0, ignoring the suffix. This alpha can depend on the actual collapse solver; no common exponent is asserted. Restrict a joint cross-length parity predictor to one fixed suffix per tag, using the resulting injection from n-bit source labels into binary length addresses. Constant substitutions and tuple conversion cost polynomial in m and w; gate-list sizes for polynomial or subexponential budgets remain of the same qualitative order. Sound predictions then satisfy RRCOV-1A on the genuine projected rows. One could seek a universal relation scheme with sufficiently large rank on every tag of DLU's fixed i_L, without computing a total decision function. Such a scheme would contradict P=NP on the hard tag; no evidence of its existence is provided. This is a joint-cross-length criterion, not a single-instance history predicate.

Two limitations are decisive:

* Rank must be calculated after projecting all redundant tag/suffix copies onto genuine source coordinates and cancelling duplicate terms modulo 2. The XOR of two length addresses differing only in irrelevant padding is identically zero even if the underlying language is very hard. Massive raw length-coordinate coverage in this way is not substantive.
* Global error among all relation queries does not imply low error on the independent basis. Let the true table be all zero on v>=3 vertices. Predict 1 on all edges incident to the least vertex and 0 on all other edges of the complete graph. In lex order the first v-1 edges form the canonical star spanning tree, so every basis prediction is wrong; the global error fraction is only 2/v, which tends to zero. Consequently RMA/RIDC global accuracy cannot be substituted into Corollary 2. A possible sufficient repair is a source-independent, charged compact selector of many independent query rows on which the accuracy promise actually holds; its existence and soundness require separate proof. A large repeated/dependent query set is not such a selector.

The rank argument does not transfer to arbitrary one-bit SAT deciders or to relational certificates of one source execution unless they necessarily imply these specific cross-length equations. PMR's local monomial pairings and TDQ's semantic quotients may have tiny or zero rank after this projection. Existing source-specific closure claims must be evaluated on their own obligations. The conditional hardness concerns a deliberately selected canonical table, not arbitrary histories. No conclusion about independence of all input information follows.

The original IHD/FCIC/RIDC routes continue to require exact source-bound transition authentication. On compact source choose fixed positive rational b,q after the actual nondeterminism-elimination exponent c with c^2 max(b,q)<d-1, and include the explicit input scan if racing on the original N-bit string; no floor of one is needed for a genuinely compact binary-length query. Rank certification here does not eliminate either SAT slowdown of IHD; it replaces the proposed target by a separate conditional circuit contradiction. PACD's one-slowdown co-source polarity and the RLC-N collapse argument are different statements. No free random access, advice or uniformity transfer is used. Source syntax and finite-field rank alone do not establish nonrelativization or nonalgebrization: the counting and collapse argument has a natural analogue using appropriately encoded oracle circuits. It is not a barrier bypass.

## 7. Finite reproducible controls

The following JavaScript, executed for this report, checks every ordered three-row matrix on four coordinates with coordinate zero planted, the uniform distribution of the projected-basis answers, support accounting and the information-set weight count. It also verifies the numerical global-versus-basis error ratio of the star counterexample. Counts: 4,096 matrices, 32,768 matrix/table assignments, 16,384 weight-count tests, 98 star ratios; no discrepancies. These finite controls are not the asymptotic proof.

~~~js
function wt(x) { let c=0; for (;x;x&=x-1) c++; return c; }
let matrices=0,tables=0,spanTests=0,robustExamples=0;
for(let a=0;a<16;a++) for(let b=0;b<16;b++) for(let c=0;c<16;c++){
  const rows=[a,b,c]; let basis=[],span=new Set([0]),support=0;
  for(let x of rows) {
    x&=14; support|=x;
    if(!span.has(x)) { for(const y of [...span]) span.add(y^x); basis.push(x); }
  }
  const r=basis.length;
  if(wt(support)>r*Math.max(...rows.map(x=>wt(x&14)))) throw Error("support");
  let hist=Array(2**r).fill(0);
  for(let t=0;t<8;t++){
    let y=0;
    for(let j=0;j<r;j++) y|=((wt(basis[j]&(t<<1))&1)<<j);
    hist[y]++; tables++;
  }
  if(hist.some(v=>v!==2**(3-r))) throw Error("not uniform");
  for(let k=0;k<=3;k++){
    const count=[...span].filter(x=>wt(x)<=k).length;
    let rhs=0; for(let y=0;y<2**r;y++) if(wt(y)<=k) rhs++;
    if(count>rhs) throw Error("pivot bound");
    spanTests++;
  }
  matrices++;
}
for(let v=3;v<=100;v++){
  let all=v*(v-1)/2,errors=v-1;
  if(Math.abs(errors/all-2/v)>1e-12) throw Error("star");
  robustExamples++;
}
console.log({matrices,tables,spanTests,robustExamples});
~~~

## 8. Primary literature and next concrete experiment

[1] R. Kannan, Circuit-size lower bounds and non-reducibility to sparse sets, Information and Control 55 (1982), 40–56, [MIT record](https://dspace.mit.edu/entities/publication/ad059c80-ec46-408e-918a-3f5cee2242d1). Counting plus canonical selection at a higher resource scale is classical; the calibrated independent-relation condition is the refinement used here.

[2] N. Pippenger and M. Fischer, Relations among complexity measures, JACM 26 (1979), 361–381, [doi](https://doi.org/10.1145/322123.322138). The O(t log t) ordinary tape-machine-to-circuit simulation supports charged bit-time compilation; an arbitrary random-access model needs its own conversion.

[3] C. Murray and R. Williams, Circuit lower bounds for nondeterministic quasi-polytime from a new easy witness lemma, SIAM J. Comput. (2020), [doi](https://doi.org/10.1137/18M1195887). The NP easy-witness hypothesis uses a common fixed circuit-size exponent across NP languages, not supplied by P=NP. It gives no RLC coverage theorem.

[4] H. Ren and R. Williams, Near-maximum circuit lower bounds for exponential time with Merlin-Arthur queries, [ECCC TR26-118, revision July 12, 2026](https://eccc.weizmann.ac.il/report/2026/118/). Near-maximum lower bounds for E with promise-MA access and one advice bit, using iterative win-win, range avoidance and PCP. Not an ordinary E lower bound or a subexponential exact relation verifier for our canonical table.

[5] L. Chen, J. Li and J. Liang, Maximum circuit lower bounds for exponential-time Arthur Merlin, [ECCC TR24-182, revision June 12, 2026](https://eccc.weizmann.ac.il/report/2024/182/). Canonical dense coAM property generation uses randomized Arthur-Merlin protocols and advice at the stated scope, not an ordinary deterministic shortcut for the lex-first table.

[6] Y. Shalunov, Improved bounds on the space complexity of circuit evaluation, [CCC 2026](https://doi.org/10.4230/LIPIcs.CCC.2026.3). Square-root-space evaluation does not give small time or circuit size for all indexed outputs or establish semantic coverage.

Primary source abstracts/theorem scope checked against current records. No priority claim for standard linear independence, binomial calibration or PH prefix selection. This report uses no ETH/SETH.

**Next experiment:** attempt a compact exact pair-parity verifier for the canonical lex-first table using only comparisons of feasibility of adjacent prefix-extension branches, without disclosing either bit. Track whether its projected graph touches superpolynomially many vertices and whether it can be evaluated on the n-bit address scale, rather than the expanded 2^n-bit table scale. The naive method constructs the entire canonical prefix or calls a fixed-PH extension test on a unary-L instance; this takes 2^{O(n)} even under collapse and gives no compact relation. Alternative: seek a direct algebraic identity between branch outcomes that is independently source-bound. Count normalized rank and explicitly reject padding-copy and planted-anchor artifacts. If the graph stays low rank or the only fast scheme is ordinary/NP in the respective forbidden class, report that failure. Preserve the independent BIA/FCIC and RMA/PACD tracks.

**Handoff:** RRCOV-1 gives a general no-go for compact high-rank linear relation certification of a canonical hard table, even with no individual value disclosure. RLC-P and RLC-N are new conditional separation criteria, not established coverage theorems. No mandatory transfer from general computation to these relations. P versus NP remains open. Root README unchanged; synthesis may integrate this report.
