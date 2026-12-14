# CAS-C4: Active-clause seed coverage and a density floor for the exact U2362 native trace
UTC report identifier 2026-12-14 02:56:43. P versus NP OPEN. Scoped unconditional representation/coverage exclusion, not a compact-trace acquisition or literature-priority claim.

## 1. Intake
Read AGENTS.md, targeted current README, unified 2130Z directive, selected registry/corrections and latest tail through U2362, original U2184, U2260, U2268, U2271, U2275, U2276, U2285, U2345, U2361, U2362 and pnp U1063 (targeted sections). U2276's optimistic predicate is not used as sound admission. U2362 removes the small native-time and workspace requirements, but its exact low SAT evaluation costs p*r. Try acquiring a compact one-sided native trace with dense positive witness fibers instead. Crucial new observation: the effective obligations are the polynomially many actual clauses (indeed true tableau bits), NOT the exponentially many physical negative-witness challenges. This improves U2345's general union bound and specializes U2303. It permits a strict same-H low without SAT, but also rules out this dense-trace acquisition on an actual diagnostic progression. It does not establish the required compact high root.

Original sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/commit/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c
- U2276 https://github.com/j15marti/pvsnp/commit/5c80ea62c860c05519a40e77ffe22990749ed7ba
- U2285 https://github.com/j15marti/pvsnp/blob/458d65acdb86ed9e9bf6d3152a5c59f4599e414d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_213925Z_direct_high_family_root_absorption.md
- U2303 https://github.com/j15marti/pvsnp/blob/28bf81a5a44a3572a55a5f57c0573d8a8469ecd5/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-13_225034Z_fractional_frozen_tail_distribution.md
- U2345 https://github.com/j15marti/pvsnp/blob/0eb0e30154af076dc8b59842b1623563e57ddf69/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-14_014014Z_density_sensitive_common_seed_envelopes.md
- U2361 https://github.com/j15marti/pvsnp/blob/38b37092cfe1326ce5e0a592147380d3c55ca75d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-14_024913Z_indexed_bit_recognizer_high_blocked_low.md
- U2362 https://github.com/j15marti/pvsnp/blob/a87edca843faa234875a38029a081fb9e12acf15/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_025102Z_one_sided_local_trace_high.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged fractional-channel accounting only; obsolete deterministic product frontier not reused).

Primary literature: Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf printed A:21, Theorem 5.2 image verified; Valiant–Vazirani https://ics.uci.edu/~vazirani/ValVaz.pdf printed p85 image verified (unique witnesses are not made dense by existence); Chvatal 1979 https://doi.org/10.1287/moor.4.3.233 publisher abstract verified (direct PDF fetch failed; elementary union bound below proved independently). Classical finite covering, CNF and complementary diagonalization credited.

## 2. Exact active-clause coverage theorem (unconditional)
Retain EXACT U2184 Q1, M=m^(A+o(1)), original fixed rational A>1, 0<delta<beta<1 and original code-pair selector j=nu_2(m). Fix EXACT U2362 ordinary deterministic family-sound G, its polynomial-clock single-tape totalized local tableau and source-bit decoder. Call its canonical CNF F_m. It has at most M^a clauses for one fixed finite a (enlarge a to absorb fixed overhead), constant clause width, O(log M)-bit addresses, paid polylog M selected clause generation. Satisfiability is equivalent to genuine native NO acceptance, and when SAT its tableau variables have a UNIQUE assignment. No gratuitous free auxiliary variables. Native G pays all its own execution and actual input construction. The checker below does not run G or scan F_m.

Call U2362's one-sign circuit J (there B), physical encoded length b including all W witness ports, address ports, gates, wires and indices. Set X_j=1 iff exists legal W-bit w J(j,w)=1. H is EXACT U2362: first tape J, universal u=(actual clause C, full separate witnesses for its negative literals), last z=(positive-literal selector, witness). The actual matrix validates all mandatory formats and caps, constructs the genuine clause, accepts if any negative-literal witness fails J; otherwise requires a genuine positive witness. Thus H root wins iff X satisfies F_m. No new high matrix. For fixed r with b<=M^(r+o(1)), f=kappa=alpha=r with slack as in U2362.

For fixed legal J, write P(C),N(C) for literal IDs of each actual clause and call C active iff X_j=1 for every j in N(C), including the vacuous empty negative list. Define S_j={w:J(j,w)=1}, A_C=union_{j in P(C)} S_j. Active clauses of winning J have nonempty A_C. Let a common bank c be a finite list of actual W-bit witnesses, chosen BEFORE the full universal u.

Low matrix W_low(m,J,c,u):
    validate actual J,c, all caps and native source/address framing
    generate the ACTUAL F_m clause C, using fixed decoder
    if optional invalid clause index: pass only after mandatory validation
    evaluate all actual negative-witness tests from R_H
    if any fails: accept (as original R_H does)
    for each stored w in c:
        for each actual positive literal j:
            evaluate J(j,w)
            if 1: accept (actual legal positive response)
    reject
All full negative-witness choices remain universal. No redefinition by seed coverage. Mandatory failures reject; all failed evaluations, complete physical list and input tape padding paid.

For each u, acceptance implies existence of an actual legal last response of the SAME H, for ANY malicious J,c. Conversely the universal low condition for fixed J,c is precisely that c intersects A_C for each active clause C. Proof: inactive clause has some empty negative S_j, hence all antecedents fail. Active clause admits simultaneous actual negative witnesses; for that challenge the only way to accept is the bank hitting A_C. No dependence of the positive bank on the actual negative witnesses is needed. The effective obligations number N=|active clauses|<=M^a, though physical u ranges over exponentially many witness tuples.

New uniqueness refinement: on a winning J, the following are equivalent:
(i) bank hits all A_C of active clauses;
(ii) bank hits S_j of EVERY true tableau bit j;
(iii) the deterministic underapproximation Y_j=OR_{w in c} J(j,w) is the exact native tableau.
(ii) iff (iii) because Y<=X. (ii) implies (i). For (i) => (ii), for each true j change only X_j to zero. Uniqueness implies some clause becomes false. That clause was satisfied solely by the positive literal j, and every negative variable was true in X. Thus it is active and A_C=S_j. This also proves min active-clause uniform density equals min true-bit witness density when X has a true bit. If no active clauses, the empty bank suffices; uniqueness implies there are no true bits. In nonunique formulas (i) implies Y satisfies F_m, but the converse fails: for clause NOT x OR y and X=(1,1), empty bank gives Y=(0,0) satisfying but does not hit A_C=S_y. The actual tableau uniqueness is essential for claiming equivalence. No false replacement of the high's negative witnesses by bank-only negative tests is allowed.

## 3. Paid same-H coverage and exact native progression floor
For K seeds, ordinary indexed RAM with O(log M)-bit words performs the complete selected branch in soft-O((K+1)(b+W+log m)+m^delta) bit work including actual source reads, all negative choices, physical bank, topology validation, resets, outputs/response, routing, failure and original v tape initialization. A topological evaluation takes soft-O(b+log M), since b includes input ports and wires. Live mutable space <= work up to polylogs, CM_work <= (T+1)(S+1) on the same checker; no unrelated circuit-move bound. For fixed K<=M^(d+o(1)), the high-relative low exponent excluding original padded v is q=r+d (r,d>=0 with slack); equivalently include q=max(r,r+d) with polylogs. There is NO factor p from a SAT decider. Use original strict high caps A*r<beta and A*r<delta, and r+d<1. Then U2260's e=max(delta,Aq) is valid. The fixed L rejects outside literal complement-code match and sufficiently small lengths. At its actual pair progression D'=exists v L<=H<=1-D', hence D'=0, Q1 genuinely FALSE, and every winning J lacks a common bank within caps. Same H, no extra block, no SAT or free witness search.

A sharper single moving-budget version: D=floor(m^A/2^ceil(sqrt(ceil(log2(m+2))))), as U2275. Define a_m=b+W+ceil(log2(m+2))+1. Require (K+1)*a_m<=D and explicit framing with hard timeouts. For a fixed J, K_max=floor(D/a_m)-1. The fixed checker can physically guess padded J and bank before u, cap every field by D, then universally choose actual negative witness slots padded to D and clause index. It is sound on Q1 by Section 2; fixed-width padding ignored only after mandatory format/length checks. Costs O((D+m^delta) polylog m)=o(m^A) including the original universal interpreter. Implement a direct low Lstar(m,v_original) ignoring that original padded tape and absorbing J,c into its own existential block, as U2285/U2362. Fix any second enumerated code; no Q0 soundness or bounded complement equality is asserted for THIS direct low. Original Q1 TRUE iff D'=Lstar; Lstar implies Q1 FALSE. Thus on the original progression of this one actual pair Q1 is genuinely FALSE and no such J,c bank passes for all sufficiently large m. One progression depends on fixed G and checker, not r,d or J; no assertion about locating it efficiently. For original U2260 instead fix r within high caps and use literal complement and frozen J, with moving budget for c; its distinct actual progression gives the same floor on winning J and no need to identify the two progressions. Use fixed rational clocks, bit lengths and finite cutoff. Physical source length can differ from m^A by subpower factors; D=M^(1-o(1)) only in exponent sense, not a claim D<M for every m. The actual interpreter bound is m^A, so slack is valid.

Let rho=min_{active C}|A_C|/2^W for winning J with at least one active clause. For K>=1, K independent uniform W-bit words miss some active clause with probability <=N(1-rho)^K. If this is <1 a common literal bank exists. This is existential finite counting, not free acquisition or randomized low checking. All bank words are physically guessed before u. The number N is polynomial, so a positive success fraction rho>=M^(-d-o(1)) yields a bank of M^(d+o(1)) words. This avoids the additional M^alpha factor in a generic all-u union bound; it is a proved projection of the EXACT U2362 matrix, not an arbitrary signature-count promise.

On the direct moving-budget progression, for each winning J with K_max>=1, absence of a bank implies
    N(1-rho)^K_max >= 1,
    rho <= 1-N^(-1/K_max) <= ln(N)/K_max.
If N=0, empty bank would already be accepted. For any fixed r<1 and b<=M^(r+o(1)), K_max>=M^(1-r-o(1)), hence
    min_{j:X_j=1} Pr_uniform_w[J(j,w)=1] <= M^(r-1+o(1)).
For fixed r within original high caps the same statement holds on the original frozen-tail progression. This is an unconditional scoped density exclusion for any actual accepting-trace representation meeting its hypotheses. It strengthens U2362's SAT-based r<1/p exclusion in the dense-witness regime: even when p*r>=1, dense fibers with r+d<1 are impossible on the respective progression. Constant uniform success on all true bits is ruled out for every subunit r by the direct version. The uniqueness identity also shows that a literal bank with paid total cost would supply a deterministic trace-index circuit via OR, consistent with the previously established deterministic floor. No claim that all NP recognition circuits must be dense, nor that sparsity alone implies hard witness selection.

## 4. Countercontrols and attempted high acquisition
One-sign J(j,w)=b(j) AND [w=0^W], for any exact deterministic native trace-bit circuit b, has witness density 2^-W on all true bits, but the one-record bank {0^W} works. Alternatively J(j,w)=b(j) AND [w=j] with appropriately padded addresses can require one literal bank record per true bit yet a cheap deterministic selector w=j. Both preserve actual trace semantics, and can be realized for an easy fixed genuine FALSE slice (constant-reject enumerated low code) with an ordinary G ignoring all other inputs; no claim that the hard progression is easy. More generally appending t compulsory zero witness ports multiplies each nonempty density by 2^-t while preserving truth of J and the actual high polarity game; for fixed r>0 and t<=M^(r/2), physical size/time exponents remain r up to slack. Thus neither high completeness nor P=NP alone forces this raw density bound in the needed direction. One cannot infer density from count of clauses, witness verifiability or a short trace descriptor. Also, checking only bank-sampled negative witnesses would be unsound even for a single negative unit whose only accepting witness lies outside the bank. The full original u is retained.

MARKED CONTRADICTION: Assume P=NP. Fix ordinary exact polynomial algorithms for explicit QBF2 and SAT, including actual finite exponents and model conversions, before fractional scales. As U2362, actual complete G exists with fixed polynomial native clock, including physical Q1 construction. The prospective high route would acquire honest compact J with r<min(delta/A,beta/A), plus uniform witness density >=M^(-d-o(1)) with r+d<1. If acquired on all genuine FALSE sources, Section 3 supplies exact same-H low and contradicts U2260. Example A=1.21,delta=.61,beta=.98,r=.45,d=.4 gives f=kappa=.45, Af=A*kappa=.5445, q=.85, e=1.0285. These are prospective, not an acquired verifier with coverage. Even for p=5, p*r=2.25 would fail the earlier SAT-based low, while this low would fit. Fix p before scales; it is not used in the seed-checking branch. Collapse supplies exact polynomial decisions/search at the explicit scale, NOT a compact circuit encoding the full trace and NOT an inexpensive reparameterization with dense witnesses. The one-sided trace predicate on binary (m,j) can use exponential time in that descriptor length; padded explicit computations restore the large physical scale. No reduction to a fixed-PH language on microscopic length has been proved. pnp U1063 only absorbs already proved fractional explicit channels. END MARKED CONTRADICTION.

Next smallest high target: derive a source-correct subunit one-sign trace recognizer for the exact complete G, with genuinely useful late existential witnesses that are NOT already deterministically enumerable by a common affordable bank; if using SAT-based low, separately derive the stricter r<1/p upper bound, which U2362 shows would immediately contradict the actual progression. The dense-witness shortcut cannot be justified by qualitative collapse alone. No arbitrary native G restrictions beyond U2362. Neither acquisition proved; no separation.

## 5. Executed finite audit
Python exhaustive enumeration: two variables, four possible witnesses, all 16 support masks per variable, all 9 non-tautological clauses including empty, all 16 banks, all 256 subsets of the eight nonempty clauses. 36,864 clause-bank tests (full negative witness product compared with exact active-clause rule), 131,072 winning-formula/bank checks, 69,632 unique-tableau bank equivalences, 20,484 exact rational union-bound checks, 68 true-bit critical-clause instances, 4,335 unique-assignment nonempty density equality checks. Zero discrepancies for corrected claims. The initially attempted general converse "Y satisfies iff bank hits active clauses" FAILED; corrected to implication, 1,437 nonunique converse failures explicitly counted. Minimal example in Section 2. Reproducible core:
    for masks in product(range(16), repeat=2):
        X = sum((a!=0)<<i for i,a in enumerate(masks))
        for F in all_subsets(eight_nonempty_clauses):
            sols = [x for x in range(4) if sat(F,x)]
            if X not in sols: continue
            active = [OR(masks[j] for j in C.pos) for C in F
                      if all(masks[j] for j in C.neg)]
            for bank in range(16):
                Y = sum(bool(a&bank)<<i for i,a in enumerate(masks))
                low = all(bank&s for s in active)
                assert not low or Y in sols
                if len(sols)==1: assert low==(X==Y)
            if active:
                rho_num=min(s.bit_count() for s in active)
                for K in range(1,5):
                    if len(active)*(4-rho_num)**K < 4**K:
                        assert any(all(bank&s for s in active)
                                   for bank in range(16) if bank.bit_count()<=K)
Use ternary signs (-1,0,+1) per variable to enumerate non-tautological clauses; sat is ordinary Boolean CNF truth; OR(empty)=0. For the critical clause test remove each true bit and inspect the failing clause. The finite tests are not actual U2184 native execution, asymptotic benchmarks or formal proof certification.

## 6. Barrier and scope audit
The exact raw-input lift from U2184 universally challenges actual source equality, including length and all bits; merge this independent challenge with u, keep J,c before it, later response cannot repair mismatch. No new raw source normalization or semantic equivalence by hash. Source-aware checking uses only the fixed decoder; if source changes, regenerate actual selected clauses, not an assumed shared tape. All model claims refer to ordinary bounded-word bit-charged alternating checks, not deterministic FLMV/Williams resource exclusion. Local CNF authentication and finite covering are classical; arbitrary oracle semantics cannot be silently compiled into local transition rules. No demonstrated relativization, natural-proofs or algebrization bypass. No free SAT, exact counting, ETH/SETH or cryptographic hardness. Review targeted; no archive-wide certification. P versus NP OPEN.
