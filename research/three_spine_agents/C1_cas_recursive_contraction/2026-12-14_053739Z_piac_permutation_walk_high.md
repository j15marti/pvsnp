# C1: Permutation-walk sampling for uniform PIAC high acquisition

UTC run identifier 2026-12-14 05:37:39. P versus NP OPEN. Unconditional compiler implications, not acquired protocol or separation. Classical expander Chernoff, permutation walks, Lautemann covers and AM containment credited; no literature-priority claim.

## 1. Intake

Read current AGENTS.md, targeted README, relevant unconditional.txt entries and tail through U2403, coordination directive, original U2184/U2260/U2268/U2271/U2284/U2304, U2401/U2402/U2403, registry U2275/U2276, pnp U1063, and the full shared PIAC library note. Targeted review, not recertification of all archive. U2402 pays B_i*l_i independent sample bits on the quantified tapes; U2403 universal translated lists avoid a first commitment but require translated covers and full list tapes. Reduce *quantified* physical randomness, not the full sampled tree. Same original Q1 and enumeration. Each proposed high below has its own exact literal matrix and its own same-H low/progression; no switching after codes are fixed.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2304 https://github.com/j15marti/pvsnp/blob/d8b2e0d26ef7b929feb0df1ae50d0e9d18556159/research/three_spine_agents/C5_cas_lsc_integration/2026-12-13_230002Z_affine_shift_high_acquisition.md
- U2401 https://github.com/j15marti/pvsnp/blob/3fbc2cbdd242c246f658b326a0e39a707d83a9f6/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-14_052510Z_cacc_piac_coefficient_congruence.md
- U2402 https://github.com/j15marti/pvsnp/blob/70dc780afb5add988594617498fff2584f7aa405/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_053109Z_piac_uniform_sampled_game_high.md
- U2403 https://github.com/j15marti/pvsnp/blob/743122958011fac8d885804377a51215d9a70ea1/research/three_spine_agents/B3_lsc_compact_mask/2026-12-14_053219Z_shifted_sample_tail_pins.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (explicit charged channels only; old general SAT frontier not reused)
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Healy, Randomness-Efficient Sampling within NC1, March 2007 https://www.alexhealy.net/papers/sampler.pdf, Theorem 1 p.3 visually inspected, exp(-epsilon^2(1-lambda)B/4) two-sided concentration for [0,1] functions on stationary expander walks. Gabber-Galil, Explicit Constructions of Linear-Sized Superconcentrators, JCSS 22 (1981), 407-420, DOI https://doi.org/10.1016/0022-0000(81)90040-4 (bibliographic abstract checked), precise construction and bound independently checked in Hoory-Linial-Wigderson survey https://www.ias.edu/sites/default/files/math/csdm/05-06/shoory_expander_graphs_and_their_applications.pdf printed p69 visually inspected. Gillman https://doi.org/10.1137/S0097539794268765; U2304 additive shift proof credited.

## 2. Permutation-walk theorem (unconditional implication)

Retain exact U2184 Q1(m), M=m^(A+o(1)). Suppose a single fixed ordinary public-coin protocol decides NO on this family with original causal optimum >=2/3 on required genuine FALSE, <=1/3 on every TRUE. Fix r random rounds, padded independent uniform bit seeds of widths l_i, prover words as in PIAC, terminal ordinary verifier, complete paid branch work N including all transcript/source/read/format costs. No free oracle. All length/cap functions fixed and uniformly computable within claimed work; if explicit compilation is separately expensive charge it. Use actual Q1 generator. Let L=prod B_i, N<=M^(v+o(1)), B_i<=M^(b_i+o(1)), l_i+1<=M^(c_i+o(1)); v bounds every seed width. Use integer caps with strict slack. r fixed.

A. Compressed-seed U2402: take sample counts sufficient for U2402 forward concentration (constant enlarged for spectral gap). Then one ordinary Sigma3 high H+ has
  nu=v+sum b_i, rho=max_i(max(b_i,c_i)),
  f=nu, kappa=alpha=rho
as sufficient upper exponents. The U2402 dual H- separately has f=nu+rho, kappa=0, alpha=rho. This replaces rho_ind=max_i(b_i+c_i); no smaller full-tree nu claimed.

B. Universal edges, existential common starts: if K_i is the full unshifted sup-norm epsilon_i/4 cover of ALL original optimized continuation functions at round i (all histories including cheating and actual prior seeds), choose
  B_i^* >= C*r^2*(log2 K_i + l_i + log2(r+1)+1)
for a sufficiently large fixed C, using uniform conservative bounds. For general epsilon_i with sum<=1/12 use C*epsilon_i^-2 in place of C*r^2. Equivalently full transcript-count bound includes all preceding actual challenge bits, not just preceding list indices. If log K_i+1<=M^(h_i+o(1)), then b_i^*=max(h_i,c_i) suffices. There is a fixed ordinary high H_edge in Pi2 (view as Sigma3 with dummy first block):
  f=v+sum b_i^*, kappa=0, alpha=max_i b_i^*.
No enumeration of shifts and no translated-cover premise. All starts shared across each round; full start and response costs paid in last existential tape and matrix. With independently fixed p-exponent ordinary SAT evaluator in robust model, each orientation has exact same-H low at q<=p*(f+epsilon) for fixed positive epsilon, as in U2402. U2260 exclusion applies if Af<beta, A*kappa<delta, q<1. This is an acquisition implication, not an actual gap protocol for the whole source.

## 3. Proof

Let l_i'=2*ceil(max(1,l_i)/2), d_i=2^(l_i'/2). Use the eight permutations (x,y)->(x +/- 2y,y), (x +/- (2y+1),y), (x,y +/- 2x), (x,y +/- (2x+1)) modulo d_i. Add eight identity labels, making the lazy 16-regular multigraph. Its nonconstant normalized eigenvalues lie in [0,(1+5sqrt(2)/8)/2], uniformly below one. Each label is a permutation, projection to the first l_i bits maps uniform vertices to uniform original seeds, including odd l_i or zero. No materialized exponential graph. The walk consists of a uniform l_i'-bit start and B_i-1 independent four-bit labels. Each move costs O(l_i'+1) bit operations using modular addition/subtraction on actual bits (bounded word simulation no worse). Output all projected vertices, paying O(B_i*(l_i'+1)) including buffers. Total list generation and all leaf evaluations, causal prefix routing, exact threshold, formats, strategy choices and original source access are bounded by soft-O(N L); every list width <=N, every B_i<=L. A vertex-label permutation is crucial for part B.

A. For a fixed original continuation f:seed->[0,1], pull back by projection. Healy Theorem 1 gives failure <=2exp(-epsilon^2(1-lambda)B/4). Union bound over U2402's relevant histories after previous lists, including all dishonest earlier prover words, or over full semantic net centers. The independent walk tapes at distinct rounds preserve forward conditioning. Approximation transfers from an epsilon/4 cover by triangle inequality, and backward max/average comparison gives root error <=1/12 on good walk tapes. Choose total failure eta=M^(-C0) with C0>rho+3; increasing sample counts by O(r^2 log M) changes no positive exponent. Define exact deterministic W(m,a,s) by expanding walk seed a into lists, reading a complete causal sampled strategy s (shared earlier messages, independent final responses only where causal), and checking >=ceil(L/2) accepted leaves. Duplicate challenge paths may be merged by paid sorting or treated with separate position labels; identical observable histories have identical suffix games, so optimum unchanged. The full seed dimension is R=sum_i(l_i'+4(B_i-1)), exponent rho rather than rho_ind. No randomness remains in W. Let S={a:exists s W(m,a,s)}. On TRUE density(S)<=eta; on required FALSE density(S)>=1-eta. U2304/U2402 cover proof now works on F2^R, not expanded list space. Let d=ceil(log2(R+1)), K=2^d>R. Dense S has d-generator translate cover: add a vector reducing uncovered density to its square or less by averaging intersection with translate. Thin S has no such cover because K*eta<1. Define
  H+: exists g_1,...,g_d forall y exists(t,s):
      validate all fixed widths/caps
      a=y XOR sum_j t_j*g_j
      return W(m,a,s).
For H- universally choose d full generators and existentially choose y and K strategies, verifying W on every translate; density complement argument exactly U2402. Cost of K loops paid. First tape includes every generator for H+, not just its rank. This proves A.

B. Define H_edge:
  first existential tape: dummy
  universal u: one actual list of B_i^*-1 four-bit labels per round i
  existential z: one l_i'-bit initial vertex per round plus complete causal sampled strategy
  deterministic matrix:
      enforce physical tape widths and clock/cap legality
      expand each walk using its one shared initial vertex and actual u
      evaluate original leaf matrix on actual Q1 at every sampled leaf
      accept iff count >=ceil(L^*/2).
For YES, fix arbitrary u. Each fixed label sequence acts by a permutation at each position; independent uniform starts across rounds make the projected challenge at every fixed index path an independent sequence of uniform original seeds. Play one optimal original causal strategy. By linearity the expected sampled acceptance over starts equals original optimum >=2/3, even for repeated vertices and arbitrary adversarial u. Hence some shared start tuple and causal strategy pass threshold.

For NO, fix round i and net center g on genuine seed space (clip to [0,1]). Uniform start and independent uniform edge labels yield deviation <=2exp(-C1 epsilon_i^2 B_i^*). Probability over edge labels that ANY start fails for ANY center is at most 2^l_i' K_i times that bound: for each label string count failing starts, use expectation/union bound. The indicated B_i^* makes it <1/(2r). Independent selection/union over rounds gives a tuple of label sequences good for EVERY possible start and every original continuation. Thus for that universally selectable u, any z start tuple yields original versus sampled optimum discrepancy <=1/12 by the same backward induction. It cannot meet 1/2 on a genuine TRUE. Unlike a uniform guess of starts, no assumed independence inside a fixed walk is needed. This proves family soundness for every admitted root, coverage on promised FALSEs and B. Full unshifted cover is necessary to this stated bound; forward-only counts must also cover all prior start choices (include sum prior l_j' in log history count). No claimed gain from pretending translated functions unchanged.

Same machine: O(log M)-bit words, bitwise modular arithmetic on physically stored multiword vertices; all generated lists may remain live, strategy and all data <= branch time times polylog; S_bit<=M^(f+o(1)) and cumulative writable footprint <=M^(2f+o(1)) in the same ordinary realization. Here CM means actual cumulative mutable footprint, not gate changes; no other CM metric inferred. Exact high tail fixes its own v,u and reduces exists z R_H to ordinary SAT by the same charged robust local reduction used in U2402, with physically explicit residual length and construction M^(f+epsilon+o(1)). All used prefixes of v,u counted; ignored outer padding cost m^delta handled by e=max(delta,Aq). Then q<=p(f+epsilon). For H_edge this is also a U2268 trivial envelope on the entire residual; no independent child gluing presumed. With strict margins use the actual complement B and low code L as U2260, reject other complement codes. On their own fixed progression D'=exists v L<=H<=1-D'. Thus D'=0 and Q1 FALSE. If gap protocol covers it and exact low fits, contradiction. Different orientations cannot be combined across progressions without a fixed paid portfolio.

## 4. Margins and failed hereditary inference

Hypothetical positive profile r=1, v=.49, b=.28, c=.43: nu=.77, rho_ind=.71, rho=.43. At A=1.21,beta=.98,delta=.61, Af=.9317<.98 and A*kappa=.5203<.61. Independent-list first tape fails (.8591>.61). This establishes a strictly weaker sufficient high contract, not a source protocol. H_edge example v=.42,h=.30,c=.24 has f=.72, kappa=0, alpha=.30; the same branch count but without the seed product on universal tape. A=1.21 gives Af=.8712<.98. If h<c, B_i^* grows to seed-width scale: cannot silently retain the U2402 branch exponent. For all modes q can still exceed one, e.g. p=5 and f=.77 gives 3.85 before slack.

MARKED CONTRADICTION: assume P=NP. Fix actual ordinary explicit SAT decision and search implementations and their finite exponents p,p_s before scales. Collapse enables exact SAT evaluation of the above frozen residuals, not the source protocol or its cover/branch caps. If there is a genuine hereditary smaller-child transformation for those physical residuals, pnp U1063's finite recurrence t_(j+1)=max(a,max_l(c_l+theta_l*t_j)), theta_l<1, gives t_j<=t_*+theta_max^j*(p-t_*)_+, t_*=max(a,max_l c_l/(1-theta_l)). A fixed depth chosen afterward suffices when f*t_*<1 and all acquisition/retained costs fit. But the actual sampled game has common early prover messages AND (in H_edge) common starts before all simulated challenge indices. Independent small leaf SAT calls cannot certify this shared feasibility. No such hereditary splitter acquired. Nor does polynomial solvability of explicit Q1 imply sublinear branch protocol on its descriptor: materializing Q1 costs M, and full-parent solver then costs M^p. U2284's exact rate inclusion remains unproved. END MARKED CONTRADICTION.

Countertest on actual U2184 TRUE selector: choose fixed low code always accepting, so Q1 TRUE on its progression. Calibrate a sound one-round protocol there accepting precisely seed 00 of four, reject outside the slice (no completeness elsewhere). All identity labels at start 00 give sampled value 1, so existentially guessing a short walk seed alone is unsound. In B, choose labels x+=2y+1, y+=2x+1, x+=2y+1 modulo 2. For ANY start the four projected vertices visit all four seeds; the shared-start optimum is 1/4. But if start is allowed to depend on selected leaf, every leaf has a start mapping its projected seed to 00, and independent SAT tests falsely give full coverage. This is a concrete failure of naive hereditary splitting of the actual H_edge tail, despite tiny local queries. The correct quantifier order and joint SAT residual avoid it. Conversely fixing one universal start instead of choosing an existential shared start loses completeness on a protocol accepting three seeds; an all-stay path from its rejecting seed defeats it. Such easy calibrated protocols do not supply all-FALSE coverage.

## 5. Finite executed audit and next target

Python exact finite audit: 10,880 point-permutation checks across all sixteen labels for 1<=l<=8; all 16^3 label strings of length 3 over the four-vertex graph and all 16 Boolean masks, 65,536 exact uniform-start expectation identities, 10 gap cases of the forall-label/exists-start game, zero discrepancies. For 2,000 seeded random two-round terminal tables, each round with four seeds, one-bit prover replies and arbitrary four-vertex paths, average sampled optimum over independent common starts never below exact original optimum. This is a finite test of algebra/quantifier semantics, not proof of concentration or unrestricted performance; concentration from Healy.

Reproducible audit core:
```python
from itertools import product
from random import Random

def step(v,l,q):
    n=1<<((q+1)//2); x=v//n; y=v%n
    if l>=8:return v
    if l==0:x+=2*y
    elif l==1:x-=2*y
    elif l==2:x+=2*y+1
    elif l==3:x-=2*y+1
    elif l==4:y+=2*x
    elif l==5:y-=2*x
    elif l==6:y+=2*x+1
    elif l==7:y-=2*x+1
    return (x%n)*n+y%n
for q in range(1,9):
    size=1<<(2*((q+1)//2))
    for l in range(16):assert len({step(v,l,q) for v in range(size)})==size
def path(v,labels):
    a=[v]
    for l in labels:v=step(v,l,2);a.append(v)
    return a
worst=[10]*16
for labels in product(range(16),repeat=3):
    paths=[path(v,labels) for v in range(4)]
    for mask in range(16):
        scores=[sum(mask>>x&1 for x in P) for P in paths]
        assert sum(scores)==4*mask.bit_count()
        worst[mask]=min(worst[mask],max(scores))
for mask,x in enumerate(worst):
    if mask.bit_count()>=3:assert x>=2
    if mask.bit_count()<=1:assert x<2
rng=Random(12345)
for _ in range(2000):
    tab=[[[[rng.randrange(2) for w2 in range(2)] for z2 in range(4)] for w1 in range(2)] for z1 in range(4)]
    original=sum(max(sum(max(tab[z1][w1][z2]) for z2 in range(4)) for w1 in range(2)) for z1 in range(4))
    l1=[rng.randrange(16) for _ in range(3)]; l2=[rng.randrange(16) for _ in range(3)]
    vals=[]
    for v1,v2 in product(range(4),repeat=2):
        a,b=path(v1,l1),path(v2,l2)
        vals.append(sum(max(sum(max(tab[z1][w1][z2]) for z2 in b) for w1 in range(2)) for z1 in a))
    assert sum(vals)>=16*original
```

The next smallest load-bearing target is actual uniform NO gap protocol on unchanged Q1 with full original optimized continuation covers and the relaxed first-tape inequality A*max_i(max(b_i,c_i))<delta (or H_edge with A*(v+sum max(h_i,c_i))<beta). The remaining same-H low acquisition is a source-correct decision decomposition preserving common starts and early commitments. This is an additional PIAC candidate, not a replacement for the original CAS spine. For PIAC's nonuniform hard-function circuit endpoint, smaller random seed tape does not by itself decrease E(k)=v+sum b_i, because the full sampled tree remains charged. No transfer from nonuniform hardwired samples to uniform H except the proved quantifier construction on an actual source protocol. Concentration/permutation/finite game arguments relativize under matched access; no nonrelativizing or nonalgebrizing hinge and no natural-proofs bypass established. No deterministic FLMV/Williams inference from alternating branch bounds. No ETH/SETH, cryptography, free source access or exact counting assumed.
