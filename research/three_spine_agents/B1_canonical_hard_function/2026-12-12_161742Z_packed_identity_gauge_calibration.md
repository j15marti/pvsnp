# Packed identity-gauge calibration for canonical semantic access
2026-12-12 16:17:42 UTC iteration identifier. Scoped unconditional equivalence and quantitative common-bank exclusion; no separation. No literature priority claim.

## 1. Intake and unchanged scale
Read AGENTS.md, current README opening and registry (targeted entries and tail through U1822), four requested Library manuscripts (complete defining/transfer sections of _Complete_kannan_logstar_compact_verification_attempt_2026-12-11.md, kannan_indexed_access_construction_2026-12-11.md, kannan_logstar_circuit_lower_bound_2026-12-11.md, kannan_shortest_circuit_proof_attempt_2026-12-11.md), model/transfer sections of latex/williams_resource_transfer_2026-12-09.tex (U0539–40). Read U1808, U0486–87, U0123, U1750 and peer U1810/U1811/U1813, pnp U1150. Targeted review rather than archive certification.
- U1808 https://github.com/j15marti/pvsnp/blob/0927c363671483fdaf01c1cb3957d4f6597b072e/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_151608Z_gauged_aperiodic_frontier.md
- U0486–87 https://github.com/j15marti/pvsnp/blob/main/research/time_indexing_agents/06_proof_integration/2026-12-11_0741Z_telescoping_word_gauges_and_tape_monoids.md
- U0123 https://github.com/j15marti/pvsnp/blob/main/research/bitmap_closure_agents/05_retained_epsilon/2026-12-11_0729Z_first_arrival_double_wrapper.md
- U1750 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_112458Z_relative_cut_minimality_judge.md
- U1810 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B2_levin_mcsp/2026-12-12_151915Z_source_independent_root_bank.md
- U1811 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_152906Z_log_advice_block_diagonal.md
- U1813 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_153107Z_higher_face_differential_repair.md
- pnp U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md

Retain exactly the shortest-then-lex ordinary AND/OR/NOT circuit f_m on r=2 ceil(log2(s+2)) inputs, s=m^log*_2 m, constants/projections free, fan-in two. Counting and first one-bit crossing give s<CC(f_m)<=s+2r+3; M=2^r=Theta(s^2). Ordinary oracle selection is polynomial in s, not in log s. The assigned target is one fixed PH oracle with charged f_m circuits of size s^o(1), not a changing level or an expanded table.

## 2. Packed identity-gauge theorem (unconditional)
Fix a finite permutation group G <= S_q with q constant, identity 1. Use chronological products P(t)=F_(t-1)...F_0. Consider a genuine family of words V_x for all x in {0,1}^n, each of length <=H=2^b, padded on the right with identity to H. Their actual indexed letter accessor must be source-authenticated whenever this theorem is used as a verifier. Put
 W = concatenation in lexicographic x order of (V_x V_x^(-1)),
where inverse reverses the word and inverts each letter. The horizon is J=2^(n+b+1). For 0<=i<J, the top n bits of i give x, next bit selects forward or inverse, and low b bits give the internal position. The inverse position is bitwise complemented. Thus an ordinary joint letter accessor for V_x gives a joint accessor for W with O(n+b) routing/representation overhead and one genuine letter call; no iteration through earlier blocks. The entire product is 1. At midpoint t_x=(2 int(x)+1)H the true prefix product is exactly product(V_x).

Let a common ordinary gauge G_t be encoded by a multioutput Boolean circuit of g internal gates on d=n+b+2 address bits (enough for endpoints). Suppose W has a full-word U1808 valid partition into aperiodic intervals and exceptional singletons. The normalized letters E_i=G_(i+1) F_i G_i^(-1) are permutations. A finite aperiodic transformation monoid contains no nonidentity permutation: a permutation satisfying a^k=a^(k+1) is identity. Thus all regular letters are 1. Keep all K exceptional addresses and their actual normalized permutations, sorted in chronological order; this list is physical, not a virtual oracle. For every t,
 P(t)=G_t^(-1) (product chronologically of E_i with i<t) G_0.
This is exact noncommutative telescoping, not a rearrangement of factors. Hardwire the genuine G_0. Build a Boolean circuit on x that calls the one gauge circuit at t_x and forms the product of the K exceptions in order, selecting each with a d-bit comparison i<t_x and replacing the excluded ones by identity. Constant q permits constant-size multiplication, inversion and selection. Standard bit comparison costs O(d) gates. The circuit for product(V_x) thus costs at most g+C_G(K+1)d gates, with fixed constant C_G, including address routing and output test. If the gauge is instead a clocked program of physical code/clock <=h, convert it using a fixed polynomial time-to-circuit simulation, not a free oracle. Full physical encoding also pays all d-bit address constants and O(log(g+Kd+2)) gate-ID bits per gate. This extraction needs no source evaluation: it is a nonuniform consequence of a genuine full-word gauge, not a uniform method to find the gauge. QED.

Canonical consequence. If the actual V_x have product a fixed nonidentity gstar iff f_m(x)=1 and identity otherwise, put n=r. Every genuine common full packed gauge obeys
 g + C_G (K+1)(r+b+2) > s.
In particular a jointly subpower ordinary gauge, list and address width are unconditionally impossible, even if no PH collapse assumption is made. This is a restriction on the full packed bank, NOT a lower bound on all independent per-input witnesses. It explains why merely packing local successful certificates into one common chronological gauge cannot supply compact canonical acquisition. It also does not rule out U1792 relational tokens, a PH rather than ordinary gauge, or authentic per-input gauges.

## 3. Universal identity-word calibration (unconditional equivalence)
There is one uniformly polynomial-time indexed family W_n over S5, with every total product identity, for which the existence of ordinary polynomial-size full-word U1808 gauges with polynomially many exceptions at every sufficiently large n is equivalent to PSPACE subset P/poly.

Construction: use the fixed polynomial-time reduction U0123 from binary-encoded TQBF on n-bit strings x to a circuit-indexed S5 word V_x whose product is 1 for false and a fixed 5-cycle for true. Invalid formula encodings give identity words. U0123 recursively uses Barrington's commutator for AND, inverse and a fixed cycle for NOT, and De Morgan for OR. Its exponentially expanded length has polynomially many address bits and an ordinary polynomial-time index algorithm (descend the commutator template, track assignment/inversion and compare polynomial-bit child lengths). Select one fixed polynomial b(n) bounding all horizon address widths, pad every word to 2^b(n). Polynomial-time construction of the reduction description from x and evaluation at an index can be composed by one fixed polynomial-time procedure. Apply Section 2 packing. W_n is specified by n and a fixed program, with physical unary polynomial clock and all n+b(n)+2 address bits paid. It does not contain a free truth table. Its total identity follows independently of truth values of TQBF.

Forward: polynomial-size gauge and polynomial-size exceptions at the actual W_n give polynomial-size circuits for TQBF at n via Section 2. Finite exceptional n are absorbed into constants. TQBF is PSPACE-complete; polynomial-time reductions and ordinary circuit composition imply PSPACE subset P/poly. Conversely if PSPACE subset P/poly, the fixed indexed prefix-product bit language for W_n with unary n, fixed-width address t and fixed output bit index belongs to PSPACE: iterate with a polynomial-bit counter, maintain the constant permutation, and evaluate each genuine letter by the fixed polynomial clock. This may take exponential time but polynomial space. Hardwire n and extract its constant number of bit circuits; they give ordinary polynomial-size circuits for G_t=P(t)^(-1), which normalize all letters to identity. One regular interval and zero exceptions suffice. The circuit existence is nonuniform and no acquisition algorithm is asserted. This equivalence is not a proof of either side. It is stronger calibration of the full common-bank format than the U0123 word-product decision classification: all total answers on this family are trivial, and the issue is the prefix-gauge requirement. Under the separate premise PSPACE not subset P/poly, no polynomial cap works on all large n; no unconditional superpolynomial gauge-size conclusion follows.

## 4. Fixed PH checking and original-scale attempt
For an already authenticated source, a proposed common gauge circuit and explicit exceptional list are verified by one fixed Sigma2 language: guess bounded descriptions, universally challenge position i, compute actual letter and both gauge values, check that E_i equals listed normalized permutation if i is exceptional and identity otherwise, check legal group encodings, endpoints, sorted distinct in-range list and cap. At every branch charge full physical query L (descriptor, unary clocks, gate list, all K addresses, actual source and gauge calls, failed branches, routing). Fixed exponent branch T<=L^c0, S<=O(L+T), CM<=O((T+1)(L+T+1)) on that same branch. This is not a deterministic evaluation time bound. In an actual uniform constructor charge search and failures separately, including all materialized words; the packing is cheap only with a genuine joint accessor. An arbitrary purported canonical letter program remains unauthenticated. Nonuniform advice is allowed in the original circuit-existence target but is not a uniform SAT algorithm.

MARKED CONTRADICTION ONLY: Assume P=NP. Fix one actual Sigma2 gauge judge A and its fixed polynomial circuit simulation exponent c before choosing any sequence of m. A weaker valid target than a common packed gauge is a genuine joint indexed word accessor plus independent per-input valid gauge receipts for all canonical bit inputs, with physical query length L_m=s^o(1) and outer ordinary circuitry s^o(1). The verifier certifies the correct final group product, using the supplied actual source, with a separate witness for each x. Completeness of these receipts would allow ordinary oracle substitution at cost s^o(1) and contradict s<CC(f_m). END MARKED CONTRADICTION. Section 2 shows that acquiring one small ordinary full-word gauge across all x is too strong; independent per-input witnesses (or a different relational cancellation certificate) must not be replaced with that premise. No independent compact witness existence theorem is established. U1750 cut variant still needs authentic semantic port access with favorable exclusive deletion ratio.

Attempted direct source construction: use U0506's Barrington grammar for the actual canonical circuit; materializing its grammar already costs at least order s gate records in the literal compiler, and a deeply nested expanded group word may need O(s) address bits. Neither gives a subpower physical query. Padding the known explicit canonical QBF yields at least polynomial-in-s queries, not the required subpower rate. Li's single-valued FS2P range avoidance gives another S2E near-maximal source at expanded explicit circuit scale; it does not identify this canonical circuit or improve the required hardness-to-translation ratio. Kannan's exponent-dependent language likewise does not normalize a varying exponent. No assumption about easy witnesses or free oracle access.

## 5. Attacks and exact finite audit
1. A word followed by its inverse is a trivial equality certificate by structural cancellation, even when its midpoint product is expensive. Hence the result is not a lower bound on all identity proofs, nor a general lower bound on semantic bit decisions. U0487 gives the raw-bit predecessor example; our packing raises it to a nonuniform all-instance equivalence.
2. A suffix-only admission could certify an independent constant output or discard some prefix, so the extraction requires the actual full word. For permutations no nonconstant output test can become constant over all states by a suffix permutation, but other proof modes may still use identity cancellation.
3. If gauge witnesses may differ with x, the extractor has no one common circuit and fails. No logical inference from local witness existence to a compact shared bank.
4. Do not replace chronological products by commutative multiplication. Tests use exact S3 tuples and intentionally noncommuting factors; no numerical approximation.
5. A packed source with fake letters may produce any claimed outputs; recurrence verification authenticates semantics relative to actual letters, not their canonical identity.

Executed Python exact tests: 1,119,744 prefix-gauge identities (all length-3 S3 words, all length-4 gauges, every prefix), plus 8,000 packed midpoint checks (1,000 seeded eight-block length-four words, inverse cancellation and arbitrary initial gauge with four seeded exceptional locations). Zero discrepancies. Reproducible core:

    from itertools import product, permutations
    from random import Random
    q=3; e=tuple(range(q)); G=list(permutations(range(q)))
    def mul(a,b): return tuple(a[b[i]] for i in range(q))
    def inv(a): return tuple(a.index(i) for i in range(q))
    def pref(w):
        p=[e]
        for a in w: p.append(mul(a,p[-1]))
        return p
    cnt=0
    for w in product(G,repeat=3):
        p=pref(w)
        for gs in product(G,repeat=4):
            es=[mul(gs[i+1],mul(a,inv(gs[i]))) for i,a in enumerate(w)]
            E=[(i,a) for i,a in enumerate(es) if a!=e]
            for t in range(4):
                pr=pref([a for i,a in E if i<t])[-1]
                assert p[t]==mul(inv(gs[t]),mul(pr,gs[0]))
                cnt+=1
    assert cnt==1119744
    rng=Random(1748); cnt=0
    for _ in range(1000):
        words=[tuple(rng.choice(G) for _ in range(4)) for j in range(8)]
        w=[a for v in words for a in v+tuple(inv(a) for a in reversed(v))]
        p=pref(w); assert p[-1]==e
        es=[e]*len(w)
        for j in rng.sample(range(len(w)),4): es[j]=rng.choice(G)
        gs=[rng.choice(G)]
        for a,b in zip(w,es): gs.append(mul(b,mul(gs[-1],inv(a))))
        E=[(i,a) for i,a in enumerate(es) if a!=e]
        for j,v in enumerate(words):
            t=8*j+4
            pr=pref([a for i,a in E if i<t])[-1]
            assert pref(v)[-1]==mul(inv(gs[t]),mul(pr,gs[0]))
            cnt+=1
    assert cnt==8000

These tests validate group identities, not PSPACE or canonical asymptotics.

## 6. Literature and barrier audit
Barrington's original MIT report https://dspace.mit.edu/entities/publication/7b16f29b-5ef5-4614-95c8-3546518e4ece verifies width five NC1 result; U0123 adapts it to circuit-indexed QBF. Stockmeyer and Meyer, https://people.csail.mit.edu/meyer/meyer-stockmeyer-word-probs.pdf (1973, pp.2–3; verified table) establishes unbounded quantified Boolean truth PSPACE completeness. Kannan https://dspace.mit.edu/entities/publication/ad059c80-ec46-408e-918a-3f5cee2242d1 and Li https://eccc.weizmann.ac.il/report/2023/156/ (2024 revision) checked primary abstracts; no claim of full-text recertification. Circuit-indexed words differ from explicit straight-line grammar compression; see Lohrey https://www2.informatik.uni-stuttgart.de/fmi/ti/veroeffentlichungen/pdffiles/Lohrey2006siam.pdf. No ordinary unrestricted time-space exclusion invoked. Group telescoping and packing survive oracle substitution with appropriate charged oracle models; the explicit ordinary reduction does not establish a nonrelativizing acquisition theorem. No constructive large useful truth-table property is provided, so no natural-proofs bypass claimed; no algebrization bypass (Aaronson–Wigderson https://eccc.weizmann.ac.il/report/2008/005/). No cryptographic, ETH or SETH assumptions.

## 7. Next smallest target
Establish one genuinely canonical pre-suffix port with source-authenticated compact independent per-input (not a common full packed word) relational or group-product receipts, and sufficiently large exclusive deletable volume under U1750. The exact new theorem excludes the tempting common-bank strengthening on the unchanged hard function and calibrates the generic interface via PSPACE subset P/poly. It does not establish the assigned fixed-PH subpower decoder or an improved hardness-to-translation ratio. P versus NP remains open.
