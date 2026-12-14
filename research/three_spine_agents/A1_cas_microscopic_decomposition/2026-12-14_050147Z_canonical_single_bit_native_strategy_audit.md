# A1: Canonical single-bit native strategy discrepancy and decision-only escape

UTC run identifier 2026-12-14 05:01:47. P versus NP OPEN. Unconditional scoped implication of a specified ordinary polynomial evaluator, not family-wide high acquisition.

## 1. Intake and target

Read current AGENTS.md, relevant README, unified coordination directive, relevant unconditional entries/corrections and tail through U2394, original U2184, U2260, U2268, U2271, U2275, U2276, U2284, U2373, U2392, U2393 and U2394 (targeted sections), and pnp U1063. Latest peer U2394 supplies length-sensitive discrepancy for LONG native second choices. Here test a different attempted high-acquisition inference: short individual native responses and a logarithmic effective challenge domain imply a small common strategy or authenticated positive support bank. This fails even when only ONE relevant response bit exists per challenge, and its correct value is unique. The proof uses U2394 rather than claiming priority for its counting lemma. No new all-family H is asserted.

Original sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2373 https://github.com/j15marti/pvsnp/blob/e040e632393813df44f19936f956ba1d591d5baf/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_033348Z_certified_graph_selection_common_progression.md
- U2392 https://github.com/j15marti/pvsnp/blob/13dab28577b8712c73b19500d473b5d34ed83a4e/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_045105Z_native_choice_hardness_semantic_escape.md
- U2394 https://github.com/j15marti/pvsnp/blob/c354be656f508ecf330bbb742ab29756aca96dfe/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_045856Z_native_partial_prediction_discrepancy.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Literature: Murray–Williams, On the (Non) NP-Hardness of Computing Circuit Complexity, https://theoryofcomputing.org/articles/v013a004/v013a004.pdf section 4.3, printed p17 visually inspected; exact nondeterministic truth-table membership in Sigma2P, not hardness. Impagliazzo–Kabanets–Wigderson easy-witness paper and Murray–Williams extension https://eccc.weizmann.ac.il/report/2017/188/ abstract checked: their circuit-size premises are not supplied by qualitative collapse on a logarithmic descriptor. U2394's concentration argument checked: summing 2^l * 2 exp(-2(l+2)) over l>=0 gives <1. Classical canonical selection, description counting and finite concentration credited.

## 2. Canonical one-bit strategy theorem (unconditional implication)

Fix the EXACT U2394 circuit-pair encoding, with physical size l counting every gate, wire, port and framing. The two circuits define signed supports A_b(i)=exists w C_b(i,w); exactly one supported sign predicts, both or neither abstains. For N=2^k>=4 let P_N(T) be U2394's HARD-DISC property: every legal description of length l<=floor(N/2), predicting d>0 indices, with a correct, satisfies (2a-d)^2 < 4d(l+2). P_N exists for every N by U2394 and is a fixed Pi2P predicate on explicit (1^N,T). The exact membership follows by guessing both acceptance tables plus witnesses for claimed positives and universally checking claimed zeros, then testing a violation. Thus no exact #SAT evaluation is used.

Let T_N be the lexicographically least table satisfying P_N. Define the FIXED ordinary language BIT(1^N,i,b) for legal N, index i and Boolean b by

    exists T [ P_N(T) AND T[i]=b AND
               forall T' (T'<lex T implies NOT P_N(T')) ].

This belongs to Sigma4P: P_N is Pi2P, the final minimality condition is Pi3P, and they combine into Pi3P followed by the leading existential T. Both signs have the same characterization; on legal inputs exactly one is true, so BIT is also in Pi4P (malformed inputs handled explicitly). Input length Theta(N), not log N. Fix one actual ordinary exact deterministic BIT evaluator D with charged polynomial time O(L^h), integer h>=1 including all model translation. This is a specified evaluator premise, not an asserted unconditional P algorithm.

Keep EXACT U2184 A>1, 0<delta<beta<1, selector j=nu_2(m), nominal high clock m^A, physical M=m^(A+o(1)). For any fixed rational 0<d0<1/h, chosen AFTER D,h, put n=bitlength(m), k=max(2,floor(A*d0*(n-1))), N=2^k. Then N=M^(d0+o(1)). One fixed selected low code L_bit has the actual matrix

    ignore the outer v and unused legal padding;
    existentially choose i in {0,...,N-1} (k relevant bits);
    universally choose b in {0,1} (one relevant bit);
    construct complete (1^N,i,b);
    return NOT D(1^N,i,b).

All other choice tape bits are ignored in the selected code, not redefined in the original bounded interpreter. Physical branch work of the selected code, including explicit unary writing, copies, arithmetic, source/selector decoding, fixed interpreter overhead, failed work and even charging the supplied m^delta padding, is soft-O(N^h+m^delta+polylog m)=o(m^A). Choose a fixed dummy Pi3 B0 and actual enumeration index j* for (L_bit,B0). On its positive-density progression nu_2(m)=j*, all sufficiently large m simulate exactly. For each i exactly one b is accepted by D; therefore D'=exists v exists i forall b NOT BIT=0. Q1 is genuinely FALSE, and in its LITERAL complementary native game the unique relevant accepting response bit at index i is T_N[i]. All irrelevant padded challenge bits can be fixed to zero. This is a restriction of the actual game, not a new source.

For any fixed r<d0, an ordinary encoded signed predictor pair of length M^(r+o(1)) (including hardwired m, advice and paid projection of the native tapes onto i) is eventually eligible. If it predicts a constant fraction of all N relevant challenges, its conditional advantage is bounded by M^(-(d0-r)/2+o(1)) via U2394. In particular a TOTAL correct predictor is impossible. Every perfectly correct partial pair covers d<4(l+2) indices, and a common explicit bank of such individually sound partial pairs covering all relevant i requires Omega(N) total physical mass including per-record framing. A shared implementation can be treated as one pair only if its entire actual projection is compiled into that encoding. No lower bound on an external uncharged selector or a different semantic decision algorithm. The result holds for per-input nonuniform advice, and each local existential receipt may depend on i.

Key distinction from U2392/U2394: there is no long relevant response to reconstruct at ANY challenge. Hardness belongs to the function mapping challenges to the unique one-bit response. A scheme granting both possible signs has full existential coverage but is NOT a sound positive envelope with all support authentic.

## 3. Actual high and same-high low on the calibration slice

For a genuinely subcritical comparison choose d0<beta/(A*h), after h. Let m0 be a fixed sufficiently large cutoff for exact selected-code simulation; existence follows from fixed slack, no claim of an effective runtime-bound extractor. Define a fixed ordinary verifier H_bit with empty leading root, a k-bit universal index and one final bit, matrix:

    R_bit(m,empty,i,b):
        reject unless m>=m0 and nu_2(m)==j*
        construct the physical (1^N,i,b)
        return D(1^N,i,b).

This is family-sound on EVERY m, complete on that slice only. It implements the exact relevant native response, not an untrusted substitute. Entire first tape kappa=0, universal alpha=0 up to subpower, branch f=h*d0 with slack; Af<beta and A*kappa<delta. On this same realization storage is at most soft-O(N^h) bits (plus polylog framing); native bit-round CM bound <=(T_bit+1)(S_bit+1), not a circuit-move identity. All relevant tape writing and evaluation costs paid. No need to acquire any global strategy to run H_bit. For the exact frozen tail of H_bit the existence of b is proved for every legal i on the slice, and fails off it. Hence low q=0 using the selector and cutoff, rejecting any complement-code mismatch per U2260, no common c. This is an exact semantic factor, not an unchecked claim of bit-level reconstruction. An even simpler decision-only high H_slice replaces the matrix by the same selector test with empty choices, f=kappa=alpha=q=0. It does not recover any T_N bit.

Neither high is complete on Q1. In particular its actual final (L,complement H) progression must not be conflated with j*. U2260's missing coverage remains. This example demonstrates why small individual responses do not imply a cheap common support generator, and why making the native strategy hard does not establish hardness of NO decision. It is a countertest to one proposed inference, not an alternative closing spine.

## 4. Marked contradiction attempt

ASSUME P=NP. Fix actual ordinary deterministic BIT, SAT and explicit QBF2 evaluators and their finite exponents h,p,P2 FIRST. BIT lies in fixed PH at the explicit unary scale, so D exists under the assumption. Choosing d0 afterward gives the above calibration. It invalidates the inference “each native response is short, so an arbitrarily small encoded common strategy or positive-envelope generator follows from collapse.” It does not imply that every r<1/p fails: the relevant threshold d0<1/h may be smaller. Nor is reconstructing this literal strategy necessary for H_C (U2373) or arbitrary H, as H_slice demonstrates. The full-family exact native complement still has f=1 (upper exponent), kappa=0, alpha<=1; the fixed explicit QBF2 evaluator costs M^max(1,P2)+o(1). No derivation of Af<beta for all genuine FALSE sources. Under U2284 the sufficient all-FALSE milestone remains the fixed-rate Pi2-to-Sigma3 inclusion, not qualitative PH collapse on the explicit scale. U2383 supplies an oracle countermodel to generic rate collapse, not an ordinary QBF lower bound. END MARKED CONTRADICTION.

Keep literal U2373 H_C as the shared conditional candidate: common certified source-sound acyclic graph and signed receipt B, output receipt, universal actual node/sign/receipt, existential actual forcing pattern and parent receipts. Its branch and entire first tape caps are r provided all acquisition premises hold. No proof those favorable graphs exist with adequate compact support for all FALSE sources; this report does not modify R_C. U2268 positive envelopes must preserve every admitted sign; the example does not preclude decision-only envelopes. U2271 directional gluing is not invalidated, nor acquired for the final actual H.

## 5. Exact adversarial audit (executed)

Abstract finite description family with six length-labelled ternary predictors obeying the per-length 2^l bound: enumerated all 65,536 tables at N=16, found 65,228 eligible, least integer-coded table 7; verified both signs for every one of 16 positions (32 checks). Integer bit order is fixed as the test's lex ordering. Separately all 4,096 combinations of 4-bit table and signed-support configuration: 256 sound cases satisfy errors of one-sign completion <= number of holes; 240 configurations have complete existential coverage with at least one conflict, confirming the distinction. This is an abstract finite check, NOT physical circuit-size enumeration or a benchmark of D.

Reproduction:
```python
from itertools import product
N=16; mask=(1<<N)-1
preds=[(0,mask,0),(1,mask,mask),(1,mask,0xAAAA),
       (2,0x00FF,0x0055),(2,0xFF00,0x5500),(2,0x0FFF,0x0111)]
assert all(sum(p[0]==l for p in preds)<=2**l for l in range(3))
def good(T):
    for l,s,b in preds:
        d=s.bit_count(); a=d-((T^b)&s).bit_count()
        if d and (2*a-d)**2>=4*d*(l+2): return False
    return True
G=[t for t in range(1<<N) if good(t)]; T=G[0]
assert all(not good(t) for t in range(T))
assert all([b for b in (0,1) if any(((t>>i)&1)==b and
           all(t<=s for s in G) for t in G)]==[(T>>i)&1] for i in range(N))
print(len(G),T)
checked=sound=conflict=0
for t in range(16):
    for a in product(range(4),repeat=4):
        checked+=1
        pred=sum(((x>>1)&1)<<i for i,x in enumerate(a))
        if all(x & ~(1<<((t>>i)&1))==0 for i,x in enumerate(a)):
            sound+=1
            assert (pred^t).bit_count()<=a.count(0)
        if all(x&(1<<((t>>i)&1)) for i,x in enumerate(a)) and 3 in a:
            conflict+=1
print(checked,sound,conflict)
```

## 6. Status and next edge

High acquisition OPEN; same-H low coverage on the final diagnostic progression OPEN. The direct useful lesson is that even one-bit native replies can encode a hard global function while exact tail feasibility is trivial. The next smallest target is a semantic acceleration of the ACTUAL U2184 interpreter (U2284), or a proof-certified favorable graph for U2373 that preserves decision rather than literal response bits; test any concrete proposed rule against arbitrary selected codes before optimizing its receipt verifier. No general exclusion of arbitrary H. Review targeted not archive-wide recertification. Counting and canonical PH selection have no demonstrated nonrelativizing or nonalgebrizing hinge; any oracle extension requires matched explicit cost and circuit grammar. No natural-proofs bypass claimed, no hardness assumption, ETH/SETH or exact #SAT. No P versus NP resolution.
