# SQS-1: Signed-square support admission and all-order support separation

December 11, 2026, 01:51:55 UTC (December 10 Pacific). Exact-admission track. Status: unconditional scoped soundness and resource bounds, two representation conversion counterexamples, and conditional separation criterion. P versus NP open. No priority claim for elementary rectangle bounds, arithmetic chains, Razborov's lemma or Lagrange's four-square theorem.

## 1. Source intake

Retrieved current [README](../../../README.md) (observed a28239c867d432a8e974206fc2e2c8dd3e55bdff), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, identical to actual [pnp source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), actual [NFA-1](2026-12-11_005631Z_NONNEGATIVE_FLOW_ADMISSION.md), [SASI](../../time_indexing_agents/06_proof_integration/2026-12-11_0058Z_simultaneous_affine_signature_interpolation.md), [STMA](../12_synthesis_audit/2026-12-11_010848Z_SIMULTANEOUS_TRANSLATED_MERLIN_ADMISSION.md) and the full relevant actual [AMFA/RIDC-8 commit](https://github.com/j15marti/pvsnp/commit/3be1e6aefeada435fc19d659b8117098876c31aa). AMFA already uses squares of signed affine sums and provides an all-order separation for affine indicators; this report does NOT claim those results as new. It treats signed ordered matrix chains, proves a different support-only lower bound and exhibits signed-square chains which bypass that lower bound on a second family. SASI's split-witness hypotheses and STMA's public-coin gap do not imply exact compact coverage here.

Cross-read actual [UWI](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex), relevant source passages (not full independent certification). AXIOM-LOCAL is the IHD source-binding interface; no standalone universal reflection theorem is assumed. UWI's common hard input, hereditary wrapper contraction, and checkpoint exponent transfer remain separate open claims.

## 2. Nonnegative entries enforce a rectangle cover, even with arbitrary positive weights

Let f be a Boolean predicate on m address bits, and let a nonnegative real (in particular integer) matrix chain have positive output exactly on f=1. At any cut its evaluation matrix factors as P Q, with P,Q entrywise nonnegative, through width W. For each intermediate index j the support of P[:,j] Q[j,:] is a rectangle of ones in f. No cancellation is possible. These W rectangles cover every one of f. Thus W is at least the one-rectangle cover number, independent of the values of the positive weights, their bit lengths, or how many paths produce each nonzero output.

**Theorem SQS-1A.** For IP_r(x,y)=x dot y modulo 2 on two r-bit blocks, in the grouped order any nonnegative-entry chain with exactly this support has width at least 2^r-1 at the middle cut. This bound is exact for that cut: take one rectangle per nonzero row.

Proof: for a nonempty one-rectangle X times Y choose x0 in X and let U=span{x+x0:x in X}, dim U=t. Then |X|<=2^t and every y in Y annihilates U and satisfies x0 dot y=1. The latter condition is independent of U (otherwise Y is empty), so |Y|<=2^(r-t-1). Every rectangle has at most 2^(r-1) ones. There are (2^r-1)2^(r-1) ones. Divide. This strengthens NFA-1C, which only excluded preserving the exact Boolean values, to preserving merely positive support. It does not exclude signed matrix factors with cancellation.

**All-order version.** Take an explicit family of simple graphs G on m vertices with maximum degree Delta and edge expansion h>0, fixed constants (e.g. simplify the Margulis-Gabber-Galil constant-degree multigraph, removing loops and duplicates; cut expansion loses at most the degree factor). For every variable order choose the floor(m/2) balanced cut. There are at least h floor(m/2) cross edges. Greedily retain an edge, then delete all cross edges touching the closed neighborhoods of either endpoint in the full graph. At most 2 Delta (Delta+1) cross edges are deleted per retention. Thus an induced matching of r>=h floor(m/2)/(2 Delta(Delta+1)) edges survives, with no edges between different selected pairs, including within either side. Set all other address bits to zero. The restricted predicate q_G(z)=XOR_{uv in E} z_u z_v is IP_r. Restricting bits cannot increase bond width. Hence every order for nonnegative positive-support chains needs width >=2^r-1=2^Omega(m), even for arbitrary weights. In contrast, a GF(2) chain of width m+2 works in ANY order: maintain constant 1, each previously read coordinate and one running quadratic sum, updating linearly for each fixed incoming bit. Its encoded dense description is poly(m); G has O(m) edges and a uniform construction. The graph quadratic has an ordinary O(m)-gate Boolean circuit. No unconditional circuit-size lower bound follows.

## 3. Signed squares genuinely enlarge the admissible support class

A separate family exhibits why relaxing entrywise nonnegativity is useful rather than just adding notation. Let

    h_G(z)=1-sum_{uv in E(G)} z_u z_v   (ordinary integer sum),
    j_G(z)=h_G(z)^2.

A signed integer chain of width m+2 evaluates h_G under any order by storing the input prefix and running sum as above, with -1 coefficients and a constant 1. Squaring by tensor product yields a width (m+2)^2 chain with pointwise nonnegative integer output j_G. Its support is the condition that the integer count of active edges is not one.

At every balanced cut restrict to the induced matching just constructed. Then the support reduces to |x intersect y| != 1 on r coordinates. Restrict further to r'=4 floor((r+1)/4)-1<=r coordinates (for sufficiently large r), and subsets x,y of size (r'+1)/4. Let mu_0,mu_1 be the uniform distributions on disjoint and uniquely intersecting pairs of those sizes. Razborov's Main Lemma [1] gives absolute constants alpha,beta>0 (and an inessential absolute multiplicative constant) such that for every rectangle R,

    mu_1(R) >= alpha mu_0(R) - O(2^(-beta r')).

Any rectangle contained in the positive support of j_G has mu_1(R)=0, hence mu_0(R)<=O(2^(-beta r')). All disjoint pairs have positive support and must be covered. By the union bound at least 2^Omega(r') rectangles are necessary. Therefore any nonnegative-entry chain having exactly the support of j_G requires 2^Omega(m) width in EVERY order. This is a genuinely exponential difference from the polynomial-width signed-square representation, even allowing arbitrary positive weights. The constants follow from the classical rectangle lemma, not finite fitting. This uses the disjoint/unique-intersection distribution, NOT a claim that the total function is DISJ. No lower bound for all signed chains on q_G is asserted; the two examples have different predicates.

For m=Theta(log N), e.g. choose a square graph size of that order on a subsequence, the small representation costs polylog N whereas the entrywise nonnegative format requires N^eta width for some eta>0 independent of N. This is an address-representation separation; it is not an assertion that these predicates are compulsory in every proof of D_d. The graph itself can be generated in polylog N time. The cut also requires Omega(m) bits for a nondeterministic rectangle-index protocol for the support, but does not establish mandatory physical information transfer in unrestricted algorithms.

## 4. Exact source-bound signed-square flow verifier

Adopt the authenticated canonical rank-clause and support labels from NFA. For fixed clause-width and polynomial rank caps, addresses have m'=O_d(log N) bits. Trusted disjoint 0/1 kernels K0 and K1 indicate valid source axiom or legal ranked resolution. They are generated in charged time G and represented by width K under the fixed common interleaved field order. For the compact D_d functional gate-CNF source the local-coordinate templates give polylog costs as in PRMA; no arbitrary source accessor is assumed to have this property.

Guess a signed integer chain j(v,e) and four signed integer chains h_i(v), with entries explicitly encoded and bounded by a fixed polylog N bit cap. Define

    J(v,e)=j(v,e)^2,  L(v)=sum_{i=1}^4 h_i(v)^2,
    T=sum_{v,e} J(v,e),  C=2T+1,
    S(v)=sum_e J(v,e),
    D(v)=sum_{z,e} J(z,e) K1(z,e) ([p(e)=v]+[q(e)=v]).

Authenticate by the scalar equality sum J(1-K0-K1)=0 and the exact identity C S=D+[v=g]+L for all v (g is the designated empty clause). Signed matrix entries cause no issue: the represented J,L are nonnegative by syntax for EVERY guessed packet. No approximate test or field modulus.

Soundness: the scalar equality is a sum of nonnegative integers, so every positive support is legal. Conservation forces S(g)>0 and positive supply at each parent of any positively supported inference. Induction over ranks makes every supported clause a consequence of the authentic source, including the empty clause. Invalid source IDs, out-of-range parent ranks, malformed chains and clocks reject. In particular a signed chain cannot cancel the weight of an illegal support against another support.

Finite completeness: choose j the 0/1 indicator selecting one genuine support for each node of a finite proof, then L=C S-D-[v=g]>=0. Pointwise Lagrange four-square decomposition gives four integer functions h_i, and finite truth-table chains represent them. No short decomposition or efficient acquisition is implied. The four-square roots of unit-support slack have O(log N) bits when virtual records are polynomial in N. The original NFA entrywise positive format is a different sufficient format; do not claim every packet of that format converts at equal cost.

**Charged checker.** Let W_j and W_h be the largest widths in the respective lists and B the total encoded packet length. Square by tensor product, multiply with the trusted kernel, form sums by direct sum, and marginalize by adding binary layers (both parent slots retained separately, in the same canonical internal order). Residual chain width D*=O(1+K W_j^2+W_h^2). Check its identity by NFA's exact Gram recurrence over integers:

    G_0=u^T u,
    G_{i+1}=M_{i,0}^T G_i M_{i,0}+M_{i,1}^T G_i M_{i,1},
    v^T G_{m'}v=sum_x residual(x)^2.

All intermediate integer bit lengths are polylog N for polynomial width and the fixed entry cap: product along m' layers adds O(m'(log D*+entry bits)); summing at most 2^m' paths adds O(m') on top of this bound, and the squared norm doubles the bit-size bound. C is likewise polylog-bit. Strassen's seven recursive products of half-dimension matrices give time soft-O(B+G+m' D*^omega0) for omega0=log_2 7, and scratch soft-O(D*^2+B+G) bits including resident packet and kernels. A sequential multitape implementation uses contiguous tagged quadrant blocks, recursive copies and sequential additions; the sum of scratch quadrant sizes along the depth-first recursion is O(D*^2) up to log factors. This does not assume unit-cost long integers or random indexing. Source parsing adds soft-O(N) only for the outer explicit input. No full native compiler was executed. An alternative arbitrary-bit-length affine-list format is AMFA; its fourth-power bound cannot be transferred to general signed matrix chains without new work.

For fixed positive rational exponent caps B+G<=N^b, W_j<=N^w, W_h<=N^l, K<=N^k, with polylog overhead, a sufficient exponent on the compact source is

    a=max(b, omega0 max(k+2w,2l)).

The factor of two is real and not free. SQS can be much more expressive at fixed width budgets, but NFA may be faster when its original representation exists. Cumulative occupied-bit memory upper bound on this execution is soft-O(T_check*(B+G+D*^2+M)) with M resident source bits; T<=CM. Standard oblivious multitape simulation gives verifier Boolean circuit size O(T_check log T_check), a verifier upper bound only. Guessing is charged to the one nondeterministic block. Certificate discovery, if required, must be charged independently; no advice is supplied.

## 5. Exact diagonal implication and outstanding coverage

Assume P=NP with a fixed deterministic ordinary multitape explicit SAT exponent c>=1. Choose integer d>=3 and fixed positive rational b,w,l,k after fixing c, with c*a<d-1 and fixed slack for logarithms. The compact source is (N,i), with binary N; guess and check in hard-clocked N^(a+o(1)) time (clock constructible by ordinary integer arithmetic using a fixed rational upper exponent). Quasilinear bounded nondeterministic computation-to-explicit-CNF conversion (Schnorr/Cook, as in IHD) yields encoded length N^(a+o(1)); one SAT slowdown and outer original-input prefix parsing gives time N^(max(1,c*a)+o(1)). Soundness holds for all malformed and fraudulent packets. No second universal test is invoked. The fixed enumeration index of that admission machine defines the IHD prefix that is eventually accepted by D_d but never admitted. Thus coverage of every eventually accepting fixed prefix infinitely often at these caps contradicts the assumed solver. Choosing d=3 and subpolynomial joint certificate widths/lengths with uniform source kernels suffices via fixed positive rational caps AFTER c; alternatively retained exponents o(d) on unbounded fixed d suffice. No changing clocks or quantifier swap. The actual D_d has constant-width finite resolution proofs via functional circuit gate evaluation (PRMA), not necessarily compact signed-square proofs. For C_d (co-nondeterministic) the analogous one-block admission with max(1,a)<d-1 already has an unconditional missed prefix; a single rejecting branch does not prove co-source acceptance. Two-block CO-SACL has a different collapse cost.

Challenge to completing the proof: derive same-prefix coverage of actual D_d by source-bound signed-square proofs with subcritical exponents, rather than merely exhibit expressive predicates on unrelated address sets. The new all-order theorem shows that a universal positive-entry representation conversion is false even when only the support must be preserved. The signed-square escape handles a different family; it does not establish a small signed-square representation for the parity example or the real proof selectors. SACL's retained epsilon requires the total b,w,l,k to contract together at fixed source scale. A reasonable next experiment is to derive signed-square certificates for actual gate-evaluation subproofs using affine relations or small-degree edge interactions, measure all four root widths as well as j, and seek an exact closure rule. RIDC's correction must ultimately authenticate exact transitions; robust agreement or an arithmetic encoding alone does not imply this coverage. Neither the diagonal step nor use of algebra establishes a nonrelativizing/nonalgebrizing hinge. AXIOM-LOCAL, IPS/PIT and Barrington do not remove the coverage requirement; bounded-width branching programs need not be read-once, and general PIT is not assumed.

Factor pushing an algorithm into a forbidden region: the conditional original-scale admission inequality max(1,c*a)<d-1 is proved, provided coverage supplies the certificates. The representation-specific bound W>=2^Omega(m) at m=Theta(log N) forces width/encoded-size pressure for the stated entrywise positive chain family only (at least W explicit entries in a nonredundant used layer, or W^2 for the dense format). It cannot be inserted as a lower bound on unrestricted SAT time, physical transfer, or cumulative memory. No actual forbidden-region crossing for unrestricted SAT has been established.

## 6. Williams audit

* Buss-Williams [2], Lemma 7.12, Theorems 9.17-9.18 (checked original PDF pages 40 and 66): for the specified random-access DTISP SAT hypothesis n^(c+o(1)) time and n^(s+o(1)) space, in the positive-space regime of their rules, a refutation exists iff an ABE (equivalently ABCD) achievable triple (mu,nu,ell) satisfies c mu s<1 and c(c+ell s)nu/(c+s)<1. Seed (1,c+s-1,1); the composition and subsumption operations must be applied, not arbitrary numerical triples. The subpolynomial-space rules refute every fixed c<2cos(pi/7); their exact ceiling is 2cos(pi/7), not an arbitrary polynomial exponent. Our verifier operates on a guessed compact proof at virtual horizon N^d, not an all-input deterministic SAT decider with its own simultaneous resource bounds. The actual SAT query length is n=N^(a+o(1)), and the assumed solver's own workspace may be as large as its time. No new achievable triple or SAT resource pair follows. The rectangle communication lower bound is for a specified cut representation, not the random-access solver.
* Williams [3], Theorems 1.1 and 1.2, checked primary author PDF: a uniform (co-non)deterministic Circuit-SAT algorithm on m variables and m^k gates for every fixed k, time 2^m poly(m^k)/s(m) with superpolynomial s, implies NEXP not subset P/poly. Time 2^((1-delta)m)poly(gates) for fixed delta>0 implies a language in E^NP without circuits of size 2^(epsilon m) for some epsilon>0. Under P=NP the algorithmic hypotheses hold; the conclusions concern larger classes and do not contradict P=NP. ACC [4] has fixed depth and fixed modulus, and NEXP lacks polynomial-size ACC; no general NP circuit lower bound or arbitrary proof-selector compiler follows. Our quadratic example even has linear ordinary circuits, emphasizing this distinction.
* Williams STOC 2025 [5]: for t(n)>=n, deterministic multitape time t is contained in deterministic space O(sqrt(t log t)), using the tree evaluation simulation. Shalunov [6] directly evaluates an explicitly supplied bounded-fan-in s-gate circuit in space O(sqrt(s log s)). Applied to the same deterministic verifier on its explicit witness input of length M+B, the first yields a separate space soft-O(N^(a/2)) when t dominates that input; the circuit version uses actual circuit size soft-O(N^a). Neither preserves the original time exponent in the stated theorem, nor guarantees low space for the assumed SAT solver at its query length. This cannot be combined with the fast checker to get simultaneous CM or time-space crossing. For the actual diagonal run, low-space simulation also does not give an indexed fast query or a short proof selector.
* New Sibgatullin-Williams ECCC Dec 9, 2026 [7] develops quasilinear RAM completeness and reductions computable quasilinearly on multitape TMs. This is relevant to charged indexed memory and RAM-hard source choices, not a free quasilinear RAM-to-TM simulation or a same-prefix semantic compression theorem. No newer valid theorem retrieved supplies that missing transfer. The Gram checker already uses ordinary sequential tapes and does not exploit free random access.

## 7. Reproducible finite checks

The following dependency-free JavaScript was executed in a V8 isolate. Counts: 65,808 nonempty left-row subsets total over r=1..4, maximum rectangle sizes 1,2,4,8 respectively; 124 quadratic/square evaluations; 41 balanced-cut induced-matching checks. These validate finite arithmetic and matching selection, NOT the asymptotic Razborov lemma, full source compiler or universal coverage. The Razborov PDF text was accessible but screenshot retrieval failed; Buss-Williams and Williams key pages were inspected visually.

```js
const pop=x=>{let c=0;for(;x;x&=x-1)c++;return c};
let results=[];
for(let r=1;r<=4;r++){
  let n=1<<r,all=(1<<n)-1;
  let rows=Array.from({length:n},(_,x)=>{
    let t=0;for(let y=0;y<n;y++)if(pop(x&y)%2)t|=1<<y;return t;
  });
  let max=0,checked=0;
  for(let mask=1;mask<=all;mask++){
    let a=all;for(let x=0;x<n;x++)if(mask>>x&1)a&=rows[x];
    max=Math.max(max,pop(mask)*pop(a));checked++;
  }
  if(max!==1<<(r-1))throw Error("rectangle");
  results.push({r,checked,max,ones:rows.reduce((s,x)=>s+pop(x),0)});
}
let sqChecks=0,graphChecks=0;
for(let m=2;m<=6;m++){
  let edges=[];
  for(let i=0;i<m;i++)for(let j=i+1;j<m;j++)if((i+j)%3!==0)edges.push([i,j]);
  for(let mask=0;mask<(1<<m);mask++){
    let direct=edges.reduce((s,[i,j])=>s+((mask>>i&1)*(mask>>j&1)),0);
    let acc=1,stored=Array(m).fill(0);
    for(let v=m-1;v>=0;v--){
      let bit=mask>>v&1;
      for(let [i,j] of edges)if(i===v&&j>v||j===v&&i>v)
        acc-=bit*stored[i===v?j:i];
      stored[v]=bit;
    }
    if(acc!==1-direct||acc*acc!==(1-direct)**2)throw Error("square");
    sqChecks++;
  }
  for(let cut=0;cut<(1<<m);cut++)if(pop(cut)===Math.floor(m/2)){
    let cross=edges.filter(([u,v])=>((cut>>u)^(cut>>v))&1);
    let pending=cross.slice(),chosen=[];
    let adjacent=(a,b)=>a===b||edges.some(([u,v])=>u===a&&v===b||u===b&&v===a);
    while(pending.length){
      let a=pending[0];chosen.push(a);
      pending=pending.filter(b=>!a.some(x=>b.some(y=>adjacent(x,y))));
    }
    for(let i=0;i<chosen.length;i++)for(let j=i+1;j<chosen.length;j++)
      if(chosen[i].some(x=>chosen[j].some(y=>adjacent(x,y))))throw Error("matching");
    graphChecks++;
  }
}
console.log({results,sqChecks,graphChecks});
```

## References

[1] A. Razborov. On the distributional complexity of disjointness. TCS 106 (1992), 385-390, Main Lemma. https://people.cs.uchicago.edu/~razborov/files/dis.pdf

[2] S. Buss and R. Williams. Limits on Alternation-Trading Proofs for Time-Space Lower Bounds. Computational Complexity 24 (2015), 533-600. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf

[3] R. Williams. Improving Exhaustive Search Implies Superpolynomial Lower Bounds. SIAM J. Comput. 42 (2013). https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf

[4] R. Williams. Nonuniform ACC Circuit Lower Bounds. JACM 61 (2014). https://doi.org/10.1145/2559903

[5] R. Williams. Simulating Time With Square-Root Space. STOC 2025. https://arxiv.org/abs/2502.17779

[6] Y. Shalunov. Improved Bounds on the Space Complexity of Circuit Evaluation. https://arxiv.org/abs/2504.20950

[7] D. Sibgatullin, R. Williams. Fine-Grained P-Completeness. ECCC TR26-366, Dec 9 2026. https://eccc.weizmann.ac.il/report/2026/366/

[8] O. Goldreich. Basic Facts about Expander Graphs, Theorem 6, explicit Margulis-Gabber-Galil construction. https://www.wisdom.weizmann.ac.il/~/oded/COL/expander.pdf

[9] V. Strassen. Gaussian elimination is not optimal. Numerische Mathematik 13 (1969). https://doi.org/10.1007/BF02165411

Independent mathematical review and native compiler testing are pending. Only this track's report is added; no other files, schedules or README entries are modified.
