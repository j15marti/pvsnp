# NFA-1: Nonnegative flow admission and exact integer Gram verification

December 11, 2026, 00:56:31 UTC (December 10 Pacific). Exact-admission track. Status: unconditional scoped deterministic authentication, alternative certificate representation, and exact fixed-order conversion counterexample. Conditional separation only. Independent review and complete native compiler implementation pending. P versus NP remains open.

## 1. Intake and target

Read current [README](../../../README.md) blob 34cc6a5fe4163e88aaf26ed83796e42d34008f7f, [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) blob 83d9ab875edd908e57046cff034268d967fc4842 (identical to actual [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), [SSSA-1](2026-12-10_235031Z_SEPARABLE_SUPPORT_SPAN_ADMISSION.md) blob 66ce6f85fb0185c783b10139669e4e6681a2ab4d, [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [RWB](../../time_indexing_agents/06_proof_integration/2026-12-10_reverse_weight_bridge_pairing.md), and [ADRA](../12_synthesis_audit/2026-12-11_0002Z_AFFINE_DUAL_RANK_ADMISSION.md) actual relevant passages. README also describes ITRA integer factor networks, OEI and SCR. NFA differs from ITRA's product of active/support functions: replace active-node authentication by conservation with a nonnegative slack. From SSSA retain the source-bound ranked labels and exact checking, but do not assume its GF(2) widths transfer to nonnegative integer weights.

Cross-read actual [UWI](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI's common hard input, wrapper's hereditary coverage, and range avoidance's paid escalation/space conditions are not established by this result. AXIOM-LOCAL is treated solely as the actual IHD source binding; no independent general reflection lemma is assumed. Earlier affine absorption motivates removing redundant joint factors, but nonnegativity cannot be obtained by treating mod-two cancellation as integer addition.

## 2. A source-bound proof using flow rather than active labels

Use PRMA's fixed-width canonical rank-clause labels v and finite support addresses e, including explicit parent labels p(e), q(e), pivot, or actual source clause ID, with canonical padding. The trusted 0/1 kernels K0,K1 are disjoint: legal original axiom or legal resolution with strictly lower-ranked parents. The designated goal g is the empty clause at a legal rank. All addresses have O_d(log N) bits for fixed clock d and fixed polynomial bounds on virtual labels. A common interleaved bit-position order lets each retained label, whether target or parent, inherit the same internal ordering. The local source accessor must actually compile to an explicit small matrix chain; this is supplied by PRMA's fixed-coordinate circuit encoding on the compact fixed-prefix source. For other sources charge compiler cost and width explicitly.

Guess two explicit layered matrix chains with nonnegative integer coefficients (including endpoints): J(v,e) and L(v). They encode nonnegative integer weights of selected supports and nonnegative integer slack, respectively. No Boolean range requirement; positive is selected. Entries have at most a fixed polylog(N) number of bits. Verify syntactically their dimensions, order and nonnegative entries. K0,K1 may use signed integer matrices implementing exact 0/1 functions, e.g. finite automata for constant local templates.

Define
    T = sum_(v,e) J(v,e),
    C = 2T+1,
    S(v) = sum_e J(v,e),
    D(v) = sum_(z,e) J(z,e) K1(z,e) ([p(e)=v]+[q(e)=v]).
The bracketed equalities need not be multiplied in: D is the sum of the two parent-label marginals of J K1, renamed to the target order. Demand counts both slots, even identical labels. Check
    sum_(v,e) J(v,e)(1-K0(v,e)-K1(v,e)) = 0,
    C S(v) = D(v)+[v=g]+L(v)      for every v.             (1)

Theorem NFA-1A. Every accepted packet proves UNSAT of the authentic source, and every finite ranked resolution refutation within the label/rank caps has some such packet (without a succinctness guarantee).

Proof. The first scalar equality is a sum of nonnegative integers since the authentic kernels are disjoint 0/1 predicates. Every positive-weight support is therefore legal. Equation (1) implies S(g)>0 and, for each parent used with positive weight, D(parent)>0 hence S(parent)>0. Induct on the rank of every node with S(v)>0. At least one positive-weight legal support exists, and if it is a resolution both parents have positive supply and smaller ranks. They are already consequences. A legal axiom is an actual source clause. Thus every positive-supply clause is entailed, in particular the empty clause. Invalid labels cannot carry positive supply because legal kernels vanish there. The argument handles arbitrary guessed weights, malformed packets (rejected), redundant supports, and duplicate parent slots. Nonnegative slack is mandatory.

For completeness, choose exactly one legal support of weight one for every node of a finite proof, zero elsewhere. If S(v)=0 then no proof uses v as a parent and v is not g, so D(v)+[v=g]=0. Otherwise D(v)+[v=g]<=2T+1=C and S(v)=1. Hence L(v)=C S(v)-D(v)-[v=g] is everywhere nonnegative. Both tables have finite nonnegative chains by binary tries with terminal weights. The weights and C have logarithmic bit lengths in the number of virtual records. Shared DAG reuse causes no exponential proof-tree weight blowup: slack absorbs the unused supply; the same C works at every node. This proves existence, not discovery or small chain width. For an L-step canonical Horn implication chain, choose its canonical ranked unit derivations with constant local inference templates and bounded parent-use count; J is a fixed carry/equality automaton and L is a finite sum of its constant many label types and endpoint exceptions with O(log L)-bit weights. Hence both widths are O(1) and the packet size is polylog(L), with compact source. This example does not imply coverage on D_d.

## 3. Exact deterministic integer identity verification

For any signed integer chain f(x)=u M_(1,x1)...M_(m,xm) v, define G_0=u^T u and
    G_j=M_(j,0)^T G_(j-1) M_(j,0)+M_(j,1)^T G_(j-1) M_(j,1).
Then v^T G_m v=sum_x f(x)^2, exactly, by induction on the prefix. Thus f is identically zero iff this integer is zero. This is not a randomized test or a parity check. Constant layers have one summand. Matrix entries may be negative in the residual; squaring over the integers handles cancellation. This Gram recurrence is standard weighted-automata algebra, not a priority claim; compare [1]. No existential span matrices are required.

The first equality and T are scalar sums obtained by replacing each binary layer by M0+M1. The second equality is an identity of a signed chain formed by direct sums, scalar multiplication, and parent/target marginalization. If the trusted kernels have maximum width K, J width W_J, slack width W_L, and goal equality width O(1), its maximum width is D_*=O(1+K W_J+W_L). No product of J and an independent active-label representation occurs. Forming J times a trusted kernel uses only a tensor product with K. Marginalizing any address field sums the eliminated layers and preserves width. Parent labels must retain the same bit order; no arbitrary reordering claimed.

For m=O_d(log N), all widths polynomial in N, entry bit lengths at most polylog(N), the total bits of every intermediate integer are polylog(N): each multiplication along a chain adds at most O(log D_* + entry bits) to logarithmic magnitude, summation over all 2^m addresses adds at most m, and the Gram recurrence doubles the path magnitude bound and sums over paths. The scalar C also has polylogarithmic bit length. Exact arithmetic, not arithmetic modulo a small prime, is essential.

With full packet size B and trusted kernel generation G, direct sum/tensor/marginal construction costs soft-O(B+G+m D_*^2) via tagged coefficient records, sequential merge-sort and scans as in SSSA. Explicit integer matrix products in the Gram recurrence cost soft-O(m D_*^(log_2 7)) via Strassen with depth-first contiguous quadrant frames, exact signed integer operations on polylog-bit values, and charged sequential copying. Recursion increases intermediate bit lengths by O(log D_*) per chain product; no hidden exponential coefficient length. Working scratch soft-O(D_*^2) bits at the N-exponent scale; allow soft-O(B+G+D_*^2) resident working space including the input witness and generated kernel. A conservative bound on simultaneous cumulative occupied-bit memory is soft-O(T_check*(B+G+D_*^2+M)), where M is actual source length. A deterministic multitape computation of time t gives a Boolean circuit of size O(t log t) with ordinary explicit input and uniform construction overhead; this is an upper bound on verifier circuits, not an unrestricted circuit lower bound. The fixed-source bit scans and all matrix entry accesses count. No model-independent information-transfer or CM lower bound follows.

Theorem NFA-1B. With fixed rational caps B+G<=N^b, W_J<=N^w, W_L<=N^l, K<=N^k (polylog factors allowed), the charged nondeterministic guess plus deterministic check on a compact binary source is soft-O(N^a) with
    a=max(b, (log_2 7) max(w+k,l)).
On an explicit N-bit source add the exponent 1. No second SAT call, universal challenge, or auxiliary span guess is needed. This is an alternative certificate format, not a width improvement for every SSSA packet. In comparison, SSSA clean selectors require exponent log_2(7)*(w+u+k) where u is its separate active width exponent. NFA substitutes max(w+k,l) for that sum. Equal illustrative exponents w=l=u=r, k=0 give a sufficient width budget r<(d-1)/(c log_2 7), versus r<(d-1)/(2c log_2 7) for SSSA clean selectors. At c=5,d=3 these are 0.14248 vs 0.07124; b must separately be below 0.4. Both comparisons are sufficient bounds, not lower bounds or coverage claims.

## 4. Diagonal implication and quantifiers

Fix ordinary multitape SAT exponent c>=1 under P=NP; choose integer d>=3 and fixed positive rational caps only afterward, with strict c*a<d-1 (allow arbitrary small fixed slack for logs). A compact-source verifier uses an ordinary binary descriptor (N,i), not an explicitly materialized N-bit string; hard timeouts are computed from N in binary. The clocked nondeterministic computation reduces to explicit SAT in quasi-linear time in its clock (Schnorr/Cook-Levin), with no free source lookup. Parsing the explicit fixed-prefix string and producing the compact descriptor costs soft-O(N). Thus one slowdown gives sound deterministic admission in time N^(max(1,c*a)+o(1)). Its enumeration index i* is fixed; on every sufficiently large N the diagonal D_d simulates it within N^(d-1) and negates, so soundness forces rejection of admission and acceptance of D_d on that prefix. A coverage statement for this actual source, every eventually accepting fixed prefix and infinitely many N, with a(d)=o(d) on unbounded d, would imply separation. Fixed d=3 and, for each c, suitable positive rational caps satisfying the displayed gap would also suffice. No uniform subpolynomial verifier is inferred. The same exact one-block scheme for PACD co-source yields an unconditional missed prefix when max(1,a)<d-1, even without NP=coNP; this is not a way to prove that coverage unconditionally, as it is already excluded. This distinction is important when choosing a target. The determinant/Gram algebra is ordinary source-bound; no argument shows that the needed coverage fails to relativize or algebrize.

## 5. Exact counterexamples and limits

A small modulus is unsafe. Authentic SAT formula consists only of x. Use source axiom x at rank 0, unsupported not-x at rank 0, and two legal resolution supports deriving empty at ranks 1 and 2 from these same parents. Both selected with weight one; goal at rank 2. J has three positive entries, C=7. D(x)=D(not-x)=2. S(x)=1, S(not-x)=0, S(empty at ranks 1,2)=1. The exact residual C S-D-goal at these nodes is (5,-2,7,6). If balances are checked modulo 2, nonnegative slack (1,0,1,0) passes although the formula is SAT. Signed slack (-2 on the unsupported parent) also passes if permitted. In contrast, the integer test rejects. Arbitrary cancellation cannot replace nonnegative support.

Theorem NFA-1C (fixed-order conversion challenge). For x,y in {0,1}^m, let f(x,y)=inner_product(x,y) modulo 2, viewed as a Boolean-valued function. In order x_1,...,x_m,y_1,...,y_m it has a GF(2) chain of width at most m+2: store x coordinates and a running dot-product accumulator plus constant; each y bit either adds its x coordinate or does nothing. Its integer/real evaluation matrix at the x|y cut has rank exactly 2^m-1. Indeed for each nonzero x the row is (1-chi_x)/2, where chi_x(y)=(-1)^(x dot y). The distinct characters including chi_0 are orthogonal over R, so the nonzero rows are independent, and the zero row vanishes. Every integer matrix chain representing exactly the same Boolean values factors this matrix through its cut dimension, so requires width >=2^m-1. Nonnegative chains are included. This does not prove a lower bound for nonnegative weights with only the same support, or after changing order (interleaved pairs are easy), and does not prove a lower bound for NFA coverage. It does prove that an arbitrary GF(2) clean-selector chain cannot be transferred at polynomial width in the same order merely by reinterpreting coefficients.

Challenge to completing the proof: jointly bound nonnegative support and slack widths on the real diagonal acceptance certificates, or find a different exact verifier that retains GF(2) widths without treating cancellations as positivity. In particular slack may encode hard demand information. Constant clause width and a small trusted kernel do not imply small W_J or W_L. One useful next experiment is to compute actual integer cut ranks of the support and slack predicates for the canonical gate-evaluation proof, then prune unnecessary derivations and test common-order compression. A rank measurement on finite samples cannot establish asymptotic coverage.

Factor pushing an algorithm into a forbidden region: the conditional deterministic admission crossing is max(1,c*a)<d-1 on explicit input scale N, using the same ordinary multitape implementation. A proof of coverage would contradict the diagonal time clock. The fixed-order rank counterexample only limits a representation conversion; it is not an unrestricted SAT time lower bound. Checkpoint CM inequalities cannot be added unless their model and same-execution assumptions hold for this verifier.

## 6. Mandatory Williams audit

* Buss-Williams [2], Lemma 7.12 and Theorems 9.17-9.18: for a fixed random-access DTISP SAT hypothesis (c,s), the exact proof-system refutation criterion is an achievable ABE (equivalently ABCD) triple (mu,nu,ell) with c*mu*s<1 and c*(c+ell*s)*nu/(c+s)<1. Subpolynomial-space alternation-trading ceiling is 2 cos(pi/7) approximately 1.80194; rigorous strict-gap uses c below that ceiling (do not infer all exponents). The NFA verifier does not produce a general SAT solver with a simultaneous time-space pair; its scratch bound is polynomial in chain widths on a source-dependent proof. Substituting its separate space or CM into the SAT hypothesis is invalid. No new achievable triple established.
* Williams [3], Thm 1.1: for all fixed k, a (co-nondeterministic or deterministic) Circuit-SAT algorithm on n inputs, n^k gates with time 2^n poly(n^k)/s(n), superpolynomial s, implies NEXP not contained in P/poly. Thm 1.2: fixed delta>0, time 2^((1-delta)n) poly(m) on general m-gate circuits implies an E^NP language requiring 2^(epsilon n) circuits for some epsilon>0. Under P=NP both algorithmic premises hold via explicit circuit-to-CNF encoding, but the circuit conclusions are compatible with collapse; a matching E or NEXP circuit upper bound is missing. ACC lower bound [4] is unconditional for NEXP against fixed-depth unbounded AND/OR/NOT/MOD_m circuits, and stronger than polynomial size, not unrestricted circuits. Matrix arithmetic does not supply a general ACC characterization or an all-input Circuit-SAT speedup.
* Williams STOC 2025 [5]: for time t(n)>=n, every deterministic multitape computation of time t is simulable in space O(sqrt(t log t)). Applied separately to a deterministic admission algorithm of time N^p, gives space N^(p/2+o(1)), not an algorithm simultaneously retaining time N^p. Shalunov CCC 2026 [6] evaluates explicit bounded-fan-in size-s circuits in O(sqrt(s log s)) space, yielding a slightly weaker TM time-space simulation via O(t log t) circuit size. Neither result guarantees fast indexing, cheap discovery, or an exact retained-epsilon time contraction. The original NFA implementation has the separately stated resident and cumulative-space bounds, not this optimized space simultaneously.
* Sibgatullin-Williams Dec 9 2026 [7] gives quasilinear P-completeness for random-access models with charged reductions. It is a relevant model warning, not a quasilinear arbitrary RAM simulation theorem on multitape machines. Do not import RAM indexing or CM measures for free. Retained-epsilon composition still requires a proof that for finite J stages the actual maximum of width/description/time exponents contracts uniformly with additive costs independent of d, before choosing sufficiently large fixed d. Neither integer positivity nor algebraic source inspection establishes nonrelativization/nonalgebrization.

## 7. Reproducible finite checks

Executed the following JavaScript in a fresh isolate: 144 legal support-weight cases, 24 accepted, no SAT false acceptances; 63 SAT cases pass if residuals are replaced by their least nonnegative mod-2 residues. 300 Gram recurrence checks against explicit Boolean-domain sum of squares, zero disagreements. Small integer arithmetic is exact in these finite ranges. This is not a native TM benchmark or full compiler test.

```js
let cases=0,accepted=0,falseAccept=0,modFalse=0;
for(let f=0;f<4;f++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)
for(let r=0;r<3;r++)for(let s=0;s<3;s++){
 if((a&&!(f&1))||(b&&!(f&2)))continue;
 let C=2*(a+b+r+s)+1;
 let v=[C*a-r-s,C*b-r-s,C*r,C*s-1];
 cases++;
 if(v.every(t=>t>=0)){accepted++;if(f!==3)falseAccept++;}
 if(f!==3&&v.some(t=>t<0))modFalse++;
}
let seed=123456;
function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
let checks=0;
for(let test=0;test<300;test++){
 let D=1+rnd(4),m=1+rnd(5),
 v=Array.from({length:D},()=>rnd(5)-2),
 u=Array.from({length:D},()=>rnd(5)-2),
 A=Array.from({length:m},()=>Array.from({length:2},
 ()=>Array.from({length:D},()=>Array.from({length:D},()=>rnd(5)-2))));
 let g=u.map(x=>u.map(y=>x*y));
 for(let pair of A){
  let h=g.map(row=>row.map(()=>0));
  for(let a of pair)for(let i=0;i<D;i++)for(let j=0;j<D;j++)
  for(let k=0;k<D;k++)for(let l=0;l<D;l++)
   h[i][j]+=a[k][i]*g[k][l]*a[l][j];
  g=h;
 }
 let z=0;
 for(let i=0;i<D;i++)for(let j=0;j<D;j++)z+=v[i]*g[i][j]*v[j];
 let brute=0;
 for(let x=0;x<2**m;x++){
  let p=u.slice();
  for(let j=0;j<m;j++){
   let a=A[j][(x>>j)&1];
   p=v.map((_,k)=>p.reduce((s,t,i)=>s+t*a[i][k],0));
  }
  let h=p.reduce((s,t,i)=>s+t*v[i],0);brute+=h*h;
 }
 if(z!==brute)throw Error("gram");checks++;
}
console.log({cases,accepted,falseAccept,modFalse,checks});
```

## References

[1] Tzeng, A Polynomial-Time Algorithm for the Equivalence of Probabilistic Automata, SIAM J. Comput. 1992, https://doi.org/10.1137/0221017. Standard weighted equivalence context; the finite-length Gram argument above is self-contained.
[2] Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Comput. Complexity 2015, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf (Lemma 7.12 and Thms 9.17-18 checked).
[3] Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, SIAM J. Comput. 2013, https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf (Thms 1.1-1.2).
[4] Williams, Nonuniform ACC Circuit Lower Bounds, JACM 2014, https://doi.org/10.1145/2559903.
[5] Williams, Simulating Time With Square-Root Space, STOC 2025, https://arxiv.org/abs/2502.17779.
[6] Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, https://doi.org/10.4230/LIPIcs.CCC.2026.3.
[7] Sibgatullin and Williams, Fine-Grained P-Completeness, ECCC TR26-366, Dec 9 2026, https://eccc.weizmann.ac.il/report/2026/366/.
[8] Strassen, Gaussian elimination is not optimal, 1969, https://doi.org/10.1007/BF02165411. Charged multitape layout follows the explicit recurrence in SSSA, not a claim of unit-cost random access.

No changes to README, other tracks or schedules. No unconditional separation.