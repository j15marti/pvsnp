<!-- Archived from root README.md on 2026-12-10. Original blob: c0b0f4ab01e8950cdcbb67f8f5d947eaf840ad94. Relative document links have been rebased to the repository root. Source manuscripts remain at their original paths. -->

[Return to active proof frontier](../README.md)

# P versus NP: Exact Interfaces and Charged Computation

## December 10, 2026 Pacific: Indexed History Diagonalization (IHD)

[Formal research manuscript (LaTeX)](../latex/indexed_history_diagonalization_2026-12-10.tex) | [Canonical source in pnp](https://github.com/j15marti/pnp/blob/d8767b01f52bdaa406ff45a2102207f5d71c5fb2/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex).

Combines the time-space frontier and history-compression program with charged time-indexed computation and fixed-prefix diagonalization. Assuming a model-matched deterministic SAT time exponent `c`, exact accepting-history index admission with description exponent `b` and lookup exponent `q` takes time `N^(c^2 max(1,b,q)+o(1))`. A clocked diagonal machine of time `O(N^d)` forces a fixed-prefix family of accepting inputs with no such index at all sufficiently large lengths whenever `c^2 max(1,b,q) < d-1`. The manuscript also proves sparse event-history and structured algebraic upper bounds, the tight parity certificate-query inequality `(B+1)V >= L` in its specified model, and an explicit-input obstruction to the universal enhanced checkpoint rule. It records a local Buss-Williams proof-framework endpoint bound, the conditional weighted spectral model, and a circuit-complexity characterization of the strengthened output-preserving compression conjecture. It distinguishes index size, lookup time, authentication and construction costs; the final index may be guessed and authenticated directly, without materializing intermediate contraction stages.

**Status: proved scoped results and conditional separation theorem; P versus NP remains open.** The Indexed Diagonal Contraction Lemma (IDC-1), requiring jointly charged description and lookup exponents `g(d)=o(d)` on the relevant eventually accepting diagonal families infinitely often, is unproved. No general nonrelativizing closure or unrestricted SAT lower bound is established. The 10-page PDF was compiled for the companion `pnp` publication; this repository contains the identical self-contained LaTeX source with embedded references. Independent mathematical review remains pending. Build from the repository root: `latexmk -pdf -interaction=nonstopmode -halt-on-error latex/indexed_history_diagonalization_2026-12-10.tex`. Existing manuscripts and README entries are preserved.

## December 10, 2026 Pacific: Time-indexed computation and uniform exponent scalability

[Research manuscript (LaTeX)](../latex/time_indexing_scalability_2026-12-10.tex) | [BibTeX](../latex/time_indexing_scalability_2026-12-10.bib).

Formalizes fully charged historical-state indexing, sparse event-log construction, exact checkpoint/replay coverage, and a tight-order systematic prefix-parity information-transfer bound. Proves a uniform charged-index impossibility via deterministic time hierarchy, and derives a conditional verified-index barrier under P=NP: gamma² max(1,b,q) ≥ d for a suitable hierarchy-hard computation of time N^d, with gamma a model-matched nondeterminism-elimination exponent. The uniform subpower time-indexing hypothesis (USTI) would contradict that barrier. Includes the explicit-input parity obstruction to universal spectral speedup, cumulative-memory and cut accounting, the corrected Williams product bound, and an exhaustive-SAT prefix counterexample to using the search horizon alone as an index lower bound.

**Status: unconditional scoped tradeoffs and a conditional separation criterion; P versus NP remains open.** USTI and a SAT-specific mandatory-recovery transfer are not proved. Source and bibliography checked for matching reference keys, labels, and LaTeX environments; PDF compilation and independent mathematical review pending. Build from the repository root: `latexmk -pdf -interaction=nonstopmode -halt-on-error latex/time_indexing_scalability_2026-12-10.tex`. Existing manuscripts are preserved.

## December 9, 2026: Levin-bounded canonical matching, algebraic witnesses, and streaming magnification

[Standalone LaTeX manuscript](../latex/levin_matching_reflection.tex). Develops the odd-cardinality matching model and the conditional Levin synthesis bound; proves an exact gate-count and one-pass input-preserving transfer from search-MCSP to unique optimal matching, a grammar-shared Barrington representation for explicit circuit DAGs, and a universal succinct-history admission barrier under PH collapse. The weaker one-output nonhit certificate contract requires coverage only for one missing output, not a canonical hard function or a simultaneous witness circuit. The independent streaming target uses McKay, Murray and Williams (STOC 2019) at threshold n²; space alone cannot yield the needed lower bound. Includes bounded reflection, fully charged acquisition and the finite deadline caveat. **Status: conditional separation routes; P versus NP remains open.** The seven-page PDF was compiled locally with resolved references; independent mathematical review is pending. Build: `latexmk -pdf -interaction=nonstopmode -halt-on-error latex/levin_matching_reflection.tex`. Earlier manuscripts are preserved.

## December 9, 2026: Strengthened proof chains and the low-threshold MCSP target

[Compiled PDF](../documents/proof_frontier_2026-12-09/proof_frontier_2026-12-09.pdf) | [Main LaTeX](../latex/proof_frontier_2026-12-09.tex) | [Proof sections and vector diagrams](../latex/proof_frontier_2026-12-09/) | [BibTeX](../latex/proof_frontier_2026-12-09.bib) | [Complete source package](../documents/proof_frontier_2026-12-09/proof_frontier_2026-12-09_source.zip) | [Source audit](../documents/proof_frontier_2026-12-09/source_audit.md).

Strengthens three proof chains after reviewing the recent FWLD, coverage, rank, and Williams-method notes and the primary streaming-compression literature. Direct admission removes the earlier fractional index-description saving requirement: a short complete description and an acquisition exponent with unbounded b/r(b) suffice. A new canonical H-star retains Omega(2^n/n) circuit hardness while adding average-case hardness; under P=NP, every fixed compact PH certificate scheme eventually covers at most 2r(n)=2^{n/2+O((log n)^2)} inputs. An explicit P partial certifier covers r(n), so certificate-NO remains legitimate on this task. The streaming route gives a concrete sufficient target: exclude O(N^1.01) time for MCSP with threshold n^2, N=2^n, in the specified length-informed one-work-tape model. Includes proofs of compact slow updates, a one-way communication upper bound, the space-only hitting-set obstruction, and a sufficient time-sensitive hitting property. The threshold mismatch with the existing nearly quadratic lower bound is explicit.

**Status: improved intermediate theorems and three precise conditional separation contracts; P versus NP remains open.** No crossing of the remaining coverage, acquisition, or low-threshold time boundary is established. Earlier manuscripts are preserved. The new source and diagrams are compiled and checked; see the [document guide](../documents/proof_frontier_2026-12-09/README.md) for scope, validation, and reproducible build instructions.

## December 9, 2026: Williams methods and sharpened resource transfers

[Compiled PDF](../documents/williams_resource_transfer_2026-12-09/williams_resource_transfer_2026-12-09.pdf) | [LaTeX](../latex/williams_resource_transfer_2026-12-09.tex) | [BibTeX](../latex/williams_resource_transfer_2026-12-09.bib) | [Build and scope](../documents/williams_resource_transfer_2026-12-09/README.md).

Checks the precise Williams algorithms-to-lower-bounds theorem and strengthens the conditional target using a canonical hard truth table: under P=NP, one E language requires Omega(2^n/n) ordinary Boolean gates at every sufficiently large length. Proves a nearly linear circuit-to-time transfer, the compiler exclusion condition max(beta, p alpha) < 1, an Omega(2^n/n^2) compact-PH coverage deficit that survives finite coalitions, and a fallback circuit lower bound. The same hard table has a constant conditional program description, exposing why circuit hardness does not force comparable incoming information. Includes three vector figures, a quantitative theorem chain, and the NP easy-witness quantifier audit.

**Status: proved intermediate results and conditional obstructions; P versus NP remains open.** No result forces a polynomial-time SAT solver into the excluded region. The missing original-scale compiler or mandatory-recovery transfer remains explicit. Source, bibliography, and compiled PDF are preserved together; mathematical review is AI-assisted, not formal certification.

## December 9, 2026: Resource-clock adversarial reference model

[Model specification](../latex/resource_clock_adversarial_model.tex), version 1.2, defines CLOCK_R, ordinary versus oracle implementations, operational versus intrinsic defeat, reason-code interrogation, the coupled resource ledger, and the three scoped transfer mechanisms. The Williams companion note above improves its conservative quadratic circuit simulation for ordinary one-dimensional tape machines. This is a reusable model, not a claimed proof of separation.

## December 9, 2026: Audited proof directions and indexed Levin refinement

[Compiled PDF](../documents/proof_directions_2026-12-09/proof_directions_2026-12-09.pdf) | [Main LaTeX](../latex/proof_directions_2026-12-09.tex) | [Proof sections and vector diagrams](../latex/proof_directions_2026-12-09/) | [BibTeX](../latex/proof_directions_2026-12-09.bib) | [Source audit](../documents/proof_directions_2026-12-09/source_audit.md).

Audits selected research from December 4–9, Pacific Time. The main refinement separates index-description bits from SAT-oracle simulation time: the sufficient Levin crossing is b > g(b) + kappa + q r(b). A fixed fractional index saving can suffice with a sublinear per-candidate time exponent, without materializing the full candidate list. Includes arbitrary-subspace residual rank, general feature rank census, outer-span precision, the confirmed conditional chain law and its remaining clock obligation, a proved streaming-compression transfer, finite-state CLOCK, uniform cutoff equivalences, finite ZFC reflection, five vector figures, and the preserved twenty-entry forbidden-region ledger.

**Status: conditional proof directions; P versus NP remains open.** Semantic coverage, a sufficient simultaneous streaming lower bound, or another matched structural transfer is still required. Existing manuscripts are preserved. The new PDF is compiled, references resolved, and rendered pages inspected; mathematical review remains AI-assisted and is not formal certification. Build instructions and scope are in the [document guide](../documents/proof_directions_2026-12-09/README.md).

## December 9, 2026: Delta–LexSAT and bidirectional Levin squeeze

[Formal LaTeX manuscript](../documents/delta_lexsat_bidirectional_squeeze_2026-12-09/manuscript.tex). Integrates the original B-FWLD/ETAD manuscript with canonical Delta–LexSAT synthesis, symmetric circuit referees, rank completion, the sparse event-log transfer from nonadmission to ordinary Levin hardness, and the independent NP-oracle list squeeze. Includes TikZ logical diagrams, PGFPlots crossing graphs, and the full twenty-region applicability ledger. **Status: conditional separation only; P versus NP remains open.** The sublinear oracle-acquisition or compact semantic-referee premise remains unproved. Source verified; compilation and independent review pending.

## December 8, 2026 Pacific: Conditional chain rules and the multi-resource Lipschitz Squeeze
[New standalone LaTeX manuscript](../latex/chain_rule_lipschitz_squeeze.tex). Preserves the Kabanets–Kolokolova explicit-clock gap-to-chain-rule bridge under P=NP (including Theorem 8.11 conditional exponential circuit hardness and collective range avoidance), Big Theta inverse CLOCK, inductive annihilator and discrepancy-cover circuits, sparse rank deficit, oracle-Levin and list alternatives, the historical 17-variable inventory and five-channel residual-exponential reduction, Lipschitz Squeeze/Contraction, and a twenty-region ledger including solver/auditor contracts. Distinguishes time-bounded K from Levin Kt and charges relaxed clocks and all acquisition. **P versus NP remains OPEN:** subcritical acquisition, retained contraction, and same-function compiler transfer remain unproved. Source-only; compilation and independent review pending. Earlier manuscripts preserved.

## December 8, 2026 Pacific: Semantic coverage and amplified sparse-census FWLD (revised edition)
[Revised standalone LaTeX manuscript](../latex/semantic_coverage_fwld.tex) preserves the prior forbidden-region framework and adds the robust sparse-classifier diagonalization theorem, amplified B-FWLD census deficit, semantic-coverage equivalence criterion, compact uniform history-indexing criterion, sparse event-log upper bound, specialized Easy Witness hypothesis, rank counterexample, weighted affine-prefix construction, and final definitional-contradiction ledger. Compiled and visually checked as a 25-page PDF; GitHub source verified byte-for-byte against compiled source. **P versus NP remains OPEN:** the proof requires independently justified semantic coverage (even sufficiently accurate approximate coverage), or another model-matched resource-transfer theorem. Prior versions are preserved. Build: `latexmk -pdf -interaction=nonstopmode -halt-on-error latex/semantic_coverage_fwld.tex`.

## December 8, 2026 Pacific: Consolidated formal LaTeX research manuscript
[Finite-Window Levin Diagonalization and Multi-Resource Forbidden Regions](../latex/finite_window_levin_forbidden_regions.tex) is the standalone, compiled edition of the unified research framework. It contains numbered theorems and proofs, nine embedded TikZ/PGFPlots diagrams and graphs, seven tables, the expanded fifteen-region ledger, FWLD/B-FWLD/ETAD, sparse-cover authentication, PH selection, algebraic inductive invariants, checkpoint contraction, CM and information-transfer bounds, Kannan circuit hardness, independent Levin oracle and immunity criteria, and both divergent-series amplification mechanisms. Compiled and visually checked as a 19-page PDF; the repository LaTeX source was verified byte-for-byte against the compiled source. **P versus NP remains OPEN:** compact semantic authentication, retained resource contraction, and model-matched mandatory forbidden-region entry remain unproved. The previous manuscripts and detailed conversation audit are preserved. Build from the repository root with `latexmk -pdf -interaction=nonstopmode -halt-on-error latex/finite_window_levin_forbidden_regions.tex` (requires TikZ, PGFPlots, and the standard AMS LaTeX packages).

## December 8, 2026 Pacific: Unified forbidden-region squeezes
[LaTeX research manuscript](../documents/unified_forbidden_regions_2026-12-09/manuscript.tex). Consolidates FWLD/B-FWLD, sparse covers, PH selection, algebraic inductive invariants, checkpoint contraction, four-channel accounting, divergent-series amplification, cumulative memory, information transfer, Kannan and independent Levin oracle/immunity criteria. Includes three embedded TikZ diagrams, a fifteen-region ledger and explicit open hypotheses. Conditional framework only: semantic coverage, retained contraction and mandatory region entry are unproved. P versus NP remains OPEN. Source compilation and independent mathematical review pending.

## December 9, 2026 UTC: Bidirectional finite-window Levin diagonalization (B-FWLD / ETAD)
[LaTeX manuscript](../documents/bidirectional_finite_window_levin_2026-12-09/manuscript.tex). Integrates linear-size Levin annihilators, finite-clock time-information dichotomy, event-triggered audit, uniform threshold and oracle-Levin separation criteria, charged DOUBLE-WRAPPER and conditional self-history hardness. The YES branch of restricted avoidance contradicts self-inclusion; the NO branch gives a scoped representation lower bound, not an automatic contradiction. Includes quadratic sequential-input UNSAT cumulative-memory derivation and model-matched cross-resource ledger. Mandatory disjunctive forbidden-region entry remains open; no unrestricted separation or barrier bypass. Source-only LaTeX; independent review and compilation pending. P versus NP OPEN.

## December 6, 2026 Pacific: Multiport Boolean Letter-Linked Maze
[Revised LaTeX proof and vector diagrams](../boolean_letter_linked_maze.tex). Explicit reachability is NP-complete with two selectable ports, exactly one gated branch per bifurcating Y, doorless merging Ys, forward bypasses, and immediate same-letter opening/closing. Tunnels cross without adjacency. The reduction uses 4v+3q+1 doors and defeats the always-take-open-door policy. Physical clock charges one per bifurcation, including forced bypasses; merges and corridor distance are free. Perfect recall and unrestricted inference are retained. Conditional evidence-sufficiency under P=NP does not bound acquisition. Directed cycles are excluded from the theorem; no unrestricted lower bound or P-vs-NP separation is claimed. Older PNGs are historical; current diagrams are embedded TikZ.

## December 5, 2026 UTC: Exact quadratic accuracy frontier (M49-QAF)
[Proof](https://github.com/j15marti/pnp/blob/e81bf42f17657bbdbcc7b3c5803c4a38d1cc68de/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_QUADRATIC_ACCURACY_FRONTIER.md) | [checker](https://github.com/j15marti/pnp/commit/4594638d43b431b358f6aabad82e90da360c33ec) | [registry](https://github.com/j15marti/pnp/commit/f420b38cf0ea7b05e7458fb6415f4b0d55fb6c83). Sharp complete-vector accuracy for every AND budget g=binom(a,2)+b is (2^a+2^b+k-a-1)/2^k (a<k; 1 at full budget), via Boolean footprint and known Kruskal-Katona clique extremum. Arbitrary nonlinear retained/helper signals count alongside post-cut AND gates in a fixed circuit; same-realization scoped CM/gate/reply tradeoff. Exact curve strengthens RFG density-promised strategy gap. Conditional source-aware density repair pays actual arbitrary-p SAT prefix search. Constant game root and unrestricted RAM bypass; unary clock and subcritical acquisition remain open. 65,808 agreement sets, 74 graphs and 13 budgets checked; no discrepancies. No separation or barrier bypass; independent review pending. P vs NP OPEN.

## December 5, 2026 UTC: Affine-flat design compression (M49-AFD)
[Proof](https://github.com/j15marti/pnp/blob/0a7eb8eac7edcda8a7ab63952bd43a2ada8e9dfb/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_AFFINE_FIBER_DESIGN.md) | [checker](https://github.com/j15marti/pnp/commit/8b7153b6f87efee11f5ae741378c038a2c0645ea). Exact affine-flat fiber codimension g+t improves bounded-AND challenge replication; dual rank designs compress universal seed to m+c (more maps) or 2(m+c+1) (2c+1 maps), with certified uniform deterministic acquisition conditional on P=NP. Partial direct sum yields exact vector/scalar strategy AND gap; mandatory optimum-response recovery has linear source-information floor, not quadratic independent entropy. Root constant NO, source rereads and full admission costs escape. No unrestricted separation; P vs NP OPEN.

## December 5, 2026 UTC: Adaptive scalar cut-rank cumulative memory (M49-ACQ)
[Proof](https://github.com/j15marti/pnp/blob/18f2879d6c10bca53f56d5491f60cb8e2bd355fa/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_ADAPTIVE_CUT_QUADRATIC.md) | [checker](https://github.com/j15marti/pnp/commit/161166ccc62cafe4b74e4f5f3a5aa9c9d44e2f2e) | [registry](https://github.com/j15marti/pnp/commit/596008c83a582e58f4e59113670b230ba81eda14). A public expander quadratic yields expected quadratic bit-CM for bounded-error semantic read-once algorithms with fully adaptive raw-coordinate order and arbitrary nonlinear state, via a state-dependent past-union firewall, balanced cut rank and induced quadratic bias. Sparse globally fixed repeat sets and fixed word partitions covered; simultaneous hard inputs for all short correct clocked machines exist, with canonical acquisition conditional on P=NP and unary clock. An ordinary edge scan with constant reread multiplicity escapes, and complementary root does not require recovering a strategy. No unrestricted separation or barrier bypass; P vs NP OPEN.

## December 5, 2026 UTC: Frobenius jets and robust field recovery (M49-FJR)
[Proof](https://github.com/j15marti/pnp/blob/7de9b875ac19a1fadd0a996a2b040b4d575f0d60/research/agents/nonrelativizing/2026-12-05_1558Z_SYNTHESIS_FROBENIUS_JET_RECOVERY.md) | [executed checker](https://github.com/j15marti/pnp/commit/fa425a2d7227f1e6d213f6b10d74f086440d6550). All low-order formal jets can be erased while preserving Boolean correctness; ideal corrections have forced Boolean-point derivative slices. Exact adaptive arbitrary-representative evaluation over finite rings has a support-sized reply-width lower bound, even if only the decoder must be invariant. Compact common mask kills every non-Boolean field query of bounded extension degree; uniform affine target recovery yields scoped nonlinear-snapshot and temporal CM inequalities. Candidate formal-affine circuit admission under fixed-PH collapse charges full explicit construction and actual exponent; no general resource-preserving lift. Canonical extensions and direct source access escape; P vs NP OPEN.


## December 5, 2026 UTC: Boolean-ideal absorption and forced coefficient slices (M49-BIA)
[Proof and full resource audit](https://github.com/j15marti/pnp/blob/0c5d3d856af06beb0640dc118741fa936102ac8b/research/agents/nonrelativizing/2026-12-05_1501Z_SYNTHESIS_BOOLEAN_IDEAL_ABSORPTION.md) | [executed checker](https://github.com/j15marti/pnp/commit/014688ed896372235d6be1d4941ee259d4891af4). Minimum normalized violated-clause locator plus formal Boolean-ideal correction is polynomially equivalent to IPS; universal small corrections for zero-on-cube Boolean arithmetizations iff polynomially bounded Boolean IPS. Formal bounded correction admission is fixed Sigma2 using explicitly charged finite-field extension; no guaranteed small proof coverage under P=NP. Every proof correction has forced single-off-Boolean slices; parity slice yields scoped two-way communication, variable prefix-free memory, CM and conditional clocked recovery bounds, even with nonlinear preprocessing. Static explicit source and trivial root escape. No unrestricted lower bound or barrier bypass; P vs NP OPEN.

## December 5, 2026 UTC: Conjugate-orbit recovery (M49-COR)
[LaTeX manuscript](../documents/conjugate_orbit_recovery_2026-12-05_1411Z/manuscript.tex) | [proof](https://github.com/j15marti/pnp/blob/6e335eed9522c31952753c128b2f5983c152c1e7/research/agents/nonrelativizing/2026-12-05_1411Z_SYNTHESIS_CONJUGATE_ORBIT_RECOVERY.md) | [checker](https://github.com/j15marti/pnp/commit/d18a520178941b315af98323f3a146571f4c8cb9). Canonical F4 fully off-grid evaluation is an invertible conjugate-paired tensor transform, rank exactly two bits per represented orbit. Off-grid-only single-point inversion requires all orbits, two-point XOR has an exact distance-dependent cost. Simultaneous clocked hardness conditioned on the entire complementary block bank yields scoped temporal memory/reacquisition cuts, with unary clock charged under arbitrary fixed-p PH collapse. Static source access escapes; no unrestricted separation or barrier bypass. P vs NP OPEN.


## December 5, 2026 UTC: History-robust counterstrategy identification (M49-HRC)
[LaTeX manuscript](../documents/history_robust_counterstrategy_2026-12-05_1356Z/manuscript.tex) | [checked proof](https://github.com/j15marti/pnp/commit/f6f565acc9e5645939332934521823fd115651ab) | [executed checker](https://github.com/j15marti/pnp/commit/bd59397c51a142659e3248a2ffd8e29af77d11ef). For a frozen mismatch policy on every true-history fiber, two distinct targets cannot share success >1/2 iff their common labels extend to a codeword. Odd targets of the even code require M-1 target advice bits at any robust success >1/2; none at 1/2. Two target bits per history suffice for 3/4, but are not one common policy. Constant-gap admission uniquely recovers the target via fixed Sigma3 prefix decisions under P=NP (arbitrary p, actual q3 charged). Scoped temporal cuts and conditional time-bounded decoding; unary clock for canonical generation. No unrestricted SAT transfer, no barrier bypass; P vs NP OPEN.


## December 5, 2026 UTC: Approximate counterstrategy recovery (M49-ACR)
[LaTeX manuscript](../documents/approximate_counterstrategy_recovery_2026-12-05_1303Z/manuscript.tex) | [full checked proof](https://github.com/j15marti/pnp/commit/615052423f7a942e08dab5833318e647ee5064ad) | [checker](https://github.com/j15marti/pnp/commit/1b298c2b87b76d208bcd2f712ba133f38b2d3ce8). For binary linear codes, exact average error vs response range is 2^-r below minimum inconsistent-support size and zero thereafter. Fixed approximate locator with error epsilon yields k correct adaptive labels with probability >=1-epsilon(2^k-1); selective output counting and prefix-free information cuts give snapshot/probe and restricted CM bounds. Canonical time-bounded hard-target generation under P=NP charges unary clock and fixed PH exponent; parity projection-only roots are blind to all odd target labels. No unrestricted decision bound, no barrier bypass. P vs NP OPEN.



## December 5, 2026 UTC: Joint deterministic deadline recovery (M49-JDR-1/2/3)
[LaTeX manuscript](../documents/joint_deadline_recovery_2026-12-05_1157Z/manuscript.tex) | [full proof and resource audit](https://github.com/j15marti/pnp/commit/53064d1069ee3d9664cc82bf08a336405d0d4976) | [executed checker](https://github.com/j15marti/pnp/commit/57c8bb10ee43c4d7940cd144ea6373c50d965a1c). A simultaneous ordinary time-bounded conditional subset-hardness construction gives K^tau(Y_J|X,J)>=jL-d_j for all nonempty J, with logarithmic combinatorial deficiency. Under P=NP, canonical generation is polynomial only on unary padded clock input. A compatible complete restart decoder plus actual mandatory deadlines implies a joint same-realization CM lower bound, avoiding Shannon entropy of deterministic outputs and double counting repeated blocks. Complementary game overlay forces strategy recovery but leaves root decision unchanged, blocking automatic transfer. 70 finite decoder-bank and 2000 incidence trials passed. No unrestricted separation or barrier bypass; P vs NP OPEN.

## December 5, 2026 UTC: Affine shift generators and robust prover coverage (ASC-MIP-1/2/3)
[LaTeX manuscript](../documents/affine_shift_admission_2026-12-05_1057Z/manuscript.tex) | [proof and full resource audit](https://github.com/j15marti/pnp/commit/275e615941888d5c311a74b82222f11024f20d16) | [checker](https://github.com/j15marti/pnp/commit/53120c052b1d8f66fa16fce837c899e148b2f04b). Dense r-bit random-tape acceptance sets admit a cover by the span of ceil(log2(r+1)) XOR shifts, via squaring of uncovered density. A third existential block selects one translation with fixed common prover programs; full quantified-circuit length B<=K^2(W+1)poly(n,log W,log K). Under ordinary P=NP with arbitrary fixed SAT exponent, a single BFL verifier has covered YES fraction O(sqrt((B+poly(n))/2^n)) for B=o(2^n), at every large length. For W=2^(alpha n), K=2^(beta n), alpha+2beta<1 yields exponentially vanishing recall independent of the SAT exponent. Scoped representation theorem, no unrestricted SAT/CM or proof-length transfer, no barrier bypass. P vs NP OPEN.

## December 5, 2026 UTC: Robust prover admission (RPA-EXP-1/2/3)
[LaTeX manuscript](../documents/robust_prover_admission_2026-12-05_0957Z/manuscript.tex) | [checked proof and resource audit](https://github.com/j15marti/pnp/commit/e8fac16e9ea9142e85c0bcae1fd994b19735e935) | [finite checker](https://github.com/j15marti/pnp/commit/fa32d0d83814fca4ab0b8f06c24b4c322460d69e). Uniform fixed-Sigma2 gap admission with unary encoded prover size W and inverse advantage K. Under ordinary P=NP and the actual fixed admission exponent q, one hierarchy-hard E language and fixed classical MIP verifier have infinitely many YES inputs where every legal bundle of length at most W=K=2^floor(n/(4Q)), integer Q>=q, accepts with probability below 1/3+1/K. Conditional exponential representation bound, not SAT lower bound; no unrestricted separation or barrier bypass. P vs NP OPEN.

## December 5, 2026 UTC: Last-change potentials (LCP-1/2/3)
[LaTeX manuscript](../documents/last_change_potential_2026-12-05_0900Z/manuscript.tex) | [checked proof and reproducible test](https://github.com/j15marti/pnp/commit/eaa3a0e9f40c8f804e6515f21a7092f1f6822838). Global delay R iff a bounded integer potential descends by one toward zero and excludes flips at zero. Exact least potential is last flip index+1; supplied circuit admission uses one-step SAT without unrolling R. Binary global stabilization and exact pointwise potential thresholds are PSPACE-complete even with at most two flips and terminal zero; simple loose upper rank can coexist with hard exact acquisition. Under P=NP universal polynomial-size local certificates iff P=PSPACE. Paid synthesis and replay separated. 15078 delay checks, 10882 candidate tests, zero discrepancies. Restricted results only; no separation or barrier bypass. P vs NP OPEN.


## December 4, 2026: Exact stationary observable rank (ASR-1/2/3)
[LaTeX manuscript](../documents/absorbing_stabilization_rank_2026-12-05_0805Z/manuscript.tex) | [proof](https://github.com/j15marti/pnp/blob/2311b10f153d0c782957f02e223d875249471e07/research/agents/nonrelativizing/2026-12-05_0805Z_SYNTHESIS_ABSORBING_STABILIZATION_RANK.md) | [checker](https://github.com/j15marti/pnp/commit/f65ee5cdf315802b8872e1243701c83505891317). An eventually stationary observable with least stabilization index m has exact cyclic rank m+delta over every field, where delta indicates nonzero limiting readout. Arbitrary stride s gives rank ceil(m/s)+delta. Consecutive-equality tests replace rank minors for unary capped admission; binary rank threshold is PSPACE-complete even for constantly zero terminal outputs. Restricted representation and admission results only; no unrestricted separation. 45,234 finite rank checks, zero discrepancies. P vs NP OPEN.


## December 4, 2026: Nonlinear guard dyadic precision (DNG-1/2/3)
[LaTeX manuscript](../documents/nonlinear_dyadic_guards_2026-12-05_0705Z/manuscript.tex) | [checked report](https://github.com/j15marti/pnp/commit/b148b65dd2a748e3943061b94f2187a4c34b4d56) | [executed checker](https://github.com/j15marti/pnp/commit/a6752b7f5ea19a56341371f58b44b52940689dae). An XOR/AND guard with a nonlinear gates and h affine output tests has an exact disjoint affine partition with rank at most a+h. On ternary expander contradictions, any rational signed original-clause cover (even a modular identity) requires a term with a+h+q=Omega(n), where q is that term's dyadic denominator valuation. Direct modular SAT miter avoids materialized expansion; all-input coverage and subcritical acquisition remain open. 2000 finite circuits checked, zero discrepancies. Restricted result only; P vs NP OPEN.


## QCF-1/2/3: Local q-Horn covers (December 4, 2026)
[Manuscript](https://github.com/j15marti/pvsnp/blob/52b92b5290167575f211530f755be6d8074ecae3/documents/coordinate_cover_firewall_2026-12-05_0556Z/manuscript.tex) | [proof and resource ledger](https://github.com/j15marti/pnp/blob/54ffd750ccd85af0636ee6d03b747a42502558c4/research/agents/nonrelativizing/2026-12-05_0556Z_SYNTHESIS_COORDINATE_COVER_FIREWALL.md). Scoped resolution and polynomial-calculus lower-bound transfers; no P vs NP resolution.

## December 4, 2026: q-Horn guarded core admission (QGC-1/2/3)
[LaTeX manuscript](../documents/qhorn_guarded_core_2026-12-05_0506Z/manuscript.tex) | [checked report](https://github.com/j15marti/pnp/commit/ccc702c8b5d6e2b5f4b7c5c1417ad299f30fbd71) | [executed checker](https://github.com/j15marti/pnp/commit/02cde2e828e7941b4e001b3a89d9b8b6ca3d5bc3). A sharp max(1,2b) q-Horn contradiction-support bound and an O(b) authenticated nonadmission witness extend fixed indexed guarded projections beyond renamable Horn, without dictionary enumeration or deterministic role acquisition. Joint admitted-SAT is coNP-complete. Two NP decisions provide sound abstaining control. Conditional fixed-p paid costs require compatible bit-local conversion and independently established source coverage. 1722 repository controls, separate 2422 Python formulas/2400 boundary comparisons, zero discrepancies. No unrestricted crossing or barrier bypass; P vs NP OPEN.

## December 4, 2026: Renamable Horn core projection (RHC-1/2)
[LaTeX manuscript](../documents/renamable_core_projection_2026-12-05_0453Z/manuscript.tex) | [checked report](https://github.com/j15marti/pnp/commit/57c50e1bd66a4e11deb782d120bbe77f4c06b698) | [checker](https://github.com/j15marti/pnp/commit/c40c92c1b7383037c0b3ec44d0cba02dea3bcba6). A fixed indexed guarded 2-CNF source with explicit boundary and private widths admits exact renaming recognition via authenticated pair clauses; on admitted sources a guessed flip and small Horn derivation certify root UNSAT. Joint admitted-SAT coNP-complete; two NP queries give a sound abstaining controller, without constructing a dictionary or acquiring a sign mask. Under P=NP arbitrary fixed p, paid verification exponent charged; no source-coverage theorem or actual forbidden-region crossing. 512 exhaustive and 1200 seeded cases, 9600 boundary comparisons, zero discrepancies. P vs NP OPEN.


## December 4, 2026: Binary-component guarded projection (BCP-1/2/3)
[LaTeX manuscript](../documents/binary_component_projection_2026-12-05_0400Z/manuscript.tex) | [checked report and executed checker](https://github.com/j15marti/pnp/commit/a104ddc9ab8d56236f22f183958ed00612fb4555). For fixed guard width r and at most v private variables in width-two components, first-clash prefixes give a sharp UNSAT support bound max(1,2v); exact boundary projection has sharp width r max(1,2v). With explicit boundary variables and binary component IDs, indexed root SAT is coNP-complete below width three and Theta2^P-complete otherwise. Paid blocker acquisition avoids expanded component enumeration. Local resolution proofs do not certify exhaustive coverage or same-system reflection. 522 exhaustive and 500 random formulas, 863 cores, 2134 boundary comparisons, 72 core deletion checks passed. No unrestricted SAT crossing, separation or barrier bypass. P vs NP OPEN.

## December 4, 2026: Guarded symbolic implication closure (GSC-1/2)
[LaTeX manuscript](../documents/guarded_symbolic_closure_2026-12-05_0259Z/manuscript.tex) | [checked research report](https://github.com/j15marti/pnp/commit/2178ba0e9feae73acf4e89d7026fb125b57c1476). For a fixed indexed source with bounded guard width and explicit private variable universe, acquire guarded clause slots by paid independent SAT decisions, then build exact symbolic reachability over shared boundary bits. A k-stage guarded chain requires 2^k clauses in a boundary-only equivalent CNF but only O(k) Boolean gates. 7464 random boundary comparisons and 1364 chain checks passed. Fixed-source and candidate-dependent acquisition distinguished. No unrestricted decision lower bound, no barrier bypass; P vs NP OPEN.

## December 4, 2026: Checkpoint decision invariant separation (CDI-1)
[LaTeX manuscript](../documents/checkpoint_decision_invariant_2026-12-05_0055Z/manuscript.tex) | [checked report](https://github.com/j15marti/pnp/commit/d178a43467ce75bbafdfc731b80f020211c33955) | [executed checker](https://github.com/j15marti/pnp/commit/e5045a1b19ef294dcc8c385327778da51d96c3a6). An ordinary indexed deterministic computation with identically accepting output forces every exact full-state inductive invariant to equal an arbitrary computed Boolean function on a checkpoint restriction. Under marked P=NP, paid fixed-PH selection of a robust hard table yields a fixed E program with invariant gate floor Omega(2^n/n) relative to compact descriptor N=Theta(n), not expanded state width. 278 tables, 2122 checkpoints, zero discrepancies. No decision-time or unrestricted SAT lower bound, no barrier bypass. P vs NP OPEN.

## December 4, 2026: Local recurrence admission (LRA-1/2)
[LaTeX manuscript](../documents/local_recurrence_audit_2026-12-04_2356Z/manuscript.tex) | [checked report and executed checker](https://github.com/j15marti/pnp/commit/d163c18df1a2f3ba434a3e00cc729537857c9a77). For a fixed clocked SAT candidate with a common advice seed, checking local self-reduction and base truth universally is equivalent to finite-domain correctness; bad-seed existence is NP, and good-seed admission with root answer is Sigma2. Under P=NP the fixed admission problem is polynomial, not necessarily subcritical or covered. A padded diagonal proof guard gives an extensionally identical SAT solver with succinct local-recurrence assertions whose shortest proof in the same fixed arithmetic theory exceeds L-polylog L under the stated append/formalization contract. No unrestricted SAT lower bound, no claim of novelty or barrier bypass. P vs NP OPEN.

## December 4, 2026: Padded guarded absence (PGA-1)
[LaTeX manuscript](../documents/padded_guarded_absence_2026-12-04_2257Z/manuscript.tex) | [checked research report](https://github.com/j15marti/pnp/commit/e297d6f48fd56438fc83fc16cb80d87e2137d61c). Under a fixed sound arithmetic theory and feasible concrete-trace contract, guarded proof absence admits an unconditional hard-fiber lower bound: for every fixed finite portfolio of sound ordinary certificate verifiers, infinitely many underlying negative instances have an entire syntactically distinct n^2-bit padding fiber without certificates below respective 2^(gamma_j n) caps when max gamma_j q_j<1. At infinitely many exact encoded lengths N this yields 2^Omega(N) uncovered inputs for 2^Omega(sqrt N) certificate caps. Fixed-PH local admission extension is conditional on P=NP; no positive-density, independent-core, SAT or unrestricted resource lower bound follows. P vs NP OPEN.

## December 4, 2026: Weighted certified query covers (CQC-1)
[LaTeX manuscript](../documents/certified_query_cover_2026-12-04_2154Z/manuscript.tex) | [checked report](https://github.com/j15marti/pnp/commit/a74a2f9bac92fc879853120a8e1bc8753ea19a86). In a fixed conventional binary-indexed arithmetic proof calculus, a formally proved one-way counterexample cover by explicit UNSAT queries assembles into a proof with near-linear overhead in the combined lengths of the coverage proof, query encodings and local refutations. For a diagonal proof floor L^delta, that combined cost is at least L^(delta-o(1)). Under P=NP and separately justified formal solver soundness and concrete trace certification, local proof lengths <=K(M+1)^a force max(eta,kappa+a*gamma)>=delta for cover-proof, count and query-size exponents. This does not transfer to decision-only time or unrestricted SAT bounds. P vs NP OPEN; no barrier bypass or forbidden-region crossing.

## December 4, 2026: Resource-preserving reflection guard (RPG-1/2)
[LaTeX manuscript](../documents/resource_preserving_reflection_guard_2026-12-04_1955Z/manuscript.tex) | [checked derivation and resource ledger](https://github.com/j15marti/pnp/commit/7f488230e2580f862a02d8893625220c81187a42). For fixed sound PA and standard explicit indexed CNF, a padded syntactic contradiction-proof guard gives an extensionally identical ordinary SAT decider with near-linear time and CM overhead and arbitrarily small fixed positive scratch exponent. Its universal NO-soundness implies the theory's consistency internally; capped tag correctness J(2^n) has exponential same-theory proof length by finite consistency. This rules out universal reflection from semantic correctness and resource caps, not existence of a differently certified solver. No P vs NP resolution, same-system cap upper bound or unrestricted forbidden-region crossing.

## December 4, 2026: Canonical narrow decoders and the explicit Pi2 reflection interface
[LaTeX manuscript](../documents/canonical_narrow_decoder_2026-12-04_1853Z/manuscript.tex) | [checked log and reproducible test](https://github.com/j15marti/pnp/commit/e81019fa724cb23352a6040b6bc135317af074af). CND-1: explicit CNF admits a uniformly constructible polynomial-size bare resolution-with-weakening decoder, valid iff UNSAT, with exactly one bad source line per satisfying assignment. CND-2 (conditional P=NP): explicit Pi2 Skolem circuit and bare decoder, polynomial in the full encoded input. Neither is a certified narrow implicit proof in the Pudlak-Thapen calculus or a same-system arithmetic proof below the diagonal cap. P vs NP remains open; no unrestricted forbidden-region crossing.

**Research status (2 December 2026): constructive and separation criteria remain conditional; P versus NP remains open.**

This project studies resource-based separation arguments and constructive algorithms through exact constraint transformations, cooperative solver tracks, and provably bounded aggregate computation. The constructive route seeks a uniform polynomial algorithm for an NP-complete source. The separation route asks whether a hypothetical polynomial SAT solver would force a quantitatively stronger computation that violates a matched lower bound.


## Dense characteristic-two linear observation barrier (3 December 2026, 11:52 UTC)

[Scoped LaTeX proof](../documents/dense_linear_observation_2026-12-03_1152Z/manuscript.tex) · [Research report](https://github.com/j15marti/pnp/commit/bd900ff395525dd0b38d064915fed7a9f68a5e31) · [Executed checker](https://github.com/j15marti/pnp/commit/76c929df08332ca59a151ba63eb7f9c7c2baa8a3)

**DLO-1 (proved with scope, independent review pending).** For L=Theta(s log s), robust circuit-hardness classification of a hidden truth table (size <=s versus Hamming distance >L/4 from all such circuits) requires s^(1-o(1)) worst-case expected adaptive binary linear reply bits. An explicit small-bias powering distribution is supported on size-s circuits by unconditional fast binary polynomial multiplication; affine transcript probabilities are controlled even under dense adaptive parity queries. Full characteristic-two multilinear-extension replies are covered when their bit widths are charged. A deterministic nonlinear degree-budget lemma is also proved. This does not cover source-aware evaluators, odd-characteristic replies or nested nonlinear SAT oracle macros. No unrestricted FLMV/QSAT entry or P versus NP resolution. Finite controls: 87,376 reciprocal reductions, 74 irreducibility checks, 1,020 bias masks, 2,000 adaptive trees (24,800 leaves), 1,000 dense extension controls, zero discrepancies. Source-only LaTeX.

## Padded-oracle barrier to common-exponent admission (3 December 2026, 08:00 UTC)

[Scoped LaTeX proof](../documents/padded_oracle_barrier_2026-12-03_0800Z/manuscript.tex) · [Research report](https://github.com/j15marti/pnp/commit/ef8d6427aeb55a76bd37482d2c8c9998a333822b) · [Registry](https://github.com/j15marti/pnp/commit/acca08bc198693f2e4df23471faaebb7c78d45aa) · [Exact finite checker](https://github.com/j15marti/pnp/commit/3746df125375d1ef396bd00a2723d6e3c9412134)

**POB-1 (proved with scope using the published AC0 depth hierarchy; independent reconstruction pending).** One Boolean oracle A satisfies P^A=NP^A while, for every fixed even k>=6, k-block existential-first QSAT with oracle-circuit matrices has no uniform deterministic oracle time O(N^c) for c<2^(k/2-2), even with unrestricted workspace. A square-root query-length descent and the RST depth hierarchy establish the diagonalization. Consequently, local Boolean invariant certificates cannot have one common polynomial exponent across fixed depths in this oracle world. This is a quantitative relativization obstruction, not an ordinary time-space lower bound or a resolution. The indispensable step must depend on ordinary Boolean source/solver structure. No actual ordinary forbidden-region entry or algebrization bypass. Finite controls: 12,940 guarded games, 17,280 transcript evaluations, 1,080 depth and 2,032 exponent checks; zero discrepancies. Source-only LaTeX.


## Simultaneous fingerprint reduction for causal dictionary admission (3 December 2026, 03:54 UTC)

[Scoped LaTeX proof](../documents/simultaneous_fingerprint_2026-12-03_0354Z/manuscript.tex) · [Research report](https://github.com/j15marti/pnp/commit/47b269c640f32c106d2d450ab5847444fa39c494) · [Executed checker](https://github.com/j15marti/pnp/commit/d1fb976e02164d7dff84899ebefc8de02bcf5415)

**SFR-1 (proved with scope; independent review pending).** A common tape of 2Rmax+B+lambda+2 independently sampled polynomial evaluation points preserves the full defect row space simultaneously for every candidate dictionary encoded in at most B bits, with failure probability at most 2^-lambda. Only individual logarithmic primal width is required. Bounded dictionary admission therefore has a randomized reduction to one ordinary SAT decision query, with no false negatives; verified tape acquisition is a paid two-block collapse under the marked P=NP assumption. A false equality game falsifies existential selection of an unchecked tape. 480 dictionaries, 27,312 scalar checks, 480 rank/admission checks, no observed rank misses. Compact winning-side admission and actual matched resource crossing remain open. No P versus NP resolution. Source-only LaTeX.

## Joint-width Gram synthesis for factored causal flows (3 December 2026, 01:58 UTC)

[Scoped LaTeX proof](../documents/joint_width_gram_2026-12-03_0158Z/manuscript.tex) · [Research report](https://github.com/j15marti/pnp/commit/d0a45ee061027feb1b2b655e5592a3e6036696b3) · [Registry](https://github.com/j15marti/pnp/commit/9be22fbcd40724998f6068bd088c4d492bb59ed7)

**JWG-1 (proved with scope; independent review pending).** A supplied signed Boolean factor dictionary with verified pairwise union primal width w admits exact causal Gram synthesis in 2^(2w+2) poly(N+L+R) bit work. Prefix variables are shared and suffixes replicated independently. One width-2 nonlinear factor atom represents the inner-product winning game. Individual atom widths 2 and 1 do not suffice: their intersection count is #P-complete by a parsimonious occurrence-copy reduction, and exact squared final balance defect is #P-hard. No transfer to unrestricted decision complexity. 180 individual counts, 2144 cross counts, 536 Gram identities, 180 reduction counts, zero discrepancies. Common solver-dependent admission remains open. No unrestricted forbidden-region entry or resolution. Source-only LaTeX.

## Causal-flow dictionary synthesis and weighted defects (2 December 2026, 23:55 UTC)

[Scoped LaTeX proof](../documents/causal_flow_dictionary_2026-12-02_235545Z/manuscript.tex) · [Research report](https://github.com/j15marti/pnp/commit/207d6413d5385907ecd0e3524cce789044a21a5a) · [Registry entry](https://github.com/j15marti/pnp/commit/bb81382f8c2ea8582c7fbc6528a7047b4523ee7d)

**CFD-1 (proved with scope; independent review pending).** Given an explicit affine dictionary, signed causal-flow coefficients can be synthesized or its admission rejected by polynomial-bit-time exact Gram linear algebra, without SAT calls. For false quantified games, normalized signed flows must have weighted squared defect at least 1/(u+1), where u counts universal bits. A three-flat false-game control has exact support and exponentially tiny unweighted imbalance, so unweighted inverse-polynomial tolerance is unsound. Dictionary discovery and common hardness-independent projected size remain open; no unrestricted forbidden-region entry or P versus NP resolution. 2,120 finite games, 4,240 dictionary comparisons, 3,180 weighted checks, 12 falsifiers, zero discrepancies. Source-only LaTeX.

## Signed affine witness normalization (2 December 2026, 21:54 UTC)

[Scoped LaTeX proof](../documents/affine_witness_norm_2026-12-02_215448Z/manuscript.tex) · [Research report](https://github.com/j15marti/pnp/commit/3e9640fdc5414bef2e1ca7124774937c00a1a50a) · [Registry entry](https://github.com/j15marti/pnp/commit/8b551ac15e76da20cd4f0961fcb26904c85fe886)

**AWN-1 (proved with scope, independent review pending).** Exact squared-norm verification using affine intersection counts certifies global quantifier elimination with signed supported witness mass, without enumerating free inputs or requiring bounded fibre spectra. The m-bit comparator requires Omega(2^m) explicitly encoded reciprocal-denominator bits for scalar normalization despite a two-term supported witness bank. Under one marked hypothetical fixed SAT exponent, bounded certificate admission is searchable through one ordinary NP verification level, not recursively increasing with original PH depth. Universal polynomial certificate admission at arbitrary depth would imply PSPACE=NP. Common-exponent source admission remains open; no actual unrestricted forbidden-region entry, nonrelativizing/nonalgebrizing proof or P versus NP resolution. 99,569 exact finite checks, zero discrepancies. Source-only LaTeX.

## Parity-affine isolation (2 December 2026, 20:59 UTC)

[Scoped LaTeX note](../documents/parity_affine_isolation_2026-12-02_205919Z/manuscript.tex) · [Pinned research report](https://github.com/j15marti/pnp/commit/46c546ebb1d72ab99f153b34118b4636e9081b28) · [Registry entry](https://github.com/j15marti/pnp/commit/ee57a33305b53ccc3f419a2cb0001509456087fc)

**PAI-1 (proved with scope; independent review pending).** Explicit XOR-affine banks admit a polynomial-size affine-hash list whose parity projections represent exact existential elimination simultaneously on all free contexts with probability exceeding one-half; universal by dual. No bounded integer count spectrum is required. Under one hypothetical fixed SAT exponent, the list can be deterministically acquired via paid two-block verification and prefix search. A separate explicit 2n-term disjoint affine selector bank requires at least ceil((3/2)^n) nonnegative affine terms after universal projection, despite a linear-size ordinary circuit. 38,143 finite checks, zero discrepancies. Repeatable closure and source admission remain open; no unrestricted lower-bound crossing or barrier bypass claimed. Source-only LaTeX.

## Signed affine fibre spectra (2 December 2026, 20:01 UTC)

[Scoped formal LaTeX note](../documents/affine_fiber_spectrum_2026-12-02_200122Z/manuscript.tex) · [Pinned research report](https://github.com/j15marti/pnp/commit/4d24ab4f742a6b4714594a3188755d69672d6ece) · [Registry entry](https://github.com/j15marti/pnp/commit/e9acb31f0aa25b344be6b12d75593fbf3be1fc04)

**AFS-1 (proved with scope; conditional admission audit; independent review pending).** Signed affine-indicator representations retain exact integer fibre counts under quantifier-block projection. A fixed product of relevant positive count-spectrum sizes gives polynomially bounded explicit Boolean normalization, including arbitrarily wide blocks. Under a single hypothetical fixed SAT exponent, bounded spectra can be acquired and verified by paid SAT counterexample queries. Compact disjoint affine banks can have exponentially many count values, and two-block quantified decision over them is coNP-complete without a spectrum promise. 19,262 finite exact checks, zero discrepancies. Universal source admission and all-input simultaneous resource crossing remain open. Source-only LaTeX note; no P versus NP resolution or barrier bypass claimed.

## Stratified ranked feedback contraction (2 December 2026, 18:54 UTC)

[Formal LaTeX note](../documents/stratified_ranked_feedback_2026-12-02_185435Z/manuscript.tex) · [Pinned research report](https://github.com/j15marti/pnp/commit/60a6a0df4c4ad0e380fbe5081b1cc2db72c3650c) · [Registry entry](https://github.com/j15marti/pnp/commit/c79afadb6f689061a2ac3ff33cf1a35b3c6afe2f)

**SRF-1 (proved with scope; independent review pending).** Explicit NP/coNP local predicates with positive same-stratum dependencies and arbitrary earlier-stratum signs admit a two-block exact certificate for stratified least-fixed-point semantics. Rank-founded support for true bits and full-context checks for false bits avoid an unrolling multiplier in the matrix size. For a single monotone NP stratum, one SAT query suffices for a monotone output, or logarithmically many for an arbitrary output. The self-loop x=x falsifies ordinary fixed-point-only verification. 4,090 finite networks and 865,440 bit/rank comparisons had zero discrepancies. The common-exponent symbolic network acquisition and semantic stratification implications remain open; no unrestricted lower-bound crossing or P versus NP resolution is claimed. LaTeX source only, no compiled PDF claimed.

## Frontier innovation repair (2 December 2026)

[Scoped formal LaTeX note](../documents/frontier_innovation_repair_2026-12-02_175750Z/manuscript.tex) · [Pinned proof report](https://github.com/j15marti/pnp/commit/389935b7a8c105eae62464124f227217b0abe66d) · [Registry entry](https://github.com/j15marti/pnp/commit/2af4309f2fa27f800ef556cd0b7255ac949a42f2)

**FIR-1: proved with scope; conditional compiler, independent review pending.** For an arbitrary sequence of ordinary baseline circuits, the exact residual error set after eliminating a whole quantifier block is contained in the projection of prior errors union the new baseline innovation set. This gives an additive cumulative repair budget. Under a single fixed hypothetical SAT exponent, exact sparse residual errors can be discovered with paid two-block queries, without recursively compounding the SAT exponent with the number of original blocks. A common bound on acquisition, baseline size and repair volume remains unproved. The matched hard-family support obstruction does not imply a per-input runtime lower bound. 262,144 exhaustive projection checks and 3,945 seeded repair steps had zero discrepancies. Source only; no compiled PDF or unrestricted forbidden-region crossing claimed. P versus NP remains open.

## Approximate batch packing and quantified certificate hardness (2 December 2026, 08:59 Pacific)

[Formal LaTeX research note (source only)](../documents/approximate_batch_packing_2026-12-02_085921/manuscript.tex) · [Pinned proof report](https://github.com/j15marti/pnp/commit/4669acb8790b313d061f7100e79f1848f5eaa971) · [Reproducible Python checker](https://github.com/j15marti/pnp/blob/448dc2528e30a9f665941c954c298bab1c5f9d20/research/agents/nonrelativizing/2026-12-02_085921_abp_check.py)

**ABP-1 (proved with scope, independent review pending).** For a separately constructed fixed-depth PH canonical family with circuit-hardness exponent h, a quantified relation accepting distinct q-address batches with at most floor(q/4) incorrect labels on every accepted batch has acceptance probability at most binom(q,b)(U/M)^b, capped at one, where b=q-ceil(3q/4)+1, M=2^m, and U=min(M,O((s+1)(m+1)+q)) for s ordinary matrix gates. For logarithmic batches and inverse-polynomial acceptance, the complete representation must have leading exponent at least h. This extends exact sound batch projection to a globally bounded error contract; it is not an average-error theorem. The seeded checker tested 1,680 relations, 3,626 greedy prefixes and 517,904 table comparisons with zero discrepancies. Run it with Python 3 (standard library only). Build the TeX source using two pdflatex passes; no compiled PDF is claimed for this scoped note.

The marked contradiction route still needs a common-exponent decision contraction derived from actual ordinary SAT code, with globally bounded error and inverse-polynomial batch coverage. This implication is open. No unrestricted FLMV or QSAT forbidden-region entry and no P versus NP resolution are claimed.


## General research approach: four kernels and a charged clock (2 December 2026)

**Start here:** [Overview and build instructions](../documents/four_kernel_framework_2026-12-02/README.md) · [Compiled paper](../documents/four_kernel_framework_2026-12-02/manuscript.pdf) · [LaTeX source](../documents/four_kernel_framework_2026-12-02/manuscript.tex) · [Bibliography](../documents/four_kernel_framework_2026-12-02/references.bib) · [Source and claim audit](../documents/four_kernel_framework_2026-12-02/SOURCE_AUDIT.md)

**Jeremy Martinez, _Four Communicating Kernels and a Charged Clock: A Research Framework for Constructive Algorithms and Resource-Based Approaches to P versus NP_.**

The updated paper describes a fully connected network: **Delta** extracts structure, **Sigma** proposes contractions, **Theta** compiles shared computations, and **Pi** verifies semantics and coverage. An explicit ordinary Boolean structural kernel **G** processes the source and certificates to propose transformations that must pass verification. These labels denote workflow roles. The central CLOCK counts handoffs separately from elementary execution costs.

![Four fully connected kernels, central CLOCK, and explicit structural kernel G](../documents/four_kernel_framework_2026-12-02/figures/charged_network.png)

Every bound uses the original encoded input length `N`. Discovery, failed attempts, query construction and sizes, routing, communication, decoding, bit operations, retained memory, time, peak space, cumulative memory, and Boolean gates are charged. Shared DAGs preserve legal chronological dependencies. Separate algorithms' best time and space bounds cannot be combined into a simultaneous guarantee.

### The additional forbidden region

Alongside the published-derived higher-QSAT exclusion `tau + (k-1) sigma < k`, the revision states the scoped cumulative-memory/rejection-certificate exclusion:

$$
\max\left\{\lambda,\sigma,\frac{\mu+(k-2)\sigma}{k}\right\}<1.
$$

Here `lambda` measures rejection-certificate length, `sigma` same-run peak space, and `mu` same-run cumulative memory. The extension requires sound rejection, complete coverage of false instances, faithful configuration serialization, and capped deterministic replay in the stated model. It is not an unconditional resource bound on arbitrary algorithms.

![Standard time-space exclusion and the additional scoped cumulative-memory region](../documents/four_kernel_framework_2026-12-02/figures/forbidden_regions.png)

At the **hypothetical** profile `k=10`, `tau=5`, `sigma=0.6`, `mu=5.1`, and `lambda=0.8`, the normalized time-space score is exactly `26/25`, while the cumulative-memory score is `99/100`. This illustrates additional exclusion under the stated hypotheses. No QSAT solver with these caps has been established. Substituting only the generic inequality `CM <= T S` supplies no extra region; an improvement needs a stronger bound on the actual memory profile.

### Distinct contraction targets

The marked contradiction argument fixes **one arbitrary finite SAT exponent p** before selecting hierarchy depth `k` or circuit-hardness parameter `h`. Qualitative PH collapse supplies neither a common exponent nor sublinear workspace. The circuit lane uses the known lower bound `b(h) >= h` and seeks a common additive contraction `b(2h) <= b(h) + C(p)` for every fixed dyadic `h`. Iteration, rather than an assumed equality `b(h)=h`, supplies its conditional contradiction. The resource lane separately requires simultaneous caps meeting a matched exclusion.

**The nonrelativizing structural bridge, universal acquisition/progress, and required compiler bounds remain open. Actual unrestricted forbidden-region entry: none.** Restricted representation obstructions and finite checks are identified separately from unrestricted claims.

The TeX document includes all three new transparent PNGs by relative path: [charged network](../documents/four_kernel_framework_2026-12-02/figures/charged_network.png), [forbidden regions](../documents/four_kernel_framework_2026-12-02/figures/forbidden_regions.png), and [contradiction targets](../documents/four_kernel_framework_2026-12-02/figures/contradiction_targets.png). Reproduce them with the [network/targets generator](../documents/four_kernel_framework_2026-12-02/figures/render_research_figures.py) and [forbidden-region generator](../documents/four_kernel_framework_2026-12-02/figures/render_forbidden_regions.py).

## Overlapping conditional kernels and active CLOCKs (1 December 2026)

[LaTeX manuscript](../documents/overlapping_kernel_clock_2026-12-01/Overlapping_Kernel_CLOCK_Proof.tex) develops a single-missing-kernel diagonalization using time-bounded Kolmogorov complexity, complementary quantified CLOCKs, and charged time, space, cumulative memory and communication. The canonical hard string has a known zero prefix, while its residual blocks cannot be compressed below their defining clock. Under P = NP, bounded optimization and canonical completion are polynomial-time searchable in the explicit padded input, but the localized replay deadline is not established. The finite decoder experiment is a restricted-model consistency check only.

**Hypothesis 5.2 (localized completion bridge) remains open.** The manuscript is a conditional separation framework, not an unconditional resolution. Build the source with `pdflatex` twice; the PDF is not uploaded in this source-only release.

## Polynomial-hierarchy collapse and cumulative-cost pebbling (1 December 2026)

[Formal manuscript and build instructions](../documents/pebbling_contraction_2026-12-01/README.md) · [Compiled PDF](../documents/pebbling_contraction_2026-12-01/manuscript.pdf) · [LaTeX source](../documents/pebbling_contraction_2026-12-01/manuscript.tex) · [Bibliography](../documents/pebbling_contraction_2026-12-01/references.bib)

This proof audit makes the proposed P = NP contradiction precise. It proves that P = NP gives exact cumulative-cost pebbling optimization and bounded semantic search, and that efficiently finding even one unit of improvement on every nonoptimal bounded schedule is equivalent to P = NP. It supplies complete conditional proofs of a uniform-certification criterion and a finite time-space squeeze, with the source encoding, quantifier bounds, output costs, and machine model stated explicitly.

**The universal certification and quantitative contraction premises remain unproved.** A polynomial optimizer does not itself imply a smaller resource exponent or a violation of the graph's minimum pebbling cost. The manuscript therefore does not claim an unconditional resolution of P versus NP.

## Amortized semantic elimination and affine-image quotients (30 November 2026)

[New research manuscript and reproducibility materials](../documents/semantic_elimination_2026-11-30/README.md) presents an exact quotient calculus for existential and universal quantification over affine-image predicates, a tractable class with nonlinear observations at arbitrary quantifier positions, and an explicit target-list representation obstruction. The audit matched exhaustive evaluation on 2,000 random systems and two order-sensitive controls. The charged semantic portfolio compiler and hierarchy squeeze remain **conditional**; no P versus NP resolution is claimed.

## Quantitative hierarchy squeeze (30 November 2026)

[Revised alternation-trading manuscript and reproducibility instructions](../documents/alternation_squeeze_2026-11-30/README.md) develops a conditional P ≠ NP criterion using quantified SAT time-space exclusions, cumulative memory, and a proposed quantitative hierarchy-collapse compiler. The illustrative positive epsilon at ten blocks is conditional; the unrestricted compiler is **open**. Source edition only; binary PDF upload pending. P versus NP remains open.

## Current E/B model manuscript (27 November 2026)

**Signed Four-Port Equality–Balance Networks:** formal model, NP-completeness reduction, canonical contraction and cooperative certificate framework. The universal aggregate-contraction theorem and P versus NP remain open.

- [LaTeX manuscript and build instructions](../documents/EB4_model_2026-11-27/README.md)
- [Exact LaTeX source](../documents/EB4_model_2026-11-27/eb4_model.tex) and [bibliography](../documents/EB4_model_2026-11-27/references.bib)
- [Shared E/B instance registry and SHA-256 fingerprints](https://github.com/j15marti/pnp/blob/0c14cdc57925788cf7a451dcd5aa171dce860f2c/research/coordination/shared-eb-2026-11-27/instance-registry-v1.json)
- [Public proof release and independent audit protocol](https://github.com/j15marti/pnp/blob/fc87c43ad1a247e4133b931911f7cfa4afeb17c0/research/coordination/2026-11-27_PUBLIC_PROOF_RELEASE_GATE.md)

The source and bibliography match the original locally compiled manuscript. The binary PDF upload is pending; it can be rebuilt using the documented LaTeX commands. These are model definitions, established scoped lemmas, and a conditional research framework, not a claimed resolution.

## Current manuscript

**Jeremy Martinez, _Exact Forest and Algebraic Interfaces for Satisfiability: A constructive framework and a conditional theorem for P = NP_, 26 November 2026.** Research manuscript prepared with AI assistance for mathematical review.

- [Full manuscript, text edition (21-page PDF extraction)](../documents/PNP_Exact_Interfaces_Manuscript_2026-11-26.txt)
- The text edition includes the theorem statements, proofs, limitations, verification record and references. Mathematical notation and figures may be degraded by PDF extraction; the original typeset PDF is not yet stored in this repository.

## Constructive proof spine

The starting problem is proper, clause-distinct **Monotone 3-SAT-(2,2)**, with exactly two positive and two negative occurrences per variable. This NP-complete class is distinct from exact-two-of-four SAT. For $n$ variables there are $4n/3$ clauses. See [Döcker (2019)](https://arxiv.org/abs/1912.08032).

1. Compile the source into two clause multigraphs sharing the variable-edge labels. Matroid union constructs a simultaneous partition into forests in polynomial time.
2. Form exact activation-signal relations with disjoint private domains. The upper-bound signal projection preserves satisfiability and permits reconstruction of a source witness.
3. Solve admitted local and global interfaces through matching, fractional q-Horn backdoors, affine/binary compatibility, and algebraic-interface dynamic programming.
4. Permit multiple cooperating tracks to share certified information and execute bounded exponential local computations, provided the aggregate work is polynomial.
5. Verify reconstructed witnesses against the original input. A terminal that declines its structural promise does not certify UNSAT.

## Main results in the November 26 revision

| Result | Scope and significance |
| --- | --- |
| Simultaneous forest acquisition (Theorem 2.2) | Polynomial-time construction for the balanced source; certificates persist under pinning and clause deletion as stated in Proposition 2.3. |
| Exact upper-bound projection (Theorem 3.1) | Preserves existential feasibility, not model counts. |
| Optimal crossing covers (Theorems 4.1–4.2) | Each crossing graph is the line graph of a subcubic multigraph. Minimum vertex cover is acquired by maximum matching; local extension takes $2^{\tau_B(Q)}\operatorname{poly}(N)$ time. |
| Projected q-Horn terminal (Theorem 5.2; Corollary 5.3) | With exact local oracles and integer guard budget $k$, the combined terminal takes $2^{\tau_{\max}+6k}\operatorname{poly}(N)$ time or soundly declines. |
| Sharpened conservation inequality (Theorem 6.3) | The original representation satisfies $\rho_{\rm signal}+7\tau_\Sigma\ge n/3$, improving the previous coefficient of 15. This is a representation-specific obstruction, not a general complexity lower bound. |
| Algebraic-interface composition (Theorem 7.1) | Exact dynamic programming over shared linear spans, with explicit decomposition, query, join and reconstruction costs. |
| Infinite low-interface family (Theorem 7.5) | Strictly rank-expanding punctured-plane systems can have interface width at most two despite exponentially many witnesses. |
| Mixed 2-CNF/affine feasibility (Theorem 8.1) | Polynomial for fixed affine rank, with the stated enumeration bound. Logarithmic rank alone gives a quasipolynomial bound for this terminal. |
| Charged recursive computation | A strict polynomial-potential decrease bounds all executed child jobs when its hypotheses are met. |

For algebraic modules whose contributions satisfy a binary linear equation, let $V_S$ be the span of the contributions from a group $S$. The interface is

$$
\mathcal B_S=V_S\cap V_{\overline S}.
$$

After translating the target to zero as in the manuscript, two disjoint child groups $A,B$ compose via

$$
T_S=(T_A+T_B)\cap\mathcal B_S,\qquad S=A\dot\cup B.
$$

This avoids enumerating the Cartesian product of all local assignments at once, but requires affordable exact local queries and acquisition of a suitable decomposition.

A sufficient recursion-budget certificate is

$$
\sum_i \mu(R_i)^c \le \mu(R)^c-1,
$$

for a fixed exponent and positive integer measure, charging every executed child and the stated local overhead. Neither this inequality nor small interface width has been proved universally available.

## The remaining proof obligation

**Conjecture 11.2 (Universal affordable acquisition or contraction).** In the manuscript's authenticated state domain, a fixed uniform deterministic procedure must find, on every relevant satisfiable unfinished residual, a verified witness, an exact affordable terminal, or a sound witness-liftable reduction with strictly decreasing polynomially bounded global credit. All discovery, failed probes, preprocessing, compatibility, recursion, storage and reconstruction must fit fixed polynomial bounds in the original encoded input length.

**Theorem 11.3.** Conjecture 11.2 implies $P=NP$.

The conditional argument is to run the proposed witness finder with its hypothesized uniform polynomial clock and verify every returned source witness. Satisfiable inputs would yield a verified witness within that clock, and unsatisfiable inputs could not yield one. NP-completeness then supplies the class equality.

The universal acquisition or contraction conjecture is **not proved**. The repository therefore does not claim an unconditional proof of $P=NP$ or $P\ne NP$. In particular, inexpensive supplied interfaces, local correctness, successful finite tests, and restricted-model obstructions do not establish a uniform worst-case polynomial decision bound.

## Reproduce the computational audits

The [verification supplement](../verification/README.md) includes all three original Python audit programs, their expected results, scope limitations, and SHA-256 checksums. Each uploaded file matches the original manuscript source package. All three audits were rerun successfully on November 26, 2026.

```bash
git clone https://github.com/j15marti/pvsnp.git
cd pvsnp/verification
python3 forest_new_audit.py
python3 algebraic_interface_audit.py
python3 hybrid_rank_audit.py
```

Python 3.10 or later is sufficient; no third-party packages are required. Keep assertions enabled. Each program generates its adjacent JSON results.

## Verification and research directions

The manuscript reports targeted finite audits, including 13,056 line-graph identities, 7,620 exhaustive-reference local extension queries, 292,756 algebraic interface-table comparisons, and 251,955 mixed 2-CNF/affine comparisons. These are reported computational controls, not independent peer review or a substitute for the missing universal theorem.

The research priorities are exact contextual compatibility, polynomial acquisition of algebraic interfaces, shared-hub and forest contractions, and a universal progress or obstruction theorem. Arithmetic complexity and formal polynomial identity techniques are useful analogies, but formal polynomial computation and Boolean decision computation are distinct; an arithmetic separation alone does not settle P versus NP.

See the manuscript for the detailed theorem hypotheses, counterexamples, proofs, citations and audit limitations. Mathematical criticism and independent verification are welcome.


### 2026-12-02 23:01 UTC — SCF-1
[Signed Causal-Flow Certificates for Quantified Boolean Games](../documents/signed_causal_flow_2026-12-02_230130Z/manuscript.tex) (LaTeX source; independently reviewed proof not yet available; no PDF claimed). A signed affine bank with root normalization, conditional universal-prefix balance and clause support certifies a winning QBF strategy; exact Gram verification is polynomial in the explicit certificate size. Compact admission remains open; the restricted counting bound does not imply unrestricted separation. P versus NP remains open. [Pinned research report](https://github.com/j15marti/pnp/blob/fb081a58ca8f7e4e04658bc6419e07e0bb3f44e6/research/agents/nonrelativizing/2026-12-02_230130Z_SYNTHESIS_SIGNED_CAUSAL_FLOW.md).


### CSC-1: Causal support-cover obstruction (2026-12-03 UTC)
[Scoped theorem, LaTeX](../documents/causal_support_cover_2026-12-03_005736Z/manuscript.tex): explicit true two-block inner-product game requires exactly 2^m support-respecting affine atoms even with signed coefficients; weighted approximate flow cannot bypass missing universal addresses. Linear-size nonlinear strategy escapes; general graph support verification is coNP-complete. Independent reconstruction pending; P vs NP OPEN.


### CRS-1 (2026-12-03): Causal row-span synthesis without joint counting
[Scoped LaTeX result](../documents/causal_row_span_2026-12-03_0301Z/manuscript.tex) and [research report](https://github.com/j15marti/pnp/blob/f7925a453a3eb2af574d4f22c00dbbb89bad8eb6/research/agents/nonrelativizing/2026-12-03_0301Z_SYNTHESIS_CAUSAL_ROW_SPAN.md). Individually logarithmic-width factor atoms admit randomized row-span testing without joint-width constraints, and deterministic paid row-basis synthesis under marked P=NP. Universal compact dictionary admission remains open. No P-vs-NP resolution, no unrestricted resource crossing; independent review pending.


### PMC-1 (2026-12-03 UTC): Local prefix-marginal circuit certificates
[Scoped LaTeX manuscript](https://github.com/j15marti/pvsnp/blob/3194ab7e97ef67c9612d32ab77cae70877601a0d/documents/prefix_marginal_circuits_2026-12-03_0459Z/manuscript.tex). One ordinary SAT miter verifies local signed prefix conservation and terminal support; polynomial-size admission at arbitrary depth is equivalent to PSPACE ⊆ P/poly, and under P=NP to P=PSPACE. Fixed-depth conditional admission does not yield a common exponent. P vs NP OPEN; independent review pending.


### UAG-1 (2026-12-03 UTC): Universal answer games and quantitative prefix admission
[Scoped LaTeX proof](../documents/universal_answer_game_2026-12-03_0558Z/manuscript.tex) · [Pinned research report](https://github.com/j15marti/pnp/commit/b114f864db4114fa5c28cfbd5dce6da22d028d40) · [Executed checker](https://github.com/j15marti/pnp/commit/37cbe2aa554b8fbfbca569cf105b39fdbc240b04).

A single true near-linear-size QBF forces its answer bit to evaluate every encoded QBF of a fixed capacity. Fixed-depth templates use at most k+3 blocks and near-linear size for fixed k; arbitrary-depth templates also have near-linear source size. One exact prefix-circuit evaluation recovers the full decision function. A reverse admission bound uses at most a linear number of residual decision circuits. Source expansion of a hard family, uniform acquisition and simultaneous low-space caps are still charged and open; no absolute general-circuit lower bound or P-vs-NP resolution. 2,120 small games, 4,240 paired-schedule comparisons, 400 block-shift comparisons, 27,998 routing checks, zero discrepancies. Independent review pending; source-only LaTeX.


### BIC-1 (2026-12-03 UTC): Boolean inductive certificates and common-exponent admission
[Scoped LaTeX proof](../documents/boolean_invariant_certificates_2026-12-03_0654Z/manuscript.tex) · [Pinned research report](https://github.com/j15marti/pnp/commit/3adc098ebd9c6d185a85d5334267d3a1e6986594) · [Executed checker](https://github.com/j15marti/pnp/commit/b869ccce9e62d9042ed6da5d2ec76f37a1c89746) · [Scoped registry entry](https://github.com/j15marti/pnp/commit/a52c36342afc23f18a5a03d8dfe2473aa568c88c).

One-bit inductive winning regions certify either QBF outcome with one ordinary SAT counterexample query. For padded indexed CNF/DNF, a single residual decision-circuit copy suffices for the reverse transfer, removing UAG-1's linear replication overhead for this weaker certificate. Under marked fixed-p P=NP, charged bounded admission and budget doubling equate common fixed-depth circuit, certificate and uniform time exponents (constants may depend on k). A trivial escape root can have a constant-gate invariant even though exact all-prefix labels encode an arbitrary hard subgame. Common admission and compatible sublinear workspace remain OPEN; no actual forbidden-region crossing or P-vs-NP resolution. Finite tests: 16,384 candidate checks, 2,048 constructed certificates, 30,720 residual substitutions, 2,048 escape controls, 2,544 peer replay checks; zero discrepancies. Independent review pending; source-only LaTeX.


### MHT-1 (2026-12-03): Matched circuit hardness at fixed quantifier depth
[Scoped LaTeX manuscript](../documents/matched_hard_table_2026-12-03_0857Z/manuscript.tex) | [Research report](https://github.com/j15marti/pnp/blob/47acb52c88d82950b641a17dae77b373b5f78fa8/research/agents/nonrelativizing/2026-12-03_0857Z_SYNTHESIS_MATCHED_HARD_TABLE.md) | [Registry](https://github.com/j15marti/pnp/commit/304dc6693a8ac2dda4e20405557152d464eeeef6).
For every fixed integer h>=1 a canonical hard-table family has matched ordinary circuit exponent b(h)=h and a true six-block forced-answer QBF of explicit source length n^(h+o(1)). This establishes the hardness side of a doubling squeeze, while exposing that explicitly constructing the hardness-2h source itself consumes n^(2h+o(1)) time. Conditional P=NP acquisition is polynomial in expanded source length, not additive in h. No unrestricted forbidden-region entry or separation; P versus NP OPEN. Independent review pending; LaTeX source only.


### CBH-1: Canonical boundary hardness (2026-12-03)

[LaTeX manuscript](../documents/canonical_boundary_hardness_2026-12-03_0956Z/manuscript.tex) | [Research report](https://github.com/j15marti/pnp/commit/9230b5dbe3170b2181d20f0a8284532a7561fbce) | [Executed checker](https://github.com/j15marti/pnp/commit/2503fe22f8c3a3fc15c6516f56045864dbe835f2).

Scoped result: the lexicographically first truth table outside size-s ordinary circuits has size in (s,s+d], distance one from the easy class, and requires Omega(s) adaptive expected single-bit observations for exact threshold checking at L=Theta(s log s). This is not the robust-gap result, not a code-aware evaluator lower bound, and not an ordinary SAT/QSAT forbidden-region entry. P versus NP OPEN; independent review pending.


### SLC-1: Fixed universal Boolean skeleton and local-source clock barrier (2026-12-03)

[Scoped LaTeX manuscript](../documents/local_source_clock_2026-12-03_1100Z/manuscript.tex) | [Research report](https://github.com/j15marti/pnp/blob/f6ef501232268cbe8eb645417e9f5b5597f90821/research/agents/nonrelativizing/2026-12-03_1100Z_SYNTHESIS_LOCAL_SOURCE_CLOCK.md) | [Registry](https://github.com/j15marti/pnp/commit/bfd4e51ef3ac3467670b49d8e6e5de65da80fce9) | [Executed checker](https://github.com/j15marti/pnp/commit/7938729547d8b3b98d97fd246ee9af223e128031).

**Proved with scope, as a specialization of established bit-local hierarchy transfers.** One fixed universal length-indexed Boolean skeleton suffices: for every fixed expansion q>=2, a suitable fixed interpreter program and n active input pins give expanded N=n^(q+o(1)), succinct descriptor N0=soft-O(n), and a promise outside uniform deterministic o(n^q) time, even with the decoder code and unrestricted workspace. Consequently a common all-q bound soft-O(N0^a N^delta) requires delta>=1. Under marked fixed-p P=NP, the same-run paid-query envelope with non-call work A0, total query volume V, and maximum width W has T<=A0+K V W^(p-1); common expansion exponents must satisfy max(rho,gamma+(p-1)theta)>=1. This is not a new superlinear ordinary explicit SAT bound, nonuniform circuit-size bound, or lower bound for the canonical MHT evaluator. No unrestricted forbidden-region entry or barrier bypass; P versus NP OPEN. Independent review pending. Source-only LaTeX; toy checker is not an implementation of the full hierarchy reduction.


### RRC-1 — Exact rank-reset compilation (2026-12-03)
[LaTeX manuscript](../documents/rank_reset_2026-12-03_1300Z/manuscript.tex) | [Research report](https://github.com/j15marti/pnp/blob/ca26b25861ff47657ada07df4150f6d51a7382ec/research/agents/nonrelativizing/2026-12-03_1300Z_SYNTHESIS_RANK_RESET.md) | [Scoped registry update](https://github.com/j15marti/pnp/commit/95dbb0c592e1b62cce33d98a823ab0105a78a24c).
Exact SAT-miter acquisition of GF(2) cut bases and whole-block quantification by basis columns permit a common-exponent compiler under marked P=NP **on the persistent low-rank semantic promise only**. An unconditional selector family refutes universal persistence: all source ranks <=2m, but one existential block makes both residual polarities rank 2^m at the fixed block boundary. Ordinary residual/root complexity is small. No unrestricted time-space crossing, no separation, independent review pending. P vs NP OPEN.

**BHR-1 extension (same manuscript):** Under marked P=NP, if cheap exact ordinary-circuit residual endpoints of encoded size at most B occur with gaps at most a fixed d, a paid at-most-(d+3)-block equivalence verifier and greedy endpoint selection yield uniform time (N+B)^{c(p,d)}, independent of k. Intermediate rank and circuit size may be large. Universal bounded-gap admission and simultaneous sublinear space remain OPEN. [Extended proof](https://github.com/j15marti/pnp/commit/8a1bd0f47e561ed116c55e6ccee9280b82443eaa).


### FCP-1: Forced checkpoint plateaus (2026-12-03)
[Scoped LaTeX manuscript](../documents/forced_checkpoint_plateau_2026-12-03_1355Z/manuscript.tex) | [proof/report](https://github.com/j15marti/pnp/blob/80eebda80f3f57159d8fe8e8fd9217c68f85ae22/research/agents/nonrelativizing/2026-12-03_1355Z_SYNTHESIS_FORCED_CHECKPOINT_PLATEAU.md) | [checker](https://github.com/j15marti/pnp/blob/5b0cce7c75d90dba7eff1da5c59c1d2290e4537d/research/agents/nonrelativizing/2026-12-03_1355Z_SYNTHESIS_FORCED_CHECKPOINT_PLATEAU_check.js). An always-true ordinary quantified game with nonvacuous alternating guard pairs forces every bounded-block-gap exact residual chain or one-sided causal checkpoint bank to contain an output computing an arbitrary supplied open-QBF truth function. Universal common-exponent admission is equivalent to common-exponent open-QBF circuits; at arbitrary depth the polynomial-cap assertion is equivalent to PSPACE subset P/poly, and under marked P=NP to P=PSPACE. These are scoped representation statements; no separation, no unrestricted forbidden-region crossing, no free acquisition or sublinear-space implication. Independent review pending; LaTeX source only.


### CAD-1: Causal affine module deletion and root-rewrite admission (2026-12-03)
[Scoped LaTeX manuscript](../documents/causal_affine_deletion_2026-12-03_1454Z/manuscript.tex) | [Proof/report](https://github.com/j15marti/pnp/blob/2b0858400f5fd77a6f3edbe342965bca4219251c/research/agents/nonrelativizing/2026-12-03_1454Z_SYNTHESIS_CAUSAL_AFFINE_DELETION.md) | [Checker](https://github.com/j15marti/pnp/commit/2df128067240f4a8d2938fa6843a135b8df3ac25) | [Registry](https://github.com/j15marti/pnp/commit/3a695482e10ebfc72ed2100b0acc750189d964ff). An explicit affine module is deletable in every arbitrary Boolean core context with fixed interleaved prefix iff its RHS and contribution columns lie in the appropriate suffix span of private existential columns. Core existential policy values release at the last preceding core universal, not their actual move. Exact reverse-basis test uses no strategy synthesis and has charged polynomial time and small scratch space for low row dimension. Separately, unrestricted safety of deleting one unit conjunct is co-D_k-complete at fixed depth and PSPACE-complete at arbitrary depth (circuit matrices). Complete fixed-PH polynomial certificate admission of all safe deletions implies PSPACE=PH; selective sound rewrites need not solve this recognition problem. 1,868 affine models, 94,254 context comparisons, 1,024 selector comparisons, no discrepancies. No unrestricted forbidden-region crossing or separation; independent review pending. LaTeX source only.


### NCD-1: Nonlinear causal module deletion (2026-12-03 15:55 UTC)
[Manuscript](../documents/nonlinear_causal_deletion_2026-12-03_1555Z/manuscript.tex) | [Research proof](https://github.com/j15marti/pnp/blob/37dc3aac0cb4fcb6b236554262786a506b716cfc/research/agents/nonrelativizing/2026-12-03_1555Z_SYNTHESIS_NONLINEAR_CAUSAL_DELETION.md) | [Checker](https://github.com/j15marti/pnp/blob/2ad77c1cd3b6d9e7ac3c3039edf5987312cb9b54/research/agents/nonrelativizing/2026-12-03_1555Z_SYNTHESIS_NONLINEAR_CAUSAL_DELETION_check.js).
For modules linear in private existential bits with arbitrary nonlinear Boolean right-hand side, contextual deletion is equivalent to causal derivative membership in suffix column spans, or to the latest-release criterion on canonical ANF coefficients. Explicit sparse ANF admits an unconditional polynomial checker; arbitrary circuit RHS admits one near-linear encoded SAT miter, with all solver costs charged. 8,652 finite models; 614,980 context comparisons and 63,250 ANF coefficient checks, no discrepancies. Scoped rule only, no universal coverage, simultaneous unrestricted space guarantee, or barrier bypass. P vs NP OPEN.


### 2026-12-03: Causal direction matroids (CDM-1, scoped result)
[LaTeX manuscript](../documents/causal_direction_matroid_2026-12-03_1756Z/manuscript.tex) | [Research report](https://github.com/j15marti/pnp/blob/466dd4a0c669dde7e0347755fd2ebf8453397e81/research/agents/nonrelativizing/2026-12-03_1756Z_SYNTHESIS_DIRECTION_MATROID.md). For isolated causal linear-response games with a fixed binary direction palette, independent directions admit one/two-history failure certificates; any dependent palette is PSPACE-complete at arbitrary depth, even with nonzero columns, constant target and full pointwise rank. Terminal quotient by a fixed private final span is an exact selective contraction. This extends CRD-1 by reducing any minimal binary dependence to a three-direction quotient. No ordinary P vs NP resolution, fixed-depth lower-bound transfer, or simultaneous unrestricted resource crossing. Independent review pending.


### 2026-12-04: Actual-path witness programs (APW-1, scoped result)
[LaTeX manuscript](../documents/actual_path_witness_2026-12-04_1700Z/manuscript.tex) | [Proof and dependency ledger](https://github.com/j15marti/pnp/commit/9052ee1c76f707eb8d56c87e651ce60e9850ddba) | [Executed checker](https://github.com/j15marti/pnp/commit/047666da3a276300dc6dc01a761bc234016d656e). A four-block ordinary quantified-circuit audit checks a total restricted SAT oracle using succinct per-call witness programs and an indexed clause decoder. The restricted and ordinary transcripts coincide iff every affirmative call on the actual ordinary trajectory has an admitted program; no off-path coverage required. Missing coverage can silently change the output. All template, decoder, acquisition and fixed-PH simulation costs are charged; the conditional subcritical clock inequality is gamma*q_r<1 with actual coverage and ordinary clock transfer, not derived from P=NP. No unrestricted crossing or separation. Independent review pending.

### HGD-1 (2026-12-04): halting-guarded proof-length audit
[Research note](../documents/halting_guarded_diagonal_2026-12-04_1753Z/manuscript.tex) | [Checked derivation and ledger](https://github.com/j15marti/pnp/commit/d4c9240a440a88a5830515fe33daa8fccf3d295a). Fixed sound F: a uniformly generated all-true family is provable iff its indexed machine halts, with shortest proof at least the halting time. A finite cap restores individual provability but not cheap proof acquisition. Classical diagonal/speedup adaptation, not a P vs NP resolution. No same-F sub-L upper bound derived from P=NP; no unrestricted resource crossing.

### December 4, 2026: Certified shortcut floor (CSF-1/2)
[Scoped manuscript](../documents/certified_shortcut_floor_2026-12-04_2057Z/manuscript.tex) and [checked research log](https://github.com/j15marti/pnp/commit/8629de8433a01ca66c05ac8f12bbeeb119aa9f3e). For a succinct arithmetic family with same-theory proof length exceeding an exponential in its parameter, an internally sound verifier must have exponentially large combined explicit witness and physical accepting time under feasible concrete trace formalization. Under P=NP, choosing a sound finite extension with one correct SAT implementation's correctness axiom before its own diagonal supplies polynomial explicit UNSAT proof generation, not binary-cap contraction or a proof in a preassigned theory. Restricted result; no P vs NP separation, unrestricted lower-bound transfer or forbidden-region entry.

### Binary-cap proof existence and diagonal shortcut speedup (2026-12-04)
[Manuscript](https://github.com/j15marti/pvsnp/blob/3965bcf54a511e21b540abe3ff8f9350f1517066/documents/binary_cap_speedup_2026-12-04_2105Z/manuscript.tex) | [research report](https://github.com/j15marti/pnp/commit/1fe0c946530f00be80233836b56366aa2ef4f80c). A fixed augmented sound proof relation retaining all ordinary F proofs and the same theorem set has NEXP-complete binary-cap proof existence on true F-provable statements, and exponential proof speedup over F. Under P=NP, universal fixed-PH polynomial local certificates for this relation are impossible. This is a scoped counterexample to generic localization/simulation, not hardness of ordinary PA or a P vs NP resolution. Same-system reflection remains open.


### Addressed implication paths (December 4, 2026 Pacific)
[IPC-1/2 manuscript](../documents/implication_path_certificates_2026-12-05_0202Z/manuscript.tex) and [research proof](https://github.com/j15marti/pnp/blob/ffd7b079545cdcf5f3a3804ac4f4d984ae285955/research/agents/nonrelativizing/2026-12-05_0202Z_SYNTHESIS_IMPLICATION_PATH_CERTIFICATES.md): width-two circuit-indexed residuals admit short addressed negative witnesses, merging component and path challenges without materializing a clause dictionary. Unshared coNP-complete and shared existential boundary Sigma2-complete in the indexed-source model. Conditional paid transcript admission improves specified conservative bounds, but authenticated history coverage and same-system reflection remain open. P vs NP unresolved.

### M49-RFG: robust affine-fiber strategy gap (December 5, 2026)
[Proof and audit](https://github.com/j15marti/pnp/blob/f002cb9f141d27f5ab6171e36ddac6114d0c21bd/research/agents/nonrelativizing/2026-12-05_SYNTHESIS_ROBUST_FIBER_GAP.md) | [finite checker](https://github.com/j15marti/pnp/commit/4aa22892c2df5a166b81d043bf67a0002c05e701) | [Toeplitz checks](https://github.com/j15marti/pnp/commit/63fb18c32e09e8407134d22dec151e3e59ec6c26). AFD/FWD extension: bounded-AND joint pair-product approximation has sharp 3/4 ceiling below full product count; explicit affine-rank design with binary Toeplitz pairwise challenges provides constant-gap optimal-strategy complexity under a dense-refutation promise. Mandatory successful fallback yields scoped temporal recovery and CM inequalities. Rare counterexamples refute free amplification; the total game's root remains constant, physical service and subcritical acquisition remain unproved. P versus NP OPEN.
