# Product-cofactor quotient substitution and dense canonical correction
2026-12-12 11:34:17 UTC; B5. Unconditional scoped synthesis/composition theorem and necessary structural inequality, conditional separation target only. No claim of priority for Boolean function decomposition or Shannon–Lupanov synthesis.

## 1. Intake and source
Read AGENTS.md, targeted current README and registry through U1750; retrieved all four requested Library manuscripts (exact names: _Complete_kannan_logstar_compact_verification_attempt_2026-12-11.md, kannan_indexed_access_construction_2026-12-11.md, kannan_logstar_circuit_lower_bound_2026-12-11.md, kannan_shortest_circuit_proof_attempt_2026-12-11.md), and model/transfer sections of [Williams resource transfer](../../../latex/williams_resource_transfer_2026-12-09.tex). Read original [U1603–04](2026-12-12_023719Z_hardness_response_floor_and_weighted_patch.md), [U1659](2026-12-12_053412Z_reverse_hybrid_observability_substitution.md), [U1736](2026-12-12_103122Z_joint_answer_alphabet_substitution.md), peer [U1749](../B2_levin_mcsp/2026-12-12_112231Z_agreement_shatter_anchor_admission.md), [U1750](../B3_PH_adversarial_game/2026-12-12_112458Z_relative_cut_minimality_judge.md), and [pnp U1150](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md). Consulted registry scope statements for U1620, U1660, U1704, U1720. Targeted rather than exhaustive recertification.

Keep the unchanged canonical source s=m^(log*_2 m), b=ceil(log2(s+2)), r=2b, M=2^r=Theta(s^2). Basis AND/OR/NOT, fan-in two, unrestricted fanout, free constants/input projections. Count <=(s+1)(r+s+2)[3(r+s+2)^2]^s circuits of at most s gates: log count O(s log s)=o(M). A missing truth table exists. Walk from zero to a missing table by single-bit flips, each costing at most 2r+3 extra gates (equality minterm plus XOR); the first threshold crossing proves s<CC(f_m)<=s+2r+3 for the gate-count-first then lex-encoding-first canonical circuit. Padding from r to m by ignoring extras preserves CC. This excludes P/poly, not SIZE(O(s)). A fixed Sigma2 prefix-extension predicate at unary-s scale checks candidate versus all smaller circuits, with each comparison scanning M assignments. The actual canonical search costs poly(s), not poly(log s). Its output and queries cannot be free.

Kannan (1982, https://dspace.mit.edu/entities/publication/ad059c80-ec46-408e-918a-3f5cee2242d1) gives for each fixed k a language in Sigma2 intersect Pi2 outside SIZE(O(n^k)). Cai–Watanabe Theorem 1 (author PDF https://pages.cs.wisc.edu/~jyc/papers/stringentcircuit.pdf, printed p.1, PDF p.3) gives constructive Sigma2 time O(n^(k^2) log^(k+1)n), and excludes size n^k; abstract states coarser O(n^(k^2+k)). Neither k/k^2 nor the coarse ratio grows unbounded. Their Theorem 2 uses stringent oracle access and gives an oracle depending on the fixed alternating machine, not an ordinary separation. Li Theorems 1.1/1.2 (https://eccc.weizmann.ac.il/report/2023/156/revision/1/download/, printed pp.2–3) yield single-valued FS2P avoidance for explicit expanding circuits and near-maximum a.e. S2E hardness, explicitly relativizing. The latter table need not be the same f_m, and its decoder operates at expanded exponential scale. pnp U1150 similarly avoids a different table at explicit polynomial-in-table scale. These checks do not supply original-scale semantic access.

## 2. Product-cofactor quotient theorem (unconditional)
Let V be any t-output Boolean function on the genuine active cube, split into j disjoint blocks x_i of d_i bits, with sum d_i=r. For each block define an equivalence of local assignments a~_i a' iff V(a,z)=V(a',z) for EVERY common assignment z of the other blocks (including all t outputs). Let K_i be the number of distinct joint cofactor profiles and a_i=ceil(log2 K_i). Then V factors exactly through the independent local class codes L_i(x_i) of a_i bits and one ordinary multioutput core G of D=sum a_i bits. Replacing block representatives one at a time proves the factorization; all tuples of attained codes are realized because the input cube is a Cartesian product. Every independent local factorization of this same V must distinguish at least K_i types in block i, since equal local code implies identical full cofactors. Thus the minimum type counts are intrinsic to the given V and partition, not a sum of incompatible optimizations.

By U1736's shared synthesis lemma, any v-output Boolean function on d bits can be implemented with O((v+1)2^d/(d+1)) AND/OR/NOT gates. Recall its elementary construction: split off k=floor(log2(d/2)) bits for d>=4, generate all inner/outer minterms by shared prefixes, generate all 2^(2^k) OR patterns of the inner minterms, and for every outer minterm and output use its genuine inner pattern followed by AND and OR. The cost is O((v+1)2^d/(d+1)); small d uses DNF. Constants and projection outputs are free; a singleton code needs no gates. Apply it to every local map and the core, assigning arbitrary values to unused binary codes. This proves
  CC_multi(V) <= C0 [sum_{i:a_i>0}(a_i+1) 2^d_i/(d_i+1) + (t+1) 2^D/(D+1)]                 (1)
for one absolute constant C0; if D=0 all outputs are constants, hence no gates. This improves a full-cube dictionary when separate blocks have few distinct joint profiles, without a separate assumption on the existence of cheap local key circuits. Gate-list lengths are O((r+g+t+1)log(r+g+t+2)) bits for the displayed g-gate synthesis, including outputs, constants, actual wires and routing. Count extra coordinate transformations only if supplied; here ordinary original coordinate blocks suffice.

For fixed j=3 and d_i<=ceil(2b/3), the local synthesis contribution is O(s^(2/3)) since a_i<=d_i. For any fixed tau>=0, epsilon>0, if t<=s^tau and D<=(1-tau-epsilon)b, the core is O(s^(1-epsilon)), even without its denominator, hence both total gates and fully encoded ordinary output bank are o(s). For t=1 with no oracle, the sharper bound implies for the actual canonical f_m that product K_i = Omega(s log s) on every such balanced three-block partition. Indeed 2^D<8 product K_i and CC(f_m)>s forces 2^D/(D+1)=Omega(s). This first forces D>=b-O(1) and then product K_i=Omega(sb). This necessary structure is not itself a new unrestricted circuit lower bound. A partial table has the same sufficient upper bound if supplied local label partitions and a common core match every specified cell. Pairwise compatibility of partial cofactors is NOT enough (Section 4).

## 3. Joint oracle substitution with dense correction
Let C be a genuine explicit acyclic A-oracle predictor on original r active input bits; one fixed A throughout. Let J be a subset of oracle gates removed and R the retained gates, with genuine query strings q_i(x) and actual widths ell_i. Define the t=|J|+1 output vector V(x) to contain every actual reply A(q_i(x)) for i in J, and the actual error bit f_m(x) XOR C(x). Suppose that outside ONE common exceptional set E a product-cofactor bank with the stated block-local maps and one common core matches V. It is enough to supply a full completion agreeing outside E, with its cofactor counts as in Section 2. (For E empty, intrinsic types exist directly.) All maps/core are fixed common nonuniform advice; they cannot be chosen separately per x or per gate.

Construct the ordinary local maps/core using (1), and place them before C. Replace removed replies by their corresponding bank outputs. On each x outside E, topological induction shows every retained gate receives its genuine original query, regardless of adaptive dependence. XOR the error output of the same bank with C's new output. The result equals the canonical f_m outside E. Now substitute exact ordinary implementations of the retained A gates on ALL query strings, not just genuine ones. If the original ordinary gate count is a, and the ordinary circuit size of A on ell bits is B_A(ell), obtain
  CC(f_m) <= a + g + sum_{i in R} B_A(ell_i) + 4 + 3|E| + O(r+2^ceil(r/3)).       (2)
Here g is (1), XOR costs at most four gates, and U1603 patches the remaining distinct original errors using shared three-block minterms. An actual fiber cover can use U1660 instead. The patch only needs to correct the actual remaining error subset of E. This is one common ordinary circuit; no independent optimization of oracle trajectories. When E is empty the patch is omitted. One may also use a separate ordinary g bound from a supplied core rather than generic synthesis. Full encoding of a nonempty patch and its advice is charged separately; the final comparison is gate count, not a claim that a linear-size patch has sublinear encoding.

MARKED CONTRADICTION ONLY. Assume P=NP. Fix one A in PH before choosing m and all subsequences, and take actual constants K,p for B_A(ell)<=K(ell+1)^p. It suffices on one infinite subsequence to have a source-authenticated C and product bank with:
  original full C encoding o(s) (including every removed query wire and all original descriptors);
  t<=s^tau and D<=(1-tau-epsilon)b for fixed tau>=0, epsilon>0, j=3 balanced blocks;
  sum_{i in R}(ell_i+1)^q=o(s) for EVERY fixed q on that SAME subsequence;
  E empty, or |E|<=(1/3-delta)s for fixed delta>0 (gate-count patch).
Then (2) is <s eventually. Contradiction. END MARKED CONTRADICTION. This strictly extends the sufficient *accounting interface*: an oracle predictor may have very dense errors with large fixed-cut rank and long paid oracle queries, and the total ordinary correction bank can still cost o(s), even in encoded bits with E empty. It is not a claim that an actual canonical predictor attaining the conditions exists. In particular a constant C with such an exact residual would already contradict counting, with or without collapse. For the original exact subpower target take no removed replies, zero error and no exceptions. Fixed A and the moments are independent of m; the universal bound q is not changed with length.

## 4. Exact counterexamples and acquisition audit
Dense high-rank correction example: choose two disjoint sets of k=floor(b/4) active bits, one in each half of the balanced 2b split, and define E0(x) as equality of these k-bit labels. Its matrix on that fixed balanced cut has GF(2) rank 2^k (the disjoint nonempty column classes are linearly independent), and Hamming weight 2^(2b-k), which is much greater than s. On any fiber family of size O(log s) per fiber, the support meets at least 2^(2b-k)/O(log s) >> s fibers. Thus the sparse and fixed-cut low-rank upper bounds of U1603/U1620, and the small-fiber-support hypothesis of U1660, do not certify this correction at subcritical cost. Any three-block split has total exact type width <=2k because the function depends on only those 2k bits; Section 2 handles it with o(s) charged bank size. This is a structural example, not evidence that an available predictor of f_m has this residual, and not a separation from every other algebraic patch (it has a simple ordinary equality circuit).

Partial compatibility fails even with two 1-bit blocks: specified (0,0)=0 and (1,1)=1, two off-diagonal cells unspecified. The two row profiles are compatible on their common specified positions, and likewise the columns. Merging both row and column pairs creates one core cell with contradictory labels. Also compatibility of partial profiles need not be transitive: 0, unspecified, 1. Thus require one jointly consistent core or exact complete profiles. No independent per-block approximate label optimization.

For explicit C and bank, a fixed PH predicate can check the removed reply identities outside a supplied explicit exception set by universally quantifying x and evaluating actual C in P^A with all query lengths and failed parsing charged. It cannot infer that the bank error bit is f_m XOR C merely from this check; it must be independently bound to the actual canonical source, not a guessed lookalike. Exhaustively evaluate V and compare local profiles to acquire the bank using full M-point tables. The resulting deterministic ordinary constructor, given the genuine f_m table and actual ordinary A algorithm if available, uses polynomial time in M plus complete C, tables, and evaluation costs, and live storage at most its time plus input length; CM_work <= T(S+O(1)) on that same implementation. In oracle mode charge each actual query and keep oracle time distinct; the exhaustive acquisition already has M=Theta(s^2) source points, and table production adds its actual costs. No uniform subpower acquisition or free long query, witness, decoder, hash or failed-work claim. For nonuniform circuit existence, only the paid selected gate bank is needed, not an algorithm finding it. This is essential to the scope.

## 5. Barrier audit
Baker–Gill–Solovay (https://doi.org/10.1137/0204037) yields both relativized outcomes. Explicit variant for the exact source: let B be the recursive language containing padded canonical f_m bits (finite exhaustive canonical construction). Let Q be a complete language for PSPACE^B under ordinary polynomial reductions (e.g., universal polynomial-space-bounded B-oracle acceptance with unary space budget, query tape counted). Then P^Q=NP^Q=PSPACE^B by simulating polynomial many steps/queries and nondeterministic branches in polynomial space, and completeness; B is itself in P^Q. Thus the same ordinary hard f_m admits polynomial-in-m Q-oracle circuits, with genuine polynomial query lengths, in a world with relativized collapse. This is not a contradiction: ordinary gate lower bounds do not apply to circuits still containing Q gates. If instead counting is redone against Q-oracle circuits, it selects a different hard function, and the B encoding does not guarantee access to that different source. The product quotient and substitution identity relativize as algebraic circuit constructions; the needed ordinary source-specific acquisition theorem has not been proved. Cai–Watanabe's stringent result is additional evidence about fixed-exponent simulations, not an ordinary lower bound. Natural proofs (Razborov–Rudich, https://eccc.weizmann.ac.il/report/1994/010/) concern useful large constructive properties under hardness assumptions; this exact conditional representation exclusion does not establish such a property or bypass that limitation. Aaronson–Wigderson (https://www.scottaaronson.com/papers/alg.pdf) require attention to algebraic oracle extensions; no bypass follows from using GF(2) rank or exact quotient types. No cryptographic assumption used.

## 6. Executed exact finite test
The following deterministic JS enumerated all 256 three-bit Boolean functions, and 1000 generated four-output tables on three two-bit blocks, with exact class maps, all attainable core cells, and output equality checks. Result: 1256 tables, 66048 cells, 7085 summed local classes, 1038 strict product compressions, zero discrepancies. This tests the finite quotient identity only, not asymptotic source coverage.
```js
function audit(){
 let cases=0,cells=0,types=0,strict=0;
 function check(q,tab){
  const dims=q.map(x=>2**x),M=dims.reduce((a,b)=>a*b,1);
  const stride=dims.map((_,j)=>dims.slice(j+1).reduce((a,b)=>a*b,1));
  const keys=[],sizes=[];
  for(let j=0;j<dims.length;j++){
   const dict=new Map(),map=[];
   for(let a=0;a<dims[j];a++){
    const profile=[];
    for(let z=0;z<M;z++) if(Math.floor(z/stride[j])%dims[j]===a)profile.push(tab[z]);
    const k=profile.join(",");
    if(!dict.has(k))dict.set(k,dict.size);
    map.push(dict.get(k));
   }
   keys.push(map);sizes.push(dict.size);
  }
  const core=new Map();
  for(let z=0;z<M;z++){
   const k=keys.map((map,j)=>map[Math.floor(z/stride[j])%dims[j]]).join(",");
   if(core.has(k)&&core.get(k)!==tab[z])throw Error("factor");
   core.set(k,tab[z]);cells++;
  }
  if(core.size!==sizes.reduce((a,b)=>a*b,1))throw Error("missing core tuple");
  cases++;types+=sizes.reduce((a,b)=>a+b,0);
  if(core.size<M)strict++;
 }
 for(let f=0;f<256;f++)check([1,1,1],Array.from({length:8},(_,i)=>(f>>i)&1));
 let seed=13579;const rnd=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed};
 for(let j=0;j<1000;j++){
   const maps=Array.from({length:3},()=>Array.from({length:4},()=>rnd()>>>30&1));
   const core=Array.from({length:8},()=>rnd()>>>28);
   check([2,2,2],Array.from({length:64},(_,z)=>core[(maps[0][z>>4]<<2)|(maps[1][z>>2&3]<<1)|maps[2][z&3]]));
 }
 return {cases,cells,types,strict};
}
console.log(audit());
```

## 7. Open edge and next smallest target
Prove that one fixed, physically compact PH predictor C of the unchanged canonical source, on infinitely many original m, admits a common three-block quotient for its error and selected expensive genuine replies with sum log2 K_i <= (1-tau-epsilon)b and the retained moments above. A narrower test: no removed gates, E empty, prove a product type bound for the error of one already source-bound predictor, without constructing the full table. Neither qualitative collapse, Li's different avoided table, Kannan's varying k, nor proof existence in U1750 supplies this. The new theorem is a scoped composition of U1736/U1603/U1604 and elementary exact cofactor quotienting, not a claimed novel general logic-synthesis result. P versus NP remains open.
