# Sequential advice cutoff and circuit-equivalent history lookup (SAC-1)

**December 10, 2026, resource-barriers track, iteration 1.** Status: unconditional model-specific equivalence and truncation; strengthened conditional IHD lower bound on lookup alone; no P versus NP separation. No claim of priority for the elementary tape-locality observation or the standard circuit simulations.

## 1. Reviewed frontier and motivation

Reviewed [current README](../../../README.md), [time-indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex) (blob 9adda406d3e199c095258ccfcbb69630498dfd5f), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), and the new [CRF-1](../01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md) and [DSA-1](../02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md) notes. DSA-1 discounts local improvements by alternating slowdown factors; CRF-1 isolates compact arithmetic cylinder sentences. Neither addresses the distinct question of whether a massive index can compensate for short lookup on the ordinary sequential machine used in IHD.

The published index-or-computation bound uses a=max(1,b,q). In ordinary one-dimensional tape time, arbitrary index storage cannot buy arbitrary fast queries: only a short prefix of the index is physically reachable. This removes b from the obstruction, and allows a direct circuit-complexity characterization of the lookup resource.

## 2. Model (important)

A fixed deterministic multitape decoder D receives a source z of N bits, a finite binary index A, and an address j of m bits on separate read-only one-dimensional tapes. Every head starts at its left endmarker; the number of tapes, alphabet and transition table are fixed. Work tapes start blank. Each move crosses at most one cell per step. The index tape has an ordinary right endmarker, not a free length register, random-access port, prepositioned head, parallel scan, or persistent cache between independent queries. A fixed number of index tapes makes only a constant-factor difference. Encode a history query (time, cell, field) in a fixed m=O_d(log N) bits for H=O(N^d), including invalid-address conventions. All quantities are worst-case over query addresses for a single source/index pair.

The separate query tape is deliberately generous: a concatenated source/index/address input might make the address inaccessible even sooner. Any header that carries auxiliary data must be charged; an independently supplied binary length register with unbounded information is not part of this model. Fixed polynomial-length metadata can instead be encoded as part of the certificate and read normally.

## 3. SAC-1A: exact advice cutoff

**Lemma.** If D(z,A,j) returns the required bit in at most Q transitions for every valid j, there is an index A' of length at most min(|A|,Q+1) with exactly the same behavior and clock on all those queries.

**Proof.** If |A| <= Q+1, leave it unchanged. Otherwise take the first Q+1 bits. Starting at the left marker, in Q transitions the head cannot reach the new right endmarker (at position Q+2). The observed index symbols at every possible visited position agree in the two executions. Induct on transitions: state, head locations and all work tape contents are identical, hence the output is identical. The truncation works simultaneously for every query because the reachable prefix bound is independent of j. QED.

For k fixed index tapes the total retained prefix length is O(k(Q+1)). No efficient construction of the original A is used; this is existential truncation. If A is resident on a read-only input tape, work space alone need not charge A, but a full resident-footprint convention charges it. There is no lower bound on B from this lemma; it gives a sufficient cap. If the index is actually materialized by a local-write builder, writing its B bits costs Omega(B) transitions, and retaining it for R steps costs CM >= BR under the occupied-bit convention. None of these statements assumes that a decoder touches every stored bit.

**Corollary (unconditional model obstruction).** An arbitrarily large explicit sequential index cannot make an arbitrary history query faster than the best O(Q)-bit index at clock Q. A RAM dictionary with O(log H) lookup and O(H polylog H) stored bits is not a counterexample: its indexed reads violate the tape assumption. A claimed time/space improvement that relies on importing that dictionary into the IHD tape model must account for the simulation or explicitly redo all hierarchy/admission reductions on a matched RAM model.

## 4. SAC-1B: circuit-equivalent lookup at the instance scale

Fix z and a horizon H, and view its exact history bits as a Boolean function g_z on m address bits; set invalid addresses to zero. Include a bounded address-validity check of poly(m) cost, or assume exactness on all padded addresses.

**Forward direction.** If a fixed D with arbitrary finite index A answers in time Q, the history function has an ordinary bounded-fan-in circuit of size

    CC(g_z) = O_D((Q + m + poly(m)) log(Q + m + poly(m))).

Proof: truncate A as in SAC-1A, and truncate the source to its reachable prefix as well (the same argument applies to its input tape). Hardwire both prefixes and their relevant endmarker conventions. Build a circuit for the first Q steps on this fixed-length tape layout using the Pippenger–Fischer time-to-circuit simulation [1]; an ordinary multitape wrapper may initialize the accessible prefixes in O(Q+m) steps. Only the address bits remain variable. The fixed source and index are constants, not free advice to a *uniform* solver. The resulting bound is on nonuniform circuit size for the single history function. A fixed circuit model with constants and bounded fan-in suffices.

**Reverse direction.** If g_z has a bounded-fan-in circuit of C gates, encode the topologically numbered gate list, inputs, and output label as an index of O((C+m+1) log(C+m+2)) bits. One common uniform sequential decoder evaluates this explicit circuit on the query. By Pippenger's multitape circuit-evaluation result as stated and explained by Shalunov [2, Theorem 7 and Appendix A], the evaluation takes O((C+m+1) log^2(C+m+2)) time with standard gate-list encoding, allowing additional polylogarithmic factors for format conversion and address checks. It need not scan z; the circuit describes the history for this particular z. Its correctness relative to the true source is separately checked by the source-bound admission verifier. No circuit-construction algorithm is promised.

Consequently for fixed polynomial H, when comparing polynomial exponents on N and allowing a fixed decoder, the best possible sequential lookup exponent of circuit-representable exact histories agrees with their circuit-size exponent up to vanishing/polylogarithmic overhead. More formally a circuit family with size N^(u+o(1)) yields a common circuit-evaluating decoder with Q=N^(u+o(1)); any fixed decoder with Q=N^(v+o(1)) yields circuit families with size N^(v+o(1)). The statement is about fixed source instances, not a uniform fast constructor. A decoder with its own nonuniform transition table or a different program per instance must charge its program description and evaluation. The forward simulation constant depends on the fixed decoder, so there is no simultaneous finite-N lower bound on all possible arbitrarily large machine descriptions.

This is stronger than an information-counting bound: even if the index has enormous redundant storage, a fast sequential decoder of a circuit-hard table would itself give a small circuit for that table. No entropy lower bound of H independent bits has been inferred from a deterministic computation on N bits.

## 5. SAC-1C: conditional q-only obstruction, one common missed cylinder

Assume P=NP. Let gamma be the effective uniform bounded-nondeterminism elimination exponent from the frontier's unary-clock argument. It need not equal a random-access SAT exponent c. Fix d >= 3 and rational q >= 0 with

    gamma^2 max(1,q) < d-1.                         (1)

Choose a fixed rational q' > q with gamma^2 max(1,q') < d-1. Use the frontier's deterministic clocked diagonal source D_d: parse a self-delimiting machine prefix p of length at most log N, simulate the encoded ordinary machine on the entire input for N^(d-1) steps, negate its halted decision, and accept on timeout. Use its genuine padded O(N^d) history. Universal simulation of a fixed candidate machine has at most polylogarithmic overhead in the simulated time; the strict margin absorbs it.

Let A_circ(x) be the sound admission predicate asserting that the exact accepting history of D_d(x) is encoded by some explicit Boolean circuit of at most floor(N^q') gates. (Allow a fixed address padding convention; the output bit at any valid address must equal the history bit.) The circuit is guessed, not acquired by an algorithm. The gate-list encoding size is N^(q'+o(1)); a local violation can be guessed and checked in N^(max(1,q')+o(1)) time using the common circuit decoder and charged access to x. This includes initial-source binding, legal state and head fields, every transition, and final acceptance. The fixed universal unary-clock predicate and collapse eliminate the two blocks at total deterministic time N^(gamma^2 max(1,q')+o(1)). Strict rational slack pays all clock and simulation overhead.

Choose p* to encode this fixed admission decider. On every sufficiently long x in its cylinder X_p*, D_d(x)=1-A_circ(x). Soundness A_circ=1 => D_d=1 forces D_d=1 and A_circ=0 throughout the cylinder. Thus:

    For every sufficiently large N and every x beginning with p*:
      D_d(x) accepts, and CC(g_x) > floor(N^q').

The circuit lower bound refers to the complete exact historical address function (including all required fields); invalid addresses can be assigned any fixed easy value. Since a circuit agreeing on valid addresses already suffices for the verifier, the admission test need not impose any condition on invalid addresses.

Now apply SAC-1B to **any fixed ordinary sequential decoder D**, regardless of its index length. If that decoder answered all valid history queries on such an x in O_D(N^q) steps, truncation and simulation would give a circuit of size O_D(N^q polylog N + polylog N) <= N^q' for all sufficiently large N. Contradiction. The same p* works for every fixed decoder, with a decoder-dependent sufficiently-large threshold. It does not require enumerating decoders or making a separate diagonal prefix for each one. The conclusion includes arbitrary per-instance nonuniform index contents, but not arbitrary free program text.

**Consequence.** Under collapse, the deterministic exact-history frontier has a *lookup-only* exclusion: for each strict q < (d-1)/gamma^2 with the input floor satisfied, one positive-density accepting cylinder defeats every fixed sequential decoder of worst-case lookup O(N^q), even if the index length is unrestricted. The cylinder may depend on d and q. Its density is 2^(-|p*|)>0. This is a conditional ordinary-circuit lower bound on history-address functions, not an unconditional lower bound on SAT or on the decision complexity of the cylinder itself.

A nondeterministic source version follows from the existing one-slowdown hierarchy argument: if every accepted input has an arbitrary-length sequential index with lookup N^q for *some* genuine accepting history, truncate the index and apply the two-block verifier (including the nondeterministic choices). Under NP=coNP this simulates acceptance in NTIME(N^(gamma max(1,q)+o(1))). On a hierarchy-hard source gamma max(1,q) >= d is necessary. That argument does not assert a positive-density diagonal cylinder with only one slowdown; taking the complement of nondeterministic admission costs another conversion.

## 6. Attempts at a forbidden-region squeeze and exact escape routes

Buss–Williams [3] characterizes the existing alternation-trading proof framework; the low-space threshold is lambda=2 cos(pi/7). Williams's time-space-product lower bound [4, Thm 3.9] concerns an actual ordinary random-access SAT decider, not a sequential oracle for an index supplied existentially. Even the sharp necessary condition c+s >= lambda and the local tape envelope T<=CM<=T max(1,S) do not exclude c arbitrarily large with polynomial space. The new q-only obstruction cannot substitute q for c: lookup of exact traces is not deciding SAT.

Hostile control 1: after computing any costly trace, a machine may accept unconditionally. Its acceptance has a constant semantic proof although its history can be circuit-hard (under the conditional construction), and the diagonal cylinder itself is trivially recognizable by its fixed prefix. Therefore the above q lower bound does not transfer to relational acceptance certificates without a mandatory exact-value recovery theorem, which the tautology example in the frontier already warns against.

Hostile control 2: no general lookup/space inverse law follows from the circuit equivalence. Pippenger's time-efficient circuit evaluation and Shalunov's square-root-space evaluator are separate algorithms; [2] does not give their simultaneous time and space bounds. In particular a circuit with C gates has a known O(sqrt(C log C)) space evaluator, but substituting that space into the fast evaluator's running time without proof would be an invalid same-realization transfer. In the visited-work-footprint convention a Q-step decoder has S<=O(Q) and CM<=O(Q^2). A forced lower bound on Q alone gives no independent S lower bound beyond the model's configuration counting bound; an actual resident charged index adds its occupancy, which must not be conflated with work space.

Hostile control 3: for random-access advice, a direct truth table of 2^m bits answers g in O(poly(m)) time. That is a valid storage/time tradeoff and disproves any extension of SAC-1A to free RAM addressing. Its construction and footprint must be charged if used in an actual solver. It cannot prove USTI because its storage scales with the history domain.

## 7. Revised next experiment

For exact-history indexing on ordinary tapes, replace the two-dimensional (b,q) search by the circuit-size exponent or the lookup exponent, and treat the fixed-source bit function as the target. A sufficiency theorem could ask for arbitrary-subpower **history-address circuits** on the relevant diagonal family, but the output-preserving IHD characterization already shows the strength of this demand. Thus the next useful transfer is narrower: identify a relational acceptance proof representation whose query circuit is much smaller than the history-address circuit, with sound source binding and without needing any full hard intermediate output. Do not count its symbolic cancellation as established coverage of the self-indexed cylinder. If proposing a different access model, specify a uniform simulation of its decoder into the collapse/hierarchy model with all time, code, input and address costs charged.

**Status:** SAC-1A and SAC-1B are unconditional in their stated tape/circuit models. SAC-1C is conditional on P=NP and the strict clock gap. No lower bound for all SAT decision algorithms, no independent CM/space squeeze, no nonrelativizing or nonalgebrizing separation, and no proof of SACL have been obtained. No ETH/SETH assumptions.

## References

1. N. Pippenger and M. J. Fischer, *Relations Among Complexity Measures*, JACM 26 (1979), 361–381, [DOI](https://doi.org/10.1145/322123.322138). Time-to-circuit simulation.
2. Y. Shalunov, *Improved Bounds on the Space Complexity of Circuit Evaluation*, CCC 2026, [full HTML](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html), Theorems 7 and 9, Appendix A, and space theorem. Distinct time- and space-efficient evaluations.
3. S. Buss and R. Williams, *Limits on Alternation-Trading Proofs for Time-Space Lower Bounds*, Computational Complexity 24 (2015), 533–600, [author page](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/).
4. R. Williams, *Alternation-Trading Proofs, Linear Programming, and Lower Bounds*, STACS 2010, [DOI](https://doi.org/10.4230/LIPIcs.STACS.2010.2494), Theorem 3.9.
5. PNP Research Program, [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), December 10, 2026. Source-bound exact admission, diagonal cylinder, and previous hard-table transfer.
