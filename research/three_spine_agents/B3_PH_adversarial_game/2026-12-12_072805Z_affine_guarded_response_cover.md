# B3: Affine-guarded response cover (AGRC-1)
2026-12-12 07:28:05 UTC (iteration identifier). Scoped unconditional compiler and strict separation of strategy interfaces; conditional canonical separation criterion only. No priority claim for affine inconsistency, decision-tree adversaries or finite strategy portfolios.

## 1. Intake and unchanged source

Read AGENTS.md (256265ff), opening of README (6a91afb4), targeted unconditional.txt entries and tail through U1688; original U1594–96, U1621–22 (registry and related original-game source), U1637, U1639, U1673, U1675, U1687–88, U0639, and original pnp U1150. Read relevant sections of latex/williams_resource_transfer_2026-12-09.tex (U0539–40). Retrieved exact four Library manuscripts (_Complete_kannan_logstar_compact_verification_attempt_2026-12-11.md, kannan_indexed_access_construction_2026-12-11.md, kannan_logstar_circuit_lower_bound_2026-12-11.md, kannan_shortest_circuit_proof_attempt_2026-12-11.md), first 125 lines and defining excerpts. This is targeted intake, not full recertification. No modification of other agents' work.

Retain g=log*_2 m, s=m^g, r=2 ceil(log2(s+2)), M=2^r=Theta(s^2), original gate-count-first then lex-first eligible circuit over ordinary fan-in-two AND/OR/NOT, free constants and projections. Counting gives s<CC(f_m)<=s+2r+3 at sufficiently large m: at most (s+1)(r+s+2)[3(r+s+2)^2]^s topological encodings, logarithm O(s log s)=o(M); flip table bits from zero toward a missing table until first threshold crossing, costing <=2r+3 gates. Padded inactive variables do not affect CC. Explicit unary-s Sigma2 prefix search costs poly(s), not subpower. The target remains the original f_m.

Use U1594–96's exact source game on actual compact input x (including m, binary s,r, semantic address and bit), exists Z forall W exists Y forall j: R(x,Z,W,Y,j). Z contains the full canonical candidate and its evaluation on the queried input. W has the genuine hardness and prefix-forced earlier-competitor roles; Y contains disagreement or small equivalent circuit and evaluation data. R checks actual local legality, gate equations, output equality/inequality and source binding. Its fixed deterministic local indexed checker has time, query count and address width poly(|x|). All dimensions in binary computable in poly(|x|). Invalid raw opponents are totalized as in U1596, and the original legal canonical order is preserved. Do not substitute a restricted set of actual circuit competitors.

U1594 accepts one deterministic pair P,Q where P computes Z_i and Q^W computes Y_i within a real unary clock h, chosen before universal W,j. Q must not see j except as a Y-coordinate. This iteration asks if one can certify existence of a response without computing its selector.

## 2. Shared-response cover theorem (unconditional)

Fix ANY one such local game R; its code is fixed, not part of an arbitrary unclocked input. Local calls are to ordinary deterministic programs reset on each invocation, with read-only indexed access to the SAME W as applicable; count all address bits, work, finite program simulation, timeouts, routing, input reading and output bits. Given actual compact x and unary h, impose complete description and per-call time cap h (including all supplied advice). Also cap binary dimension/selector header widths by h plus poly(|x|). Add local totality challenges for each valid address of P and relevant Q; these reject failed calls. P is common to every mode.

Two alternative sufficient certificate interfaces for the same expanded game give ONE fixed Sigma2^P judge on (x,1^h).

**Explicit portfolio lane.** Supply an explicitly encoded finite list of K>=1 deterministic indexed programs Q_i (total descriptions plus delimiters and K bounded by h), with no requirement that any single Q_i works on every W. For fixed W, let Good(i,W) mean the entire shared Y induced by Q_i^W is defined at all valid addresses and R holds for every local challenge j, with the same P. Require P total and
    forall W exists i in [K]: Good(i,W).
The judge is exact for this portfolio interface: after guessing P and the list, universally quantify K local challenges (one per mode) and all replies to W needed for their simulations. Reject iff all K local checks fail on a mutually consistent transcript. If reply bits disagree at a repeated W-address, ignore that universal branch; otherwise the finite union of replies extends to one W. Each simulation is capped, and the mode failure includes timeout or malformed output on a consistent path. Check P total independently. For each fixed W, failure of every mode is equivalent to one simultaneous collection of local failure challenges. This proves soundness and completeness for the supplied portfolio. Crucial: check consistency ACROSS all mode transcripts, not merely within each. The ordinary deterministic matrix costs a fixed polynomial in |x|+h because K<=h and each challenge has a fixed polynomial transcript bound; quadratic comparisons suffice for consistency, no free RAM needed. The case K=1 is U1594.

**Indexed affine-guard lane.** An exponentially large finite index range I (binary length bounded as above) is permitted. Guess one ordinary indexed row generator G(i) outputting a complete sparse affine equation
    a_i dot W = b_i   over GF(2)
with <=h explicitly listed distinct genuine W-bit addresses, one RHS bit, and an active/selected flag. Require every selected row well formed and all G calls total; no unverified labels of expanded W. Guess a common ordinary indexed response Q^W(i,y) and common mate map on virtual active occurrences (i,slot), including one RHS occurrence if b_i=1. Every coefficient occurrence is paired with another distinct selected occurrence having the same genuine W address. RHS occurrences pair with RHS occurrences except one designated active RHS occurrence, which is unpaired. Each mate is valid, active and maps back to its starting occurrence; cannot use the designated exception as a mate. All calls are capped and both equality of labels and involution are universally checked on one virtual occurrence. Equivalently use U0639's coefficient-wise indexed pairing when complete sparse row guards are available. This is a proof of inconsistency of the selected equations, not an assumed statement about their source.

The bridge condition is
    forall selected i forall W: (a_i dot W != b_i) implies Good(i,W).
Here Good refers to the same original R, common P, and a complete shared Y defined by Q^W(i,y), NOT a separately guessed response to each final challenge. The bridge is checked using U1594's consistent adaptive transcript on one (i,j) challenge: first read the actual W coordinates of the affine row to evaluate its guard; if false, no response required; if true, simulate the local R/totality challenge using Q, and reject on a consistent failing path. Include range, totality, clock and original-source checks. The row generator is independent of W. Both ordinary pairing tests and bridge simulations fit poly(|x|+h) per branch. All unary caps, headers, program descriptions, simulated work, failed paths and query wiring are paid; neither expanded row list nor W is materialized.

Proof: paired coefficient occurrences cancel and the RHS parity is one, so XOR of the selected equations is 0=1. For every actual W some selected equation is violated. Choose that index i existentially AFTER W, and take its complete Y from Q^W(i,.) BEFORE final j. The universally verified bridge implies the original game holds. No deterministic computation of this choice is needed. Conversely, the judge admits every well-formed capped collection of accessors and pairing satisfying these checks (not every true expanded game). Soundness of the original canonical game yields the original bit, not a new source. The certificate may introduce arbitrary affine guards because their bridge to the actual R is checked, not trusted.

Both lanes combine with an existential mode flag into a single fixed Sigma2 judge. Quantifier structure: exists common programs and headers, forall local or simultaneous challenge/reply strings, deterministic bounded bit computation. Per actual alternating branch T,S<=poly(|x|+h), CM_work<=O(T max(1,S)) on ordinary finite-alphabet work tapes; no deterministic same-budget simulation is claimed. This extends U1594 with U0639 and does not introduce another PH alternation or a free selector oracle.

## 3. Strict relaxation on a succinct control game (unconditional)

Let k>=1, n=2^k, G the k-dimensional hypercube with n vertices and nk/2 edges. W assigns one bit to each edge, encoded by (vertex with jth bit zero,j). Choose charge chi(0)=1, chi(v)=0 otherwise. Response Y is the k-bit index of a vertex v whose incident-edge parity differs from chi(v). R is this exact test, using k W reads. This is a separate control game, NOT the canonical f_m game.

Use one row per vertex, its k incident edges, RHS chi(v), all selected. Each active incidence (v,j) is paired with (v xor 2^j,j); the unique RHS one at vertex zero is designated. All descriptions, addressing and per-call checks cost poly(k) bit operations. Q^W(i,y) returns the yth bit of i, with no W read. The bridge is literally R. Thus the indexed affine-guard lane has a certificate of polynomial(k) size and clock, despite n possible responses.

In contrast, any deterministic algorithm, even with unrestricted computation/advice and free random access to the immutable graph, that reads only individual W bits and must name a violated vertex requires at least n/4 edge probes in the worst case. Here is a self-contained proof.

(a) For every pair of vertices in opposite sides of a cut S, use the canonical directed path changing differing coordinates in increasing order. Each undirected edge is used by at most n ordered paths over all ordered vertex pairs: in each direction the unforced starting-prefix and ending-suffix coordinates give 2^(k-1)=n/2 possibilities. Therefore |delta(S)|>=|S|(n-|S|)/n. If all components of the graph remaining after deleting queried edges have size <=n/2, sum the cut bounds |delta(C)|>=|C|/2; each removed edge is counted at most twice. Thus at least n/4 edges have been removed. With fewer than n/4 queries there is a unique giant component of size >n/2.

(b) Maintain residual charges chi'(v)=chi(v) xor parity of assigned incident edges. Initially the whole connected graph has odd total. When an unqueried edge is queried, remove it and choose its bit. If it is not a bridge, the component total is unchanged (bit counted twice). If it is a bridge, choosing its bit toggles both new component parities. If parent even, choose both children even. If parent odd, choose the child containing the unique surviving giant to be odd and the other even. So before n/4 queries the giant is the only odd component, and every singleton is even. This invariant holds against all adaptive deterministic choices.

(c) No vertex is a certified violation on that partial assignment. At a singleton the residual is zero; at any vertex with an unqueried incident edge, one can complete the still unread bits so that this vertex's equation holds. Thus a deterministic decision-tree leaf cannot name a correct vertex on every completion. This proves the stated lower bound. Repeated queries do not help. No expansion theorem imported; this elementary hypercube argument is consistent with the primary Tseitin search literature.

In particular, U1594-style one Q with <=h probes for each of the k output bits implies k h>=n/4, by computing the full response using its k capped bit lookups. An explicit portfolio of K programs with per-bit cap h must satisfy K k(h+1)>=n/4: run all candidate programs and directly test their k-bit responses using k further edge probes each; some candidate must be valid. Timeouts cannot reduce this bound because testing can skip failed programs. With n=2^floor(log2 s) and k=floor(log2 s), no such deterministic single selector or explicit subpower portfolio has subpower joint K,h; the indexed affine lane has poly(log s) certificate/check cap. This is a strict interface improvement, not an unrestricted SAT or circuit lower bound. No search algorithm is sped up on arbitrary W: we certified totality, not extraction.

## 4. Failed approaches and smallest canonical target

- Independent transcript consistency per explicit mode is invalid: let W one bit, two constant responses 0 and 1, and R=(Y=W). Each mode individually has a failing opponent; no common opponent defeats both. Combining different W values would reject a true game.
- The affine guard lane is not automatically complete even for small fixed mode sets. For two CONSTANT response modes 0 and 1 and R=(Y=w1 AND w2), mode 1 is valid only at 11. Every nonempty single affine-violation guard on the two opponent bits has size 2 or 4, so none can safely route to mode 1. Mode 0 alone cannot cover 11. This is a limit for those constant modes, not for an adaptive Q (which can compute AND easily) or general proof systems. Additional opponent extension bits would need exact legality and full coverage proofs, not independent guesses.
- U1596 prefix-forced adversary remains exact and useful, but the actual hard-circuit hardness and earlier-competitor roles have not been transformed into affine-guard covers. Their Boolean gate constraints include nonlinear AND/OR, so treating them as affine equations would be unsound. Nor does merely providing a circuit for the guard generator prove that the guards cover all opponents.
- The P accessor for the actual canonical C and its bit evaluation is still required by this U1594 interface. U1622's indexed refutation lane avoids the explicit P but has independent proof-existence requirements. Compact C syntax does not imply compact semantic evaluation.
- U1687 indexed telescoping verifies long derivations but requires authentic compact parity accessors; no such accessor is inferred here. U1688's new rate-distortion alternative also retains separate source coverage.
- Padding m to s materializes the original large threshold and leaves at best a bounded exponent ratio. A solver-dependent clock or variable PH level cannot replace this fixed judge. No inference from minimum circuit-description size to small SAT running time.

Next smallest target: construct a compact affine or other exactly certified guard cover for U1596's *actual hardness role*, perhaps by adding opponent-supplied gate-value tables as in U1621 with exact local consistency routing. For each ordinary competitor D, a violated guard must yield ONE genuine shared disagreement assignment and its complete evaluation data; invalid proposed tables may only be routed using an authenticated exact contradiction, not by changing competitor semantics. Prove the global cover and its compact mate/index proof before trying the full earlier-competitor role. Also retain the independent candidate accessor requirement. Merely proving that all D have some short pointwise witness, or solving the hypercube control, does not establish canonical coverage.

## 5. Marked contradiction only

Assume P=NP. Fix ONE Sigma2 judge A formed by section 2 for the exact U1596 canonical game and its actual finite ordinary circuit simulation exponent p. If at infinitely many original m all true positive semantic queries admit the new certificates under one common unary cap h_m=s^o(1), their fully charged A-gate queries (including m or binary source metadata and actual r active-address wires, h unary bits, parsing and formatting) have size poly(m+h+log s)=s^o(1). Substitution of one fixed ordinary polynomial circuit bound for A then gives CC(f_m)=s^o(1)<s, contradicting its unconditional lower bound. If at most floor(s/4) positives are missed, the U1603 three-block ordinary OR patch adds at most 3 floor(s/4)+O(s^(2/3)+log s), leaving strict slack. Patch advice is charged in the ordinary circuit; its uniform discovery is not assumed. End marked contradiction.

This is a sufficient implication, not a proof of certificate existence or separation. The clock in the fixed judge is unary, not a binary time allowance, and p is fixed before selecting asymptotic lengths. Uniform judge construction and local branch checking are bounded; uniform discovery of the actual certificates is not. No ordinary deterministic Williams-region claim is made.

## 6. Exact tests executed

Exhaustive JS tests on hypercubes k=1,2,3: edge-assignment counts 2,16,4096; all have odd violation count. Nontrivial cut counts 2,14,254; all satisfy the stated path cut bound. Exact minimax deterministic query depths 1,3,7, using 3,73,420305 distinct memoized partial states respectively. At a decision-tree leaf a violation must be forced by all incident edges being known; the recurrence tries every unread edge and takes min of worst child. No empirical asymptotic inference.

Reproduction:
```js
for(let k=1;k<=3;k++){
 let n=1<<k,edges=[],inc=Array(n).fill(0);
 for(let v=0;v<n;v++)for(let j=0;j<k;j++)if(!(v>>j&1)){
  let e=edges.length;edges.push([v,v^(1<<j)]);
  inc[v]|=1<<e;inc[v^(1<<j)]|=1<<e;
 }
 let E=edges.length,full=(1<<E)-1;
 let par=x=>{let z=0;while(x){z^=1;x&=x-1}return z};
 for(let w=0;w<=full;w++){
  let bad=0;for(let v=0;v<n;v++)bad+=par(inc[v]&w)^+(v===0);
  if(!(bad%2))throw Error("parity");
 }
 for(let S=1;S<(1<<n)-1;S++){
  let b=edges.filter(([v,u])=>(S>>v&1)!==(S>>u&1)).length;
  let a=0;for(let z=S;z;z&=z-1)a++;
  if(b*n<a*(n-a))throw Error("cut");
 }
 let memo=new Map();
 function f(q,w){
  let key=q*(full+1)+w;if(memo.has(key))return memo.get(key);
  for(let v=0;v<n;v++)if((inc[v]&q)===inc[v]&&(par(inc[v]&w)^+(v===0))){
   memo.set(key,0);return 0;
  }
  let val=E+1;
  for(let e=0;e<E;e++)if(!(q>>e&1)){
   let t=1<<e;val=Math.min(val,1+Math.max(f(q|t,w),f(q|t,w|t)));
  }
  memo.set(key,val);return val;
 }
 console.log(k,f(0,0),memo.size);
}
```

## 7. Primary literature and model audit

Cai–Watanabe, author manuscript https://pages.cs.wisc.edu/~jyc/papers/osamu-siam.pdf, Theorem 1 (p.2 visually checked) gives fixed-k Sigma2 time O(n^(k^2) log^(k+1)n), not a subpower translation for unbounded k. Their stringent relativization result warns against a generic PH separation. Göös–Pitassi, https://www.cs.toronto.edu/~toni/Papers/block-sensitivity-journal.pdf, Definition 1 and search-problem discussion, p.3 visually checked: critical block sensitivity is a deterministic query complexity lower bound; Tseitin search used for stronger communication lower bounds. Our hypercube argument is self-contained, not a claim of novelty or constant-degree expander results. Kannan's original result as quoted by Cai–Watanabe fixes k before the language; the requested original Library files give the actual canonical source. The current compiler is an elementary scope-limited composition of transcript and affine pairing lemmas. It can relativize when source predicates and explicit query accounting are retained. Canonical competitors with arbitrary oracle gates would change the source range; no ordinary-to-oracle hardness transfer established. No large constructive useful property against general circuits proved (natural proofs); no low-degree extension-oracle analysis establishing a bypass of algebrization. No ETH/SETH, cryptographic hardness or free oracle calls.

## Sources

- U1594–96 https://github.com/j15marti/pvsnp/blob/3071c687606c47bdacaa527cb7b0ac629fa7950e/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_022347Z_prefix_forced_compact_judge.md
- U0639 https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/indexed_history_agents/12_synthesis_audit/2026-12-11_0002Z_AFFINE_DUAL_RANK_ADMISSION.md
- U1621–22 https://github.com/j15marti/pvsnp/blob/38f530f5934cb7aa8bb7686d0f940cc71a80db7e/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_032615Z_hidden_violation_and_indexed_qresolution_judge.md
- U1639 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_042854Z_shared_guarded_refutation_tree.md
- U1603–04 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_023719Z_hardness_response_floor_and_weighted_patch.md
- U1687 https://github.com/j15marti/pvsnp/blob/2626f4369cdf989955cc7be49ea2b9d8a3cac81b/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_071725Z_indexed_telescoping_parity_admission.md
- U1688 https://github.com/j15marti/pvsnp/blob/f9a5d6f4b8bb9261c95a7f05541af0be5aec8c7f/research/three_spine_agents/B2_levin_mcsp/2026-12-12_072406Z_adaptive_distortion_prefix_admission.md
- pnp U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md
- U0539–40 https://github.com/j15marti/pvsnp/blob/main/latex/williams_resource_transfer_2026-12-09.tex

Status: fixed Sigma2 response-cover compiler and strict succinct-control interface separation proved; canonical coverage and P versus NP remain open.
