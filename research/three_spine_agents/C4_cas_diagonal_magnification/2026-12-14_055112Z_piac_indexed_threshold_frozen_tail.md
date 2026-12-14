# C4: Indexed threshold authentication for the actual PIAC sampled high
UTC identifier 2026-12-14 05:51:12. P versus NP OPEN. Unconditional scoped implication; not high acquisition.

## Intake
Read current AGENTS.md, README opening, relevant registry and tail through U2405, original U2184/U2260/U2268/U2271, U2402/U2405, coordination, pnp U1063 and full shared PIAC note libfile_f2dc972e8d588191b8bdcb1d757ba404. U2275/U2276 and U2401-04 reviewed in registry. Targeted review, not archive-wide recertification. Primary sources: GKR ECCC TR17-108 https://eccc.weizmann.ac.il/report/2017/108/download/ p1 visually checked; Babai–Moran https://doi.org/10.1016/0020-0022(88)90028-1 and Lautemann https://doi.org/10.1016/0020-0190(83)90044-3 bibliographic records checked. GKR's depth/uniformity hypotheses and input-dependent rounds do not supply the fixed-round subunit protocol. The finite injection criterion below is elementary; new scope is its actual same-H clock and dependency composition.

## Exact theorem (unconditional implication)
Retain unchanged U2184 Q1(m), M=m^(A+o(1)), rational A>1 and 0<delta<beta<1. Fix a source-correct ordinary fixed-round public-coin NO gap protocol and the literal positive U2402 high H+ (independent explicit sample lists, not the compressed walk variant). Its matrix on fixed root v=(g_1,...,g_d) and actual R-bit universal translation u accepts iff some d-bit shift coefficient t and complete causal sampled strategy s pass W(m,a,s), a=u XOR sum t_j g_j. Here d=ceil(log2(R+1)), R=sum B_i*l_i, L=product B_i, b=ceil(L/2). W counts actual accepted leaves with threshold b, full expanded strategy and branch cost M^(nu+o(1)). Let R+1<=M^(rho+o(1)), one complete ordinary protocol path cost N<=M^(h+o(1)), rho<=nu and h<=nu. The actual positive high has (f,kappa,alpha)=(nu,rho,rho) up to subpowers. Strict Af<beta and A*kappa<delta required. Fix exact B=normalized complement of H+, before defining L_low.

A common certificate c chosen BEFORE u contains a fixed ordinary Boolean circuit bank, size <=M^(r_c+o(1)) SERIALIZED bits, including all ports, describing three total maps for this fixed m and padded v:
1. t(u), one shift coefficient word independent of all leaf/index challenges.
2. P_i(u, prefix), the complete ordinary prover message at each round i, indexed only by the observed sampled prefix (i=0 has empty prefix). Prefixes use actual position-labelled sample tree of U2402; if the implementation merges duplicate observable prefixes, use its canonical prefix rule with actual routing cost.
3. I(u,j), j in [0,b), an index of a leaf in [0,L). Require injection and genuine leaf acceptance using the SAME t and P.

For each u there exist unrestricted finite circuit maps satisfying these conditions simultaneously for all j iff the actual frozen tail of H+ wins: forall u exists (t,s) R_H+. No resource bound on those circuits follows from this equivalence. Choose an accepting sampled strategy for each of the finitely many u, then enumerate any b distinct accepted leaves and encode all finite maps as ordinary circuits. Conversely the same t and causal P define a legal strategy for every u, and injection into its accepted leaves implies at least b accepted leaves.

Ordinary low compiler exists c forall(u,tag,j,j') with deterministic matrix:
- Check selected complement code exactly B, actual padded root format, all certificate encodings, full widths and caps. Reject off B or mandatory failure (finite cutoff for original clock).
- Evaluate t(u), reconstruct the exact shifted lists from the actual u and v; charge O(R*d), actual caps and all buffers.
- For tag RANGE/LEAF, for every genuine j compute I(u,j), require 0<=I<L, decode its mixed-radix leaf position, retrieve actual random seeds, obtain each P_i(u,prefix_i) with no suffix port, run actual original leaf verifier on actual Q1. Require acceptance. All original transcript legality checks apply.
- For tag INJECT, for every pair of distinct genuine j,j', require both outputs in range and I(u,j)!=I(u,j'). Out-of-domain optional challenges pass only after mandatory validity. All actual checks selectable independently.
No existential response after universal challenge. One ordinary fixed evaluator uses topological circuit evaluation in indexed word model O(log M)-bit words, pays all serialization, routing, output words, and per-query initialization. Fixed rounds => constant number of complete circuit evaluations per leaf/pair. R and the actual path cost N include complete u, shifted-list generation, source bit reads and all transcript data. If using a walk-based variant instead, selected access cost must be included separately; no free jumping. Thus q=max(r_c,rho,h) up to subpowers; any extra canonical routing included in h or rho (scanning full explicit list costs soft-O(R)). On low original scale e=max(delta,Aq). Same realization live writable bits <= soft-O(T), cumulative mutable footprint <=(T+1)(S+1), no independent CM lower bound. All choices, failed checks, parsing, descriptor/clock work charged. Certificate discovery need not be efficient, but every bit is charged. This is a same-H alternative to q<=p*(nu+epsilon) from U2402, not a smaller high matrix or a different progression. For q<1, U2260 on actual fixed (L_low,B) progression implies D'=exists v L_low <= H+ <=1-D'. D'=0, genuine FALSE Q1. Full gap coverage implies H+ wins there; EVERY winning root then lacks a subunit common bank of this exact format. For a fixed cap, the code is fixed before selecting progression. On raw source, U2184 exact universal bit equality merged with low/high universal block, lengths checked; a semantically equivalent source is not substituted.

Illustrative only: h=.55, sum b_i=.25, rho=.40, nu=.80, r_c=.85, A=1.21, beta=.98, delta=.61. Af=.968, A*kappa=.484, q=.85, e=1.0285. A straightforward replay of a size M^.85 response-selector circuit at all M^.25 leaves costs up to M^1.10; injection tests avoid that product, and avoid p*nu for p=5. No such bank or protocol is acquired.

## Adversarial controls
(1) One accepted leaf among 4, b=2. Without injectivity a constant I repeats it and falsely passes threshold. This is an exact losing frozen challenge with physical list positions, not a computational lower bound.
(2) A two-round protocol on an actual TRUE U2184 selector (selected low code always accepts): first random challenge dummy, prover sends a two-bit guess w before the second uniform two-bit seed z, accept iff w=z. Original NO acceptance <=1/4. On sampled second list (00,01,10,11), each genuine prefix strategy accepts one quarter; if P may inspect full leaf instead of prefix, it answers w=z and passes all. If t is allowed to depend on j, it can similarly change the sample game per counted leaf; our t has ONLY u input. Restrict this calibration to the fixed selector and reject elsewhere (sound partial NO protocol, not full coverage). No claim all arbitrary high matrices admit the representation. Exact counting of arbitrary succinct leaf predicates is not obtained from qualitative PH collapse; no exact #SAT assumption. Injection verifies a lower bound, not an exact count.
(3) Compact per-u witnesses do not imply a compact common bank; the theorem only guarantees finite tables. A fixed PH solver on fully expanded M^nu clock may produce per-u canonical strategy and then select the jth accepted leaf by scan, but polynomial bound includes actual fixed exponent and does not prove r_c<1. No descriptor-scale oracle is allowed.

## Marked contradiction attempt
Assume P=NP. Fix actual ordinary SAT/QBF2 and needed fixed unary-clock search implementations with finite exponents before any fractional parameters. The exact expanded Q1 decider supplies a deterministic protocol but costs at least the full source construction M in that implementation. GKR does not guarantee fixed rounds and smaller full sampled tree; cannot infer H+ strict caps. Even if H+ acquired, search and circuit compilation of common maps have only qualitative polynomial upper bounds on explicit physical queries and do not prove r_c<1. End marked contradiction. The first missing target remains source-correct protocol with strict nu,rho; then compact bank on its actual winning root (or other independently acquired same-H mode). This result removes the SAT exponent and full leaf-count multiplier from the stated low check, not their acquisition costs.

## Finite audit
Executed exhaustive JS: all 4096 two-round acceptance matrices with first challenge 2 values, second challenge 3 values, one bit of intermediate prover response. Enumerate 4 causal strategies; compare max accepted leaf count>=3 against existence of three pairwise distinct accepted indices for one strategy. 3774 winners, 0 discrepancies; permitting suffix-dependent responses falsely accepts 168 losing games; permitting repeated indices falsely accepts 321 losing games. Reproduce:
```js
let cases=0,win=0,injMismatch=0,noncausalFalse=0,collisionFalse=0;
for(let mask=0;mask<4096;mask++){
 let a=(i,j,w)=>((mask>>(i*6+j*2+w))&1);
 let max=0,inj=false,any=false;
 for(let s=0;s<4;s++){
  let accepted=[];
  for(let i=0;i<2;i++)for(let j=0;j<3;j++)
   if(a(i,j,(s>>i)&1))accepted.push(i*3+j);
  max=Math.max(max,accepted.length);if(accepted.length)any=true;
  for(let x of accepted)for(let y of accepted)for(let z of accepted)
   if(x!==y&&x!==z&&y!==z)inj=true;
 }
 let nc=0;for(let i=0;i<2;i++)for(let j=0;j<3;j++)nc+=a(i,j,0)||a(i,j,1);
 cases++;if(max>=3)win++;if(inj!==(max>=3))injMismatch++;
 if(max<3&&nc>=3)noncausalFalse++;if(max<3&&any)collisionFalse++;
}
console.log({cases,win,injMismatch,noncausalFalse,collisionFalse});
```
Finite identities only, not asymptotic benchmarking.

## Scope and sources
U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
U2402 https://github.com/j15marti/pvsnp/blob/70dc780afb5add988594617498fff2584f7aa405/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_053109Z_piac_uniform_sampled_game_high.md
U2405 https://github.com/j15marti/pvsnp/blob/421f556425800f5dad60946a84329f2314b65fe7/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-14_053739Z_piac_permutation_walk_high.md
U2275 general deterministic full-response budget already covers ordinary expanded replay; the present local threshold certificate avoids replay of all leaves. U2268/U2271 are alternative sound low compilers, not presumed acquired. PIAC canonical nonuniform circuit bound is not a uniform source-specific protocol. Finite injection and local checking relativize when oracle costs and semantics consistently charged; no natural proof or algebrization bypass shown. No unrestricted lower bound or separation.
