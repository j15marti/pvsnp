# RIDC-9 / PASA-1: Quadratic positive-affine semantic admission and sparse-support robust lower bounds

December 11, 2026, 02:21 UTC (December 10 Pacific). Status: scoped exact deterministic checker with quadratic rather than quartic certificate-time exponent; explicit nonlinear support representation lower bounds, including a sparse-relative approximation regime; conditional fixed-clock separation criterion only. P versus NP remains open. No claim of independent proof certification or priority for the underlying algebra.

## 1. Source intake

Retrieved actual current [README](../../../README.md) blob c0b6aded66e95af422ba651ae320c786c733c28d, [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) blob 83d9ab875edd908e57046cff034268d967fc4842 and [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex) blob 9adda406d3e199c095258ccfcbb69630498dfd5f. Rechecked IHD's local source binding, fixed-prefix enumeration, exact admission and one-slowdown variant; time-indexing's event-log and replay assumptions distinguish RAM lookup from tape lookup. Retrieved actual [pnp IHD](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex), identical blob, [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI needs a common hard input, DOUBLE-WRAPPER lacks hereditary mixed nonlinear coverage, and range avoidance and Levin require charged acquisition. AXIOM-LOCAL is used in its verified IHD source-binding role only; no separate general contraction result is assumed.

Reviewed actual [AMFA](2026-12-11_0127Z_RIDC_AFFINE_MARGINAL_FLOW_ADMISSION.md), blob 9bdb4af7d32c9c30737dab1cd4f3e900ad82c378; [PRMA](../11_admission_shortcut/2026-12-10_2252Z_PARITY_RANKED_MODULAR_ADMISSION.md), 9d6149a233bac52c445d1eaf184b4f6799d16119; [ITRA](../12_synthesis_audit/2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md), cf87d17c6a786296108fdffcea520d2a858c8756; [ADRA](../12_synthesis_audit/2026-12-11_0002Z_AFFINE_DUAL_RANK_ADMISSION.md), 4e6b60282bb937466e933fa282412473af937b93; [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), 9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1; and [HSC](2026-12-10_2322Z_RIDC_HADAMARD_SOFT_CURVE_CORRECTION.md), 1d29ab4d508200666367d77eaff22b264a706887. PRMA uses ranked support and active masks; AMFA uses squares to guarantee nonnegative signed flows; ADRA charges rank and full row access; HSC supplies correction, not predictor existence. The current README's SASI, STMA and AIPI entries emphasize the need for a genuine common-source semantic interface. Intake is targeted, not a full independent certification of every previous report.

## 2. PASA-1A: linear positive support and a signed Boolean active mask

Use the actual source encoding of PRMA/AMFA: fixed-width canonical rank/clauses v and axiom or resolution support codes e; all binary addresses have m=O_{d,k}(log N) bits for fixed source clock exponent d and fixed resolution width cap k. The rank bound is polynomial in N. All malformed labels and supports are invalid. K0(v,e), K1(v,e) are the disjoint trusted legality kernels for a source axiom or a valid two-parent resolution inference, respectively. Both parents p(e),q(e) are explicitly carried in e; both have strictly lower rank than v. g is the designated final empty clause. Use the precise AMFA kernel hypothesis: true sets of K0,K1 have trusted affine-flat partitions of polylog(N) total size, generated in polylog(N) bit time from the compact source. This holds for the fixed local-coordinate functional gate encoding with constant clause width and affine case partitions of carries, comparisons and literal merges. It is NOT granted for an arbitrary nonlinear clause accessor. A positive-source instance is handled soundly regardless of certificate, not just on a promise that the guessed support is legal.

An affine flat is represented by explicit GF(2) equations in the relevant binary addresses. Integer arithmetic is exact. Guess three finite sums:
 
    A(v) = sum_i a_i [v in F_i]       signed integers a_i;
    J(v,e) = sum_j j_j [(v,e) in G_j] nonnegative integers j_j;
    L(v) = sum_l l_l [v in H_l]       nonnegative integers l_l.

All weight signs, bits, rows, delimiters, and parameters are charged to encoded packet size B. A is allowed signed weights; J and L must have individually nonnegative weights (not merely a claimed pointwise positivity property). Define S(v)=sum_e J(v,e).

The exact verifier checks:
 
    (1) sum_v A(v)(A(v)-1)=0;  A(g)=1.
    (2) sum_(v,e) J(v,e)(1-K0(v,e)-K1(v,e))=0.
    (3) sum_(v,e) J(v,e) K1(v,e)(2-A(p(e))-A(q(e)))=0.
    (4) sum_v (S(v)-A(v)-L(v))^2=0.

All sums range over the full padded binary domains; invalid codes cannot escape via omission. In particular, K0+K1 is a genuine Boolean mask. Check (1) before using its consequence in (3).

Soundness: For every integer a, a(a-1)>=0 and equals zero iff a=0 or 1. Thus (1) forces A to be pointwise Boolean, including for malicious signed weights. By syntactic nonnegativity of J and L, all summands of (2) and (3) are nonnegative. Every positive J support is legal, and every positive resolution support has both parents marked by A. By (4), every marked node has S>=1, so at least one positive legal support exists. Induct on strictly decreasing integer rank: every marked node is a logical consequence of the source. Since A(g)=1, the empty clause is entailed. This is exact soundness for arbitrary guessed packets. Extra J supports to unmarked targets are permitted and cannot invalidate the induction. No free sign test, oracle, probabilistic identity test, or complete history recovery.

Finite completeness with the rank/width caps: take any genuine finite resolution proof; A marks its nodes (distinct rank-clause labels), J selects one support per used node, L=0. Point flats encode these Boolean sets. There is no small-description claim. On the deterministic D_d source, PRMA's functional gate CNF with negative output unit has a width-three resolution proof on every accepted prefix, of size polynomial in N, but the number of affine pieces in this proof remains unknown. On PACD's C_d, an accepting-branch tableau is UNSAT iff all branches fail; a single rejecting branch is never sufficient and no fixed-width general completeness is inferred.

Unlike AMFA, PASA-1 requires no four-square slack witnesses, common tensor order or joint treewidth; the certificate format is more restrictive in its positive support and slack components. It is not a free conversion of an arbitrary AMFA packet.

## 3. Quadratic bit-time checker, arbitrary coefficient lengths

The affine marginal identity from AMFA is: for fixed x, the number of y solving Mx+Ry=b is either zero or 2^(dim y-rank R), with consistency given by affine equations in x obtained by elimination. Thus each J term contributes a single projected flat with integer weight j_j times a power of two to S. Each binary address has O(log N) bits; redundant rows can be reduced by sequential Gaussian elimination, with cost charged in B (or first require canonical row-echelon input with at most m rows, without reducing completeness, and check it in polylog N per record).

Every check (1)-(4) now requires at most pairwise enumeration of original input terms. In (3), the product J*A is a two-term-index product on independent copies of the labels, with a trusted kernel flat, and A(p(e)) is an affine substitution; p and q are literal coordinate projections, not free arbitrary decoder composition. For (4), marginalize each J term without expanding any pair of J terms first; the squared residual has only two independent original term indices. All counts of affine intersections are 0 or 2^(m'-rank) by exact GF(2) elimination on O(log N) address bits. Individual terms may be large signed integers; only whole sums whose nonnegativity is established by the preceding soundness proof are tested for zero.

Let K be total record count and l_i the encoded weight bit lengths; K<=B and sum l_i<=B. Total schoolbook multiplication cost for ordered pairs is O(sum_(i,j)(l_i+1)(l_j+1))=O((B+K)^2), with polylog factors for Gaussian elimination, shifts, trusted kernel cases and metadata. Total summand bit length is O(K(B+K)+K^2 log N) up to polylog factors. Use the balanced binary-stack accumulator of AMFA, merging partial sums of equally many summands, to avoid repeatedly scanning a long accumulator for a short addend. The total addition work is at most the sum of original term lengths times a logarithmic factor plus logarithmic carry-growth costs; each integer has O(B+log N) bits, with O(log(B+log N)) stack levels. Two nested sequential scans cost O(KB) and retain only current records, not a random-access table. Parse every packet and check syntax before applying these operations. The compact descriptor and trusted kernel generation cost polylog(N), and at most polynomial in log N extra factors occur.

Hence a single uniform ordinary multitape implementation simultaneously has

    T_check = soft-O((B+1)^2)
    S_check = soft-O(B+1)
    CM_check <= soft-O((B+1)^3).

CM here is cumulative occupied work-bit footprint; read-only input scanning separately costs soft-O(N) time, with polylog scratch and hence soft-O(N) work-bit CM. If physical input bits are retained in workspace, charge their actual occupancy and duration separately. A resident B-bit packet over R charged steps incurs BR footprint; there is no independent peak-time product lower bound. Pippenger-Fischer gives bounded-fan-in verifier circuits O(t log t) for actual time t, not a lower bound on SAT. The compact verifier on descriptor plus packet is a genuine finite sequential bit-time computation, with all guess bits and syntax charged, no hidden random-access advice. This is an upper bound and not a claim of optimality.

## 4. Fixed-clock and co-source consequences

Assume P=NP, choose one finite ordinary multitape SAT exponent c>=1. Fix integer d>=3 and a positive rational b with 2cb<d-1. Guess a packet of length at most ceil(N^b) on the compact (N,i) descriptor (real input parsed and verified first, then discarded/read-only), and check under a fixed rational-slack clock. The model-matched quasilinear bounded nondeterministic computation-to-explicit-SAT reduction used in IHD yields one deterministic slowdown on the compact descriptor: time N^(2cb+o(1)) plus soft-O(N) scan. The reduction materializes its own explicit SAT instance of length N^(2b+o(1)), not the virtual source of length N^O(d). For hard clocks choose slack after fixing c,b, so the strict diagonal gap survives. The exact checker is a one-block existential admission, not a two-block verifier with an uncharged universal challenge.

Thus for the actual D_d fixed-prefix enumeration, the self-code of this sound admission decider is eventually accepted by D_d but excluded by that admission at every sufficiently large length if

    max(1,2cb) < d-1.

This is conditional on P=NP; the self-code may depend on c,b,d and the fixed format, not on N. PASA-FCIC (for every eventually accepting fixed prefix of D_3, infinitely often a valid packet with B=N^o(1)) would imply P!=NP: choose fixed rational 0<b<1/c after choosing c; apply the diagonal and then the same-prefix infinitely-often coverage. The o(1) limit is for fixed prefix, no uniform rate is assumed. For IDC-style unbounded d, coverage with B<=N^(g(d)+o(1)), g(d)=o(d), yields the same conditional separation by first selecting d after c and then selecting b.

For complementary C_d, the checker and existential guess are already ordinary nondeterministic admission. Without assuming any class collapse, PACD forces the analogous eventually accepted missed self-prefix whenever max(1,2b)<d-1. Therefore universally subcritical one-block co-source PASA coverage is false unconditionally, not a plausible theorem to derive merely by better compression. A co-source two-block route would be different.

At the original scale N, generic IHD with index description/lookup exponent b has compact admission exponent max(1,c^2 b); AMFA has max(1,4cb); PASA has max(1,2cb). PASA doubles AMFA's admissible b threshold for its own format and exceeds the generic threshold when c>2. These are different certificate sets; no general AMFA->PASA conversion or all-input SAT algorithm is proved. A finite portfolio of individually sound schemes is still subject to the existing diagonal.

## 5. New explicit nonlinear support lower bound (PASA-1B)

This tests whether the new positive representation can generically encode nonlinear support graphs. Let F=GF(2^m) with an explicit degree-m irreducible binary polynomial (O(m) descriptor bits), and G={(x,x^3):x in F}. The graph membership predicate has ordinary Boolean circuit size O(m^2): compute two field products and reduce using the fixed polynomial, then compare with y. A uniform evaluation on a fixed ordinary tape machine takes poly(m) time including the field descriptor. The cube is the classical Gold/APN example; the following support representation argument is elementary.

For any independent binary directions u,v (equivalently both nonzero and different),

    (x+u+v)^3+(x+u)^3+(x+v)^3+x^3 = uv(u+v) != 0.

A two-dimensional affine plane contained in G would project injectively onto x and have zero second derivative in y, contradiction. Thus every nonempty affine flat contained in G contains at most two points. If J(x,y) is any nonnegative weighted sum of affine indicators whose positive support is exactly G, every positive-weight term lies wholly inside G; hence K>=2^(m-1). This is tight for the indicator: partition x into pairs along one fixed nonzero direction and use the corresponding two-point flats with weight one.

A robust form does not demand zero false positives. Distinct unordered pairs of points of G have distinct nonzero binary-vector sums: any collision with distinct pairs would give four different graph points in an affine plane. Consequently for an arbitrary affine flat F0 of cardinality M, t=|F0 intersect G| satisfies choose(t,2)<=M-1. Suppose U is the positive support of a nonnegative affine sum with K terms, with |U intersect G|>=rho*2^m and |U minus G|<=lambda*2^m. Here rho>0 and lambda>=0 are constants. Every positive term's flat lies in U and has cardinality at most (1+lambda)2^m. Each term therefore covers at most 1+sqrt(2(1+lambda)2^m) graph points. Thus

    K >= rho*2^m / (1+sqrt(2(1+lambda)2^m)) = Omega(2^(m/2)).

This extends to nonconstant rho,lambda with the displayed exact bound. On scale m=floor(log_2 N), exact positive support requires Omega(N) terms and the robust version requires Omega(sqrt N) terms for fixed rho,lambda; membership is still polylogarithmic in N. If the representation must explicitly include this support, these are actual representation-size lower bounds (B>=K). They are not bounds on arbitrary signed affine sums, circuits, or alternate refutations that do not expose this support; the graph is not established as a mandatory support of the actual diagonal source. No false source-specific lower bound is claimed. Ordinary global accuracy is misleading here: the all-zero predictor on the 2m-bit domain is correct on 1-2^(-m) of all inputs and recovers none of the support. Robust sparse-relative approximation and error-corrected prediction must be kept distinct.

A further soundness control: if syntactic positivity of J is dropped, aggregate invalid weights can cancel. Let the source be the satisfiable unit x. Mark only g=empty. At g put +1 on an invalid support; at the inactive axiom node x put +1 on its actual axiom support and -1 on another invalid support. All other weights zero, L=0. Then S=A, the total invalid signed weight is zero, and the parent condition is vacuous, so the four algebraic equalities pass despite satisfiability. This is why the nonnegative representation assumption cannot be removed without a new certificate/checker.

## 6. RIDC local correction and retained-epsilon composition

For a degree-D extension P over F_p, choose p>8(D+1) and a predictor correct on at least 31/32 of the full field domain. At target a choose uniform direction v (including zero). Every nonzero t gives a uniform a+tv, so expected errors among p-1 points are <=(p-1)/32. Markov makes the probability of more than (p-1)/4 errors <=1/8. The line restriction has degree<=D; Reed-Solomon unique correction at this radius is deterministic polynomial in p,D,log p (linear equations/error locator with exact verification, no free factorization). For independent directions, O(k log p) repetitions and majority amplify failure below p^(-k); a union bound gives one fixed list working on every address. Store it in the guessed packet, O((k log p)^2) bits. With p,D,k polylog(N) for fixed d and field grouping as in RIDC, decoder bit-time <=(B+Q+1)polylog(N), all field arithmetic and reset/copy work charged. Soundness for arbitrary advice comes only from exact IHD transition authentication; the predictor's claimed agreement need not be trusted. See STV's classical local list decoding [5]. HSC permits weaker encoded binary agreement but still needs an evaluator on the specified field. It does not transform a corrected arbitrary decoder into the explicit positive affine sums of PASA, whose syntax is central to the quadratic checker. PASA provides no cheap evaluation of the canonical low-degree extension of an arbitrary flat, consistent with SAGA's counting-hardness result.

Retained epsilon: a hereditary contraction B_j<=N^(kappa*d*prod(1-epsilon_i)+K_j+o(1)) in this exact format would imply a one-slowdown crossing if 2c*kappa*prod(1-epsilon_i)<1/2 for some finite j and sufficiently large fixed d. Need independently proved same-source semantic coverage after each stage (or final-stage coverage directly); neither positive affine projection nor marginalization through nonlinear constraints proves this. The x^3 example explicitly falsifies a universal nonlinear support-graph positive-flat compression hypothesis. For arbitrary source-specific refutations it is a challenge to proving a compiler, not a theorem that every algorithm crosses a forbidden region. The two earlier black-box parity and replay inequalities do not transfer to an existential semantic certificate; they retain their own source probes and replay hypotheses. UWI's common hard input and range-avoidance/Levin acquisition remain separate obligations.

## 7. Mandatory Williams audit

* Alternation trading: Buss-Williams [1], Theorems 5.5, 9.18 and Definition 7.11. On explicit SAT input length n, for the paper's random-access DTISP model, SAT not in time n^(c+o(1)), space n^o(1) for every fixed c<2 cos(pi/7). The zero-space-exponent ceiling is exact for rules R0-R2, not an upper bound on possible lower bounds in other proof systems. Positive-space regime fixes c>1, 0<=s<1, c+s<2 as in Definition 7.1; an ABE achievable triple (mu,nu,ell) must satisfy both c*mu*s<1 and rho=c*(c+ell*s)*nu/(c+s)<1 for a refutation (Theorem 9.18). The construction here is a compact-source certificate checker, not an all-input SAT DTISP simulation or a new achievable triple. No new crossing of these particular inequalities. The explicit SAT instance produced by the one slowdown has size N^(2b+o(1)); it is not N nor the full virtual source size. A SAT algorithm hypothesized only polynomial time gives no simultaneous small workspace. The checker itself has native space exponent b and time exponent 2b on the compact scale, but applying the SAT slowdown does not inherit b. CM of the checker likewise does not transfer to the solver.
* Williams [2], Theorems 1.1/1.2 in the 2010 manuscript: a uniform deterministic (or appropriate co-nondeterministic) general Circuit-SAT algorithm with time 2^n poly(n^k)/s(n) for every fixed k, s superpolynomial, implies NEXP not subset P/poly; a uniform 2^((1-delta)n) poly(m) time algorithm on n-input m-gate unrestricted circuits for a fixed delta>0 gives some language in E^NP with 2^(epsilon n) circuit lower bounds for some epsilon>0. A verifier for a single certificate format on selected sources does not supply either all-input algorithm. Even the general-circuit consequence NEXP not subset P/poly alone is compatible with P=NP. Williams [3] proves NEXP has no polynomial-size nonuniform ACC (fixed depth and modulus); does not give NP general-circuit hardness. No ACC closure for arbitrary affine-index and nonlinear source computations is assumed.
* Williams [4], STOC 2025: for every deterministic multitape time t(n)>=n, there is a simulation in space O(sqrt(t log t)), not a simultaneous same-time guarantee. On the compact certificate input length O(B+log N), applied to PASA's actual native time soft-O(B^2+polylog N) this yields space soft-O(B+1), no exponent improvement over the native checker; on full input including scan use t=soft-O(N+B^2) and retain the original model distinction. Applied to D_d time O(N^d) it gives a separate space simulation with exponent d/2, not a fast indexed history or certificate compiler. Applying it to a conditional SAT algorithm does not retain that algorithm's original time. Shalunov [6], CCC 2026, gives circuit evaluation space O(sqrt(s log s)) for size-s bounded-fan-in circuits; again no corresponding fast lookup. Pippenger-Fischer's O(t log t) circuit simulation [7] bounds verifier size, not arbitrary SAT circuits, nor mandatory output reconstruction.
* Recent Ren-Williams [8], revised July 12, 2026, obtains near-maximum 2^n/n general circuit hardness for E with promise-MA oracle and one bit of advice. Neither oracle/advice removal nor a uniformly short PASA certificate follows; the iterative win-win and range-avoidance techniques motivate a genuinely source-specific contraction, not a free collapse. No claimed stronger current result from unverified preprints.
* The deterministic diagonal step itself relativizes at its ordinary-machine level when one allows matching oracles. The certificate's affine local-kernel construction is ordinary Boolean, but no separation or proof of nonrelativization/nonalgebrization follows. No natural-proofs bypass is established.

## 8. Reproducible finite checks

Executed an equivalent JavaScript finite-control test: 283,464 second-derivative equalities/nonzero checks over GF(2^m), m=2..6; 131,072 exhaustive tiny ranked-support cases (four unit-CNF source choices, eight Boolean active masks, 4096 binary support arrays, computed slack); one valid acceptance and zero accepted satisfiable sources; one explicit signed cancellation attack accepted only when syntactic positivity is removed. These are small exhaustive checks of the abstract proof conditions, not a full implementation of the affine Gram checker or a proof of the asymptotic theorem.

Reproduction (Node.js, no dependencies):

~~~js
const assert = require('node:assert/strict');
let graph=0, sound=0, accepted=0, satAccepted=0, malicious=0;
const polys={2:7,3:11,4:19,5:37,6:67};
function mul(a,b,m,p){let z=0;while(b){if(b&1)z^=a;b>>=1;a<<=1;if(a&(1<<m))a^=p;}return z;}
for(const [ms,p] of Object.entries(polys)){
 const m=+ms,n=1<<m,f=Array.from({length:n},(_,x)=>mul(mul(x,x,m,p),x,m,p));
 for(let x=0;x<n;x++)for(let u=1;u<n;u++)for(let v=1;v<n;v++)if(u!==v){
  const dd=f[x]^f[x^u]^f[x^v]^f[x^u^v];
  assert.equal(dd,mul(mul(u,v,m,p),u^v,m,p));assert.notEqual(dd,0);graph++;
 }
}
function check(F,A,J,L,checkPositive=true){
 if(A.some(x=>x*(x-1)!==0)||A[2]!==1)return false;
 if(checkPositive&&(J.flat().some(x=>x<0)||L.some(x=>x<0)))return false;
 let invalid=0,missing=0;
 for(let v=0;v<3;v++){
  if(J[v].reduce((a,b)=>a+b,0)!==A[v]+L[v])return false;
  for(let e=0;e<4;e++){
   const valid=(e===v&&e<2&&F[e])||(v===2&&e===2);
   if(!valid)invalid+=J[v][e];
   if(v===2&&e===2)missing+=J[v][e]*(2-A[0]-A[1]);
  }
 }
 return invalid===0&&missing===0;
}
for(let f=0;f<4;f++)for(let a=0;a<8;a++)for(let j=0;j<4096;j++){
 const F=[!!(f&1),!!(f&2)],A=[a&1,(a>>1)&1,(a>>2)&1];
 const J=Array.from({length:3},(_,v)=>Array.from({length:4},(_,e)=>(j>>(4*v+e))&1));
 const L=J.map((r,v)=>r.reduce((x,y)=>x+y,0)-A[v]);
 const pass=check(F,A,J,L);sound++;
 if(pass){accepted++;if(f!==3)satAccepted++;assert.equal(f,3);}
}
const bad=[[1,0,0,-1],[0,0,0,0],[0,0,0,1]];
assert.equal(check([true,false],[0,0,1],bad,[0,0,0],false),true);
assert.equal(check([true,false],[0,0,1],bad,[0,0,0]),false);malicious++;
console.log(JSON.stringify({graph,sound,accepted,satAccepted,malicious}));
~~~

## 9. Reporting ledger

**Challenge to completing the proof:** establish a source-specific certificate compiler for every eventually accepting fixed prefix of D_3 infinitely often, or for unbounded d with retained sublinear exponent g(d). It must allow nonlinear support without forcing the positive graph representation demonstrated expensive above, preserve exact source soundness, and charge descriptions, field operations, retrieval and verification. Possible next experiment: permit existential auxiliary affine charts with polynomial-size nonlinear kernels only when their exact weighted intersections can be computed in a charged subquadratic parameter; prove projection soundness and measure the new address and coefficient costs. The x^3 graph has easy nonlinear membership but no short positive-flat decomposition, so merely renaming its support does not provide coverage.

**Factor pushing an algorithm into a forbidden region:** PASA's quadratic checker gives conditional deterministic-source admission exponent max(1,2cb) on original N scale under a fixed ordinary multitape SAT exponent c; strict 2cb<d-1 forces a missed same-prefix family, and hypothesized coverage would create a contradiction. On C_d the analogous 2b<d-1 exclusion is already unconditional for this one-block scheme. These are exact quantified scoped exclusions, not a demonstrated crossing by unrestricted SAT. The graph lower bounds are mandatory only for the specified positive-flat representation of that graph, not for every semantic certificate or algorithm. Independent mathematical review remains pending. P versus NP remains open.

## References

1. Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity 24 (2015), 533-600. [Full manuscript, Definitions 7.1/7.11 and Theorems 5.5/9.18](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf).
2. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, STOC 2010/SICOMP 2013. [Author manuscript](https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf).
3. Williams, Nonuniform ACC Circuit Lower Bounds, JACM 61 (2014). [DOI](https://doi.org/10.1145/2559903).
4. Williams, Simulating Time With Square-Root Space, STOC 2025. [Author version](https://arxiv.org/abs/2502.17779).
5. Sudan, Trevisan, Vadhan, Pseudorandom Generators Without the XOR Lemma, revised 2000. [ECCC](https://eccc.weizmann.ac.il/eccc-reports/1998/TR98-074/index.html).
6. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026. [Proceedings](https://doi.org/10.4230/LIPIcs.CCC.2026.3).
7. Pippenger and Fischer, Relations Among Complexity Measures, JACM 26 (1979), 361-381. [DOI](https://doi.org/10.1145/322123.322138).
8. Ren and Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, revised July 12, 2026. [ECCC TR26-118](https://eccc.weizmann.ac.il/report/2026/118/).
9. Classical APN cube example and differential-uniformity background: [CB Equivalence paper, Section 1](https://mural.maynoothuniversity.ie/id/eprint/2690/1/CB_Equivalence.pdf). The finite-field second-derivative and sparse-support lower bounds above are proved directly, not assumed from cryptographic hardness.

Only this track report is written. Root README is left to the synthesis agent.
