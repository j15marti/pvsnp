# DLU-1: dense binary-length universality of semantic acceptance, even without history values

**2026-12-10, 19:45 UTC research slot. Status:** proved scoped equivalence of hypotheses, conditional almost-everywhere average-case circuit lower bound, and an unconditional pointwise-versus-joint indexing distinction. P versus NP remains open. AI-assisted derivation, not independent refereeing or a priority claim.

## 1. Intake and distinction from current results

Reviewed the current [README](../../../README.md) (blob 6a2190638200afc0974b97ae194804ec5384ef6a), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842; matching [pnp source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [Williams resource transfer](../../../latex/williams_resource_transfer_2026-12-09.tex), [proof frontier](../../../latex/proof_frontier_2026-12-09.tex), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex).

Enumerated actual current agent directories via GitHub contents, then retrieved [CRF-1](../../time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md), [DSA-1](../../time_indexing_agents/02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md), [SAC-1](../../time_indexing_agents/04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md), [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), [RIDC-2](../08_robust_algebraic/2026-12-10_1126PT_RIDC_CODE_DISTANCE_AND_BRANCHING_WIDTH.md), and [IHD-9.1](../09_dependency_fast_forward/2026-12-10_1935Z_single_prefix_E_equivalence_rank_reset.md). FCIC-SU and IHD-9.1 already establish fixed-clock, single-prefix *output/history* universality; SAC-1 establishes sequential advice cutoff and circuit-equivalent lookup; RIDC-2 establishes local correction and systematic probe bounds. Do not count those as new results here.

Cross-read actual pnp [UWI-1 definition](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER pivot handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [RCA](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), and [TUA](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2201Z_RANGE_TIMED_UNIVERSAL_AVOIDANCE.md). UWI's witness portfolio equivalence, the wrapper's exact partial contraction and all-input failure, and RCA/TUA's charged range-avoidance predicates do not grant a uniform cross-length semantic decoder. AXIOM-LOCAL source binding was recovered through IHD and peer notes, not a separate independent AXIOM theorem.

The new issue is whether replacing the history by the final acceptance bit avoids E-wide circuit complexity. **At each fixed length it does; when one circuit is required to cover all binary length descriptions in a dyadic block, it does not.** We establish this for even approximate semantic circuits, without preserving any simulated output tape.

## 2. Dense universal language

Let CC denote ordinary bounded-fan-in Boolean gate count, and let

    C_E: for every f in E=DTIME(2^{O(n)}) and every delta>0,
         infinitely many n have CC(f_n) <= 2^{delta n}.

Equivalently, for each f there is an increasing sequence of lengths along which log(max(2,CC))/n tends to zero. This is not a known theorem.

Use a fixed effectively parsable prefix-free tag for every pair (ordinary deterministic program M, integer K>=1), of constant length tau for each pair. For example, double the bits of a self-delimiting encoding and terminate with a distinct pair. On an l-bit input w, a fixed universal language U parses a complete tag, sets n=floor((l-tau)/K), reads the next n bits x, **ignores all remaining suffix bits**, and simulates M(x) for at most 2^l native steps. Invalid inputs and timeouts reject. An ordinary universal interpreter with polynomial overhead in the simulated step count, program length and input length has a bound 2^{r0 l} for a fixed absolute constant r0 (enlarge for small l). Thus U belongs to E. No oracle or uniform access to an infinite table is used.

For every f in E choose a deciding M and a fixed integer K exceeding its exponential time exponent, with strict slack for constant factors. For all sufficiently large l, on the entire cylinder of the corresponding tag, U_l(w)=f_n(x). Its density 2^{-tau} is independent of l. Unlike a zero-padded projection, this is a positive-density embedding.

**Lemma DLU-1A (dense restriction).** If a circuit C_l approximates U_l with uniform error at most e, then for each fixed tag there is a restriction of C_l (fix the tag and unused suffix) of no greater gate count, computing f_n with uniform error at most 2^tau e. Proof: condition on the tag, then average over suffix strings; at least one fixed suffix achieves no more than the conditional mean error. The chosen suffix is charged as constants, not efficiently acquired. For exact circuits this gives a projection to each f at every sufficiently large l. In particular, exact subexponential circuits for U infinitely often are equivalent to C_E.

## 3. Put dense universality into the final decision, not the output tape

Use the ordinary D_3 from IHD: on x_{i,N}=1^i 0^(N-i), simulate the ith machine for N^2 native steps, negate its halted decision, accept on timeout. The explicit input is scanned when required. Any implementation with the same decision semantics and clock suffices; output preservation is unnecessary here.

Choose one integer A>r0+3, enlarging it if a fixed common-tape conversion requires extra slack. A fixed ordinary program P parses its input length N, obtains m=floor(log_2 N), and interprets the m lower binary bits of N as y (including leading zeros). Let l=floor(m/A). Run U on the first l bits w of y, and return the opposite of U(w). Binary length calculation by a sequential scan costs at most O(N polylog N). Simulation costs 2^{r0 l} polylog N, strictly subquadratic with the chosen A. Conversion to the fixed machine enumeration with quasilinear overhead remains below N^2. Thus P halts in the diagonal clock at every sufficiently large N, and its fixed enumeration index i_L is permitted eventually.

Define the **joint binary-length acceptance function**

    a_m(y) = D_3(x_{i_L,N}),  N=2^m+int(y),  y in {0,1}^m.

For all sufficiently large m,

    a_m(y) = U_l(y_1 ... y_l).

The trailing m-l bits are irrelevant. The language a is in E by direct simulation, since N<2^{m+1} and D_3 takes O(N^3) actual time. No index construction is assumed. Every f in E is encoded on a fixed positive-density subcylinder of these binary lengths, with argument length n=floor((floor(m/A)-tau)/K)=Theta(m), and with unused bits at both stages. There are 2^m different ordinary input lengths in the block. This is a hardness statement *across* lengths, not about an N-bit input distribution.

**Corollary DLU-1B.** C_E is equivalent to a having exact circuits of size 2^{o(m)} on an increasing infinite sequence of lengths m. Forward: a belongs to E. Reverse: restrict to any fixed tag and arbitrary unused bits, obtaining an exact circuit for f_n; the n values are unbounded and may be made strictly increasing. This works at every sufficiently large m, so no intersection with a particular residue class is required.

**Unconditional control.** i_L is not an eventually accepting prefix: fixed tags for constant-zero and constant-one programs both yield nonempty cylinders in every sufficiently large dyadic block. It would be incorrect to apply FCIC's eventually-accepting-prefix quantifier directly to i_L. DLU is a separate barrier to a proposed *joint across-length* semantic compiler, not an unconditional refutation of FCIC or SACL.

## 4. Robust semantic equivalence, even for ordinary Boolean outputs

**Theorem DLU-1C.** The following are equivalent, with no collapse assumption:
1. C_E.
2. Along an increasing infinite sequence of m, a_m has circuits of size 2^{o(m)} with uniform Boolean error o(1).

The reverse direction requires coding; an approximate circuit for a generic f is not automatically an exact one.

Proof of 1=>2: use DLU-1B with zero error.

Proof of 2=>1: fix any f in E. Construct an auxiliary Boolean language F_f in E with a locally correctable encoding of f's length-n truth table at each sufficiently large input length t. Set n=floor(t/J) for a sufficiently large fixed J. Split n address bits into blocks of h=ceil(log_2(n+1)) bits, r=2^h, k=ceil(n/h). Pad the Boolean table to kh bits, assigning zero to addresses outside its canonical n-bit slice. Interpolate on r distinct grid elements per coordinate in a field F_q of characteristic two and size q a power of two, with 8(D+1)<=q<16(D+1), D=k(r-1). Choose a canonical irreducible binary polynomial defining F_q by exhaustive polynomial search and trial factor testing, costing poly(n), since log q=O(log n). All field addresses use exactly k log_2 q=O(n) binary bits, with **no invalid-address density loss**. The unique polynomial P has individual degree <r and total degree <=D.

Use a Hadamard inner code for each field symbol: given a field point z and a binary vector v of length log_2 q, F_f outputs the binary inner product <repr(P(z)),v> mod 2. Interpret the first k log_2 q+log_2 q bits of its t-bit input as (z,v) and ignore the surplus. Fix J large enough to make this fit for all large t. F_f is in E: compute P(z) by tensor Lagrange interpolation over r^k=2^{O(n)} grid points; each f evaluation takes 2^{O(n)} time, and field arithmetic and encoding cost poly(n). The total remains 2^{O(t)}. No claim of a fast construction of its circuits.

Now apply dense universality of a to the single fixed tag for F_f. From each good m, condition on this tag and use averaging to fix every irrelevant suffix bit, including the padding in F_f. This gives a Boolean circuit G for the code bits (z,v) at source length n=Theta(m), of size 2^{o(n)} and uniform error eta=o(1). The constant tag-density factor is harmless for this fixed f. Distinct increasing source n can be selected.

At a fixed z, evaluate G(z,v) at all q inner-code arguments. Decode the nearest Hadamard codeword by exhaustive comparison with all q candidate symbols, breaking ties deterministically. Distinct symbols have relative distance 1/2. If inner error is less than 1/4, the recovered symbol is exactly P(z). By Markov, at most 4 eta of all field points fail this condition. For sufficiently large good m, eta<=1/128, hence the resulting field evaluator is correct on >=31/32 of field points. This uses q=poly(n) queries and poly(n) local computation, or conservatively a polynomial-size Boolean circuit composition. It is essential to use the inner code or another robust symbol conversion: simply concatenating coordinate bits would multiply error by log q, which need not preserve eta=o(1).

Apply the RIDC-2 local correction argument: for target grid point z_0 choose uniform direction u in F_q^k; each z_0+t u for nonzero field t is marginally uniform, so expected symbol errors <=(q-1)/32. By Markov, at most floor((q-1)/4) errors with probability >=7/8. The restriction has degree <=D and D+2 floor((q-1)/4)<q-1. Berlekamp-Welch or equivalent unique Reed-Solomon decoding recovers P(z_0) at t=0 in poly(n) bit time. A fixed default is used on decoding failure. O(k log q)=O(n) independent directions and majority, followed by a union bound over q^k targets, give one nonuniform direction list of O(n^2) bits working for every target. This list, all finite-field data, and every call to G are charged to the resulting circuit. No probabilistic final correctness is used. Composition yields an exact f_n circuit of size poly(n,CC(G))=2^{o(n)}. The overhead exponent is fixed (indeed a poly(n) number of copies of G suffices); no input-dependent program exponent or advice is uncharged. Thus f has the required infinitely-often subexponential circuits. Since f was arbitrary, C_E follows. QED.

The characteristic-two field and inner code handle two genuine failure modes of a naive robust reduction: exponentially small valid-point density in padded prime-field addresses, and accumulation of bit errors into symbol errors. This is an ordinary finite coding construction, not a new derandomization theorem.

## 5. Conditional almost-everywhere constant-error hardness of the joint semantic bit

Under P=NP, a fixed average-case hard f in E exists by the same explicit-table counting and PH collapse method as the existing H-star construction. Here is a self-contained version adapted to DLU.

For source length n let L=2^n, s=floor(L/[64(n+1)]). Counting bounded-fan-in circuits gives at most 2^{L/16+o(L)} circuits of size <=s (a generous bound follows by encoding gate type and two predecessor indices, output index, and gate count). A uniform random L-bit table is within Hamming distance <=L/4 of any fixed table with probability <=2^{-(1-H_2(1/4))L}, where H_2(1/4)<0.812. A union bound leaves a table at distance >L/4 from every small circuit for all sufficiently large n. More loosely one may bound circuit count by 2^{L/8}, still sufficient. Finitely many small n can be handled separately.

On the explicit unary L scale, the prefix-extension predicate "there exists a completion at distance > L/4 from every circuit of size <=s" is Sigma_2^P: guess the completed table, universally quantify a padded circuit description, compute its whole truth table and mismatch count in polynomial time in L. Under P=NP this fixed predicate has a polynomial-time decider. L sequential prefix calls generate the canonical missing table in L^{O(1)} time. Its bit language f belongs to E with a fixed, possibly collapse-dependent exponent. In particular, for all sufficiently large n no circuit of size <=s has uniform error <=1/4.

Select the dense universal tag (M_f,K) for this f. For all sufficiently large m, if a circuit for a_m has error <=2^{-tau}/8, fix the trailing bits and tag and remaining unused bits as in DLU-1A. It gives a circuit for f_n with error <=1/8. Therefore:

    CC_{error <= epsilon0}(a_m) > floor(2^n/[64(n+1)])
                               = 2^{m/(AK)-O(log m)},
    epsilon0=2^{-tau}/8 >0,

for all sufficiently large m. The constants A and the prefix i_L were fixed without a SAT solver; K and epsilon0 may depend on the chosen f, hence on the collapse solver. No uniform numerical epsilon0 independent of that solver is asserted.

This conditional lower bound on a single final-decision language, over binary lengths, holds even if the diagonal interpreter erases all simulated outputs and never generates a hard table. The construction computes only one bit per length. It differs from output-preserving FCIC-SU: the hard table is distributed over many lengths rather than stored in one execution.

## 6. Consequence for a semantic-only closing target: charge acquisition, not the pointwise bit

At any one N, the entire vector

    v_N[i] = D_3(x_{i,N}), 1<=i<=floor(log_2 N)

has only floor(log_2 N) bits. It has an unconditional O(log N)-bit representation and a fixed ordinary sequential lookup time poly(log N) on the compact source. No E-easiness hypothesis is needed for this pointwise vector: just store its genuine values. However, this gives neither efficient discovery nor sound authentication. Across all N in a dyadic block the DLU hardness applies to a single row of that vector. A common circuit for (binary N,i) with vanishing error *on the i_L row*, or uniformly over every fixed row, would reintroduce C_E. Vanishing average error over an expanding uniform i-domain does not ensure vanishing error on a specific row and is not covered.

An unconditional acquisition obstruction also follows from the existing self-diagonal theorem: if a uniform deterministic builder could generate v_N exactly in N^{a+o(1)} time for every sufficiently large N, with fixed a<2 and a compact or ordinary input, then parse x_{i,N} in N^{1+o(1)} and use the builder to decide D_3 in N^{max(1,a)+o(1)}=o(N^2). Encode this decider as i*, then D_3(x_{i*,N})=1-D_3(x_{i*,N}) at every sufficiently large length. Thus no such builder exists. This is a uniform construction lower bound, not a pointwise representation lower bound or a SAT lower bound. A nonuniform per-length table bypasses it.

A narrower useful conjectural route (SV-1): a fixed source-bound verifier on compact (N,i) admits YES entries using per-length semantic certificates, without producing history values or a shared circuit across binary lengths. Require global soundness for every guess, all valid i and N, and, for every eventually accepting fixed i, certificates of subpolynomial charged length and local-check time infinitely often along that family. The same verifier and at most two quantifier blocks must work uniformly over all lengths and all i. A certificate may prove any adequate invariant or direct semantic implication; it need not certify the whole vector. For a fixed sound verifier, an instance-level bit table supplied as purported certificate is not sound by mere assertion of the bit.

Conditional closing implication (model-matched): under P=NP choose a fixed polynomial exponent gamma for the fixed NP unary-clock bounded-acceptance language. Choose a positive rational beta with gamma^2 beta<2 after gamma is fixed. Guess a certificate of length <=N^beta (with strict slack for all checking/encoding costs), universally test its claimed source-bound condition with branch cost <=N^beta, and reject invalid encodings and timeouts. Both reductions have explicitly unary-padded clocks on compact input; the full source scan occurs once outside them. The admission decider runs in N^{max(1,gamma^2 beta)+o(1)}=o(N^2). On its own fixed prefix, soundness forces D_3=1 and admission=0 at all large N. SV-1 supplies a fitting certificate on infinitely many such lengths, contradiction. A uniform subpolynomial clock is not assumed; fixed rational ceilings suffice. This is the compact semantic analogue of existing SACL/IHD, not a new proof of the existence of certificates.

SV-1 avoids the *specific* DLU and FCIC-SU extraction of E-wide circuit upper bounds: no output or cross-length values are supplied and i_L is not eventually accepting. This does not establish strict logical weakness or show SV-1 is true. A different reduction might reveal another barrier. In particular, every fixed eventually accepting prefix individually has a constant-program eventually sound recognizer once its finite threshold is known. Selecting such a prefix-dependent recognizer after seeing the diagonal target is invalid; the same sound verifier must cover every eventual family, including its own code. The missing step remains universal uniform sound admission with small certificates on the actual self-prefix.

## 7. Model, literature, and barrier ledger

* [Pippenger–Fischer, JACM 1979](https://doi.org/10.1145/322123.322138), and [Shalunov, CCC 2026, Theorems 7 and 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html): quasilinear ordinary circuit/multitape translations justify exponent-level accounting in the value-index setting. DLU only needs polynomial-overhead composition, preserving subexponential size. Time/space upper bounds from circuit evaluation do not establish DLU circuit easiness.
* [Arora–Barak, Computational Complexity, Chapter 19](https://theory.cs.princeton.edu/complexity/ab_amphardchap.pdf): standard Reed-Muller local correction tradition. The field-size, bit-to-symbol conversion, uniform-address density, and advice costs above are proved explicitly, not assumed from a black-box coding oracle.
* [Murray–Williams, STOC 2018 / SICOMP 2020](https://doi.org/10.1137/18M1195887): the NP easy-witness theorem uses a fixed common circuit exponent for all NP languages. P=NP does not supply that quantifier. It cannot authenticate the short v_N vector by itself.
* [Ren–Williams, ECCC TR26-118 rev. 1, July 12, 2026](https://eccc.weizmann.ac.il/report/2026/118/): near-maximal ordinary circuit lower bounds for E with promise-MA queries and one advice bit, using range avoidance and PCP machinery. The oracle/advice class is not ordinary E unconditionally; dropping either requires an additional transfer. DLU uses a direct explicit-table conditional construction instead, obtaining the needed almost-everywhere hardness under P=NP. [Chen–Li–Liang, ECCC TR24-182 rev. 2, June 12, 2026](https://eccc.weizmann.ac.il/report/2024/182/) similarly concerns exponential Arthur-Merlin with advice, not an ordinary E lower bound.
* All input/code/address lengths are charged. At fixed N the compact table uses O(log N) bits and sequential lookup poly(log N); physically generating it is a separate task. The DLU nonuniform circuit input length is m=Theta(log N), so 2^{o(m)} means N^{o(1)} on that scale. A resident index contributes to CM if that convention charges its occupied bits; no additional unconditional CM, circuit-move or information-transfer lower bound is inferred. A fixed program and binary length description can have short Levin descriptions while requiring expensive computation. Independent information entropy is not the source of the conditional circuit hardness.

No new unconditional separation, nonrelativizing or nonalgebrizing hinge is established. The coding and dense projection arguments are ordinary computational constructions, but their use does not prove that the needed SV-1 contraction bypasses the known barriers. No ETH/SETH or cryptographic hardness is assumed. These are analytic proofs; no finite empirical test is claimed.

**Handoff:** prioritize per-instance, source-bound semantic admission on eventually accepting families, rather than a shared cross-length decision circuit. Test whether any proposed compression silently attempts to predict the DLU function across all binary N. Look for exact certificates with bounded quantifier depth that do not require truth-table recovery or a common cross-length evaluator, and audit the same-verifier self-prefix quantifier. P versus NP remains OPEN.
