# B5: Uniform PIAC sampled-game transfer into the unchanged CAS diagnostic
UTC identifier 2026-12-14 05:31:09. P versus NP OPEN. Unconditional scoped compiler implication, not acquisition of a fast protocol or a new general Arthur–Merlin simulation.

## 1. Intake
Read current AGENTS.md, README openings in pvsnp and pnp, relevant unconditional.txt entries and tail through U2401, coordination directive, original U2184/U2260/U2268/U2271/U2284/U2304/U2305/U2398/U2400/U2401 (targeted sections), U2275/U2276 registry statements, and pnp U1063. Read the shared PIAC note libfile_f2dc972e8d588191b8bdcb1d757ba404 in full. U2401 is directly relevant to semantic cover bounds. U2383 original fetch at its main path returned 404, so used only its scoped registry description. No archive-wide recertification.
Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2304 https://github.com/j15marti/pvsnp/blob/d8b2e0d26ef7b929feb0df1ae50d0e9d18556159/research/three_spine_agents/C5_cas_lsc_integration/2026-12-13_230002Z_affine_shift_high_acquisition.md
- U2305 https://github.com/j15marti/pvsnp/blob/6788b1f3bb62e33f57b41ea154e84d9b7baab8eb/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_230257Z_gap_amplified_high_acquisition.md
- U2401 https://github.com/j15marti/pvsnp/blob/3fbc2cbdd242c246f658b326a0e39a707d83a9f6/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-14_052510Z_cacc_piac_coefficient_congruence.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Babai–Moran, Arthur–Merlin Games (1988), https://crypto.cs.mcgill.ca/~crepeau/COMP647/2007/TOPIC01/AMgames-Babai-Moran.pdf first page visually checked, classical constant-round collapse. Lautemann 1983 DOI https://doi.org/10.1016/0020-0190(83)90044-3 bibliographic abstract checked. Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf p A:21 Theorem 5.2 visually checked for ordinary robust local reduction. Classical concentration, PIAC's causal sampled-tree compiler, U2304's additive shift lemma, U2305's two orientations credited. New scope is the fully charged multi-round sampled-game composition into a uniform actual high, not discovery of any of these elementary ingredients.

## 2. Theorem (unconditional implication)
Retain exact U2184 Q1(m), M=m^(A+o(1)), original decoder and code enumeration. Suppose ONE fixed ordinary uniform public-coin protocol for NO on this family is sound (optimal causal acceptance <=1/3 for every genuine TRUE), complete (>=2/3 for the required genuine FALSEs), with r fixed random rounds, physical coin widths l_i, padded prover widths, and complete branch cost N including all tapes, actual source reads, source/code/field arithmetic, failed work, and physical routing. All lengths and conservative caps must be uniform computable in the declared resource budgets. In particular a nonuniform protocol for a different canonical hard family does not suffice. No outside oracle gates. Let W_i denote all prover bits before challenge i. Fix failure probability eta=M^(-C) with sufficiently large constant C (use rational padded scale m^A for computing caps). Choose actual sample counts B_i, e.g.
 B_i = ceil(C0*r^2*(bitlength(m)+W_i+sum_(j<i) log2 B_j+C log2 M+log2(r+1)+1))
with sufficiently large absolute C0 and integer rounding, or the smaller PIAC semantic cover bound using a proved, uniformly evaluable upper bound on log cover size of ALL true continuation functions, epsilon=1/(48r). Counts are computed from fixed bounds, not by solving a continuation-value optimization. Put
 R=sum_i B_i*l_i (pad to >=1);
 L=product_i B_i;
 T=soft-O(N L+R+1).
Write R+1<=M^(rho+o(1)), T<=M^(nu+o(1)), rho<=nu, with fixed exponents and strict slack. For fixed r and bounds N<=M^(v+o(1)), B_i<=M^(b_i+o(1)), l_i<=M^(c_i+o(1)), sufficient rho=max_i(b_i+c_i), nu=v+sum_i b_i (or max with rho if separately accounted). Taking C fixed larger than this rho plus 3 does not change these exponents. If r varies, retain exact R,T and prove actual costs; no automatic fixed-round estimate.

There exist two exact ordinary Sigma3 high implementations:
 positive: (f,kappa,alpha)=(nu,rho,rho);
 dual: (f,kappa,alpha)=(nu+rho,0,rho).
They have family soundness and cover exactly the required gap-covered FALSEs (no assertion of coverage outside the promise on FALSEs). Each high is one fixed ordinary machine once protocol and orientation are fixed. The complete first tape is counted. The positive implementation has one exact SAME-H low with empty common c at q<=p*(nu+epsilon') for any fixed epsilon'>0 in the robust ordinary reduction model, where p is the actual fixed ordinary SAT bit-time exponent. The dual analog has q<=p*(nu+rho+epsilon'). If Af<beta, A*kappa<delta and p*f<1, U2260 excludes full gap coverage on the actual final progression of that implementation. These are scoped implications, not a claimed gap protocol acquisition.

## 3. Proof of the uniform transfer
Sample all r lists independently with replacement. Encode their entire concatenated bit string a of length R. For fixed m let S_m be the set of a whose sampled game has optimum >=1/2. This is a semantic definition, not a computed oracle. The original PIAC proof is probabilistic, not merely existential: conditional on earlier lists, at round i the number of relevant histories is <=2^(bitlength(m)+W_i)*prod_(j<i) B_j. Hoeffding and union bound over every original optimized continuation value, including all cheating prefixes, give failure <=eta/r at that round. For semantic covers apply Hoeffding to the net centers with half error and use triangle inequality; the net need not be constructed. Forward conditional union bound gives failure <=eta. Backward max/mean nonexpansiveness gives root error <=1/12 on a successful sample. Consequently on TRUE sources density(S_m)<=eta, and on required FALSE sources density(S_m)>=1-eta. These are statements about uniform random *full list tapes*. Not every list is good.

Define actual total ordinary matrix W(m,a,s): parse the lists from a, and s as the complete padded causal strategy on the sampled prefix tree, sharing each earlier response across descendants. Evaluate the original source-authenticated leaf matrix on every leaf and compare accepted count with L/2 (integer 2*count>=L). No free calls to the original optimized continuation. Duplicate seeds may be merged via paid sort/routing; alternatively label each position independently, with each earlier response shared across descendants. Artificial duplicate labels do not change the optimum: at each random node, equal seed values have the same original sampled continuation game by induction, so maximizing independently after duplicate occurrences yields the same maximum; there is a strategy equal on duplicate observable histories with equal value. All response bytes, invalid formats, prefix retrieval, list generation and decoding, integer arithmetic, and every unsuccessful leaf charged within T, using indexed access O(log M)-bit words and polylog overhead in the polynomial-T regime. The tree has <=(r+1)L nodes (B_i>=1), and N includes a complete path. Thus W accepts for some s iff a in S_m, ordinary NP at the fully charged expanded scale, not necessarily on the short descriptor.

Use U2304's elementary subspace shift proof, now on the set of list tapes rather than on deterministic-controller coin tapes. Put d=ceil(log2(R+1)), K=2^d>R, K<=2(R+1). For dense S, start uncovered set U=S^c. A uniform g has E|U intersect(U+g)|=|U|^2/2^R. Choose g attaining <=mean; each added generator squares uncovered density or better. After d generators density <=(1/2)^K<2^-R, so empty. Hence some V=span(g_1,...,g_d) satisfies S+V=F2^R. No constructive search for g required; full dR bits are physically guessed. Conversely if S is thin, every d-generator V covers at most K*eta<1 of the universe. This soundness holds for any malicious root and does not presume it contains good sample lists.

Actual H+:
 v: d generators each of R bits (mandatory full physical root)
 u: arbitrary R-bit translation y
 z: d-bit coefficient vector t and complete strategy s
 R_H+(m,v,u,z):
    reject any mandatory width/cap/format failure
    a = y XOR sum_i t_i*g_i (binary vector addition, pay O(dR))
    return W(m,a,s)
Every genuine FALSE in gap coverage has a winning root; TRUE cannot have a winning root. Time T+soft-O(R), entire first tape soft-O(R), actual universal width R. This is exact deterministic alternating verification, no randomness remains.

Actual H- (separate fixed code, not the same progression as H+):
 v: dummy
 u: d complete R-bit generators
 z: a common R-bit y and K complete strategy words s_t, indexed by coefficient vector
 R_H-(m,v,u,z):
    reject mandatory format/cap failures
    for all t in {0,1}^d in deterministic order:
       form a=y XOR sum_i t_i*g_i
       require W(m,a,s_t)
    accept.
If S dense, for every V the set of y with some translate outside S has density <=K*eta<1; hence one common y works. If S thin, its complement is dense, and some V covers by translates of S^c, defeating every y. Repeated/dependent generators harmless. Full loop and all K strategy words cost soft-O(K T), no extra universal after z. Thus first tape polylog, alpha=rho, f=nu+rho. Both constructions preserve source identity and soundness on all TRUEs, not only an honestly sampled input distribution.

## 4. Same-high low and exact closing logic
For either fixed H, freeze its actual v, u. The language asking whether exists z R_H(m,v,u,z) on an explicit padded input of length M^(f+epsilon') is ordinary nondeterministic quasilinear time after fixing the uniform caps; actual Q1 access is computed by its fixed bit-local decoder. Use the robust QBF1/SAT reduction (Williams Thm5.2) in the same indexed model, writing all bits at polylog cost per bit. Padding and integer rounding fixed, all source accesses paid. Only actual used prefix of v is needed; U2184's extra ignored padding is not included in the SAT residual. Full physical v handling can cost m^delta, separately charged in e. If another machine model is used, retain actual residual length/generation exponents instead. Under these robust-model premises generation and length <=M^(f+epsilon'+o(1)) allowing strict slack. Alternatively use an explicit leaf-circuit compiler with same paid size; do not assume uncharged uniform circuit synthesis. Evaluate by the fixed ordinary p-exponent SAT decider. This is one exact ordinary low predicate for the same H with no additional common c; accepts iff actual residual is SAT. It can be viewed as U2268's trivial envelope with the entire residual as its single authentic factor. q<=p(f+epsilon') for p>=1. It covers every winning v and is sound for all v. No need to enumerate all shifts in H+ low, and no extra quantifier block for SAT. If p*f>=1 this estimate does not prove a low clock; require a genuinely smaller U2268/U2271 authenticated residual instead.

Fix B=literal normalized complement of selected H and L checking its exact B code and above exact residual. By U2260, on the original (L,B) progression, D'=exists v L<=H<=1-D', so D'=0 and Q1 FALSE. High coverage and exact low coverage force D'=1 there if strict Af<beta, A*kappa<delta, q<1. Neither code depends on the final selected m. All finite exceptions handled by fixed finite cutoff, or exact finite truth table if completeness required at them. This is an alternating diagnostic exclusion, not deterministic FLMV/Williams time-space. Same realization space <= branch time times polylog; all writable/retained data and failures paid.

Example purely hypothetical: r=2, N exponent .60, B1 exponent 0, B2 exponent .20, both coin widths exponent .20. Then nu=.80, rho=.40, A=1.21 gives Af=.968<.98 and A*kappa=.484<.61. But p=5 gives q upper bound about 4. No joint acquisition. For a hypothetical profile nu=.18,rho=.10,p=5, q=.90 with strict slack; that full source-correct protocol is excluded by the diagonal, not established. Dual orientation could be useful if rho exceeds the first-tape cap but nu+rho fits the branch clock. Its higher residual size is separately charged.

## 5. Countertest, and failed direct collapse inference
On an actual U2184 fixed selector whose low code always accepts, Q1 is genuinely TRUE. Consider the uniform calibrated protocol with one two-bit random seed, no meaningful prover word, accepting iff seed=00 on that slice and rejecting elsewhere. It is family-sound with error <=1/4; no general FALSE coverage claimed. Can extend it to a complete gap protocol using an exact (potentially expensive) ordinary decider off the slice, which is not a fast construction. On the slice a malicious existential sample list with every entry 00 yields sampled acceptance 1, regardless of sample count. Thus simply placing the successful nonuniform PIAC sample list on the first tape is unsound even for genuinely authenticated source bits. The shifted-list game above fixes this logical defect without assuming an efficient list finder. Similarly U2401's quadratic mask example defeats arbitrary undersized lists; no inferred universal small covers. On fixed family the source descriptor is O(log M), but the protocol's full sample tree cannot be replaced by its descriptor.

MARKED CONTRADICTION: Assume P=NP. Fix actual ordinary SAT and all required fixed-PH deciders, and finite exponents, before fractional scales. Ordinary polynomial evaluation of expanded Q1 gives a trivial deterministic gap protocol but its full N includes construction/evaluation at M-scale, and does not satisfy nu<beta/A<1. More general PIAC protocol from qualitative PH collapse is not supplied. Small nonuniform circuits for the separate canonical f_(k,n) do not construct a uniform source-correct Q1 protocol; even a uniform protocol for that hard family would need a proved original-scale source reduction before CAS use. In PIAC's separate endpoint the fixed circuit exponent a need not equal CAS's bit-time p. Its aE(k)<k crossing is independent of this CAS transfer. No numerical exponent choice manufactures a sound protocol or a small adversarial cover. END MARKED CONTRADICTION.

## 6. Executed exact audit
Python enumerated every subset B of F2^R with density <=1/2 for R=1,2,3,4 (39,380 sets). For each, greedily choose the minimum intersection shift for d=ceil(log2(R+1)) rounds; checked 117,960 exact squaring inequalities, empty intersection, and cover of every y. Enumerated all generated subspaces and all thin sets S satisfying K*|S|<2^R for the same R: 1,264 thin-set/subspace checks, all unions proper. Code:
    from itertools import combinations
    for R in range(1,5):
        N=1<<R; d=R.bit_length(); K=1<<d
        for mask in range(1<<N):
            B={i for i in range(N) if mask>>i&1}
            if len(B)>N//2: continue
            T=B.copy(); span={0}
            for _ in range(d):
                g=min(range(N),key=lambda g:len(T & {a^g for a in T}))
                T2=T & {a^g for a in T}
                assert len(T2)*N<=len(T)**2
                T=T2; span|={a^g for a in span}
            assert not T
            assert all(any((x^g) not in B for g in span) for x in range(N))
        spans={frozenset({0})}
        for _ in range(d):
            spans={frozenset(set(s)|{a^g for a in s}) for s in spans for g in range(N)}
        for j in range((N-1)//K+1):
            for S in combinations(range(N),j):
                for s in spans:
                    assert len({x^g for x in S for g in s})<N
These checks test the shift proof only, not the full protocol/tree compiler or asymptotic costs. No experimental claim of high acquisition.

## 7. Barriers and next target
Sampling, shift covers and explicit causal strategy checking relativize with matched charged oracle operations. The ordinary robust Cook reduction cannot freely encode arbitrary external oracle replies. No natural-proofs usefulness/largeness theorem or algebraic barrier bypass. No ETH/SETH, hardness hypothesis, exact counting, or free advice. U2284's rate characterization remains the high target and U2383 registry countermodel cautions against a generic algebraic-oracle derivation. No claimed independent theorem priority for standard sampling or Lautemann shifts.

Smallest next target: on the actual unchanged Q1, construct one fixed source-correct gap protocol with uniform full verifier cost N and actual adversarial continuation cover bounds supplying A*nu<beta, A*rho<delta (positive orientation) OR A*(nu+rho)<beta (dual), and then either p*f<1 or a genuinely smaller exact same-H low residual. Prioritize high acquisition; conditional compilation now has a proved uniform route, not acquired inputs. The PIAC canonical family does not automatically transfer to the actual final code progression. P versus NP OPEN.
