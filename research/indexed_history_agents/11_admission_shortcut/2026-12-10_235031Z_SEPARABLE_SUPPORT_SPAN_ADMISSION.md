# SSSA-1: separable support and certified span admission

December 10, 2026, 23:50:31 UTC. Exact admission track. Status: scoped exact deterministic verifier, strict improvement of the proved upper bound for the original PRMA certificate family, a sharper bound for a stronger selector format, and a concrete fraudulent-support counterexample. Conditional diagonal implication only. Independent review pending. P versus NP remains open.

## 1. Source intake and chosen direction

Retrieved current [README](../../../README.md) blob 62b37582af16b10b83dd38540a8797029419c663, [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) 83d9ab875edd908e57046cff034268d967fc4842 (identical to [pnp source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) 9adda406d3e199c095258ccfcbb69630498dfd5f, [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) 5ca88c6ea5ae1b86ac5105be2a741a54d194249f, and actual [PRMA-1](2026-12-10_2252Z_PARITY_RANKED_MODULAR_ADMISSION.md). Reviewed source passages for ITRA (integer factor networks), [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [ASL](../../time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md), [SCR](../12_synthesis_audit/2026-12-10_2303Z_SAMPLED_CORE_REFUTATION.md), and README's RWB indexed extension-rule pairing; actual commits [MSG](https://github.com/j15marti/pvsnp/commit/5c70bfadca7d5616287e5bf48219ef372b921f72), [RFS](https://github.com/j15marti/pvsnp/commit/9c06fc40f44850888de4becbda7f215b92cbe5c8), [HAT](https://github.com/j15marti/pvsnp/commit/38c307c82d2fc893c55ce7aab752869cfbccf118) (relevant source excerpts, not independent validation of entire reports). MSG addresses linear switching, whereas this note addresses universal checking of ranked refutations without enumerating labels.

Cross-read actual [UWI](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [double wrapper](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex), with their separate common-input and cost-transfer requirements. AXIOM-LOCAL is discussed in the actual IHD manuscript; prior keyword retrieval found no independent standalone theorem. No unidentified reflection theorem imported. Also used actual earlier [affine absorption](https://github.com/j15marti/pnp/blob/main/research/constructive-shared-hubs/2026-11-24_2156_hybrid_dp_affine_absorption.md), [GF2 matrix replay](https://github.com/j15marti/pnp/blob/main/research/coordination/2026-11-03_0603_LSPV4_GF2_MATRIX_POWER_REPLAY361_HANDOFF.md), and [affine rank cancellation](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-06_1730Z_PQB_M49_AFFINE_RANK_CANCELLATION.md). These motivate removing redundant joint tensor factors, not free compression. UWI requires a common hard input; the wrapper's all-input contraction and the range/Levin acquisition transfer are still missing. No free lookup.

The immediate target is the one-SAT-slowdown deterministic source route (PRMA), with a secondary audit of CO-SACL/PACD. A full-value IDC/FCIC/RIDC theorem would have stronger E-wide circuit-easiness consequences and is not assumed. The user's earlier GF(2) review suggested exact cut rank. Here the new improvement is on the verification side even without any new coverage assumption for the original PRMA representation.

## 2. Exact inductive span witnesses for zero matrix chains

Let f(x)=u M_(1,x1)...M_(m,xm) v over GF(2), with a fixed bit order and explicit matrices. Constant layers are permitted, as after parity marginalization. Pad rectangular layer dimensions with zeros to maximum D, then pad to a power of two at most 2D for multiplication. No field operations have growing numerical bit lengths.

Theorem SSSA-1A (unconditional). The identity f=0 on the entire Boolean domain has an existential certificate of O((m+1)D^2) bits and a deterministic verifier taking soft-O(B+(m+1)D^omega0) ordinary multitape bit time, where B is the encoded explicit chain length, omega0=log_2 7. For a collection of a fixed number of chains use their largest D and charge all input and auxiliary bits. No oracle or randomized identity test.

Certificate: matrices S_0,...,S_m of size D by D and coefficient matrices C_(j,b) of the same size, one for each legal layer symbol. Require S_0 to be the fixed matrix with first row u and all other rows zero. Check, exactly,

    S_(j-1) M_(j,b) = C_(j,b) S_j      for every j,b,
    S_m v = 0.

These are ordinary matrix equalities, not statements of claimed rank or guessed pivot correctness. No independent-basis promise is needed.

Soundness: the row span of S_0 contains u. For each layer, the checked identities imply every row in span(S_(j-1)) maps into span(S_j) for each legal symbol. Inductively every reachable row lies in span(S_m), which is orthogonal to v. This holds for every guessed matrix tuple, including deficient rank, dependent rows, and malformed attempts (malformed encodings rejected before algebra). Completeness: choose an actual reachable-span basis at every layer, padded by zero rows. Every row of S_(j-1) M_(j,b) has a representation in the next basis, so some C_(j,b) exists. Thus the auxiliary existential witness neither weakens nor strengthens the zero identity. The witness need not be acquired by the deterministic verifier.

Charged implementation: read and validate exact lengths, binary dimensions and clock caps. For square matrices over GF(2), use Strassen's seven recursive products [1], where subtraction is addition. Store recursively laid-out quadrants in sequential blocks. A fixed number of tapes suffices: a depth-first stack has the parent inputs, partial output and scratch in a contiguous frame; scanning/copying quadrants, pushing one child, and adding its returned product to the appropriate output quadrants costs soft-O(D^2) per frame at that dimension. Seek only within the top frame and its immediate child, not from the bottom of the full stack at each leaf. Recurrence T(D)<=7T(D/2)+soft-O(D^2) gives soft-O(D^omega0); stack storage is a geometric sum soft-O(D^2). Converting from row-major to quadrant order, if needed, uses explicit address-tagged records, sequential merge sort and stripping tags, costing soft-O(D^2). Comparisons, scans and rewinds are charged; no arbitrary-memory unit-cost primitive. Read the O(mD^2) auxiliary bits, process successive layers with sequentially laid-out matrices (duplicate adjacent frames by copying if needed). The zero identity test may also be performed deterministically without added certificates by ordinary sequential Gaussian elimination in soft-O(m D^3+B), so this note gives two legitimate upper bounds. It does not assert optimality. The span method is related to standard weighted automata/structured ABP identity testing [2]; the contribution is the explicit certificate and charged exponent transfer.

## 3. Sharpen PRMA without changing its certificate coverage

Use PRMA's canonical node v=(rank,clause), legal supports e, active indicator A(v), selector J(v,e), and trusted disjoint kernels K0 and K1. K0 means an authentic source axiom; K1 means a genuine resolution inference with two strictly lower-rank canonical parents. All predicates use the common interleaved address order. The old identity is

    A(v) = XOR_e J(v,e) [K0(v,e)+K1(v,e)A(p(e))A(q(e))].

Together with a marked final empty clause this proves UNSAT of the true source: each marked node has at least one genuine active support, and rank induction gives entailment. Invalid target labels have zero kernels. This is exactly the previous predicate; in particular J can select invalid supports as long as the legal-support parity identity holds.

For widths W_A,W_J,K (K bounds the trusted kernels), multiply chains via tensor product and add via direct sum; replace each eliminated support layer by its sum of matrices. Lift the retained chain for A using identity layers as needed. The difference chain has width

    D0=O(1+W_A+K W_J(1+W_A^2)).

Construct its explicit matrices with charged sequential work soft-O(B + m D0^2 + source-kernel generation): generate tags for factor-coordinate requests, sort requests by factor address, merge with input coefficient records, sort back by output entry, and multiply the constant number of returned bits per entry. This avoids a scan of the whole certificate per output cell and also charges duplication of factor entries. All tensor factors are explicit, in fixed common order. Endpoint vectors, additions and marginalized matrix sums have the same bound. This is not a claim about arbitrarily ordered or circuit-described kernels. On the compact fixed-prefix local deterministic circuit source of PRMA, kernel generation and widths are polylog(N) by its fixed templates/carry and rank comparison construction; alternatively explicitly charge larger kernel costs below.

Apply SSSA-1A to the difference chain. The original (A,J) witness, plus auxiliary spans and coefficients, remains one existential block. Acceptance is equivalent to the original exact PRMA test. Crucially the new verifier does not require a smaller proof DAG, change its source, or impose a stricter condition on existing PRMA witnesses.

For fixed nonnegative width exponents u,w,k with W_A<=N^u, W_J<=N^w, K<=N^k, set z0=w+2u+k. If B (original representation and all source generation costs on the compact descriptor) is at most N^b, the total witness length is soft-O(N^b+N^(2z0)), and joint deterministic check/guess time is at most

    soft-O(N^b+N^(omega0 z0)),  a0=max(b,omega0 z0).

The auxiliary span matrices cannot silently be omitted from B_total. This formula accounts for them because omega0>2. A direct deterministic Gaussian verifier without auxiliary matrices instead yields max(b,3z0). These bounds improve the preceding conservative max(b+2z,6z) for the same original representation, not a lower bound or a new proof that small representations exist.

## 4. Separable support format: remove the second parent factor

Theorem SSSA-1B (unconditional). For a *clean* selector format, require the following four identities:

    J(v,e) [1+K0(v,e)+K1(v,e)] = 0      pointwise in v,e,
    J(v,e) K1(v,e) [1+A(p(e))] = 0      pointwise in v,e,
    J(v,e) K1(v,e) [1+A(q(e))] = 0      pointwise in v,e,
    A(v) = XOR_e J(v,e)                 for every v,

and A(R,empty)=1. The first three tests are BEFORE marginalization; each is a complete Boolean-domain identity. K0 and K1 are disjoint and source-bound.

Proof: every selected support is legal, and every selected resolution support has both parents marked. An active node has odd selected-support cardinality, so at least one support exists. Strictly smaller ranks inductively prove entailment; the marked empty clause entails UNSAT. Conversely for every finite ranked resolution refutation, mark its nodes and choose exactly one genuine support per node, zero elsewhere. These identities then hold. Truth-table chains always exist (possibly enormous); no general width bound asserted. The width-three ordinary rejection encoding of deterministic D_d from PRMA still supplies finite proofs, but not small clean selectors.

Each of the first three difference chains has width O(1+K W_J(1+W_A)), and the fourth O(W_A+W_J). In particular no chain requires two simultaneous A factors. For z1=w+u+k, the same exact verifier gives

    B_total=soft-O(N^b+N^(2z1)),
    a1=max(b,omega0 z1).

The improved bound applies to clean selectors only. Normalizing an arbitrary old selector by J_clean=J[K0+K1 A(p)A(q)] proves existence of a clean selector for the same proof, but can increase its width to O(K W_J(1+W_A^2)). Thus we have NOT proved the stronger exponent at the old selector width; the unchanged-format improvement in Section 3 remains valid independently. Independent order choices cannot be freely merged; the earlier mixed-order 3SAT construction still applies. Integer tensor networks in ITRA offer a different width model, not an interchangeable bound.

## 5. Hostile control: marginal parity is not a universal support check

A tempting alternative is to replace the pointwise first three identities by marginal parity over e. This is false even with no illegal syntax. Let the authentic source consist of unit clauses (x_2) and (NOT x_3), a SAT formula. Mark those two rank-zero axioms. Mark the rank-one empty clause and select three syntactically legal resolutions using respectively the positive and negative units of variables 1,2,3 as parents, all rank zero. The selected-parent active statuses are respectively (0,0),(1,0),(0,1). The parity of the selected supports is 1; parity of absent positive parents is 0 (two), and parity of absent negative parents is 0 (two). No selected resolution actually has two active parents. Marginal bad-parent parities therefore accept a fraudulent empty clause, although the pointwise identities reject it. Original PRMA also rejects it. This explicitly rules out a proposed cheaper authentication shortcut. It is a challenge to a proof technique, not a lower bound on unrestricted SAT.

## 6. Fixed-clock diagonal transfer, exact quantifiers

Assume P=NP and fix one uniform ordinary multitape SAT solver with exponent c (take a slightly larger rational c if necessary). For deterministic D_d, after choosing fixed integer d>=3 and fixed positive rational clock caps for description, widths and kernel generation, pick any rational a>a0 (or a>a1 for the clean format) with c*a<d-1. The verifier on the compact descriptor (prefix i, binary N) guesses both the certificate and auxiliary matrices within its fixed time cap; exact checking establishes acceptance of the actual deterministic source. On the original explicit input scan and authenticate the fixed-prefix/canonical zero-tail form in soft-O(N) time. Construct a unary clock padding of length O(N^a). Ordinary multitape NDTIME computations of length T have uniformly generated quasi-linear-size SAT encodings via oblivious simulation (Pippenger-Fischer; IHD's NQL reduction); use sequentially generated wires and fixed transition checks. Charge that conversion and the solver's time on the full encoded SAT instance, not the number of variables. Thus one deterministic admission decider takes

    N^(max(1,c*a)+o(1)).

On all sufficiently large inputs bearing its own fixed diagonal prefix, D_d accepts and that admission rejects, by the exact IHD diagonal theorem, since max(1,c*a)<d-1. There is no hidden universal SAT call. For an arbitrary explicit cylinder where the kernel needs the full input and cannot be generated on the compact descriptor, include source length and generation inside b and a; do not claim the compact floor on such inputs.

Consequently, for fixed d=3, if for every positive rational width/size budget chosen after c, there exists a fixed sound verifier scheme meeting that budget whose certificates cover every eventually accepting fixed prefix at infinitely many lengths, then P != NP. More generally the single-slowdown condition with a0 (or clean a1) suffices whenever such a single scheme covers every eventually accepting prefix infinitely often (or misses vanishing density for the explicit cylinder variant). The fixed verifier must be chosen before its diagonal prefix; choosing a different noneffective verifier after seeing the counterexample is invalid. No need to assume one uniform subpolynomial bound. A finite retained-epsilon sequence can use this reduced verification exponent if all intermediate data and final coverage are jointly retained; no such contraction theorem is supplied. For illustration, c=5,d=3,u=w=r,k=0: previous sufficient width inequality r<1/45 (with b small); unchanged certificate now permits r<2/(15 omega0) approximately 0.04749, and clean certificates permit r<1/(5 omega0) approximately 0.07124, subject to b<0.4 and strict rational slack. These are hypothetical sufficient upper-bound regimes, not measurements of an algorithm.

For the PACD co-source C_d, any sound nondeterministic one-block verifier of original-input time N^(a+o(1)) with max(1,a)<d-1 is already excluded from full eventual-prefix coverage *unconditionally*, irrespective of NP=coNP. Thus extending SSSA to arbitrary co-source refutations with such coverage cannot be an unconditional construction. A collapse-derived co-source proof would need a justified two-block-to-one-block transfer (one NP=coNP slowdown) or a different argument. The deterministic width-three proof relies on unique evaluation and does not apply to all nondeterministic branches. This polarity distinction is essential.

## 7. Resource ledger and mandatory Williams audit

The verifier has a single ordinary sequential implementation: B_total includes all guessed matrices, including original A,J, exact trusted kernel costs, widths and clocks. A conservative simultaneous space bound is soft-O(B+mD^2), with m=O_d(log N) and a constant number of chains. Time is V as above; cumulative occupied-bit space is at most soft-O(V(B+mD^2)) when all certificates are resident, without claiming a lower bound. Head moves and explicit read/write bit work are at most soft-O(V); deterministic circuit simulation of the checker has size soft-O(V) on a fixed multitape model by the oblivious-circuit simulation (input and output lengths charged). This is verifier circuit size, not the unknown SAT solver's circuit size or the index-decoder circuit lower bound. Actual certificate discovery is not charged as deterministic time because it is an existential guess; any proposed constructor must pay its own time, memory, output and lookup. No independent CM or information-transfer lower bound on general SAT follows; in a model counting each moved bit the above computation gives upper accounting only. Do not identify paid proof steps with physical or unrestricted circuit moves.

* Alternation trading: Buss-Williams [3] treats simultaneous time n^(c+o(1)) and space n^(s+o(1)) on its random-access model, 0<s<1 for the positive-space theory. For an achievable triple (mu,nu,l), exact refutation criterion (Lemma 7.12, converses Theorems 9.17-9.18) is c mu s<1 and c(c+l s)nu/(c+s)<1. At s=0 the R0-R2 framework ceiling is 2 cos(pi/7), about 1.80194; proofs exist below it, not a time upper bound or a universal lower bound on arbitrary exponents. SSSA's verifier is not a general SAT solver. Even if its solver call inherits time n^c, no compatible space upper bound for that same call is proved. The original N and the reduced SAT bit length n~N^a must not be interchanged. Hence no new Buss-Williams crossing. A future fixed simultaneous solver pair could be tested against actual achievable triples, not a guessed extrapolation. SSSA contracts representation check cost, not the exponent of arbitrary SAT.
* Algorithm-to-lower-bound: Williams [4], Theorem 1.1: a common superpolynomial saving s(n) for Circuit-SAT on n inputs and n^k gates, time 2^n poly(n^k)/s(n), for every fixed k, by a suitable uniform (co-non)deterministic algorithm implies NEXP not subset P/poly. Theorem 1.2: a fixed delta>0, time O(2^((1-delta)n)poly(m)) for all n-input, m-gate circuits gives exponential circuit hardness in E^NP. P=NP supplies these algorithmic premises via polynomial gate-encoding reduction; E^NP=E under the collapse, but NEXP=EXP alone does not imply polynomial circuits for EXP. No contradiction without a separately proved circuit upper bound on the same class, scale and lengths. ACC [5] is for fixed-depth unbounded fan-in AND/OR/NOT/MOD_m with constant modulus m and its nonuniform circuit families, not general circuits. SSSA is not a faster general Circuit-SAT algorithm. The local checker could be converted to a bounded fan-in Boolean circuit of size soft-O(V), but that supplies no class-wide upper bound. Ren-Williams July 2026 [8] near-maximal size Omega(2^n/n) applies to E^(prMA)/1 (promise-MA access and one advice bit); cannot drop either without proof. In particular hard-table reconstruction and semantic refutation are different tasks.
* Square-root-space: Williams STOC 2025 [6] proves for every t(n)>=n a deterministic multitape t-time computation has a uniform space O(sqrt(t log t)) simulation, which may have exponential time in the reduced space. For our fixed deterministic checker, with input length M=B_total+compact descriptor, take t>=M and V. This gives a separate space bound soft-O(sqrt(V)) on the checker, not a simultaneously fast execution or an elimination of existential guessing. It does not shrink B_total, the information present in a read-only witness, or certify the SAT solver's time-space pair. Shalunov CCC 2026 [7] gives space O(sqrt(s log s)) for explicitly encoded bounded fan-in s-gate circuit evaluation; the size of the verifier circuit and construction/access costs must be charged; this is again a separate simulation. Sibgatullin-Williams December 9, 2026 [9] shows quasilinear RAM-completeness of HornSAT and other P problems under quasilinear reductions, with conditional subquadratic multitape-time and sublinear-space RAM consequences; it provides no free RAM-to-tape speedup. Its abstract mentions a separate claimed RAM-space preprint (not used as an established bound here). Li-Tell [10] assumes range-avoidance and derandomization hardness for its plasticity statements and can increase alternations; a language-dependent number k of alternations under P=NP incurs a potential c^k factor, so no retained epsilon exponent follows. Williams's STOC 2024 circuit-analysis self-improvement [11] has parameterized hypotheses and does not show general unrestricted SAT time contraction; no ETH is invoked.
* Nonrelativization/nonalgebrization: our trusted ordinary source kernels, fixed tape circuit generation and exact GF(2) chain checks expose a possible source-sensitive ingredient; the span lemma itself is generic linear algebra. We have not proved a nonrelativizing and nonalgebrizing coverage transfer; the diagonal argument alone is not such a proof. IPS/PIT in general cannot be substituted for our structured zero check, and Barrington's width-five branching programs may reread variables and do not automatically obey the one common ordered chain. Bounded reflection or NP=coNP does not give compact proofs with a controllable exponent for the same checker. No assumed proof-system simulation.

## 8. Finite check and reproducibility

Ran the following standard JavaScript (V8) tests. The exact finite support audit enumerates 5,832 configurations of three candidate pivots, authentic unit-axiom masks, marked subsets and selected supports; 244 clean odd-support configurations, 18 SAT false acceptances for marginal-only checks, zero SAT false acceptances for the original or clean exact checks. The second audit uses a deterministic PRNG, 1,600 random chains of width 1 to 4 and one to three layers. Of these 827 had zero Boolean function and 773 did not. Verified span certificates agreed with exhaustive evaluation in every case; 549 mutated certificates remained valid (changes in coefficients of dependent/zero rows are harmless), zero false acceptance on a nonzero chain. This tests algebraic interfaces, not a full native tape implementation, Strassen performance, source kernel compiler, or asymptotic coverage.

~~~js
let cases=0,valid=0,falseWeak=0,falseOld=0,falseClean=0;
for(let f=0;f<64;f++)for(let a=0;a<64;a++)if((a&f)===a)for(let j=0;j<8;j++){
 cases++;let odd=0,bl=0,br=0,all=true,g=0;
 for(let i=0;i<3;i++)if(j>>i&1){
  let l=a>>(2*i)&1,r=a>>(2*i+1)&1;
  odd^=1;bl^=1-l;br^=1-r;all=all&&!!l&&!!r;g^=l&r;
 }
 let sat=[0,1,2].every(i=>(f>>(2*i)&3)!==3);
 if(all&&odd)valid++;
 if(sat&&odd&&!bl&&!br)falseWeak++;
 if(sat&&g)falseOld++;
 if(sat&&all&&odd)falseClean++;
}
console.log({cases,valid,falseWeak,falseOld,falseClean});
let st=1738;
function rnd(){st=(Math.imul(st,1664525)+1013904223)>>>0;return st>>>31}
const xor=(a,b)=>a.map((x,i)=>x^b[i]);
const dot=(a,b)=>a.reduce((s,x,i)=>s^(x&b[i]),0);
const row=(a,M)=>M[0].map((_,j)=>dot(a,M.map(r=>r[j])));
const mul=(A,B)=>A.map(a=>row(a,B));
const eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const zero=a=>a.every(x=>x===0);
function basis(rows,D){
 let B=[];for(let r of rows){r=r.slice();
  for(let b of B)if(r[b.findIndex(x=>x)])r=xor(r,b);
  if(!zero(r))B.push(r);
 }
 while(B.length<D)B.push(Array(D).fill(0));return B;
}
function coeff(v,B,D){
 for(let m=0;m<(1<<D);m++){
  let r=Array(D).fill(0);
  for(let j=0;j<D;j++)if(m>>j&1)r=xor(r,B[j]);
  if(eq(r,v))return Array.from({length:D},(_,j)=>(m>>j)&1);
 }
 throw Error("not in span");
}
let n=1600,good=0,invalid=0,mismatch=0,mutAccepted=0,mutBad=0;
for(let k=0;k<n;k++){
 let D=1+k%4,m=1+k%3,u=Array.from({length:D},rnd),v=Array.from({length:D},rnd);
 let M=Array.from({length:m},()=>Array.from({length:2},()=>Array.from({length:D},()=>Array.from({length:D},rnd))));
 let rows=[u];for(let t=0;t<m;t++)rows=rows.flatMap(r=>M[t].map(A=>row(r,A)));
 let truth=rows.every(r=>!dot(r,v));
 let S=[[u,...Array.from({length:D-1},()=>Array(D).fill(0))]],C=[];
 for(let t=0;t<m;t++){
  let P=M[t].map(A=>mul(S[t],A));S.push(basis(P.flat(),D));
  C.push(P.map(A=>A.map(r=>coeff(r,S[t+1],D))));
 }
 function check(){return S[m].every(r=>!dot(r,v))&&C.every((pair,t)=>pair.every((A,b)=>eq(mul(S[t],M[t][b]),mul(A,S[t+1]))))}
 let ok=check();if(truth)good++;else invalid++;if(ok!==truth)mismatch++;
 let t=k%m,b=k%2,i=k%D,j=(k+1)%D;C[t][b][i][j]^=1;
 let ok2=check();if(ok2)mutAccepted++;if(ok2&&!truth)mutBad++;
}
console.log({n,good,invalid,mismatch,mutAccepted,mutBad});
~~~

## 9. Precise outstanding obligations

Challenge to completing the proof: prove small jointly ordered active and support predicates for the actual deterministic diagonal machine, with the fixed rational caps specified in Section 6 and infinitely-often coverage on every eventually accepting prefix, or prove a collapse-derived alternative with the right polarity. Small constant-width clauses and even the existence of finite proofs do not imply small ordered chain widths. Clean-selector normalization may negate its improved bound. Next experiment: construct the canonical functional gate unit-resolution proof predicate for compact synchronized affine computation blocks, compute exact unfolding GF(2) ranks for both A and a clean selector J under a common interleaving, and compare with a source-bound relational proof that drops irrelevant output bits. Include nonlinear and independent-branch controls; seek a uniform retained contraction, not extrapolation from small ranks. The affine cut-rank identity for a consistent linear relation gives 2^rho where rho is the intersection dimension of the two syndrome images; it is not a universal bound for nonlinear proof membership.

Factor pushing an algorithm into a forbidden region: under the single fixed SAT exponent c, a uniform sound one-block verifier for D_d with a=max(b,omega0(w+2u+k)) plus positive rational slack produces the forbidden *coverage/time* inequality max(1,c a)<d-1 on ordinary compact-source multitape diagonal inputs; clean selectors replace 2u by u. The proof of exclusion conditional on collapse and this joint upper bound is established. It does not show an arbitrary SAT algorithm must enter that region; coverage is the missing premise. For C_d one-block coverage at max(1,a)<d-1 is excluded unconditionally, not a separation. No other resource crossing is claimed.

## References

[1] V. Strassen, Gaussian elimination is not optimal, Numerische Mathematik 13, 354-356 (1969), https://doi.org/10.1007/BF02165411.
[2] R. Raz and A. Shpilka, Deterministic polynomial identity testing in non-commutative models, Computational Complexity 14 (2005), https://doi.org/10.1007/s00037-005-0188-8.
[3] S. Buss and R. Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity 24 (2015), https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/ (checked full manuscript Lemma 7.12, Theorems 9.17-9.18; page 40).
[4] R. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, SIAM J. Comput. (2013), https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf (Theorems 1.1 and 1.2, checked page 2).
[5] R. Williams, Nonuniform ACC Circuit Lower Bounds, JACM 61 (2014), https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf.
[6] R. Williams, Simulating Time With Square-Root Space, STOC 2025, https://arxiv.org/abs/2502.17779.
[7] Y. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, https://doi.org/10.4230/LIPIcs.CCC.2026.3.
[8] H. Ren and R. Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, ECCC 2026/118 rev. 1, https://eccc.weizmann.ac.il/report/2026/118/.
[9] D. Sibgatullin and R. Williams, Fine-Grained P-Completeness, December 9 2026 preprint, https://eccc.weizmann.ac.il/report/2026/366/.
[10] Z. Li and R. Tell, Trading Time, Space, and Alternations: General Plasticity for Algorithms from Hardness of Range Avoidance, ECCC 2026/233, https://eccc.weizmann.ac.il/report/2026/233/.
[11] R. Williams, Self-Improvement for Circuit-Analysis Problems, STOC 2024, https://eccc.weizmann.ac.il/report/2023/082/ (rev. 1).
[12] N. Pippenger and M. J. Fischer, Relations among complexity measures, JACM 26 (1979), https://doi.org/10.1145/322123.322138.

No independent formal certification, full implementation, or P versus NP separation. No README, other research tracks, or schedule changes.
