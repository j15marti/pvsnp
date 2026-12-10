# PCRA-1: parity-contracted relational admission without explicit pairing or universal checking

**2026-12-10, 21:53 UTC, exact-admission track.** Status: unconditional scoped exact deterministic verifier for a succinct Boolean-quotient Nullstellensatz coefficient selector, conditional one-SAT-slowdown criterion for the deterministic diagonal, and an unconditional degree barrier for a locally accessible Horn path. This is an application of matrix-product marginalization, not a priority claim for algebraic proof systems. P versus NP remains open.

## 1. Source intake and objective

Retrieved the current [root README](../../../README.md) (blob c325dd6fb86699a06ab3e7ac1dacaf35737d9a72), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842), [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f) and [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f). Read actual relevant passages from [PMR-1](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [HRI-1](../../time_indexing_agents/03_algebraic_certificates/2026-12-10_2031Z_rank_indexed_horn_refutation.md), [CRF-1](../../time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md), [EPD-1](../12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), [RMA-1](../12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md), [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), [RIDC-2](../08_robust_algebraic/2026-12-10_1126PT_RIDC_CODE_DISTANCE_AND_BRANCHING_WIDTH.md), our [EDA-1](2026-12-10_1952Z_EXACT_DEGREE_ADMISSION_AND_SUBCUBE_BARRIER.md) and [LSA-1](2026-12-10_2056Z_LINEAR_SPAN_ADMISSION_AND_RELATIONAL_BARRIER.md). PMR verifies cancellation by a guessed pairing and a universal occurrence challenge; HRI gives a different well-founded Horn route. RMA uses a gap premise and two-block conversion; here soundness is exact without a gap. FCIC-SU exposes E-wide circuit easiness in full-value indexing.

Cross-read actual [pnp IHD](https://github.com/j15marti/pnp/blob/d8767b01f52bdaa406ff45a2102207f5d71c5fb2/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex), [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and retrieved [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). The AXIOM-LOCAL search again recovered the IHD source but not a distinct theorem document. UWI and the wrapper's missing all-input pivot coverage are not assumed solved. No changes to root README or other tracks.

The new question is whether the actual coefficient cancellation in PMR can be contracted exactly, rather than checked by an extra universal quantifier or an explicitly guessed matching. The answer is yes for a common-order weighted matrix-chain coefficient selector and a trusted small-width multiplication kernel. This does not require reconstructing history values.

## 2. Exact contraction lemma

Work over GF(2). A Boolean-domain weighted ordered matrix chain has initial row u, final column v, and two matrices A_{j,0}, A_{j,1} for each address bit in a fixed order. It evaluates to u product_j A_{j,x_j} v. All matrices are explicit finite binary encodings. Pad widths or use rectangular layers with checked dimensions.

**Lemma 1 (parity marginalization).** For any subset E of the address bits, the function on the surviving bits

    g(y) = XOR_{z in {0,1}^E} f(y,z)

has a matrix chain of the same width, obtained by substituting A_{j,0}+A_{j,1} at eliminated positions (the same matrix independent of the surviving assignment), then multiplying through constant layers if desired. This holds for arbitrary interleavings of retained and eliminated bits.

Proof: matrix multiplication distributes over addition. Expanding the product of sums selects exactly one assignment to every eliminated bit, including independent duplicate terms, whose parity is correctly taken. No enumeration of those assignments is necessary. QED.

If two chains have the same variable order after inserting identity layers, their pointwise product is their tensor-product chain; width multiplies. Sum uses a direct sum. Test any resulting chain for identically zero by propagating the span of reachable rows as in LSA-1: at each layer multiply each basis row by both possible matrices and take a basis of the span; at a fixed layer multiply once. Test final orthogonality to v. This is exact Boolean-domain white-box testing, not a probabilistic test of a formal polynomial. See Raz-Shpilka and Forbes [1,2]. Do not infer general arithmetic circuit PIT, arbitrary-order closure, or derandomization. The 2026 Andrews et al. closure limitations [3] make that distinction particularly important.

## 3. Coefficient selectors: no mate addresses and no virtual record cap

Let F_s be the authentic CNF generated from compact source s=(N,i) for a fixed ordinary deterministic multitape machine and padded horizon H=C(N+1)^d, with the final **rejecting** rather than accepting state imposed. PMR-1A's head-marker/scan-field local tableau construction works with either terminal polarity. Thus F_s SAT iff the actual computation rejects, and F_s UNSAT iff it accepts. Use a constant-width h source CNF of polynomially many virtual sites. Explicit expansion can be quadratic in H; it is never constructed here. All input symbols are available by comparing the binary cell index with i and N. The source transition table and site-indexing rules are fixed, not guessed.

Let R = GF(2)[X_1,...,X_n]/(X_j^2-X_j). For each actual clause C_i, let f_i be its falsification polynomial, the product of X_j for negative literals and (1+X_j) for positive literals. Expand into at most 2^h raw monomial occurrences T_{i,r}, with inactive slots for nonexistent terms. Repeated equal terms are counted separately. Tautological padding may be declared inactive by the trusted source; alternatively its raw terms cancel in R. No prover chooses the clauses, their signs, or the expanded labels.

Use padded sorted lists for monomials. A label S is an increasing list of up to k distinct genuine variable identifiers followed by a reserved zero sentinel; U is similarly a list of up to k+h. Validity requires exactly this canonical encoding, legal ids, and no nonzero item after a sentinel. The empty list has its unique all-zero encoding. Clause ids and variable ids are fixed binary tuples (site type, time, tape, cell, field, finite local pattern where applicable). Reserve a non-variable tag for zero. Use a canonical finite encoding with polynomially many legal ids; invalid encodings are permitted as inputs but contribute zero.

The certificate is a common-order weighted matrix chain Z(i,S) over GF(2), whose output chooses the coefficient of X_S f_i. It does not need to be a sparse list of active records. Invalid i,S are ignored by the trusted kernel. Define one fixed kernel per raw term slot r:

    K_r(i,S,U) = 1 iff (i,S,U) are legal, the slot r is active,
                    and U is the canonical union of S and T_{i,r}.

Then the Boolean function

    C(U) = XOR_{r} XOR_{i,S} Z(i,S) K_r(i,S,U)

is the coefficient vector of

    P = sum_{legal i,S} Z(i,S) X_S f_i    in R.

**Theorem PCRA-1.** If the trusted kernels K_r have common-order explicit matrix-chain width at most R_K, checking the exact identity P=1 is deterministic in time polynomial in the certificate bit length B, the kernel construction length/time, the width W R_K of the product chains, and the total bit-address length m. No universal challenge, mate function, or enumeration of the virtual multipliers is needed. An accepting check is sound for UNSAT of F_s for every guessed selector, including malformed or deliberately fraudulent candidates (malformed encodings reject).

Proof: tensor Z with each kernel and marginalize the i,S bits by Lemma 1. Sum over the constant 2^h slots by direct sum. Subtract (over GF(2), add) the width-one indicator for the unique all-zero U. Apply the reachable-span zero test on all U encodings, including invalid ones. Square-free monomials are a basis of R as functions on the Boolean cube, by Möbius inversion; hence the zero test is equivalent to P=1 in R. Every satisfying assignment of F_s would make all f_i vanish, contradicting P=1. Conversely, any refutation with multiplier degree at most k whose coefficient selector fits this class passes. This converse does not assert the existence of a small selector or a low-degree refutation. QED.

This handles even superpolynomially many *implicit* multipliers: the address length is O_d((k+h+1) log(N+2)), not the total number of possible lists. For k=o(log N) this is polylogarithmic, but the count of possible lists can exceed every polynomial in N. It is not charged as a free explicit table; the explicit chain description and contraction cost are charged. This extends PMR's interface rather than verifying a PMR mate function by arbitrary composition. It does not handle general IPS circuits or arbitrary unbounded multiplier degree.

## 4. Build the multiplication kernel for the actual local tableau

Here is a sufficient fixed order with an explicit kernel-width bound. Pad each identifier component to a known binary width. Align the component types (time with time, cell with cell, etc.) across all input tuples and across all monomial list slots, then read bits least-significant-first within each component, interleaved across the tuples for each bit position. Constant-size tags may be processed first or last with fixed finite state. If a source template needs a comparison between two differently named numeric fields, align those fields at the same bit position too, using padding; equivalently use one pass over bit positions across every numeric subfield. The restriction of this order to i,S is prescribed for Z, not freely optimized independently.

The local CNF source has a constant number of templates. A fixed template determines each literal variable id from the clause site by copying coordinates, adding or subtracting one, or using fixed fields; shared control/scan fields omit cell coordinates. Boundary, initial and terminal guards are tests of equality, inequality, and fixed offsets. This is precisely the source description in PMR-1A. For fixed (N,i), H, and known bounds, the needed comparison, equality, and +/-1 checks are constant-state per binary component: carry/borrow or the last differing bit suffices. Initial symbols are tested against the compact prefix using the same comparisons. Finite tags and pattern cases are checked explicitly. Thus equality of a list slot with an authentic term variable can be checked without materializing its identifier. The machine and its templates determine all these operations.

A naive set-union checker keeps O((k+h)^2) comparison flags. A sharper bound uses the sorted lists. Fix the actual nonzero lengths l_S<=k and l_U<=k+h, with l_U-l_S between 0 and h. Guess in the *construction*, not in the certificate, a strictly increasing injection of the S positions into U and a U position for every one of at most h term variables. There are at most

    (k+h+1)^2 * (k+h+1)^h * (k+h+1)^h

such cases up to fixed factors. In each case check sortedness and padding, each specified equality, legal identifier bounds, and that every U position is hit by either the injection or a term variable. The last test is on the fixed case description, not the input. For legal sorted U there is at most one matching position for any identifier; hence for every legal triple with the desired union, exactly one case succeeds. The cases can be added over GF(2) (no accidental cancellation from multiple successful witnesses). Repeated variables in a raw term cause repeated references to the same unique position, which is harmless. There are O_h(k+1) pairwise equalities/comparisons and padding/bound checks in any one case. Each uses constant-state per bit, so their synchronized product is a deterministic Boolean OBDD of width 2^{O_h(k+1)}. Adding the polynomially many disjoint cases gives

    R_K <= (k+h+1)^{O(h+1)} 2^{O_h(k+1)}.

Constants can depend on the fixed ordinary source and clause width. This is a source-specific finite-state construction, not a general result about arbitrary clause accessors. Enumerate the cases and all their finite product states/layers, generate transitions by the explicit rules, and convert to dense one-hot binary matrices. With m=O_d((k+h+1)log N), the kernel description and generation costs are polynomial in m,R_K. In particular they are subpolynomial in N when k=o(log N). The proof does not permit arbitrary nonlinear address substitutions or mixed variable orders.

For fixed integer k, the kernel has constant width (up to source constants) and O(log N) layers. This also applies to row-addressed bounded-arity affine CSPs whose variable-address and polarity relations satisfy the same local-coordinate condition.

## 5. Charged admission and diagonal consequence

Use a fixed-tape ordinary bit-time checker. Let B bound the explicitly guessed selector bits and W its width. Let D=O_h(W R_K+1) be a bound after summing the constant number of product chains and adding the empty-label indicator. For fixed d, model the following conservative implementation: construct each explicit product matrix entry by scanning the selector if needed; obtain kernel entries by enumerating the checked product-state transition table or evaluating the fixed per-entry rules. Materialize each layer and propagate row bases with sequential scans and elementary GF(2) elimination. For polynomially bounded m and kernel state labels in log N, a safe bound is

    V <= poly(m+log(B+R_K+2)) * [(B+1)(D+1)^2 + (D+1)^4],

allowing fixed source factors. Dense kernel generation costs fit the fourth-power bound: for each layer enumerate state pairs, compute the next state from the case rules in poly(m) time, and write the corresponding entry. Direct sum and tensor dimensions are checked before expansion. Store no expanded tableau, multiplier list, or query tape with uncharged contents. Reading all guessed bits is included. This bound can be relaxed to any fixed larger polynomial if a particular implementation needs additional scans, without changing the subpolynomial criterion below.

With fixed rational bounds b,w>0 and k<=floor(delta log_2 N) for a fixed rational delta>0, choose a fixed constant C_K such that R_K<=N^{C_K delta+o(1)} (absorb the polynomial in k). Then

    a = max(b+2w+2 C_K delta, 4w+4 C_K delta)

is a sufficient compact-source verification exponent, with positive fixed slack for implementation and rounding. Space and bit-moves are at most the actually charged time (or the explicit stored bit bound where lower); bit-footprint cumulative memory is at most O(V^2) for a serial checker, not a separately proved lower bound. The compiler scans each source input once outside the succinct test to validate its fixed-prefix form and recover N,i. Proof construction can be arbitrarily expensive because existence is existentially guessed; all checking and reading are paid. There is no claimed free circuit move, message, or advice.

Assume P=NP and fix a model-matched slowdown exponent c>=1. Schnorr's quasilinear multitape SAT completeness [5] allows an ordinary fixed nondeterministic verifier with a polynomial N-clock to be compiled to SAT at cost N^{a+o(1)}, using a unary clock input if needed and positive slack. Equivalently the fixed unary-clock NP language supplies a single finite polynomial slowdown gamma under P=NP, independently of a, even on the compact binary (N,i). Thus exact selector admission after the explicit input scan has deterministic time N^{max(1,c a)+o(1)} on the stated SAT model. It accepts only actual D_d acceptance because F_s is the rejection tableau, not the acceptance tableau. This uses **one** SAT slowdown. Do not apply the same deterministic-decider argument to the complementary nondeterministic C_d with only NP=coNP: there, single-block deterministic certification of its own diagonal refutation is already subject to unconditional nondeterministic self-exclusion (PACD).

For any fixed d>=3, any such parameters satisfying

    max(1,c a) < d-1

give an eventual accepting self-prefix of D_d for which no certificate within these caps can pass at any sufficiently large N. The argument is identical to IHD's sound partial-admission diagonal, with only one slowdown. Explicit compact source cost occurs once. In particular, for D_3:

**PCRA-FCIC (open sufficient contract):** for every eventually accepting fixed-prefix family, infinitely often there is a valid refutation selector of its authentic rejection tableau with B,W=N^{o(1)} and k=o(log N) simultaneously along that sequence. Then P!=NP. First fix c, choose fixed positive rational b,w,delta and slack so ca<2, build one verifier and its self-prefix, and only then invoke the infinitely-often coverage on that prefix. No computation with an unknown o(1) clock, exchange of quantifiers, or uniform selector discovery is needed. For arbitrarily large fixed d a corresponding jointly sublinear-in-d exponent condition suffices. No general coverage is proved.

## 6. Constructive relational success, and an unconditional degree barrier

**Success on an odd parity cycle.** Let L>=3 and impose x_{j-1}+x_j=q_j over GF(2) at each cycle vertex, with XOR_j q_j=1. Encode every row by the two width-two clauses forbidding its two violating patterns. For each row, the sum of its two falsification polynomials is exactly x_{j-1}+x_j+q_j as a Boolean-quotient polynomial (both sides agree on all assignments). Summing all rows cancels every variable twice and leaves 1. Choose every source clause coefficient one and k=0. The selector is constant width one; validity and wraparound of neighbor ids are in the fixed kernel. Hence a binary-length locally generated cycle with one odd charge has a polylogarithmic deterministic checker without listing or pairing its clauses. Every row is indispensable to a deletion-only refutation: delete any row and solve along the resulting path. In fact each individual clause is indispensable, by selecting the global flip of the unique path solution class to match that removed forbidden pattern. This is a compact exact relational certificate even with an arbitrarily large necessary UNSAT core. More generally a succinct row-weight selector for bounded-width affine contradictions gives the same type of checker. The construction does not require every underlying tape value.

**Barrier on a path.** Consider the locally accessible, width-two Horn contradiction F_L on variables x_1,...,x_L:

    x_1, (not x_j or x_{j+1}) for 1<=j<L, not x_L.

The quotient axioms are 1+x_1, x_j(1+x_{j+1}), x_L. This is a genuine easy UNSAT source with a linear Horn derivation. Suppose a Nullstellensatz multiplier selector of degree k exists, with no restriction on its width or description size. Represent square-free monomials by subsets of [L]. A nonzero multiple X_S(1+x_1) or X_S x_j(1+x_{j+1}) is the sum of two distinct subsets differing by the addition/removal of the relevant vertex. For an internal vertex its predecessor is present in both subsets. Both endpoints have size <=k+2. A sink multiple X_S x_L is a single monomial containing L. The selected pair terms therefore give edges of the reversible-pebbling graph with space k+2; selected sink terms give singletons. If the sum is the empty monomial, the component containing the empty set must contain at least one sink singleton (apply the GF(2) linear functional that sums coefficients of all monomials in this component). Thus a reversible pebbling with at most k+2 pebbles reaches vertex L.

For completeness the path bound is elementary. With s pebbles every reachable vertex has index at most 2^s-1 (1-based). Induct on s, s=0 trivial. In any nonempty reachable configuration let l be the least occupied vertex. Reverse its reaching sequence until l is first removed. If l>1, before that removal vertex l-1 must be pebbled; projecting the reverse sequence to vertices below l starts empty and uses at most s-1 pebbles since l is present. The induction bound gives l-1<=2^{s-1}-1, so l<=2^{s-1}; this also holds when l=1. Now take any forward sequence from empty and project to vertices strictly above 2^{s-1}. Each nonempty configuration has a pebble below or at 2^{s-1}; hence the projection uses at most s-1 pebbles. Treat its first vertex as freely togglable, which only relaxes legality. Applying induction to the shifted path bounds its largest index by 2^{s-1}+(2^{s-1}-1). QED.

Consequently

    k >= ceil(log_2(L+1))-2.

This lower bound applies directly in the Boolean quotient, even if arbitrary cancellation of raw high-degree terms would otherwise be suspected to evade the usual formal degree convention. It is consistent with the exact Nullstellensatz/reversible-pebbling correspondence of de Rezende et al. [4]. It is not a new general proof complexity lower bound. For L=floor(N^eta) and fixed eta>0, every such selector needs k>=eta log_2 N-O(1), so no sublogarithmic degree selector exists, regardless of how compressed its coefficient indexing is. Increasing allowed width cannot fix this. The Horn rank certificate of HRI-1 escapes this restriction, demonstrating that the obstruction is to this certificate format and not semantic acceptance itself.

This is a counterexample to a **universal** low-degree PCRA promise for local CNFs, not to PCRA-FCIC specifically on the exact deterministic diagonal's rejection tableau. Padding or adding clauses can change Nullstellensatz complexity. No reduction preserving the degree lower bound to that particular tableau is established. Conversely, fast Horn propagation on the path does not prove coverage of the general diagonal.

## 7. Hostile controls and finite tests

Executed the following deterministic JavaScript test (Node-compatible). It compares matrix marginalization with literal summation over all assignments on 250 random small chains and the exact quotient multiplier span with reversible-edge-component connectivity for every n=1,...,9 and k=0,...,n. Results: 4,364 projected evaluations and 54 path cases, no discrepancies. Minimum multiplier degrees for n=1,...,9 were 0,1,1,1,1,2,2,2,2; these are finite exact computations, not an extrapolated asymptotic formula. The finite tests do not implement the actual D_d source or full kernel compiler.

```js
let seed=0x41b4a9;
const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed>>>31};
const vecMul=(v,A)=>A[0].map((_,j)=>v.reduce((s,x,i)=>s^(x&A[i][j]),0));
const matSum=(A,B)=>A.map((r,i)=>r.map((x,j)=>x^B[i][j]));
let projections=0;
for(let trial=0;trial<250;trial++){
 const m=7,w=3,u=Array.from({length:w},rnd),v=Array.from({length:w},rnd),
 A=Array.from({length:m},()=>Array.from({length:2},()=>Array.from({length:w},()=>Array.from({length:w},rnd)))),
 elim=Array.from({length:m},rnd);
 const evaluate=(x,project)=>{let s=u;for(let j=0;j<m;j++)s=vecMul(s,project&&elim[j]?matSum(A[j][0],A[j][1]):A[j][(x>>j)&1]);return s.reduce((z,a,i)=>z^(a&v[i]),0)};
 let mask=elim.reduce((z,a,i)=>z|(a<<i),0);
 for(let y=0;y<1<<m;y++)if(!(y&mask)){let z=0;for(let x=0;x<1<<m;x++)if((x&~mask)===y)z^=evaluate(x,false);if(z!==evaluate(y,true))throw Error("projection");projections++}
}
let cases=0;const results=[];
const pc=x=>{let c=0;while(x){x&=x-1;c++}return c};
for(let n=1;n<=9;n++){let min=null;for(let k=0;k<=n;k++){
 const basis=new Map(),rows=[];
 const add=r=>{while(r){let p=r.toString(2).length-1;if(basis.has(p))r^=basis.get(p);else{basis.set(p,r);return}}};
 for(let S=0;S<(1<<n);S++)if(pc(S)<=k){
   for(let j=0;j<n;j++){let A=S|(j===0?0:1<<(j-1)),B=A|(1<<j);let row=(1n<<BigInt(A))^(1n<<BigInt(B));if(row)rows.push([A,B]);add(row)}
   let B=S|(1<<(n-1));rows.push([B,-1]);add(1n<<BigInt(B))
 }
 let r=1n;while(r){let p=r.toString(2).length-1;if(!basis.has(p))break;r^=basis.get(p)}
 const adj=new Map();for(const [a,b] of rows)if(b>=0){if(!adj.has(a))adj.set(a,[]);if(!adj.has(b))adj.set(b,[]);adj.get(a).push(b);adj.get(b).push(a)}
 const seen=new Set([0]),queue=[0];for(let h=0;h<queue.length;h++)for(const b of adj.get(queue[h])??[])if(!seen.has(b)){seen.add(b);queue.push(b)}
 const reach=rows.some(([a,b])=>b===-1&&seen.has(a));if(reach!==(r===0n))throw Error("path");if(reach&&n>2**(k+2)-1)throw Error("lower");cases++
 }results.push([n,min]);}
console.log({projections,pathCases:cases,minMultiplierDegree:results});
```

Hostile audit: the certificate has no ability to alter source topology; invalid labels contribute zero and do not introduce invented axioms; constant-polynomial testing is a complete coefficient-vector test, not a scalar parity of all coefficients; the retained U bits are not marginalized. In particular replacing the entire identity with a single parity bit would admit fraudulent refutations. Source term unions use canonical labels, so duplicate raw terms cancel only when they actually denote the same monomial. The bound requires the trusted kernel and Z in a synchronized order; the mixed-order coNP-hardness in LSA-1 is not bypassed. No error tolerance, sampling, cryptographic binding, free index acquisition, or ETH/SETH is used. The whole proof may fail to carry over to arbitrary oracle transitions; that is not itself a demonstration of nonrelativization or nonalgebrization sufficient for a separation.

## 8. Next concrete target

Combine a bounded-degree selector contraction for local *modules* with HRI-style well-founded relational proof composition, so large-degree global Nullstellensatz expansions need not be present. For a fixed ordinary source, design a source-bound family of local implications with auxiliary derived clauses; authenticate every implication through synchronized selector marginalization and prove global validity by an explicit well-founded rank rule. The real remaining obligation is a jointly succinct representation of the derivation graph, rank, and all local kernels on the eventual accepting diagonal families. Simply assuming the resulting inference-DAG has a small index reproduces IHD. In particular test whether arbitrary derived clauses have small addressed kernels without forcing hard truth tables or a large accumulated degree. A proof that all such sources have subcritical certificates is not available. No general PIT derandomization or unrestricted resource lower bound follows.

## References

1. R. Raz and A. Shpilka, Deterministic polynomial identity testing in non-commutative models, Computational Complexity 14 (2005), 1-19. [Author copy](https://www.cs.tau.ac.il/~shpilka/publications/RazShpilka_PIT.pdf).
2. M. Forbes, Polynomial identity testing of read-once oblivious algebraic branching programs, MIT thesis (2014). [MIT repository](https://dspace.mit.edu/entities/publication/fff8e7ac-8c52-479b-98fc-c0f0115d8488). White-box testing is distinct from the quasi-polynomial black-box hitting sets.
3. R. Andrews et al., On Closure Properties of Read-Once Oblivious Algebraic Branching Programs, ITCS 2026, Article 9. [DOI](https://doi.org/10.4230/LIPIcs.ITCS.2026.9). Non-closure under factoring, powering, and certain symmetric operations is not non-closure under the particular same-order marginalization proved here.
4. S. F. de Rezende, O. Meir, J. Nordstrom, R. Robere, Nullstellensatz Size-Degree Trade-offs from Reversible Pebbling, CCC 2019 / journal version. [ECCC TR20-001 rev. 2](https://eccc.weizmann.ac.il/report/2020/001/). We explicitly prove the weaker path lower bound in the Boolean quotient convention.
5. C. P. Schnorr, Satisfiability Is Quasilinear Complete in NQL, JACM 25 (1978), 136-145. [DOI](https://doi.org/10.1145/322047.322060).
6. J. Grochow and T. Pitassi, Circuit Complexity, Proof Complexity, and Polynomial Identity Testing: The Ideal Proof System, JACM 65 (2018), Article 37. [arXiv](https://arxiv.org/abs/1404.3820).
7. J. Grochow, Polynomial Identity Testing and the Ideal Proof System: PIT is in NP if and only if IPS can be p-simulated by a Cook-Reckhow proof system (2023 preprint). [arXiv](https://arxiv.org/abs/2306.02184). The present restriction does not assert such a simulation for all IPS proofs.

**Release status:** mathematical derivation, finite independent-operation controls, not a machine-checked proof of the general theorem; no independent external referee. P versus NP OPEN.
