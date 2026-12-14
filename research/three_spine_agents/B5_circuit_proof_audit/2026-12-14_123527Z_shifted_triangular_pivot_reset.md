# B5: Shifted triangular pivot reset and capped dependency-cone decoder
UTC iteration identifier 2026-12-14 12:35:27. P versus NP OPEN. Scoped unconditional finite theorem and collapse-dependent compiler implication; no literature-priority or separation claim.

## 1. Intake
Read AGENTS.md, targeted unconditional registry through U2509, original U2184, U2260, U2268, U2271, U2412, U2497, U2426 and new peer U2503 (targeted sections), U2275/U2276 registry diagnostics, historical pnp U1063 and the complete 467-line shared PIAC note. U2423 original retrieval returned 404; used registry only for comparison. This is not archive-wide recertification. U2497 simultaneous pivot isolation requires long sums on signed paths; replace it by a random common layer reset and a shared directed dependency-cone certificate, not a chart storing every variable. U2426 shifting uses address charts with W physical bits; the present lemma instead permits arbitrarily many addresses per layer and charges the actual distinct vertices of a directed recursion cone.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2426 https://github.com/j15marti/pvsnp/blob/4e412b5db12c101de3d76861489176c4547f3077/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-14_070910Z_shifted_lossy_address_quotient_high.md
- U2497 https://github.com/j15marti/pvsnp/blob/3e739f0a8f0517eaf1a43b5c6f9b331b519a1138/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_113906Z_two_scale_affine_pivot_isolation.md
- U2503 https://github.com/j15marti/pvsnp/blob/58a0c5388bd781509794bad27a78866d4ce01ef5/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_121217Z_translation_owner_patch_overlap_pcp.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal
Primary literature: Hochbaum–Maass JACM 1985 DOI 10.1145/2455.214106, Section 2 and Lemma 2.1 p132 screenshot checked (https://www.cs.du.edu/~snarayan/sada/research/docs/p130-hochbaum.pdf). Williams, Towards NEXP versus BPP?, Theorem 3 pp3–4 screenshots checked (https://people.csail.mit.edu/rrw/nexp-v-bpp.pdf), efficient PCP theorem of Ben-Sasson et al. Ordinary shifting and triangular back substitution credited; the contribution is the directed-cone coverage and charged same-source decoder.

## 2. Shifted triangular reset theorem (unconditional finite statement)
Let V be a finite adaptive static Boolean proof verifier with actual seed weights mu(s), summing to one. Let R assign at most one defining row to each pivot address i:
 x_i XOR (XOR_{j in Dep(i)} x_j) = b_i,
with distinct dependencies, none equal to i. Addresses without rows are free. Assume a total nonnegative integer level function l with l(j)<l(i) for every dependency. For each seed s in a chosen covered subset S of mass lambda, choose a finite pivot set P_s such that satisfying all its defining rows implies acceptance by the genuine V on s. This is a semantic implication for ALL static assignments, not just a reference execution. It suffices that a finite sufficient affine system for s is made of XORs of defining rows whose union is P_s. No need to compute or store P_s in the decoder.

For K>=1, choose one shift t uniformly in {0,...,K-1} and define band(i)=floor((l(i)+t)/K). A row is active iff every dependency lies in its pivot band. Free and inactive nodes are leaves; set their bits zero. Otherwise recursively substitute the row. Define the cone C_t(i) of distinct addresses reached by expanding only active rows, including root and terminal leaves, and define B_t(i) as the exact recursive value if |C_t(i)|<=C (a positive integer cap), otherwise zero. This is a single static table. Every active row with cone <=C is satisfied: each child cone is a subset of the parent's, so its true recursive value is also returned. Recursion is acyclic, levels strictly descend within a band, with at most K vertices along a path. If branching <=h, a sufficient global bound is C>=sum_{j=0}^{K-1} max(1,h)^j; more tightly charge distinct vertices rather than path count.

Write D_i=l(i)-min_{j in Dep(i)}l(j) (zero for empty dependencies). Exactly min(K,D_i) of the K shifts make i inactive. All dependencies are below the pivot, so the extreme lower level detects crossing, independent of other edges. Define
 S_K=sum_{s in S} mu(s) min(1, sum_{i in P_s} min(1,D_i/K)),
 E_C=E_t sum_{s in S} mu(s) 1[there exists i in P_s with |C_t(i)|>C].
For any t, a covered seed accepts whenever all its required rows are active with bounded cones. Union bound on row cuts (clipped at 1), then averaging over shifts, proves existence of a single t with
 Score_V(B_t) >= max(0,lambda-S_K-E_C).
Even if rows not entailed, the theorem holds with the stipulated sufficiency implication. No source decision or reference proof is used by the decoder. It can return zero on over-cap vertices without making an under-cap parent inconsistent. No independence between row cuts is assumed. A stronger exact loss replaces S_K+E_C by the actual average bad-seed union. Repeated addresses in adaptive replay are assigned one static bit. No need for small undirected components, a global basis, or a materialized band.

## 3. Fixed PH bit decoder on the literal source
Use unchanged U2184 Q1, literal U2412 V on binary m, actual seed/address widths and query bound h=poly(log M), with no constant-query assumption. Provide one full ordinary level circuit F, optionally one full ordinary row-generator circuit G. Its output for address i is either FREE or complete normalized signed row with pivot i, distinct dependencies of decreasing level; reject malformed output and use a leaf. For the structural theorem G must have the claimed seedwise sufficiency. A version with no G is available: choose canonically the first sparse width<=h entailed seed equation with pivot i and all other levels strictly lower (or FREE when none). Each equation carries a genuine seed index. Invalid entailment has an NP witness consisting of an internally consistent accepting adaptive transcript and values on proposed equation addresses, agreeing on common addresses and violating the equation. Hence validity coNP; existence of a candidate with any prefix Sigma2, and canonicality of a supplied candidate is a Boolean combination of fixed PH predicates at level 2. FREE is the complement of existence. This is U2497's actual replay semantics. For a nonempty affine seed every rejecting path has a separating sparse entailed equation on its reached addresses. However choosing one triangular row per pivot may omit necessary rows; sufficient representation by selected rows remains a substantive premise. No arbitrary affine hull completeness inferred.

Define one fixed language BIT(m,V code,unary replay cap,F,G-or-mode,K,t,unary C,j) as follows:
  existentially supply a sorted unique list of <=C addresses including j, each with one bit and actual normalized row or FREE record;
  for each address validate actual G or exact canonical row selection; compute level and band;
  free/inactive addresses must have bit 0;
  every active row must list every child and satisfy its XOR recurrence on the listed bits;
  accept iff j's bit is 1.
All validation includes physical widths, unary caps, genuine replay and lower-level edges; malformed encodings rejected. Additional unreachable listed vertices cannot falsify a valid cone, nor shrink a mandatory reachable cone. Induction on level implies all mandatory values are unique. Every closed list contains the actual cone; if too large no certificate exists. Therefore BIT computes exactly B_t. Explicit G mode is NP; automatic selection mode is in Sigma3 (NP machine with Sigma2 oracle, polynomially many tests). Fixed code plus unary replay clock permits ordinary fixed PH membership on the complete local input, not on an implicit exponentially long proof or Q1. Physical size N=soft-O(|F|+|G|+C+poly(log M)+log K), provided actual level widths are included in F or charged separately; unary C and entire supplied circuits count, no pointer to row table. K,t binary, arithmetic on physical widths. No implicit iteration through all K shifts. A single favorable t can be hardwired existentially. The use of shared closed address lists rather than tree certificates permits arbitrarily large path multiplicity at fixed distinct cone size. No general parity-of-paths oracle is invoked.

## 4. Marked contradiction attempt: assume P=NP
Fix actual ordinary complete-encoding QBF2 and the generic BIT PH decider (and fixed full encoded circuit exponent a_* including simulation/parsing/query work) BEFORE fractional scales. Fix rational U2184 constants A>1, 0<delta<beta<1, actual Q1 decoder, and V as in U2412 (materialize Q1 and decide FALSE in 2^O(log m), then efficient PCP with perfect completeness and soundness <=1/8 on TRUE). Local V clock and query count polynomial in log M. Fix literal U2412 high H. If N<=M^(d+o(1)), hardwire the full level/row circuits, input descriptor, cap and one favorable shift; the ordinary static deterministic B has encoded size M^(a_*d+o(1)). This charges all internal PH queries through the fixed ordinary implementation, not an assumed recursive shrinker (pnp U1063 does not furnish one). Choose a_*d<rho, A*rho<delta<beta<1 with strict slack, and require lambda-S_K-E_C>=2/3 on required actual FALSE sources.

Literal H first tape v=(B as one-sign circuit ignoring a dummy witness, actual shift cover generators). Universal u supplies y and every hypothetical shifted amplified V transcript with claimed-one witness receipts. R_H:
  validate complete root and clocks;
  replay actual shifted V on the supplied transcripts;
  if any accepts, or any claimed-one receipt fails, accept with dummy z;
  otherwise z selects an actual reached claimed-zero occurrence and supplies genuine B witness there;
  accept iff actual B evaluation succeeds.
The U2412 first-difference proof and covering lemma ensure soundness on every TRUE, independently of any malformed/incorrect triangular advice used to construct B. The finite score inequality supplies one winning root on covered FALSE sources. Original H does not execute the potentially expensive search for F,G,P_s,t. Entire ordinary branch, first and universal tapes fit f=kappa=alpha=rho with strict slack, since all shifted transcripts/receipts and circuit evaluation add polylog factors. No free proof or source access.

SAME-H low: on exact complement code only, run the identical mandatory checks and immediate cases, otherwise try the legal all-zero witness at every actual claimed-zero occurrence and accept only on a genuine R_H response. This is sound for arbitrary malicious one-sign B; complete for the deterministic roots constructed here. Common c empty, q=rho, no SAT in low. The low physically reads the padded first tape m^delta as required, e=max(delta,A*rho), max(1,e)<A. Fix actual L and complement H, then select their actual U2184 code progression. U2260 gives D'=exists v L <= H <=1-D'; D'=0 and Q1 FALSE at all sufficiently large progression parameters. If the stipulated structural coverage holds at any of those parameters with the strict caps, the constructed root forces D'=1. Neither the level/row representation with weighted coverage nor small cones is derived from P=NP. In particular the efficient PCP theorem supplies local verification, not this global representation. END MARKED CONTRADICTION. No separation. U2275 response search and U2276 optimistic denial remain diagnostics, not acquired coverage.

## 5. Controls
Long signed parity chain x_i XOR x_(i-1)=b_i (arbitrary b_i), x_0 free, i=1..N. Natural levels i, each seed tests one row. K=4, C=4, S_K<=1/4, E_C=0, lambda=1, score>=3/4. The row generator may be any microscopic RHS circuit. This escapes U2497's simultaneous isolation cap on a long signed chain, even for arbitrary signs without computing prefix parity on the entire path. It does not supersede U2431's signed-path partition. More generally arbitrary many disjoint triangular systems on the same levels need no larger cone bound. For a long chain of shared diamonds each layer can contain exponentially many unrelated variables while cone size depends only on distinct reachable variables, not all variables in the band or expanded path count. No bound on fan-out is required.

Adversarial fixed triangular presentation: N power of two, x_0 free, rows x_i XOR x_(i-1)=1 for i=1,2, and x_i XOR x_(i-1) XOR x_floor(i/2)=1 for 3<=i<=N. Perfectly satisfiable by forward substitution, microscopic row generation, width<=3. Every strict level map has l(i)-l(j)>=i-j because of the mandatory chain. Consequently every pivot i>=2K+2 is inactive for EVERY shift, and every row i>=4K+4 has its pivot and both children inactive; it receives all zeros and rejects. Score <=min(1,(4K+3)/N), even with unlimited cone cap, for this presentation and zero reset rule. Appending the module on disjoint tagged addresses as mandatory independent uniform row test to source-correct V preserves source soundness and perfect completeness on unchanged Q1; it is a DIFFERENT verifier, not a proof that the original V has this graph or all favorable representations fail. A different basis, nonzero reset or other proof may escape. Thus sparse triangularity, consistency and efficient row generation alone do not imply successful sublinear-band acquisition. No unrestricted lower bound.

## 6. Executed finite audit
Deterministic JavaScript seeded LCG, 500 random triangular systems of 8..32 vertices, gaps 1..3, <=3 dependencies, random signs/free nodes, 20 synthetic seeds each testing XOR of 1..4 selected defining rows. Tested all shifts at random K in 2..13 and random cap C in 1..12: 4020 shifts, 9935 active bounded-row checks, 80400 seed implications, no failures. 499 systems had strictly more actual accepts than guaranteed by the exact bad-seed union. Chain N=32,128,512, K=2,4,8,16, all shifts: all met 1-1/K. Long jump N=128,512,2048 and same K: all best scores <=(4K+3)/N; N=2048,K=8 best 15/2048. This finite audit checked explicit recurrences, not the full PH/circuit/diagnostic compiler.
Reproducible core:
```js
function decode(rows,lev,K,t,C){
 const n=rows.length,B=Array(n).fill(0),
 cones=Array.from({length:n},(_,i)=>new Set([i])),
 active=Array(n).fill(false);
 for(const i of [...Array(n).keys()].sort((a,b)=>lev[a]-lev[b])){
   const r=rows[i];if(!r)continue;
   active[i]=r.deps.every(j=>lev[j]<lev[i] &&
       Math.floor((lev[i]+t)/K)===Math.floor((lev[j]+t)/K));
   if(active[i]){
     for(const j of r.deps)for(const u of cones[j])cones[i].add(u);
     if(cones[i].size<=C)B[i]=r.b^r.deps.reduce((v,j)=>v^B[j],0);
   }
 }
 return {B,cones,active};
}
function err(r,i,B){return B[i]^r.b^r.deps.reduce((v,j)=>v^B[j],0)}
// for every active bounded row assert err==0;
// for each synthetic seed P, if all rows active and bounded,
// assert P.reduce((a,i)=>a^err(rows[i],i,B),0)==0.
```

## 7. PIAC and next edge
For the separate canonical PIAC source f_(k,n), a source-correct PCP with the same structural contract and a complete deterministic static proof circuit n^(b(k)+o(1)) gives a real one-round paid protocol (Merlin commits entire B, Arthur evaluates it on actual adaptive replay). Full branch and prior message cost n^(b(k)+o(1)) with microscopic descriptor/replay; generic PIAC sampling gives E(k)<=2b(k), so 2a b(k)<k suffices for fixed actual SAT circuit exponent a. No such structural coverage or crossing is derived. The directed reset lemma is combinatorial; no demonstrated bypass of relativization, natural proofs or algebrization. No exact #SAT or deterministic time-space exclusion inferred.

Next smallest target: on the final actual U2412 verifier, derive an ordinary compact triangular representation with lambda-S_K-E_C>=2/3 and a_*d<rho, or find a different static proof decoder that bypasses the long-jump loss while remaining within the same cap. The narrow progress is replacing large simultaneous row-sum length with bounded directed dependency cones plus an explicitly weighted cut loss; actual source coverage is still unacquired.
