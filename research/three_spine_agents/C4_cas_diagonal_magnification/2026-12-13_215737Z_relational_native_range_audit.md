# C4: Relational native-challenge range diagonal and exact source/progression audit
UTC iteration 2026-12-13 21:57:37. P versus NP OPEN. Unconditional scoped exclusion of a proposed HIGH-acquisition interface on unchanged U2184, not general alternating lower bound or priority claim.

## 1. Intake
Read current AGENTS.md, README opening, registry relevant entries and tail through U2287, unified 2130Z directive, originals U2184, U2260, U2268, U2271, U2275/76, U2284/85/87 and historical pnp U1063 (charged fractional-call accounting; obsolete old SAT boundary not reused). Targeted, not archive-wide certification. U2287 excludes cheap deterministic native universal-tape generators. A possible escape is a nondeterministic, relation-valued native tape selector, where deciding or producing an output can be expensive but checking a claimed output is cheap. Test this escape directly on the final selected code progression. This addresses HIGH acquisition; no new low grammar assumed.

Sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/commit/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c
- U2276 https://github.com/j15marti/pvsnp/commit/5c80ea62c860c05519a40e77ffe22990749ed7ba
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2285 https://github.com/j15marti/pvsnp/blob/458d65acdb86ed9e9bf6d3152a5c59f4599e414d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_213925Z_direct_high_family_root_absorption.md
- U2287 https://github.com/j15marti/pvsnp/blob/f3315c6f307dfb7800e24b80cd777087ae22becb/research/three_spine_agents/C3_cas_speedup_space/2026-12-13_214850Z_native_universal_range_diagonal.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Literature: Chandra-Kozen-Stockmeyer, Alternation, JACM 1981, doi:10.1145/322234.322243 (publisher abstract); Williams, Alternation-Trading Proofs, https://people.csail.mit.edu/rrw/automated-lbs.pdf, p A:21 Theorem 5.2 visually verified (robust local completeness, not a new deterministic bound); Korten, Range Avoidance and the Complexity of Explicit Constructions, https://eatcs.org/beatcs/index.php/beatcs/article/view/825 (author survey abstract, classical range avoidance credited); Baker-Gill-Solovay, doi:10.1137/0204037 (publisher abstract). The result below is a direct finite range argument applied to the exact diagnostic interpreter.

## 2. Relational native-range diagonal (unconditional)
Keep EXACT U2184 constants rational A>1, 0<delta<beta<1, fixed Q0 and Q1 bit-local ordinary decoders, physical high M=m^(A+o(1)), original pair enumeration j=nu_2(m), totalized m^A low interpreter. Write D'(m)=exists a forall y R_D(m,a,y), where a includes outer v and the selected low code's first choices; Q1 TRUE iff D'. A native NO game is forall a exists y NOT R_D.

Fix an ordinary uniform deterministic total relation checker V(m,w,u,x,c) with all legal widths uniformly computable from m: w in {0,1}^W, u in {0,1}^U, x in {0,1}^N, c in {0,1}^C. Here x is the first N bits of the selected low code's own existential segment after the outer-v padding. N=floor(m^(A*d)), d<1. Let P_m(a) denote this projection. The relation may have multiple witnesses and outputs; it may check a source-bound computation receipt, with all source reads through actual fixed Q1 bit decoder, not query a semantic answer. Define
 S_m(w,u)={x: exists c V(m,w,u,x,c)=1},
 I_m=union_{w,u} S_m(w,u),
 T_m=exists w forall u [S_m(w,u) nonempty].
Assume max(d,kappa,alpha,r,g)<1 where W<=M^(kappa+o(1)), U<=M^(alpha+o(1)), C<=M^(r+o(1)), and total V checking time <=M^(g+o(1)) on every legal tuple, including rejected receipts, full physical access, source decoding, parsing, initialization and routing. V must be totalized and satisfy these bounds also on the actual selected code. No output finder or range enumeration is required. W,U,C may exceed logarithmic sizes. No presumption of fixed-PH membership on binary m.

Consider the exact relational native-tape substitution game
 H_V(m)=exists w forall u exists (a,c,y) [V(m,w,u,P_m(a),c) AND NOT R_D(m,a,y)].
This is a semantic target using complete legal native tapes; its full evaluation is NOT claimed to meet high clock f. A proposed faster high verifier may try to compute its selected tails, and is subject to the following exclusion if it accepts every true restricted tail (or agrees with H_V). Any added guard may instead decline true restricted tails, but then its own genuine-FALSE coverage must be proved independently.

THEOREM. There is ONE fixed positive-natural-density progression of m, on all sufficiently large members of which
 Q1(m) TRUE iff I_m != {0,1}^N,
 H_V(m)=T_m.
In particular, if I_m is proper and T_m=1, every true restricted-tail-complete candidate accepts a genuine TRUE Q1 and is not family-sound. If all fibers nonempty, all roots win H_V. The theorem applies even if no cheap deterministic output generator is available. A sufficient missing-range condition, allowing witness tapes C >= N, is
 W+U+log2 B_m<N, where |S_m(w,u)|<=B_m for every pair and B_m>=1.
Alternatively W+U+C<N suffices by direct seed counting ONLY if V is single-valued in x for each fixed (w,u,c); arbitrary relation V requires the support-size bound. This distinction is important.

Proof. Fix V and all caps first. Define one ordinary low code L_V(m,v) ignoring the supplied outer v:
    choose existentially x, N physical bits
    choose universally w',u',c' at the complete legal widths
    return NOT V(m,w',u',x,c')
Malformed widths/clock violations use the original fixed legal padding and totalized convention; on conforming inputs exact V is used. Choose second code B to be the exact ordinary Pi3 complement of the proposed fixed H if one has been supplied, or a fixed dummy otherwise. If studying H_V itself use its exact complement (it has a fixed ordinary polynomial implementation using the actual D' interpreter and full physical native choices). L_V need not be sound on Q0, and we do not use the capped B simulation. It is fixed before knowing the index j* of (L_V,B) in the ORIGINAL enumeration. This is not a new family. If V reads Q1 bits, these are generated syntactically by the original decoder; executing the code whose description appears in a generated formula is never part of evaluating a bit. No semantic recursion or free self-reference allowed.

On nu_2(m)=j*, every sufficiently large m fits the actual m^A simulation clock. Branch work is at most soft-O(m^delta+N+W+U+C+T_V), strictly below m^A with slack. U2184's defining equality therefore gives
 D'(m)=exists x forall (w',u',c') NOT V(m,w',u',x,c')
      iff some x is outside I_m.
For any actual legal native first tape a with P_m(a) in S_m(w,u), choose c authenticating its relation and choose the native second tape y whose low-code universal choices equal (w,u,c), with legal ignored padding. Then R_D=NOT V=0. Conversely the conjunction defining the restricted tail cannot pass if S_m(w,u) empty. Every x in a nonempty fiber has a legal extension a (all remaining physical native bits can be padded); the matching y proves the tail. Thus exists(a,c,y)[...] iff S_m(w,u) nonempty. H_V=T_m. All branches, not merely selected witnesses, obey declared ordinary semantics. Cardinality of the image is at most 2^(W+U) B_m, proving the sufficient strict inequality. Density is 2^(-j*-1) for fixed j*, in integer m, not raw formula density. QED.

This generalizes U2287 only to the declared relation checker. For example a source-bound certified output with uniquely determined x may need a large proof c of correctness. The proof above never enumerates these certificates, because the low code universally challenges one physical c at a time. Even C>=N does not destroy the range bound when per-fiber output multiplicity is small. It does not exclude arbitrary Sigma3 verifiers or high simulations whose semantic relation is not native-tape substitution.

Exact additional consequence on this same progression: the relational game is sound and complete precisely if global surjectivity (I_m equals the full cube) iff T_m=1. Total fibers alone cannot give this; neither can surjectivity alone.

## 3. Controls, budget, and actual raw-source binding
Example prospective d=.85, kappa=.5, alpha=.8, r=.90, g=.95 with singleton or <=2^(M^(.82+o(1))) output multiplicity per seed pair. Then W+U+log B_m<N eventually, while C can exceed N. The low code fits M^(.95+o(1)) (plus outer m^delta), so at A=1.21 the .95 contribution is m^1.1495. This is a counterexample to acquisition through a total relation-valued generator with those actual caps, not an achieved high profile. If V's verification exceeds the clock, or if union covers every projected tape, this particular negative theorem does not apply. The full H_V includes N-bit output projections or a virtual tape and exact legal y; no high f saving is inferred from the low cost.

Same ordinary uniform bounded-word indexed RAM with O(log M)-bit words; input descriptors and legal physical choices are immutable, but any copied buffers counted. On the same implementation S_bit<=soft-O(T_bit), cumulative mutable bit footprint CM_work<=(T_bit+1)(S_bit+1), including actual checking, failures, setup, and output. No independent unrestricted CM or deterministic FLMV exclusion. A pointer to x is not a short explicit query. No SAT query is used here.

Countercontrols: with two roots, two challenges, four outputs, take all fibers={0}: total but not surjective, hence false NO. Take fibers S00=S11=full cube and S01=S10=empty: surjective but no total root, hence genuine FALSE missed. Take every fiber the full cube: seed count alone proves nothing for a multivalued relation even when W+U+C<N. A sound partial candidate can reject every true restricted tail, e.g. always reject, so tail completeness cannot be omitted. If a common proof is chosen before u rather than per-u, nonempty fibers do not necessarily supply it; that is a different quantified acquisition obligation. No transfer between different code-pair progressions.

Raw lift audit: for an actual raw formula X, a high descriptor-aware sound H can existentially guess canonical m and its actual first tape, check expected physical length and legality, then universally choose both u and raw address i. The matrix is actual equality X[i]=Q1(m)[i] AND R_H(m,v,u,z), with z after both universal choices. For any incorrect guessed m whose generated string differs from X, a genuine address falsifies the branch independently of z. Length and address caps use actual input length and U2184 length-regular bit-local decoder; out-of-range optional indices may pass only after mandatory validation. On actual X=Q1(m), the equality challenge is always true; it adds only polylog work and first-tape bits, preserving all strict high exponents. A low compiler for actual descriptor R_H can be lifted by conjoining that SAME raw bit equality in its universal checker, without enlarging common c or changing dependencies. For any c, passing every challenge binds to the actual raw source and implies each genuine tail. Coverage on canonical raw X transfers with same c, but no new coverage is supplied. A deterministic full equality scan would cost Omega(M) on arbitrary raw strings, and is not part of this alternating lift. U2184's Q0 lift analog additionally charges its physical outer v (delta). Do not require raw-source lift to establish the descriptor-only diagonal.

## 4. Closure and fixed-exponent audit
MARKED CONTRADICTION: Assume P=NP. Fix actual ordinary polynomial exact SAT, QBF2 and any finitely many other fixed-PH evaluators, including actual exponents, before selecting fractional scales. The baseline exact H0 constructs actual Q1 and returns NOT the fixed QBF2 evaluator, with full explicit M cost and arbitrary actual polynomial exponent. Hnat (U2285) has dummy first tape and the native complement at f=1. Neither meets the requested strict Af<beta. Trying to replace the universal native tape by a small-output, nondeterministically verified total relation V does not acquire H: if it fits the stated checking caps, the preceding fixed low-code construction refutes family soundness of any tail-complete restricted candidate. A collapse-derived deterministic output finder is not necessary for this counterexample, and qualitative collapse does not establish a new non-native semantic simulation or the rate inclusion U2284. END MARKED CONTRADICTION.

U2260 original identities: use exact complement B, strict Af<beta and A*kappa<delta, padding with ignored bits, and low soundness on EVERY legal Q0(m,v) to infer D'<=H<=1-D'. The present relational attack is a direct Q1 identity, not an invocation of that low soundness or an optimistic refutation as sound low admission. U2275/76 use different selected codes and opposite soundness/completeness directions. U2285 alternative root absorption permits arbitrary high branch exponent but still requires max(kappa,q)<1 and actual common-c coverage; it does not prove it. U2268/U2271 remain possible low modes only for an actual acquired H and independently proved source-bound gluing. Neither acquisition obtained in this run. Next smallest target: derive a non-native-tape semantic high simulation for the actual U2184 interpreter at U2284's fixed rates, with the full first existential tape and physical branch budget. Do not substitute generated-range completeness, totality of an NP selector, or source membership authentication for genuine FALSE coverage.

## 5. Executed exact finite audit
Python enumerated 65,536 two-root/two-challenge/four-output support relations. Exact missing-range and row-totality identities checked; 14,911 nonsurjective, 14,270 false NO cases, 320 surjective/no-total-root cases, 50,946 sound-and-complete combinations, zero discrepancies. Independently 512 projection comparisons across 256 two-challenge/two-output/two-witness Boolean relations. Code:
```python
from itertools import product
counts=[0,0,0,0,0]
for mask in range(1<<16):
    R=[[{x for x in range(4) if mask>>(4*(2*w+u)+x)&1}
        for u in range(2)] for w in range(2)]
    I=set().union(*(s for row in R for s in row))
    D=any(all(x not in s for row in R for s in row) for x in range(4))
    H=any(all(bool(s) for s in row) for row in R)
    assert D==(len(I)<4)
    for w,u in product(range(2),repeat=2):
        for x in R[w][u]:
            assert any(x in R[a][b] for a,b in product(range(2),repeat=2))
    counts[0]+=1; counts[1]+=D; counts[2]+=D and H
    counts[3]+=not D and not H; counts[4]+=H==(not D)
assert counts==[65536,14911,14270,320,50946]
for mask in range(256):
    V=lambda u,x,z:bool(mask>>(4*u+2*x+z)&1)
    I={x for x in range(2) if any(V(u,x,z) for u,z in product(range(2),repeat=2))}
    for x in range(2):
        assert (x in I)==any(V(u,x,z) for u,z in product(range(2),repeat=2))
```
These are finite checks of semantics, not execution of the full U2184 bit-local compiler or asymptotic proof certification.

## 6. Scope
This is a classical range/diagonal argument and compatible with suitably relativized interpreters. Ordinary bit-local Cook reductions do not freely encode arbitrary external oracle gates. U2284 supplies a separate matched relativized countermodel to its rate contract. No demonstrated bypass of relativization or algebrization; no large constructive useful property or natural-proofs bypass. No ETH/SETH, cryptographic assumption, exact #SAT or free oracle. No unrestricted SAT lower bound, no actual high acquisition, no low acquisition and no separation.