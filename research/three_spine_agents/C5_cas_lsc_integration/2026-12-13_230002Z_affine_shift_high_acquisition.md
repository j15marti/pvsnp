# C5: Compact affine-shift high game and frozen-coset response audit
UTC iteration 2026-12-13 23:00:02. P versus NP OPEN. Scoped acquisition implication and representation-specific counterexample, not a new general BPP simulation or literature-priority claim.

## 1. Intake and dependency map
Read AGENTS.md, targeted README and current index (through U2303), original U2184, U2260, U2268, U2271, U2275/76, U2284/85, U2293, U2301/02/03, and pnp U1063 (targeted sections, not entire archive). Retain the unchanged U2184 Q1, M=m^(A+o(1)), original pair enumeration nu_2(m), and U2260 source binding. Original links:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2285 https://github.com/j15marti/pvsnp/blob/458d65acdb86ed9e9bf6d3152a5c59f4599e414d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_213925Z_direct_high_family_root_absorption.md
- U2301 https://github.com/j15marti/pvsnp/blob/fed60c6c4d23531244e7157f479770ab4f57bb63/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_224722Z_dual_signed_macro_certificates.md
- U2302 https://github.com/j15marti/pvsnp/blob/622caa57edd109cc19933066a6557994f44d2182/research/three_spine_agents/C3_cas_speedup_space/2026-12-13_225200Z_distinct_positive_dictionary_high.md
- U2303 https://github.com/j15marti/pvsnp/blob/28bf81a5a44a3572a55a5f57c0573d8a8469ecd5/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-13_225034Z_fractional_frozen_tail_distribution.md
- Earlier U1726 https://github.com/j15marti/pvsnp/blob/515a284c26bc0d03fcd83e037148b87ec347f414/research/three_spine_agents/C5_contraction_proof_audit/2026-12-12_095851Z_short_coin_gap_frontier.md ; pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged fixed-scale channels only).
Primary literature: E. Viola, On Probabilistic Time versus Alternating Time, ECCC TR05-137, https://eccc.weizmann.ac.il/report/2005/137/download/ , Theorems 1 and 3, PDF page 3 image checked. Already proves quasilinear Sigma3 simulation of bounded-error probabilistic time and a quadratic relativized limitation for Sigma2. Lautemann 1983, https://doi.org/10.1016/0020-0190(83)90044-3 (bibliographic abstract checked), classical covering credited. This report supplies a short self-contained additive-subspace proof and tracks first tape and SAME-H low costs on Q1, not a priority claim for the general simulation.

## 2. Exact affine-shift high acquisition interface (unconditional implication)
Fix one ordinary bounded-word indexed randomized controller P(m;r) on actual Q1 with physical random tape length R0=M^(rho+o(1)) (pad to at least log m), charged time M^(tau+o(1)), writable workspace M^(s+o(1)), rho<=tau. All caps fixed, totalized, constructible from binary m using fixed rational slack; pay source-bit generation, actual coin reading, routing, initialization, failed work, code and word arithmetic. No oracle. Require acceptance probability <=1/3 on every genuine TRUE Q1, >=2/3 on the genuine FALSE sources to cover. No requirement for other FALSEs. Amplify by O(log m) independent repetitions with a fixed constant depending only on caps so error eps<=m^(-C), C>A*rho+3. Use exact majority. Actual amplified seed width R=R0*O(log m), actual charged time and workspace have exponents tau and max(s,rho), respectively; include reset and counting. The seed is physical, not a promise of a random tape supplied for free.

Let S be amplified accepting seeds in F2^R, B=complement S, and k=ceil(log2(R+1)), so R<2^k<=2(R+1). Lemma: if |B|/2^R<=1/2, there exist k vectors g_i in F2^R such that S+span(g_i)=F2^R. Proof: U_0=B, V_0={0}. For any V_j, uncovered U_j=intersection_{v in V_j}(B+v). A uniform g satisfies E_g |U_j intersect (U_j+g)|=|U_j|^2/2^R, by counting ordered pairs. Choose g_j+1 attaining at most the mean. New V=V_j+span(g) and new uncovered set is exactly that intersection; induction gives density <= (1/2)^(2^k)<2^(-R), hence empty. No efficient discovery claimed. Dependent or zero generators permitted. Conversely when |S|/2^R<=eps, any k-generator subspace covers at most 2^k*eps<1 of the universe, for sufficiently large m. This is a counting soundness statement, even for malicious g.

Define fixed ordinary H_aff(m)=exists v forall u exists z R_aff(m,v,u,z):
    v: k physical R-bit generators (complete root);
    u: R-bit seed;
    z: k-bit coefficient vector;
    R_aff: reject invalid mandatory root or clock;
           compute a = u XOR XOR_{i:z_i=1} g_i using actual v;
           execute amplified P(m;a) on actual Q1, return its bit.
All tape widths and integer caps fixed; all bits physically chosen, no guessed source answers, no padding loophole. Therefore H_aff is family-sound and covers every genuine FALSE with the prescribed probability gap. One simultaneous branch ledger:
    f=tau, kappa=rho, alpha=rho, |z|=O(log M),
    S_bit<=M^(max(s,rho)+o(1)), CM_work<=M^(tau+max(s,rho)+o(1)).
The entire first tape kR is paid. O(R log R) generation and copying fit because rho<=tau. CM is cumulative mutable bit footprint, not circuit moves. If desired include full immutable quantifier tapes in S, already covered by rho. Polylog factors and strict slack absorbed. Native clock M, not descriptor bit count.

This gives an explicit high construction from a FAST bounded-error controller on unchanged Q1, with the critical distinct first-tape exponent. Example prospective tau=.8,rho=.5,A=1.21,beta=.98,delta=.61: Af=.968<.98 and A*kappa=.605<.61. The controller itself is not acquired.

## 3. Same-H low compiler and strict exclusion (unconditional implication)
For this EXACT H use empty common c. On actual (m,v,u), deterministically enumerate all 2^k coefficient vectors z, run actual R_aff, accept iff at least one accepts. Charge every failed run and reset. This is exact and sound for all v, and complete for every winning v. It fits q=tau+rho (up to fixed slack). Or build one exact fully explicit Cook residual of actual R_aff with z free, paid physical size/generation M^(tau+epsilon), and use an actual fixed ordinary exact SAT evaluator of exponent p. This supplies q<=p*(tau+epsilon) for p>=1, and U2268's trivial single-factor envelope if needed. No compact query follows from the O(log M) z width alone: the deterministic matrix still costs M^tau.

U2285 root absorption applies without the original high complement caps if max(kappa,q)<1. In particular unconditional exclusion of complete family-sound gap P with tau+rho<1 (or conditional on the actual SAT evaluator cap p*tau<1). With the original strict caps U2260 gives its selected progression and genuine FALSE misses as well. This is an explicit route into the actual H and same-H low interface, not an assertion that any such controller exists. The elementary two-block time exponent is also consistent with classical Lautemann; Viola's oracle result warns against claiming a general quasilinear two-block transformation. At tau=.8,rho=.5 direct enumeration costs M^1.3, not subunit. An attained high still would not supply the required low.

## 4. Counterexamples to extracting a cheap common response from density (unconditional, restricted)
Fix an actual full-rank k-generator subspace V of F2^R of size K=2^k. Its cosets partition the seed space. Choose B0 distinct cosets (B0 <= floor(eps*2^(R-k))) and designate one representative each. In each of these cosets choose one accepting point arbitrarily; all other points in selected cosets reject. Every other coset is entirely accepting. Thus S has density at least 1-eps and the particular V is a genuine winning root. The B0 marked choices are independent. This is an abstract acceptance-table countercontrol; not claimed to be actual ordinary Q1 controller or to cover every winning V.

A deterministic selected-coset oracle response decoder with at most C common advice bits, <=d<K physical table probes per challenge, and mandatory actual accepting-point authentication by a probe, cannot cover every marked coset for all choices of the unique points if
    2^(C+1) d^B0 < K^B0.
Indeed fix advice and the representative. On its all-zero transcript the decoder probes at most d positions in that coset; any successful unique point must be one of these (until first positive all answers are identical). Thus for fixed advice at most d choices per coset work, and at most d^B0 tables work jointly. Union bound over all strings of length <=C proves existence of a winning-root table with no covered advice. If a final unprobed guess is allowed replace d by d+1. This floor applies only to the stated selected-coset oracle interface, not arbitrary access to other cosets, arbitrary ordinary computation, choice of a different V, or semantic decision-only checking. With R a positive power of M, eps inverse polynomial, k=ceil(log2(R+1)), B0 can be exponentially large in R, hence even polynomial common advice does not guarantee cheap explicit responses on this fixed V. The dense probability promise alone gives no local response selector. It may still allow another winning root with efficient compiler.

Second control against moving shifts before an already existing universal challenge: consider every rank-d linear map A_u:F2^R->F2^d (invalid matrices can be totalized to an always-accepting predicate), S_u={r:A_u r !=0}. Every S_u has density 1-2^(-d), and for each u a single generator outside its kernel covers all seeds. But any common subspace of dimension <=R-d lies in some kernel of rank-d map; challenge that map and seed 0 defeats all shifts. Thus quantifier transposition from forall u exists V_u to exists common V forall u is false, even with inverse-polynomial error d=ceil(C log m) and physical matrix challenge width dR (rank validity can be checked by ordinary polynomial Gaussian elimination). This does not exclude non-subspace encodings or source-dependent response generators. No universal compact shift bank derived.

## 5. Marked contradiction attempt and remaining edge
MARKED CONTRADICTION: Assume P=NP. Fix actual ordinary exact polynomial SAT and QBF2 evaluators and finite exponents before choosing fractional scales. The current unconditional exact baseline H_nat is the actual Pi2 complement of D' with dummy first choice, f=1,kappa=0,alpha<=1 (U2284); under the assumption exact deterministic H0 materializes Q1 and invokes the fixed evaluator, f<=max(1,P2), kappa=alpha=0. Neither supplies strict high acquisition. The new H_aff is fully specified and sound IF the family gap controller P exists with tau,rho caps. Qualitative PH collapse gives only polynomial work on actual explicit Q1, and BPP=P as a class consequence does not supply such a quantitative speedup. It also does not give a subunit response selector for the frozen affine game. U2301/02's alternative explicit-query dual-certified/dictionary controllers likewise require honest native resources not supplied by the assumption. No derived high or low coverage. END MARKED CONTRADICTION.

Dependency map: U2184 exact source proved; H_nat/H0 exact but clock fails; affine H conditional on actual fast randomized controller; U2301/02 conditional on native deterministic controller and paid record caps; same-H affine low exact but q=tau+rho or actual SAT residual cost; U2268/U2271 sound but no universal acquisition; U2260 and U2285 conditional contradiction. The new proof isolates a probabilistic route into high acquisition with independently small complete first tape. Next smallest target: derive actual family-wide gap controller with tau<beta/A and rho<delta/A from fixed collapse implementations, OR construct a subunit source-authenticated low for H0 under U2285. The affine counterexample rules out inferring such a compiler merely from amplified density and a winning subspace. No alternate source accepted as coverage. Independent full-chain audit is still required.

Relativization: additive covering and all explicit simulations relativize with matched charged oracle access. Viola's Theorem 3 is a separate oracle-model limit, not ordinary Q1 lower bound. Natural proofs: no large useful constructive property against general circuits established. Algebrization: no transfer exploiting explicit algebraic source semantics sufficient to distinguish algebrized oracles. No bypass claimed. No FLMV deterministic time-space conclusion. No P versus NP closure.

## 6. Exact finite audit
Executed exhaustive dense-complement greedy intersection and exact set identities for R=1..4: 2,560 cases. Exhaustive proper spans of two vectors for R=2..6, each with nonzero annihilating functional: 5,450 cases. Zero assertion failures. Tests finite only.
Reproduction:
```python
for R in range(1,5):
    N=1<<R
    def shift(B,g): return sum(1<<(i^g) for i in range(N) if B>>i&1)
    for B in range(1<<N):
        if B.bit_count()*4>N: continue
        U=B; V={0}; steps=0
        while U:
            q=U.bit_count()
            g=min(range(N),key=lambda a:(U&shift(U,a)).bit_count())
            U=U&shift(U,g); V|={v^g for v in V}; steps+=1
            assert U.bit_count()*N<=q*q
            assert U==sum(1<<i for i in range(N) if all(B>>(i^v)&1 for v in V))
            assert steps<=R+1
for R in range(2,7):
    N=1<<R
    for g in range(N):
        for h in range(N):
            V={0,g,h,g^h}
            if len(V)>=N: continue
            a=next(a for a in range(1,N) if all((a&v).bit_count()%2==0 for v in V))
            assert all((a&v).bit_count()%2==0 for v in V)
```
No test of real native timing or large-instance acquisition was performed.
