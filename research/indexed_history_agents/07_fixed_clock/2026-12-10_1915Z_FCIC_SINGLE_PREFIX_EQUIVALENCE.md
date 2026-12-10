# FCIC-SU: a single universal prefix characterizes fixed-clock value contraction

December 10, 2026, 11:15 Pacific (19:15 UTC). **Status: proved scoped equivalence and conditional obstruction; P versus NP remains open.** Independent review requested. No claim of priority. The result narrows the quantifier burden, but exposes an obstacle to treating exact value compression as an easy route.

## 1. Source intake and precise convention

Read the current [root README](https://github.com/j15marti/pvsnp/blob/main/README.md) (blob 6a2190638200afc0974b97ae194804ec5384ef6a), [IHD manuscript](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, identical to the pnp copy), [charged indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), and [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f). The IHD manuscript already characterizes the variable-d output-preserving IDC-1 in terms of infinitely-often E circuit easiness. The advance below is a fixed d=3, single fixed accepting prefix, and equivalence even with the output-only condition or robust low-degree approximations. The semantic-acceptance frontier supplies the important alternative to reconstructing irrelevant fields.

Cross-checked actual source material from [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER guarded pivot](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [RCA range/checkpoint work](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI charges witness acquisition on the original source; the wrapper's pivot contraction has a documented all-input coverage failure; RCA charges actual local configuration bounds and fixed alternation depth. No independent AXIOM-LOCAL source was recovered by keyword search, only the IHD discussion. The two current agent-report directories returned no keyword hits at intake; this is not proof they are empty.

Use the output-preserving D_3 in IHD: on x_{i,N}=1^i0^{N-i}, it simulates the i-th ordinary machine for N^2 simulated steps, flips its halting decision, and accepts on timeout. It rejects malformed inputs; permitted i <= floor(log_2 N). The outer machine runs O(N^3) and preserves its simulated output in an addressed tape field at a known padded horizon H=O(N^3). This explicit implementation is essential for the extraction below; for a different simulator an output-address translation would need proof.

A compact-source decoder receives (binary N, i, I, address), not an explicit N-bit tape placed before its index on a sequential input. It may compute an initial source cell from (N,i). The original ordinary input is scanned once by the admission decider. All index bits, metadata, advice and decoder access time count. Use one fixed universal ordinary circuit-evaluation decoder; other fixed ordinary decoders may be compiled to circuits with polynomial overhead. Define FCIC-C to mean that for every fixed i on which D_3 eventually always accepts, there exists a sequence of increasing N and valid indices with B,Q=N^{o(1)} along that sequence. This is an existence property, not efficient discovery. It is the compact-source interpretation of FCIC-1; the explicit-source manuscript's input-floor bound is not automatically subpolynomial.

## 2. Main theorem: a single prefix suffices, and is already as strong as E-wide easiness

Let C_E denote

    for every f in E=DTIME(2^{O(m)}), every delta>0,
    infinitely many m satisfy CC(f_m) <= 2^{delta m}.

Here CC is ordinary bounded-fan-in Boolean gate count. Equivalently for each f there exists an increasing sequence of lengths on which log_2(max(2,CC(f_m)))/m tends to zero. The sequence need not be shared by distinct f.

**Theorem FCIC-SU.** There is one fixed index i_U, independent of a hypothetical SAT solver or exponent, such that D_3(x_{i_U,N}) eventually always accepts. The following are equivalent:

(A) C_E.
(B) FCIC-C for all eventually accepting fixed prefixes of this D_3.
(C) FCIC-C restricted to the single prefix i_U.
(D) A compact-source exact index of only the designated final output tape on prefix i_U, with B,Q=N^{o(1)} along infinitely many N.

This is an unconditional equivalence of hypotheses, not a proof that they hold. In particular, it removes both the variable d and the universal prefix quantifier as necessary *formulations* of the full-value compression target, while showing why those simplifications do not remove its circuit-complexity content.

### Proof: a padded E-complete function at every sufficient padded length

Fix an ordinary universal bounded computation language U in E. An m-bit input encodes a self-delimiting machine code, a unary-delimited string length n, an n-bit string x, and zero padding. On valid inputs U simulates that machine on x for at most 2^m simulated steps and accepts iff the machine accepts by then. Malformed strings reject. An ordinary fixed interpreter takes 2^{O(m)} time, even using a conservative polynomial-overhead simulation. Thus U belongs to E with a fixed absolute time exponent r_0.

For any fixed f in E, choose a fixed machine M_f with running time <= 2^{rn} for sufficiently large n (enlarge r or include a constant). Choose a fixed integer K>max(r,2) with ample slack for fixed machine coding. For *every* sufficiently large m, put n=floor(m/K) and form the m-bit encoding of (M_f,x,0-padding). It fits because the length is 2n+O(1) plus padding, and the simulation budget exceeds 2^{rn}. This is a projection with constant bits and input wires (O(m) gates even under a more restrictive output convention). Hence

    CC(f_floor(m/K)) <= CC(U_m)+O(m).

If U has subexponential-size circuits at infinitely many lengths along a sequence with normalized log-size tending to zero, then the same holds for each f, with n asymptotic to m/K. Conversely C_E immediately gives the required subsequence for U. This handles arbitrary good m rather than assuming they hit an arithmetic progression.

### Proof: put U into a single fixed D_3 prefix

Choose a fixed integer K_0>r_0+3. Define one ordinary machine P_U: on length-N input, compute m=floor(log_2 N/K_0), enumerate all m-bit strings in lexicographic order, evaluate U on each, write the corresponding bit on the designated output tape, then reject. Its running time is

    O(N polylog N) + 2^{(r_0+1)m} poly(m) = N^{1+o(1)},

or at most N^{2-eta} for a fixed eta>0 including fixed common-tape conversion. For sufficiently large N the machine halts before N^2 simulated steps. Let i_U be its fixed index. The output-preserving D_3 accepts x_{i_U,N} and retains precisely the truth table U_m in its final output field (unused cells are irrelevant).

A valid full-history index gives a valid output index, so (B) => (C) => (D). Under (D), fix a good N and hardwire (N,i_U,I) into its ordinary decoder. Given an m-bit input y, convert y into the appropriate output cell address and query the decoder. An ordinary time-to-circuit simulation costs polynomial in B+Q+log N (indeed quasilinear with standard Pippenger-Fischer simulation and proper input layout). This gives

    CC(U_m) <= (B+Q+log N)^{O(1)} = N^{o(1)} = 2^{o(m)}.

The constants in this simulation are fixed, not selected per N. Since m=floor(log_2 N/K_0) grows unboundedly, the infinitely many good N yield infinitely many distinct m. By the padded universality argument, (D) implies (A).

### Proof: reconstruct all fixed-prefix histories from C_E

For a fixed i, choose a fixed integer J large enough that addresses of the padded D_3 history at N=2^{floor(s/J)} fit in s bits, for every sufficiently large s; append unused zero padding. Define one language H_i on s-bit strings by parsing that address, generating the compact prefix source of this length, simulating D_3 to the requested time, and returning the requested bit. Invalid encodings return zero. Even physically materializing the source takes 2^{O(s)} time, so H_i belongs to E.

By (A), choose increasing good s with circuit size 2^{o(s)}. For each such s take N=2^{floor(s/J)}, retain an increasing subsequence of distinct N, and encode the circuit, s and padding format in I. A common fixed decoder inserts the appropriate address into the padded input and evaluates the circuit on an ordinary multitape machine in time polynomial in its encoded size plus log N. Both B,Q=N^{o(1)}. The index contains all metadata; finite i and J may be encoded at constant cost. At good N on an eventually accepting family this is a valid accepting-history index. No efficient circuit acquisition is claimed. Thus (A) implies (B), completing the proof.

## 3. Robust low-degree analogue

**Corollary FCIC-SU-R.** Under the low-degree grid extension specified below, the robust compact-source hypothesis RIDC-C on all eventually accepting prefixes, or just on i_U, is also equivalent to C_E. This compares two existence hypotheses, not the relative effort of proving them.

Let h_N be the history bit function on m_N=O(log N) address bits. Use blocks of ell=ceil(log_2(m_N+1)) bits, r=2^ell, k=ceil(m_N/ell), pad invalid grid addresses by zero, and interpolate the unique polynomial P_N on [r]^k over a prime field p with 8(D+1)<=p<=16(D+1), D=k(r-1). Grid values are distinct in this field. Field addresses have k log_2 p=O(log N) bits; choose a deterministic p by trial division within the stated interval. The robust hypothesis gives a compact index returning field symbols that agrees with P_N on at least 31/32 of the uniformly distributed field points, with B,Q=N^{o(1)} on an increasing sequence.

C_E implies even *exact* field evaluations: for fixed i, choose J sufficiently large to encode a field point plus one requested output-symbol bit in s input bits at N=2^{floor(s/J)}. A uniform E computation evaluates P_N by direct multivariate Lagrange interpolation over all r^k=N^{O(1)} grid positions. Each history bit can be obtained by direct simulation of D_3, and all field arithmetic costs poly(log N); hence the combined time is N^{O(1)}=2^{O(s)}. C_E gives subexponential circuits for this bit language on good s. The common decoder queries all O(log p) bits of one field value using the same circuit. Their metadata and sequential evaluation costs remain N^{o(1)}. This proves robust existence for each fixed prefix, and does not presume that evaluating the extension from a small exact history circuit is cheap.

For the reverse direction, fix a good robust index and a target point a. A random direction v in F_p^k gives a line a+tv. For t nonzero each point is uniformly distributed, so the expected number of errors among the p-1 samples is <=(p-1)/32. By Markov, with probability >=7/8 at most (p-1)/4 samples are wrong. A degree <=D polynomial on p-1 distinct parameters is uniquely Reed-Solomon decodable at that error level since 2e+D<p-1. Decode by polynomial-time field linear algebra and return its value at t=0, or a fixed fallback on failure. Invalid claimed field symbols may be treated as errors. Repeat using R=O(k log p) independent directions. A majority/most-frequent symbol is correct for each target with failure exp(-Omega(R)). A union bound over p^k targets yields a single list of directions that works for all targets, for this fixed N and approximate index. Store it in the exact index, costing O((k log p)^2)=poly(log N) bits. Lookup time is (B+Q+1) poly(log N). A deterministic exact decoder now agrees on every original grid address. Final source binding checks the exact decoded history; the verifier never assumes the claimed approximation guarantee or trusts a probabilistic acceptance. Thus robust existence on i_U implies (C), hence C_E. No field oracle, randomness or external advice is free. This is local correction in the standard Reed-Muller tradition, not a new code theorem.

## 4. Compact-source admission: corrected fixed-clock quantifiers

Assume P=NP, and let c>=1 be a finite SAT exponent for the fixed ordinary multitape model. For every fixed positive rational b,q, define beta=max(b,q)>0. On valid x_{i,N}, scan and parse the entire explicit source once in N polylog N time, producing (N,i). Reject invalid inputs. Then perform both nondeterminism-elimination stages on the compact descriptor, not on the explicit source. Guess I with at most ceil(N^b) bits. A local violation test with hard decoder timeout ceil(N^q) costs N^{beta+o(1)} including copying, binary horizon arithmetic, address guessing, and checks of control and head fields (polylogarithmically many queries). The genuine initial source bit at position j is computed by comparison to i and N. Exact transition checking and padded accepting endpoint force the unique deterministic history by induction; all malformed fields and decoder timeouts reject.

To justify quasilinear reductions when the compact source has logarithmic length, explicitly unary-pad each bounded-computation predicate to its rounded clock. This is a fixed nondeterministic quasilinear-time language on the padded input; Schnorr's NQL reduction applies. The first SAT stage decides whether any violation exists; the second decides existence of an index passing all tests. Both padding creation and SAT instance encoding are charged. The resulting ordinary deterministic admission decider V has running time

    N^{max(1,c^2 beta)+o(1)}.

Choose fixed rational b=q=beta with 0<beta<2/c^2 **after c is fixed**. Then max(1,c^2 beta)<2. No machine claiming runtime N^{o(1)} is required. The simulator's fixed index i_V is eventually permitted. On x_{i_V,N}, D_3 flips V; soundness of V forces D_3=1 and V=0 at all sufficiently large N. FCIC-C supplies valid indices at infinitely many lengths on this same prefix; for fixed positive beta their sizes and times eventually fit the fixed clocks, contradicting V=0. This repairs the possible inference from nonuniform subpolynomial witnesses to an unproved uniform subpolynomial admission schedule. The contradiction holds even if each prefix has its own sequence of good lengths, provided the decoder is fixed; using a universal ordinary decoder and polynomial simulation of fixed alternative decoders preserves subpolynomial resources.

If no model-matched quasilinear SAT reduction is available, use the fixed NP unary-clock bounded-computation language under P=NP with polynomial decider exponent gamma; replace c by gamma. The existence of a positive beta still follows. Source parse and local address arithmetic are not free. Peak space is bounded by the actual time and all circuit description bits are charged. This is not a separate lower bound on cumulative memory, circuit moves, or communication, which are not needed by the argument.

## 5. A stronger obstruction: this one prefix can have hard values and trivial semantic acceptance

The manuscript's counting argument gives under P=NP a fixed f in E with CC(f_n)=Omega(2^n/n) at every sufficiently large n. For completeness, with truth-table length L=2^n, fewer than 2^L tables have circuits of size L/(C n) for sufficiently large absolute C. The existence of a missing table with prescribed prefix belongs to Sigma_2^P on the explicit L scale (guess table, universally quantify a bounded circuit, test disagreement by scanning all L inputs). PH collapse gives a fixed polynomial-time decision algorithm; L greedy prefix calls generate the canonical missing table in polynomial time in L. Thus its bit language belongs to E. No uniform exponent independent of the collapse solver is assumed.

By the padded projection in section 2, this yields CC(U_m)>=2^{m/K}/poly(m) for every sufficiently large m, for a fixed K depending on f. Consequently the output-only indices of the *single* i_U have a positive power lower bound on max(B,Q) at every sufficiently large N (allow a constant simulation exponent). This failure holds not only under P=NP, but under any hypothesis of one E language with almost-everywhere 2^{Omega(n)} circuit lower bounds. The latter is a strong open circuit-hardness hypothesis, not established fact. These are different ways of falsifying the compression premise, not proofs of P vs NP.

In contrast, the same i_U has a uniformly sound **semantic** accepting recognizer: on compact source (N,i), accept exactly when i=i_U and N>=N_0, where N_0 is a fixed threshold from the proved runtime and rejection behavior of P_U; reject all other inputs. A deterministic poly(log N) compact-source check, plus the ordinary source scan, suffices. The proof of soundness is external and elementary: P_U always rejects after enumerating its table, and is within the clock beyond N_0. It does not require recomputing a single hard output bit. No completeness outside this prefix is claimed.

This provides a concrete separation of obligations: **an output-hard prefix is not necessarily acceptance-hard**. Even if all exact value-index conjectures fail, a source-bound relational acceptance certificate may succeed selectively. The witness need not reconstruct an irrelevant output field. Our earlier SACL direction is therefore not refuted by FCIC-SU. Conversely, selecting this easy semantic prefix does not contradict diagonalization, because the admission decider for this single prefix will diagonalize to a different prefix. Extending the recognizer by accepting the self-diagonal prefix based on its own soundness would change its code and reopen the soundness proof.

## 6. Barrier and next target

The fixed-clock, single-prefix result is a quantifier sharpening of the earlier IDC-1/E characterization, not an unconditional circuit upper bound. It gives a direct test of any proposed universal exact/robust index contraction: it must compress the ordinary universal bounded computation function U on infinitely many lengths. A short program, a small final acceptance bit, checkpoint space savings, or local correction alone cannot imply this. The exact-history route in its broad form may be stronger than required; the semantic-acceptance target is preferable for the next iteration.

Next target: a uniform semantic admission relation for the particular family of *canonical indexed-admission deciders* (not arbitrary output-preserving machines) that is sound on every accepted compact source and covers its own eventual diagonal prefix infinitely often. Seek a certificate of rejection of the simulated decider from a source-derived invariant that does not invoke the admission relation's own soundness. Quantify over the chosen fixed positive clock after c, and require exact deterministic or two-block verification with charged exponent below the diagonal clock. RCA and bounded reflection are relevant but neither currently supplies this noncircular soundness/coverage lemma.

All proofs above concern ordinary computation. The compact-source circuit equivalence is not itself a demonstration of nonrelativization or nonalgebrization. Oracle gates or arbitrary oracle replies would require separate charged simulation; no barrier bypass is claimed. No ETH/SETH, cryptographic assumption, or hard-circuit conjecture is used as an unconditional fact. The E easiness condition remains open. **P versus NP remains open.**

## References

1. C. P. Schnorr, [Satisfiability Is Quasilinear Complete in NQL](https://doi.org/10.1145/322047.322060), JACM 25 (1978), 136–145. Fixed padded NQL reduction.
2. N. Pippenger and M. J. Fischer, [Relations Among Complexity Measures](https://doi.org/10.1145/322123.322138), JACM 26 (1979), 361–381. Ordinary time-to-circuit simulation.
3. Y. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://arxiv.org/abs/2504.20950), revised work; CCC 2026. The preliminary model comparison gives Pippenger's quasilinear ordinary circuit evaluation and Pippenger-Fischer's time-to-circuit simulation. Only polynomial simulation is required here.
4. S. Arora and B. Barak, [Computational Complexity: A Modern Approach, hardness amplification chapter](https://theory.cs.princeton.edu/complexity/ab_amphardchap.pdf). Reed-Muller local correction; the specific constants and simultaneous direction list were proved above.
5. H. Ren and R. Williams, [Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries](https://arxiv.org/abs/2607.09963), July 2026. Their E^{prMA}/1 result is not an unconditional ordinary E almost-everywhere lower bound and cannot be imported as one.
6. L. Chen, S. Hirahara and H. Ren, [Symmetric Exponential Time Requires Near-Maximum Circuit Size](https://eccc.weizmann.ac.il/report/2023/144/), STOC 2024. Range-avoidance lower bounds in stronger classes; no unqualified transfer to E.

Proof-status ledger: FCIC-SU and FCIC-SU-R are proved implications with explicit fixed-machine/compact-source conventions; source parsing and the fixed rational admission clocks are proved model-matched; existence of the compact histories, semantic coverage of the self-diagonal verifier, and separation remain open. This is an analytical proof note, not a computational experiment or formally checked proof. No root README or other track modified.
