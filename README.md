# P versus NP: Exact Interfaces and Charged Computation

## Recovering a positive census and a successful tape

[Proof](latex/census_recovery.tex) · [PDF](latex/census_recovery.pdf) · [References](latex/census_recovery.bib) · [Checks](research/check_census_recovery.py). For sparse OTR-5 and GCR-7, the existence of a sufficient batch of one-sided unary tests with a polynomial-time count estimate to constant error is equivalent to ZPP = NP. Deterministic tape recovery given the count is equivalent to P = NP. With polynomially many monotone reports the optimal worst-case relative tolerance for lost positives is Θ(log m / m) for m source bits. A separate list decoder needs only an inverse-polynomial fraction of the informative layer. A larger batch then recovers an actual source tape. Deterministically producing the initial reports in general remains open. No class separation or collapse is asserted.

## U3957. Overlapping subset tests and the terminal decision

[Proof](research/subset_terminal.md). Almost every middle-layer product needs Ω(n/log n) additional ANDs after any polynomial library. Every term has a private accepting input, yet existential aggregation admits a linear circuit.

## U3956. Repeated one-bit tests on shared data

[Proof](research/shared_quadratic_tests.md). Counts arbitrary continuations after shared preprocessing, proves an adaptive lower bound and bounds the single variable-mask circuit within an additive n−1 ANDs. The fixed-mask family saturates at a quadratic library.

## U3955. Discovering hidden linear structure in witness tests

[Proof](research/affine_discovery.md) · [Checks](research/check_affine_discovery.py). A logarithmic-dimensional quotient can be recovered deterministically under promise. Recognizing the promise for explicit circuits is coNP-complete even with an obvious witness.

## Case C, universal random tapes and ordered repairs

[Proof](latex/repair_histories.tex) · [PDF](latex/repair_histories.pdf) · [References](latex/repair_histories.bib) · [Finite checks](research/check_repair_histories.py). For sparse local-label OTR-5 with GCR-7, universal performance of every optimal polynomially scored record is equivalent to NP having a tally NP oracle sufficient for deterministic polynomial time, or equivalently to NP ⊆ P/poly together with PH = Θ₂ᴾ. Under RP = NP this characterizes when a polynomial list of recognizable tape sets can isolate an entirely universal set. If PH ≠ Θ₂ᴾ, one adversarial history forces repeated verified repairs and one final common miss across overlapping tests, despite retention of all earlier witnesses. A linear comparator produces exponential matrix rank. Neither Case C nor a class separation is established.

## One-bit decision in locally labeled OTR-5

[U3953–U3954](research/otr5_flat.md) · [Checks](research/check_otr5_flat.py). Near-linear nonlinear cost in independent pins with a matching easy algorithm. Separate counterexample to the earlier infix reduction.

## Unique-witness Fourier evaluation through shared feedback

[U3946–U3952, LaTeX](latex/unique_fourier_feedback.tex) · [PDF](latex/unique_fourier_feedback.pdf) · [Bibliography](latex/unique_fourier_feedback.bib) · [Checks](research/check_unique_fourier_feedback.py). Four-way subspace branching discovers the minimum local feedback rank in poly(M)4^ℓ time. Feedback-conditioned syndrome trellises give charged exact counting and witness recovery in poly(M)2^(s+2ℓ) on the zero-or-one promise, with a sharper active-width bound. Genuine quadratic local residual cosets are invariant under exact individual refactorizations. Parity moments force degree excess and the sharp s≥m bound for m independent restored products; excess one permits at most one shared nonlinear product in a total unique restoration. Affine hash restrictions do not improve the retained joint budget, and standard acyclic gate transcripts retain high feedback rank. No all-input compiler, RP=NP proof, or barrier bypass is claimed.

## Exact SAT Fourier evaluation and modular counting

[U3941–U3945, LaTeX](latex/uniform_fourier_evaluation.tex) · [PDF](latex/uniform_fourier_evaluation.pdf) · [Checks](research/check_uniform_fourier_evaluation.py). Exact evaluation over fixed characteristic is equivalent to modular counting; sufficiently many varying primes give the exact #P counting collapse. One nonzero field point supports verified prefix recovery, and the sharp success scale is (1−1/s)^n. Unique-witness bounded-error evaluation is equivalent to RP=NP. The black-box existence-query obstruction is not an explicit-formula lower bound. Unrestricted uniform evaluation remains open.

## Lossless erasure shields and one-bit witness pruning

[U3937–U3940, LaTeX](latex/erasure_shield_pruning.tex) · [PDF](latex/erasure_shield_pruning.pdf) · [Checks](research/check_erasure_shield_pruning.py). Every lossless affine restriction of a systematic affine extension retains exactly the original optimal AND complexity. A short-seed Hankel matrix shields a polynomial menu of cuts with near-minimal raw redundancy. A native OTR-5 frame can prune arbitrary verifier pathways by toggling one physical bit at unchanged length and witness positions. The necessary same-domain computational gap remains open; total fallback has the stated NP/coNP and AM consequences. No separation is claimed.

## Logarithmic leverage and the affine mask reserve

[U3932–U3936, LaTeX](latex/logarithmic_leverage.tex) · [PDF](latex/logarithmic_leverage.pdf) · [Finite checks](research/check_logarithmic_leverage.py). A two-control rectangular bank forces hd additional AND gates from h+d raw pins at success above 3/4. An all-witness affine-mask capacity obstruction rules out fitting that bank into the proposed OTR-5 physical shrinkage; a pruned-selector version is also proved. Exact semantic gate-span elimination and stable/high-leverage controls isolate the missing internal contraction. Only omega(log² N) active stages in a log³ N window would suffice for a superpolynomial bound. Neither such a sequence nor RP versus NP is established.

## Internal elimination for addressed OTR-5 selections

[Proof (PDF)](latex/addressed_contraction.pdf) · [LaTeX](latex/addressed_contraction.tex) · [Finite checks](research/check_dense.py). A fixed sparse layout with a GCR-7 control forces nearly N additional binary AND gates for addressed recovery at half success. A matching lookup construction limits this contraction to linear cost. The earlier pair bound improves from m−5 to the sharp m−3. RP versus NP remains open.

## Same-length OTR-5 activation and restoration

[Proof](research/otr5_activation.md) · [Checks](research/check_otr5_activation.py). Switching m reserved pairs costs between m−5 and m extra AND gates at half success. Both lengths stay fixed. The matching upper bound limits recursive contraction.

## Overlapping subset products in one circuit

[Proof](research/otr5_subset.md) · [Checks](research/check_otr5_subset.py). Two-control search admits simultaneous elimination of M−5 AND gates at half success. The note compares raw data length, explicit sparse OTR-5 length and a succinct selector.

## OTR-5 and GCR-7 with shared routed products

[U3930–U3931, LaTeX](latex/routed_contraction.tex) · [PDF](latex/routed_contraction.pdf) · [Finite checks](research/check_routed_contraction.py). For a two-control cycle with m edges, extracting a solver for every core input saves at least m−23 AND gates at half success in the distributional circuit model. The paper separates sampling costs from data gates and proves a ceiling for cheap witness repair. The multiplicative contraction and RP versus NP remain open.

## Certifying a missing output with few likely prover replies

[U3926–U3929, LaTeX](latex/missing_outputs_reply_entropy.tex) · [PDF](latex/missing_outputs_reply_entropy.pdf) · [References](latex/missing_outputs_reply_entropy.bib) · [Exact checks](research/check_reply_entropy.py). In a public-coin game, a list of m reply strings or causal circuits suffices to estimate the best legal acceptance probability in polynomial replay time times 2^{O(log³(2m))}. The proof uses optimal stopping and charges the cost of choosing replies. It gives a certificate bound in terms of the entropy of replies on accepting runs. Two oracle models separate RP from NP and disagree on compact certification. **The P versus NP implication is conditional.** A sufficiently fast, low-entropy protocol certifying a missing output remains open.

## Budget-separated self-exclusion and terminal certificates

[LaTeX proof note](latex/budget_separated_self_exclusion_2026-12-26.tex) · [References](latex/budget_separated_self_exclusion_2026-12-26.bib). For every fixed polynomial clock, an explicit unique witness on one unary input defeats all logarithmically short programs at that clock, unconditionally. A budget-preserving ordinary-SAT encoding and universal witness decoder would transfer this diagonal and separate P from NP; that reduction is open. The single-common-SAT-instance condition is equivalent to P ≠ NP, and its existence search is in FP with an NP oracle for each fixed clock. Under P = NP, even deliberately failing candidates on trivial uniquely satisfiable formulas cannot all admit terminal-event certificates at a fixed verification exponent independent of the clock; a nonuniform circuit analogue is proved. These are certificate obstructions, not lower bounds for unrestricted SAT search. No P versus NP separation is claimed.

## Case B: Sharp prediction thresholds for unique 3-SAT

[LaTeX manuscript](latex/Case_B_Prediction_Thresholds.tex). For fixed polynomial coverage, the common-outlier prediction property above the square-root logarithmic threshold is equivalent to RP ≠ NP. With unrestricted abstention, a universal inverse-polynomial prediction guarantee at score Ω((log V)^p), p ≥ 1, implies a randomized one-sided 3-SAT algorithm with time 2^{O(n^{1/(2p)})}, plus polynomial input processing. Matching prediction bounds for the specified constant-depth circuit model do not transfer to unrestricted solvers. The general lower bound and P versus NP remain open.

## Alternating compression and amplification of SAT search

[U3921–U3925, LaTeX](latex/alternating_compression_amplification_2026-12-26.tex) · [PDF](latex/alternating_compression_amplification_2026-12-26.pdf) · [References](latex/alternating_compression_amplification_2026-12-26.bib) · [Finite checks](research/check_alternating_compression_amplification.py). For any fixed 0 &lt; γ &lt; 1, compressed history retains O(N^γ) bits for deterministic programs or O(N^γ log N) bits with a charged random tape bank. Reaching low mass at arbitrarily large horizons for every fixed polynomial clock characterizes P ≠ NP, or RP ≠ NP in the randomized version. If contraction stalls, short-program enumeration or sampling gives uniform coverage without sampling from the conditional survivor distribution. Unconditional all-weight contraction is proved for sublinear bit access only. Replay and source-free witness-recovery counting delimit compression. The all-polynomial same-horizon forcing step remains open.

## Two-port feedback and dense witness search

[U3917–U3920](research/dense_cut.md) · [Checks](research/check_dense_cut.py). Two ports suffice to preserve arbitrary witnesses even with distant paired offsets. With fewer than 2^h failed choices among 2^(h^a) for fixed a ≥ 2, one deterministic full solver for all promised descriptions is equivalent to easy PromiseRP. Fixed total families instead characterize deterministic solution of TFZPP. Polynomial-size nonuniform circuits suffice for the dense promise. No separation is claimed.

## Cyclic feedback and shared offsets

[U3911–U3916](research/cyclic_offsets.md) · [Checks](research/check_cyclic_offsets.py). For explicit scalar tables, extension at every independent offset forces a unique polynomially computable solution by a linear change of variables and acyclic evaluation. The fraction of missing offsets has a sharp gap above zero. Paired external controls give a coNP-complete ring audit. Pairing feedback ports permits arbitrary verifier logic with four-port tables, preserving the number of logical witnesses. The resulting total-search equivalences do not separate complexity classes.

## When an audit reduction must generate hitting tapes

[U3909–U3910](research/bank_alignment.md). A legal length-aligned SAT-tag audit reduction at the specified parameter is equivalent to constructing hitting tapes for the embedded machine. A separate easy length class can make the global audit NP-complete without constructing tapes for the hard lengths.

## Addresses chosen by witnesses and earlier answers

[U3904–U3908](research/feedback_addresses.md) · [Checks](research/check_feedback_addresses.py). For t successive lookups with r-bit addresses, the adaptive cost above the coded core is between tr−1 and tr. Independent cores contribute a product of fixed-witness coverage probabilities to a randomized bound. Static shared-circuit and checkpoint bounds hold on the same input law. An explicit acyclic network still permits polynomial evaluation after core search.

## Selecting hidden rows adaptively

[U3900–U3903](research/addressed_rows.md) · [Checks](research/check_addressed_rows.py). A core witness bit controls every addressed target. Independent address tests have an exact static success curve and cost n(n−1) ANDs above unrestricted core search. Adaptive control and nonlinear work require n log₂ n up to lower-order terms even for inverse-polynomial success. A common-input memory bound coexists with polynomial address decoding.

## Hidden compatibility and shared products

[U3895–U3899](research/hidden_compatibility.md) · [Checks](research/check_hidden_compatibility.py). Hidden row edits add exactly k(k−1) deterministic ANDs to three-choice search and decision even under one shared control. Overlapping the edits with mask products saves exactly one gate per identification. On independent-control matching tests the optimal average success has an exact extremal formula and constant success requires k(k−1)−O(k) static ANDs. Polynomial preprocessing remains possible.

## Witness-selected columns and several checkpoints

[U3890–U3894](research/multicut_mask.md) · [Checks](research/check_multicut_mask.py). Two opposite replays count interleaved data and polarity reads once across cuts. Independent blocks admit polynomial enumeration. Adding compatibility edges gives an NP-complete family with an exact mask increment of k(2t−log₂ t) ANDs above one-hot core search at live success above half. The unrestricted core cost remains open.

## Delayed information and early clique answers

[U3885–U3889](research/delayed_mask.md) · [Checks](research/check_delayed_mask.py). Exact restart cost with early coordinate probes reduces to asymmetric covering. An unknown column restores the full 2t data bits at exact correctness with no rereads. With random edge polarities, a joint deficit of d bits bounds success by 2^(-d/2) for all-one controls. A single input distribution also tests adaptive nonlinear work and memory. These tests admit polynomial solvers.

## Live random inputs and adaptive execution

[U3881–U3884](research/live_tape.md) · [Checks](research/check_live_tape.py). For U3880 the optimal live-tape success is 2^(-d), compared with (3/4)^d for mixtures. Each binary branch now costs one in the adaptive estimate. The exposed frame retains its exact quadratic increment at success above one half. The fixed test costs 2t ANDs for certainty on a raw graph with Θ(t²) pins.

## Compressed edge edits and one requested column

[U3876–U3880](research/compressed_edits.md) · [Checks](research/check_compressed_edits.py). A 4t-bit bank generates 2t² independent edit products. Exposure and simultaneous masks force the quadratic increment. A single requested test column admits a shift shortcut. On a fixed two-evaluation test the optimal randomized mixture succeeds with probability (3/4)^d at deficit d.

## Clique masks with shared edit controls

[U3872–U3875](research/mask_edits.md) · [Checks](research/check_mask_edits.py). With 32 controls and the original mask alone, the extra AND cost lies between 2ℓ²−1 and 2ℓ². One shared bit suffices for the exact 2ℓ² decision increment. The note also gives a randomized circuit transformation and tight literal acquisition on one YES input.

## Removing many gates with one selector

[U3868–U3871](research/routed_clique.md) · [Checks](research/check_routed_clique.py). One address bit forces 2k−1 removable gates for ordinary clique masks while leaving the entire old graph free. The original coupled frame has an exact decision overhead of two ANDs per cell.

## Composition with a shared selector

[U3864–U3867](research/shared_selector.md) · [Checks](research/check_shared_selector.py). Exact Walsh granularity for disjoint composition and field masks sharing one selector. Symbolic recovery is efficient for logarithmic blocks. The note bounds repeated pivot charges, tests local oracle gates and sharpens two-sided transfer for independent rows.

## Keeping the whole verifier after gate deletion

[U3859–U3863](research/deep_leaf.md) · [Checks](research/check_deep_leaf.py). A symbolic deletion path adds c+n ANDs to the full parity-request decision cost and 2c+1 to core witness cost in the one-coefficient field layout. A two-sided counterexample, a witness-hull formula and a fully sensitive tagged input delimit the result.

## What the last bank bit forces

[U3855–U3858](research/last_bank.md) · [Checks](research/check_last_bank.py). Stopping one pivot early charges control dependence in a one-bit decision. Two explicit equal-rank layouts separate in cost. Conditioning on the requested parity gives a tunable one-sided success loss.

## A one-bit decision with removable inputs

[U3851–U3854](research/scalar_query.md) · [Checks](research/check_scalar_query.py). A parity request changes the acceptance test of the feedback construction. Even with one decision bit, removing k independent rows of width c saves at least kc ANDs. The note treats overlapping rows, two-thirds success and a single YES input requiring every raw bank bit. The recurrence is additive in independent input dimensions.

## Witness restrictions, two-thirds success and row parities

[U3847–U3850](research/pattern_cost.md) · [Checks](research/check_pattern_cost.py). In the shared feedback construction, each independent affine restriction on appended witness bits costs exactly c+1 additional ANDs for n ≥ 4r. Larger banks give a bound for general pattern sets and a two-thirds randomized transfer. A separate bound survives one fixed parity per row.

## Several feedback controls on one pair of banks

[U3844–U3846](research/shared_feedback.md) · [Checks](research/check_shared_feedback.py). For full positions, jointly choosing r witness bits still costs at least rn ANDs beyond the core and one nc product matrix. A circuit within the strict gap c−n of this lower bound also solves every prescribed witness-bit request.

## Feedback with a witness chosen after the banks

[U3842–U3843](research/feedback_cost.md) · [Checks](research/check_feedback_cost.py). Active OTR-5 feedback forces an additional n ANDs beyond the nc products and core trace cost, even for a bank-dependent witness. Below nc+n gates a fixed circuit fails on some pair with at most three ones. Two can be insufficient. A randomized extension quantifies the loss under bounded error.

## Which rank survives redesign?

[U3840–U3841](research/restart_projection.md) · [Checks](research/check_restart_projection.js). Cancelling gates can fill every formal output dimension without changing a single answer. We characterize the minimum rank over equivalent designs and construct one deterministic YES input meeting both the circuit and memory tests when short continuations have compact branching programs and designated outputs follow a fixed order.

## Finding a common input without enumerating tapes

[U3838–U3839](research/tape_projection.md) · [Checks](research/check_tape_projection.js). For explicit circuits or a polynomial list of computation paths, a logarithmic rank deficit lets us construct one masked YES input with low aggregate success. If the deficit survives inclusion of coin wires, every tape fails on the listed paths. The proof also separates deterministic input construction from simultaneous memory bounds.

## Prediction with unrestricted low-degree computation

[Proof](research/otr5_degree.md) · [Controls](research/check_otr5_degree.py). Overlapping shifted products force conditional signal entropy on successful OTR-5 selections and a common outlier for degree-restricted tapes. An explicit polynomial implementation calibrates the limit.

## Missing shifts and adaptive success on one input

[U3835–U3837](research/hankel_space.md) · [Checks](research/check_hankel_space.js). A Hankel subspace bound improves the success exponent from roughly half the missing dimensions to nearly all of them. It gives a common masked input under joint AND and branch budgets. A separate cyclic Construction C algorithm exploits small circular bandwidth.

## Outer shifts and randomized witness generation

[U3832–U3834](research/masked_diagonals.md) · [Checks](research/check_masked_diagonals.js). The existing masked verifier exposes 2R−2+L−a independent bilinear forms. This increases the additive exact AND bound and gives a success-preserving randomized transfer. Separate bounds cover timeouts and zero-error adaptive controllers.

## When a parity test cannot be replaced by existence

[U3830–U3831](research/crossing_context.md) · [Checks](research/check_crossing_context.js). One unique-witness context exposes exponentially many false proposals for a menu of compressed crossing tests even after cancellation within each cut. The same instance can carry the masked verifier bounds. Direct verification remains polynomial.

## Fixed wiring and additive witness cost with full retention

[U3828–U3829](research/masked_verifier.md) · [Checks](research/check_masked_verifier.js). One feedback wiring per verifier length preserves every accepting witness exactly once for each auxiliary bank pair. Even redesigned XOR/AND circuits pay at least the original witness cost plus the bank length. An adaptive version combines operation and reread bounds on one execution. The overhead remains polynomial.

## Cyclic output-dependent swaps and one common YES instance

[U3826–U3827](research/shift_feedback.md) · [Checks](research/check_shift_feedback.js). Local nonlinear wiring gives NP-complete fixed-point search instances. A second moment gives positive YES density for every fixed feedback map. Counting completed outputs removes the switch penalty for restricted probe and circuit bounds. Full retention remains possible.

## Conflicting obligations on overlapping OTR-5 and GCR-5 inputs

[Proof](research/otr5_conflict.md) · [Checks](research/check_otr5_conflict.py). Each unit region costs one AND. Their union needs exactly m even for a single output bit. The slope bound also controls randomized prediction.

## Entropy of successive OTR-5 inputs

[Proof](research/otr5_innovation.md) · [Checks](research/check_otr5_innovation.py). Witness multiplicity and the direction of new input information determine a bound on joint success across correlated inputs. A repeated-seed calculation separates fresh information from reuse.

## Actual input rereads on successful witness computations

[U3824 and U3825](research/shift_traffic.md) · [Finite checks](research/check_shift_traffic.py). Adaptive input and output order are allowed. With small resumable state, a vector of witness-selected correlations forces repeated literal reads of one bank even with free access to the other. Both coupled GCR-7 and compact OTR-5 encode the test. Linear retention remains a polynomial escape.

## OTR-5 and GCR-5 overlapping inputs

[Exact sharing counterexample](research/otr5_overlap.md) · [Checks](research/check_otr5_overlap.py). Exponentially many independent specializations cost exactly as much as one on a linked family. Simultaneous affine readout requires exponential nonlinear cost.

## One signed OTR-5 family against all short controllers

[Characterization](research/otr5_common_orbit.md) · [Checks](research/check_otr5_common_orbit.py). A single formula and almost all polarity changes suffice to express the uniform RP separation target simultaneously for logarithmic-length programs. The required success bound remains open.

## OTR-5 and GCR-SAT-v5

[Approximate restoration](research/otr5_shift.md) · [Checks](research/check_otr5_shift.py). A Fourier bound allows exponentially many witness-selected permutations and a constant fraction of designated errors. Affine feedback still admits elimination. No separation.

## Generated universal OTR-5 circuits

[Proof and calibration](research/otr5_generated_portfolios.md). Arbitrary covering tapes characterize nonuniform advice. Efficiently sampling complete verified search circuits with inverse-polynomial probability characterizes RP = NP. Includes a sparse GCR-7 mask slice and its linear decision bound.

## OTR-5

[U3823, adaptive memory for the last selected position](research/otr5_last_position.md). A single varying output position suffices for a linear adaptive read-once memory bound in the number of variable digits. An indexed scan with rereads solves the restriction in logarithmic space.

[OTR-5, U3821 and U3822](research/OTR-5.tex) · [Finite checks](research/check_otr5.js) · [Earlier framed model U3820](research/OTR-5-framed.tex). Every five-bit window is a candidate. Local labels connect the selected positions. The direct signed-clause reduction preserves solution counts even at quadratic payload length. The note also gives a counterexample to unguarded infix selection.

## Adaptive access order and memory on a single satisfiable input

[U3818 and U3819](research/adaptive_reentry.md) · [Finite checks](research/check_adaptive_reentry.js). Matching across every balanced cut removes the fixed-order assumption for read-once table probes, even for witness search. After a quarter of the distinct pins have been read, a YES prefix needs linear resumable state or a linear set of pins that can be revisited across compatible completions. Those possible rereads need not occur together.

## Memory and access order for witness search

[U3815 through U3817](research/access_phases.md) · [Finite checks](research/check_access_phases.js). Two tables in one graph force a choice between retaining information and reading outside a prescribed schedule on a satisfiable input. The proof covers mask search with arbitrary answers on negative inputs. Adaptive ordering can defeat this particular construction. A separate parity argument gives exact full-family query depths at powers of four.

## Exact adaptive depth for deciding and returning a witness

[U3813 and U3814](research/odd_trace.md) · [Finite checks](research/check_odd_trace.js). Odd input counts give an exact extra question per cell for decision with the full witness on multipartite layouts, including an NP-complete one. Tight bounds on the full family rule out the proposed fractional growth for query depth alone. The cost of computing the answer after reading the graph remains open.

## Adaptive computation and input traffic on one coupled frame

[U3811 and U3812](research/robust_trace.md) · [Finite checks](research/check_robust_trace.js). Twin vertices preserve feasibility after any single cell edit. On one YES run with every product zero, adaptive elimination charges three operations per cell plus the parity-query depth of a remaining NP-complete clique problem. The same run requires a separate input-read budget. The explicit bounds fit a polynomial simulation of the algorithm, circuit, kernel and memory.

## Reusing matching inputs for an algorithm and its circuit

[U3808 through U3810](research/repeated_matching.md) · [Finite checks](research/check_repeated_matching.js). Repeated tests on the same matrices drive success to zero at the index minimum for polynomial-size solvers. One static YES input witnesses a joint bound for a program and its simulating circuit under explicit resource caps. Full disjoint GCR-7 masks have a higher exact minimum, attained in polynomial size on an infinite subsequence. No P versus NP separation follows.

## Selecting one feasible block with few negations

[U3805 through U3807](research/monotone_chain.md) · [Finite checks](research/check_monotone_chain.js). A common distribution of YES probes bounds randomized selection with arbitrary answers on NO. For 2^t matching blocks of side t³, one-hot selection requires exactly t NOTs without a size cap, yet exact selection at that count needs superpolynomial size. At t−1 NOTs even half success is impossible at polynomial size. Necessary bounds transfer to GCR-7 masks and five-bit OTR frames. The unrestricted matching task is in P.

## A common NO set for the algorithm and its circuit

[Proof](research/otr4_joint_decision.md) · [Finite checks](research/check_otr4_joint_decision.py). A paired OTR variant forces linear affine restrictions on accepting paths and linear AND count in sound decision circuits with nonempty acceptance. No witness output is required.

## The selector’s own marked outputs and an exact negation threshold

[U3801 through U3804](research/selection_chains.md) · [Finite checks](research/check_selection_chains.js). Opening random pairs forces linear negative support in the selector's marked outputs on some successful runs without appending a verifier. Matching faces give the exact NOT count at unrestricted size. A joined NP-complete half-clique family calibrates the uniform question at that count. Rao's matching bound separately extends verified coverage to partial recovery. No separation follows.

## Two versus three choices in half-clique search

[U3798 through U3800](research/choice_walk.md) · [Finite checks](research/check_choice_walk.js). Three choices per part suffice to encode matching with one edge per switch. Two choices need exponentially larger monotone encodings on a single matrix. Correlated tests force high choice entropy and give one graph for a catalogue of randomized candidates on which successful verification with small negative support is rare. Matching itself has polynomial algorithms.

## Half-clique search and low-rank changes to circuit wiring

[U3795 through U3797](research/rank_cuts.md) · [Finite checks](research/check_rank_cuts.js). On 2k vertices, a single exact YES selector needs at least 3 binom(k,2) − k binary ANDs even with arbitrary behavior on NO. A parity argument also bounds the rank needed to reduce depth. Exact counting can use either operand rank or an automatically discovered depth-one cut. A tractable 2-SAT restriction attains the same lower-bound guarantees.

## Arbitrary-order repair with witness-dependent selection

[Proof](research/otr4_pairs.md) · [Checks](research/check_otr4_pairs.py). The cumulative memory and checkpoint bounds survive solver-selected cliques, arbitrary indexed output order and any fixed error fraction below one quarter. Decision can bypass the responses.

## Disjoint nonlinear paths on ordinary half-clique instances

[U3792 through U3794](research/path_cuts.md) · [Finite checks](research/check_path_cuts.js). One polynomial-size family forces disjoint AND paths at several depths even when the solver chooses the core clique. A separate exact counting algorithm uses a supplied cut leaving at most one nonlinear layer. Paths can overlap across depths and polynomial-time extension given a core solution remains possible.

## Simultaneous cumulative memory and replay exclusions

[Proof](research/otr4_same_cut.md) · [Finite checks](research/check_otr4_same_cut.py). One sparse OTR-4-v2 family forces three resource inequalities on the same successful executions under ordered witness output. These bounds remain compatible with polynomial evaluation.

## Recursive history resource audit and exact table access

[Proof](research/otr4_table_access.md) · [Checks](research/check_otr4_table_access.py). A charged odd-weight table on a counter orbit costs exactly M−gcd(M,t)−1 ANDs for a proper t-step window, despite a small probe cost. No forbidden-region crossing.

## Predicting internal operands from the submitted answer

[U3790 and U3791](research/operand_prediction.md) · [Finite checks](research/check_operand_prediction.js). For a multibit coupled mask, even answer-dependent affine predictions with exponentially many listed corrections cover exponentially little successful probability at the stated cut. This counts correction patterns, which can coexist with polynomial computation. Concentrated signals alone do not justify gate deletion. The vector counterexample has sharp worst-input success 5/6 with one fewer AND.

## Recursive permutation prediction with earlier states supplied

[Proof](research/otr4_history.md) · [Checks](research/check_otr4_history.py). Sequential reconstruction forces exponential cost in varying data length even with free histories. Fixed tables also have exponential length, so this gives no class separation.

## Coupled masks and randomized directional errors

[U3788 and U3789](research/coupled_masks.md) · [Finite checks](research/check_coupled_masks.js). On a modified implicit clique verifier, two disjoint gate deletions charge nearly 2N binary ANDs in addition to core search at inverse-polynomial success. Exact selectors require nearly 2.5N total and 1.5N internal dimensions. Counting all colliding pairs gives a common-input error bound for mixtures, which can be exponentially small. All gate bounds are linear in raw data length apart from the separately accounted core. A control still admits polynomial extension given the core.

## Explicit synthesis and a multivalued directional guard

[U3786 and U3787](research/cyclic_synthesis.md) · [Finite checks](research/check_cyclic_synthesis.js). The cyclic task can require exponentially many cheap candidates or hidden-shift oracle queries even when an explicit polynomial-time algorithm extends any given core solution. A modified verifier on the same raw bits forces more than N independent nonlinear functions outside the compact answer for every exact selector, with arbitrary sharing and many legal outputs. The lower bound remains linear. Both constructions preserve polynomial-time extension given a core solution.

## One clique mask that determines its own forbidden edges

[U3783 through U3785](research/cyclic_mask.md) · [Finite checks](research/check_cyclic_mask.js). Every underlying solution extends, yet every large affine section of the joint data and answer space has small acceptance density. This yields an internal gate-rank bound, matching preparation rates for bounded candidates at constant success, and a polynomial-time map with full image on YES but no large affine right inverse. The single-circuit lower bound remains linear in the raw data length.

## Overlapping edge challenges and bounded sampling

[U3781 and U3782](research/shared_views.md) · [Finite checks](research/check_shared_views.js). Many linear views of one N-bit input share the same graph and initial vector. Even average batch success forces an additive N−o(N) ANDs above the underlying search cost at fixed success. Bounded trials implement the circuit sampler without reducing the target success. The generator's own work is separate and the rank charge remains at most N.

## Single-edge repairs from a supplied maximum clique

[U3779 and U3780](research/edge_repair.md) · [Finite checks](research/check_edge_repair.js). Each query deletes one hidden edge from the original graph. The last repair can encode SAT even with all earlier answers supplied. For robust filtered clique instances, a branch count transfers a mask solver to the underlying search at unchanged success with nearly a matrix worth of AND gates removed. The bound is additive and remains input-scale on the explicit example.

## Uniform repeated matrix construction and simultaneous clique witnesses

[U3777 and U3778](research/uniform_orbit.md) · [Finite checks](research/check_uniform_orbit.js). One uniform router gives joint control of all extracted blocks against bounded circuits. On a noncomplete YES graph even separate predictors can fail together on one input when asked for arbitrary valid cliques across implicit relabelings. The AND threshold is linear in the matrix description, and one clique can be reused.

## Recursive repair using one matrix and one fixed routing function

[Proof](research/otr4_orbit.md) · [Checks](research/check_otr4_orbit.py). A quotient-space argument preserves a near-matrix-size lower bound through sublinear recursion depth without fresh data. The constructed family still has a polynomial solver.

## Hidden products with one-bit and short responses

[U3775 and U3776](research/hidden_flats.md) · [Finite checks](research/check_hidden_flats.py). At 7/8 worst-input success, one projected bit costs at least kr/2 ANDs and a short vector costs at least (k−1)r. Arbitrary YES relations admit a gate versus parity-query transfer. No separation.

## Several simultaneous first intersections

[Proof](research/otr4_windows.md) · [Finite checks](research/check_otr4_windows.py). An overlapping shift bank forces n−1 dimensions beyond b primary answers. A common circuit prefix bounds joint success despite arbitrary sharing. This restricted family remains easy.

## OTR-4-v2 matrix gates beyond the prefix

[U3774 proof](research/fiber_rank.md) · [Checks](research/check_fiber_rank.py). Mandatory product outputs permit deletion of k(r−1) ANDs with no success loss above 3/4 in the free-mixture model.

## Cyclic permutation repair with hidden intermediate functions

[Proof](research/otr4_cycle.md) · [Finite checks](research/check_otr4_cycle.py). Three coupled permutations force a logarithmic additive cost above the primary answer dimension, with a quantitative error bound below budget. The family has a polynomial inverse.

## Joint hidden-product recovery and sparse error probabilities

[U3772 and U3773](research/joint_rows.md) · [Finite checks](research/check_joint_rows.py). For repeated controls, the exact mixture success for a batch of hidden parities is governed by subspaces of the row images. For sparse unique repairs with n independent rows of width m, the exact threshold is n(m−1) ANDs. One gate below threshold forces error at least 1/(2m) on a common input. A uniform linear-size solver meets the threshold on this family.

## Sparse permutation repair and tape errors

[Proof](research/otr4_perm.md) · [Finite checks](research/check_otr4_perm.py). A grouped compiler with row, column and switched column checks preserves witnesses. A separate permutation family gives an exact nonlinear threshold and a fixed-input error bound.

## Sparse grouped repair and nearby errors

[Proof](research/otr4_group_tapes.md) · [Finite checks](research/check_otr4_group_tapes.py). A one-hot OTR-4-v2 compiler accounts for auxiliary sites. Requiring nearby failure from every tape is equivalent to NP outside P/poly. A fraction of centers suffices for RP separation.

## Static GCR-7 and OTR-4-v2 coupling

[U3770 and U3771](research/coupled_hidden.md) · [Finite checks](research/check_coupled_hidden.js). A literal family couples g = ℓ² product triples to half-clique search of cost S including the counting trace. Full retention attains the exact optimum S + 3g. A vertex-swap implementation eliminates all hidden affine dimensions at cost at most S + 9g − ℓ. For that implementation the extra cost of any diagonal parity is exactly the number of rows with odd cells. The unrestricted cost of the core remains open.

## Invertible tape change and signed discrepancies

[Counterexample](research/otr4_tape_involution.md) · [Finite checks](research/check_otr4_lift.py). All nonzero linear combinations can have high degree even when every tape fails somewhere. The joint law of all outputs survives the degree increase.

## Exact hidden-product tradeoff through five excess ANDs

[U3768 and U3769](research/otr4_five.md) · [Section tests](research/check_otr4_five.js). An affine section argument for arbitrary block sizes replaces the earlier four-pair enumeration. For exact five-bit OTR-4-v2 adjacent sums at 3g+5 ANDs, the sharp minimum is max(0,g−5) hidden diagonal dimensions. On six triples, 18 gates compute the answers, 23 can leave just one hidden dimension, and 24 are necessary and sufficient to erase all six. This is a readout bound on an easy family.

## Counting defective deterministic specializations

[Joint degree bound](research/otr4_joint_tapes.md) · [Finite checks](research/check_otr4_joint_tapes.py). One missed input coefficient forces a sharp fraction of defective tapes under a total AND budget. No affine failure set required.

## Failure probability and random-tape restrictions

[Counterexample](research/otr4_tapes.md) · [Finite checks](research/check_otr4_tapes.py). Almost-certain failure can coexist with success in every large affine flat. A uniform change of random tape preserves even amplified probabilities while controlling low-cost conditioning.

## Exact hidden-product tradeoff through four excess ANDs

[U3767 proof](research/otr4_four.md) · [C++17 finite checker](research/check_otr4_four.cpp). For the five-bit OTR-4-v2 adjacent-sum triples, the sharp minimum at 3g+4 ANDs is max(0,g−4) hidden diagonal dimensions. Full erasure on five triples takes twenty gates. The proof uses an exhaustive four-pair section lemma and controls two discrepancies via input translations. This easy family gives no class separation.

## Exact hidden-product tradeoff through three extra ANDs

[U3765 and U3766](research/otr4_lift.md) · [Finite checks](research/check_otr4_lift.js). For the OTR-4-v2 adjacent-sum triples, exact circuits at budget 3g+e retain at least max(0,g−e) hidden diagonal dimensions for e up to three, and this is sharp at arbitrary depth. Full erasure requires twelve ANDs on three triples and sixteen on four. The first open budget is nineteen ANDs on five triples. These are restricted structural results.

## Stronger hidden-product bounds on OTR-4-v2 triples

[U3763 and U3764](research/otr4_excess.md) · [Finite checks](research/check_otr4_excess.js). With 3g+e ANDs an arbitrary exact circuit preserves at least g−floor(3e/2) hidden diagonal dimensions. For circuits whose retained labels have degree at most two, the sharp minimum is max(0,g−e). This strengthens U3760 on its easy witness family. No complexity-class separation follows.

## OTR-4-v2 under extra gates and adaptive restrictions

[U3760 and U3761](research/otr4_stability.md) · [U3762](research/otr4_incidence.md) · [Finite checks](research/check_otr4_stability.py). On g triples an exact circuit with 3g+e ANDs retains at least g−2e hidden product directions. A single extra randomized gate can defeat exact readout at 3/4 success. For adaptive deletion, averaging over irreducible controls improves the sliding bound. A second encoding reaches multiplicity two with k+r−1 data pins for k≤r. These are scoped circuit results.

## Adaptive prefix deletion in five-bit OTR-4-v2

[U3759 proof](research/adaptive_prefix.md) · [Checks](research/check_adaptive_prefix.py). One equation per AND improves U3758's randomized transfer. Sliding input windows also allow witness-selected rows.

## Signed error with preprocessing charged

[OTR-4-v2 error floor](research/otr4_error_floor.md). An affine cube of instances forces odd error counts on half the probes under a total AND budget. Includes an amplification criterion and its limitations.

## OTR-4-v2 matrix encoding after a solver prefix

[U3758 proof](research/otr4_matrix_prefix.md) · [Finite checks](research/check_matrix_prefix.py). A shared matrix-vector encoding lets an affine restriction remove t products while keeping every child input, with bounded success loss for free mixtures.

## OTR-4 witness-generated products

[Proof](research/otr4_image.md) · [Local checks](research/check_otr4_image.py). A rank bound permits approximate answers and arbitrary witness selection. A matching solver gives the exact AND budget for a routed subfamily. No separation.

## Sharp probe budget for OTR-4-v2

[Absolute correlation bound](research/otr4_probe_budget.md). One unique repair defeats a portfolio below the probe gate budget. A matching linear circuit establishes the limit.

## OTR-4 robust activation and approximate repair

[Proof](research/otr4_robust.md) · [Local checks](research/check_otr4_robust.py). Private checks and assignment testing prevent distant active candidates from concentrating errors. An approximate product bound survives shared circuits. No separation.

## One failed equation in OTR-4-v2

[Weak prediction equivalence](research/otr4_one_defect.md). Inverse-polynomial absolute advantage on random parities of each unique repair suffices for RP search. Includes a full-rank easy family.

## OTR-4-v2 experiment with overlapping opcodes and routed checks

[U3756 and U3757](research/otr4_merge.md) · [Finite checks](research/check_otr4_merge.py). One NAND seed and 01111 elsewhere suffice for three easy pairs, a parsimonious NAND-SAT compiler and an exact-optimum family forcing hidden products. Fixed-address signed single-mux rows alone cannot implement the same affine witness transfer. No separation.

## Four-coordinate routing experiment for OTR-4-v2

[U3755 working variant](research/four_routes.md) · [Checks](research/four_routes.py). Routing implements NAND, and a single error distinguishes all genuine solutions. A small operand cover permits efficient search.

## Adaptive feedback contexts

[Proof](research/otr4_v2_cut.md) · [Checks](research/check_otr4_v2_cut.py). A proposed OTR-4-v2 core forces exponential size for sound covers with low-degree accepting contexts. Direct evaluation remains polynomial.

## Nonlinear OTR-4 with one exceptional row

[Fixed decoder and proof](research/otr4_seed.md) · [Checks](research/check_otr4_seed.py). The zero witness solves the seed-free case. One NAND row and a single overlapping word suffice for parsimonious Circuit-SAT, maximal nonseed flip response and the parity criterion. Global evaluation bypasses the error count.

## Compressed pair products and hidden computations in v3

[U3753 and U3754](research/compressed_pairs.md) · [Finite checks](research/check_compressed_pairs.py). Distinct nonzero columns force all n individual products in every optimal fixed circuit, even for logarithmic output length. Logarithmic extra cost can erase that guarantee. The exact success curve for random circuit selection includes a literal framed v3 family with no product sites. No separation.

## Static v3 feedback: polynomial planted recovery

[Proof](research/v3_suffix.md) · [Checks](research/check_v3_suffix.py). Reordering suffix variables gives exact local counting in 2^O(√b) poly(d). At log² feedback width the earlier planted distribution admits polynomial average recovery with at most four exact local draws in expectation. General worst-case consistency remains open.

## Framed OTR-345-v3 parity prediction spine

[Fixed decoder and proof](research/v3_parity.md) · [Checks](research/check_v3_parity.py). A single-bit prediction criterion for RP versus NP with common hard circuits, a tight Fourier bound under an AND budget, and its limitation.

## OTR-345-v3 static cyclic feedback

[Proof](research/v3_feedback.md) · [Checks](research/check_v3_feedback.py). Endogenous addressed repairs, arbitrary valid witnesses and full input retention. A planted Fourier bound forces d−O(b+1) ANDs with b feedback bits. Superpolynomial restoration remains open.

## OTR-345-v4 | One error, exponentially many responses

[U3752 specification and proofs](research/otr4.md) · [Decoder and tests](research/otr4.py). Every layer pair is easy. The triple preserves Circuit-SAT. Exponentially many distinct responses also occur with linear-time search.

## OTR-345-v3 late selection with full data retention

[Proof](research/v3_late.md) · [Checks](research/check_v3_late.py). Exact late selection costs Θ(d/log d) fresh ANDs with d² prepared bits and free selector-specific wiring. Joint randomized recovery across a schedule admits a rank bound. Online scope only.

## OTR-345-v3 with shared data and nonlinear corrections

[Fixed decoder and proof](research/v3_same_input.md) · [Checks](research/check_v3_same_input.py). Exact additive cost for explicit independent product columns and residual search on the same data in a fixed fair-coin DAG. The one-error cube still applies. No separation.

## Framed OTR-345-v3 with one initial error

[Fixed decoder and proof](research/otr_v3_cube.md) · [Checks](research/check_otr_v3_cube.py). A hypercube of mode checks forces linear simultaneous violations on local paths. Any two opcode widths leave exponentially many assignments in the logical dimension. Global evaluation bypasses the path barrier.

## OTR-345-v3 exact randomized overlapping repairs

[Proof](research/v3_products.md) · [Checks](research/check_v3_products.py). Exact worst-input success for any graph of pair products and downward-closed higher products. Includes a memory bound and matching translations under free seed selection. Explicit outputs only.

## OTR-345-v2 with one initial error

[Fixed decoder and proof](research/otr_v2_mode.md) · [Checks](research/check_otr_v2_mode.py). An explicit indexed opcode variant preserves circuit witness counts, exponential pair ambiguity and large repair distance. Shared evaluation can concentrate errors into one check. No time separation.

## OTR-345-v2 selection repair with quadratic tags

[Proof](research/otr_v2_joint.md) · [Checks](research/check_otr_v2_joint.py). A fixed positional decoder. Mixed adaptive parity cost is at least Q(P)+D for any underlying repair P and D paired tag inputs. Includes shared-gate and randomized memory bounds. Linear ceiling on the constructed family.

## OTR-345 with private shares and exact randomized cost

[U3751 proof](research/otr_random_cost.md) · [Finite checks](research/check_otr_random_cost.py). Any two cross families hide the instance for a fixed verifier. Overlapping quadratic corrections add exactly D ANDs to completed witness search above half success in one fixed circuit with fair input coins. Free random selection of entire circuits has a different threshold. The extra cost is polynomial.

## OTR logarithmic chain and mixed parity queries

[Proof](research/otr_chain.md) · [Tests](research/check_otr_chain.py). Exact r(M−1) deterministic parity cost for r nonempty masks, a shared AND lower bound and randomized memory tradeoff. Two-state factorization defeats global product counting. No separation.

## OTR-345 with exponential ambiguity in every layer pair

[Proof and limitation](research/otr_cycle.md) · [Checks](research/check_otr_cycle.py). Every pair leaves exponentially many candidates. Full solutions correspond exactly to circuit fixed points. Includes the unique case, a privacy example and the RP equivalence.

## OTR logarithmic windows and compulsory repairs

[Proof](research/otr_log_repair.md) · [Checks](research/check_otr_log_repair.py). Every repair selects a marked table entry. For M independent entries the restricted family requires at least M/2−1 randomized bit probes and M−n−1 deterministic AND gates for witness search. Both costs are linear in the input. RP versus NP remains open.

## OTR-3 balance and conditional witness recovery

[Proof and limitation](research/otr_balance.md) · [Checks](research/check_otr_balance.py). Exact adjacent balance leaves eight paths. High-entropy weakly balanced planted tables admit a fixed prefix decoder at constant description deficiency.

## GCR-7 balanced rectangles for one-sided acceptance

[Proof and limitation](research/balanced_accept.md) · [Checks](research/check_balanced_accept.py). Exponential cover cost survives tape-dependent partitions and yields a circuit overlap bound. A polynomial sound circuit covers the entire test with unrestricted overlap.

## GCR-7 common failure for lists with many choices

[U3750 proof](research/many_choices.md) · [Finite checks](research/check_many_choices.py). On 2k vertices, a polynomial list sharing one circuit needs at least k² − O_d(k^(3/2)) ANDs for half-clique search, where d bounds the list exponent. The charge also adds to arbitrary smaller half-clique search under complete join. On the constructed promise a polynomial list of separate O(k log k)-AND candidates covers every input. The shared lower bound is linear in the dense input length.

## GCR-7 conditional witness complexity under edge edits

[Proof and counterexample](research/edit_transfer.md) · [Checks](research/check_edit_transfer.py). Robust clique projection handles arbitrary edge locations. Unrestricted edits can transmit the witness, while efficiently generated edits admit a clocked transfer. The separation remains open.

## GCR-7 linked copies after specialization

[Proof](research/linked_copies.md) · [Checks](research/check_linked_copies.py). Dense completely unread pairs preserve Ω(n/log n) variables on an adaptive zero transcript. Dense partially unread pairs preserve Ω(n/log² n) on some fixed-layout transcript. Reading all (0,0) pins still permits floor(n/2) variables. Unrestricted decoding remains open.

## Cyclic GCR-7 and adaptive parity tests

[Proof and closure check](research/cyclic_affine.md). A semantic rank deficit bounds joint coverage and survives further affine restrictions. A fixed solver attains full rank on this slice.

## GCR-7 specialization at superlinear rank

[Proof](research/specialization_rank.md) · [Checks](research/check_specialization_rank.py). Every rank-a homogeneous restriction of ternary pair bans preserves all smaller instances on Ω(n²/(n+a)) positions. Within-group observations match this order for literal embeddings. Arbitrary decoding remains open.

## Overlapping matching reductions with exact cost

[U3749 proof](research/overlapping_crowns.md) and [checks](research/check_overlapping_crowns.py). Exponentially many compatible reductions cost exactly p additional ANDs on a labeled affine family. The remaining core has no nontrivial modules or nonempty crowns.

## GCR-7 routing for paired YES graphs

[Proofs and limits](research/population_flow.md) · [Tests and finite search](research/check_population_flow.py). A two-sided flow bound detects different bottlenecks across candidates even with unlimited total gate count. A fixed program solves this slice.

## GCR-7 fixed strategy selection

[Proof](research/specialization.md) · [Checks](research/check_specialization.py). A selector with rank a on its all-zero run leaves every ternary pairwise problem on n−a variables inside that same specialization, with affine retained data. Large rank remains a barrier.

## Half-clique after matching preprocessing

[U3748 proof](research/matching_remainder.md) and [checks](research/check_matching_remainder.py). A prime graph excludes short common-neighborhood candidates while a matching reduction still recovers a prescribed below-half search problem.

## GCR-7 common failures for clocked programs

[Proofs and limits](research/population.md) · [Tests and finite search](research/check_population.py). A common YES distribution defeats lists under separate state and AND budgets. Polynomial padding menus and random padding give different separation targets. The unrestricted clock question remains open. Restored the checks for addressed rows and the reservoir cut.

## GCR-7 unique-witness direction adversary

[Proof](research/pair_direction.md) · [Checks](research/check_pair_direction.py). Every multi-pin direction forces n−2 independent variations in witness differences. A prefix rank test extracts a single uniquely satisfiable failure below ceil((N−1)/2)+n−3 products for N pair pins. General polynomial clocks remain open.

## GCR-7 simultaneous failure and additive cost for a list of witnesses

[Proof](research/list_clique.md) · [Checks](research/check_list_clique.py). A polynomial list sharing arbitrary gates still pays (1−o(1))b² ANDs for b paired choices of width b, on top of unrestricted smaller half-clique list search. A SAT-preserving construction defeats bounded lists and local refinement rules together. The bound is polynomial.

## U3741 follow-up · Identical clique selectors, different common ranks

[Proof](research/selector_bases.md) · [Checks](research/check_selector_bases.py). Two implementations agree everywhere with the same AND count and individual planted ranks. Their respective common intersections have dimensions zero and Ω(k²). Global optimality is open.

## U3746 and U3747 · Free edges and families of half-clique errors

[Proof](research/affine_padding.md) · [Checks](research/check_affine_padding.py). Preserving every 2k-vertex graph and projecting every large clique permits exactly 2kr + 3 binom(r,2) independent affine padding bits on 2r added vertices. The extremal family is rigid for k ≥ 3. Below the existing anchored-spoke threshold, each prescribed padding lies in a constructible affine family of errors on one core. The arbitrary-clock case is open.

## Universal ternary pair contraction

[Proof](research/universal_pair_contraction.md). One solver-specific wiring preserves every smaller pairwise instance and saves at least 3m ANDs when removing position m+1, or exposes a YES error. The resulting bound is linear in dense input length.

## GCR-7 simultaneous solver tests

[Proofs](research/solver_tests.md) · [Checks](research/check_solver_tests.py). One polynomial-size YES suite covers every affine readout and bounded internal edits of a fixed computation with ordered clique slots. Interpolation and hidden errors limit broader claims. P versus NP remains open.

## U3745 · Adding a variable to dense SAT

[Proof and limits](research/dense_variable.md). Two reference formulas force quadratic additive growth in variable count for decision and witness search under arbitrary redesign. Four-variable search costs 24 to 62 products. A uniform multiplicative gap remains open.

## Half-clique beyond common neighborhoods

[U3744 reduction](research/visible_squares.md#u3744-defeat-bounded-common-neighborhood-tests) preserves general search while excluding short intersections of closed neighborhoods as direct witnesses.

## GCR-7 silent and visible square rank

[U3743 proof and limitation](research/visible_squares.md). Every planted residual with 2 <= t <= k-2 forces silent internal rank and the full even output space on explicit tests. One uniform neighborhood solver passes all these tests.

## GCR-7 relevance with the address visible from the start

[Proof and limits](research/addressed_rows.md) · [Adversary and checks](research/addressed_rows.py). Two addressed cores require exactly b(2r−1) ANDs on the promise. A joint memory bound distinguishes shared summaries from address-dependent state. P versus NP remains open.

## GCR-7 exact memory preparation cost

[Proof](research/paired_preparation.md) · [Checks](research/preparation_checks.py). On the paired promise, storing s≥b bits for an unlimited decoder with q adaptive parity rereads costs exactly max(0,br−s−q) prefix ANDs. A deficient clean execution yields a YES failure by linear algebra. The slice itself is polynomial-time solvable.

## GCR-7 forced witness bits across a machine cut

[Proof and limits](research/reservoir_cut.md) · [Adversary and checks](research/reservoir_cut.py). A polynomial-time construction forces all patterns on independent witness coordinates in one common kernel. The resulting bound 2t+b ≥ r(b−s) permits arbitrary preprocessing and free input rereading. P versus NP remains open.

## One missing label in the timeout game

[Proof](research/limited_exclusion.md) · [Checks](research/check_limited_exclusion.py). U3742 excludes some parity labels unconditionally when the necessary tape changes are too far apart. Under P = NP the two guards can agree on the actual values of both separated lists and each can vary an entire block with the other fixed at truth. This covers every matching. Exclusion for arbitrary lists remains open.

## GCR-7 clique reconstruction across a memory cut

[Proof](research/clique_memory_cut.md). Arbitrary preprocessing retaining at most a fixed fraction below b bits leaves Ω(b²) suffix ANDs for half-clique on 4b vertices even with free raw input access. A common kernel bounds all state-dependent answer patterns at once. Linear state suffices on the test family.

## GCR-7 four-point rank on overlapping residuals

[U3741 proof](research/residual_squares.md). Most planted residuals force quadratic internal rank even at a single unique answer. An optimal auxiliary computation exhibits complete reuse across all residuals. Superpolynomial growth remains open.


## GCR-7 solver-specific flag adversary

[Kernel proof](research/flag_kernel.md) · [Fixed-depth proof](research/flag_depth.md) · [Checks](research/check_flag_kernel.py). One graph balances all L input-dependent flags against every proper coloring below Ω(n²/log(2L)) binary ANDs with free XOR, for polynomial L and fixed bias. Deterministic parity-only access needs quadratic rank. Fixed-depth AND/OR/NOT circuits need exponential size in a power of n. The unrestricted size bound remains polynomial in the input length.

## GCR-7 joint quadratic equations before terminal slack

[Proof and limits](research/joint_kernel.md) · [Adversary and checks](research/joint_kernel.py). A common kernel of execution equations gives a computable contraction bound after anchored restrictions. Dependence across shared child gates suffices for further savings. Universal amplification remains open.

## Separated wire labels under the false timeout claim

[Proof](research/guarded_labels.md) · [Checks](research/check_guarded_labels.py). Assuming P = NP, every labeling of exponentially many separated record wires survives a fixed number of disclosed rounds even with the incorrect terminal pin. One common list of pairwise XOR probes also supports every labeling separately under either terminal pin. The strategies may differ. This extends the true-pin result in the timeout game. P versus NP remains open.

## GCR-7 complete-graph witness preservation

[Proof](research/anchored_spokes.md) · [Checks](research/anchor_checks.py). Preserve the solver’s chosen witness during elimination. Each deletion saves k−1 ANDs for n≥k+2 and k≥4, giving a constructive YES lower bound of k²−2 at n=2k. Superpolynomial contraction remains open.

## U3740 · SAT search through adaptive memory

[Proof](research/memory_continuations.md). One test set covers every bounded-probe continuation of a fixed machine snapshot, including adaptive reads, overwrites and committed output. The word bound is polynomial for polynomially many controls and locations, logarithmic word width and fixed probe count. The cost of preparing the snapshot remains open.

## GCR-7 adaptive YES adversary

[Proof and limits](research/adaptive_spokes.md) · [Checks](research/adaptive_spokes.py). Choosing spokes after inspecting the circuit nearly doubles the leading attack budget. The terminal star kernel and quadratic pruning work for arbitrary candidate circuits. Superpolynomial growth remains open.

## GCR-7 terminal YES adversary

[Proof](research/terminal_star_kernel.md). Cancel a suffix by output parity and linearize the remaining products through the complete graph. This forces 2k−3 ANDs at slack one and a polynomial-time YES failure below the bound. Combined with paired spokes the lower bound for (3ℓ,2ℓ) becomes floor(ℓ²/4)+5ℓ−4.

## GCR-7 polynomial-time YES adversary

[Proof and limits](research/yes_adversary.md) · [Checks](research/yes_adversary.py). A deterministic branch choice preserves independent compact witness outputs until final isolation. This saves Q+t products for t removed vertices, including t beyond the selector count. The growth remains polynomial.

## Adaptive challenges and memory on the timeout computation

[Proof](research/timeout_game.md) · [Checks](research/check_timeout_game.py). An online responder to an unsatisfiable bounded-width CNF needs retained memory growing with the number and size of query batches. Under P = NP, U3671 admits polynomial-time responses to a fixed number of disclosed adaptive programs even with the wrong terminal pin. With the true terminal pin, all labelings of one wire in each of exponentially many separated intervals survive bounded interactions. These are different games. P versus NP remains open.

## GCR-7 simultaneous static mask tests

[Proof](research/static_mask_blocks.md). Exact b(d+k−1) ANDs with k−1 shared multipliers and one private multiplier per block. Fully shared multipliers and unlimited mask-independent state give a lower bound within b−1 gates. Static dependence only, with a linear upper bound.

## GCR-7 compatible vertex flags

[Proof and limits](research/compatible_flags.md). One vertex subset with a fixed positive color bias among polynomially many candidates suffices via Feige–Langberg–Nissim witness decoding. A fixed menu requires exponentially many subsets even on graphs where an adjacency row solves the task. General input-dependent algorithms remain open.

## GCR-7 vector recovery after a late mask

[Proof](research/late_mask_vector.md). With n data bits, k polynomially many output multipliers and n^a arbitrary cached bits for fixed a>1, worst-case fresh AND cost is k plus asymptotically n/((a−1) log₂ n). Free specialization and arbitrary sharing are allowed. The indexed task still has a linear circuit.

## GCR-7 second charge after selector elimination

[Proof and limits](research/selector_second_charge.md) · [Checks](research/check_selector_second_charge.py). A deterministic branch choice preserves independent compact witness outputs until final isolation. This saves Q+t products for t removed vertices, including t beyond the selector count. The growth remains polynomial.

## GCR-7 three overlapping matches

[Proof](research/three_match_protocol.md). A third XOR-dependent choice doubles exact one-way communication on the same data length. Independent batches force linear joint rank throughout interleaved circuits and linear communication in adaptive protocols. Repeated data limits accumulation.

## Repeated GCR-7 witnesses and retained state

[Exact tradeoff](research/repeated_witness_cut.md). With k common-factor outputs and 0 < s < k retained Boolean bits, each required repeat costs exactly k−s+1 new ANDs even with arbitrary summaries. At s=k the repeat cost vanishes. Single-instance search remains open.

## SAT witness algorithms and their circuits at the same cut (U3737 to U3739)

[Proofs](research/continuations.md) · [Finite checks](research/check_continuations.py). One polynomial-size set of satisfiable inputs tests every cut of a fixed polynomial clock and all continuations with a fixed number of new ANDs from the pooled signals. Minimum circuits have distinct pivotal inputs. An exponential prefix circuit resists all simultaneous affine deletions with surviving product equations fixed, although a full redesign uses exactly n−1 products. A single efficient labelled test generator across all clocks is impossible by lookup. FP versus FNP remains open.

## Coordinated restrictions of compiled GCR-7 solvers

[Proof and limits](research/compiled_slices.md) · [Checks](research/check_compiled_slices.py). Each independent affine selector equation costs at most one guaranteed pivot. Excess rank loss gives a separate lower bound on residual redesign savings. Superpolynomial amplification remains open.

## GCR-7 competing point tests

[Proof](research/competing_point_tests.md). A tie-independent adversary bounds how many witness queries can be restored cheaply from arbitrary shared features. Matching fixed-budget exponential rate, with a linear unrestricted solver.

## GCR-7 live-block witness selection

[Proof](research/live_block_selector.md). With N independent pins in blocks of r, the ternary chain witness costs between N−r−2 and N−r−1 ANDs. A one-hot block report costs exactly N−r−1. Overlapping restrictions force distinct YES failures below budget. The bound is linear.

## GCR-7 nonlinear NO covers

[Proof](research/nonlinear_no_covers.md). For fixed degree, the logarithm of NO cover size rises from at most O(n log n) to quadratic with three choices. Equations can mix all blocks. The restricted function still has linear AND cost.

## GCR-7 switching and cumulative rank loss

[Proofs](research/switching_budget.md) · [Checks](research/check_switching_budget.py). An affine encoding hides all single-star loss at unchanged AND cost. Native compact search with variable witness size admits a two-way restriction budget without conversion gates. Divergence and P versus NP remain open.

## GCR-7 two versus three choices on the NO side

[Proofs](research/ternary_no_flats.md). The logarithm of affine NO cover size grows from at most O(n log n) to Θ(n²). A linear-size circuit on the restricted data still implements the exponential cover implicitly. P versus NP remains open.


## Adaptive affine exclusions on the timeout tableau

[Proof](research/affine_cover.md) · [Checks](research/affine_cover_check.py). A width-$w$ affine cover of dual VC dimension $d$ admits search in at most $dw(w+1)/2$ parity queries. Under P = NP, succinct certified covers of the bad U3671 guard require exponential dual VC dimension when description and private proof budgets are subexponential. The needed low-dimensional cover is open. The finite search bound is unconditional. P versus NP remains open.

## One-vertex rank loss and witness expansion

[Proof and decoder cost](research/vertex_rank.md) · [Checks](research/check_vertex_rank.py). Every vertex deletion removes at least a fifth of minimum nonlinear rank for sufficiently large expanded selectors. The output contribution falls to one dimension for compact selection. P versus NP remains open.

## GCR-7 half-clique with no fresh input bits

[Proof and sharp cover bound](research/internal_controls.md) · [Checks](research/check_internal_controls.py). Ordinary graph edges support quadratic selector elimination while retaining a smaller NP-hard family. The bound for fixed coordinate tests telescopes. P versus NP remains open.

## Spine 2 · High-degree loss before gate deletion (U3735 and U3736)

[Proofs and limitations](research/filtered_loss.md) · [Checks](research/check_filtered_loss.py). Fresh units force simultaneous losses through linearly many degree thresholds before the separate two-anchor charge. A support bound extends the analysis to larger minimal contradictions. The losses across thresholds can count the same gates. Multiplicative loss for minimum selectors and P versus NP remain open.

## Spine 2 · SAT witness circuits and rank after restriction (U3729 to U3734)

**Unconditional structural results, December 24, 2026. P versus NP remains open.** We count binary ANDs with free affine operations, arbitrary reuse and cancellation. The fixed-slot selector now satisfies $s(N)\ge s(L)+2(N-L)/3-O(N\log\log N/\log N)$ for $2\le L\le N/2$. A matching ceiling limits what two prescribed inputs alone can prove.

| Result | Proof | Finite checks |
|---|---|---|
| U3729 | [Two anchors, delayed gate deletion and the capped near-length bound](research/two_anchor.md) | [Python](research/check_two_anchor.py) |
| U3730 | [All low-degree identities on satisfiable inputs through degree 7(b+1)−1](research/yes_kernel.md) | [Python](research/check_yes_kernel.py) |
| U3731 to U3733 | [Forced witness parities, sample thresholds and rank losses across lengths](research/rank_budget.md) | [Python](research/check_rank_budget.py) |
| U3734 | [Sharp quadratic cost on a dense family of minimum candidate circuits](research/block_audit.md) | [Python](research/check_block_audit.py) |

The two-anchor bound fails with one-bit PSPACE oracle gates. The quadratic audit cost is linear in the dense description length for the displayed family. The missing step is to force enough loss of shared internal rank after restriction to exceed every polynomial growth budget. No full barrier escape or new conditional separation is claimed.

## Overlapping SAT residuals and small length increments

[Proof and reuse control](research/overlap_chain.md) · [Checks](research/check_overlap_chain.py). Guarded search tasks add their worst private parity depths above the shared core. A separate capped 3-CNF encoding admits a near-length additive bound across index-width changes. The full circuit direct sum remains open.

## GCR-7 rare-witness rank crossing and sparse Walsh budgets (U3725–U3728)

[Proofs](research/private_rank.md) · [Finite checks](research/private_rank_check.py). Separate balance forces one full dependence space at every unique-full-witness cut, and for 0<Z<2^(w−2) a product row has both adjacent shared ranks at least w−2 floor(log2 Z)−2. Exact sparse dual joins avoid the dense shared-syndrome table, but the product of their two nonzero Walsh support sizes is at least 2^(t+d_0)/Z. An explicit easy SAT family has exponential spectral cost at the forced crossing, and an easy cancelled NO family also has dense spectra. These are unconditional structural and representation bounds, not a lower bound on arbitrary SAT witness selectors. FP versus FNP remains open.

## GCR-7 joint prefix elimination

[Proof](research/prefix_chain.md) · [Checks](research/check_prefix_chain.py). On the original equal-width chain the lower bound above half-clique rises from 3m to (d+1)m for d ≥ 2. A witness-selected variant charges the stacked rank of overlapping windows. Quadratic stop controls have a sharp capacity bound. The charge remains linear in explicit pins. P versus NP remains open.

## Linear fixed-slot SAT search increment

[Proof and audit consequence](research/address_increment.md) · [Checks](research/check_address_increment.py). A shared address table forces at least (N−L)/6 − o(N) additional ANDs above length-L search for 2 ≤ L ≤ N/2. One-call universal audit compression must also pay this gap. No superlinear bound or class separation follows.

## GCR-7 upward closures and paired witnesses

[Proofs and error extraction](research/upward_pairs.md). Two prescribed upward closures cost exactly the number of distinct required edges minus one AND. Every weight-k projection of a fixed 2-CNF on 2k membership bits fits one perfect matching. This gives an exponential module count for a restricted architecture. Unrestricted P versus NP remains open.


## GCR-7 joint recovery at a NO cut

[Proof and sharp examples](research/no_cut_joint.md). For width w and n>w, full joint recovery needs n−w+1 distinct coordinate reads on every even input. A weighted tail bound allows adaptive omissions, errors and cached advice. Shared XOR work remains linear on the example. P versus NP remains open.

## Universal SAT search audits

[Proof](research/audit_groups.md). In fixed-slot 3-CNF with free affine maps, every universal auditor against all smaller selectors leaves Ω(√N) product groups after distinct-group basis elimination. Holds at every sufficiently large length with arbitrary sharing. P versus NP remains open.

## CL60–CL64 · Adaptive addresses and joint rejection · December 24, 2026

[Paper](latex/CL60_packing/CL60.pdf) · [LaTeX](latex/CL60_packing/CL60.tex) · [Checks and ledger](latex/CL60_packing/)

**Unconditional support and probability bounds. P versus NP remains open.** CL61 combines CL56 thinning with Finner's inequality. The exponent counts tests that fit together after accounting for shared physical inputs. The tests can depend on the retained set. CL63 gives a witness-controlled overwrite example with $q$ private banks and a common set of pins. One signed circuit may see the entire input, share gates and select its rejection trace afterward. For support below the stated threshold, the joint success probability is at most $2^{-\Omega(qc)}$.

CL64 shows why repeating one identical bank cannot supply this exponent. The number of distinct present inputs forced by CL63 grows additively. No superpolynomial time bound or new conditional separation is claimed.

## GCR-7 translated search without unique witnesses

[Proof and counterexample](research/ambiguous_translations.md). On graphs promised at least two half-cliques the exact translated search increment is 2kd+k for 2k vertices and d addresses. Zero intersection of difference spans alone fails. No class separation.

## Exact matching sketch and second parity threshold (U3724)

[LaTeX proof](latex/exact_matching_sketch.tex). For n ≥ 112, the cheapest nonconstant dense 3DM witness parity requires exactly (n−1)³+1 fixed binary linear measurements over all selectors. Two independent parities require at least n³−2n²−108n. This improves the lower-order circuit bound from U3720. Early acquisition can avoid a later measurement delay.

## GCR-7 deletion audits with one possible missing class

[Proof](research/one_hole.md) · [Checks](research/one_hole_check.py) · [Index](research/one_hole.csv). Auditing all ones is Θ₂^P-complete even with at most one error. An index parity rule passes those hardness images. On the broader three-step promise, polynomial-time prediction is equivalent to P=NP. No separation follows.

## U3723 · Shared cut states for reversible GCR-7 edits

[Proof](research/edit_teaching.md) · [Checks](research/edit_teaching_check.py). At most w stored states recover witnesses for all successful translation edits of a fixed prefix. Guarded edits can require exponentially many fixed tests even when dynamic search is easy. Uniform acquisition for arbitrary translation prefixes is equivalent to P=NP.

## GCR-7 address-first elimination

[Proof](research/address_first.md) · [Rank checks](research/check_address_first.py). The chain gains 3m above reset. A translated vector search variant has exact additive cost with a unique-witness slice, including partial address sharing within each coordinate. No separation.

## GCR-7 common switch and constructive search reduction

[Proof](research/common_switch.md) · [Checks](research/check_common_switch.py). One shared switch charges parity decision tree depth above the preserved core for relations with a rigid input. A point-test mode gives an explicit error or removes m ANDs, with a matching upper bound. Reusing identical banks collapses the charge. P versus NP remains open.

## GCR-7 witness tags and clique separator rigidity

[Proof](research/clique_rigidity.md). At the minimum cost of checking one clique, a sound separator accepting a minimal graph is exactly its clique monomial. A single tagged decision requires at least m+t products with unrestricted sharing. This is linear in exposed inputs. P versus NP remains open.


## One shared control for matching decision and witness generation

[Proof and checks](research/shared_control_matching.md). A paired 3DM mask with edits x + yAb needs exactly rank(A) extra ANDs for decision and separately for arbitrary valid search. An early elimination stall yields a four-input audit, entirely on YES instances for search. Repeated banks with one shared control can collapse to a single bank. No unrestricted separation follows.

## GCR-7 with a common prefix and guarded edits

[Proof](research/guarded_batch.md) · [Checks](research/guarded_batch_check.py) · U3722. Guarded changes to one public reversible template per size give an NP-complete family with disjoint witness fibers. Constant native edits on polynomially many templates give a sparse language, so NP-hardness there would imply P=NP. The unrestricted separation is open.

## GCR-7 partial witness recovery (U3721)

[Proof](research/partial_bits.md) · [Finite checks](research/check_partial_bits.py). A rank bound charges adaptive one-bit tests even with unspecified answers. Prefix groups attain the leading cumulative bound. Ordinary search remains open.

## PWC49 · Active cuts and local candidate lists

[Proof and resource bounds](research/PWC49.md). Every row is consequential. On almost every group-balanced split, two independent local generators need exponentially many candidates, while joint witness recovery uses linearly many AND gates in the row count. Binary extension field variant, no class separation.

## CL55–CL59 · Present bits in rejection traces and narrow proofs · December 24, 2026

[Paper](latex/CL55_thinning/CL55.pdf) · [LaTeX](latex/CL55_thinning/CL55.tex) · [Checks and ledger](latex/CL55_thinning/)

**Unconditional support bound. P versus NP remains open.** On a single HALF-CLIQUE projection with $p$ free bits, every true rejection trace of a fixed polynomial-size signed circuit needs $\Omega(p/((\log p)^3\log\log p))$ distinct present bits on almost every negative under the paper's distribution. The same holds for present units in sufficiently narrow Resolution refutations of fixed polynomial-size existential encodings. All absent bits are free. The exceptional inputs can depend on the circuit or encoding.

CL56 replaces enumeration of selected supports by random thinning. This combines [U3694](research/output_width.md) and [U3696](research/present_edges.md) with a biased version of CL50. The comparison uses free coordinates on different families. The result gives no superpolynomial time bound or new conditional separation.

## GCR-7 translation extraction

[Proof](research/translation_chain.md) · [Checks](research/check_translation_chain.py). A surviving pivot direction exposes the next nonlinear layer through the stored translation while preserving the half-clique reset. The resulting minimum recurrence covers affine overlap and charges nonlinear corrections. Full reuse can collapse to a two-cycle. P versus NP remains open.

## U3717–U3719 · GCR-7 two-sided affine/Walsh witness recovery

[Proof](research/affine_walsh_join.md) · [Finite checks](research/check_affine_walsh_join.py). Exact deterministic joint counts and witness extraction via common affine row-space rank t and primal/dual cell histograms, in poly(N)[2^t+(2^g_a+2^g_b)2^floor(t/2)] time. A unique pinned witness forces full union rank; the originally stated two-nonempty-private-spaces alternative is excluded by separate balance in U3725 at w≥3, so one space is full. A native reversible path-following control takes exponentially many links despite an easy pinned witness. Scoped unconditional; no FP versus FNP separation or barrier escape.

## First matching parity and dense 3DM search (U3720)

[LaTeX proof](latex/first_matching_parity.tex). Every nonconstant witness parity needs nearly n³ fixed linear measurements. Charging the first such parity and the remaining independent outputs separately gives at least (3/2 − o(1))n³ ANDs with free affine gates. Impossible inputs are unrestricted. The bound is linear in input length.

## GCR-7 inverse pins and separate algebraic extensions

[Proof](research/two_pin_extensions.md) · [Native compiler and checks](research/two_pin_extensions_check.py). One pinned inverse bit needs one canonical multilinear-extension query for decision and $O(w)$ for witness recovery. A native two-pin NP-complete reversible subtype embeds two independent $M=2^\ell$-bit tables so the separate inverse-pin extensions require $\Theta(M/\ell)$ polynomial-bit field-value queries, even with adaptive public-coin access and arbitrary local computation; one supplied joint acceptance extension suffices, and even the joint Boolean XOR extension suffices in $O(\ell)$ queries. The communication bound matches a packed reconstruction and an ordinary $2M-1$-gate decision control. Exact extension acquisition from succinct formulas recovers #SAT, but is not compulsory for deciding. No unrestricted separation follows.


## GCR-7 consequential switches

[Proof and affine graph construction](research/consequential.md) · [Checks](research/check_consequential.py). Each of 2^l independent branches retains half-clique. The single selected output costs exactly l additional ANDs beyond the base circuit, even under global redesign. P vs NP remains open.

## GCR-7 exact point extension and error extraction

[Proof and algorithm](research/point_extension.md). Each independent late literal costs exactly one additional AND for a singleton target with arbitrary core features. A qualifying circuit cut yields a concrete wrong input in polynomial time given the row certificate. The existence of such cuts on hard instances remains open.


## GCR-7 with one internal edit

[Proof](research/internal_edit.md) · [Checks](research/internal_edit_check.py) · U3716. Inserting one native NOT at a certified cancelling cut gives an NP-complete problem as the prefix varies. At a fixed cut all NO translations form a subspace, and a bounded-degree pulled-back pin permits shared polynomial-time preprocessing for every edit. P versus NP remains open.

## GCR-7 exact child flag costs (U3715)

[Proof](research/child_flags.md) · [Finite checks](research/check_child_flags.py). On one family, answer plus flag costs m ANDs, zero-filling adds k, and keeping all leaf flags adds 2^k−1. The last cost requires simultaneous outputs. P versus NP remains open.

## GCR-7 adaptive witness order and shared nonlinear control

[Proof](research/adaptive_errors.md) · [Adaptive checks](research/check_adaptive_errors.py). At discrepancy demand d, paired bits have exact minimum forced-error count F(d+3) − 2 even under adaptive coordinate order. Shared nonlinear controls preserve exponential error counts while adding exactly one AND per vector coordinate. P versus NP remains open.

## CL50–CL54 · Adaptive checks of contradictory traces · December 24, 2026

[Paper](latex/CL50_inspections/CL50.pdf) · [LaTeX](latex/CL50_inspections/CL50.tex) · [Checks and ledger](latex/CL50_inspections/)

**P versus NP remains open.** CL51–52 give unconditional limits on adaptive consistency checks for signed circuits on the HALF-CLIQUE projection. Even after selecting an inspection from a fixed library, almost every negative input retains contradictory accepting terms within the stated budgets. Redundant contradictions can be cheap, so counting them alone cannot prove a size lower bound.

**Conditional comparison.** Write $u=\lceil\log_2 M\rceil$ and $s=\lceil\log_2 u\rceil$. CL49's R requires $\log_2 S_M=\Omega(us)$ on a subsequence. CL53 proves that the new G is equivalent to $\log_2 S_M=\Omega(u\sqrt{s})$ on a subsequence. Thus R implies G, which implies NP is outside P/poly. The threshold is smaller and matched in both directions. G remains unproved. Strict logical weakening for actual minimum sizes and both oracle barrier bypasses remain open.

## Sharp forced-triple capacity for full-domain 3DM (U3714)

[LaTeX proof](latex/forced_triple_capacity.tex). Adding one vertex per part forces at least 2n²+n additional ANDs with affine gates free. This is the exact private cell capacity under a forced 000 triple. Iteration yields a linear bound in tensor length. P versus NP remains open.

## PWC48 · Individual completions on both sides

[Proof and resource audit](research/PWC48.md). Exponentially many individually selectable witnesses coexist with tight deterministic communication bounds and polynomial shared computation. The unrestricted separation remains open.

## Matching under adaptive parity probes and AND elimination

[Proof and exhaustive local check](research/slot_parity.md). Both outcomes of each effective parity probe preserve a smaller matching mask after affine restriction. At depth q < k there are 2^q disjoint copies. Shared XOR–AND circuits incur an additive q-gate charge. A common suffix circuit serves every exhibited copy in an explicit construction. No unrestricted separation follows.

## GCR-7 overlapping repair rank

[Proof](research/repair_span.md) · [Checks](research/check_repair_span.py). A single shared clique witness must pass every enabled parity test. Eliminating repair gates saves at least the edge count times the binary bank rank while preserving unrestricted half-clique. A related selector meets the bound exactly. The rank saturates on reused pins. P versus NP remains open.

## GCR-SAT v6.2 moving addresses

[Proof](research/moving_address.md) and [finite checks](research/check_moving_address.py). Residual extraction with arbitrary sharing, full-range addresses and exact restoration cost for affine point addresses. The bounds apply to exposed query pins. P versus NP remains open.

## U3713 · Witness density in reversible one-pin GCR-7

[Proof](research/cut_density.md) · [Exhaustive check](research/cut_density_check.py). Splitting k product rows between forward and inverse evaluation guarantees witness density at least $2^{-1-\lceil k/2\rceil}$ on YES instances. This yields a one-sided randomized search bound and a converse for predicate-preserving implementations.

## GCR-7 completion recovery and history bias (U3712)

[Proof](research/history_balance.md) · [Finite checks](research/check_history_balance.py). One residual evaluation covers both last-bit choices at no extra AND cost. A basis-independent parity count is tight for the displayed circuits through c ≤ floor(m/2). P versus NP remains open.

## Locating a forced GCR-7 error inside one deletion run

[Proof](research/audit_cut.md) · [Checks](research/audit_cut_check.py) · [Index](research/audit_cut.csv). With a supplied initial matching and a constant zero predictor, testing the second deletion of three for the unique forced error is DP-complete. Returning the location is complete for FP with logarithmically many NP queries under metric reductions. No general separation follows.

## GCR-7 parity certificates on overlapping affine subspaces

[Construction and proof](research/parallel_flats.md). Eliminate shared products, then use a linear dependence across parallel affine subspaces to certify an error for every bounded repair. Includes an exact preprocessing threshold for late inputs and a parity-counting barrier for general verification. P versus NP remains open.


## GCR-7 affine restrictions on every branch

[Proof](research/affine_core.md) · [Checks](research/check_affine_core.py). Every consistent rank-q cell for q ≤ l retains CLIQUE on 3l−q vertices with target 2l. A matching forces NO at l+1. All syndromes can share the same embedded core exactly. A linear-size control tests the limits of regional degree. P vs NP remains open.

## GCR-7 forced errors under bounded repair

[Exact tree recurrence and sharp examples](research/prefix_errors.md) · [Exhaustive checks](research/check_prefix_errors.py). Moving free bits before forced pins can raise the minimum genuine-error count from linear to exponential at fixed tree rank. A shared polynomial-size predictor attains the bound on an easy family. P versus NP remains open.

## GCR-7 quadratic cuts and affine covers

[Proof](research/quadratic_cut.md) · [Checks](research/quadratic_cut_check.py) · U3711. A reversible YES family needs exactly 2^k−1 affine pieces to cover its witnesses. A NO family needs 2^k pieces on each side of a cut, and a shared quadratic equation gives a short refutation. The cover lower bound also holds on the YES side of a guarded NP-complete family. P versus NP remains open.

## GCR-7 joint certification at a NO cut

[Proof and matching shared circuit](research/no_cut_probes.md). Forward reachability and backward exclusion force parity on a common interface. Width-w checks force a harmonic lower bound on isolated auxiliary probes. A balanced XOR tree achieves the fixed-width scale with linear shared work. No unrestricted separation follows.

## GCR-7 single-output repair compatibility

[Proof and competing circuits](research/repair_split.md) · [Finite checks](research/check_repair_split.py). A two-bank rank bound gives sharp mixed AND-depth scales. On an intersection half-clique restriction, eliminating m repair gates preserves the full core, while 2m extra ANDs suffice. The charge is additive. P versus NP remains open.

## GCR-7 with one fixed initial bit

[Proof](research/one_pin.md) · [Compiler and solver checks](research/one_pin_check.py) · U3710. With public reversible local rows, any odd output can be reached from a free initial state. Fixing one bit makes existential parity NP-complete even for an involution. A NO instance is exactly equality of the inverse pin and parity. P versus NP remains open.

## GCR-7 full degree and reversible edits

[Proof](research/half_clique_parity.md) · [Checks](research/half_clique_parity_check.py). At 3·4^j active vertices the labelled YES count is odd. This NP-complete size restriction has full translation rank, an adaptive affine adversary and a linear AND lower bound. A matching control limits this method. P vs NP remains open.

## GCR-7 reversible half-clique edits

[Proof](research/reversible_guard.md). At three-quarter activation, a single linear-overhead wrapper covers every clique block. Almost all internal XOR corrections cost linearly many extra ANDs even for constant-factor optimal implementations. Exact AND minima obey a separate partition rank bound. No P vs NP separation.

## Half-clique and local correction recovery

[Guard construction and proof](research/half_clique_guard.md). An O(n²)-gate wrapper hides every internal solver wire on the active half layer. Almost every clique-mask correction still needs at least (1−o(1))n/log₂ n additional ANDs. The universal cheap-recovery premise fails. General half-clique remains open.

## GCR-7 adaptive overwrite corrections

[Proof and matching circuit](research/adaptive_products.md). For L polynomially growing as a fixed positive power of n, the sharp cumulative AND cost is asymptotic to Ln/log₂ L, including preprocessing and arbitrary reuse. The adversary may restrict all requests to distinct half-size masks. The static OR is just a threshold test. P versus NP remains open.

## GCR-7 on simultaneous grids

[Proof](research/grid7.md) · [Checks](research/grid7_check.py) · [Index](research/grid7_index.csv). On b disjoint XOR blocks, all forced affine tests leave 64^b candidates for 8^b matchings. Degree-two candidate tests are exact. A changing mask converts a failed search on a YES instance into a forced prediction error, but existence of such failure remains open.

## Three-lane GCR-SAT-v6.2 with one witness input per round

[Proof note](research/gcr62_overwrite.md) · [Replay and checks](research/check_gcr62_overwrite.py) · U3709. The three-lane template lets an eight-round program implement a two-witness-bit test while reading at most one witness bit per round. This yields an NP-complete restriction and a globally prime-indexed false NO for a specified checked-YES solver.

## One versus two witness controls for GCR-SAT-v5 overwrites

[Proof note](research/witness_gcr_overwrite.md) · [Replay and checks](research/check_witness_gcr.py) · U3708. With one affine witness bit per round, the last reset gives a polynomial-time solver. With two witness bits per round, the two-row construction is NP-complete even over an affine background. A prime-indexed replay certifies a false NO for a solver that checks its first background witness.

## Prime-indexed GCR-SAT-v5 overwrite replay

[Proof note](research/nonce_gcr.md) · [Replay and verifier](research/check_nonce_gcr.py) · U3707. A single sign edit gives a witnessed false NO for a cache that keeps every state and reuses an unchanged suffix. An exact solver with the same retention and sharing returns YES. An affine key permits blind reuse on the signed-chain slice precisely when its row span contains parity.

## Witness-selected overwrites and the eight-point certificate

[Proof note](research/overwrite_cube.md) · [Checks](research/check_overwrite_cube.py) · U3706. With one paid product short of the fixed-descriptor threshold, even a free quadratic readout misses at least one eighth of the inputs. Elimination finds a concrete error or preserves the SAT bit in a smaller circuit. The note compares this parity argument with the eight-clause minimum for exact-width 3-SAT. The threshold is linear.

## Output-driven overwrites on the GCR signed chain

[Proof note](research/overwrite_gcr_xor.md) · U3705. Two rows are overwritten in an order selected by the evolving parity. Every proper selected-clause subset remains balanced, and adaptive affine observations have an exact span test. The full trace requires only linearly many AND gates, even when every intermediate version must be returned. The terminal XOR shares the anchor computation. P versus NP remains open.

## Tape edits on the original U3671 timeout tableau

[Proof note](research/tape_edit_timeout.md) · U3704. For a fixed one-tape machine, interval summaries jump directly to the next symbol change and give an indexed history of size near-linear in initial data and edits, with logarithmic factors in the clock. The transfer reaches the original timeout certificate. Literal unary trials already force exponential raw edit counts on the stabilized timeout branch. Verified constant-symbol sweeps can be charged as batches. No small batch decomposition of the actual run is established.

## First failed links with exact terminals

[Proof note](research/normalized_first_error.md) · U3703. With checked YES witnesses and exact fully assigned queries, the first wrong answer and first failed same-length restriction link coincide. Under P = NP a single fixed polynomial clock suffices to embed arbitrary halting delays. Consequently the maximum finite first-link length over short programs eventually exceeds every total computable function. This constrains universal code-based error arguments. The required finite proof for the actual U3671 run remains open.

## From comparison SAT to forced bits · December 23, 2026

[Paper (50 pages)](research/gcr_search/GCR_search.pdf) · [LaTeX](research/gcr_search/GCR_search.tex) · [Bibliography](research/gcr_search/GCR_search.bib) · [Code and data](research/gcr_search/)

**P versus NP remains open.** The paper connects satisfiable witness search to forced-bit prediction, two-instance minimax games and threshold pruning. Sections 8–12 relate the first failing input length to the surviving mass of clocked programs. With weights $2^{-i}$, a change of the first surviving solver removes at least half that mass. Proving infinitely many changes is equivalent to separation. The appendices give exact conflict counts, cumulative-information bounds and a restricted circuit lower bound alongside efficient controls.

Build with `tectonic GCR_search.tex` inside `research/gcr_search/`. The Python checks cover [forced-bit circuits](research/gcr_search/GCR_forced_bit.py), [pruning and survival](research/gcr_search/GCR_pruning_check.py), [memory](research/gcr_search/GCR_memory_check.py) and [visible circuits](research/gcr_search/GCR_transfer_check.py). The [sample netlist](research/gcr_search/GCR_forced_bit.json) uses an exponential reference solver.

## One-sided acceptance from actual gates · December 23, 2026

[Proof](research/solver_link.md) · [Checks](research/solver_link_check.py) · [Previous assembly theorem](research/history_jobs.md)

**P versus NP remains open.** U3701 derives acceptance from a guarded witness when the actual NO branch checks a bounded-width resolution trace. Parent addresses and pivots may be data-dependent. U3702 reduces a single historical acceptance link on an easy pair of SAT queries to the U3671 timeout certificate. Under P = NP two correct implementations can therefore have very different proof costs on the same link. The hard example is a constructed circuit, and the trained candidate has not been shown to have either structure.

## Independent proofs for the last NO in U3671 · December 23, 2026

[Proof](research/history_jobs.md) · [Finite checks](research/history_jobs_check.py) · [Original machine](latex/Counterexamples/Counterexamples.tex)

**Conditional separation criterion. P versus NP is open.** U3700 replaces the explicit sum of private proof lengths in the parallel assembly of U3698 with a validity-circuit charge. Under equality one fixed polynomial-hierarchy test supplies that circuit. The common statement decoder and rank windows remain charged. On the final error query, one witnessed path and one-sided links suffice. Balanced composition uses logarithmically many joining ranks. The sharp batch bound for finding a failed link applies only to the answer-bit model and uses Rossman’s affine argument. Cheap witness descriptions and verified links on the actual solver remain open, as do both barrier escapes.

## Historical rows and hard paths in U3671 · December 23, 2026

[Paper](latex/History_U3671/History.pdf) · [LaTeX](latex/History_U3671/History.tex) · [References](latex/History_U3671/History.bib) · [Checks](latex/History_U3671/check.py) · [Results](latex/History_U3671/results.txt) · [Original U3671](latex/Counterexamples/Counterexamples.tex)

**P versus NP remains open.** The original deterministic program, printer and clock are unchanged. U3698 uses gates outside the timeout flag’s dependency region to stage many proofs about the completed history in parallel. Each local implication can have its own indexed proof. Tape geometry bounds the number needed for a shallow derivation. U3699 tests a cut even when the extra observations in different responses have no common low-rank bound.

**Conditional consequences.** If P = NP, exponentially many separated regions of the designated simulation admit long backward challenges, including after granting the earlier regions’ true bits as hypotheses. Only the first challenge starts at the timeout flag. On a separate erasure control, a polynomial-size chronological Mode 2 description coexists under the same assumption with a large historical rank at almost every waiting interval. This rules out a generic shortcut through short current-state checkpoints. It does not prove that the actual solver admits cheap historical implications or that either oracle barrier is overcome.

## One circuit for all star-forest layouts and a two-grid boundary

[Proof](research/forest_overlap.md) · [Checks](research/overlap_checks.py) · [Ledger](research/overlap_index.csv). A graph-only theta test handles every original matching layout, even when the adversary chooses the layout after seeing the circuit. Two grids on the same leaves give an NP-complete generalization with cospectral YES and NO examples at identical theta. No general circuit separation follows.

## Adaptive SAT challenges with shared restriction states

[Proof](research/restriction_cut.md) and [finite checks](research/restriction_cut_check.py). U3697 gives the sharp number of fresh local challenges against wrong answers with consistent boundary levels. One small circuit can repair all failures at once. This limits what counting cached equations proves about time.

## Coupled signed domains, row budgets and algebraic queries

[Proof](research/multivalued_table_budget.md) · [Python checks](research/multivalued_table_budget_check.py). Arithmetic table-SAT remains NP-complete with $N$ signed values, $N$ variables and at most $N$ rows. For exact pin-preserving encodings of arbitrary $M$-bit truth tables with $n$ distinguished inputs, arity $r$ and row cap $N^\gamma$ ($\gamma\ge1$), the optimal worst-case variable budget is $\Theta(\max(n,M^{1/(r+\min(\gamma,r))}))$. A dynamic block compiler matches it, exploits genuinely different numerical states, and pays the table bits. On the same control a linear OR circuit decides SAT; one canonical multilinear-extension query suffices even though ordinary decision requires every table bit in the worst case. Exact algebraic reconstruction has matching charged field-query bounds. No unrestricted separation or oracle-barrier escape follows.


## Self-similar degree-three matching under adaptive erasures

[Proof, compiler and finite controls](research/slot_matching.md). With 6k variable edges on a fixed degree-three template, q < k adaptive zero answers preserve the same decision family at parameter k−q. The mask problem is NP-complete and polynomial monotone leaves need linear inspections. A linear-size threshold circuit satisfies the same contraction identity. No unrestricted separation follows.

## Present edges in fully specified rejection traces

[Proof](research/present_edges.md) and [finite checks](research/present_edges_check.py). U3696 counts distinct present edges even with every absent edge free. Independent CLIQUE blocks force nearly linear support in every rejecting trace of a small signed circuit with high probability. Perfect matching supplies an efficient control. The bound concerns support, not running time.

## Predicting one-unit extensions of a fixed base · December 23, 2026

[U3695 proof](research/horn_average_decision.md). U3677 now has a fixed binary query distribution where even a small signed advantage can recover every computation cell. The converse uses disjoint binary intervals for the frozen history. The ambient supplied-model extension problem is NP-complete. The equivalence charges retained preprocessing and measures predictors on addresses. **P versus NP remains open.**

## Actual reads after discarding the busiest positions

[Proof](research/trimmed_hankel.md) and [checks](research/trimmed_hankel_check.py). On a Hankel restriction of one-edge coloring, a BSSV rectangle argument forces superlinear actual data probes on almost all x for fixed good headers, even after excluding the busiest n^β coordinates and selecting among 2^(n^β) exact programs each of log-size at most n^β, for fixed 0 < β < 1. The restriction has polynomial circuits. P versus NP remains open.

## Negative switches in HALF-CLIQUE and matrix covers

[Proof](research/forest_switches.md) · [Checks](research/forest_checks.py) · [Ledger](research/forest_index.csv). In polynomial-size NNFs all but polylogarithmically many graph positions must occur negatively. Independent matching blocks force many such labels on one trace. Polynomial-time controls delimit both conclusions. P versus NP remains open.

## Sparse versus full 3DM after adaptive inspection

[Proof and executable check](research/tensor_owners.md). Every short transcript of the tensor adversary preserves arbitrary degree-three supports of linear side, including an NP-complete family. Some legal transcripts limit full 3DM to O(n/√log n) side even for arbitrary single-occurrence placements with constant auxiliary edges. Repeated variables and unrestricted solvers remain open.

## Ranked rereads in degree-four three-coloring

[Proof](research/ranked_rereads.md) and [checks](research/ranked_rereads_check.py). A permutation network transfers Borodin–Razborov–Smolensky Theorem 12 to any chosen subset of ternary data positions. In polynomial-size nondeterministic branching programs only O(4^k k³ log n) positions can have syntactic read ceiling k or less. Maxima can occur on different paths. The programmed masks admit O(n log n) circuits. P versus NP remains open.

## Output refutation width and adaptive descriptions

[Proof and polynomial-time control](research/output_width.md). On the fixed-exponent CLIQUE family the optimal worst-case Resolution width over polynomial-size existential encodings is Θ(k) for the subinput test. A common distribution handles short input-dependent descriptions. Perfect matching also forces polynomial width despite efficient decision.

## Fixed arity and growing signed-power domains

[Proof](research/power_arity_capacity.md) · [Python checks](research/power_arity_capacity_check.py). Two NP-complete subtypes use a single squared NAND inequality, one with normalized signs and one with every integer in a growing signed domain legal through variable powers. For reusable exact projections of the monotone width-$k$ CNF family, with $k=rd$ and fixed target arity $r\ge3$, the worst-case total variable budget is $\Theta(n^d)$, and at that scale the row budget is $\Theta(\binom nk)$. A dynamic subset compiler matches both; for arbitrary truth tables the variable budget is $\Theta(2^{n/r})$. A compiler needs every source-mask bit, yet the corresponding decision circuit is constant on the positive branch and optimally linear across both polarities. These unconditional representation bounds exclude a naive parameter-preserving transfer to circuit-SAT speedups. They do not separate P and NP or overcome the oracle barriers.


## All-field calculus lower bounds and short counting refutations

[Paper](latex/cardinality_sign_control/CardinalitySign.pdf) · [LaTeX](latex/cardinality_sign_control/CardinalitySign.tex) · [Bibliography](latex/cardinality_sign_control/CardinalitySign.bib) · [Finite checks](latex/cardinality_sign_control/audit.py)

On a fixed-incidence NP-complete exact-(2,2) SAT template, an expanding subset-cardinality layout has a control branch with an optimal linear circuit and exponential PC/PCR size over every field on every NO input. The same instances have short Cutting Planes proofs with a reusable prefix and constant-degree real sum-of-squares proofs. P versus NP remains open.

## Partial witnesses at AND gates

[Proof and counterexample](research/and_conflicts.md). An NP-complete matching family passes the same fractional test even on its exposed core. A distribution on maximal NO graphs forces missed conflicts at an internal AND under small monotone corrections. An easy circuit exhibits the same obstruction, limiting the inference to correction cost.

## Fixed host, one read versus two

[Proof](research/fixed_host_reads.md) and [checks](research/fixed_host_reads_check.py). A common coloring survives all data insertions before the trigger. Both decision polarities require exponential DNNFs by separate restrictions. On each control two reads suffice in linear size, despite exponentially many distinct residuals at one gate under semantic decomposition. This bounds compilation, not general running time. P versus NP remains open.

## Full three-dimensional matching after adaptive inspections

[Proof and executable check](research/adaptive_tensor.md). Below n³/4096 adaptive bit inspections an adversary retains full 3DM of side Θ(n/log n) by a count-preserving restriction. Polynomial monotone leaves require Θ(n³) inspections even with a supplied common fractional witness after doubling. A converse explains the logarithm for disjoint same-round ports. Unrestricted P versus NP remains open.

## Decision circuits and Resolution on the same exact-(2,2) formulas

[Paper](latex/tseitin_sign_control/TseitinSign.pdf) · [LaTeX](latex/tseitin_sign_control/TseitinSign.tex) · [Bibliography](latex/tseitin_sign_control/TseitinSign.bib) · [Finite checks](latex/tseitin_sign_control/audit.py)

A connected fixed-incidence NP-complete template has a selector branch with an optimal linear decision circuit. Every negative instance on that branch requires exp(Ω(M/log M)) general Resolution lines, where M is its explicit bit length. Toggling a public charge bit changes two signs and reverses the answer. After indexed initialization a parity update takes a constant number of word accesses. P versus NP remains open.

## Schedule entropy and checkpoint timing in signed-square repairs

[Proof and Python checks](research/signed_square_schedule_entropy.md). At the specified temperature the optimal high-success polynomial-horizon schedule entropy is asymptotic to 3n log₂ n bits on the signed domain. If only checkpoint timing carries feedback, the minimum phase count for polynomial updates has linear order given a target. A linear parity circuit supplies targets on the control family. This is a trajectory bound, with no unrestricted separation.


## Bilinear sign inputs for exact-(2,2) SAT

[Paper](latex/bilinear_sign_exact22/BilinearSign.pdf) · [LaTeX](latex/bilinear_sign_exact22/BilinearSign.tex) · [Bibliography](latex/bilinear_sign_exact22/BilinearSign.bib) · [Finite checks](latex/bilinear_sign_exact22/audit.py)

In the fixed-incidence NP-complete subtype, a restriction of the SAT branch forces at least L+k−1 combined affine probes and AND gates on every YES path, for L products in k blocks. An exact circuit attains the bound. The weighted Fourier transfer gives sharp randomized affine-query and free-affine circuit bounds on a balanced bilinear control. These results also give a near-linear unrestricted gate lower bound for the full subtype. P versus NP remains open.

## Sparse two-matrix covers

[Proof](research/matrix_cover.md) · [Checks](research/matrix_checks.py) · [Index](research/matrix_index.csv). One switch per input, maximum degree four and no repeated vertex pair. Includes coNP-completeness, a monotone circuit lower bound and a near-linear count of distinct negative switch labels for polynomial circuits. The label count does not separate P and NP.

## Negative inputs on individual three-dimensional matching traces

[Proof, dynamic solver and checks](research/transversal_traces/README.md) · U3683–U3685. For polynomial-size NNFs, almost every bare matching of side d forces every accepting trace to use at least d(d−1)(d−2)/(log₂ d)^(5+ε) distinct negative inputs across three different matched edges, for fixed ε > 0 and large d. A polynomial fractional-feasibility control passes every local test. The proof also gives an entropy bound and an NP-complete family with a common fractional witness. No unrestricted time separation follows.

## Signed square repairs and feedback

[Proof and executable checks](research/signed_square_feedback.md). A parsimonious NP-complete signed-square encoding has an exact minimum peak for every batch size. From the all-zero start, predetermined local kernels preserving a common Gibbs law require exponentially many updates for constant success probability at the specified temperature. On a parity subfamily an optimal linear circuit supplies the target, and state-dependent selection among reversible kernels reaches it in polynomial expected time. No unrestricted separation.


## One edge and near-maximal recoloring

[Proof](research/one_edge_switch.md) and [gadget checks](research/one_edge_switch_check.py). Given a proper 3-coloring, feasibility after one prescribed edge insertion is NP-complete even at maximum degree four. Every feasible repair in the reduction changes at least 2N/3 − O(√N) vertices up to global renaming. A compact indexed circuit describes the large forced change. This is an explicit update bound only. P versus NP remains open.

## Adaptive edge inspections before a monotone circuit

[Proof and recursive domain encoding](research/adaptive_matching_leaf.md). An adaptive controller with polynomial-size monotone leaves needs Ω(n²) individual edge inspections on bipartite matching. The adversary preserves a matching problem of order n/log n. The result transfers to a coNP-complete deletion template and already holds on a polynomial-time slice. P versus NP remains open.

## Fixed-incidence exact-(2,2) SAT and parity expansion

[Paper](latex/fixed_sign_exact22/FixedSign.pdf) · [LaTeX](latex/fixed_sign_exact22/FixedSign.tex) · [Bibliography](latex/fixed_sign_exact22/FixedSign.bib) · [Finite gadget audit](latex/fixed_sign_exact22/audit.py)

The compiler gives an NP-complete proper exact-(2,2) 3-SAT subtype with one incidence template per size and two opposite literal signs per data bit. Public, possibly unequal parity blocks give exact weighted adaptive bit-query and certificate costs. In the same template, a parity control requires every free share to be read and has an optimal linear binary circuit. The results concern the explicit encoding and the stated access model. P versus NP remains open.

## One deletion from a critical graph, followed by insertions

[Proof](research/critical_chain.md) and [exhaustive controls](research/critical_chain_check.py). After one fixed deletion, inserting edges among designated vertices gives exactly (q−1)-colorability. A fixed list needs S(n,q−1) complete repairs even for linear insertion budgets. A uniform quadratic circuit generates witnesses on the inputs forcing that bound. P versus NP remains open.

## Repair paths and negative inputs in matching circuits

[Proof, compiler and replay](research/repair_polarity/README.md) · U3678–U3680. For all nine domain and width pairs, one failed clause can coexist with a linear violation barrier along local repair paths. A matching restriction forces many distinct negative inputs in every accepting trace on almost all permutation matrices for polynomial-size NNF circuits. A polynomial-time control shows why this does not separate P from NP.

## Two attainable vector sets and shared circuit inputs

[Proof and executable check](research/attainable_vector_overlap.md). Fixed dimension with bounded unit increments admits type compression. Growing dimension is NP-complete even for two partitions into blocks of at most three ports. On a fixed family with zero or one intersection point, both decision polarities require exponential DNNFs yet have linear circuits with one overlapping AND. This is a restricted separation. P versus NP remains open.


## Guarded coloring and clause deletion

[Proof and circuit](research/guarded_coloring_deletions.md). For each of nine finite-domain widths and domain sizes, minimally UNSAT instances need exp(Ω(N/log N)) general resolution lines in the specified encoding. Their fixed-template UNSAT deletion function takes exactly M−1 binary gates for M clauses. The general decision problem is NP-complete. No unrestricted separation follows.

## Indexed Horn certificates under an adaptive clock · December 22, 2026

[U3677 proof](research/horn_certificate_rate.md). A fixed unique-model Horn formula and its one-unit UNSAT companion have a zero lower certificate rate for either side exactly when both rates tend to zero, equivalently when P differs from NP. The converse uses a shrinking simulation budget and explicit 3-SAT training. **This is an equivalence, with no separation or barrier escape.**

## Charging extension tables at a shared boundary · December 22, 2026

[Paper](latex/extension/Extension.pdf) · [LaTeX](latex/extension/Extension.tex) · [Compiler and usage](latex/extension/README.md) · [Resource ledger](latex/extension/ledger.csv) · [Checks](latex/extension/check.py) · [Results](latex/extension/results.txt)

**U3672–U3676 are scoped results. P versus NP remains open.** Every partial assignment can be tested efficiently on either side alone, yet one joint extension can encode SAT. The paper gives a sharp half-boundary threshold, a preprocessing versus query tradeoff, a dynamic reduction and a deliberately modified sampler. The compiler builds one satisfiable base and a selector per query. Its optional exact evaluator uses exponential space. Inspired by [Konard’s separator analysis](https://github.com/konard/p-vs-np/blob/ecedd2b45f1c524d85c00b2da27a9c140025550c/proofs/experiments/issue532/ideas/Idea26.md).

## One deterministic clock and a SAT error test · December 22, 2026

[Research note PDF](latex/Counterexamples/Counterexamples.pdf) · [LaTeX](latex/Counterexamples/Counterexamples.tex) · [Bibliography](latex/Counterexamples/Counterexamples.bib) · [234-source inventory](latex/Counterexamples/inventory.csv) · [Resource ledger](latex/Counterexamples/ledger.csv) · [Checks](latex/Counterexamples/check.py) · [Results](latex/Counterexamples/results.txt)

**P versus NP remains open.** Start with Section 9, Theorem 9. One fixed deterministic program tests proposed proofs of its own timeout. If it halts by its cap, the last SAT query it recorded is a false NO. Under P = NP the selected solver eventually stabilizes, and a description small enough to fit the search clock would force that impossible halt. The missing theorem is an upper bound on the minimum charged description in the eventual-timeout case. Section 9 gives a sufficient rate depending on the candidate clock.

**What changed.** The construction combines the fixed source of U3483, CAS-17 training and the U3657 projection argument. It allows separate local answers, charges the circuits for choosing them when printed, and avoids requiring an attached resolution proof. Sections 1–8 give a separate, unconditionally satisfiable family recording errors in all returned proposals. Sections 10–14 test sharing, compare the earlier approaches and explain the limits of the fixed-source oracle tests. U3669–U3671 cover the scoped results. No strict implication between the different earlier hypotheses or barrier escape is claimed.

## A decision query for mixed gate dimension · December 22, 2026

[PDF](latex/decision/Decision.pdf) · [LaTeX](latex/decision/Decision.tex) · [Resource ledger](latex/decision/ledger.csv) · [Finite checks](latex/decision/check.py) · [Results](latex/decision/results.txt)

**U3667–U3668 are scoped results. P versus NP remains open.** A SAT query asks whether the sampled clauses admit a model violating a new verifier test. Only input signs vary, so the mixed gate lower bound now applies inside the decision circuit. A polynomial-time membership test has exponentially small error on the specified mixture. Exact answers have polynomial mixed dimension if data-only preprocessing is free. The next step must account for the cost of computing the extension table or exploit additional verifier structure.

## First acquisition on extractor-generated SAT challenges · December 22, 2026

[PDF](latex/acquisition/Acquisition.pdf) · [LaTeX](latex/acquisition/Acquisition.tex) · [Resource ledger](latex/acquisition/ledger.csv) · [Finite checks](latex/acquisition/check.py) · [Results](latex/acquisition/results.txt)

**U3665 and U3666 are scoped unconditional results. P versus NP remains open.** Extractor-generated lists replace random list selection. Charging first acquisition permits cyclic reuse and free release of earlier inputs after the corresponding answers are fixed. Even with arbitrary separate preprocessing, the composed lookup needs more than (R(n−2r)−1)/2 independent mixed gate functions. On U3658 intervals this applies to any satisfying assignment with zero outside the sample. Arbitrary polynomial address extensions use the separate HC68 clean interval premise. Reading the whole generating input fits the bound.

## Shared messages and five batches of Boolean repairs · December 22, 2026

[Note PDF](latex/shared_messages_2026-12-22/Messages.pdf) · [LaTeX](latex/shared_messages_2026-12-22/Messages.tex) · [Finite checks](latex/shared_messages_2026-12-22/check.py) · [Results](latex/shared_messages_2026-12-22/results.txt)

**U3663–U3664 are scoped results. P versus NP remains open.** A shared message must pay for every successful sample in an acyclic set after crediting private updates. With all other samples visible, one XOR can instead transmit the missing data. For direct reads, five offline trials can expose a linear number of independent repairs given a target assignment. These results refine channels 4 and 13 of the audit below. A general solver can read the input directly, and the five trials presuppose a satisfying assignment.

## Forbidden-region audit and dynamic SAT reconstruction · December 22, 2026

[Audit PDF](latex/forbidden_region_audit_2026-12-22/Audit.pdf) · [LaTeX](latex/forbidden_region_audit_2026-12-22/Audit.tex) · [1,691-entry registry snapshot screen](latex/forbidden_region_audit_2026-12-22/registry_screen.csv) · [Newer U-index inventory](latex/forbidden_region_audit_2026-12-22/newer_index_screen.csv) · [Reproduction](latex/forbidden_region_audit_2026-12-22/ledger.py) · [LB040173](LowerBounds/04/LB040173.md)

**Scoped unconditional U3661–U3662. P versus NP remains open.** The screening covers all 16 lower-bound classes and the 20-channel forbidden-region ledger, preserving the model and source scales. No compulsory crossing by an arbitrary polynomial-time SAT solver is established. Theorem 1 extends LB040172 to input-dependent resource budgets: for each fixed positive slack, almost every input in its parity UNSAT family defeats every charged mask-free reconstruction whose shared-description/preprocessing-query product and total-private/query product both lie below the threshold. Corollary 2 couples any fixed finite portfolio on common inputs. Theorem 3 extends HC68 to uniformly sound dynamic admission menus on a single common window of its new scheduled machine. HC69's concurrent rank and suffix-blocker results are included in the source-scale audit. Neither claim supplies the missing coverage or an unconditional separation.

## HC69 · Repair rank in shared Boolean circuits · December 22, 2026

[Manuscript PDF](latex/HC69/HC69.pdf) · [LaTeX](latex/HC69/HC69.tex) · [Bibliography](latex/HC69/HC69.bib) · [Finite checks](latex/HC69/check.py) · [Results](latex/HC69/results.txt) · [Resource ledger](latex/HC69/ledger.csv) · [Checksums](latex/HC69/manifest.json) · [HC68](latex/HC68/HC68.tex) · [Shared selectors](latex/shared_selectors_2026-12-22/Selectors.tex)

**P versus NP remains open.** Theorem 13 and Proposition 14 reduce this route to one designated list per power-of-two length and fixed exponent. It would suffice to produce a cheap consistent selection with few exceptions, a low-rank affine region of successful repairs, or a compact certificate system for the unfinished clauses at every cut. Those constructions remain open for the actual verifier.

**What changes from HC68.** After selecting only one true literal per sampled clause, minimize the rank of the internal gate values over all equivalent binary circuits on the retained addresses. Theorems 1 and 2 give an exact multiplicative-complexity interpretation and a tradeoff with arbitrary omissions. On the enlarged clean-block challenge, each failed trial in Theorem 6 forces a new independent parity equation. With two-address XOR selectors the recorded comparisons form a forest. A trial failure need not be a missed satisfiable instance of the SAT search.

**Projection and scope.** Theorem 9 indexes all stages without recursively multiplying predecessor indices, provided minimal nonextendible patterns have small width and sound shared tags. Theorem 12 proves a separate unconditional interval bound for bounded formal multiplicity. Theorem 15 refutes both oracle lifts of the stated fixed-source conditional implication. It does not prove the ordinary premise.

**Two checks on proposed next steps.** Proposition 17 shows that even under P = NP a verifier running in time $O(2^m)$ can have a unique witness of exponential rank after any quarter of the addresses are removed. Section 13b shows that one first-layer hit would suffice for an error on the original schedule. A modified schedule preserves the long-window argument and always has a YES layer. Neither control forces a miss on the original progression.

## What a shared selector must certify · December 22, 2026

[Manuscript PDF](latex/shared_selectors_2026-12-22/Selectors.pdf) · [LaTeX](latex/shared_selectors_2026-12-22/Selectors.tex) · [Finite checks](latex/shared_selectors_2026-12-22/check.py) · [Results](latex/shared_selectors_2026-12-22/results.txt) · [Ledger](latex/shared_selectors_2026-12-22/ledger.csv) · [Prior work on overlapping verifiers](latex/joint_acceptance_2026-12-22/Joint.tex)

**Scoped unconditional results U3650 through U3654. P versus NP remains open.** The two clauses (A ∨ B ∨ C) ∧ (¬B ∨ C ∨ D) need B only where C is false and A differs from D, holding the other three values fixed. Sharing B across tests can create conflicting requests at a common address.

**What changed.** Theorem 5 lets each ordinary clause cite any one true literal and discard the other answers. On infinitely many YES lengths of the projection verifier every consistent choice has a clause with two selection indicators that are hard to approximate by signed integer products summed across independently chosen balanced cuts. For positive exact-one these indicators are actual answer bits. Lemma 4 pays for full factor tables and computes the consistency tests without checking equivalence to a supplied solver.

**What survives simplification.** Theorem 8 charges only agreement where the selector changes the decision. Proposition 9 permits several gates to be replaced together, with a different balanced partition for each setting. These are rank and representation bounds in the seed parameter. Ordinary circuits can have high rank and the isolated explicit decision instance has exponential length in that parameter.

## HC68 · Synchronized SAT checks and overlapping Boolean updates · December 22, 2026

[Manuscript PDF](latex/HC68/HC68.pdf) · [LaTeX](latex/HC68/HC68.tex) · [Bibliography](latex/HC68/HC68.bib) · [Finite checks](latex/HC68/check.py) · [Results](latex/HC68/results.txt) · [Resource ledger](latex/HC68/ledger.csv) · [Checksums](latex/HC68/manifest.json) · [HC67](latex/HC67/HC67.tex)

**P versus NP remains open.** Theorem 6 proves a dichotomy for one scheduled machine. Either a verified child exposes an actual missed satisfiable parent, or an entire interval $[v,2v]$ consists of YES lengths where the same search refutes every proposal within a common budget. The second alternative also forces strong local bounds near $v$. Theorem 12 makes unbounded progress of the modified clock equivalent to separation. Whether the clock advances without bound is open.

**What changes from HC67.** The three searches now use one schedule. On a block with no error, Theorems 7 and 8 give a single list of original seeds defeating all small ordinary address circuits and lower bounds on distinct answers and corrections even with arbitrary reuse. Proposition 13 reduces one sufficient derivative hypothesis to powers of two. This requires new information about the actual verifier. No unconditional lower bound against unrestricted SAT algorithms follows.

**Overlapping updates.** Theorem 2 reduces $2^d$ choices with affine outputs to at most $1+d+\binom d2+\binom d3$ original clause failures after fixing the read values. The order is tight. Proposition 4 projects an entire block of variables and identifies the indexing cost left by iteration. Proposition 10 incorporates the [joint-verification result](latex/joint_acceptance_2026-12-22/Joint.tex) for correlated requests. Theorem 11 forces errors in a restricted witness bank. The shared XOR control solves all of its instances.

## Acceptance in overlapping Boolean verifiers · December 22, 2026

[Manuscript PDF](latex/joint_acceptance_2026-12-22/Joint.pdf) · [LaTeX](latex/joint_acceptance_2026-12-22/Joint.tex) · [Finite checks](latex/joint_acceptance_2026-12-22/check.py) · [Results](latex/joint_acceptance_2026-12-22/results.txt) · [Proof ledger](latex/joint_acceptance_2026-12-22/ledger.csv) · [Previous local tables](latex/local_tables_2026-12-22/Local.tex)

**Unconditional restricted results, U3638 through U3644. P versus NP remains open.** Two scans with at most four states each can express an NP-complete common-assignment problem. The equivalent OR and positive exact-one construction separates two checks that are easy even with pins.

**What changed since Local.** Theorems 5 and 7 extend the full-seed analysis from tree representations to shared integer circuits. For each fixed K, products can overlap if the sum of the formal input multiplicities stays at most K times the seed length. Even a fixed finite set of integer outputs with a supplied Boolean decoding is allowed. On infinitely many YES lengths every perfect table has some projected answer that resists approximation by circuits of sufficiently small exponential size in the specified model. Theorem 8 uses isolation to make this bit a final decision with the full explicit encoding charged. Theorem 9 quantifies the pins needed by a semantic decomposition of an ordinary circuit. Proposition 10 gives a linear-size circuit where a large decomposition cost is unavoidable.

**Joint exclusions.** Theorem 11 treats correlated groups, including a forced final address. Propositions 13 and 14 give probability and cover bounds under a common hard-set premise. The application to the general SAT-gate tests of Local Theorem 17 still assumes NP = coNP.

**Limit.** An ordinary circuit can reuse values beyond the linear multiplicity budget. The decision reduction also has exponential length in the hierarchy parameter. Neither bound rules out polynomial time in that expanded length.

## HC67 · An internal clock for SAT and a linear hash for proof reconstruction · December 22, 2026

[Manuscript PDF](latex/HC67/HC67.pdf) · [LaTeX](latex/HC67/HC67.tex) · [Bibliography](latex/HC67/HC67.bib) · [Finite checks](latex/HC67/check.py) · [Results](latex/HC67/results.txt) · [Ledger](latex/HC67/ledger.csv) · [Records](latex/HC67/records.json) · [Checksums](latex/HC67/manifest.json) · [HC66](latex/HC66/HC66.tex)

**P versus NP remains open.** The old HC66 trigger would exclude even deterministic 3-SAT time $n^{o(\log\log n)}$. Whether ordinary P ≠ NP implies that old trigger remains open. Theorem 2 gives a counterexample to the converse in a specified oracle model with multilinear extensions.

**What changed.** A new search increases its exponent only on a verified error, using a parent and child SAT test alongside the hierarchy proposals. Theorem 4 proves that unbounded increases are equivalent to P ≠ NP. It does not prove they occur. If the clock stops, the available proposal length is exponential in the block start with a constant exponent. Sections 8–13 give two sufficient conditions using compact variable elimination or many inexpensive XOR differences. Both are open for the actual verifier.

**Unconditional restricted result.** Theorem 12 extends the HC65 dense-set argument to constant-depth modular circuits with cubic polynomial threshold gates at the inputs. On the same weighted sites it also limits the density of inexpensive XOR differences. These hard intervals belong to the restricted checker. They are not identified with the new clock's intervals. The bitstream depth bound in Theorem 8 applies to identity-preserving rewrites with a per-wire probe cap.

## HC66 · A forced YES block and one missed SAT instance · December 22, 2026

[Manuscript PDF](latex/HC66/HC66.pdf) · [LaTeX](latex/HC66/HC66.tex) · [References](latex/HC66/HC66.bib) · [Finite checks](latex/HC66/check.py) · [Results](latex/HC66/results.txt) · [Ledger](latex/HC66/ledger.csv) · [Records](latex/HC66/records.json) · [Checksums](latex/HC66/manifest.json) · [HC65](latex/HC65/HC65.tex)

**Conditional separation only. P versus NP remains open.** HC65 located a crossing between adjacent intervals under a collapse assumption. HC66 schedules a different machine on the same unary source. Theorem 1 forces every nonfinal interval to be YES on its own sufficiently late blocks, unconditionally. Proposition 2a forces an inverse-polynomial fraction of failing seeds for every polynomial-time proof lookup program with a logarithmic description near the start of such a block. The cost includes the program, target, repeated calls and any chosen seed permutation. This is a bound on proof lookup in the specified model.

**The remaining question is whether the missed formula is satisfiable infinitely often.** Theorem 3 selects one explicit 3-CNF per assigned block on which a fixed bounded witness search returns no assignment. If the formula is unsatisfiable, the search finds a real violation of every eligible proposal. Theorem 6 then forces one proof slot to have very few inexpensive XOR comparisons against any common reference. Exact comparisons can share one anchor per connected component of overlapping address sets. The experiments check finite games and counting identities. They do not establish infinitude or an unrestricted circuit lower bound.

## Local tables for projection verifiers · December 22, 2026

[Manuscript PDF](latex/local_tables_2026-12-22/Local.pdf) · [LaTeX](latex/local_tables_2026-12-22/Local.tex) · [Example](latex/local_tables_2026-12-22/example.json) · [Expanded instance, assignment and failure circuit](latex/local_tables_2026-12-22/expanded.json.gz) · [Checker](latex/local_tables_2026-12-22/check.py) · [Results](latex/local_tables_2026-12-22/results.txt) · [Ledger](latex/local_tables_2026-12-22/ledger.csv)

**Conditional separation only. P versus NP remains open.** Theorem 13 keeps the [previous verifier](latex/indexed_exact_one_2026-12-22/Indexed.tex) and adds overlapping subcubes with different free coordinates. One universal sample serves all restrictions, with every match charged even when omitted. Under NP = coNP the verification budget can reach a sufficiently large constant times log n free bits, compared with the previous ordinary circuit scale of sqrt(r) log n on suitable common layouts. Proposition 14 pools adversarial labels across slots. The required coverage remains open. Strict logical weakening and both barrier escapes are unproved.

**What a collapse would imply** (pp. 28–31). Under NP = coNP, infinitely many YES lengths defeat even the indicated local SAT-gate predictors. Under P = NP a single canonical printer selects such lengths. One dense set per hard slot resists every hereditary sound test with the stated one-address circuit budget. Theorems 16 and 17 are conditional converses, not independent separations.

**Unconditional results U3620–U3627.** The positive exact-one reduction uses at most three occurrences across the full expansion. Theorem 11 optimizes over all answer circuits on control families with separate calls. Proposition 12 explains the bypass through cross-call sharing. Theorem 19 forces linear treewidth for some actual projected answer of each perfect table on infinitely many YES lengths. It gives no general gate-count bound.

Run `python3 latex/local_tables_2026-12-22/check.py` from the repository root. The example checks all 16 primary tables on a two-bit seed space. It is a finite control.

## Indexed verification for exact-one constraints · December 22, 2026

[Manuscript PDF](latex/indexed_exact_one_2026-12-22/Indexed.pdf) · [LaTeX](latex/indexed_exact_one_2026-12-22/Indexed.tex) · [Paired instance and circuit](latex/indexed_exact_one_2026-12-22/example.json) · [Checker](latex/indexed_exact_one_2026-12-22/check.py) · [Results](latex/indexed_exact_one_2026-12-22/results.txt) · [Source and cost ledger](latex/indexed_exact_one_2026-12-22/ledger.csv)

**Conditional separation only. P versus NP remains open.** Theorem 15 retains the [previous paired verifier](latex/paired_verification_2026-12-22/Paired.tex) and adds shared proofs and approximate local Boolean circuits with unrestricted depth. The fast check for the ordinary circuit option uses a collapse assumption. Proposition 16 combines the [HC65](latex/HC65/HC65.tex) adversarial prediction argument with direct comparisons on the starting cells alone, at a different scale and accuracy. No one has established the required coverage on the lengths selected by every canonical printer. Strict logical weakening for this fixed verifier and both barrier escapes remain unproved.

**What changed unconditionally (U3614–U3619).** Sparse comparisons extend the U3590 disjoint-cell bound from a fixed fraction below one third to any fixed fraction below one half, allowing different numbers and positions of fixed bits. For suitable common layouts, the read-once bound reaches C sqrt(r log n) free bits. Theorem 12 gives a linear shared proof versus 2^Theta(sqrt(m)) flat records on one fixed circuit. This comparison concerns proof formats on that implementation. The positive exact-one reduction preserves per-seed soundness and unique perfect extension, with no bounded-occurrence claim.

Run `python3 latex/indexed_exact_one_2026-12-22/check.py` from the repository root to verify the example and reproduce the finite tests.

## HC65 · Adversarial labels on dense sets of proof queries · December 22, 2026

[Paper (PDF)](latex/HC65/HC65.pdf) · [LaTeX](latex/HC65/HC65.tex) · [References](latex/HC65/HC65.bib) · [Checker](latex/HC65/check.py) · [Results](latex/HC65/results.txt) · [Indexed example](latex/HC65/rows.json) · [Cost ledger](latex/HC65/ledger.csv) · [Checksums](latex/HC65/manifest.json) · [HC64](latex/HC64/HC64.tex)

**Conditional separation only. P versus NP remains open.** HC65 retains HC64 and proves a new sufficient condition. HC64’s small-set criterion asked for an excluded labeling on every small set. Here a fraction of samples in every dense address subset suffices, with a bounded loss on actual verifier visits. A circuit can index earlier proof rows instead of listing a long derivation. Each verification record pays for its own size, including copies of shared terminal circuits. Theorem 6 separates the two exclusion rules on a unique-solution control even at exponential HC64 budget. Strict logical weakening on the fixed hierarchy family is unknown.

**What is unconditional.** Theorem 5 gives one dense set per difficult site on which almost every tuple survives all labels for each sound test with small fixed-depth modular one-address restrictions. Theorems 6 and 7 give the path example and a separate unary source with entire missed YES intervals. The restricted checker crosses its budget between adjacent YES intervals on a progression of blocks. Theorem 8 derives a corresponding transition for the more general checker **assuming NP = coNP**. Ruling out that transition at the stated quantifiers would suffice for separation. The fixed-verifier oracle tests in Section 14c do not settle either barrier for a complete proof.

## CAS-18 · Sparse computation tests and positive exact-one SAT · December 22, 2026

[LaTeX manuscript](latex/cas18_sparse_times_2026-12-22/CAS18_Sparse_Times.tex) · [Finite checks](latex/cas18_sparse_times_2026-12-22/check.py) · [Gadget and budget checks](latex/cas18_sparse_times_2026-12-22/check_addendum.py) · [Results](latex/cas18_sparse_times_2026-12-22/results.txt) · [Cost ledger](latex/cas18_sparse_times_2026-12-22/ledger.csv) · [File digests](latex/cas18_sparse_times_2026-12-22/SHA256SUMS)

**Conditional separation only. P versus NP remains open.** CAS-18 keeps the fixed CAS-17 computation and adds a sufficient route through weak predictions at distinct active times. Predictors may abstain, and separate support trees at individual times need no shared query generator. Under P = NP, one head-record bit at each sufficiently large scale defeats all the stated budgets on disjoint samples within a residue class for each allowed stride. The sufficient hypothesis is open. Strict logical weakening on the fixed run has not been established.

**Unconditional results U3607–U3609.** A binomial bound and a tree-dependent recursion remove adaptive queries from ranked supports. A parsimonious local encoding moves the paired instances into positive exact-one SAT with at most four occurrences per variable and preserves indexed assignment circuits in both directions. The ambient language is NP-complete and the generated promise retains its Horn structure. The stated fixed-source oracle lifts fail, while the missing compression step has neither a nonrelativizing nor a nonalgebrizing proof.

## Parity changes in shared SAT verification · December 22, 2026

[Two-page proof](latex/parity_chain.pdf) · [LaTeX](latex/parity_chain.tex) · [Exhaustive checks](latex/parity_check.py)

**Unconditional finite result U3606. P versus NP remains open.** Instead of requiring all witness intersections to cancel, count the maximum number of parity changes as witnesses cover more instances. Its parity gives the exact collective answer. For k changes on q instances, at most min(rank, floor(k log₂(q+1))) witnesses suffice. This gives a dynamically sized SAT threshold circuit. The upper bound on the maximum still requires a negative answer, and the explicit verifier cost remains.

## Adversarial check banks and dynamic affine parity · December 22, 2026

[Conditional paper (PDF)](latex/adversarial_bank_2026-12-22/Bank.pdf) · [LaTeX](latex/adversarial_bank_2026-12-22/Bank.tex) · [Finite checks](latex/adversarial_bank_2026-12-22/check.py) · [Results](latex/adversarial_bank_2026-12-22/results.txt) · [Resource ledger](latex/adversarial_bank_2026-12-22/Ledger.csv) · [Previous U3582–U3583](latex/rank_refinement_2026-12-22/Refinement.tex)

**Conditional separation only.** The enlarged hypothesis H_bank retains the prior direct tag-SAT and rank-refinement branches (the latter by L=0). It adds a rank-free branch where a charged, tag-dependent adversarial selector hits every bad tag and its composite failure function has low Boolean degree in the seed bits, not the tag bits. A single fixed bank of O(2^k poly(b)) seeds then gives one exact residual SAT query, even with enormous original check rank. The hybrid leaves only a sparse exceptional domain for triangular-rank refinement. An additional dynamic XOR-of-affine-indicators route, transferring earlier U0921, detects arbitrarily sparse nonzero sections by odd parity in a fixed bank of affine hash buckets, with charged shared coefficient generation and Gaussian elimination. All three routes retain the same matched clock and marked-policy verifier.

**Significant format improvement.** U3602–U3605 give exact bank and hybrid compression, a high-rank/low-seed-degree control, a collapsing-oracle list-counting test and the dynamic affine parity transfer. Strict logical weakening on the actual matched run remains unproved. SAT-derived selectors alone can incur a p-squared exponent, so P=NP and PH collapse have not supplied the required affordable ordinary coverage. Neither nonrelativization nor nonalgebrization is established.

**Finite checks.** All 65,535 nonzero four-variable ANFs, 512 fixed sections, a rank-64 hostile refinement control, point selectors through q=9, a rank-8 hybrid tail, and 67,200 exact affine parity comparisons passed. These checks do not establish asymptotic representation coverage.

## Witness frontiers and one fixed adversarial SAT miter · December 22, 2026

[Conditional paper (PDF)](latex/witness_frontier_2026-12-22/Frontier.pdf) · [LaTeX](latex/witness_frontier_2026-12-22/Frontier.tex) · [Defective circuit](latex/witness_frontier_2026-12-22/defective.json) · [SAT miter](latex/witness_frontier_2026-12-22/defective.cnf) · [Repaired circuit](latex/witness_frontier_2026-12-22/repaired.json) · [UNSAT miter](latex/witness_frontier_2026-12-22/repaired.cnf) · [Checks](latex/witness_frontier_2026-12-22/check.py) · [Results](latex/witness_frontier_2026-12-22/results.txt) · [Cost ledger](latex/witness_frontier_2026-12-22/ledger.csv) · [Previous U3584–U3585](latex/exact_descent_2026-12-22/Descent.tex)

**Conditional separation only.** Theorem 5 replaces universal printer/descent coverage in the concrete U3585 prefix-SAT specialization of U3584 with infinitely many satisfiable instances of one fixed, explicitly compiled 3-CNF sequence. The specialized old premise implies the new premise; on the fixed printer defect existence and certified descent agree given its charged headroom. Strict logical weakening is unknown, and this comparison does not generalize to arbitrary PH tests. The growing clock makes this sufficient premise potentially stronger than P ≠ NP itself.

**What improves.** U3599–U3601 establish one-sided verified witness closure, an exact prefix-frontier minimum for explicit batch repairs, fully charged forward and reverse circuits for compressed repairs, and exclusion of every fixed polynomial-time unary printer of verified counterexamples at sufficiently large scales. Theorem 2 prices explicit records, not gates; Proposition 3 has an exponential frontier with a small shared indexed bank. The finite-cap direction matters: if every incorrect circuit admits strict repair within the cap, a correct circuit fits the cap. Arbitrary same-cap repair is not a circuit lower bound.

**Checks and limits.** 11,136 one-sided states and 411,011 bank augmentations checked, including exact minima; explicit 3-CNF miters for a three-variable clause distinguish the defective circuit (SAT) and its repaired circuit (UNSAT). These are finite checks only. No proof of infinitely many defects, nonrelativization, or nonalgebrization is obtained.

## HC64 · From local SAT tests to proof circuits · December 22, 2026

[21-page paper](latex/HC64/HC64.pdf) · [LaTeX](latex/HC64/HC64.tex) · [Circuit and trace](latex/HC64/circuit.json) · [3-CNF](latex/HC64/parity.cnf) · [Joint 3-CNF](latex/HC64/joint.cnf) · [UNSAT pin](latex/HC64/wrong_pin.cnf) · [Checks](latex/HC64/check.py) · [Results](latex/HC64/results.txt) · [Ledger](latex/HC64/ledger.csv) · [Previous HC63](latex/HC63/HC63.pdf)

**Conditional only. P versus NP remains open.** Theorem 8 gives H63 ⇒ H64 ⇒ P ≠ NP. HC63 is retained. The new construction builds a 3-CNF and a circuit assigning its variables together. Each seed partition changes one free coordinate at a time until it agrees with a shared address partition. For N cells per layout, each transition needs at most 2N comparisons instead of a possible N² direct cell pairs. The intermediate descriptions are fully charged and may be expensive. Strict logical weakening on the fixed source is unknown.

**What improves.** Theorem 9 constructs local predictors from small rejected partial assignments. Rejection may use a small unsatisfiable subformula or a locally verified change that makes every competing solution earlier in lexicographic order. Proposition 12 needs just one true literal with an affordable path per clause on a common set of seeds. Obtaining this coverage on the fixed verifier remains open. A stronger all-sufficiently-large-YES-lengths assumption would imply NP ≠ coNP by Theorem 10. Neither class separation follows unconditionally.

**Unconditional scope.** Theorems 3 and 13 give weighted lower bounds for exact and approximate tree representations from logarithmic through linear numbers of free coordinates. They do not imply unrestricted circuit lower bounds. Section 19 supplies an independent, small parity example with a three-XOR assignment circuit and a unit-propagation refutation after a conflicting pin.

## Changing 3-CNFs and their assignment circuits · December 22, 2026

[Conditional proof (PDF)](latex/sat_moves_2026-12-22/Moves.pdf) · [LaTeX](latex/sat_moves_2026-12-22/Moves.tex) · [Example circuit](latex/sat_moves_2026-12-22/example.json) · [SAT](latex/sat_moves_2026-12-22/example_0.cnf) · [UNSAT](latex/sat_moves_2026-12-22/example_1.cnf) · [Checks](latex/sat_moves_2026-12-22/check.py) · [Results](latex/sat_moves_2026-12-22/results.txt) · [Cost ledger](latex/sat_moves_2026-12-22/ledger.csv)

**Conditional separation only.** Theorem 6 gives **H_meet ⇒ H_move ⇒ P ≠ NP** on the same fixed program and prescribed word as [U3573–U3579](latex/horn_meeting_2026-12-22/Local_Horn.tex). H_move is open. If the program eventually returns zero, the new hypothesis asks for short descriptions at infinitely many lengths for either the true gate assignment or a changing sequence of width-three formulas refuting the opposite pin. Equation (6) charges growing quantifier depth. The expanded pinned instances themselves are easy by forward evaluation.

**What improves.** We borrow the pairing idea from [CAS-17](latex/cas17_paired_diagonal_2026-12-22/CAS17_Paired_Diagonal.tex) while keeping the earlier Horn program. Theorem 2 converts the old certificates to a width-three sequence. At each step one common assignment map per branch must justify every new clause using at most eight old clauses per target plus the branch controls. Maps may be chosen independently for different branches and steps. The shared formula sequence is charged. Theorem 4 also accepts sparse, noisy predictions of masked measurements of either table under (4)–(5). Recovery uses polynomial nonuniform advice with no polynomial factor in inverse coverage. This extends the error-free chart argument and improves the sufficient field dependence of U2615 for a polynomial-size conclusion.

**Where the comparison stops.** Theorem 3 converts exact chains with up to four quantifier blocks back to the old cost without P = NP. The same holds for noisy chains with up to three blocks by Theorem 4. Strict weakening of the full hypothesis is unknown. No claim of an unconditional separation or a general escape from relativization or algebrization is made. The finite tests cover 1,024 paired challenges, assignment changes, narrow inference rules and small-field checks. They do not test H_move.

## Verifying a candidate SAT assignment from both directions · December 22, 2026

[21-page manuscript](latex/paired_verification_2026-12-22/Paired.pdf) · [LaTeX](latex/paired_verification_2026-12-22/Paired.tex) · [Example formula and circuits](latex/paired_verification_2026-12-22/pair.json) · [Checks](latex/paired_verification_2026-12-22/check.py) · [Results](latex/paired_verification_2026-12-22/results.txt) · [Source ledger](latex/paired_verification_2026-12-22/ledger.csv)

**Conditional separation. P versus NP remains open.** Starting with [Local demands](latex/local_demands_2026-12-22/Demands.pdf), we build an explicit width-three SAT instance and clause-failure circuits on the same proof addresses. The circuit supplies witness bits for a specified instance. The succinct generator is the input to the fast verifier. Theorem 11 retains the earlier local-demand option and still requires an unproved assertion about the output lengths of canonical proof printers.

**Forward verification.** Approximate scores can disagree across cells. Lemmas 1–4 charge disagreement by address frequency and evaluate the losses through separately ordered tensor contractions. On infinitely many YES lengths, Theorem 10 bounds the total mass of disjoint easy cells by 2/n^10 for any common codimension below (1/3 − γ)n with fixed positive γ. Each local approximation uses a real combination of explicitly described dyadic trees with the stated normalized L6 error. [HC63](latex/HC63/HC63.pdf) used exact binary-field tests up to n/5. The representation models differ. Proposition 13 gives a further bound on the Fourier spectral norm of nearby signs.

**Backward verification.** The checker pays for the assignment circuit once and for the local proofs actually supplied. Theorems 8 and 11 allow sparse partial gate proofs on disjoint boxes without a small algorithm generating the communication protocol. Proposition 9 counts the input assignments left after observing crossing values. Proposition 12 tests two specified oracle lifts. There is no unrestricted circuit lower bound or completed barrier escape. The example and tests are finite controls. Independent review is pending.

## Certified strict descent and joint SAT circuit repair · December 22, 2026

[Conditional proof](latex/exact_descent_2026-12-22/Descent.pdf) · [LaTeX](latex/exact_descent_2026-12-22/Descent.tex) · [Checks](latex/exact_descent_2026-12-22/check.py) · [Results](latex/exact_descent_2026-12-22/results.txt) · [Ledger](latex/exact_descent_2026-12-22/ledger.csv)

**Conditional separation only. P versus NP remains open.** This improves [U3537](latex/bias/Bias.tex) by replacing its common relative statistical excess and dense terminal relation with exact strict descent certified by a short injection omitting one tape. The original premise implies the new premise; a hybrid mode even retains the original test. The sink may have density 2^(-N), and the local comparison can detect an exponentially small difference. Strict logical weakening of the universal printer premises is unknown.

**Unconditional results.** Theorem 1 equates universal certified descent to nonempty PH search without an eventual selector. Theorem 2 repairs a defective prefix-SAT circuit along its ancestor chain with O(input width) added gates while strictly shrinking the semantic defect set; an ordinary 3-CNF miter authenticates an injection for a polynomial-time test. The invariant survives semantic-preserving refactoring. The repair need not fit a saturated encoding cap, and universal printer descent and both barrier escapes are open. Finite checks: 262,144 injection miters, 2,048 prefix truth cases and 7,168 strict repairs.


## Rank-bounded counterexample refinement · December 22, 2026

[Paper (PDF)](latex/rank_refinement_2026-12-22/Refinement.pdf) · [LaTeX](latex/rank_refinement_2026-12-22/Refinement.tex) · [Finite checks](latex/rank_refinement_2026-12-22/check.py) · [Results](latex/rank_refinement_2026-12-22/results.txt) · [Cost ledger](latex/rank_refinement_2026-12-22/Ledger.csv) · [Previous Active Basis](latex/rank_refinement_2026-12-22/prior/Active_Basis.tex) · [Previous Tag Projection](latex/rank_refinement_2026-12-22/prior/Tag_Projection.tex)

**Conditional separation. P versus NP remains open.** Instead of scanning all predecessor/tag transcripts, refine only at a surviving candidate's failed check. A triangular binary evaluation minor bounds the number of refinements by the actual rank R, even with adaptive controlling inputs. Keep cheap nonlinear restrictions rather than requiring cubes. With shared preprocessing A, indexed evaluation h, and solver exponent p, both residual size and policy size are charged; the latter is at most [A + (R+1)^(p+1) + (R+1)(h+1)^p] poly(log B). The original B clock is unchanged. The earlier affordable projection criterion implies the revised criterion by retention as an alternative. The new region and the exponential control-family gap are significant improvements, but strict weakening on the actual matched runs and coverage of those runs are unproved.

**Unconditional results U3582–U3583.** Every appended failure increases rank. Complementary parity gives two exact residual refinements versus 2^q single-check cube refinements, while point indicators force 2^q exact-check refinements. The paper also rules out universal polynomial-in-descriptor rejecting-policy coverage under P=NP using the deterministic time hierarchy. The oracle comparison only tests the ordinary gate-count step, and neither barrier bypass is established.


## CAS-17 · Paired SAT/UNSAT diagonal with ranked macro-support · December 22, 2026

[LaTeX paper](latex/cas17_paired_diagonal_2026-12-22/CAS17_Paired_Diagonal.tex) · [Finite checks (Python)](latex/cas17_paired_diagonal_2026-12-22/check.py)

**Conditional only. P versus NP remains open.** Compared with CAS-16 (U3478), CAS-17 uses one fixed, solver-independent pair of ordinary width-three CNFs sharing a computation tableau. Under P = NP, one member is uniquely SAT and the other UNSAT, yet simultaneously no small indexed SAT assignment circuit, adaptive ranked macro-support, adaptive indexed resolution refutation, or PA proof of the actual output fits an exponential-in-local-scale budget. The new macro format permits independent local support circuits for every outer marked vertex; strict native ranks enforce soundness. A finite explicit-data family separates it from flat no-split support, not from the entire adaptive CAS-16 format. The new hypothesis H_pair needs only one admitted mode infinitely often on this fixed pair when its output stabilizes. CAS-16 H implies H_pair; strict logical weakening is unknown, and no comparison with the separate E37 fixed-family premise is claimed. Explicit EXP-oracle and multilinear-extension countermodels refute the specified lifted implications, not an unconditional barrier escape. LaTeX compiled locally; 128 paired model checks and 6,806 outer-mask checks across 180 DAGs passed. Independent proof review pending.

## Forward and backward certificates for one Horn computation · December 22, 2026

[13-page proof](latex/horn_meeting_2026-12-22/Local_Horn.pdf) · [LaTeX](latex/horn_meeting_2026-12-22/Local_Horn.tex) · [Bibliography](latex/horn_meeting_2026-12-22/local_refs.bib) · [Tests](latex/horn_meeting_2026-12-22/check.py) · [Results](latex/horn_meeting_2026-12-22/check_results.txt) · [Ledger](latex/horn_meeting_2026-12-22/ledger.csv)

**Conditional separation. P versus NP remains open.** The new hypothesis H_meet concerns just one word per length, a fixed program followed by zeros. If it eventually always returns zero, the hypothesis asks for subexponential descriptions along an unbounded subsequence. Theorem 5 proves that P = NP would instead force eventual zero with exponentially large descriptions at every sufficiently large length.

**What improved over [U3481 and U3482](latex/punctured_horn_2026-12-21/Punctured_Horn.tex).** The former hypothesis H ranged over every qualifying program and allowed three global proof formats. We use the finite testing idea of [E37–E45](latex/adaptive_horn_2026-12-21/Adaptive_Horn.tex) to fix the program before choosing a solver. Theorems 2 and 4 and Lemma 6 convert all three routes to proofs between tape-row conditions on the prescribed word. H implies H_meet for the stated simulator. Strict weakness is unknown. The new measure charges the shared boundary description and the largest local proof. Different blocks can have independent proofs. It permits explicitly wired bounded-quantifier queries, and gives no fast evaluation algorithm for a boundary circuit.

**Where the two directions meet.** For the exact computation, both outer blocks have short proofs. Theorem 7 shows moving the middle check to any other interior time changes its description cost by at most polynomial overhead. Proposition 8 gives another route using overlapping constraints and assignment-dependent choices. Finding short descriptions on the fixed program remains open. Section 9 rules out two specified oracle extensions with the ordinary source held fixed. A general barrier bypass is unproved.

## HC63 · Local proof claims on seed subcubes · December 22, 2026

[22-page paper](latex/HC63/HC63.pdf) · [LaTeX](latex/HC63/HC63.tex) · [Checks](latex/HC63/check.py) · [Results](latex/HC63/results.txt) · [Ledger](latex/HC63/ledger.csv) · [HC62](latex/HC62/HC62.pdf) · [Whole-cube demands](latex/local_demands_2026-12-22/Demands.pdf) · [Earlier rank proof](latex/change_rank_2026-12-22/Changes.pdf)

**Conditional separation only. P versus NP remains open.** Theorem 12 proves H62 ⇒ H63 ⇒ P ≠ NP. H63 retains HC62’s shared circuit and counted guard. It also accepts partial claims about individual literals. Each occurrence may choose a different tree and leave some seeds unanswered. The checks still enforce a single value per address across independent seeds. Proposition 13 permits separate ordinary circuits on different seed subcubes and charges both the overlapping pairs and the seeds lost to disagreements. The required construction on infinitely many printing lengths remains open. Strict logical weakening of H62 is unknown.

**Unconditional bounds for the fixed projection verifier.** Theorem 7 extends the whole-cube comparison in U3567 to disjoint seed subcubes and allows claims to use bits ignored by their queries. On infinitely many YES lengths, in any partition fixing at most ⌊n/8⌋ bits per cell, at most an n⁻¹⁰ fraction of cells admit low-rank covers honest for any one fixed table. For complete answers the range extends to ⌊n/5⌋. Proposition 16 extends the density bound to repeated inputs for a smaller positive fraction of fixed bits. Theorem 15 adapts U2626 to show that polynomial sums of integer tables of parity measurements require nearly n measurements in some term under the stated correction budget. Section 19 explains why large width alone gives no unrestricted gate lower bound.

## Local demands for one proof table · December 22, 2026

[20-page paper](latex/local_demands_2026-12-22/Demands.pdf) · [LaTeX](latex/local_demands_2026-12-22/Demands.tex) · [Finite checks](latex/local_demands_2026-12-22/check.py) · [Results](latex/local_demands_2026-12-22/results.txt) · [Source ledger](latex/local_demands_2026-12-22/ledger.csv) · [Earlier aligned test](latex/change_rank_2026-12-22/Changes.pdf)

**Conditional separation. P versus NP remains open.** This advances the projection-verifier argument in Theorem 14 and Proposition 15 of the earlier rank paper. Each literal may now choose an independent variable tree, repeat inputs and request an answer only when needed. Opposite requests are checked for collisions even across different seeds. A shared decoder can instead justify acceptance by local proofs. The old aligned test remains available at its original threshold.

**Unconditional results for the fixed verifier.** On infinitely many YES lengths, Theorem 7 forces exponential dimension for consistent covering demands with linearly many leaves per tree. Polynomial dimension requires at least (1/6 − o(1)) n log₂ n leaves in some tree. Proposition 8 forces a single projected answer of exponential binary cut rank on every read-once tree for each perfect table. Proposition 9 shows why this alone gives no general circuit lower bound.

**Working backward from a failed clause.** Lemma 6 counts certified seeds using two sorted lists of messages. The circuit can leave irrelevant signals undecided. Each direction pays separately for its transmitted bits, and all encoding and checking costs are charged. Theorem 10 still needs the open printer hypothesis on page 17. Proposition 11 shows why two specified oracle versions of the argument fail. Neither barrier has been overcome for a full separation.

## The rank of permission changes in a rejecting computation · December 22, 2026

[22-page paper](latex/change_rank_2026-12-22/Changes.pdf) · [LaTeX](latex/change_rank_2026-12-22/Changes.tex) · [Checks](latex/change_rank_2026-12-22/check.py) · [Results](latex/change_rank_2026-12-22/results.txt) · [Source ledger](latex/change_rank_2026-12-22/ledger.csv) · [Earlier local support proof](latex/acceptance_support_2026-12-22/Support.pdf)

**Conditional separation. P versus NP remains open.** The earlier class criterion counted different residual functions. Theorem 8 allows a small binary span of those functions, even when the number of distinct rows is exponential. Theorem 1 gives a simpler sufficient condition on the rank of changes in the allowed windows. Under the direct compiler the gates needed for the algebraic proof can be included in an equivalent invariant, leaving the checker on ordinary resolution. The proof pays for every such gate. The subexponential rank bound for the unmodified evaluator is open.

**Unconditional results.** Proposition 9 separates the two representations on a specified predicate. Theorem 12 shows that even many independent factors can fail on a modified simulator. Theorem 14 applies the approach to the [HC62 projection verifier](latex/HC62/HC62.pdf). On infinitely many YES lengths every perfect proof table has some clause requiring exponential binary rank in its aligned address trees. This concerns the function under a specific alignment, with no general circuit lower bound claimed.

## HC62 · Certifying acceptance without choosing a gate trace · December 22, 2026

[Fourteen-page paper](latex/HC62/HC62.pdf) · [LaTeX](latex/HC62/HC62.tex) · [Checks and ledger](latex/HC62/) · [Previous HC61](latex/HC61/HC61.pdf)

**Conditional only. P versus NP remains open.** HC61 used local gate claims. HC62 separates a small counted condition from a larger proof that it implies acceptance. That proof can remove the gate claims entirely. A moment test can count seeds with many valid local witnesses without computing a selector. The total record and semantic-check budget is 2^n / n^12. HC61’s G implies H62, and H62 implies P ≠ NP. The missing step is obtaining affordable certificates from a uniform printer. Strict separation of the hypotheses is unknown.

**Unconditional results.** Theorems 7 and 10 give a size versus induced-width tradeoff even for the rejection formula of one verifier clause, with separate elimination orders as in U3547. Theorem 8 counts all jointly compatible assignments across overlapping seeds. The adaptive SAT bound in Proposition 9 requires the stated SAT running time.

## Discarding information irrelevant to acceptance · December 22, 2026

[17-page paper](latex/acceptance_support_2026-12-22/Support.pdf) · [LaTeX](latex/acceptance_support_2026-12-22/Support.tex) · [Reproducible checks](latex/acceptance_support_2026-12-22/check.py) · [Results](latex/acceptance_support_2026-12-22/results.txt) · [Source ledger](latex/acceptance_support_2026-12-22/ledger.csv) · [Earlier address criterion](latex/unresolved_addresses_2026-12-22/Addresses.pdf)

**Conditional separation. P versus NP remains open.** Theorems 2 and 3 keep the proof-gated evaluator and its explicit resolution checker. A conjunction can use a different predicate for each local case. Each predicate can have its own address partition and variable tree. Verification adds the costs of the cases. It need not bound the joint residual functions of all predicates. The previous forest premise suffices, and a control predicate exhibits an exponential representation gap. Strict weakness on the diagonal run is unknown.

**Unconditional results.** For a fixed schedule of $M$ intervals at window length one, Theorems 4 and 5 decide whether any allowed symbol sets suffice, remove restrictions irrelevant to rejection, and construct a proof on success in $O(M^{3/2}\operatorname{poly}(n))$ deterministic multitape time with the direct numbering convention. Each interval predicate has constantly many residual states. The authentic computation gives $M\le L+2T$, still exponential. Proposition 6 forces losses of permitted words along one path ending at the output. The missing bound concerns the total description and verification cost across the factors. Proposition 10 tests two specified oracle extensions of the conditional argument.

## Verifying local windows with unresolved address bits · December 22, 2026

[12-page paper](latex/unresolved_addresses_2026-12-22/Addresses.pdf) · [LaTeX](latex/unresolved_addresses_2026-12-22/Addresses.tex) · [Checks and ledger](latex/unresolved_addresses_2026-12-22/) · [Previous gate-split proof](latex/gate_splits_2026-12-22/Splits.pdf)

**Conditional separation only.** The earlier graph criterion required sublinear residual width. With subexponential descriptions, Theorem 2 allows $q+h\le(1-\epsilon)n/d$ for $q$ split variables and induced width $h$. The more general condition sums the cost $2^h$ over branches. The previous ranked premise implies this one. Strict logical weakness on the fixed source is unknown.

**Leaving the address unresolved.** Theorems 4 and 5 use XORs among high coordinates and five carry or comparison checkpoints in a direct compiler. In every XOR class one arithmetic case keeps both values of every free address bit and covers at least $1-5/(n+2)^3$ of legal step addresses. The bits can be correlated. The remaining patterns are also verified. The small invariant and residual-function bound remain open. Theorem 7 shows why correct simulator outputs alone cannot force that bound.

## HC61 · Shared gates and partial proof traces · December 22, 2026

[Ten-page paper](latex/HC61/HC61.pdf) · [LaTeX](latex/HC61/HC61.tex) · [Checks and ledger](latex/HC61/) · [Previous HC60](latex/HC60/HC60.pdf)

**Conditional only. P versus NP remains open.** HC60 used one linear sign and a fixed fractional improvement. HC61 allows an arbitrary-depth Boolean DAG within the description cap. Each slot can leave unused gates silent. Four local clauses per gate and slot check every assertion. The sharper test requires no fixed fractional margin. J implies G, and G implies P ≠ NP. Strict separation of the hypotheses is unknown.

**Gate structure.** Theorem 6 forces exact HC60 projection when bounded branching traces across a fixed number of regions have enough joint completion probability. Repeated demands for the same cut signal at the same address are paid once. On infinitely many hard YES lengths, every eligible decomposition of every perfect proof circuit obeys the reverse bound. Proposition 7 drops the region limit with short supplied claims. Extracting such data from arbitrary uniform printers remains open.

## Gate splits in ranked resolution · December 22, 2026

[12-page paper](latex/gate_splits_2026-12-22/Splits.pdf) · [LaTeX](latex/gate_splits_2026-12-22/Splits.tex) · [Checks and provenance](latex/gate_splits_2026-12-22/) · [Earlier ranked version](latex/ranked_clauses_2026-12-22/Ranked.pdf)

**Conditional separation only.** The original program, checker and clock are unchanged. U3533 allowed $2^{\lfloor n/(4d)\rfloor}$ essential clauses. Sorting requests for earlier lines removes quadratic scans. With $2^{o(n)}$ local descriptions the new theorem allows up to $2^{(1-\epsilon)n/d}$ weighted cases for each fixed $0<\epsilon<1$. Different clauses can split on different wires. The old premise implies the new one. Existence of the ordinary certificates and strict logical weakness on the fixed inputs are open.

**Oracle tests.** For the specified fixed-source lift, one Boolean oracle collapses both target separations. Even without case splits, a supplied true invariant with constant gate-incidence pathwidth requires at least $(T+1)L$ query and answer bits to certify under soundness for finite oracle changes, including multilinear queries. This distinguishes an ordinary proof step from its two oracle versions. It does not bound all invariants or establish either barrier bypass for a completed P versus NP proof.

## TR92–TR95 · Local conservation without endpoint recovery · December 22, 2026

[Seven-page paper](latex/TR92_local_flow/TR92.pdf) · [LaTeX](latex/TR92_local_flow/TR92.tex) · [Checks](latex/TR92_local_flow/check.py) · [Results](latex/TR92_local_flow/results.txt) · [Ledger](latex/TR92_local_flow/ledger.csv)

**Conditional only. P versus NP remains open.** We prove [TR88’s C](latex/TR88_cancellation/TR88.tex) ⇒ F ⇒ P ≠ NP. Direct pairing is replaced by local incoming and outgoing weights. A short circuit can now certify cancellation along paths of exponential length without computing their endpoints. The proof adapts [HC58](latex/HC58/HC58.tex) to remove arbitrary real coefficients even with exponentially many residuals.

**Why this changes the comparison.** Relative to one Boolean oracle, a single local flow succeeds on a fixed family of pairs where every polynomial-size direct pairing fails eventually. This separates local certificate formats in the oracle model only. The example has an easy minimum printer. F still requires one ordinary fixed rule forcing defeats of every polynomial-time printer infinitely often. Page 7 explains why testing only final 3DM witness validity gives no gain. No unconditional separation or barrier bypass is claimed.

## Complementary circuits with one fixed reference

[Three-page conditional proof](latex/complementary_comparison.tex) · [Previous one-record proof](latex/one_forbidden_record.tex)

**P versus NP remains open.** The earlier premise required an authenticated forbidden partial assignment under a 2^n bit cap. This version also accepts an indexed proof of any explicit whole-table comparison that rejects at least one alternative right table with the actual left table fixed. The cap rises to 2^(2n) bits. The diagonal pays for computing the reference and searching the full witness. The old premise implies the new one through the retained record mode. Strict weakening is unknown. A hardwired complement loses the ability to reproduce the alternative. Compact proof existence and both barrier escapes remain open.

## HC60 · Common signed tests for adaptive repairs · December 22, 2026

[Eight-page paper](latex/HC60/HC60.pdf) · [LaTeX](latex/HC60/HC60.tex) · [Checks and ledger](latex/HC60/)

**Conditional only. P versus NP remains open.** HC59 used 128D² random words with description-dependent decoding. HC60 gives every replacement the same global signed tests. For fixed accuracy t the count is 16t⁴D with an erasure fraction 1/t². Each test needs global counts. Theorem 3 characterizes J by any fixed fractional improvement over the population error threshold. HC59’s T implies J, and J implies P ≠ NP. J is unproved. A fixed-description example separates the tests. Strict separation of the printer hypotheses is unknown.

## CL45–CL49 · Subtracting the coordinate score · December 22, 2026

[Paper](latex/CL45_centered_tests/CL45.pdf) · [LaTeX](latex/CL45_centered_tests/CL45.tex) · [Checks and provenance](latex/CL45_centered_tests/)

**Conditional only. CL44 H implies R, and R implies NP is outside P/poly. R is open.** CL46 subtracts a matched coordinate on each pair and bounds the exponential moment of the difference. The sample count is linear in inverse margin for fixed policy index length. Following HC59, the selector can use the full tape to pick a policy and prefix and delete scores within budget.

With $u=\lceil\log_2 M\rceil$ and $s=\lceil\log_2 u\rceil$, H requires $\log_2 S_M=\Omega(u^{3/2}/s)$ by the new analysis. R requires $\Omega(us)$ and already follows from $\Omega(us^2)$ along a subsequence. This separates the budget requirements for hypothetical sizes. Strict logical weakening for actual minimum sizes is unknown. Neither oracle barrier is resolved.

## From one-bit compression to a fixed statistical test

[Conditional proof](latex/bias/Bias.pdf) · [LaTeX](latex/bias/Bias.tex)

**P versus NP remains open.** Compared with Grid (U3505), the new sufficient premise drops reconstruction, short payloads and decoder syntax. One fixed PH test must accept every eligible generator's output infinitely often at a rate exceeding its own uniform mean by a common inverse-polynomial relative margin. This is equivalent to a dense PH search problem with no eventual polynomial-time selector. Grid coverage implies this premise. Strict weakness is unknown. HC59's absolute success probability alone is insufficient. Both oracle barriers remain open.

## HC59 · Adaptive repairs on a common random tape · December 22, 2026

[Seven-page paper](latex/HC59/HC59.pdf) · [LaTeX](latex/HC59/HC59.tex) · [Checks and ledger](latex/HC59/)

**Conditional only. P versus NP remains open.** HC58 required exact equations on every seed. HC59 allows positive residual, deletion of sampled positions and full replacement of the description after seeing the random bits. The same tape tests all replacements within a fixed budget, with description-dependent leverage decoding. A probability of 2^(-D) suffices, where D is one plus the description cap. HC58’s S implies T, and T implies P ≠ NP. T is unproved. Strict separation of the hypotheses is unknown.

## HC58 · Eliminating shared proof coefficients · December 22, 2026

[Seven-page paper](latex/HC58/HC58.pdf) · [LaTeX](latex/HC58/HC58.tex) · [Checks and ledger](latex/HC58/)

**Conditional only. P versus NP remains open.** HC57 imposed a coefficient mass bound and a margin of 2/K. HC58 permits arbitrary real weights on a finite address list and any strict gain over soundness. A rational linear solve eliminates those weights. Clause witnesses still need short descriptions. Counting uses at most six grouped features, up to eighteen primitive factors. With k address features, at most k+1 rows expose infeasibility for each fixed inconsistent system. HC57’s M implies S, and S implies P ≠ NP. S remains open. Strict logical weakness is unknown.

## Short local derivations for a fixed rejecting computation · December 22, 2026

[Eight-page paper](latex/ranked_clauses_2026-12-22/Ranked.pdf) · [LaTeX](latex/ranked_clauses_2026-12-22/Ranked.tex) · [Checks and ledger](latex/ranked_clauses_2026-12-22/) · [Earlier fixed-source theorem](latex/conditional_proof_carrying_fixed_source.tex)

**Conditional only. P versus NP remains open.** Theorem 4 proves H_PC ⇒ H_rank ⇒ P ≠ NP for U3483's original program, input, checker and clock. The earlier hypothesis required a subexponential explicit refutation. The new hypothesis allows up to 2^⌊n/(4d)⌋ essential clauses, where d is the fixed search overhead exponent. Each clause can have its own short derivation. An earlier, stronger clause can replace a later one by weakening. A three-block search isolates essential clauses and pays separately to assemble the full explicit proof under P = NP.

The two formats differ exponentially on ordinary expander contradictions. Strictness on the fixed computation and the required local upper bound remain open. Pages 7–8 separately extend the four-input error analysis to an equivalence test at constant excess AND count and show NP-completeness of finding whether an exposing square exists at polynomially growing excess. Neither barrier bypass is established.

## HC57 · Eight-factor tests for shared proof circuits · December 22, 2026

[Six-page paper](latex/HC57/HC57.pdf) · [LaTeX](latex/HC57/HC57.tex) · [Checks and ledger](latex/HC57/)

**Conditional only. P versus NP remains open.** HC56 required fitting sampled canonical labels. HC57 removes that demand. It permits signed real combinations of bounded total coefficient mass and a score only 2/K above soundness. One threshold rounds all shared occurrences consistently. Products of at most eight Boolean features and an exact linear solve suffice to test sparse candidates. HC56’s V implies M, and M implies P ≠ NP. M is unproved and strict logical weakness is unknown.

## HC56 · Linear certificates for finite sample prediction · December 21, 2026

[Six-page paper](latex/HC56/HC56.pdf) · [LaTeX](latex/HC56/HC56.tex) · [Checks and ledger](latex/HC56/)

**Conditional only. P versus NP remains open.** HC55 required a fitter for every 3B-position subset. HC56 replaces this with one list using fewer than M/20 bits beyond the input. Verify it by sorting the vote scores and testing their lowest ⌈13B/4⌉ at half the earlier margin. The new explicit pool test is in NP. Every HC55 winning pool passes, and an arbitrary labeled control passes only the new test. Strict separation on canonical printers is unknown. W implies V, and V implies P ≠ NP. The needed probability of obtaining a certificate remains unproved.

## CL40–CL44 · The equality case for long HALF-CLIQUE experiments · December 21, 2026

[Paper (PDF)](latex/CL40_coordinate_odds/CL40.pdf) · [LaTeX](latex/CL40_coordinate_odds/CL40.tex) · [Bibliography](latex/CL40_coordinate_odds/CL40.bib) · [Checks](latex/CL40_coordinate_odds/CL40.py) · [Ledger](latex/CL40_coordinate_odds/CL40.csv)

**Conditional improvement. P versus NP remains open.** [CL39](latex/CL35_adaptive_tests/CL35.pdf) left the equality case open. CL42 gives the optimal rare success probability to relative error smaller than every inverse polynomial for polynomial budgets, long horizons and advice below the half coefficient. CL43 decides equality in this regime by comparing $p$ with $k(k+1)$. Two policies sharing a list are handled by a joint stopped-walk bound.

CL44 proves **A ⇒ H ⇒ P ≠ NP**. H asks for just a $1/M$ relative gain over the coordinate benchmark. The paper gives a necessary single-test inequality. H still forces a substantial unrestricted lower bound and is unproved. Strict logical weakening and both barrier bypasses remain open.

## Incoming tape values and shared circuit evidence · December 21, 2026

[Paper (PDF)](latex/incoming_values_2026-12-21/Incoming.pdf) · [Standalone LaTeX](latex/incoming_values_2026-12-21/Incoming.tex) · [Test guide and results](latex/incoming_values_2026-12-21/README.md) · [Research ledger](latex/incoming_values_2026-12-21/Ledger.csv)

**Conditional proof only. P versus NP remains open.** Theorem 3 and Proposition 4 (pp. 5–9) give $\mathcal H_{\rm suffix}\Rightarrow\mathcal H_{\rm in}\Rightarrow\mathsf P\ne\mathsf{NP}$. The [previous suffix hypothesis](latex/trace_cuts_2026-12-21/Trace.tex) supplies the new records on the **same machine, wiring, payload and lengths**. Strictness on that family is unknown. The required simultaneous $o(S)$ bound remains unproved.

**What changed.** A checkpoint may now omit a cell and restore it later. Each child needs a set covering its own scans, and a first occurrence can use an inherited symbol. False head comparisons across skipped blocks justify the copies. Terminal decoders give control, heads and writes. Each challenge can supply its own prior visits. The actual running time frees proof layers, allowing independent groups of roughly $\sqrt R$ children at all but at most three stages without changing the diagonal input.

**Unconditional results.** U3528 records the interval construction. U3529 sharpens U3527 by charging only endpoint changes read by a later sibling, with no extra list of nonblank inputs. It also permits corrections to local predictions. U3530 treats a separate three-block recognition test with different read wiring. It gives an event-only cost comparison and a specific exponential-time language encoding the learner. Rewiring can change the self-input. Neither approach establishes a nonrelativizing or nonalgebrizing separation. Research draft, independent review pending.

## Local tape histories and signed evidence · December 21, 2026

[Paper (PDF)](latex/trace_cuts_2026-12-21/Trace.pdf) · [LaTeX](latex/trace_cuts_2026-12-21/Trace.tex) · [Bibliography](latex/trace_cuts_2026-12-21/Trace.bib) · [Tests](latex/trace_cuts_2026-12-21/check.py) · [Results](latex/trace_cuts_2026-12-21/checks.txt) · [Ledger](latex/trace_cuts_2026-12-21/Ledger.csv)

**Conditional separation. P versus NP remains open.** For the same row template and evaluator as [Shared evidence, Proposition 6](latex/shared_evidence_2026-12-21/Anchors.tex), it suffices to predict checkpoint control, retention flags and symbols on nested sets covering future reads. One additional challenged cell can be preserved after its last use. The prior full-decoder condition implies this condition. Strictness is unknown.

**New unconditional tradeoff.** Theorem 2 extends U3524 beyond machines with a global space bound. Keep $\alpha+j\beta<j+1$ and the specified time subdivision. Charge changed endpoint symbols across child intervals and initially nonblank cells actually read in each bottom chunk. The resulting group bound suffices even when total tape span or occupied space is much larger. Page 5 explains why a replay must retrieve untouched cells separately. Corollary 3 gives a necessary group charge on the designated inputs.

The required simultaneous decoder bound remains unproved. The Boolean and algebraic tests apply to the inherited learner implication. A separate oracle classification of the new decoder condition is open. Independent review pending.

## Shared evidence for circuit evaluation · December 21, 2026

[Paper (PDF)](latex/shared_evidence_2026-12-21/Anchors.pdf) · [LaTeX](latex/shared_evidence_2026-12-21/Anchors.tex) · [Bibliography](latex/shared_evidence_2026-12-21/Anchors.bib) · [Finite tests](latex/shared_evidence_2026-12-21/check.py) · [Results](latex/shared_evidence_2026-12-21/checks.txt) · [Research ledger](latex/shared_evidence_2026-12-21/Ledger.csv)

**Conditional separation. P versus NP remains open.** The [previous signed-evidence hypothesis](latex/signed_support_2026-12-21/Support.tex) implies the new one. Theorem 1 retains every previously scored instance, allows different proofs to reuse shared assertions, and reduces the candidate clock from $S^k$ to $S^{\lfloor\sqrt{k}\rfloor}$. Every inherited assertion must be justified. The new evaluator eventually fits inside the old candidate clock, which proves the transfer. Strictness is unknown.

**New unconditional results in the stated model.** With expanded scoring, Theorem 3 excludes $o(S\log^* S)$ time without a space cap, using the Paul, Pippenger, Szemerédi and Trotter segregator theorem. Theorem 4 excludes simultaneous time $O(S^\alpha)$ and space $O(S^\beta)$ when $0\le\beta<1$ and $\alpha+j\beta<j+1$ for $1\le j\le J$. The one-mask case also holds on the original domain. Theorem 5 forces more than one eighth of a specified payload family to be errors even with length advice exponential in the description length. These results concern a succinct evaluation problem. The change of scoring matters.

**What remains.** Page 11 gives a single computation and a sufficient condition for separate decoders of its checkpoint intervals. Their simultaneous size bound is open. The number of layers grows more slowly than the collapse clock exponent, and a collapse does not supply the needed space bound. Theorem 7 and Proposition 8 separate the specified Boolean and multilinear oracle tests from the ordinary claim. Independent review pending.

## Signed circuit evidence and one fixed evaluator · December 21, 2026

[Paper (PDF)](latex/signed_support_2026-12-21/Support.pdf) · [LaTeX](latex/signed_support_2026-12-21/Support.tex) · [Bibliography](latex/signed_support_2026-12-21/Support.bib) · [Checks](latex/signed_support_2026-12-21/check.py) · [Results](latex/signed_support_2026-12-21/checks.txt) · [Research ledger](latex/signed_support_2026-12-21/Ledger.csv)

**Conditional separation. P versus NP remains open.** Theorem 1 reduces the earlier uniform-circuit hypothesis U (restated on page 4) to a scored error by one fixed evaluator for arbitrarily large parameters. The earlier statement required infinitely many errors by every evaluator at a larger clock for each fixed parameter. The new test scores all valid eligible zeros and only those ones with signed evidence. Each required child can use its own smaller proof. The old hypothesis implies the new one. Strictness is unknown.

**What is proved independently.** Theorem 4 rules out time $o(S)$ for the specified multitape evaluation problem at fixed parameters, where $S$ counts encoded bits allowed in the first mask. Block snapshots and head-position range queries give a complete signed mask in linear bit length for the diagonal simulation. Theorem 6 defeats the specified Boolean and algebraic lifts even when each ordered gate has arity at most an arbitrarily small fixed power of the evaluator's clock. The oracle can depend on that power. This classifies the conditional implication under those substitutions.

**What remains.** The lower bound falls short of excluding the larger powers of $S$ allowed by a hypothetical collapse. Page 7 isolates one computation and gives a sufficient threshold for an approximate record circuit after charging erroneous rows. Page 8 connects one history language to CAUC-III (U3520). Neither the ordinary error premise nor the needed compression is proved. Independent review pending.

## CAUC-III · Exact characterization of the open compression hypothesis

[LaTeX proof](latex/cauc_envelope_2026-12-21/CAUC_III.tex) · [CAUC-II](latex/cauc_envelope_2026-12-21/CAUC_Envelope.tex)

**P versus NP remains open.** CAUC-II proved a one-way conditional separation. This update proves an unconditional equivalence. Q holds exactly when every language in E has circuit sizes with zero lower exponential rate. One fixed universal worker at one sufficiently large fixed clock exponent suffices. Widely spaced data cells and recomputation let us recover each answer from all windows containing that cell. Conversely, easy circuit slices give width-one certificates. This narrows the target and identifies its full difficulty. No new assumption is established and no barrier bypass is claimed. Independent review pending.


## TR88–TR91 · Conditional separation by cancellation · December 21, 2026

[Paper (PDF)](latex/TR88_cancellation/TR88.pdf) · [LaTeX](latex/TR88_cancellation/TR88.tex) · [Finite checks](latex/TR88_cancellation/check.py) · [Results](latex/TR88_cancellation/results.txt) · [Ledger](latex/TR88_cancellation/ledger.csv)

**Conditional only. P versus NP remains open.** We prove [TR87’s clock-ratio hypothesis R](latex/TR84_clock_ratio/TR84.tex) ⇒ C ⇒ P ≠ NP. TR87 required recovery from a shorter payload. C permits every output to have records and distinct outputs to share them. A circuit pairs equal parts of two sets of records. Only the unmatched counts need an inverse-polynomial relative gap. A single extra record can suffice even when the original counts are exponentially large.

**What changed in the proof.** Two families of affine maps certify a strict decrease after cancellation. A fixed prefix query finds an undefeated output under P = NP without following a long descent or comparing exact counts. The open step is to force infinitely many defeats of every polynomial-time printer with one fixed rule. The example separates the local tests. Strict separation of the global hypotheses and a barrier bypass remain unproved.

## One template for all clocks · Conditional refinement · December 21, 2026

[Three-page LaTeX proof](latex/forbidden_record_2026-12-21/One_Template.tex) · [Previous forbidden-record theorem](latex/one_forbidden_record.tex)

**Conditional only. P versus NP remains open.** The earlier construction chose its program after fixing a hypothetical polynomial-time search algorithm. The new template depends only on the checker and machine conventions. It eliminates refuted candidates by bounded simulation. Under P = NP, one positive exponent δ gives a certificate lower bound of 2^floor(δcn) for every clock 2^(cn) simultaneously at all sufficiently large n. The open premise now asks for one sequence of records of subpower cost in the clock on this particular template, conditional on uniform eventual zero. The previous coverage premise implies this one. No strict logical separation is claimed. The diagonal still relativizes and survives the PSPACE algebraic-extension test.

## HC55 · Weak prediction on finite samples · December 21, 2026

[Six-page paper](latex/HC55/HC55.pdf) · [LaTeX](latex/HC55/HC55.tex) · [Checks and ledger](latex/HC55/)

**Conditional only. P versus NP remains open.** HC54 required parity prediction with accurate restrictions under every smooth law. HC55 removes the batch predictor and permits a different circuit trained on each labeled sublist, with no accuracy requirement outside that sublist. Only an exponentially small fraction of random pools must qualify. The tradeoff is that every sublist of the specified size inside a qualifying pool must admit a fit. HC54’s Z implies W, and W implies P ≠ NP. W is unproved and strict logical weakness is unknown. Section 4 gives a separate robustness bound for adversarial edits.

## Rare synthesis bursts (DCS-11) · Conditional magnification refinement · December 21, 2026

[LaTeX proof](latex/rare_synthesis_bursts_2026-12-21/Burst_Magnification.tex) · [Bibliography](latex/rare_synthesis_bursts_2026-12-21/references.bib) · [Finite checks](latex/rare_synthesis_bursts_2026-12-21/check.py) · [Prior semantic-median proof U1874](research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_193813Z_lsc_semantic_median.md)

**Conditional only. P versus NP remains open.** DCS-11 improves the preceding DCS-10 cumulative-memory target: for the specified ordinary register-bounded exact truth-table minimization decision language, an exact uniform one-pass algorithm under P = NP needs only constant-word space outside O(n) input-free synthesis pauses, with aggregate pause time and peak space bounded by $2^{\lceil\log_2(n+2)\rceil^2}$, independent of the unknown polynomial exponent. Under the weaker assumption NP ⊆ QP, the same fast scan is possible with pause budget $2^{\lceil\sqrt n\rceil}$. Excluding the respective profile implies P ≠ NP or NP ⊄ QP. Both profiles have O(Nn) cumulative bit-rounds for N = 2^n, so their exclusion is a narrower lower-bound target than excluding all O(Nn) algorithms; strictness as a language class is not claimed. The sparse-set reduction check independently excludes a fast direct SAT-to-table transfer at a matched FLMV forbidden profile. The required ordinary lower bound remains open, and neither nonrelativizing nor nonalgebrizing closure is established. Compiled successfully locally; 14,706 rank transitions and 155,400 register-lane comparisons passed.

## Shared rectangle witnesses in HALF-CLIQUE · December 21, 2026

[Four-page paper (PDF)](latex/rectangle_counts.pdf) · [LaTeX](latex/rectangle_counts.tex) · [Finite checks](latex/rectangle_check.py)

**Unconditional restricted result. P versus NP remains open.** The [single-output argument](latex/scalar_counts.tex) gave a nearly linear lower bound in the vertex count M. Two recursive depths now multiply that bound to Ω(M² / ((log M)⁴ (log log M)¹⁰)) attained group-count tuples on a single fixed bipartite block. All selected rows must share one column witness. The paper includes a converse compression argument and notes stronger reported total-NOT bounds. Negating all input edges still meets this requirement.

## CL35–CL39 · Adaptive HALF-CLIQUE tests and the cost of advance information · December 21, 2026

[Paper (PDF)](latex/CL35_adaptive_tests/CL35.pdf) · [LaTeX](latex/CL35_adaptive_tests/CL35.tex) · [Bibliography](latex/CL35_adaptive_tests/CL35.bib) · [Checks](latex/CL35_adaptive_tests/CL35.py) · [Ledger](latex/CL35_adaptive_tests/CL35.csv)

**Conditional improvement. P versus NP remains open.** [CL33](latex/CL30_weak_tests/CL30.pdf) required a fixed test per list, on every valid list. CL38 proves **W ⇒ A ⇒ P ≠ NP**. A allows a fresh test from the entire past, a policy index selected after seeing the list, stopping at any prefix, a lower score and exponentially rare success. A remains open and itself entails a substantial unrestricted lower bound. Strict logical weakening is unproved.

For polynomial horizons and gate budgets, the advice needed for constant success at net score $t$ is $\tfrac12 t\log_2 p+O(t)$ bits. A coordinate strategy matches the leading term. The fixed-test hard-list size upper bound improves by a factor of order $M\log p$. Advice counts advance information only. The selector's running time is unrestricted.

## CAUC-II: conditional separation from local safety envelopes · December 21, 2026

[LaTeX proof](latex/cauc_envelope_2026-12-21/CAUC_Envelope.tex) · [Finite checks (JavaScript)](latex/cauc_envelope_2026-12-21/check_envelope.js) · [Proof commit](https://github.com/j15marti/pvsnp/commit/b610df6d920d8be564c8aab9c115216f56d8944d)

**Conditional only. P versus NP remains open.** Significant improvement over CAUC-I: replace exact split histories, the global checkpoint circuit and four quantifier blocks by a two-block local inductive safety envelope over possible overlapping tape windows, without replay or reconstruction of the true history. Under P = NP, one fixed self-tagged ordinary machine enters a blank idle configuration before the fourth root of its clock for every sufficiently large fixed even exponent, but any sound envelope for its first half-exponent interval still costs more than a fixed positive power of the clock. All later checkpoints and interval histories are trivial. The new hypothesis Q concerns only these quiescent sources and nonuniform overapproximations at infinitely many lengths; the original hypothesis H implies Q, and Q implies P ≠ NP. A conditional same-trace comparison shows why exact history hardness does not automatically imply envelope hardness. Q and both barrier bypasses remain unproved. Finite width-one and width-two inclusion checks passed; independent proof review and LaTeX compilation are pending.


## Recursive coloring update · A common theta certificate and a conditional criterion

[Proof (PDF)](latex/recursive_color_theta_2026-12-21/Fiber.pdf) · [LaTeX](latex/recursive_color_theta_2026-12-21/Fiber.tex) · [Exact checks](latex/recursive_color_theta_2026-12-21/fiber_check.py) · [Earlier trace argument](latex/recursive_color_trace_2026-12-21/Trace.pdf)

**What changed.** A polynomial-time promise separator has the same expensive negative traces, so their cost alone cannot establish unrestricted hardness. We construct an NP-complete clique family with a common full-support optimal Lovász theta certificate at each size. The new conditional route replaces the earlier sparse-trace hypothesis with a uniform construction question. Short test lists exist by sampling and can be generated with a third-level PH oracle. If deterministic polynomial time cannot generate them for one fixed circuit-size exponent, then **P ≠ NP**. That hypothesis is unproved. The graph construction alone does not establish it.


## Marked vertices under low-rank errors · Conditional extension · December 21, 2026

[Six-page proof (PDF)](latex/port_scores_2026-12-21/Port_Scores.pdf) · [LaTeX](latex/port_scores_2026-12-21/Port_Scores.tex) · [Exact checks](latex/port_scores_2026-12-21/check_scores.py) · [Previous port theorem](latex/port_prediction_2026-12-21/Port_Prediction.pdf)

**P versus NP remains open.** With $a=\lceil\sqrt n\rceil$, weighted reconstruction lowers the sufficient clean prediction bias from $2^{-a}$ to $2^{-3a}$. It also handles unknown rank-$r$ error signs at bias $\sqrt r\,2^{-3a}$ and permits quantified tests under an explicit growth bound. **Hypothesis R remains unproved.** For ordinary circuits both bias criteria are equivalent to subexponential exact recovery, so no strict weakening is claimed. Theorem 3 unconditionally excludes the earlier affine strategy and bounds real rank and AND count.

## Adaptive circuit tests near full capacity · December 21, 2026

[Proof (PDF)](latex/Adaptive_capacity_2026-12-21/Capacity.pdf) · [LaTeX](latex/Adaptive_capacity_2026-12-21/Capacity.tex) · [Finite checks](latex/Adaptive_capacity_2026-12-21/check.py) · [Ledger](latex/Adaptive_capacity_2026-12-21/ledger.csv) · [Previous adaptive-labeling proof](latex/Adaptive_2026-12-21/Adaptive.pdf)

**Conditional improvement.** Theorem 1 proves H ⇒ A ⇒ P ≠ NP. The old H required a single small circuit approximating an adaptive transcript. A lets the challenger choose a new circuit at each round and keep just one candidate alive from nearly 2^L candidates. Encoding each old circuit with its error mask proves the first arrow. Under P = NP approximate balancing wins with inverse-polynomial fractional slack. **A remains open**, strictness is unknown, and the argument relativizes. Separately, U3517 shows that with only one candidate missing, an efficient online strategy exists exactly when P = PP.

## Rigidity at the full parity budget · December 21, 2026

[Seven-page proof (PDF)](latex/parity_rigidity_2026-12-21/Rigidity.pdf) · [LaTeX](latex/parity_rigidity_2026-12-21/Rigidity.tex) · [Finite checks](latex/parity_rigidity_2026-12-21/rigidity_check.py) · [Previous one-bit theorem](latex/one_bit_reconstruction_2026-12-21/OneBit.pdf)

**Conditional separation only. P versus NP remains open.** Theorem 1 classifies every decoder covering all b²-bit tables with b advice bits and an average of at most b−1 other probes. Each advice class must be a complete block-parity class. Theorem 4 proves local stability even for incomplete covers.

**Improvement over OneBit.** The exact channel now keeps the full b bits, allows unequal probe counts, and can win through nonunique advice, an irregular trace or a single failure under a permitted parity-preserving edit. The approximate channel remains available. Theorem 5 proves H ⇒ R ⇒ P ≠ NP by combining this stability bound with TR87’s clock-ratio argument. R also permits SAT-assisted decoding. Strictness of the implication H ⇒ R is unknown. **R remains unproved**, and Section 6 explains why its direct oracle and multilinear lifts fail.

## Exact threshold for sparse prediction · December 21, 2026

[Five-page proof (PDF)](latex/sparse_threshold_2026-12-21/Threshold.pdf) · [LaTeX](latex/sparse_threshold_2026-12-21/Threshold.tex) · [Checks and results](latex/sparse_threshold_2026-12-21/) · [Previous sparse recognition proof](latex/sparse_recognition_2026-12-21/Sparse_Recognition.pdf)

**Conditional only. P versus NP remains open.** The previous hypothesis H required one test across all budgets and density-zero false assertions. We prove H ⇒ K ⇒ J(2ʳ) ⇒ P ≠ NP. J permits different algorithms at each speed target with a common PH oracle, unlimited errors, and r shared advice bits. Each column needs just infinitely many correct guesses, possibly at different scales. For 2ʳ − 1 columns the condition holds unconditionally. At 2ʳ columns the periodic strategy with a computed correction fails exactly when the residuals eventually represent every r-bit word once. Ruling this out as required by K remains open. Page 5 tests the two oracle lifts.

## One-pass recovery without a universe sweep · Conditional improvement · December 21, 2026

[Proof (PDF)](latex/support_sensitive_2026-12-21/Support.pdf) · [LaTeX](latex/support_sensitive_2026-12-21/Support.tex) · [Checks](latex/support_sensitive_2026-12-21/check.py) · [Results](latex/support_sensitive_2026-12-21/Results.txt) · [Cost ledger](latex/support_sensitive_2026-12-21/Ledger.csv)

**What changed.** The [arbitrary-order decoder](latex/arbitrary_order_2026-12-21/Arbitrary_Order.pdf) removed the [masked streams](latex/three_masked_streams_2026-12-21/Triangle.pdf) distance gap but still swept all $2^n$ addresses. Under **P = NP**, nested address sets and sparse correction reduce postprocessing to $(h+1)\mathrm{poly}(n+s)$ for $h$ final ones and $s$ description bits. One pass over $L$ XOR updates takes $(L+1)\mathrm{poly}(n+s)$ total time and polynomial workspace in $n+s$, even with cancellations. For masked triples, the offline cost depends on addresses with a nonzero underlying triple.

**Open lower bound.** On sparse positive lists of length $L=2^{\lceil\sqrt n\rceil}$, ruling out simultaneous $O(L^{1.01})$ time and $O(L^{0.01})$ space for the stated reconstruction task would separate P from NP. The paper explains why space alone and oracle-insensitive methods fall short. P versus NP remains open.

## Reachable negation counts in single-output HALF-CLIQUE · December 21, 2026

[Paper (PDF)](latex/scalar_counts.pdf) · [LaTeX](latex/scalar_counts.tex) · [Finite checks](latex/scalar_check.py)

**Unconditional restricted result. P versus NP remains open.** The previous [vector argument](latex/rank_sum.tex) required multiple outputs. This proof needs only the HALF-CLIQUE answer and lower-bounds distinct attained group-count tuples under arbitrary sharing. A smaller Harnik–Raz verifier projection changes the leading subtraction in the Section 4 HALF-CLIQUE bound of [Kardeş](https://arxiv.org/abs/2612.00464) from (4 + ε) log log M to 2 log log M plus lower-order terms, with M counting vertices. Computing all edge complements still fits the bound. No unrestricted separation is claimed.

## F30 · Arbitrary-depth elimination and selectable 3DM restrictions · December 21, 2026

[Six-page paper](latex/F30_selectable_restrictions_2026-12-21/F30.pdf) · [LaTeX](latex/F30_selectable_restrictions_2026-12-21/F30.tex) · [Finite checks](latex/F30_selectable_restrictions_2026-12-21/F30_check.py) · [Cost ledger](latex/F30_selectable_restrictions_2026-12-21/F30_ledger.csv) · [Results](latex/F30_selectable_restrictions_2026-12-21/F30_results.txt)

**P versus NP remains open.** F30 removes F29’s single-layer restriction for the common isotropic subspace lower bound on a full cube. Both example families retain their exact 3h and 4h costs at arbitrary depth, plus the full cost of a required output independent of the eliminated variables.

**What changes for 3DM.** F27’s odd-weight OR argument selects one branch at each pivot. Theorem 3 builds separate promised coordinate tests so that either branch works at all 3(m−2)² pivots from side m+3 to m. This permits choosing a section to expose affine dependencies across depths. Theorem 4 credits only one section, deducts the 12m−11 fewer guaranteed pivots, and retains the F29 route as an alternative. F29 condition C implies the new condition S. Sufficient growth, strict logical weakness and both barrier escapes remain unproved.

## Pruning failed repairs and intermediate proof sizes · December 21, 2026

[Three-page PDF](latex/local_repairs/Pruning.pdf) · [LaTeX](latex/local_repairs/Pruning.tex) · [Earlier separate repairs](latex/local_repairs/Repair.tex)

**Conditional only. P versus NP remains open.** U3508 required every defect of a supplied core to have a repair. The new theorem permits exponentially many unrepairable defects and a growing number of repair rounds with explicit compilation costs. It suffices for one bit to survive forward pruning and for one interval of minimum forward proof sizes to have few atoms or short dependency paths at the stated thresholds. U3513 proves the counting bound with shared dependencies. The earlier premise implies this one. The identity example separates the tests on a fixed core. Strictness for the diagonal program is unknown. Starting with all atoms gives survival for free but leaves the path estimate open. Neither barrier has been bypassed.

## TR84–TR87 · From prediction to a clock-ratio criterion · December 21, 2026

[Six-page proof (PDF)](latex/TR84_clock_ratio/TR84.pdf) · [LaTeX](latex/TR84_clock_ratio/TR84.tex) · [Rank decoder, replay tests and ledger](latex/TR84_clock_ratio/) · [Previous TR83](latex/TR80_affine_minimizers/TR80.pdf)

**Conditional only. P versus NP remains open.** TR83 required a single mask clock for every polynomial-time generator. This update proves that a winning prediction yields a polynomial-time decodable seed description, saving at least ⌊b/100⌋ bits eventually even with ⌊b/12⌋ mask bits. The new sufficient hypothesis R permits one bit saved, SAT-assisted decoding and a different clock for each requested exponent ratio. TR83’s W implies R. Proving that these ratios are unbounded remains open.

## CL30–CL34 · Weak monotone tests on finite HALF-CLIQUE samples · December 21, 2026

[Paper (PDF)](latex/CL30_weak_tests/CL30.pdf) · [LaTeX](latex/CL30_weak_tests/CL30.tex) · [Bibliography](latex/CL30_weak_tests/CL30.bib) · [Checks](latex/CL30_weak_tests/CL30.py) · [Ledger](latex/CL30_weak_tests/CL30.csv)

**P versus NP remains open.** CL25–CL29 required exact polarity removal. The [scattered-literal transfer](latex/scattered.tex) required covering all positives. CL30–CL34 instead allow a different test after each finite list is seen, two-sided errors and just a $1/M$ directional gap. The earlier exact cover condition implies this new sufficient condition at matching parameters. Strict logical weakening is unproved. A strengthened Harnik–Raz estimate gives a common hard list in token coordinates and an information bound for randomized mask selection. Transfer W still entails a strong unrestricted lower bound. A separate uniform criterion needs unproved hardness of printing the first valid list.

## HC54 · One-address restrictions and parity prediction · December 21, 2026

[Six-page paper](latex/HC54/HC54.pdf) · [LaTeX](latex/HC54/HC54.tex) · [Checks and ledger](latex/HC54/)

**Conditional only. P versus NP remains open.** HC53 required a small global batch predictor. HC54 permits an arbitrarily large one with small approximations after freezing all but one address. Only average error over frozen contexts is charged for each common smooth address law. Lemma 1 bounds selection bias by a factor of eight. For cut circuits the enumeration cost now depends on the number of likely joint transcripts, with omitted probability charged explicitly. The control separates representation costs, while strict logical weakness of Z relative to Y is unknown. HC53’s Y implies Z, and Z implies P ≠ NP. The printer-to-prediction step remains open.

## One forbidden partial assignment on an eventual-zero computation

[Three-page conditional proof](latex/one_forbidden_record.tex) · [Previous global survivor bound U3506](latex/global_survivors.tex)

**P versus NP remains open.** U3506 required superpolynomial information loss from polynomial-size certificates across all indexed circuit families. The new sufficient premise asks only for one forbidden partial assignment of total description length at most 2^n infinitely often for each eventual-zero universal tableau program and clock. A uniform prefix search and a program that reproduces its selected record replace counting. The clock is chosen after fixing the search algorithm. Unlike the fixed sparse-output approach, the diagonal program depends on the hypothetical decider. Compression remains open and the diagonal relativizes.

## Adding negation budgets across independent outputs · December 21, 2026

[Four-page paper (PDF)](latex/rank_sum.pdf) · [LaTeX](latex/rank_sum.tex) · [Finite checks](latex/rank_check.py)

**Structural update to Scattered Negative Literals. P versus NP remains open.** The earlier mask transfer assumed a cheap cover. Here an ordered NOT transcript gives an unconditional direct-sum inequality even for shared internal gates, with a converse construction polynomial in circuit size and total integer span. A vector HALF-CLIQUE task has an unconditional superpolynomial lower bound at r NOTs. At r+1, polynomial-time uniform construction is equivalent to P = NP. This is a different output model, not a lower bound for unrestricted scalar CLIQUE. The paper credits Kardeş’s single-output work and checks perfect matching as a control.

## One AND gate and partial truth tables · December 21, 2026

[Read the proof (PDF)](latex/one_and_2026-12-21/One_AND.pdf) · [LaTeX](latex/one_and_2026-12-21/One_AND.tex) · [Finite checks](latex/one_and_2026-12-21/check.py) · [Cost ledger](latex/one_and_2026-12-21/Ledger.csv)

Fitting sparse Boolean examples with XOR, NOT and one binary AND is NP-complete by a reduction from 3-colorability. For every fixed AND budget *m*, deterministic exact one-pass consistency requires and suffices with **Θ(n^(m+2)) bits** of state when time is unrestricted. The paper gives a streaming characterization of P = NP, a conditional separation at intermediate stream length, and a counterexample to an explicit oracle-gate extension. **The required ordinary time lower bound is open. P vs NP remains unresolved.**

## Cancellation across several related runs · Conditional improvement · December 21, 2026

[Six-page proof (PDF)](latex/full_address.pdf) · [LaTeX source](latex/full_address.tex) · [Previous single-shift proof](latex/related_history.pdf)

**P versus NP remains open.** The previous theorem required a shift changing a short prefix in every block. The new proof removes that restriction and allows the XOR of many shifted outputs. After cancelling repeated offsets within each block, at least one term must survive in each. The earlier premise implies this one. Section 6 exhibits general block functions for which four terms cancel perfectly even though every nonzero single derivative in the active block is hard to predict. Strictness for the designated universal function remains open.

The hard program now uses the entire address and resists adaptive probes anywhere except the target itself. Section 5 allows many external transcripts to share one charged dictionary of answers. The predictor remains conjectural and the proof still relativizes.

## F29 · Joint quadratic costs and connected cancellations · December 21, 2026

[Five-page paper](latex/F29_joint_cancellation_2026-12-21/F29.pdf) · [LaTeX](latex/F29_joint_cancellation_2026-12-21/F29.tex) · [Finite checks](latex/F29_joint_cancellation_2026-12-21/F29_check.py) · [Cost ledger](latex/F29_joint_cancellation_2026-12-21/F29_ledger.csv) · [Results](latex/F29_joint_cancellation_2026-12-21/F29_results.txt)

**P versus NP remains open.** Distinct downstream uses can cancel. Theorem 1 counts the exact savings from a restricted set of pairwise rewrites. Theorem 2 separates two families with identical scalar cost tests but different joint costs. Theorem 3 proves a conditional separation under growth condition C, implied by F28’s R. Growth and both barrier questions remain open.

## Testing crossing cuts on small samples · E60–E65 · December 21, 2026

[Four-page paper (PDF)](latex/sampled_cuts_2026-12-21/Sample.pdf) · [LaTeX](latex/sampled_cuts_2026-12-21/Sample.tex) · [Checks](latex/sampled_cuts_2026-12-21/verify.py) · [Provenance](latex/sampled_cuts_2026-12-21/ledger.csv)

**Conditional results. P versus NP remains open.** Each sample may choose a cut, correct the table and discard a quarter of its addresses. Separation would follow from an unproved bound on disjoint bad samples for the Horn table, or from an unproved lower bound on uniform pass probability for a separate prefix learner. E64 rules out a shortcut using probabilistic rank alone.

## Affine minimizers and simultaneous prediction · TR80–TR83 · December 21, 2026

[Five-page proof (PDF)](latex/TR80_affine_minimizers/TR80.pdf) · [LaTeX](latex/TR80_affine_minimizers/TR80.tex) · [Exhaustive checks and ledger](latex/TR80_affine_minimizers/)

**Conditional separation only. P versus NP remains open.** The paper bounds the dimension of affine families of minimizing seeds and shows that one seed can simultaneously avoid the TR78 thresholds across gate budgets, row intervals and short clocked masks. Under P = NP such seeds can be generated in polynomial time for each fixed mask clock. The converse challenge hypothesis W remains open.

## Separate repairs for local invariant failures

[Three-page PDF](latex/local_repairs/Repair.pdf) · [LaTeX](latex/local_repairs/Repair.tex) · [Earlier single-bit theorem](latex/conditional_single_bit_sparse_output.tex)

**Conditional. P versus NP remains open.** On the same sparse-output program, a circuit may leave transition failures, each with a separate supporting circuit. Under P = NP a single membership test compiles their union with polynomial overhead in the largest repair and shared description. Infinitely frequent subexponential bounds on both would imply P ≠ NP. The note proves a sufficient replay condition and gives a fixed-core counterexample to inferring short replay from early output stability. Source coverage and barrier avoidance remain open.

## CL25–CL29 · How many CLIQUE edge variables can avoid negation? · December 21, 2026

[Paper (PDF)](latex/CL25_polarity/CL25.pdf) · [LaTeX](latex/CL25_polarity/CL25.tex) · [Bibliography](latex/CL25_polarity/CL25.bib) · [Checks](latex/CL25_polarity/CL25.py) · [Ledger](latex/CL25_polarity/CL25.csv)

**P versus NP remains open.** For an unbounded family of fixed targets $k$, forbidding negation on any $w$ edge variables costs at least $w^{\Omega(k)}$ gates for sufficiently large $w$ depending on $k$. Star and matching projections cover every placement. The conditional separation uses an **open hypothesis PR**, shown equivalent to unbounded fixed-target unrestricted circuit exponents along this family. CL29 gives a positive frequency of expensive doublings under a uniform polynomial circuit bound.

## HC53 · Weak parity prediction with a shallow amplifier · December 21, 2026

[Four-page paper](latex/HC53/HC53.pdf) · [LaTeX](latex/HC53/HC53.tex) · [Checks and ledger](latex/HC53/)

**Conditional only. P versus NP remains open.** HC52’s X implies Y, and Y implies P ≠ NP. A shallow coin test lowers the amplification cost. The new option allows an inverse-polynomial advantage for fixed circuit parameters with a bounded number of marked gates. The printer-to-predictor step remains open.

## Global counting of surviving tables

[LaTeX proof](latex/global_survivors.tex) · [Earlier pooled criterion](latex/pooled_exclusions.tex)

**Conditional only. P versus NP remains open.** A canonical table forces every sound prefix-free b-bit exclusion circuit to leave at least 2^(N-b-4) tables. Superpolynomial global information loss from compact indexed proofs would separate P and NP. This premise needs no packing or context order. Coverage and barrier escape remain open.

## Scattered negative literals in HALF-CLIQUE · December 21, 2026

[Paper (PDF)](latex/scattered.pdf) · [LaTeX source](latex/scattered.tex) · [Finite checks](latex/projection_check.py)

**Restricted lower bound and conditional separation. P versus NP remains open.** Missing negative edge literals in polynomial-size exact circuits can touch only polylogarithmically many vertices. A trace-cover inequality permits unrestricted sharing. The open cover transfer is equivalent to a strong circuit-size comparison.

## One bit after paying for the prediction strategy

[Conditional proof](latex/grid/Grid.pdf) · [LaTeX](latex/grid/Grid.tex)

**P versus NP remains open.** Theorem 2 converts explicit rational bets into an exact N−1 bit payload including the header. Theorem 1 requires an unproved common-clock coverage assumption. The oracle lift fails.

## Conditional separation from one correlated shift · December 21, 2026

[Five-page proof (PDF)](latex/related_history.pdf) · [LaTeX source](latex/related_history.tex) · [Earlier independent-pair result](latex/paired_history.pdf)

**P versus NP remains open.** For the same clocked computation, weak prediction of its output change under just one admissible XOR mask at infinitely many lengths would imply P ≠ NP. The earlier prediction premise implies this one. The paper extends the reduction to adaptive related runs, charges external query transcripts, and gives an oracle obstruction. The required predictor remains unproved.

## Exact one-pass verification with interval errors · Conditional P vs NP result · December 21, 2026

[Read the proof (PDF)](latex/interval_verification_2026-12-21/Interval_Verification.pdf) · [LaTeX](latex/interval_verification_2026-12-21/Interval_Verification.tex) · [Finite checks](latex/interval_verification_2026-12-21/check.py) · [Cost ledger](latex/interval_verification_2026-12-21/Ledger.csv)

Under **P = NP**, one deterministic pass in arbitrary order decides whether a table has both a small circuit and a quadratic threshold description with at most *n* intervals of flipped labels. Integer sums verify the reconstructed candidate against arbitrary input labels. The paper proves a three-bit parity limitation and a linear state lower bound for a separate extension with long oracle tests. **The ordinary streaming lower bound remains open. The oracle example changes the allowed tests and does not resolve P vs NP.**

## Conditional separation from one authenticated bit of fixed sparse output · December 21, 2026

[LaTeX proof](latex/conditional_single_bit_sparse_output.tex)

**Conditional only; P versus NP remains open.** One fixed ordinary multi-output program always emits a one-hot-or-zero tag of linear length. Under P = NP, every plain native local-window invariant certifying any true zero output bit (even allowing width one) has exponential encoded size at all sufficiently large lengths. The open hypothesis H_SB asks only for one such bit certificate of subexponential size infinitely often. A Hamming-ball generalization gives an exact Reed–Muller rank boundary and O(md)-gate indicators isolating any supported tag; sparse semantic support is not individual computational provenance. No transfer to a separate sibling or explicit propositional refutation is required. No barrier bypass is claimed.

## F28 · Long restrictions and simultaneous quadratic replacement in 3DM · December 21, 2026

[Five-page paper](latex/F28_collective_rank_2026-12-21/F28.pdf) · [LaTeX](latex/F28_collective_rank_2026-12-21/F28.tex) · [Finite checks](latex/F28_collective_rank_2026-12-21/F28_check.py) · [Cost ledger](latex/F28_collective_rank_2026-12-21/F28_ledger.csv)

**P versus NP remains open.** A direct side-14 to side-8 restriction forces 603 AND eliminations, compared with 557 guaranteed by two short steps. A control defeats every fixed replacement width. The paper gives a test for an entire layer and proves a conditional separation under rank-growth condition R. The required growth and both barrier questions remain open.

## Crossing cuts and a common hard restriction · E54–E59 · December 21, 2026

[Four-page paper (PDF)](latex/crossing_cuts_2026-12-21/Core.pdf) · [LaTeX](latex/crossing_cuts_2026-12-21/Core.tex) · [Checks](latex/crossing_cuts_2026-12-21/check.py) · [Provenance](latex/crossing_cuts_2026-12-21/ledger.csv)

**Conditional separation. P versus NP remains open.** For the fixed E50 trajectory, a joint pass probability of at least 2<sup>−o(n)</sup> along an infinite subsequence would imply P ≠ NP. This premise is open. The finite results reconstruct circuits from crossing cuts and identify a single large restriction that resists every sufficiently two-sided corrected split under the hardness hypothesis.

## Dense prediction threshold · TR76–TR79 · December 21, 2026

[Five-page proof (PDF)](latex/TR76_prediction_threshold/TR76.pdf) · [LaTeX](latex/TR76_prediction_threshold/TR76.tex) · [Checks, scores and ledger](latex/TR76_prediction_threshold/)

**P versus NP remains open.** For the specified exponential gate budgets, a fixed half-interval selector matches the leading worst-case prediction advantage of adaptive shared circuits. The conditional separation would follow if every polynomial-time seed generator permits one more correct address than the exact minimum at infinitely many lengths. That premise is open.

## HC52 · Predicting the parity of shared proof bits · December 21, 2026

[Four-page paper](latex/HC52/HC52.pdf) · [LaTeX](latex/HC52/HC52.tex) · [Checks and ledger](latex/HC52/)

**Conditional only. P versus NP remains open.** Hypothesis X asks for a vanishing prediction advantage on one parity of independently sampled canonical proof bits. Lemma 2 charges the entire majority circuit. Theorem 1 derives P ≠ NP under X. The batch task may be harder than predicting individual bits. The oracle test fixes the verifier.

## Pooling individual exclusions without degree proofs

[Three-page LaTeX proof](latex/pooled_exclusions.tex) · [Previous CCRC theorem](latex/conditional_context_coverage_2026-12-21.tex)

**Conditional result. P versus NP remains open.** Each excluded word can use a different compact proof. The expanded prefix test chooses a largest surviving fiber independently for each descriptor and stays in Sigma3. CCRC implies the pooled coverage premise, which implies P ≠ NP. Compact coverage and the ordinary barrier escape remain open.

## CL21–CL24 · CLIQUE with one positive star · December 21, 2026

[Paper (PDF)](latex/CL21_star_doubling/CL21.pdf) · [LaTeX](latex/CL21_star_doubling/CL21.tex) · [Bibliography](latex/CL21_star_doubling/CL21.bib) · [Checks](latex/CL21_star_doubling/CL21.py) · [Ledger](latex/CL21_star_doubling/CL21.csv)

**Conditional result. P versus NP remains open.** Forbidding negated inputs only on the edges incident to one vertex already forces superpolynomial CLIQUE circuits on an explicit family. Theorem 2 proves that an **unproved** upper bound H on the cost of doubling this restricted circuit would imply NP is outside P/poly. The paper also bounds fixed-subset covering, proves simultaneous resistance to vertex deletions under a polynomial upper bound, and tests H with oracle gates.

## Sequential prediction after reversible computation

[Conditional proof](latex/sequential_reversible/Order.pdf) · [LaTeX](latex/sequential_reversible/Order.tex)

**P versus NP remains open.** Theorem 2 assumes that each specified generator admits a fast sequential predictor with superpolynomial log gain. Section 3 transfers U3487's adaptive read case using a short seed for the reveal order. The ordinary prediction hypothesis and both barrier escapes remain open.

## Local rejection and asymmetric separation · December 21, 2026

[Three-page paper (PDF)](latex/local_pair.pdf) · [LaTeX source](latex/local_pair.tex)

**Conditional only. P versus NP remains open.** Local certificate coverage in the joint-index model is equivalent to an asymmetric disjoint-pair separation. The reverse construction needs just one exceptional input. The missing step is proving that no deterministic single-exponential separator exists for an eligible pair.

## HC51 · Shared proof addresses and a conditional separation of P and NP · December 21, 2026

**P versus NP remains open.** [Read the paper (PDF)](latex/HC51_overlap_votes/HC51.pdf) · [LaTeX source](latex/HC51_overlap_votes/HC51.tex) · [Bibliography](latex/HC51_overlap_votes/HC51.bib) · [Finite checks](latex/HC51_overlap_votes/check.py) · [Research ledger](latex/HC51_overlap_votes/ledger.csv)

Theorem 1 proves **H implies P ≠ NP**. The open hypothesis asks whether every algorithm that prints perfect proofs at infinitely many lengths admits small local circuits whose pooled votes beat the verifier’s soundness threshold infinitely often on those lengths. The paper constructs a single proof circuit from inconsistent votes and tests the specified oracle lift. Appendix A independently doubles the leading HC50 lower bound on the cost beyond the output count. This bound is still polynomial in the address length.

## Conditional separation through conditional-context range coverage (CCRC) · December 21, 2026

[Eight-page LaTeX proof](latex/conditional_context_coverage_2026-12-21.tex) · [Finite checker](latex/conditional_context_coverage_2026-12-21/conditional_context_check.js) · [Provenance and resource ledger](latex/conditional_context_coverage_2026-12-21/conditional_context_ledger.csv) · [Prior ARC proof](latex/adaptive_range_coverage_2026-12-21.tex)

**Conditional only. P versus NP remains open.** Conditional degree restrictions can use unknown, repeatedly shared output contexts without charging their target capacity. Cyclic dependencies cost the sharp factor 1 + context size; ordered dependencies incur no such loss. A single canonical source handles arbitrary polynomial context widths via a fixed Sigma3 prefix language and charges entire relation descriptions. An ordinary degree-bound miter and all-witness failure miter allow existentially recognized ranges without a seed extractor. ARC implies the open CCRC coverage hypothesis; CCRC implies P ≠ NP. An explicit TQBF / multilinear-extension countermodel refutes the specified semantic oracle lift, not the ordinary hypothesis. 3,000 exact finite entropy checks, 500 semantic miter checks and seven parity controls passed. LaTeX compiled locally; independent mathematical review pending.

## Conditional separation from one plain invariant in a fixed rejection census · December 21, 2026

[LaTeX proof](latex/conditional_plain_invariant_rejection_census.tex)

**Conditional only; P versus NP remains open.** One fixed ordinary program, independent of complexity assumptions, accepts exactly one of its exponentially many tagged sibling inputs at every sufficiently large length. Its semantic decision circuit on the tag cube has linear gate size. Under P = NP, increasing-cap universal candidate search with independently verified counterexample search excludes every subcritical-size plain local-window rejection invariant on every sibling, without requiring attached proof refutations. The open hypothesis H_RC asks only for a subexponential-size invariant for some rejecting sibling infinitely often. All trial loops, routing and checks fit the charged clock; no nonrelativizing or nonalgebrizing closure is claimed.

## Weak parity prediction at separate cuts · December 21, 2026

[Six-page paper (PDF)](latex/cut_reconstruction_2026-12-21/Cut_Reconstruction.pdf) · [LaTeX source](latex/cut_reconstruction_2026-12-21/Cut_Reconstruction.tex) · [Finite checks](latex/cut_reconstruction_2026-12-21/check.py)

**Conditional only. P versus NP remains open.** E46–E53 reconstruct one exact circuit from separate low-rank residuals with a different correction circuit at each address cut. A shared random projection tolerates choosing both the corrections and address order after sampling. Under P = NP, every order for the two fixed Horn trajectories has a linear interval of hard cuts with high probability. Infinitely frequent prediction at the stated budgets for the first trajectory would separate P from NP. The premise is open. The second trajectory uses an engineered early exit for the converse. The oracle counterexamples cover the stated correction-allowed lifts. Independent review is pending.

## F27 · Forced pivots and collective replacement in 3DM · December 21, 2026

[Five-page paper](latex/F27_collective_replacement_2026-12-21/F27.pdf) · [LaTeX](latex/F27_collective_replacement_2026-12-21/F27.tex) · [Finite checks](latex/F27_collective_replacement_2026-12-21/F27_check.py) · [Cost ledger](latex/F27_collective_replacement_2026-12-21/F27_ledger.csv)

**P versus NP remains open.** A reduction from side m+3 to m forces at least 3m²+1 AND deletions while preserving complete pair projections. One cubic-size sample tests all two-slot replacements by a shared product. Theorem 3 gives a conditional separation under adaptive growth hypothesis A, which follows from F26’s H. Neither growth nor barrier avoidance is proved.

## Charging the simulator index · Conditional equivalences · December 21, 2026

[Three-page paper (PDF)](latex/joint_index.pdf) · [LaTeX source](latex/joint_index.tex)

**P versus NP remains open.** In a self-readable program model with sublinear index length, deterministic certificate checking gives a coverage premise equivalent to E ≠ NE. Universal challenges give a corresponding two-block exponential-time separation. The reverse construction exposes how global validity can hide hard decisions on distant inputs.

## Conditional separation from weak-bias and rank-balanced relational exclusion · December 21, 2026

[Proof (PDF)](latex/rank_exclusion_2026-12-21/Rank_Exclusion.pdf) · [LaTeX](latex/rank_exclusion_2026-12-21/Rank_Exclusion.tex) · [Finite checker](latex/rank_exclusion_2026-12-21/check.py) · [Resource ledger](latex/rank_exclusion_2026-12-21/Ledger.csv)

**P versus NP remains open.** This note combines U3473 and U3479 to extend conditional separation to inverse-polynomial relative exclusion advantage and dense linear observations with an explicit subspace-defect tariff. The unproved WBRE hypothesis implies P ≠ NP; NARE implies WBRE. A joint canonical source is established with fixed Sigma3 expanded-time selection, as is an advice/defect tariff for exact reconstruction. The oracle-lift countermodel rules out a direct oracle-uniform proof of WBRE, not the ordinary hypothesis. Neither barrier bypass nor unconditional separation is claimed.

## Dense Toeplitz cancellation · TR72–TR75 · December 21, 2026

[Seven-page proof (PDF)](latex/TR72_dense_toeplitz/TR72.pdf) · [LaTeX](latex/TR72_dense_toeplitz/TR72.tex) · [Checks and ledger](latex/TR72_dense_toeplitz/)

**Conditional only. P versus NP remains open.** For all uniform generators, the stated dense selector hypothesis with sparse filtered differences is equivalent to average-case simulation of E along subsequences. An explicit compact selector escapes these filters. Page 6 gives a separate sufficient condition for P ≠ NP allowing arbitrary compact selectors and vanishing prediction advantage. Both premises are open.

## Moving simulator indices and certificate search · December 21, 2026

[Three-page paper (PDF)](latex/moving_index.pdf) · [LaTeX source](latex/moving_index.tex)

**Conditional separation. P versus NP remains open.** The implementation may change at every successful length. The open premise asks one fixed sound verifier to cover uniformly rejecting programs along such lengths. A separate unconditional bound charges both generator description length and deterministic checking time.

## Conditional separation from adaptive fractional range coverage (ARC) · December 21, 2026

[Seven-page LaTeX proof](latex/adaptive_range_coverage_2026-12-21.tex) · [Preceding relative-output criterion](latex/relative_output_rank_2026-12-21.tex)

**Conditional only. P versus NP remains open.** A fixed fourth-level PH canonical source excludes polynomial-size sound range generators on arbitrarily overlapping output blocks, using exactly charged fractional load and range deficit. Under P = NP, this source lies in E and polynomial-cap certified range maps can be selected at minimum seed-domain size. The open ARC hypothesis asks for superpolynomial fractional deficit from indexed ordinary Boolean range, forbidden-word, or parity certificates, and implies P ≠ NP (hence FP ≠ FNP). RC implies ARC; shared unresolved hardware alone need not compress a range. The proof extends U1580 and U3472–U3473; 1,200 exact finite probability checks and 510 skip-map tests passed. LaTeX compiled locally. No nonrelativizing/nonalgebrizing closure is established; independent mathematical review pending.

## F26 · Conditional separation via 3DM with complete projections · December 21, 2026

[LaTeX](latex/F26_projection_complete_2026-12-21/F26.tex) · [Five-page paper](latex/F26_projection_complete_2026-12-21/F26.pdf) · [Moment calculation](latex/F26_projection_complete_2026-12-21/F26.cpp) · [Padding check](latex/F26_projection_complete_2026-12-21/F26_check.py) · [Cost ledger](latex/F26_projection_complete_2026-12-21/ledger.csv)

**P versus NP remains open.** All three bipartite projections can be complete while the exact matching answer remains NP-hard to decide. Theorem 4 proves NP is outside P/poly if the local gate-deletion test succeeds sufficiently often (Hypothesis H, open). Proposition 5 bounds the exceptional scales under polynomial size. The side-three cubic moment calculation is separate. Neither barrier is resolved.

## Adaptive Horn refutations on a single fixed family · December 21, 2026

[Six-page paper (PDF)](latex/adaptive_horn_2026-12-21/Adaptive_Horn.pdf) · [LaTeX source](latex/adaptive_horn_2026-12-21/Adaptive_Horn.tex) · [Finite checks](latex/adaptive_horn_2026-12-21/check.py)

**Conditional result. P versus NP remains open.** E37–E45 fix a Horn family before choosing any SAT algorithm. If P = NP, its indexed resolution refutations require large descriptions even with a growing number of adaptive case splits. Infinitely frequent compression at the stated budget would therefore separate P from NP. A second family gives an exact equivalence using a deliberate early exit whenever a candidate changes. That converse provides no independent evidence for compression. The paper also proves a support bound for arbitrarily many rounds, quantifies the checkpoint gap, and tests specified oracle lifts. Independent review is pending.

## Conditional separation on one fixed proof-gated source · December 21, 2026

[LaTeX proof](latex/conditional_proof_carrying_fixed_source.tex)

**Conditional only; P versus NP remains open.** One fully specified program searches for local-window rejection invariants accompanied by explicit resolution refutations of their reconstructed violation miters. It is unconditionally rejecting on all its padded self-inputs, and no fixed subexponential-time producer can find accepted certificates there at infinitely many lengths. If P = NP, its minimum total certificate descriptions are exponentially large at all sufficiently large lengths. The open one-source hypothesis H_PC asserts infinitely frequent subexponential size, including invariant, provenance, and refutation. The proof does not claim a nonrelativizing or nonalgebrizing closure.

## Arbitrary-order reconstruction without a distance gap · Conditional P vs NP theorem · December 21, 2026

[Read the proof (PDF)](latex/arbitrary_order_2026-12-21/Arbitrary_Order.pdf) · [LaTeX](latex/arbitrary_order_2026-12-21/Arbitrary_Order.tex) · [Finite checks](latex/arbitrary_order_2026-12-21/check.py) · [Cost ledger](latex/arbitrary_order_2026-12-21/Ledger.csv)

Under **P = NP**, a deterministic one-pass algorithm reconstructs a promised small circuit from arbitrarily ordered addressed bits, even with XOR updates. A common family of parity tests halves the remaining error on each generated sweep. For polynomial circuit size in the address length, total time is near-linear and workspace is polylogarithmic. This removes the distance gap in the [three masked streams](latex/three_masked_streams_2026-12-21/Triangle.pdf) result. On unrestricted tables the decision variants use two deterministic passes or one randomized pass. **The proposed streaming lower bounds are open. The upper bound relativizes and P vs NP remains unresolved.**

## Conditional separation via single-clause Horn punctures · December 21, 2026

[Five-page proof (PDF)](latex/punctured_horn_2026-12-21/Punctured_Horn.pdf) · [LaTeX](latex/punctured_horn_2026-12-21/Punctured_Horn.tex) · [Finite checks](latex/punctured_horn_2026-12-21/check.py) · [Results](latex/punctured_horn_2026-12-21/check_results.txt) · [Cost ledger](latex/punctured_horn_2026-12-21/ledger.csv)

**P versus NP remains open.** One fixed, always-unsatisfiable acyclic Horn 3-CNF family exposes a universal computation's exact output by deletion of one of two marker clauses. Three interchangeable forms of indexed certification are allowed: a split-case refutation of the puncture, an ancestry path in an arbitrary baseline refutation, or a positive-fact derivation. Under P = NP, every input in one fixed self-prefix cylinder eventually needs exponentially large certificate descriptions in all three modes. The open coverage hypothesis H requires only one compressible input infinitely often in each cylinder of an eventually-zero suffix-oblivious program that finishes within 2^(2n/3) steps. The strengthened diagonal decider asks about the entire cylinder, not individual suffix values. The conditional implication and the specified oracle/algebraic-oracle counterexamples are proved; H and an unconditional barrier bypass are not. Finite controls are not asymptotic evidence.

## Conditional separation from noisy adaptive relational exclusion · December 21, 2026

[Read the proof (PDF)](latex/adaptive_exclusion_2026-12-21/Adaptive_Exclusion.pdf) · [LaTeX source](latex/adaptive_exclusion_2026-12-21/Adaptive_Exclusion.tex) · [Finite checker](latex/adaptive_exclusion_2026-12-21/check.py) · [Charged-resource ledger](latex/adaptive_exclusion_2026-12-21/Ledger.csv)

**P versus NP remains open.** This note combines U3472 and U3475 to prove a noisy adaptive exclusion moment inequality and a canonical source bound charging decoder descriptions, shared advice and adaptive nontarget reads. The unproved NARE hypothesis implies P ≠ NP, and the earlier SIR hypothesis implies NARE. An explicit TQBF / multilinear-extension oracle countermodel refutes the natural lifted NARE hypothesis; it is a barrier diagnostic, not a nonrelativizing or nonalgebrizing closure.

## Choosing the simulator after the program · Conditional theorem · December 21, 2026

[Three-page paper (PDF)](latex/simulator_choice.pdf) · [LaTeX source](latex/simulator_choice.tex)

**P versus NP remains open.** A single indexed diagonal program defeats every valid implementation under P = NP at a common exponent. The open converse premise allows a different favorable implementation per program and exponent. A two-copy comparison shows why requiring every implementation would recover the earlier exponential-time circuit easiness assumption.

## CAS-15/16: Adaptive support-mask diagonal · December 21, 2026

[LaTeX paper](latex/cas16_adaptive_support_2026-12-21/CAS16_Adaptive_Support.tex) · [Finite checks (Python)](latex/cas16_adaptive_support_2026-12-21/check.py)

**Conditional separation only. P versus NP remains open.** Assuming P = NP, one fixed locally generated eventually unsatisfiable acyclic Horn family requires exponentially large adaptive support-mask certificate cost at every sufficiently large scale. A certificate uses a compact adaptive variable selector and arbitrarily branch-dependent Boolean support masks, not indexed resolution lines. The infinitely-often subexponential compression hypothesis H is open; H implies P ≠ NP. Explicit EXP-oracle and algebraic-extension counterexamples establish failure of the specified lifted conditional implications; they do not prove an unconditional barrier escape. A second conditional SAT compiler theorem uses the classical covering product to improve the boundary join from 4^U to 2^U times polynomial factors and reaches the strict FLMV point (1.3, 0.3). Compiler hypothesis C is also open. LaTeX compiled locally; 65,536 exhaustive join comparisons and 600 finite Horn checks passed. Independent mathematical review pending.

## Conditional separation from adversarial minimal circuit repair (AMCR-5) · December 21, 2026

[Read the proof (PDF)](latex/amcr5_2026-12-21/AMCR5.pdf) · [LaTeX](latex/amcr5_2026-12-21/AMCR5.tex) · [References](latex/amcr5_2026-12-21/references.bib) · [Finite checks](latex/amcr5_2026-12-21/check.py) · [Cost ledger](latex/amcr5_2026-12-21/Ledger.csv) · U3477

**Conditional only. P versus NP remains open.** One canonical source of zero/one-gate repairs excludes short retained states and bounded online time even with randomization, adaptive SAT-oracle queries and computational reuse. A fixed sound second-level semantic admission covering an unbounded number of positive repairs on arbitrarily high fixed padding exponents would imply P ≠ NP. This coverage hypothesis is open; deterministic NP admission of that scale is already excluded. The manuscript provides a matched oracle and algebraic-extension obstruction, not a nonrelativizing/nonalgebrizing separation. Finite regression checks passed.

## Sparse Toeplitz cancellation and a conditional separation (TR68, December 21, 2026)

[Five-page proof (PDF)](latex/TR68_sparse_toeplitz/TR68.pdf) · [LaTeX](latex/TR68_sparse_toeplitz/TR68.tex) · [Finite tests and ledger](latex/TR68_sparse_toeplitz/)

**P versus NP remains open.** For all uniform generators, subexponential-size prediction of some subexponentially sparse column sum along a subsequence is equivalent to predicting the first column under the same asymptotic quantifiers, at error 1/8 plus vanishing slack. Either premise would imply P ≠ NP. Both remain open. The proof handles arbitrary shifts and carries and leaves the dense TR63 case unresolved.


## Conditional separation from prediction on independent pairs · December 21, 2026

[Four-page proof (PDF)](latex/paired_history.pdf) · [LaTeX source](latex/paired_history.tex)

**P versus NP remains open.** For a fixed XOR of independently clocked programs, P = NP would rule out even weak equality prediction at every sufficiently large length within the stated budget, including tests with adaptive SAT gates. The paper gives an entropy bound for transcript collisions, a rare-event counterexample, and the exact reduction back to one-input prediction. The predictor hypothesis is unproved and the proof relativizes.

## Conditional separation from permissive local-window invariants · December 21, 2026

[LaTeX proof](latex/conditional_local_window_invariants.tex)

**Conditional only. P versus NP remains open.** The manuscript proves that `H_LW` implies P ≠ NP. The open hypothesis asks for infinitely frequent subexponential descriptions of inductive local-window predicates for every eventually rejecting padded program on one fixed universal machine. Unlike exact history reconstruction, the predicates may overapproximate reachable windows and need only certify the final rejecting bit. Under P = NP, a fixed diagonal program instead requires exponential certificate descriptions at every sufficiently large length. The bounded authentication, ordinary circuit descriptions and unknown solver exponent are charged; no nonrelativizing or nonalgebrizing closure is claimed.

## Weak prediction of a universal history · Conditional theorem · December 21, 2026

[Four-page paper (PDF)](latex/conditional_history_list.pdf) · [LaTeX source](latex/conditional_history_list.tex) · [Earlier history argument](latex/conditional_history.pdf)

A predictor with advantage as small as 2^(-Θ(√n)) suffices at the corresponding encoding scale if its AND count is subexponential along an unbounded sequence. Shared anchors recover every history bit. The reverse reduction shows that the premise is equivalent to every language in E having subexponential circuits along some unbounded sequence of lengths. **This premise is open. P versus NP remains unresolved.**

## One bit below parity · Conditional P versus NP theorem · December 21, 2026

[Five-page paper (PDF)](latex/one_bit_reconstruction_2026-12-21/OneBit.pdf) · [LaTeX source](latex/one_bit_reconstruction_2026-12-21/OneBit.tex) · [Finite checks](latex/one_bit_reconstruction_2026-12-21/check.py)

**P versus NP remains open.** A decoder can recover any missing bit of a b²-bit table with b advice bits and b−1 other probes. If P = NP, every fixed polynomial-time decoder has a polynomial-time table generator that defeats exact recovery with one fewer advice bit and also defeats 7/8 accuracy with ⌊9b/20⌋ advice bits, for all sufficiently large powers of two b. **The converse hypothesis H is unproved.** Section 4 shows why its direct oracle extension fails even with multilinear access.

## Conditional separation from sparse recognition · December 21, 2026

[Read the four-page proof (PDF)](latex/sparse_recognition_2026-12-21/Sparse_Recognition.pdf) · [LaTeX source](latex/sparse_recognition_2026-12-21/Sparse_Recognition.tex)

**P versus NP remains open.** One fixed polynomial-hierarchy test satisfying Hypothesis H would imply **P ≠ NP**. On uniformly described Boolean circuits the test may abstain and make false assertions on a density-zero set of scales. When outputs are almost always zero in natural density, it must correctly recognize zero infinitely often. A separate test for each budget exponent exists unconditionally. Obtaining one test across all exponents remains open. Page 4 gives counterexamples to the specified ordinary and algebraic oracle lifts of the conditional implication.

## Robust counterexamples under adaptive queries · December 21, 2026

[Proof (PDF)](latex/Adaptive_2026-12-21/Adaptive.pdf) · [LaTeX](latex/Adaptive_2026-12-21/Adaptive.tex) · [Finite checks](latex/Adaptive_2026-12-21/check.py) · [Ledger](latex/Adaptive_2026-12-21/ledger.csv)

**Conditional separation.** Under P = NP, an efficient online labeler forces every n²-gate circuit to make at least ⌊L/10⌋ errors on L = 4n²⌈log₂ n⌉ adaptively chosen distinct addresses for all sufficiently large n. Hypothesis H says every efficient labeler can be defeated infinitely often. **H remains open.** The counting argument relativizes. Separately, U3474 proves exact repeated and fractional test costs at the minimum circuit budget, including alternating AND and OR wrappers.

## Three masked streams and a conditional P vs NP result · December 21, 2026

[Proof (PDF)](latex/three_masked_streams_2026-12-21/Triangle.pdf) · [LaTeX](latex/three_masked_streams_2026-12-21/Triangle.tex) · [Exhaustive small checks](latex/three_masked_streams_2026-12-21/check.py)

**P vs NP remains open.** Under P = NP, a deterministic one-pass algorithm recovers all three failure indicators from separately ordered, commonly masked streams under a distance-gap promise. It uses polylogarithmic workspace and near-linear total time, including an offline sweep over generated addresses. Ruling out simultaneous time $O(N^{1.01})$ and space $O(N^{0.01})$ for this promise problem would separate P from NP. That lower bound is unproved. The promise has not been established for arbitrary SAT computations.

## Conditional separation from split checkpoint compression · December 21, 2026

[LaTeX proof](latex/cauc_split_checkpoint_2026-12-21/CAUC_Split_Checkpoint.tex) · [Proof commit](https://github.com/j15marti/pvsnp/commit/8fd96cb502653a7b709a21ed7bda1844f7fbc998)

**Conditional implication only; P versus NP remains open.** In the Circular Adversarial Unary Clock (CAUC) model, assuming P = NP, a single fixed ordinary machine has nonhalting self-tagged executions at every sufficiently large fixed even clock exponent whose split-checkpoint certificate cost exceeds a fixed positive power of its clock. The fixed Sigma-4 admission test allows independently chosen interval circuits with shared authenticated boundary records; it does not require a global history circuit or uniform construction of the interval certificates. The paper proves that the stated infinitely-often subpower coverage hypothesis H implies P ≠ NP. H remains unproved; neither nonrelativization nor nonalgebrization is established. A second exact Sigma-2 test trades the extra alternations for paid short-window replay. Independent proof review and LaTeX compilation are pending.


## Conditional separation from weak prediction on cubic expanders · December 21, 2026

[Read the six-page proof (PDF)](latex/port_prediction_2026-12-21/Port_Prediction.pdf) · [LaTeX source](latex/port_prediction_2026-12-21/Port_Prediction.tex) · [Finite checks](latex/port_prediction_2026-12-21/check_ports.py)

**P versus NP remains open.** On one explicit family of cubic expanders, every maximum independent set encodes the same relative membership bits at marked vertices. Theorem 1 shows that under P = NP, even a small prediction bias requires exponentially many AND gates in the index-length parameter. **Hypothesis H is unproved.** It asks for subexponential predictors on infinitely many lengths and would imply P ≠ NP. Section 6 gives counterexamples to two specific oracle lifts. Section 7 proves a size limit for the earlier path-subdivision construction.

## Conditional separation from the first small conflict · December 21, 2026

[Four-page proof (PDF)](latex/first_core_2026-12-21/FirstCore.pdf) · [LaTeX](latex/first_core_2026-12-21/FirstCore.tex) · [Finite checks](latex/first_core_2026-12-21/check.py)

**P versus NP remains open.** Under P = NP, a one-pass algorithm can detect the first small sample that no size-n² circuit fits, minimize it, and generate every deletion witness using polynomial time in n per incoming label of a 2ⁿ-bit truth table. It can also produce a minimally UNSAT 3-CNF. A worst-case time lower bound excluding O(N^1.01) for even the final decision on the specified one-work-tape model would imply P ≠ NP. **That lower bound is unproved.** The simulation relativizes and the algebrization barrier remains open.

## Conditional separation from relative-output certificate coverage · December 21, 2026

[Compiled LaTeX source](latex/relative_output_rank_2026-12-21.tex) · [Proof commit](https://github.com/j15marti/pvsnp/commit/821630ecb792d20b7662e23ffbc5498d395df45d).

**P versus NP remains open.** The note proves the conditional implication RC ⇒ P ≠ NP. RC is an **unproved** hypothesis requiring polynomial-size indexed degree-two refutations of wrong neighboring-pair output parities on a superpolynomial number of distinct input endpoints for every fixed exponentially sized, polynomially indexable ordinary Boolean circuit family. Under P = NP, a canonical relationally hard table in E admits only polynomially many such endpoints at any fixed certificate cap. The proof specializes U1580 and credits U0405–U0406. Neither absolute output certificates nor a connected relation graph are required. The local Boolean gate identities are a candidate structural mechanism; a nonrelativizing and nonalgebrizing coverage theorem is not established. The LaTeX source compiled successfully; this is a conditional separation criterion, not a completed unconditional proof.

## Conditional separation from sparse implicit refutations · December 21, 2026

[Read the proof (PDF)](latex/conditional_sparse_implicit_refutations.pdf) · [LaTeX source](latex/conditional_sparse_implicit_refutations.tex) · [Finite checker](verification/implicit_exclusion_check.py)

**P versus NP remains open.** This note proves the conditional implication SIR ⇒ P ≠ NP. SIR is an unproved hypothesis requiring compact circuit-indexed resolution refutations for some false word on an inverse-polynomial fraction of blocks of specified succinct deterministic histories. If P = NP, the canonical source constructed in the manuscript admits such exclusions on only polynomially many blocks at any fixed polynomial certificate cap. The note also derives a finite-field rank-defect information bound and explicitly does not claim a nonrelativizing or nonalgebrizing closure.

## Recursive coloring and negative evidence · December 21, 2026

[Proof (PDF)](latex/recursive_color_trace_2026-12-21/Trace.pdf) · [LaTeX](latex/recursive_color_trace_2026-12-21/Trace.tex) · [Exact checks](latex/recursive_color_trace_2026-12-21/check.py)

**Unconditional trace bound, open transfer.** After projection to CLIQUE, almost every isolated clique forces every accepting trace of a small exact circuit to use many crossing neighbors or many outside negative edges. The proof allows shared gates. Hypothesis H would imply **P ≠ NP** but remains equivalent to the separation given this bound. No unrestricted circuit lower bound is claimed.


## Conditional separation from Horn proof compression · December 21, 2026

[Read the paper (PDF)](latex/horn_compression_2026-12-21/Horn_Compression.pdf) · [LaTeX source](latex/horn_compression_2026-12-21/Horn_Compression.tex) · [Finite checks (Python)](latex/horn_compression_2026-12-21/check.py)

**Conditional only. The compression hypothesis H is open. P versus NP remains unresolved.** If P = NP, one locally generated family of eventually unsatisfiable acyclic Horn 3-CNFs requires exponentially large descriptions at every sufficiently large scale, even when each assignment to a small variable set can use a different indexed resolution proof. H asserts infinitely frequent subexponential compression for every such family. The paper proves that H implies P ≠ NP, gives a sufficient shallow-derivation criterion, and exhibits an oracle counterexample to the specified relativized and algebraic lifts of the implication. The finite tests check local proof rules and a chain example. Independent proof review is pending.

## Conditional P vs NP result from online prediction · December 21, 2026

[Read the proof (PDF)](latex/online_prediction_2026-12-21/Online_Prediction.pdf) · [LaTeX](latex/online_prediction_2026-12-21/Online_Prediction.tex) · [Finite checks](latex/online_prediction_2026-12-21/check.py) · [Cost ledger](latex/online_prediction_2026-12-21/Ledger.csv)

Under **P = NP**, a deterministic polynomial-time-per-example learner makes at most *s* mistakes on any sequence consistent with an *s*-bit Boolean circuit description. In known address order, it can recover an equally short circuit in one pass. This yields a streaming algorithm for compatible lists when one side has a hidden short generator. Forcing *s* + 1 mistakes against every efficient learner, or proving the stated streaming lower bound, would imply **P ≠ NP**. **Both lower bounds are open.** The learning argument relativizes. This is a conditional implication, not a resolution of P vs NP.

## Conditional separation via Toeplitz codes (TR63, December 21, 2026)

**P versus NP remains open.** [Proof (PDF)](latex/TR63_toeplitz/TR63.pdf) · [LaTeX](latex/TR63_toeplitz/TR63.tex) · [Checks and ledger](latex/TR63_toeplitz/)

Theorem 1 proves that a deterministic construction lower bound (Hypothesis H, open) would imply P ≠ NP. Almost all seeds work. Under P = NP, prefix search constructs one in polynomial time. Theorem 3 gives an unconditional tradeoff for low rank, shared Boolean gates and column errors on good seeds. The argument leaves the oracle barriers open.


## Conditional result from local matrix compression · December 21, 2026

[Four-page proof (PDF)](latex/patch_compression.pdf) · [LaTeX source](latex/patch_compression.tex)

**P versus NP remains open.** If P = NP, a polynomial-time generator can print matrices in which every sufficiently large ordered square patch resists a combination of low rank, short circuit predictions, overlapping rectangle flips and sparse errors. The proof allows patches down to side 16 times the ceiling of log₂ n. The converse hypothesis H, that every generator admits at least one such compressible patch at infinitely many sizes, would imply P ≠ NP. H is unproved and may be false. The paper explains its connection to range avoidance and the remaining oracle barriers.

## Conditional separation from approximate circuit size · December 21, 2026

[Read the proof (PDF)](latex/conditional_history.pdf) · [LaTeX source](latex/conditional_history.tex)

**P versus NP remains open.** The note proves that if P = NP, one fixed binary encoding of a universal computation history requires exponentially many AND gates for 63/64 agreement at every sufficiently large parameter. Conversely, subexponential AND counts for that accuracy along an unbounded subsequence would imply P ≠ NP. **The approximation hypothesis (H) is unproved.** The note includes the local verification budget, diagonal clock, error correction and nonuniform reconstruction costs.

### Monotone P versus NP separation and compulsory elimination growth, December 17, 2026 (Pacific Time)

[LaTeX proof](latex/monotone_p_vs_np_2026-12-17.tex) · [proof commit](https://github.com/j15marti/pvsnp/commit/2578c3f6382dbc5031bae8f8c74acdc4174f5d73).

**Established scoped separation:** mP is strictly contained in NP, where mP denotes polynomial-time uniform polynomial-size AND/OR circuits without negated inputs. A monotone CLIQUE language in NP has superpolynomial monotone circuit complexity by classical Razborov and Alon–Boppana lower bounds, even without uniformity. The manuscript gives an explicit polynomial-size existential 3-CNF encoding and derives compulsory cumulative positive gate growth sum_j epsilon_j = omega(log v) for every exact witness-elimination sequence ending in a monotone circuit, regardless of elimination order or DAG sharing.

**Closure status:** this is a restricted-model separation, not P versus NP. The transfer to general circuits with NOT gates and to unrestricted SAT decision remains unproved. The underlying lower bound is classical; independent novelty review and LaTeX compilation are pending.

### Bidirectional time-space squeeze with retained semantic rank (BTSR-1), December 11, 2026 (Pacific Time)

[Research note and proof audit](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_bidirectional_time_space_squeeze.md) · U1580–U1581.

**Proved scoped results:** indexed GF(2) constraints retain effective semantic rank rho=rank[U V]-rank(V); simultaneous counting constructs a canonical source with superpolynomial circuit complexity and a rank cap for compatible small ordinary generators. A fixed padded universal checkpoint auditor with simultaneous time/space exponents c,e induces a rank-one squeeze matrix with spectral radius (c+e)/2. In the stated virtual-input model c+e<2 contradicts the deterministic time hierarchy, independently of PH collapse. Williams and Shalunov space reductions do not guarantee retention of the original time bound.

**Closure status:** a source-specific repeatable bidirectional contraction using one fixed PH oracle, shrinking fully charged size while retaining authenticated rank, would imply NP is not contained in P/poly. Its existence and transfer to PACD/ABRM remain unproved. No P versus NP separation is claimed.


### Affine coordinate bounds and exact source clocks, December 11, 2026 (Pacific Time)

[Complete proof and scope audit](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_affine_order_and_exact_source_clocks.md) · [12-page PDF](https://chatgpt.com/library?file_id=libfile_faad7d1915088191badd4ba7e05ff2d1&account_id=personal) · [LaTeX and complete audit package](https://chatgpt.com/library?file_id=libfile_3321c121b3b0819191e40c6658d9d02d&account_id=personal) · U1564, U1565, U1566; encoding-specific proof added to U0029.

**Proved scoped results:** a compact modular permutation forces exponential coordinate capacity for every injective fixed affine lift over any finite field, yet admits polynomial-time modular jumps and a universal binary-horizon identity test. A succinct one-hot representation and a phase-sensitive chart explicitly delimit the lower bound. Fully charged logarithmic savings can satisfy the original diagonal clock at equal polynomial exponents; a longer source clock helps only with the stated dependence on that actual longer horizon. Making the source exponent an input yields a coNEXP-complete compact language, without contradicting fixed-exponent PH collapse.

**Closure status:** the existing accepting-branch diagonal is credited to U0028; canonical coverage for the final admission within its native source clock remains unproved. Exact audits passed 10,040 jump comparisons, 2,040 chart checks, 414 universal tests, 527 divisibility checks, small matrix enumerations, and 21,874 cost-accounting controls. No unrestricted SAT lower bound or P versus NP separation is claimed.


### Static-key symbolic span synthesis (SKSS-1), December 11, 2026 UTC

[Proof and resource audit](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_2100Z_static_key_symbolic_span.md) · U1552–U1553.

**Proved scoped compiler:** immutable shared Boolean keys with arbitrary explicit key-only guard and matrix-entry circuits admit constructive pointwise echelon bases of exact chronological transfer spans, using a shared Boolean circuit DAG rather than 2^r boundary tables. One equivalent Circuit-UNSAT residual retains actual correlations and collapse sensitivity; a full-rank mirror sweep has half projected native co-source acceptance and prefix-specific coverage, not self-prefix coverage. 120 random grammars, 5,484 exact key-span checks, 16,452 linear tests, 510 projected payloads and 87,380 branch paths passed. Actual source conversion, key size, cold verification and subcritical coverage remain open. No separation claimed.

### Canonical source guarantee audit, December 11, 2026 (Pacific Time)

[Proof and source-coverage audit](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_canonical_source_hash_bridge.md) · [Complete Python audit](verification/canonical_source_hash_bridge_2026-12-11.py) · [Exact results](verification/canonical_source_hash_bridge_2026-12-11_results.json) · U1527.

**Integration:** U0051's complete shared-boundary matrix rule combines with U1499's affine relations and U1518's nonlinear charts to verify source-authenticated universal endpoint equalities, including branch-dependent affine matrices. The composition principle is credited to the existing result. A new scoped reduction shows that one persistent Boolean controller with stored cells and a fixed address schedule already makes universal endpoint zero coNP-complete. Exact finite refinement can enforce source semantics, but its original-scale cost is unbounded by the current proof. Both supplied scripts and new matrix, nonlinear-chart, shared-label and circuit-to-controller checks passed. The strongest applicable spine remains ABRM plus PACD/CO-SACL: canonical coverage for the final verifier and alpha(d)+(gamma-1)lambda(d)<d-1 are still unproved. No P versus NP separation claimed.

### Polynomial relational receipt monoid (PRRM-1), December 11, 2026 UTC

[Proof and resource audit](research/bitmap_closure_agents/10_synthesis/2026-12-11_2038Z_polynomial_relational_receipt_monoid.md) · [commit f97fb4d](https://github.com/j15marti/pvsnp/commit/f97fb4da38cc0013ccb331c512d2516f9d0b517b) · U1525–U1526.

**Proved scoped extension:** U1499's authenticated independent-cell GF(2) periodic affine register schedules admit exact degree-q terminal testing by endpoint-conditioned square-free monomial spans and bilinear sumset composition, using binary powering without expanding the repeat horizon. D=sum_{i<=q} binom(k,i) features; identical spans for a full k-bit cube and cube missing one point at every q<k show an exact representation limit. 240 random systems, 2,946 endpoint spans, 11,784 polynomial tests, 44 missing-point controls, 4,088 native projected external payloads and a 2^100+1 repeat control, zero discrepancies. Exact hash indexing does not authenticate state equality. Williams general product correction retained (phi, not 2cos(pi/7)); exact positive-space certificate reevaluated. No canonical self-prefix coverage, unrestricted lower bound, or P versus NP separation claimed.


### Relational affine hash monoid (RAHM-1), December 11, 2026 UTC
[Proof, charged model and dependency audit](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1957Z_relational_affine_hash_monoid.md) · [commit c7209d9](https://github.com/j15marti/pvsnp/commit/c7209d9a3240dc7e1407919be7fad45334aad4b9) · U1499–U1500.
**Proved scoped synthesis:** endpoint-conditioned affine hulls of weighted local paths compose exactly under chronological phase matrices for independent-cell zero-drift periodic schedules. Binary powering verifies all affine terminal predicates, with no expanded history, even with singular matrices and genuine local nondeterminism. A mirrored native PACD prefix has vanishing rolling register on every path and exactly half projected co-source acceptance; near-linear specialized admission does not cover the canonical self-prefix. Exact tests: 350 systems, 1,020 global hulls, 3,320 endpoint-conditioned hulls, 96,126 affine tests, binary repeat 2^100, zero discrepancies. Hash summaries establish recurrence semantics, not unavoidable sequential work. ABRM's original-scale crossing and independent canonical coverage remain unproved; no separation claimed.

### Indexed algebraic proofs and quadratic address contraction, December 11, 2026 (Pacific Time)

[15-page proof and closure audit](https://chatgpt.com/library?file_id=libfile_d64ed2fb5e78819186a4316054845c7d&account_id=personal) · [Complete LaTeX, three audit suites and results](https://chatgpt.com/library?file_id=libfile_d312f315c8288191b6ce03a559f2f25f&account_id=personal) · unconditional index U1481–U1488.

**Proved scoped results:** fixed-ID compressed polynomial-calculus grammars are polynomially equivalent to general division-free integer IPS certificates; five formal polynomial registers suffice in one direction. Terminal-identity checking is PIT-equivalent and has a compact exact nonidentity witness, removing sparse-support and intermediate-height caps from the collapse-sensitive mode. Shared reverse difference weights linearize IPS with O(edges) additional arithmetic gates. Quadratic address-collision observations extend PARE to sum_ij 2^(r_ij+2t_ij+b_i+b_j) Gauss sums; a noncommuting triangular affine-quadratic chart group supports exact DAG reuse. All three exact finite audits pass, including source-mismatch, ordering and unattainable-alias controls. The manuscript credits the established algebraic and implicit-proof literature.

**Closure status:** no P versus NP separation. Formal polynomial registers are not machine-space cells. Source-bound certificate coverage and the strict original-scale inequality c*a(d)<d-1 remain unproved. The earlier BIL-4 solver-local laws supply a concrete next certificate target; exact hashing and qualitative polynomial simulations alone do not establish its size bound.

### Translated trace authentication and exact reuse (TTAR-1), December 11, 2026 UTC
[Proof and audit](research/bitmap_closure_agents/10_synthesis/2026-12-11_1931Z_translated_trace_exact_reuse.md) · [commit 8909fff](https://github.com/j15marti/pvsnp/commit/8909fff7be43feb62499174e383cf9d9c9eb683f) · U1470.
**Scoped result:** for authenticated cyclic finite-tape traces with fixed writes, read guards and net head translations, exact nearest-writer arithmetic progressions verify all repeats and post-state point queries without expanding the binary horizon. Universal rejection requires all choices have the verified effect and a rejecting suffix. 10,000 random traces / 4,092 distinct external payloads tested, zero discrepancies. **Williams correction:** the established general polynomial time-space product exponent is phi (Theorem 4.11), not 2cos(pi/7); the latter applies at subpolynomial space (see Section 4.5 footnote 9, [original paper](https://people.csail.mit.edu/rrw/automated-lbs.pdf)). Exact positive-space certificate at c=1.246, eps=.623 reproduced independently. Mandatory canonical self-prefix coverage remains open. No P versus NP separation.


### Exact hashes and indexed proof authentication, December 11, 2026 (Pacific Time)

The revised paper records each reuse as a separately hashed ledger event and checks the exact referenced derivation and assumption scope.

[28-page PDF](latex/exact_hashes_and_indexed_proof_authentication_2026-12-11/exact_hashes_and_indexed_proof_authentication_2026-12-11.pdf) · [Complete LaTeX and audit package](latex/exact_hashes_and_indexed_proof_authentication_2026-12-11/exact_hashes_and_indexed_proof_authentication_2026-12-11_source.zip) · [Editable sources and build instructions](latex/exact_hashes_and_indexed_proof_authentication_2026-12-11/README.md) · [Exact audit runner](latex/exact_hashes_and_indexed_proof_authentication_2026-12-11/run_audits.py).

**Proved scoped mechanisms:** exact characteristic-zero sparse fingerprints; finite authentication of polynomially indexed deduction residuals; shared affine variable names with exact alias handling; bounded-degree root-factor fingerprints over binary variable identifiers; and source-bound grammar verification of polynomial-calculus programs. The package includes the full bibliography, six complete Python audits, exact results and verified checksum manifests. A structured source-bound family with 3(2^100-1) transitions is checked using twelve transition samples plus its bases and endpoint. All six audit suites pass with zero discrepancies; the source formula is deliberately easy, so this is a verification control rather than a hard-SAT benchmark.

**Remaining closure condition:** no P versus NP separation or universal solver-to-index compression is claimed. Source-bound index existence, sufficient coverage of distinct original inputs, and the original-scale charged inequality alpha(d)+(gamma-1)lambda(d)<d-1 remain unproved. Hashing actual solver steps preserves polynomiality; the Williams time-space bound requires its own same-machine resource transfer. This repository publication adds scoped index entries U1451–U1459; statements in the archived report about the earlier registry state describe preparation before publication.

### Guarded module fixed-point synthesis (GMFP-1), December 11, 2026 UTC
[Proof and dependency audit](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1901Z_guarded_module_fixed_point.md) · [commit 2271ad4](https://github.com/j15marti/pvsnp/commit/2271ad47c5f4728ef0ded34d8ad25fb009a0171d) · U1438–U1439.
**New scoped result:** for an explicit authenticated finite graph, simultaneous descending coefficient-space iteration synthesizes the greatest inductive vanishing family within supplied feature and state-dependent multiplier dictionaries in at most their total dimension strict rounds. Exact GF(2) bounded-degree evaluation kernels or Q full-support PARE Gram kernels supply local linear constraints; rational intermediate bit growth, template acquisition and all source binding remain charged. A native parity-cut source refutes universal coverage by mandatory real-degree <k/2 dictionaries while signed parity/source-specific induction succeeds. 160 small systems, 40,960 subspace pairs, 112 projected payloads and 4,064 logical branches checked; no discrepancies; Lean unavailable. ABRM crossing and independent canonical coverage remain open; no P versus NP separation.

### Pair-local address-rank energy contraction (PARE-1), December 11, 2026 UTC
[Proof, GCCM-1 and dependency audit](research/bitmap_closure_agents/10_synthesis/2026-12-11_1830Z_pair_local_address_rank_energy.md) · [commit a902a12](https://github.com/j15marti/pvsnp/commit/a902a1229b727ed4d3a8d18eff68f3c57834b901) · unconditional index U1418–U1419.
**New scoped theorem:** explicit affine-address, jointly quadratic signed packet pairs can be integrated exactly over a shared immutable table by conditioning only on a basis of feasible pair-local collision-equation linear parts. At most sum_ij 2^(r_ij+b_i+b_j) quadratic phase sums, with no dependence exponential in pair occurrence count at fixed rank and guard count, no global collision lattice, and polynomial peak working storage on the complete explicit processing length. Complementary to PLAM's occurrence-support parameter. Tagged independent selector groups force 2^s global collision flats yet pair-local rank at most one with growing quadratic support; a fixed native PACD cylinder has exact half projected acceptance and complete prefix-specific coverage, not self-prefix coverage. Exact rational tests: 180 random energies / 1620 pair checks, 672 projected payloads, zero discrepancies. Reproduced Buss–Williams c=1.246, eps=.623 exact certificate and audited U1407's one-sided virtual-input golden-ratio CM exclusion (not implied by collapse). ABRM crossing and independent canonical source coverage remain open; no P versus NP separation or unrestricted lower bound claimed.

### Indexed signed certificates and reversible address maps, December 11, 2026 Pacific

[Complete proof note](https://chatgpt.com/library?file_id=libfile_43dbc22d88fc81919dfda005d2245b27&account_id=personal) · [LaTeX, bibliography, complete Python audit and exact results](https://chatgpt.com/library?file_id=libfile_2595445b19cc8191bf0097263c3922ae&account_id=personal).

**Proved scoped extension:** PLAM single-selector energies are invariant under a common table-independent injective address remapping, allowing authenticated reversible nonlinear address circuits over affine base addresses. **Exact boundary:** two reads from a two-cell table with one arbitrary computed address already encode Circuit-UNSAT; making addresses affine retains the circuit-legality guards. Source-bound local-violation certificates give a conditional one-slowdown IHD threshold ca<d-1; the separate ABRM co-source route still needs universal rejection invariants and independent projected source coverage. Six scoped results are indexed as U1412–U1417. The executed exact audit checked 3,858 conditions with zero discrepancies. No separation or unrestricted SAT lower bound is claimed.

### Pair-local alias moment synthesis (PLAM-1), December 11, 2026 UTC
[Proof, dependency DAG, and exact tests](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1753Z_pair_local_alias_moment_synthesis.md) · [commit b980223](https://github.com/j15marti/pvsnp/commit/b980223df2c03fff198775c4fdf886356150a096).
**New scoped theorem:** exact probability-normalized squared residual over a single shared immutable Boolean table retains the same zero criterion as ASSE but needs only packet-pair marginals. Walsh expansion and the Rademacher moment-cumulant partition identity convert each pair into affine-restricted quadratic phase sums, with at most s² 4^q Bell(q) 2^(2b) evaluations for s packets, q maximum pair occurrence support, b guards per packet. No global collision lattice, independent alias guesses, or full table materialization. Polynomial for q=O(log N/loglog N), b=O(log N), polynomial explicit input. Independent tagged pairs force 2^r global lattice entries but exact pair-local energy 0 or r(r+1)/4; fixed native PACD source has half projected acceptance and complete cylinder-specific admission only. ABRM may register this deterministic mode after source authentication; conditional crossing max(a_D,gamma a_U)<d−1 (or batched alpha+(gamma−1)lambda<d−1) still needs independently proved canonical coverage. Executed 180 random energies, 12 independent-alias controls and 10,920 projected payloads, zero discrepancies. Lean unavailable. No separation or unrestricted lower bound claimed.

## Unconditional results index

[unconditional.txt](unconditional.txt) collects the project's source-indexed unconditional results, restricted-model theorems, exact constructions, counterexamples and proved equivalences, each with a brief description and original proof link. All research agents must consult this index and the relevant source proofs before each iteration; see [AGENTS.md](AGENTS.md). [Survey scope, corrections and exclusions](research/unconditional_registry_audit_2026-12-11.json) are recorded separately.


### Alias-stratified signed energy (ASSE-1), December 11, 2026 UTC
[Proof, resource and source coverage audit](research/bitmap_closure_agents/10_synthesis/2026-12-11_1733Z_alias_stratified_signed_energy.md) · [commit cc4823e](https://github.com/j15marti/pvsnp/commit/cc4823e860f5adc49014045c357437876968efbd).
**New scoped theorem:** for explicit affine address maps and signed quadratic packet residuals, enumerate distinct nonempty intersections of address-equality flats, merge shared aliases before local energy evaluation, and use exact poset inversion to recover the joint squared residual over all consistent addresses and values. Zero certifies identity without independent local-value assumptions or switching-sector enumeration. With P intersection flats, s packets and b equations per packet, at most O(P^2 s^2 2^(2b)) quadratic phase evaluations plus polynomial closure and inversion work. Common aliases have P=2 even with arbitrarily many paired reads and a full-rank signed phase; independent selectors can force P=2^r for this explicit lattice, but direct symbolic checking may remain easy. A fixed native PACD cylinder has exact half projected acceptance and complete source-specific coverage, not diagonal self-prefix coverage. ABRM retains charged deterministic modes and residual collapse costs; neither canonical conversion nor independent near-complete coverage established. Tested 240 random energies, 16 full-rank cases, eight closure counts and 10,920 distinct projected payloads, zero discrepancies. Lean unavailable. No separation or unrestricted lower bound claimed.

### Exact two-copy signed partition synthesis (BSP-1), December 11, 2026 UTC
[Proof and source/coverage audit](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1701Z_bell_signed_partition_synthesis.md) · [commit 3a5bb11](https://github.com/j15marti/pvsnp/commit/3a5bb11514440fc5100f873b838731878608a72c).
**New scoped theorem:** for a nonzero explicitly listed signed affine-quadratic amplitude, the span of coordinatewise products u*v on the support of its two-copy Bell transform determines every independent-variable cut. Exact quadratic Gauss sums recover that span in O(n^2) support probes, each with at most R^4 atom-pair contractions; basis column signatures recover the unique finest partition and anchor restrictions recover factors. No quantum access, free advice, guessed partition, or general PIT assumption. Two gated-equality blocks give a native PACD cylinder of limiting projected acceptance density 1/4 and compact signed representation despite exponential fixed-cut rank; even one such block is indecomposable but easy. Fully charged construction and source authentication are not implied by factorization. ABRM plus NP=coNP still requires independent canonical coverage with original-scale exponent alpha+(gamma-1)lambda<d-1. Completed finite tests: 273 Boolean tables, 24 signed instances, 2,988 Bell coefficients, 22 signed partition recoveries, 19,472 projected payload checks; no discrepancies. A larger Python run timed out, Lean unavailable. No separation claimed.

### Signed guard Gram-gap selector admission (December 11, 2026)
[Proof and source/coverage audit](research/bitmap_closure_agents/10_synthesis/2026-12-11_1625Z_signed_guard_gram_gap.md) · [commit 40e63e9](https://github.com/j15marti/pvsnp/commit/40e63e947130993635ae6604f07ce532cd38e0f8).
**New scoped synthesis:** exact Gram minimization of a source-bound legal guard dictionary yields lambda=|S|-b^T a (G a=b); the number of uncovered states is at most lambda, so lambda<1 proves actual selector totality even without an exact signed cover identity. Affine elimination and quadratic phase sums check pair intersections without switching-sector enumeration; all labels, products, emission and access charged. Three affine guards give lambda=1/3 but no exact identity; sparse disjoint affine extensions retain this strict gap at arbitrary dimension. Replicating the same overlap gives lambda=2^r/3 and defeats the degree-one test despite totality. A fixed native PACD prefix with complementary full-polar-rank quadratic guards has exact half projected external acceptance and polynomial checking, avoiding the specified 2^rho affine-sector expansion, but does not supply self-prefix coverage. Reconstructed scoped SRGD backward invariant, quadratic test count, switching rank and local K from actual peer notes. Under NP=coNP, the charged max(a_D,gamma a_U)<d-1 crossing still requires independently established canonical coverage. No separation or unrestricted lower bound. Finite tests: 1000 phase sums, 3206 pair intersections, 300 rational optimizations, 2728 projected source cases, zero discrepancies. Backup audit identifies missing coverage edge; Lean not available.

**Research status: P versus NP remains open.** This repository contains proved intermediate results, conditional separation criteria, and documented proof-completion challenges. It does not contain an independently verified proof of P ≠ NP or P = NP.

Last curated: December 11, 2026 (Pacific Time).


### Adaptive batched residual-moment admission (ABRM-1), December 11, 2026 UTC

[Proof, resource audit and finite controls](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md) · [commit 11dad8f](https://github.com/j15marti/pvsnp/commit/11dad8f080bdb8573de5a53f83233577020bfeb0).

**New scoped synthesis:** a fixed source-bound scheme may guess one shared index and authenticate adaptive addressed reads in a single ordinary multitape run by sorting the read logs against immutable source/index tables. For Q including full index, preprocessing, all local extraction and emitted residual circuit sizes, the under-NP=coNP nondeterministic time is soft-O(Q + sum_i min(D_i, 2^r_i L_i, L_i^gamma)), where deterministic structured checks D_i and exhaustive assignment checking with authenticated gate traces are unconditional, and only the last mode uses collapse. A weaker sufficient PACD target is near-complete projected canonical coverage with Q<=N^((1-delta)d+o(1)), fixed delta>0, and maximal explicit residual length N^lambda(d) with lambda(d)=o(d): alpha+(gamma-1)lambda<d-1 for large fixed d. Deterministic costs need not all be o(d). This is a conditional implication; independent canonical coverage is unproved. A fixed subcritical scheme using only unconditional modes necessarily misses its own positive-density accepting cylinder. Verified adaptive logs, parity cylinder coverage and quantifier counterexamples in finite tests; no Lean runtime available. No separation or unrestricted resource lower bound claimed.

### Exact integer moment-gap reflection, December 11, 2026 UTC

[Detailed synthesis and proof](research/bitmap_closure_agents/10_synthesis/2026-12-11_1433Z_integer_moment_gap_reflection.md) · [commit 324b67f](https://github.com/j15marti/pvsnp/commit/324b67f98baae003f0a4a756c8ee81ac50508e3b).

**New scoped theorem:** for an explicit source-authenticated read-once GF(2) tensor relation, let K(w) be the integer challenge violation count. A homogeneous symmetric-moment DP of width B=binom(2^W+2q-1,2q) computes exact M_0,...,M_(2q), without a bitmap. Rational Gram minimization yields lambda_q=min_{P(0)=1,deg P<=q} sum_w P(K(w))^2; lambda_q<1 proves every row nonzero, and floor(lambda_q) bounds the number of zero rows. Exact when there are at most q positive count values, but a constant-width comparator with 2^h distinct consecutive counts succeeds at q=1 while every single-prime annihilator needs degree >=2^h or fails. Constant-width even/odd parity selector families share the first 2q moments despite differing on existence of a zero row, limiting moment-only tests. Explicit one-hot conversion still incurs the all-tree lookup width cost identified by adversarial audit. Conservative simultaneous ordinary multitape O(L^8) time and O(L^2) space on the fully charged processing parameter L; no free conversion or source binding. Conditional PACD crossing max(a_D,gamma a_U)<d-1 still requires independent canonical-source coverage; aggregating external/witness pairs is not projected density. Reviewed nine fresh peer commit excerpts; 100 random trees, 388 moment checks, 100 rational optimizations, 120 matched moment checks, 2,728 parity-selector and 126 comparator row counts, six residual checks, all passed. No separation claimed.

### Odd-characteristic count annihilators and symmetric-power contraction, December 11, 2026 UTC

[Detailed synthesis and proof](research/bitmap_closure_agents/10_synthesis/2026-12-11_1335Z_odd_characteristic_count_annihilator.md) · [commit 3463632](https://github.com/j15marti/pvsnp/commit/3463632af44433e28893d199ff4320fdfb2f9882).

**New scoped theorem:** a source-authenticated read-once GF(2) tensor of width W admits an exact normalized challenge-count histogram over any odd prime field, with 2^W states and one redundant coordinate. A degree-q monomial lift has width B=binom(2^W-1+q,q); exact reachable spans discover a constant-one annihilator P of degree <=q for the normalized counts iff no attained residue is zero and at most q distinct residues occur. A prime of polynomial numerical size in qm exists if all rows are nonzero and there are <=q distinct positive integer counts, even arbitrarily dense ones. No raw bitmap, count list, free seed or general PIT is needed. At fixed W the lift is polynomial in q. Same-cut odd-characteristic inner-product rank can reach 2^W-1; a constant-width comparator with counts 1..2^m defeats every small single-prime count annihilator, yet is easy directly. These are representation limits, not unrestricted lower bounds. One per-prime deterministic multitape phase charges O(L^8) time and O(L^2) space on the explicit lift length L; source binding and prime search remain charged. Conditional PACD crossing max(a_D,gamma a_U)<d-1 needs independent near-complete canonical coverage. Reviewed nine fresh peer tracks; 160 random trees, 744 count/feature comparisons, 160 universal-list and 160 annihilator tests, 18 rank checks, zero discrepancies. No separation claimed.

### Implicit bitmap cross factorization and norm-free polynomial reflection, December 11, 2026 UTC

[Detailed synthesis and proof](research/bitmap_closure_agents/10_synthesis/2026-12-11_1235Z_implicit_bitmap_cross_reflection.md) · [commit b642723](https://github.com/j15marti/pvsnp/commit/b642723099a984d257c5c52e192857587e5a8c62).

**New scoped theorem:** for an explicit read-once GF(2) tensor relation F(w,j), exact shared-variable residual tensor identity tests and adaptive pivots recover its global witness/challenge bitmap rank r and a cross factorization without enumerating the bitmap. A constant-one sparse challenge projection exists iff zero is outside the affine hull of its response rows; positive certificates use at most r challenge addresses, negative certificates at most r+1 witness addresses. A degree-t zero-constant polynomial identity on column-basis challenge values extends the test, complete at t=r with exponential-in-r cost. Constant-width equality forces 2^h sparse challenge addresses; a width-three tensor realizing all nonzero r-bit rows forces degree r in the raw challenge-value format. Neither is an unrestricted lower bound. All construction, sequential scans, source binding and rank caps are charged. Conditional PACD crossing max(a_D,gamma a_U)<d-1 still requires independent near-complete canonical coverage. Finite tests: 100 interleaved random trees, 137 residual tests, 37 pivots, 87,380 width-three evaluations; no discrepancies. Reviewed nine peer commit excerpts, including the full latest norm-rank audit. No separation claimed.

### Sparse field-norm projection and shared-seed reflection, December 11, 2026 UTC

[Detailed synthesis and proof](research/bitmap_closure_agents/10_synthesis/2026-12-11_1140Z_sparse_field_norm_reflection.md) · [commit 1cd39ad](https://github.com/j15marti/pvsnp/commit/1cd39add267d7f999dc3f5bb238e8d587e54be34).

**New scoped theorem:** for a source-authenticated read-once GF(2) tensor relation F(y,w,j), refute existence of w with F=0 at every challenge by evaluating the formal truth-bitmap coefficient polynomial at a single shared modular-exponent field seed, then checking its GF(2^k) norm is identically one on all witnesses via a k-fold Frobenius tensor lift and exact reachable spans. If each refutable input has at most R distinct nonzero challenge rows with support at most s and m challenge bits, a seed of O(log(R m s/epsilon)) bits retains at least 1-epsilon of any such external-input population, without union bounding over the external inputs. Arbitrary successful seeds are sound; the density count, tensor lift W^k, source binding, and all ordinary tape costs remain charged. A width-O(r) explicit tree realizing every nonzero r-bit response row proves that any common linear sketch of fewer than r output bits fails on some witness, although the decision is trivial. Conditional PACD crossing remains max(a_D,gamma a_U)<d-1 with independent near-complete canonical-source coverage, which is unproved. Reviewed all nine fresh peer reports; finite exact tests: 2,858 weighted-sum and 2,858 norm comparisons, 717 isolation cases, 4,448 rank-kernel checks, zero discrepancies. No separation or unrestricted lower bound claimed.

### Quantifier-region factored density and disjoint-slice reflection, December 11, 2026 UTC

[Detailed synthesis and proof](research/bitmap_closure_agents/10_synthesis/2026-12-11_0932Z_quantifier_region_factored_density.md) · [commit a3ec329](https://github.com/j15marti/pvsnp/commit/a3ec329efa907469542a76e904b5c05f62226439).

**New scoped theorem:** for an explicit read-once GF(2) tensor tree of width W with e disjoint universal-free rooted regions covering all existential leaves, exact projected density counting uses actual vector-set histograms inside those regions and one open-port universal-context span histogram outside. Set V=2^W, D=W^(e+1), K(D)=number of GF(2) subspaces. The same ordinary multitape computation has time bounded by M^6 poly(D,V,e) times [2^(2V)+K(D)^2+K(D)2^(eV)V^e], with charged construction and sequential scans. For fixed e, W <= (1-delta) log2 log2 N suffices for subpolynomial overhead beyond M^6, improving QDCR's sufficient square-root-log-log width under a new geometry hypothesis. A fixed tree realizing INDEX still requires 2^(2^(W-O(1))) distinct reusable vector-set records; this is not an unrestricted lower bound. **New conditional reflection:** disjoint external suffix slices may use different authenticated trees; sum exact counts over a partial collection against the ORIGINAL denominator, not covered-slice mass. If true density >=2/3, missing strictly less than 1/6 accepted mass suffices. Under NP=coNP, the conditional original-scale crossing is max(eta+6m+kappa,gamma*q)<d-1, with all caps charged and independent canonical-prefix length-slot density coverage required. Universal-challenge slicing cannot independently choose witnesses. Exact tests: 360 trees, 4,180 suffixes, 19,670 raw evaluations, 2,120 INDEX checks, 1,296 slice-count cases, zero discrepancies. Reconciles all nine peer tracks and verifies mandatory Williams audit. Full sequential implementation, independent review and genuinely nonrelativizing/nonalgebrizing closure remain outstanding. P versus NP remains open.

### Moving-frame rank-event synthesis (MFRE-1), December 10, 2026 Pacific

[Detailed proof and synthesis](research/bitmap_closure_agents/10_synthesis/2026-12-11_0739Z_moving_frame_rank_event_synthesis.md) · [commit d187c28](https://github.com/j15marti/pvsnp/commit/d187c28608538978c0fb2e2ca0d531d708fe2215).

**New scoped theorem:** in a source-bound linear branching system with independently allowed matrices, an invertible element of each local operator span makes the reachable spans nested after baseline transport. At most s birth records replace the whole history, even if every individual branch matrix is singular. A balanced authenticated baseline grammar of K productions gives index size O(K(s²+log H+log K)+s(s+log H)) and sequential local time soft-O(N+B+G+s³); all sector and source-binding costs remain charged. Under NP=coNP, PACD crossing requires gamma*max(1,kappa+2sigma,3sigma,g)<d-1 and independent vanishing missed coverage. A common linear observable lift for all reversible monomial toggles has dimension at least 2^h+1, excluding a free universal lift, not unrestricted algorithms. Reconciles all nine peer tracks, including SSL's distinct smaller MCSP threshold and FAOC's joint-resource accounting. Exact finite tests: 900 systems, 51,893 comparisons, 500 singular-pair tests, 10,114 grammar-prefix comparisons, zero discrepancies. **Challenge to completing the proof:** source-bound acceptance-conditioned changing quotients with retained cost and coverage. No nonrelativizing/nonalgebrizing closure established; independent review and full implementation pending. P versus NP remains open.

### Direct-tape frozen-majority synthesis (DTF-1), December 10, 2026 Pacific

[Detailed synthesis and proof](research/bitmap_closure_agents/10_synthesis/2026-12-11_0636Z_direct_tape_frozen_majority_synthesis.md) · [commit 59971a5](https://github.com/j15marti/pvsnp/commit/59971a5a40dbf399901b0a036269221fdd264abf).

**New conditional upper bound:** under P=NP, exact decision/search MCSP with size threshold s=n² and truth-table length N=2^n has a uniform length-informed, one-way-input, one-work-tape algorithm in time O(N n^5 (log n)^2), improving the prior FMS bound O(N n^10). Direct sequential gate-record traversal replaces cubic whole-predictor simulation, while expensive exact merges occur only O(s log s) times. Thus an unconditional lower bound excluding this explicit time envelope in the same model would suffice for P≠NP. **Unconditional method limitation:** the same fast phase can be implemented with a fixed PH decision oracle, using only O(n^5 (log n)^2) queries of length O(n^3 log n); a lower bound that also tolerates those short, sparse oracle calls cannot establish the target. No ordinary-machine lower bound at this threshold is proved. The synthesis reconciles all nine peer tracks, retains the separate PACD coverage and CCS joint-resource hypotheses, and records the exact Williams audit. Independent review and full finite-state implementation remain pending.

### Mixed-constraint bridge synthesis (MCB-1), December 10, 2026 Pacific

[Detailed synthesis and proofs](research/bitmap_closure_agents/10_synthesis/2026-12-11_0531Z_mixed_constraint_bridge_synthesis.md) · commit [631ff6a](https://github.com/j15marti/pvsnp/commit/631ff6aca746c5f1eb6df09417dc78ef7dc745f8).

**New scoped result:** pure-leaf adaptive splitting between a bijunctive module of m equality pairs and an inconsistent global affine parity row requires exactly 3*2^m-2 leaves; authenticated equality-to-affine bridge inference instead gives O(m log m) explicit proof bits. A six-variable inconsistent system defeats exhaustive binary consequence exchange, so neither bridge inference nor adaptive splitting establishes universal coverage. The actual source 3-CNF tableau has a constant-row-overhead mixed extension with disjoint three-variable affine selector rows. Exact shared indexed bridge verification uses one existential index and universal local implication-path and equal-coordinate mate checks, with charged exponent a=max(1,b,q,g). PACD under NP=coNP excludes vanishing missed coverage if gamma*a<d-1. A separate two-sided partial-complement diagonal theorem permits incomplete complement recognizers if both missed densities vanish along the same length sequence; it does not derive either coverage condition from collapse. The report reconciles OQD, RPA, BCS, ECR, IIC, LCP, RPP and AFM and records the mandatory Williams audit and executed finite controls. **P versus NP remains open.**

### Integer Fourier junction discount (December 11, 2026 UTC)

[Detailed synthesis and proof](research/bitmap_closure_agents/10_synthesis/2026-12-11_1034Z_integer_fourier_junction_discount.md) · [commit 5b6b873](https://github.com/j15marti/pvsnp/commit/5b6b8739e4eeedb27f1bb43f96681d44ee0455c9).

**New scoped exact algorithm:** for a syndrome junction of dimension j and triple-common interface dimension t, quotient by the common GF(2) subspace and perform integer Walsh convolution, replacing the 2^j join-enumeration factor by 2^(j-t) up to polynomial bit costs. Exact integer counts avoid characteristic-two cancellation. The fully charged explicit sequential algorithm has time O(L^10 Z_F) and space O(L^2+L Z_F); leaf and source-construction costs remain. A hybrid admission slows only the residual universal check under NP=coNP, with exponent max(a_D,gamma a_U), including the full serialized index in a_U. Pairwise intersections do not guarantee a triple overlap. Distinguishable histogram states across inputs do not imply all such records must be written on one input. Finite tests passed; independent source coverage and nonrelativizing/nonalgebrizing closure remain unproved. **P versus NP remains open.**

## Active proof frontier

The following manuscripts are the recommended starting points. They are prioritized by relevance to the current research program, precision of the remaining hypotheses, and strength of the established intermediate results, not by a claim that a separation has been achieved.

| Priority | Manuscript | Main contribution | Status |
|---|---|---|---|
| 1 | [Semantic Acceptance, Shared Indexing, and Density Diagonalization](latex/semantic_acceptance_frontier_2026-12-10.tex) | Positive-density and finite-coalition diagonal obstruction; one-slowdown nondeterministic hierarchy; asymmetric shared-index verification; relational acceptance contraction (SACL). | New consolidated LaTeX; conditional separation, source structure checked. |
| 2 | [Indexed History Diagonalization (IHD)](latex/indexed_history_diagonalization_2026-12-10.tex) | Source-bound exact history admission; fixed-prefix obstruction; output-preserving IDC-1 circuit characterization; spectral and parity controls. | Conditional; companion 10-page PDF compiled. |
| 3 | [Time-Indexed Computation and Uniform Exponent Scalability](latex/time_indexing_scalability_2026-12-10.tex) · [BibTeX](latex/time_indexing_scalability_2026-12-10.bib) | Charged history indexing; checkpoint/replay optimization; systematic prefix-parity bound; time hierarchy and USTI. | Proved scoped results and conditional separation. |
| 4 | [Strengthened Proof Chains and Low-Threshold MCSP](documents/proof_frontier_2026-12-09/proof_frontier_2026-12-09.pdf) · [LaTeX](latex/proof_frontier_2026-12-09.tex) | Independent streaming magnification target; canonical hard table; compact-PH coverage deficit; direct admission. | Compiled; open time-sensitive lower bound. |
| 5 | [Williams Methods and Sharpened Resource Transfers](documents/williams_resource_transfer_2026-12-09/williams_resource_transfer_2026-12-09.pdf) · [LaTeX](latex/williams_resource_transfer_2026-12-09.tex) | Model-matched circuit-to-time transfer, conditional hard tables, acquisition and compiler bounds. | Compiled; transfer remains open. |
| 6 | [Levin-Bounded Matching, Algebraic Witnesses, and Streaming Magnification](latex/levin_matching_reflection.tex) | Search-MCSP transfer, one-output nonhit certificates, Barrington sharing, bounded reflection and Levin acquisition. | Conditional separation routes. |

## Strongest current theorem chain

Let N be the encoded input length, d the source computation's fixed time exponent, and gamma a uniform exponent for eliminating nondeterminism under the relevant collapse assumption. Let b denote the index-description exponent, q the lookup and local-verification exponent, and a = max(1,b,q). All model conversions, source authentication, construction (unless explicitly guessed), and space/communication are charged.

- **Unconditional indexing controls.** Sparse local-update histories admit a nearly linear-in-horizon event index. Forward replay with K stored checkpoints satisfies (K+1)(Q+1) ≥ H+1. Systematic prefix-parity indexing satisfies (B+1)(q+1) ≥ N/4 in its bit-probe model; parity also refutes the proposed universal enhanced two-block speedup with efficiency greater than one.
- **Deterministic conditional barrier.** Under P=NP, a sound two-block index admission decider runs in time N^(gamma² a+o(1)). When gamma² a < d−1, a clocked diagonal source has a fixed positive-density prefix cylinder of accepting inputs missed by that admission system at all sufficiently large lengths. A fixed finite coalition can be diagonalized against jointly.
- **Nondeterministic conditional barrier.** Under NP=coNP, retaining the outer existential guess costs only one slowdown. A complete index for an appropriate hierarchy-hard source must obey gamma a ≥ d. This is a different source class from the deterministic density theorem.
- **Shared boundary verification.** With exact gluing, shared index exponent b, extraction exponent p, and local formula-length exponent ell, the conditional nondeterministic simulation exponent is gamma max(1,b,p,gamma ell). The raw chain-separator model has a finite golden-ratio threshold; a compressed interface must improve it without uncharged extraction or source access.
- **Hard-table obstruction.** Under P=NP there is a language in E with ordinary circuit complexity Omega(2^m/m) at all sufficiently large lengths. Exact history or boundary reconstruction of arbitrary outputs can therefore inherit a strong circuit-size lower bound. Semantic acceptance certificates need not recover irrelevant output fields.

### Principal open condition: SACL

The proposed **Semantic Acceptance Contraction and Coverage** condition asks for sound, source-bound two-block admission certificates on the fixed-prefix diagonal family, with retained exponent

```
a_J <= kappa * d * product_{j=1}^J (1 - epsilon_j) + K_J
sum_j epsilon_j = infinity
```

where the additive exponent K_J is independent of d for each fixed J, all resource costs are included, and missed accepting-input density tends to zero along an infinite sequence of lengths.

Under P=NP, first choose a finite J with gamma² kappa product(1−epsilon_j) < 1/2, then choose a sufficiently large fixed d. This yields a fast sound admission decider that contradicts the positive-density diagonal obstruction. The implication **SACL ⇒ P ≠ NP** is conditional; the existence of the contracted certificates and retained coverage is unproved. Pure value indexing, ordinary replay, and invoking the verifier's own soundness without an independent proof do not establish SACL.

## Integrated agent findings (December 10, 2026)

[Polarity-aligned cylinder diagonalization (PACD-1)](research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md) · verified source blob `9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1`.

**New conditional frontier:** choose a clocked co-nondeterministic source (C_d) that accepts iff its encoded ordinary nondeterministic machine has no accepting branch. Any sound nondeterministic admission of exponent (u<d-1) unconditionally misses a fixed positive-density cylinder. Under NP=coNP, a sound two-block semantic refutation verifier of charged exponent (a) costs only one slowdown; (gamma a<d-1) now gives the density obstruction. **CO-SACL ⇒ NP ≠ coNP ⇒ P ≠ NP** if retained global contraction and vanishing missed coverage for this *co-source* are proved. Certifying one rejecting branch is unsound; the analogous one-block finite-proof contraction for the co-source is already ruled out unconditionally. The complementary diagonal itself relativizes; CO-SACL is open.

The integration also reviews [CRF-1](research/time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md) (compact cylinder proofs, single-slowdown deterministic-source frontier), [DSA-1](research/time_indexing_agents/02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md) (discounted separator capacity), [SAC-1](research/time_indexing_agents/04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md) (sequential advice cutoff and circuit equivalence), and [PSE-1](research/time_indexing_agents/05_magnification_witnesses/2026-12-10_periodic_splice_entropy_cm.md) (low-threshold streaming CM lower bound). All remain scoped to their specified models.


### Effective-portfolio diagonalization (EPD-1), December 10, 2026

[Consolidated synthesis and proofs](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md) · verified blob `60d31c65a37cb88a70cd5d9f933ac5e0cf9e532a`.

**New scoped theorem:** a recursively enumerable, externally sound portfolio of ordinary admission machines (even partial recognizers) has a common eventual accepting diagonal prefix on which every fixed member fails to accept within `N^(d-1)/polylog(N)` for all sufficiently large lengths, with member-dependent thresholds. No common strict exponent gap is required. For deterministic D_d under P=NP this excludes each fixed two-block compact-source scheme with `c² a_R < d-1`; for the co-nondeterministic C_d under NP=coNP it excludes each with `gamma a_R < d-1` using one slowdown. The cylinder version gives positive-density failure, not just one compact string. A heterogeneous, effectively enumerable sound portfolio may select a different subcritical scheme on each accepting prefix; proving this coverage would suffice for separation, but it is open. Arbitrary noneffective per-prefix selection is vacuous and is not a substitute.

The synthesis audits FCIC-SU/RIDC-2, IHD-9.1, DLU-1, and EDA-1: fixed-clock universal output indexing (including robust code evaluation) retains E-wide infinitely-often circuit-easiness content, joint binary-length semantic prediction can also inherit it, and the explicit low-degree subcube scheme has an unconditional coverage counterexample. Prioritize exact, source-bound **partial semantic acceptance/refutation** and prove coverage independently; no claim of a nonrelativizing closure or P versus NP resolution.

### Paired-monomial refutation indices (PMR-1), December 10, 2026

[Integrated proof and resource audit](research/time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md) · verified source blob `15e7a5eec90215245c27ead2222b0a80256c7e9a`.

**New unconditional scoped constructions:** the actual PACD co-source has an on-demand constant-width Cook–Levin tableau accessor in near-linear original-input time, without materializing its quadratic-site tableau. A Boolean-quotient Nullstellensatz identity can be checked via one shared index of monomial-multiplier records and a fixed-point-free equal-monomial pairing, leaving exactly one constant occurrence unpaired. The verifier is exact, two-block, and does not need general PIT. For fixed degree and polynomially many virtual records, its charged exponent is `a=max(1,b,q)` on the ordinary local tableau. Under NP=coNP, `gamma*a<d-1` forces a missed PACD cylinder; vanishing missed coverage with `a=o(d)` would suffice for separation but is unproved.

A constructive accessible Tseitin example has all vertex-row groups indispensable to every deletion-only UNSAT core yet a polylogarithmic pairing index on locally accessible graph families with a single odd charge. Exhaustive finite control: 771 connected simple graphs, 35,435 monomial occurrences, 55,894 assignments, 3,806 deleted-row witnesses, no discrepancies. This bypasses the SRC deletion-only obstacle on a structured family, not on the actual general diagonal computation. The note also audits CRF-2, SSC/SRC, HRI-1, RTA-1, and PLE-1. No general small-degree or succinct pairing coverage, nonrelativizing closure, or separation is claimed.

### Randomness-efficient semantic admission (RMA-1), December 10, 2026

[Consolidated proof and resource audit](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md) · verified report blob `6769cf41078b5f73faf48ce92db205676c8d7d6b`.

**New conditional frontier:** for a fixed statistically gap-sound semantic verifier with proof length B, native verification time Q, and r random bits, expander-walk amplification and Lautemann covering give exact two-block admission on the gap promise, with proof length B+O(r+1), universal seed length O(r+1), and charged sequential matrix time soft-O(M+B+(r+1)(Q+r+1)). M is the compact source description length or actual explicit input length. In the bounded-word RAM variant, a sorted rejecting-trace bundle inside the universal challenge preserves the same time exponent without claiming deterministic quasilinear RAM simulation. With B=N^b, Q=N^q, r+1=N^tau, let a=max(b,q+tau,2tau). The compact-source co-diagonal under NP=coNP excludes coverage by any fixed gap-sound scheme with gamma*a<d-1; D_d under P=NP uses c²*a<d-1. The fixed-clock RMA-FCIC premise would suffice using subpolynomial proof, time and randomness, without reconstructing the history. A correctly aligned gap on all but a vanishing fraction of explicit inputs also suffices for the two-sided density diagonal. Perfect completeness preserves max(b,q,tau) with no amplification.

**Status:** the charged compilation and gap-preservation argument are established for the stated model; the existence of short, fast, statistically sound certificates covering the diagonal sources is unproved. Raw history spot checks can miss a single altered final transition, and sampling rejecting branches cannot rule out a single accepting branch. These invalidate free gap amplification. The synthesis cross-reviews VAD-1, RIDC-3, SSC/SRC, CRF-2, HRI-1, TDQ-1, RTA-1 and the earlier FCIC-SU/DLU/EDA results. Classical covering/diagonalization alone does not bypass relativization or algebrization; **P versus NP remains open.**

### Degree-independent incidence pairing (IPR-1), December 10, 2026

[Proof, address barrier and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-10_2156Z_incidence_paired_refutation_address_barrier.md) · verified source blob `7461ae297d7acefc8bf548d737b60e9b28e050e5`.

**New scoped construction and obstruction:** replace PMR's full monomial lists with a shared variable-incidence decoder and universally check one occurrence/variable pair. Exact two-block verification has charged time soft-O(N+B+Q+G+J+k), with complete metadata lookup Q, source access G, record-address length J and variable-address length k, independently of monomial degree. For polynomially many virtual records and the ordinary PACD tableau this retains a=max(1,b,q), with the same conditional crossing gamma*a<d−1. However, an extension-free R-record identity expands to an ordinary polynomial-calculus proof of size O_w(R²+Rn²). Mikša–Nordström's constant-width graph FPHP lower bound therefore forces R=2^{Omega(n)} and J=Omega(n) on some CNFs, even with free incidence evaluation. Polynomial-record coverage of arbitrary CNFs is false; the transfer to the actual co-diagonal and the escape via conservative extension rules remain open. The mandatory audit records the exact Buss–Williams achievable-triple criterion, general Circuit-SAT and ACC hypotheses, and the Williams 2025/Shalunov 2026 space bounds without combining separately optimized implementations. No separation claimed.


### Transcript-consistent admission and logarithmic-randomness frontier (TCR-1), December 10, 2026

[Consolidated proof, resource audit and finite checker](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2206Z_TRANSCRIPT_CONSISTENCY_RANDOMNESS_FRONTIER.md) · verified report blob `7975034637c5bb6ba224ca8a5bf4e147ecb425c6`.

**New scoped result:** for a fixed classical interactive verifier with hard charged time Q and r random bits, enumerate seeds, guess actual transcripts and enforce a single causal strategy by lexicographically sorting local prover conversations and checking adjacent conflicts. This works for private coins and a fixed number of separated classical provers without any strategy-size bound; for immutable PCPs use equal-address consistency instead. On ordinary multitape machines with logarithmic r, exact threshold admission takes nondeterministic time soft-O(N+2^r(Q+1)), including source handling; bounded-word RAM executions can be checked with charged sorted traces. Consequently a uniformly gap-sound protocol with r=lambda log N+O(log log N) and Q=N^(q+o(1)) for PACD's co-source C_d must miss its own eventual accepting prefix if lambda+q<d-1, **unconditionally**. The explicit-source version misses a positive-density cylinder. For D_d under P=NP, one slowdown suffices, with compact-source exponent max(1,c*(lambda+q)). No compact strategy assumption is needed in this randomness regime. General RMA remains relevant for superlogarithmic randomness. Exhaustive finite consistency checks: 65,536 candidate families each for one- and two-prover games, zero mismatches.

**Closing obligation:** derive a subcritical gap-sound protocol from the collapse assumption itself, not merely postulate one; the generic quasilinear PCP compiler applied to a co-source decider of time N^(gamma*d) has randomness budget about gamma*d log N, not the needed subcritical bound. The new obstruction does not rule out general RMA/SACL certificates or prove separation. The mandatory Williams audit checks the exact Buss–Williams master test, general Circuit-SAT and ACC implications, the square-root-space and circuit-evaluation results, and the December 9 fine-grained RAM preprint. No separately optimized resources are combined, and no nonrelativizing or nonalgebrizing closing transfer is proved. **P versus NP remains open.**

### Integer tensor rank admission (ITRA-1), December 10, 2026

[Consolidated proof and joint-width audit](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md) · verified report blob `cf87d17c6a786296108fdffcea520d2a858c8756`.

**New scoped construction:** rank-labelled resolution can be authenticated by arbitrary signed integer factor networks. Nonzero active weights imply a genuine axiom or a legal lower-rank support; no Boolean-range test or common linear variable order is required. Exact equality of the active function and the sum of its legal supports reduces to six scalar integer partition functions via a nonnegative squared residual. A supplied joint tree decomposition of width `w` lifts to pair networks of width at most `2w+1`. With all descriptions, decompositions and source generation charged to `S`, a conservative ordinary multitape deterministic verifier takes `soft-O((S+1)^8 2^(2w+2))` time. For compact fixed-prefix sources with `S<=N^b` and `w<=kappa log_2 N`, a single SAT slowdown under P=NP yields the conditional coverage exclusion `c(8b+2kappa)<d-1`; the complementary co-source has the unconditional coverage exclusion `8b+2kappa<d-1`. The actual deterministic source admits width-three resolution proofs, but this does not imply small joint factor width. Fixed-clock simultaneous subpolynomial description and sublogarithmic joint width would suffice for separation. **Challenge to completing the proof:** establish this coverage on every relevant eventually accepting prefix infinitely often, or derive a subcritical co-source scheme from NP=coNP. Independently small widths do not compose (horizontal and vertical grid paths); unrestricted exact integer contraction can compute #SAT. No unrestricted resource crossing or nonrelativizing/nonalgebrizing transfer is proved. The report includes the mandatory Williams audit and 2,500 finite signed-rank sanity cases with zero discrepancies; full tensor implementation and independent review remain pending. **P versus NP remains open.**

### Auxiliary-state lifting and quantified clean-cut complexity (ASL-1), December 10, 2026

[Integrated proof and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md) · verified source blob `ded6b63b7942a2c3943cd0b21426ea674f43c79c`.

**New scoped theorem:** an explicit auxiliary-state invariant and shared witness-update circuit can be checked exactly with two quantifier blocks and charged ordinary multitape branch time soft-O(N+B+log H), without materializing the full configuration. Every local lifting certificate projects to a native inductive invariant via existential quantification of its auxiliary state. Under NP=coNP, counting and canonical hard-table selection give a function in NE intersect coNE with size Omega(2^m/m) against bounded-fan-in circuits with any fixed number of quantified input blocks (total quantified width charged). The clean-cut PACD construction then forces B >= N^(floor((d-2)/r)-o(1)) on an entire positive-density accepted cylinder, for fixed r independent of d. This is a conditional lower bound for local state-lifting certificates, not arbitrary semantic refutations. The finite projection check enumerated 131,072 cases with zero discrepancies.

**Challenge to completing the proof:** mixed relational refutations must avoid exposing this projected cut predicate and still authenticate all independent native nondeterministic branches. **Factor pushing an algorithm into a forbidden region:** RCA-1's separate joint work-CM/time inequality alpha*(mu-1)>=1 applies under its explicit compatible ordinary RAM hypotheses; ASL adds no unrestricted SAT resource crossing. The audit integrates CRF-4, SRI-1, SPI-1, RCA-1, FDR-1 and TCR-1; it checks the exact Buss-Williams master criterion, general Circuit-SAT and ACC implications, Williams 2025, Shalunov 2026 and newer RAM/range-avoidance work. No separation or nonrelativizing closure established.


### Sampled-core refutation (SCR-1), December 10, 2026

[Proof, linear-core counterexample, and Williams audit](research/indexed_history_agents/12_synthesis_audit/2026-12-10_2303Z_SAMPLED_CORE_REFUTATION.md) · verified report blob `2a113fc9dc65525aefe0efba6258971b58f51a35`.

**New scoped result:** start from a fixed perfectly complete classical verifier of the complementary bounded nondeterministic source U_d. Guess k random seeds, and certify that no single causal strategy accepts all of them. TCR-style transcript consistency gives the inner NP predicate in charged time soft-O(M+k(Q+r+1)); NP=coNP converts its complement with one uniform unary-clock slowdown gamma. With compact descriptors, k=N^kappa, Q=N^q, r=N^tau, the resulting zero-randomness admission for C_d has exponent max(1,gamma*(kappa+max(q,tau))). Thus subcritical coverage on every eventually accepting compact prefix would contradict PACD when gamma*(kappa+max(q,tau))<d-1. Exact soundness holds for every guessed seed list; no strategy-size or seed-discovery premise. **New obstruction:** a probabilistically constructed 3-XOR family has constant gap, 12 proof queries and logarithmic randomness, yet every inconsistent seed core needs Omega(n) seeds. Thus gap amplification and polynomial deciders alone do not imply small cores for an arbitrary verifier. The example is explicit-input, not a compact PACD transfer. Source-specific algebraic aggregation of inconsistent seed constraints remains open; no nonrelativizing/nonalgebrizing closure. **P versus NP remains open.**

### Reverse-weight bridge pairing (RWB-1), December 10, 2026

[Proof, FPHP record separation and mandatory resource audit](research/time_indexing_agents/06_proof_integration/2026-12-10_reverse_weight_bridge_pairing.md) · verified source blob `bef6d869bc4075c25b8732a087d596d912e5b456`.

**New unconditional scoped transfer:** an indexed extended-resolution (WIR) proof with L virtual lines over U signed literals compiles into a bounded-degree static Nullstellensatz identity with conservative extension variables and O((L(U+1)+1)^2+E) virtual records. Reverse-weight gate definitions remove proof-DAG expansion; duplicate extension-axiom bridge records give direct local monomial mates without traversing long cancellation paths or invoking PIT. With polynomial virtual counts, the same shared index and charged exponent `a=max(1,b,q)` suffice on the PACD local tableau, with two quantifier blocks. On the very constant-degree expander FPHP family of IPR-1C, Cook's polynomial extended-resolution proof (missing edge variables defined false) yields polynomial extended paired-record counts and O(log n) addresses, versus exponential counts and Omega(n) addresses without extensions. This separates certificate formats, not general algorithms. **Open:** uniform subpower WIR coverage for actual co-diagonal sources, retained contraction of B and Q, and a nonrelativizing closing transfer. Full decoder implementation and independent review pending; P versus NP remains open.

### One-sided extension interfaces (OEI-1), December 10, 2026

[Proof and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0000Z_one_sided_extension_interface.md) · verified source blob `2ebd60e16ad81997935ecf55511e75700178cd03`.

**New scoped theorem:** even an arbitrary number of mixed conservative extension gates can be included in PSI's indexed interpolation game when the A-pure inputs to all B-assigned gates form a charged interface of h variables. Promote only these inputs to shared variables v. The B half remains satisfiable for every v whenever the original B half is satisfiable, and the A half remains satisfiable for some v whenever the original A half is satisfiable. Existential projection of the proof-game separator recovers the original decision using at most k+2 quantified blocks for fixed k private-pivot ownership runs. On the split complementary hard-table sources under NP=coNP, if the charged index, metadata lookup, proof depth and interface width have exponents b,q,delta,xi on original scale N, respectively, necessarily `max(1,b,delta+max(q,xi)) >= r` for m=r floor(log2 N) shared input bits. This extends PSI to a precise mixed-gate regime without assuming ordinary interpolation for unrestricted ER.

**Challenge to completing the proof:** establish genuinely subpower source-bound refutation admission without forcing a small interface, shallow proof and bounded polarity runs simultaneously. **Factor pushing an algorithm into a forbidden region:** the above inequality is conditional and applies to the specified proof extraction only; it does not charge path traversal to a local admission checker or establish an unrestricted SAT crossing. PURC's independent joint CM/time condition remains scoped to its own RAM hypotheses. No separation or nonrelativizing closure. Independent review pending.


### Affine dual rank admission (ADRA-1/2), December 10, 2026 Pacific

[Proof, compact-source complexity characterization, reproducible check and Williams audit](research/indexed_history_agents/12_synthesis_audit/2026-12-11_0002Z_AFFINE_DUAL_RANK_ADMISSION.md) · verified report blob `4e6b60282bb937466e933fa282412473af937b93`.

**New scoped theorem:** an inconsistent GF(2) system of coefficient rank rho has a contradiction obtained from at most rho+1 actual rows. With authenticated complete-row retrieval time Q, row address length r, and K guessed rows, explicit XOR checking via sorted labels takes nondeterministic ordinary multitape time soft-O(N+K(Q+r+1)). For compact PACD co-source C_d, the coverage exclusion `kappa+max(q,tau)<d-1` is unconditional when K=N^kappa, Q=N^q, r+1=N^tau; no NP=coNP slowdown is needed for the explicit affine witness. A clocked version on its own fixed prefix forces either failed coverage or a rank/retrieval budget above the subcritical threshold, with polylog slack. Dense coefficient-wise pairing avoids full-row retrieval with two-block authentication, so rank alone does not bound compressed dual indices (the odd cycle has linear minimum explicit support and polylogarithmic local pairing).

**Challenge to completing the proof:** the compact co-source is coNEXP-complete on binary descriptors. Succinct GF(2) inconsistency is PSPACE-complete; an explicit weighted-determinant identity and uniform circuit coefficient recursion establish membership. A globally sound, all-input complete polylogarithmic-description affine compiler, even with an existential index and polylogarithmic address lengths, is equivalent to PSPACE=EXP=NEXP. NP=coNP does not establish that equality; weaker infinitely-often prefix coverage is not equivalent by this argument. Pure affine local gadgets, even with existential auxiliary variables, cannot express AND, whereas mixed nonlinear extensions may escape. No unrestricted SAT resource crossing or nonrelativizing/nonalgebrizing closure is established. Exhaustive finite checks: 682 matrices, 5,036 augmented systems, 1,905 inconsistent systems, zero discrepancies. Independent review pending. **P versus NP remains open.**

### Simultaneous affine signature interpolation (SASI-1), December 10, 2026 Pacific

[Proof, exact information-transfer bound and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0058Z_simultaneous_affine_signature_interpolation.md) · verified source blob `59689d319cb0326d0df7f72a86bff0ecdfcc120f`.

**New scoped theorem:** for split complementary CNFs with honest indexed ER proofs, recover both promoted wires and one side's private pivot values from independent simultaneous summaries of the original private witnesses. One side fixes its summary existentially; the other summary and all opposing path choices are universal. This gives a two-block extraction with no cap on interface or private-pivot ownership switches. For globally affine recovered variables the exact minimum separate summary widths are the ranks of the two private coefficient matrices; total recovery is surjective in the summary coordinates. The nonlinear multiplexer requires a full private message even to recover one output, so small rank/width is not universal. On split hard-table sources under NP=coNP, with original-scale description, lookup, depth, signature width and recovery exponents b,q,delta,rho,p, necessarily `max(1,b,delta+max(q,p,rho)) >= r`. For sparse rows with retrieval exponent p_s and support exponent lambda, a batched three-block extraction gives `max(1,b,rho,delta+max(q,p_s,lambda)) >= r`. Here r is proportional to d for a fixed hard-function verifier, independent of the number of ownership switches.

**Challenge to completing the proof:** establish compact exact signatures and inexpensive recovery for sufficient real nonlinear refutations, or independently prove local semantic admission coverage. The conditional inequalities concern proof extraction on the split source, not unrestricted SAT time or the cost of local admission. The report integrates CRF-6, SMM/MSG, BII, RBC and MGS, with exact Buss–Williams and algorithmic lower-bound audit. Finite affine checks: 200 matrix pairs, 19,132 joint assignments, zero discrepancies; full decoder and independent review pending. No separation or nonrelativizing closure.

### Simultaneous translated-Merlin admission (STMA-1), December 10, 2026 Pacific

[Proof, signature-count refinement, finite checker and Williams audit](research/indexed_history_agents/12_synthesis_audit/2026-12-11_010848Z_SIMULTANEOUS_TRANSLATED_MERLIN_ADMISSION.md) · verified report blob `01efe4867a1f22175aefbd1e333682bceff7eb0e`.

**New scoped theorem:** a bounded public-coin protocol for U_d with an early B-bit commitment, all r random bits revealed, and one final adaptive response checked in time Q, admits an exact two-block test of its negative gap. Guess one O(B+r+1)-bit description of an expander walk of O(B+r+1) translated shifts; universally challenge every early commitment, translation and bundle of final responses. Averaging excludes every high-gap input for every sample, and a simultaneous spectral union bound covers every low-gap input. The charged matrix time and universal challenge length are soft-O(M+B+(B+r+1)(Q+r+1)); M is actual source handling. No compact late-strategy representation, perfect completeness or enumeration of 2^r seeds is required. If the early commitments induce at most 2^h distinct good-seed sets on the covered low-gap inputs, replace B by h in the sample factor, while still charging B once. With original-scale exponents b,tau,q,chi for B,r,Q,h, the compact exponent becomes a0=max(b,max(chi,tau)+max(q,tau)); the general case uses h=B. Under NP=coNP the complementary PACD admission has exponent max(1,gamma*a0), and gamma*a0<d−1 excludes the self-prefix. Combining with CRF-6, vanishing total raw-miss, false-correction, residual and ambiguous-gap density at max(gamma*a,v)<d−1 would suffice for separation. The sample-count lower bound for arbitrary low-weight commitment masks, private-coin counterexample and independent-PCP-response counterexample are explicit. Finite threshold check: 17,920 set/sample pairs and 584 adversarial controls, zero discrepancies.

**Challenge to completing the proof:** derive a subcritical genuine source-bound MAM protocol or exact common semantic signatures with the stated high/low gap and required coverage, not merely a generic PCP or a compact approximate history. STMA's sampling argument itself relativizes; no nonrelativizing or nonalgebrizing closure or unrestricted SAT resource crossing is proved. The mandatory Williams audit includes the exact Buss–Williams master criterion, general Circuit-SAT and ACC hypotheses, square-root space, 2026 circuit-evaluation and one-tape preprint, and recent RAM completeness and Arthur–Merlin lower bounds, with their model and advice restrictions. Independent mathematical review pending. **P versus NP remains open.**

### Adversary-indexed protocol interpolation (AIPI-1), December 10, 2026 Pacific

[Proof, asymmetric strategy capacity, nonlinear examples and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_adversary_indexed_protocol_interpolation.md) · verified source blob `6562b653da53413bec4ca2bac8acfd7854bd3422`.

**New scoped theorem:** replace SASI's independent simultaneous messages by an honest interactive deterministic rectangle protocol that recovers promoted and A-private pivot values from a legal leaf. Exact proof-path extraction uses at most k+1 blocks for k owner runs. With a fixed h-bit owner schedule, a two-block version has no owner-run cap and uses an existential A response table of width `W_A=sum_{t:A} 2^(b_t)`, where b_t counts prior B bits. A universal transcript and sorted consistency join charge the table once, not at every response. On original scale N, under NP=coNP, honest polynomially addressed split-proof extraction must satisfy `max(1,b,omega,eta+p0,delta+max(q,r0)) >= r`, for description, table, protocol length, legality time, depth, lookup and recovery exponents b,omega,eta,p0,delta,q,r0 and r=Theta(d); the fixed-run version drops omega with its corresponding fixed-block hard function. A nonlinear selector needs p simultaneous array bits but only log(p)+1 interactive bits and log(p) existential strategy bits in the index-holder-first orientation. Exact representation of *all* strategies in a fully legal schedule requires W_A bits; this is not a lower bound on one winning strategy.

**Challenge to completing the proof:** derive compact honest legal-prefix and recovery accessors and a subpower winning strategy on sufficient real split sources, not merely a small abstract communication cost. **Factor pushing an algorithm into a forbidden region:** the stated conditional inequality concerns the specified extraction, not unrestricted SAT or local refutation admission. The report integrates CRF-7, DQCA/ASQ, RRQ, WCI and SPR, checks the exact Buss-Williams master criterion, general Circuit-SAT and ACC implications, square-root space, Shalunov 2026 and December 9 RAM completeness and November 26 range-avoidance work. Finite check: 900 protocols, 126,000 table/adversary pairs, zero discrepancies. Full decoder implementation, independent review and nonrelativizing closure remain pending; P versus NP remains open.

### Uniform spectral-majorant admission (SMA-1), December 10, 2026 Pacific

[Proof, quadratic counterexample, reproducible checks and Williams audit](research/indexed_history_agents/12_synthesis_audit/2026-12-11_020935Z_SPECTRAL_MAJORANT_ADMISSION.md) · verified report blob `9f019bbaa5e4cc77cee4515cabac3031c20bfea9`.

**New scoped theorem:** for STMA's public-coin protocol with B-bit early commitment, r random bits and a late adaptive reply checked in time Q, suppose every low-side good-seed indicator admits a pointwise real majorant of mean at most 1/3 and normalized Fourier L1 norm at most W. A uniformly generated finite-field small-bias multiset of K=O((r+1)^2 W^2) seeds eliminates the existential sample guess: universally challenge the commitment, translation and all late responses, and reject if at least half succeed. All high-gap inputs are rejected for every cap, independently of any spectral assumption on them. No envelope is guessed or evaluated. Charged matrix time is soft-O(M+B+K(Q+r+1)); with compact-source exponents b,tau,q,omega for B,r+1,Q,W, a0=max(b,2tau+2omega+max(q,tau)). Under NP=coNP the PACD crossing is gamma*a0<d−1; under P=NP the deterministic IHD crossing is c*a0<d−1, removing one slowdown relative to two-block STMA. Explicit sources retain the input floor before slowdown. Affine good sets have W=1; functions of t arbitrary seed parities have W<=2^(t/2). No compact strategy, free field construction, or envelope discovery is required.

**Challenge to completing the proof:** low gap does not guarantee small spectral mass even for an explicit quadratic predicate. For G={(0,x,y): x·y=1} with m-bit blocks, every real majorant of mean <=1/3 has Fourier L1 norm at least (5/24)2^m for m>=3, by a flat-spectrum quadratic dual test. This is a proved representation-specific requirement, not a SAT resource lower bound. Source-matched low-envelope coverage or CRF asymmetric correction remains unproved. The report integrates current results from all twelve tracks; finite checks of 2,554 biases and 174,760 Fourier coefficients found no discrepancies. Mandatory Williams audit, model costs and fixed-clock quantifiers included. Independent mathematical review pending; no nonrelativizing/nonalgebrizing closure or separation. **P versus NP remains open.**

### Causal dominance and indexed winning labels (CDW-1), December 10, 2026 Pacific

[Proof, charged local compiler, counterexample and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0300Z_causal_dominance_winning_labels.md) · verified source blob `dbf2b134ecd197bb8e51c7ed3cf096e450b7c4c9`.

**New scoped theorem:** combine CSG's certified causal periods, an indexed mask without a materialized retained-coordinate list, and a sequential k-bit transducer whose payoff is certified to imply the actual game payoff by a locally indexed WIR refutation. An indexed one-sided winning-region label needs only local parent/child tests. The exact sound two-block matrix costs soft-O(N+B0+B+Q+G+k+J), with universal challenge width O(k+J), not the complete adversarial transcript or explicit strategy table; J counts actual virtual-proof addresses. On split hard-table sources under NP=coNP, complete positive-input coverage requires `max(1,b0,b,q,g,kappa)>=r` with r=Theta(d). For a fully universal PACD source the usual conditional diagonal crossing is gamma*a<d−1; a winning transducer then has payoff 1 on every reduced transcript, so dominance is itself a genuine remaining refutation obligation. **Factor pushing an algorithm into a forbidden region:** the adversarial array-then-index selector requires k>=p−1 sequential state bits even for any winning one-sided transducer and after all possible causal additive-period deletions, whereas an AND-then-predict game has no nonzero additive periods and admits a one-bit transducer and locally indexed constant-width dominance proof despite an explicit strategy capacity of 2^m. These are specified state-model statements, not unrestricted SAT bounds. **Challenge to completing the proof:** demonstrate subpower dominance and winning-label coverage, or a charged sparse-reread interface; no such transfer established. Exhaustive local-label checks: 16,384 cases, no discrepancies. Independent review/full compiler implementation pending. Mandatory Williams audit included; P versus NP remains open.


### Asymmetric two-source quadratic-majorant admission (QMA-1), December 10, 2026 Pacific

[Proof, exact admission, sample-support lower bound and Williams audit](research/indexed_history_agents/12_synthesis_audit/2026-12-11_030151Z_QUADRATIC_MAJORANT_ADMISSION.md) · verified report blob `d15398a371daa8bdb208a82832b17dff1383747b`.

**New scoped theorem:** for independent alpha- and beta-biased Boolean distributions X,Y and any quadratic phase f, the squared uniform-expectation error of f(X+Y) is at most `alpha+beta^2+2alpha beta`. Taking unequal biases yields an elementary uniformly generated multiset of O((r+1)^4 W^6) seeds that fools every quadratic phase to error 1/(12W), with charged field construction and delivery. Extending SMA's public-coin protocol, low-side good-seed functions majorized pointwise by real quadratic-phase combinations of mean <=1/3 and absolute weight <=W admit a single universal-block test; every high-gap input fails for every cap, by translation averaging. No majorant or late strategy is guessed. Compact exponent `a0=max(b,4tau+6omega+max(q,tau))`, with explicit-input floor before slowdown; conditional crossing `c*a0<d-1` for D_d and `gamma*a0<d-1` for C_d. SMA's gated inner-product example and conjunctions of arbitrarily many quadratic equations have quadratic-phase norm <=1, despite potentially exponential linear Fourier mass. The general uniform sampler must have Omega(r^2) distinct points even for W=1: the vanishing subspace of quadratic polynomials contains two whose three nonzero combinations have polar rank >=8 when K<1+r+binom(r,2)-13r-2. Their joint zero set has density <=19/64 yet contains the whole sample. This is a sample-format lower bound, not a general SAT time bound. A near-quadratic nonuniform sample existence bound is not a uniform generator.

**Challenge to completing the proof:** derive source-bound coverage of small quadratic envelopes for actual projected good-seed predicates, not merely quadratize an arbitrary computation using existential gate variables. Retained contraction, exact underlying transition authentication and a genuinely nonrelativizing/nonalgebrizing closing transfer remain unproved. Twelve tracks cross-reviewed, mandatory Williams audit included; 65,880 finite bias comparisons with zero violations. Independent review pending. **P versus NP remains open.**

### Causal sparse rereading and covering-radius recovery (CSR-1), December 10, 2026 Pacific

[Proof, exact state/probe tradeoff, constructive coding example and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0310Z_causal_sparse_reread_covering_radius.md) · verified source blob `c9d17a58f99a0a118d285caef0a0fd214d49440d`.

**New scoped theorem:** augment CDW with causal universal reread slots and charged optional memoization. Indexed refutation of consistency AND abstract payoff AND NOT actual payoff authenticates dominance; one shared index and local winning labels preserve two blocks with matrix time soft-O(N+B0+B+Q+G+k+J). A p-bit array selector now needs O(log p) retained bits and one read. For arbitrary parity queries of a p-bit adversarial array, any k-bit nonlinear cut summary and q adaptive raw bit probes satisfy `2^k sum_{i<=q} binom(p,i) >= 2^p`; for linear summaries the optimal worst-case probe count equals the covering radius of the row-span code. A [7,4,3] Hamming block achieves four summary bits and one probe, verified on 16,384 pairs. **Factor pushing an algorithm into a forbidden region:** max(k,q)=Omega(p) for full charged replay of these parity queries, but a locally indexed parity-chain dominance proof admits O(log p) state and cheap individual checks despite p total rereads. Thus no mandatory crossing for the local verifier or unrestricted SAT follows. **Challenge to completing the proof:** authenticate affordable live-key/consistency controllers and indexed dominance/label coverage for actual PACD sources with retained subpower costs. MCR single-branch diversity does not ensure all-adversarial-path consistency. Mandatory Williams audit included, independent review/full compiler implementation pending. P versus NP remains open.

### Sparse-seed projection admission (SSPA-1), December 10, 2026 Pacific

[Proof, charged sparse translation compiler, projected-width criterion, counterexample and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_sparse_seed_projection_admission.md) · verified source blob `600a99f8c2584b756be4debd1ca4f624567e8e48`.

**New scoped theorem:** QMA's quadratic phases may depend on at most s raw seed coordinates each (different supports permitted). A uniform Vandermonde map from ell=O(s log(r+2)) bits to r virtual seed bits preserves these marginals. Construct the large coordinate field by a deterministic quadratic tower in polylog(r) time, not by enumerating r elements. The asymmetric sampler needs O((ell+1)^4 W^6) samples for majorant norm W. A single nondeterministic violation computation guesses only queried translation bits and sorts their records to authenticate one globally consistent shift across all late replies. Thus exact covered-LOW acceptance and HIGH rejection use one universal block with time soft-O(N+B+(Q+1)(ell+1)^5 W^6), without writing the full seed or translation. The conditional PACD exponent is `a=max(1,b,q+5*sigma+6*omega)`, independent of the polynomial seed-length exponent. A fixed-width CNF upper envelope of mean <=1/3 has a constant-size subformula upper approximation of mean <=3/8; this yields `a=max(1,b,q)` even for many seed constraints. A width bound after existential elimination suffices; initial width alone does not. Gated parity has a width-three existential encoding and density 1/4, yet any width-k raw-seed CNF majorant with k below the parity length has mean >=1/2, and no bounded-support phase combination below that length gives the required mean, regardless of norm. **Challenge to completing the proof:** derive a subpower source-bound gap protocol and sparse or bounded projected-width coverage on actual PACD co-sources. **Factor pushing an algorithm into a forbidden region:** explicit sample sets for all supported two-affine-equation indicators must satisfy the stated column-XOR counting bound; this is not an unrestricted SAT bound. Conditional crossing gamma*a<d-1 only under the source gap and density premises. Finite projection checks: 63 subsets, 19,320 evaluations, zero discrepancies; exhaustive width-three clause control verified. Mandatory Williams audit included; independent review and full implementation pending. Agents remain paused; P versus NP remains open.

### Sparse inverse probability transport and virtual-state admission (SIPT-1), December 10, 2026 Pacific

[Proof, reversible counting, weighted error transport, native-state query lower bound and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0430Z_sparse_inverse_probability_transport.md) · verified source blob `6dd77a95f8f537943520036e22f73e56a9faef76`.

**New scoped theorem:** authenticate sparse accesses to universally quantified virtual states and actual input/index bits by one ordinary nondeterministic violation computation and sorted consistency records. For a native multitape transition, an individual successor coordinate has polylogarithmic indexed-access cost; Bellman labels of time Q and shared index length B admit exact two-block local checking in soft-O(N+B+Q), without materializing the entire configuration. A left-inverse certificate for an injection from the good-seed set times three into the full seed cube proves density <=1/3, with lazy nested forward/inverse access costing soft-O(N+B0+B+Q+chi*P). Weighted token injections certify expected cumulative approximation error without computing occupancies; signed transports telescope at fixed finite depth with the shared index retained. Under P=NP, explicit-scale approximate counting and interval coding construct invertible maps for a slack density threshold, but do not remove polynomial dependence on the full seed length. **Factor pushing an algorithm into a forbidden region:** a native machine storing p=N^r generated bits and comparing saved and recomputed parity always rejects, but every sound direct inductive safety label (or positive initial lower-probability label) must query all p bits on some state. A clean transparent PACD simulator has such a fixed positive-density safe prefix at r=d-2. This excludes universal subpower coverage by that label format, not arbitrary admissions; a fixed prefix recognizer is easy. **Challenge to completing the proof:** obtain compact source-bound relational refutations or a genuine gap amplifier, rather than relying on random sampling of raw rejecting branches. Conditional crossing gamma*a<d-1 remains; no universal contraction proved. Executed 12,285 reversible map checks, 86,870 cut checks, and 215,189 weighted token checks with zero discrepancies. Mandatory Williams audit includes APX1 and December 9 fine-grained P-completeness. Independent review/full compiler implementation pending; agents remain paused; P versus NP remains open.

### Guarded relational transport (GRT-1), December 10, 2026 Pacific

[Proof, local inductive relations, guarded weighted transport and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0716Z_guarded_relational_transport.md) · verified source blob `46217c4b8f9aa5f5f49c95e5ee11c095ccc38176`.

**New scoped theorem:** replace direct SIPT labels by indexed conjunctions of relational predicates, authenticating each induction implication either through a charged small predecessor-component list and sparse access logs or a source-bound WIR/RWB refutation. The two-block matrix need not evaluate the entire conjunction; local-premise time is soft-O(N+B+(D+1)(Q+1)), with D selected premises, and indexed refutations cost soft-O(N+B+G+P+J) under their authenticated accessor assumptions. The structured two-pass parity machine requiring Omega(N^r) raw-state label queries admits a conservative prefix-history augmentation with constant-support relations and at most two prior components per obligation, yielding near-linear original-input local checks. Guarded inverse transport proves expected cumulative error without enforcing the transport bounds outside the inductive invariant. **Challenge to completing the proof:** NP=coNP supplies some polynomially bounded explicit proof system, not polynomial WIR/RWB coverage or subpower shared indexes; APX1 witnessing does not supply that missing bound. Storing the full history simply restores the original terminal UNSAT obligation. Conditional PACD crossing gamma*a<d-1 remains; no mandatory unrestricted resource crossing established. Independent review/full implementation pending. No agents restarted; P versus NP remains open.

### AXIOM-WORD with authenticated affine-interface gluing (AWIG-1), December 10, 2026 Pacific

[Proof, exact shared-assignment range composition, charged local compiler, AXIOM/PIT and Williams audits](research/time_indexing_agents/06_proof_integration/2026-12-11_0727Z_axiom_word_affine_interface_gluing.md) · verified source blob `72c06d1b0f18acb14ac31dd1c4dcd5fceaa7f0a7`.

**New scoped theorem:** for a finite-group macro DAG (including Barrington commutators with repeated children deduplicated), preserve at each child u the interface S_u intersect (I_parent + sum of distinct sibling support spaces), accumulating constraints from all parents. Compatible boundary functionals then glue to a common raw assignment, giving exact conditional group ranges. Sound upper-range certificates need not compute full support ranks: authenticate declared affine relations coefficientwise and local range closure. Two-block time is soft-O(N+B+(w+1)^2(Q+G0+1)), with interface width w, actual shared index B, charged lookup Q and source G0. Dense disjoint basis subsets can have full raw coordinate overlap and zero affine interface width; exact two-space conditional factorization requires at least the intersection rank. The genuine SEC trace circuit can be locally translated into the earlier Barrington grammar, but compact range indexes are not guaranteed. Formal noncommutative PIT does not decide arbitrary Boolean-cube identities; explicit Barrington word universal identity is already coNP-complete. AXIOM-MIN/REF/RAND/PORT audited without assuming general contraction. Conditional crossing gamma*a<d-1, a=max(1,b,2*sigma+max(q,g,0)), requires vanishing missed coverage. **Challenge to completing the proof:** establish retained source-bound contraction of all these costs, not just expanded word length. Finite checks: 400 DAGs, 5,200 node-range comparisons, 6,338 compatible tuples, zero discrepancies. No new unrestricted resource crossing; independent review/full implementation pending. Agents remain paused; P versus NP remains open.

### Telescoping word gauges and address-local tape monoids (TWG-1), December 10, 2026 Pacific

[Proof, symbolic group gauges, stable tape-event normalization and Williams audit](research/time_indexing_agents/06_proof_integration/2026-12-11_0741Z_telescoping_word_gauges_and_tape_monoids.md) · verified source blob `464f383bd65f235064437a6b967f3d0b72b3c532`.

**New scoped theorem:** authenticate symbolic word equivalence by local noncommutative relations B_i=h_(i-1)^(-1) A_i h_i with identity endpoints. Sparse consistent queries give two-block time soft-O(N+B+F+Q), without full prefix values or the AWIG shared affine interface. The uniquely determined direct gauge equals the relative prefix product; comparing a word and its reversed inverse against the identity requires Omega(p) raw queries at the midpoint in the specified decoder model, although paired relational certificates can be cheap. Actual tape access records act as finite partial transformations per cell, so adjacent distinct-address exchanges preserve every cell product. A stable adjacent comparison compiler admits indexed local preservation proofs; unlike SEC's nonadjacent bitonic implementation, it uses quadratic virtual comparator count and cannot be credited with the original explicit quasilinear construction bound. This authenticates memory semantics, not the remaining chronological acceptance contradiction. Conditional crossing gamma*max(1,b,f,q)<d-1 requires sufficient sound coverage. **Challenge to completing the proof:** establish compact source-bound relations/refutations of the remaining accepting-trace conjunction, not just its normalization. Executed 2,044 symbolic assignments, 18,432 local prefix comparisons, 600 tape traces and 96,462 cell-product checks, zero discrepancies. No unrestricted crossing or general contraction; independent review/full implementation pending. No agents restarted; P versus NP remains open.

### Rank-free dual-cut synthesis (RFDC-1), December 10, 2026 Pacific

[Detailed proof, projector-degree transfer, dual-cut compiler and Williams audit](research/bitmap_closure_agents/10_synthesis/2026-12-11_0755Z_rank_free_dual_cut_synthesis.md) · [commit bb4af9d](https://github.com/j15marti/pvsnp/commit/bb4af9d067affd29db8db3ae0e5c2568ec2f7da0).

**New scoped theorem:** for an everywhere-nonzero Boolean polynomial vector of entry degree δ, the minimum degree Δ of any exact projector onto its line satisfies β ≤ Δ ≤ β+δ, where β is the minimum Boolean Nullstellensatz selector degree. Established PC lower bounds therefore give constant-rank, bounded-degree source families for which every exact projector has degree Ω(k). This excludes generic bounded-degree projector authentication, not unrestricted algorithms. A rank-free dual cut checks LF=0 for authenticated forward/backward containing spans, bypassing exact kernel equality and high-degree projectors on the same family. Rank-digit bounds, 78 exact small minimum-degree tests, 2,460 annihilator checks, two small PHP tests and eight OR-projector tests are documented. **Challenge to completing the proof:** prove source-bound dual-cut coverage with fully charged exponent a(d)=o(d) on actual PACD self-prefixes; the conditional crossing γa<d−1 remains. No general separation or nonalgebrizing transfer established. Independent review/full compiler pending.

### Shared-decoder majority reflection (SDMR-1), December 11, 2026 Pacific

[Proof, shared-witness two-block compiler and explicit existential translation-list lower bound](research/bitmap_closure_agents/10_synthesis/2026-12-11_0837Z_shared_decoder_majority_reflection.md) · verified source blob `5d9602b28afa9ce25420db9c32b63e998f85f2e1`.

**New scoped theorem:** one shared deterministic candidate-list decoder defines a subset of any two-block admission; its rejection has a bundle of one violated local challenge per candidate. A single linear-bit affine walk has strict majority on every translated sample whenever this subset has density at least 2/3. Checking all negative bundles yields exact two-block density admission with charged exponent 1+ell+a for list length N^ell and per-candidate cost N^a, hence conditional fixed-prefix crossing `gamma(1+ell+a)<d-1`. A separately authenticated compact deterministic AWDR response strategy removes the additive floor, but neither shared-decoder nor response coverage follows from per-suffix density. Spectral PPH sampling can reduce the sample exponent under its actual majorant hypotheses. An explicit linear-size AND-of-ORs family of density >=2/3 defeats EVERY direct translation list of size Omega(N/log N) (up to the specified block count); this is a sample-format limitation, not an unrestricted lower bound. Finite controls: 132,128 translation cases, 16,000 local failure checks, 3,200 majority checks, 2,696 constant-list checks, 44,196 block-shift checks; zero discrepancies. **Challenge to completing the proof:** independent shared-witness coverage on actual canonical co-source with retained subpower cost. Mandatory Williams audit completed, no new unrestricted resource crossing. Full implementation and independent review pending; P versus NP remains open.

## Independent research tracks

| Track | Research material and unresolved obligation |
|---|---|
| Relational acceptance and reflection | [Semantic acceptance manuscript](latex/semantic_acceptance_frontier_2026-12-10.tex), [Levin matching and reflection](latex/levin_matching_reflection.tex). Establish a compact sound semantic proof without assuming same-system reflection. |
| Shared indexes and epsilon amplification | [IHD](latex/indexed_history_diagonalization_2026-12-10.tex), [charged time indexing](latex/time_indexing_scalability_2026-12-10.tex). Establish retained compression without quantifier inflation or hard-output reconstruction. |
| Resource transfer and forbidden regions | [Resource-clock reference model](latex/resource_clock_adversarial_model.tex), [Williams resource transfer](latex/williams_resource_transfer_2026-12-09.tex), [chain-rule squeeze](latex/chain_rule_lipschitz_squeeze.tex). Prove a model-matched mandatory transfer, not merely a restricted lower bound. |
| Streaming hardness magnification | [Low-threshold MCSP frontier](documents/proof_frontier_2026-12-09/proof_frontier_2026-12-09.pdf). Establish the requisite time-sensitive lower bound at the correct small-circuit threshold and streaming model. |
| Levin, range avoidance and semantic coverage | [Audited directions](documents/proof_directions_2026-12-09/proof_directions_2026-12-09.pdf), [semantic coverage and FWLD](latex/semantic_coverage_fwld.tex), [finite-window forbidden regions](latex/finite_window_levin_forbidden_regions.tex). Prove subcritical acquisition or a mandatory coverage property. |
| Maze reductions and restricted models | [Boolean letter-linked maze](boolean_letter_linked_maze.tex). Explicit NP-completeness and scoped strategy models do not establish an unrestricted separation. |

## Repository organization

- [`latex/`](latex/): current and earlier formal manuscripts, source sections and bibliographies.
- [`documents/`](documents/): compiled PDFs, source packages, and document-specific audit material where available.
- [`research/`](research/): research notes and intermediate arguments. New staggered research runs use separate dated track directories under `research/time_indexing_agents/` when they have a substantive result.
- [`verification/`](verification/): computational checks and verification artifacts.
- [`archive/`](archive/): historical catalogs and superseded material. Existing manuscript paths are deliberately retained to preserve citations, builds and cross-repository links.
- [Full historical research catalog through December 10, 2026](archive/research_history_through_2026-12-10.md): all prior README entries, with relative document links rebased to their existing locations.
- [Core companion repository](https://github.com/j15marti/pnp): research registry, experiments and agent notes.

## Build the current manuscript

From the repository root, with a standard TeX Live installation:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error latex/semantic_acceptance_frontier_2026-12-10.tex
```

The new semantic acceptance manuscript has been checked for matching labels, citation keys and LaTeX environments. PDF compilation and independent mathematical review are pending. Prior compiled papers are linked individually above.

## Research and publication standard

Keep claims scoped to the computational model and source input length. Explicitly label conjectures and conditional implications. Charge all preprocessing, admission, decoding, circuit representation, cumulative memory and information transfer; do not combine unrelated worst-case resource bounds without a transfer theorem. Preserve independent counterexamples and prior versions. No ETH/SETH premise, uncharged oracle, or unverified claim of a P-versus-NP separation is used in the current frontier.

### NHR-1: nonlinear recursive hash reuse (2026-12-11)

[Research note](research/closure_expansion/20_formal_closure_synthesis/2026-12-11_2020Z_nonlinear_hash_reuse.md) (U1518–U1519): a genuinely nonlinear, clock-tagged hash-of-hash recurrence incorporating authenticated reused digests has an exact compact endpoint shortcut; independent persistent shared labels admit exact nonlinear endpoint support by conjugated affine spans. Restricted source model only; no general sequentiality, canonical self-cylinder coverage, or P versus NP separation. Executed finite controls passed.
