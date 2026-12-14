# C4: Dense universal-slice transport on unchanged U2184 Q1
UTC 2026-12-14 00:55:29. P versus NP OPEN. Unconditional scoped equivalence and joint coverage exclusion; no acquired high or low.

## 1. Intake
Read AGENTS.md, README opening, targeted registry through U2330, original U2184/U2260/U2268/U2271/U2275/U2276/U2284/U2310/U2330, unified directive, historical pnp U1063 (charged channels only). U2321–29 inspected in registry, not independently recertified. Target: can high acquisition and same-H low acquisition be required only on ONE independently fixed code slice, with asymptotically almost-everywhere joint coverage there, rather than on every diagnostic source or the unknown final code pair? U2284 gives rate-preserving transport per input-language code; here transport the entire original totalized diagnostic itself into a fixed slice with exact equal-size alias fibers. Classical universal simulation and padding credited, no priority claim.

## 2. Dense universal-slice transport (unconditional)
Keep EXACT U2184 constants A>1, 0<delta<beta<1, decoder Q1, code enumeration, source semantics Q1(m) TRUE iff D'(m), and physical M(m)=m^(A+o(1)). Use ordinary indexed bounded-word computation with physical choice bits, buffers, and all source accesses charged. There exist a single fixed original pair index j_U, a fixed integer C>=1, and t(n)=n+C ceil(log2(n+2)), such that for all sufficiently large n, every canonical n-bit integer m and every a in {0,1}^{t(n)-n},
  E(m,a) = binary integer [bin(m)||a||1||0^{j_U}],
  nu_2(E)=j_U, |bin(E)|=ell(n)=t(n)+1+j_U,
  Q1(E(m,a)) TRUE iff Q1(m) TRUE.
At each ell(n), E is a bijection from these pairs onto the ENTIRE j_U slice of canonical descriptors of that length. E and its inverse cost poly(n) ordinary bit work and space; M(E)=M(m)^(1+o(1)). This is a semantic transport between two genuine original sources, not an assertion their physical bytes are identical.

Proof. The original D' is one fixed totalized Sigma2 interpreter on m (outer v and selected low first block merged, then universal choices), with complete padded choice tapes and fixed ordinary matrix of cost m^A polylog(m), including actual Q0 decoder access. Fix a low code U that on its descriptor y ignores external v, removes the terminal 1 and trailing zero run by computing nu_2(y), obtains prefix length t, and inverts the strictly increasing t(n)=n+C ceil(log2(n+2)). Reject malformed lengths. Read the first n bits as canonical m; ignore remaining t-n alias bits. Execute the EXACT bounded D'(m) game: existentially choose its complete original merged tape, universally choose its complete original second tape, run its fixed totalized deterministic matrix and return its result. Simulate the fixed matrix, not an oracle for its truth; in particular nested occurrences of U are just instructions of the original bounded interpreter. No circular semantic evaluation. The fixed universal simulation overhead is polylogarithmic at the original branch clock by U2184's model; include parsing, clock arithmetic, choice padding and the extra simulation in m^A polylog(m). Choose C large enough for that fixed overhead (constant code-size factors absorbed eventually). Since y>=m*2^{C ceil(log2(n+2))+1}, the original outer clock y^A has ample slack. Pair U with one fixed dummy B and select its original index j_U. U never needs to know that index when compiled. U2184 now gives D'(y)=D'(m) exactly on this slice for all sufficiently large n. For each canonical length ell(n), any string ending in 1 0^{j_U} has a unique split into canonical n-bit m and arbitrary t(n)-n bits. Thus the bijection is exact. Binary transport costs poly(n), not physical expansion; if raw Q1(y) bits are needed, use original charged decoder. The physical scale ratio is subpower because log y=log m+O(log n)+O(j_U). QED.

Corollary: all-FALSE high acquisition with the strict original f,kappa caps is equivalent to such acquisition on this one fixed slice at lengths ell(n), sound there only. Forward restriction trivial. Reverse take a fixed slice H_s, use a=0 or existentially choose a before its root, construct y=E(m,a), run its actual matrix. Exact semantic equality proves all-family soundness; full slice completeness proves full-family completeness (finite exceptions can be hardwired if needed). Alias bits O(log n), ordinary descriptor work poly(n), original f,kappa,alpha unchanged up to o(1). U2284's rate equivalence therefore applies even to all-FALSE coverage only on this fixed slice; no cheaper algorithm derived. In a raw-input lift universally compare actual original Q1(m) bits against raw x using the original U2184 bit decoder, NOT the alias's bits. Equality challenges independent of the slice H universal tape and late response cannot repair mismatches.

## 3. Density-one joint coverage is sufficient for the original contradiction (unconditional implication)
Fix a slice-sound ordinary Sigma3 H_s(y)=exists w forall u exists z R_s(y,w,u,z), with branch f, complete root kappa, universal alpha<=f relative to M(y); Af<beta, A*kappa<delta. Fix one ordinary Sigma2 tail core K_s(y,w)=exists c forall (u,h) P_s(y,w,c,u,h), with complete charged exponent q<1 and sound implication K_s(y,w)<=forall u exists z R_s(y,w,u,z) for every slice root, certificate and required challenge. It may be the exact ordinary normalized U2260/U2268/U2271 interface, with actual evaluator costs paid. K_s here is the tail core, NOT the outer code-selection guard of a separately compiled low verifier. A slice y is good if genuinely FALSE and some winning w has K_s=1. Define Bad(y) iff genuinely FALSE but not good.

Transport BOTH machines once, before varying m:
 H(m)=exists (a,w) forall u exists z R_s(E(m,a),w,u,z)
 K(m,(a,w))=exists c forall (u,h) P_s(E(m,a),w,c,u,h).
Include deterministic mandatory validity, legal padded choices, exact transport and clocks in the matrices. The alias is part of the SAME high first tape, never re-chosen after u or by the low independently. K is sound for the actual R_H for every root, including malformed roots (reject). H sound on all Q1 by Section 2. Original resource exponents retained: first alias bits O(log n), time poly(n) extra, y physical scale M^(1+o(1)), original raw source access and alias source access paid; low e=max(delta,Aq) after possible copying of full padded v. If needed enlarge caps with strict fixed rational slack. Same implementation workspace <= time up to bit overhead and CM_work <= (T+1)(S+1); no deterministic lower bound inferred.

Let B be the actual exact complement of this transported H. Define L on the actual U2184 low family: check literally selected second code B, reject other codes and finitely many small lengths, then run K on the actual padded high root. This guard is defined only after H fixed and never tests its own L code. The exact U2260 argument applies: on j_*=nu_2(m) selecting actual (L,B), D'=exists v L, D'<=H<=1-D', so D'=0 and Q1(m) genuinely FALSE. Every root is uncovered by L there. If ANY alias y=E(m,a) is good, its w and common c lift to the actual high root (a,w) and low certificate, forcing D'=1. Hence EVERY alias of EVERY sufficiently large original m in this progression is Bad.

At each sufficiently large original descriptor length n>=j_*+2, exactly 2^{n-j_*-2} canonical m have nu_2(m)=j_*. Each has 2^{t(n)-n} aliases. There are exactly 2^{t(n)-1} slice descriptors of length ell(n). Consequently
  #Bad at slice length ell(n) / #all slice descriptors at ell(n) >= 2^{-j_*-1}.
Same lower bound relative to FALSE slice descriptors since denominator only decreases. Thus even liminf bad fraction=0 along these image lengths (not arbitrary skipped lengths) would contradict the simultaneous strict high/low hypotheses. Full all-FALSE coverage is unnecessary: density-one JOINT coverage on one independently fixed slice suffices, with both soundness and the original strict budgets. The positive constant depends on the actual transported final pair; no prescribed constant approximation suffices uniformly. High and low failures can be bounded separately if their union is o(1) on this SAME slice for the SAME H. Density-one high alone does not imply low coverage.

High-only corollary: any fixed slice-sound Sigma2 NO admission with charged exponent <1 has a positive constant FALSE-miss fraction at every sufficiently large ell(n). Transport with existential alias merged into its first block, then apply U2285/U2284 direct high-site diagonal to this actual global Sigma2 code. Same count. This is not a general Sigma3 lower bound.

## 4. Adversarial controls and marked collapse attempt
A single arbitrary code slice is not universal: its low code could be constant false, yielding trivial high NO. The special dispatcher is necessary. Inserting a program code in every descriptor with uncontrolled length may destroy rates; here U and j_U fixed. A self-delimiting original length prefix with O(log n) overhead not filled by independent alias bits would lose a polynomial-in-n density factor; exact inversion from total length avoids it. Requiring the alias to equal raw x would wrongly reject valid transport; exact original raw source equality must remain separate. If low chooses alias after u, may switch between incompatible high roots; e.g. two aliases support disjoint challenges with no winning common root. If one uses only a fixed canonical alias, density-one good coverage could omit that single alias per original m when the fiber grows. Existentially choosing alias before u is crucial to the counting conclusion. Missing fractions only on skipped descriptor lengths are irrelevant. No full family high completeness inferred from density-one high alone; no cheap search for a good alias claimed.

MARKED CONTRADICTION: assume P=NP. Fix actual ordinary polynomial SAT and other fixed PH implementations and their exponents before scales. The fixed slice is now an explicit target independent of the final H,L. But its semantic language is just as hard at exponential rates as the entire original family, by Section 2 and U2284. Qualitative collapse gives exact polynomial algorithms on expanded Q1(y), not a strict high f or small first tape kappa. It also does not provide density-one cheap same-H common-c coverage; U2268/U2271 gluing correctness does not establish this acquisition. Thus neither missing premise derived. END MARKED CONTRADICTION.

## 5. Exact finite audit
Executed Python exhaustive alias encoding/decoding for n=2..10, j_U=0..4, C=1 (arithmetic only; actual C chosen from overhead). 79,240 unique aliases, 225 exact per-length progression density comparisons, no mismatches. Test:
```python
from collections import Counter
def pad(n): return (n+1).bit_length()
def nu(x): return (x&-x).bit_length()-1
for n in range(2,11):
 for j0 in range(5):
  hist=Counter(); seen=set()
  for m in range(1<<(n-1),1<<n):
   for a in range(1<<pad(n)):
    y=(((m<<pad(n))|a)<<1|1)<<j0
    assert nu(y)==j0 and y.bit_length()==n+pad(n)+1+j0
    p=y>>(j0+1)
    assert p.bit_length()==n+pad(n) and p>>pad(n)==m
    assert y not in seen
    seen.add(y); hist[nu(m)]+=1
  assert len(seen)==1<<(n+pad(n)-1)
  for j in range(n-1):
   assert hist[j]*(1<<(j+1))==len(seen)
```
No complete original robust compiler or native asymptotic performance was tested.

## 6. Literature and scope
Williams, Alternation-Trading Proofs, https://people.csail.mit.edu/rrw/automated-lbs.pdf, Theorem 5.2 page A:21 visually verified, establishes robust local QBF reductions underlying U2184 (not this transport). Berman–Hartmanis, On Isomorphisms and Density of NP and Other Complete Sets, https://doi.org/10.1137/0206023 (publisher abstract checked), classical padding/density context, no isomorphism conjecture assumed. Original sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2285 https://github.com/j15marti/pvsnp/blob/458d65acdb86ed9e9bf6d3152a5c59f4599e414d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_213925Z_direct_high_family_root_absorption.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2330 https://github.com/j15marti/pvsnp/blob/6120b1c4a4083e625cdbf63c6ebdea0e8bd26d7e/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-14_004020Z_nonlinear_batch_binding_footprint.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Relativization: the padding, uniform interpreter and density proof work for consistently charged relativized machines with matching original source construction; no compilation of arbitrary oracle gates into ordinary QBF asserted. U2284's BGS countermodel remains relevant. No natural-proofs largeness/usefulness claim, no algebrization bypass, no cryptographic hardness or exact counting assumption. Alternating exclusion separate from deterministic FLMV/Williams.

Next smallest target: establish genuine-FALSE strict high coverage on the fixed universal slice (possibly density-one, in conjunction with a later SAME-H density-one joint low theorem), with actual R_s and full first-tape cap. The density reduction removes the need to know the eventual hard progression before proving a statistical coverage theorem, but not the need for such a theorem. No high or low acquisition from collapse, no separation.
