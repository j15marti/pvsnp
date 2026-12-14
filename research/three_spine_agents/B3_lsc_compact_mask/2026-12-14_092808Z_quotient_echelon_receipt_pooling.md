# B3: Quotient-echelon pooling of actual PCP receipts

UTC identifier 2026-12-14 09:28:08. P versus NP OPEN. Unconditional scoped same-high implication and exact representation countercontrol; no collapse-derived acquisition.

## 1. Intake
Read current AGENTS.md, coordination directive, targeted current unconditional.txt entries/corrections through U2459, original U2184, U2260, U2268, U2271, U2275/U2276, U2412, U2447, U2456, U2459 and C3 hard-PCPP countertest; historical pnp U1063 (paid channels only); shared PIAC library note in two line windows. Targeted review, not archive-wide certification. U2447 allows one supplied witness to authenticate another address. This run examines pooling several independently adversarial actual receipts, with a common quotient label generator and an echelon bank. U2456 instead addresses high acquisition by bounded treedepth; U2459 counts a different hard protocol source. Neither is assumed to acquire the high root.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/commit/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c
- U2276 https://github.com/j15marti/pvsnp/commit/5c80ea62c860c05519a40e77ffe22990749ed7ba
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2447 https://github.com/j15marti/pvsnp/blob/287810f02c915aacbe02173df8120bb026d7fb4e/research/three_spine_agents/B3_lsc_compact_mask/2026-12-14_082310Z_pcp_receipt_fiber_union_transport.md
- U2456 https://github.com/j15marti/pvsnp/commit/53b390d3d04c0d119caa7da6d47404949f5645a6
- U2459 https://github.com/j15marti/pvsnp/commit/701538448db5cb5119e213279471fe5024d6b707
- C3 https://github.com/j15marti/pvsnp/blob/bd6480654588b86181283b974f2fe3b018bc035f/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_064745Z_pcpp_robust_hard_static_proof_countertest.md (already excludes automatic compact proofs from the efficient PCP theorem alone, with explicit decider premises; not repeated as new).
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex
Primary literature: BGH+05 https://people.seas.harvard.edu/~salil/research/polylogPCP.pdf Definition 2.2 and Theorems 2.5/2.6, text and p.5 image inspected; Williams https://people.csail.mit.edu/rrw/nexp-v-bpp.pdf Theorem 3, p.4 image checked. Classical GF(2) Gaussian elimination credited. Neither PCP theorem supplies the fiber geometry below.

## 2. Exact quotient-echelon compiler (unconditional implication)

Keep literal U2412 H on unchanged U2184 Q1, physical M=m^(A+o(1)), with the actual V, same amplification and same shift generators. Fix legal root v=(B,shifts), actual receipt width W and W_j={w:B(j,w)=1}, P={j:W_j nonempty}. Assume the full high encoding/evaluation budget M^(rho+o(1)), f=kappa=alpha=rho with original slack. No source changes. The common physical certificate c is chosen before u. It consists of an ordinary address-label circuit l(j) with t output bits and an echelon list of b pairs (a_i,w_i) in GF(2)^t x GF(2)^W, with nonzero labels and distinct descending leading pivots. Anchor vectors need not be receipts themselves; every bit is physical. Syntax/width/caps checked.

Define this fixed deterministic low row, after original mandatory replay/positive-receipt tests and immediate acceptance, including equal-address conflict reuse:
1. Start with the common echelon list. For each actual positive occurrence (j,w) supplied in u, compute a=l(j); eliminate a by the existing rows. Whenever XORing a row label, XOR the corresponding full W-bit lift into w. If the remainder label is nonzero, insert the remainder pair at its leading pivot in the ordered list. If zero, discard. Keep the original high inputs immutable. No independent new witness is guessed.
2. For each actual zero address k, reduce l(k) against the resulting rows, simultaneously accumulating a lift from zero. If remainder is nonzero, skip this target. If zero, evaluate actual B(k,lift). Accept if any evaluation returns 1. Otherwise fail the row.
3. Use this as a direct deterministic row (or a paid alternative alongside existing U2447 base/directional rows). All capped failures fail that row, never certify a target.

Soundness for every malicious c: accepting target has an actual legal B witness for a reached zero, thus literal z exists. Immediate branches are exactly R_H's. Equivalently pin every witness variable and deterministic Tseitin gate value of actual B(k,w')=1 to the computed consistent values; singleton clauses satisfy U2271 and no shared free variable has opposite unsafe directions. No untrusted label or linear-map assertion is used as a soundness premise. Full circuit evaluation is cheaper than explicitly building that all-pinned CNF; either is paid.

Coverage premise, NOT required to be verified: there exists a linear map T:GF(2)^W -> GF(2)^t such that every positive fiber is the full coset W_j={w:T(w)=l(j)} for j in P, and T(w_i)=a_i for anchor pairs. No map T needs to be stored or evaluated; it is an existence premise about actual B. Labels outside P may be arbitrary. Row operations preserve T(lift)=label. Echelon insertion spans exactly all anchor labels and actual positive labels; removing a zero remainder does not remove any label-span element. Reducing target label to zero yields a full legal witness for k in P, independent of which genuine receipts the adversary supplied. Conversely no such target is tried when its label is outside the span; non-P targets always fail actual B.

Exact all-u coverage at a fixed y under the premise is therefore:
for every static X subset P whose actual shifted amplified replays all reject,
there is a reached zero k in P with l(k) in span(A union {l(j):j in O_y(X)}),
OR an existing base row authenticates a reached zero (if portfolio includes it).
Here A=span of anchor labels; O_y(X), Z_y(X) are actual reached one/zero sets. Proof: after immediate branches, valid claimed-one witnesses and no repeated-address conflict give O subset P, O disjoint Z. The static completion X=O reproduces every hypothetical adaptive transcript. Conversely a rejecting X subset P gives actual transcripts and any independently chosen genuine positive receipts, with no immediate branch. The quotient test is independent of those choices by the invariant. This uses exactly the original challenges, not canonical witnesses. If other base rows depend only on target address and the same common c, their additional disjunction is exact. No claim for arbitrary other modes.

## 3. Sufficient common-bank acquisition and costs

Let a be the physical label circuit exponent (including input/output ports and evaluation, bounded-word topological evaluation with polylog overhead), t<=M^(theta+o(1)), W<=M^(rho+o(1)), b+1<=M^(tau+o(1)). A common bank of basis labels and lifts for the span of {l(j):j in P} exists with b<=t: select a basis among actual positive labels, pick a genuine witness for each, perform matching row operations on labels/lifts. Existence is sufficient because c is existential before u; no deterministic search asserted. Its echelon form preserves the span and the lift invariant. This bank covers every zero k in P even if the adversary provides no positives. More weakly, the exact rejecting-static condition in Section 2 suffices with any smaller anchor span, using actual positive receipts to fill missing directions. The former construction is an explicit route into U2260 low coverage for any winning root with the coset premise; the latter may save anchor mass but is not implied by winning-root semantics.

All actual shifted replays and positive/zero occurrences number polylog M, as U2412. Anchor list size soft-O((b+1)(W+t)); read and validate pivot ordering once. Only polylog many extra rows inserted. Sorted insertion by scanning or moving list entries costs at most soft-O((b+1)(W+t)) per insertion, and each target reduction costs the same. No quadratic elimination over all b anchors: their echelon form is common existential advice, not constructed by the verifier. Each pivot scan, label XOR and full lift XOR is charged, as are all failed target B evaluations, label circuit calls, actual high replay, source reads, legal padded tape, buffers, and all extra rows. Space no greater than time, with explicit writable copy. Full certificate r=max(a,tau+max(theta,rho)) and direct row q=max(rho,a,tau+max(theta,rho)). No local SAT invocation, no hidden cost of the linear map. If using arbitrary ordinary SAT rows alongside it, pay their actual U2260 row and test costs separately. With strict A*rho<delta<beta<1<A and q<1, e=max(delta,Aq), max(1,e)<A. U2260 excludes simultaneous genuine-FALSE high acquisition and this common low coverage on the final actual code progression.

Illustration ONLY: rho=.50, theta=.30, a=.65, tau=.20 gives q=.70, A=1.21, delta=.61, beta=.98, e=.847. These are not acquired resources. A full basis may need tau up to theta; this illustration assumes the smaller rank-limited bank meets the exact rejecting-static criterion. For example large affine padding dimension does not matter as long as lift width W is paid and quotient span is small.

## 4. Countercontrols

(a) Local strict pooling vs identity or one-source linear-span transport. On two-bit witnesses, let three positive fibers be singleton {10},{01},{11}, labels equal their elements, T identity. A rejecting transcript with positives a,b and zero k needs 11. Neither one-source span contains it; XOR of both produces it. For an exact four-read local verifier, use distinct g,a,b,k with g fiber {00} and accept iff g AND (NOT a OR NOT b OR k). All-one reference proof accepts. A rejecting static assignment either has g=0 (zero anchor vector authenticates g), or g=a=b=1,k=0 (pool authenticates k). This is a local calibration, not an assertion of this pattern on the actual V or against arbitrary pairwise transforms. All-zero challenges remain a real constraint for general V.

(b) Same-V padding refutes automatic coset geometry. Given any legal compact winning B with slack, append two witness bits with allowed patterns 00,01,10 and reject 11, independent of address. Then W'_j=W_j x {00,01,10}; P is exactly unchanged. Every nonempty fiber has cardinality 3|W_j|, not a power of two. No nonempty fiber is an affine coset over GF(2), regardless of the proposed linear map. This root transformation preserves the actual U2412 V, source and proof score; constant gate/port increase plus encoding slack, with high replay at same asymptotic cap. It defeats derivation of the exact coset premise merely from a compact winning root. It does NOT exclude a favorable original B or an explicitly paid normalization that sets these extra bits to zero. The actual high code must allow the padded root within its legal format/cap; otherwise this is a control for that permitted circuit representation only. No claim that all compact high roots are bad.

## 5. Marked contradiction attempt
ASSUME P=NP. First fix actual ordinary explicit QBF2, SAT/search and any fixed explicit PH evaluators, with finite physical exponents, BEFORE selecting fractional scales. U2412's source-correct microscopic PCP V is acquired by the ordinary exponential descriptor-language clock and efficient PCP theorem, not by an assumption that the short descriptor language is PH. No compact B follows. Even for a compact B, supplying a map T and computing l(j) by witness search on the complete actual pinned B costs a declared p_search*rho exponent (plus paid T evaluation), and circuitization overhead must be added. Neither p_search*rho<1 nor small encoded label circuit follows. The padding countercontrol eliminates automatic exact affine fibers for arbitrary winning roots. No general favorable-root geometry or coverage has been acquired. END MARKED CONTRADICTION. High first-tape caps still need actual B. If using the native U2003 profile instead, its Sigma3 f>=.9 and entire first tape cannot be replaced with workspace .5; no such transfer attempted.

PIAC: the same local pooling verifies a final response only once a common physical label circuit, bank and actual B are committed. It does not create a source-correct public-coin protocol for the canonical hard f_(k,n), or bound the adversarial optimized continuation covers. In an ordinary PCP-to-protocol interface without supplied positive receipts, a verifier cannot query P_B for free; pay actual explicit SAT or another proved complete membership test. No PIAC crossing. No relativization or algebrization bypass: elementary linear algebra and exact ordinary B evaluations alone establish no such hinge. No deterministic FLMV inference.

## 6. Executed finite audit
All 42 rank-two linear maps GF(2)^3 -> GF(2)^2, 8 choices each of one anchor lift and two adversarial positive lifts, all 4 target labels: 86,016 checks. 15,120 span misses; 2,016 pooled successes outside anchor-plus-at-most-one-source span; zero discrepancy between explicit enumeration and echelon reduction. Deliberately flip first stored lift bit: 30,240 candidate successes with wrong actual target label were rejected by actual B membership. This is a finite coset-semantic check, not a benchmark of actual V or asymptotic proof acquisition.

Reproduction (JS):
```js
const parity=x=>{let p=0;while(x){p^=1;x&=x-1}return p};
const label=(x,a,b)=>parity(x&a)+2*parity(x&b);
const pivot=x=>31-Math.clz32(x);
function reduce(t,w,rows){for(let [a,b] of rows)if((t>>pivot(a))&1){t^=a;w^=b}return [t,w]}
function insert(t,w,rows){let [r,v]=reduce(t,w,rows);if(r)rows.push([r,v]);rows.sort((a,b)=>pivot(b[0])-pivot(a[0]));}
let maps=0,checks=0,spanMiss=0,pooledOnly=0,fail=0,malicious=0;
for(let a=1;a<8;a++)for(let b=1;b<8;b++)if(a!==b){maps++;
for(let c=0;c<8;c++)for(let x=0;x<8;x++)for(let y=0;y<8;y++){
let rows=[];insert(label(c,a,b),c,rows);insert(label(x,a,b),x,rows);insert(label(y,a,b),y,rows);
let all=new Set(),pair=new Set();
for(let s=0;s<8;s++){let w=(s&1?c:0)^(s&2?x:0)^(s&4?y:0);all.add(label(w,a,b));if((s&6)!==6)pair.add(label(w,a,b));}
for(let t=0;t<4;t++){checks++;let [r,w]=reduce(t,0,rows);if(!!r===all.has(t)||(!r&&label(w,a,b)!==t))fail++;if(r)spanMiss++;if(!r&&!pair.has(t))pooledOnly++;
let bad=rows.map(([l,v],i)=>[l,v^(i===0?1:0)]);let [r2,w2]=reduce(t,0,bad);if(!r2&&label(w2,a,b)!==t)malicious++;
}}}
console.log({maps,checks,spanMiss,pooledOnly,fail,malicious});
```

Next smallest target: for the actual favorable PCP V (not a generic source-preserving wrapper), acquire a compact B whose positive fibers admit a cheap common label circuit and low-rank common quotient, or derive a sound normalization into that model with full coverage. Without this, the exact pooled compiler only weakens the low premise. High remains first priority. No P versus NP separation.
