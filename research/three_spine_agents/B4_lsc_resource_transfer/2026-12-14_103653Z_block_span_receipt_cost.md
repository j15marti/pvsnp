# B4: Authenticated block-span receipt acquisition for the literal PCP high
UTC iteration 2026-12-14 10:36:53. P versus NP OPEN. Unconditional scoped resource implication; no claimed new general PIT theorem or literature priority. Neither high acquisition nor universally affordable low coverage is proved.

## 1. Intake and selected edge
Read current AGENTS.md, unified directive, targeted registry/corrections and tail through U2479, original U2184/U2260/U2268/U2271/U2275/U2276/U2412, previous B4 U2463, recent U2471/U2474/U2479, historical pnp U1063, and entire shared PIAC note (467 lines). This is targeted, not archive-wide recertification. U2479's low receipt sampling uses a density floor from low Boolean degree. Test a different actual same-H interface that can handle even a unique receipt and arbitrary Boolean degree: disjoint-block matrix products over GF(2), with each factor given by a small ordinary Boolean circuit and local exact SAT search. The goal is a genuine response, not accepting a claimed algebraic identity. This is a partial low acquisition theorem, and also a sufficient independent high acquisition contract if the product itself represents a good static proof.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2479 https://github.com/j15marti/pvsnp/blob/950c691d1410cf10858833421bda964141cc857c/research/three_spine_agents/B3_lsc_compact_mask/2026-12-14_102402Z_pcp_degree_gated_affine_pool.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged channels only).
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Raz and Shpilka, Deterministic Polynomial Identity Testing in Non-Commutative Models, Computational Complexity 14 (2005) 1–19, DOI 10.1007/s00037-005-0188-8, https://www.cs.tau.ac.il/~shpilka/publications/RazShpilka_PIT.pdf (introduction, ABP definition, PDF page 5 visually inspected). Forbes and Shpilka, https://eccc.weizmann.ac.il/report/2012/115/ (abstract and distinction from white-box PIT). Credit classical reachable-span linear algebra. The result below works on Boolean assignments with arbitrary local factor functions, not formal polynomial identity; exact ordinary local search is charged.

## 2. Disjoint-block actual-witness span theorem (unconditional finite statement)
Fix an actual receipt address j and a physical Boolean witness of width W. Partition the W positions into L disjoint ordered blocks of sizes <=b (contiguous is sufficient; paid permutation allowed). Let x_i be the assignment to block i. A physical generator supplies ordinary Boolean circuits A_i(x_i) with d^2 explicit output bits, interpreted as d-by-d matrices over GF(2). Include the actual m,j and common data in generation; nothing hidden in the output circuit. Use fixed initial row a and terminal column t (each d bits; can take first coordinate vectors with padding). Define the proposal predicate F_j(w)=a A_1(x_1)...A_L(x_L)t over GF(2). This is a Boolean predicate on actual witness bits. Require no restriction on degrees or density. In particular factors may be nonlinear functions of their entire local block.

Let V_i be the linear span of the actual reachable row vectors a A_1(x_1)...A_i(x_i). V_0=span{a}. Store a basis consisting ONLY of genuine reachable rows, together with parent indices and local assignments, not arbitrary XOR combinations. For each layer i, start an empty new basis. Make one explicit ordinary Circuit-SAT query:
  exists predecessor index k, legal block assignment x:
       previous_basis[k] * A_i(x) is outside the span of current_new_basis.
Encode legal k and select one stored row by an explicit multiplexer, use dense GF(2) multiplication and an explicitly computed parity-check matrix for the current span. All are ordinary bounded-fanin Boolean gates. If SAT, recover k and x by bit-prefix self-reduction on this same explicit circuit (at most b+ceil(log2(d+1))+O(1) additional decisions). Evaluate the actual local factor, calculate the genuine row, and extend the basis while recording its parent and physical x. If UNSAT, stop this layer. Empty previous basis gives empty next basis. Rank increases at each success, so <=d successes and one failure per layer. Inductively the resulting basis spans V_i: every previous reachable row is a linear combination of previous actual basis rows; for each fixed x, multiplication on the right by A_i(x) is linear. When the query is UNSAT all images of basis rows belong to the new span, so every reachable row does. Reverse inclusion holds since each stored row is actually reachable. At the end, there is a witness with F_j(w)=1 iff some stored row has dot product 1 with t. Recover one actual w by following parent indices backwards and concatenating the stored local assignments. If no such row exists, report no candidate. This does not combine different assignments by XOR or mistake a linear combination for a witness. This works precisely because block assignments can be chosen independently; overlapping/shared variables require a separately proved consistency mechanism.

Pseudocode:
  prev := [(a, root)]
  for i in 1..L:
      next := []
      echelon := empty
      generate the actual full local circuit A_i
      while SAT(explicit image-outside-span query):
          recover (k,x) by exact prefix search
          y := prev[k].row * A_i(x)
          require legal k,x and nonzero residual of y
          append (y,k,x) to next and update echelon
      store next records; prev := next
  choose row with row*t=1, or return failure
  recover complete ordered physical w from stored parents
  return w

## 3. Full physical original-M cost
Fix an actual ordinary exact Circuit-SAT evaluator, bit-time <= soft-O(J^p) on complete J-bit instances, p>=1. All simulation overhead included in p or fixed slack. Let J0 be maximum complete factor encoding (including b input and d^2 output ports); let G be TOTAL paid generation of all factors, layout and endpoint data for one address, including accesses to B if allowed, c, source, code and buffers. Query length J=soft-O(J0+d^2+b+1), because the previous basis selection, multiplication and parity check have O(d^2) gates plus wire/index bits. Prefix pins and complete copy included. No pointer to B, a large factor or query circuit is passed as a short SAT query. One factor can be retained at a time and copied at each decision. Gaussian elimination per independent row and per span check uses O(d^2) bit operations; the annihilator of the span can be computed/maintained in O(d^2) per insertion by updating a nullspace basis with one new linear equation (a pivot basis vector is XORed into all other violating vectors and deleted). Thus all per-layer arithmetic, row tests, nullspace updates, actual multiplication and table maintenance are soft-O(d^3 + d(J0+1)), dominated by the ledger below. Include failed SAT checks and all unsuccessful prefix trials. Backtracking store <=soft-O(L*d*(d+b+1)) bits conservatively, plus factor and ordinary SAT work/buffer/state, output W and c. Every stored object is physically counted; time also dominates this storage. Complete bound:
  soft-O(|c|+G+W+L*d^3+L*(d+1)*(b+log(d+2)+1)*J^p).
One ordinary bounded-word implementation with O(log M)-bit words and explicit arithmetic; use strict slack for any polylog factors. No algorithm for discovering the common factor generator or its parameters is inferred.

Set L<=M^(ell+o(1)), d<=M^(s+o(1)), b+1<=M^(h+o(1)), J0<=M^(j0+o(1)), |c|<=M^(r+o(1)), G<=M^(g+o(1)). Then the candidate decoder has exponent
  Q0=max(r,g,ell+3s,ell+s+h+p*max(j0,2s,h)).
The W cost <=ell+h and retained records <=ell+s+max(s,h) are dominated. Endpoint and layout checks included. If actual W<=M^(rho+o(1)), same-H authentication takes exponent rho in addition, so q=max(rho,Q0). Physical query exponent is max(j0,2s,h), NOT the complete original receipt-circuit exponent rho. For example p=5,r=.15,g=.35,ell=.12,s=.04,h=.06,j0=.12,rho=.45 gives q=.82, compared with direct full receipt SAT cap p*rho=2.25. These are prospective resource contracts.

## 4. Exact same-H coverage and original diagnostic
Keep the literal U2412 V,H on unchanged Q1; M=m^(A+o(1)). Root v includes B(j,w) with padded complete encoding M^(rho+o(1)) and the actual affine shift generators. The high R_H validates root, replays each shifted amplified hypothetical transcript on the actual V, accepts if some replay accepts or a claimed-one witness fails, else the final existential z selects a reached claimed-zero occurrence and supplies an actual B receipt. Thus f=kappa=alpha=rho with strict slack. The low certificate c contains ONE ordinary factor generator and data, fixed before u. For every actual challenge, perform mandatory original checks and the actual immediate cases; otherwise run the decoder above for each actual reached zero address j (only polylog M occurrences), then authenticate its complete output w against literal B(j,w). Return actual z only on success; fail otherwise. Use a single direct deterministic row in U2260. All formats, routing, source accesses, padded tape convention, timeouts, rejected proposals and failed attempts charged and totalized; low rejects off the literal complement code. No trust in factor equality, positive envelope, declared width, or the rank computation on malicious c. Even if F_j bears no relation to B, an accepted output is a genuine R_H response.

Sufficient common coverage: for a root's true static proof P_B(j)=exists w B(j,w), let T be addresses where F_j has a witness and EVERY F_j witness is a B witness. No requirement to compute or verify T globally; it is an honest-coverage hypothesis. Then the set S of addresses where decoder succeeds and authenticates satisfies T subset S subset P_B. If T=P_B, every winning fixed shift root is covered. More generally, let retained mass lambda be probability over actual V seeds of accepting under P_B and every reached positive address belonging to T. If lambda>=2/3, every static proof between S and P_B agrees on each retained accepting transcript by adaptive first-difference induction. The retained seed set is common to all those proofs, so majority amplification and U2412's affine-shift cover can select ONE original winning shift tuple covering that retained event. For each u either an immediate case succeeds or the first difference between an accepting retained-majority shifted actual trace and its rejecting hypothetical trace is a genuine one claimed zero; that address belongs to T and produces an authenticated response. This is the exact high matrix and original shifts, not a separate low verifier for another proof. One common c suffices before all u. No need to certify a global factor identity or reconstruct every positive address.

With A*rho<delta<beta<1 and q<1, e=max(delta,A*q) and max(1,e)<A. U2260 on the actual fixed (L_low,complement H) progression gives D'<=H<=1-D', hence D'=0 and genuine FALSE Q1. Joint high and this low coverage is excluded there. The fixed U2275 interpreter can alternatively host this fixed response program (common c), giving its one-progression result for all strict resource profiles; no change to H. This theorem does not supply high completeness.

## 5. Direct high sufficient contract and marked collapse attempt
ASSUME P=NP. Fix ordinary polynomial QBF2 and Circuit-SAT evaluators and their actual p and a fixed full ordinary circuitization exponent t before selecting fractional caps. U2412 supplies the actual local source-correct V by explicitly constructing Q1 and running the fixed QBF2 decider in exponential time on the short descriptor, then using the efficient PCP theorem. For a separate factor generator independent of B, the static proof P_F(j)=exists w F_j(w) can be evaluated by the above algorithm without B authentication. The complete deterministic evaluator takes M^(Q0+o(1)) work. With m and c hardwired and full ordinary circuitization cost M^(t Q0+o(1)), it yields a deterministic proof circuit B' (dummy witness) within the literal high root cap if t Q0<rho. This gives literal high and exact zero-witness low at f=kappa=alpha=q=rho IF P_F actually has V score >=2/3 on the required sources. This is one acquisition condition for both sides, not a new source PCP or a uniform construction of the common data. Existential advice may be expensive to discover. A fixed ordinary generator with that score and compact data for every genuine FALSE is not implied by P=NP as far as this attempt establishes. Explicit brute factorization may have exponential width, and local search does not manufacture the factorization.
END MARKED CONTRADICTION ATTEMPT.

PIAC: the distinct canonical hard-function source is not substituted for Q1. If a separate source-correct gap PCP for the canonical bit language has score-good factor generators on all YES inputs, with a deterministic proof circuit cap n^(b(k)+o(1)), commit to that complete proof circuit before a single random seed; ordinary verifier evaluates it at every reached address. The PIAC one-round list bound charges n^(b(k)+o(1)) samples and complete leaf encoding n^(v(k)+o(1)), so E(k)<=b(k)+v(k). The actual fixed SAT circuit exponent a then needs a(b(k)+v(k))<k. This requires a separate source-correct acquisition proof. No such crossing is obtained.

## 6. Adversarial tests and limits
(1) Unique receipt w=w* has density 2^(-W) and Boolean degree W, yet width-one product of local equality bits. Each factor is a small ordinary circuit and the exact algorithm returns the unique receipt. This is complementary to U2479's low-degree sufficient mode, not a dominance claim. (2) A small actual ordinary B(x,y)=1[x=y] for two b-bit halves has cut matrix equal to the 2^b identity. Any product splitting the two halves with interface dimension d factors this matrix as U V, so d>=2^b over GF(2). Thus small B, small local block sizes, or easy receipt existence do not imply affordable product width for a prescribed split. Interleaving the pairs makes this particular example easy; no all-order or unrestricted lower bound. One can append this always-satisfiable private receipt check to an existing B without changing its positive proof support, but this changes the chosen root, not the literal high matrix. (3) With a repeated bit x in both scalar factors x and 1+x, every common assignment gives zero, whereas independent local choices yield one. Disjointness is load-bearing. Final B authentication still prevents erroneous admission even for a malicious invalid representation. (4) finite test: 5,000 pseudorandom small products over GF(2), widths 1–4, 1–4 blocks with 1–3 input bits per block; 713,702 exhaustive full assignment comparisons. 4,531 positive, 469 negative; zero decision/witness/cap discrepancies, max 20 outside-span search calls (excluding bit-prefix self-reduction, which was not separately simulated). Search oracle in audit was exhaustive enumeration, not claimed fast SAT. Deterministic PRNG seeded 123456789, LCG multiplier 1664525 increment 1013904223 mod 2^32, use floor(state/2^32*n) for random integer <n. Test code below. Finite experiments check only the span identities.

```javascript
let st=123456789;
const rnd=n=>{st=(Math.imul(st,1664525)+1013904223)>>>0;return Math.floor(st/4294967296*n)};
const prod=(v,A)=>{let a=0;for(let i=0;i<A.length;i++)if(v>>i&1)a^=A[i];return a};
function solve(factors,d){
 let prev=[{v:1,w:[]}],calls=0;
 for(const block of factors){
  let next=[],basis=Array(d).fill(0);
  const red=x=>{for(let i=d-1;i>=0;i--)if((x>>i&1)&&basis[i])x^=basis[i];return x};
  while(true){
   calls++;let found=null;
   outer:for(let k=0;k<prev.length;k++)for(let x=0;x<block.length;x++){
    let v=prod(prev[k].v,block[x]);if(red(v)){found={v,w:[...prev[k].w,x]};break outer}
   }
   if(!found)break;
   let z=red(found.v);basis[31-Math.clz32(z)]=z;next.push(found)
  }
  prev=next
 }
 return {w:prev.find(a=>a.v&1)?.w??null,calls}
}
let tests=0,yes=0,no=0,checks=0,maxcalls=0;
for(let t=0;t<5000;t++){
 let d=1+rnd(4),l=1+rnd(4),f=Array.from({length:l},()=>Array.from({length:2**(1+rnd(3))},()=>Array.from({length:d},()=>rnd(2**d))));
 let brute=false;
 function walk(i,v){if(i===l){checks++;if(v&1)brute=true;return}for(let A of f[i])walk(i+1,prod(v,A))}
 walk(0,1);let {w,calls}=solve(f,d);
 if(!!w!==brute)throw Error("decision");if(calls>l*(d+1))throw Error("cap");
 if(w){let v=1;for(let i=0;i<l;i++)v=prod(v,f[i][w[i]]);if(!(v&1))throw Error("witness");yes++}else no++;
 maxcalls=Math.max(maxcalls,calls);tests++
}
console.log({tests,yes,no,checks,maxcalls});
```

## 7. Remaining edge
The smallest next target is a source-specific theorem for the actual efficient PCP construction: acquire one compact generator of disjoint-block receipt factors of sufficiently low interface width on enough actual accepting traces, OR directly acquire a product whose existential projection is a score-good proof and whose fully circuitized Q0 fits rho. Generic local PCP completeness, rank of an unpinned arithmetic representation, cheap local search, and P=NP do not prove this. No claim of bypassing relativization or algebrization: ordinary explicit Boolean circuit structure and GF(2) products are used, but the missing acquisition step is precisely where generic collapse does not suffice. Alternating diagonal and deterministic FLMV/Williams remain separate. U2463's hard wrapper is a warning about verifier-specific hypotheses, not a replacement of V.
