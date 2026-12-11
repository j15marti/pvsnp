# Hybrid override weighted checkpoint admission (HOW-1)

December 10, 2026 Pacific / December 11 UTC. Resource track iteration 8. Scoped mathematical result, not an unrestricted separation. Independent review and literature priority are pending.

## 1. Intake and precise model

Reviewed root README (blob c0b6aded66e95af422ba651ae320c786c733c28d), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [WCI-1](2026-12-11_0144Z_weighted_choice_index_checkpoint.md), and recent integration summaries AIPI-1, SMA-1 and STMA-1. The earlier WCI charges the same upper bound for decoder time at every branching event. This iteration permits an explicit override list for expensive events and charges actual residual decoding time, not the maximum at every event.

Use exactly WCI's ordinary bounded-word random-access model: fixed program, constant branching arity, O(log n)-bit words, local updates, polynomial addresses on the fixed polynomial clock, initially blank work memory, read-only formula input, no advice. The formula length n is its explicit bit encoding, not its variable count. A co-SAT machine has no genuinely rejecting branch on SAT inputs and at least one genuinely rejecting branch on UNSAT inputs. Timeouts never certify rejection. Let A and B be fixed co-SAT machines; for all sufficiently large UNSAT formulas B has an actual rejecting branch in n^(beta+o(1)) time (beta>=1).

Assume for each sufficiently large UNSAT formula A has ONE rejecting branch satisfying the following joint guarantees. Native footprint s_t=max(1, occupied work words) includes control and restart fields up to polylogs, and native work CM=sum_t s_t<=n^(nu+o(1)), nu>=1. Let E be an exceptional set of branching ordinals, |E|<=n^(h+o(1)); a shared description I of <=n^(k+o(1)) bits specifies the other choices via a fixed deterministic decoder D. On the formula, I and the current branching ordinal, D in a fresh invocation returns the correct choice for every nonexceptional event e, in actual charged time c_e>=1 (include initialization and cleanup; no persistent state except I). Assume

    max_{e not in E} c_e <= n^(q+o(1)),
    Z_E = sum_{e not in E} s_e*c_e <= n^(z+o(1)).

Take an empty maximum as 1 and empty sum as zero. All exponents nonnegative and fixed; all asymptotic ceilings uniform. No requirement that D succeeds on E. E and choice bits on E are written in a sorted override dictionary (ordinal, legal choice); its bit cost is soft-O(|E|+1), including polynomial clock labels. D may be input-aware. A circuit is a special case, not a necessary assumption. All the guarantees concern the same branch, I and E. Neither discovery of E nor construction of I is presumed efficient: they are guessed and charged. For an arbitrary proposed certificate, replay has explicit timeouts and malformed format checks.

## 2. Main theorem (proved subject to the joint resource guarantees)

Necessarily

    beta * max(h,k,q,nu-1,z-1) >= 1.             (HOW-1)

For a uniform per-event decoder cap n^q and residual footprint X_E=sum_{e notin E} s_e<=n^xi_tail, use z=q+xi_tail; this yields

    beta * max(h,k,q,nu-1,xi_tail+q-1) >= 1.

The new parameter is a tail statistic on weighted branching events. It is not determined by native CM alone. The theorem is an unconditional non-coexistence claim for the specified promises, not a claim that any arbitrary polynomial co-SAT solver satisfies them.

Proof. Put r=max(nu,z), and suppose the strict reverse inequality. With arbitrarily small fixed rational slack preserving the strict inequalities, choose lambda with max(h,k,q,r-1)<lambda<1/beta. Fix large integer d and b=lambda*d>=1 with beta*b<d-1. Thus r<2. Start from P_0=C_d, the clocked complementary fixed-prefix source in coNTIME(N^d) on N-bit original input. It accepts on the self-prefix of any sound nondeterministic admission of exponent strictly below d-1; such an admission cannot be complete there. This follows directly by complementing its accepting branches within the universal simulation clock (N^(d-1) simulated steps, N^d total time including overhead).

For each fixed stage j, P_j is a co-nondeterministic predicate with charged branch time N^(a_j+o(1)), on the original input and the already retained witnesses (each soft-O(N^b)); a_0=d. Let F_j be the padded quasilinear Cook/FLMV formula for the nondeterministic complement of P_j. It has bit length n_j=N^(a_j+o(1)); its bits are accessed on demand in polylog RAM time and work space, from the actual read-only tuple and the implicit padding, by the construction in FLMV Thms 3.3-3.4. F_j is UNSAT iff P_j holds. No long materialized formula is available for free.

On true P_j choose A's promised rejecting branch and its I,E. Each is within the retained budget because a_j<=d and h*d,k*d<b. In native replay, first binary-search the sorted override dictionary. If the current ordinal is present, use its recorded bit/symbol. Otherwise run the fixed D with I and ordinal; charge its actual steps and cap. All input accesses, including D's, go through the on-demand formula accessor. Decoder temporary memory is not a native snapshot component: the call is atomic with respect to native A state and is charged in replay time. Its scratch space is not free and can be as large as its runtime; it is not claimed to preserve native low CM.

For the honest path assign integral native weights w_t=1 at deterministic and overridden steps and w_t=1+c_e at remaining branching steps (multiplicative polylog overhead covers dictionary search and virtual input). Then

    sum_t w_t*s_t <= CM_A + Z_E <= soft-O(N^(r*a_j)),
    max_t w_t <= soft-O(N^(q*a_j)).

Apply WCI's shifted-grid weighted checkpoint lemma: for any L>=1, a common list of exact native checkpoints has total size at most soft-O(sum_t w_t*s_t/L+1), and every replay segment has weighted length at most soft-O(L+max_t w_t). For completeness take L=ceil(N^max(0,r*a_j-b)) with slack. The retained witness is I, sorted override list, checkpoints, terminal time and ordinal metadata. Snapshot addresses and ordinal counters are polynomial-length labels, with polylog cost per record. The witness fits soft-O(N^b). No need to verify that this list is optimal or that it was obtained from a grid.

A local failure verifier parses and checks the tuple and selects one segment nondeterministically. Restore the native state and ordinal; replay with the SAME I and dictionary, updating ordinals; compare the whole final state to the next snapshot or verify actual rejection at the terminal clock. An invalid symbol, malformed list, inconsistent time/ordinal, timeout, unequal state or nongenuine rejection is a local failure. Check all structural constraints in the charged parsing time. A decoder cannot introduce a false rejecting branch: every replayed choice must be a legal native branch choice and every consecutive state must glue exactly. Extra unused dictionary entries are harmless. No claim that E consists of genuine expensive events is needed for soundness. A proof is admitted only if no local failure exists. All original inputs and earlier witnesses, the full dictionary and description, snapshot restoration, native memory initialization and comparisons, lookup, scratch allocation and on-demand formula accesses are charged. With a hard cap on replay, a failure check can be implemented in nondeterministic RAM time soft-O(N+N^b+L+N^(q*a_j)); only touched scratch cells need be initialized/cleared. By FLMV Thm 3.3, this local violation language has a quasilinear nondeterministic multitape simulation. We never assume a deterministic quasilinear RAM simulation.

Consequently P_(j+1) is co-nondeterministic with exponent

    a_(j+1)=max(1,b,r*a_j-b).

It implies P_j on every proposed tuple, and P_j implies existence of a valid next witness. All stages' witnesses are retained in one existential block; the final predicate is co-nondeterministic, with no local choice guess after selecting a segment. Since q*a_j<b, the maximum decoder time is covered by the witness floor. The positive slack absorbs the finite number of polylog overheads and rounded clocks. For r>1 the affine part has fixed point b/(r-1)>d and iterating downward reaches b after finitely many stages; for r=1 it decreases by b. The floor is stable since r<2. Fix this finite J and d before taking N to infinity. Then guess the entire tuple, generate F_J explicitly at cost soft-O(N^b), and guess B's genuinely rejecting branch, accepting only on actual rejection. The nondeterministic RAM-to-multitape conversion costs polylog factors in this final time. Total exponent beta*b<d-1; all original source and tuple handling fit. Soundness follows by backward gluing and completeness follows by choosing honest witnesses for each true predicate. This contradicts C_d on the self-prefix. QED.

This also works if the joint bounds hold for each formula only after choosing a different exceptional subset and index per input; the fixed decoder program and fixed polynomial ceilings are essential. The proof never pays the deterministic cost of discovering the best subset; existential acquisition and full serialization are paid. The local verifier's global work CM may be quadratic in its time plus the charged resident tuple; no low-CM bound on that verifier is used. Its sequential simulations may have polynomial-size circuits by standard time-to-circuit conversion, not a claimed subcritical circuit bound.

## 3. Optimal override choice for a fixed path and decoder (proved)

For fixed native branch events e, footprints s_e, and fresh decoder costs c_e (assume it correctly generates all choices for this optimization), let H be an integer cap on override entries and Q>=1 a cap on remaining call time. Every event c_e>Q must be overridden; if there are more than H, the cap pair is infeasible. For the other events each override saves (c_e-1)*s_e in the ideal weighted footprint where override costs one native weight unit. Select the H-minus-mandatory largest nonnegative savings. This is optimal: an exchange of a selected smaller saving with an unselected larger saving can only decrease total cost; the forced set cannot be exchanged. For equal costs c_e, simply take the largest native footprints. Actual sorted dictionary lookups add only polylog overhead; the exact finite optimum refers to the ideal weights, not actual physical runtime.

Sanity check: enumerated all sequences of 1..4 events with s_e,c_e each in {1,2,3}, every Q in {1,2,3} and H in 0..m, comparing the greedy formula to all 2^m subsets. 107,946 cases, zero discrepancies. Reproduce by looping m, all 9^m arrays of (s,c), Q,H, then brute-force feasible subsets and compare weighted sums. This check is not the proof.

## 4. New joint-resource region and hostile controls

A hypothetical feasible native profile has beta=1.5, nu=1.5, k=q=0.4, n^1 branching events of constant footprint and n^0.6 branching events at native footprint n^0.7. The latter can be held contiguously after gradual local allocation, which costs n^1.4 CM; the native CM bound is compatible with that growth. Extra deterministic work may bring the native CM to n^1.5. Suppose the decoder time is n^0.4 at the ordinary events and may also be that high at the exceptional events. This is a resource profile, NOT a constructed SAT solver.

* RBC explicit-list test: eta=1, beta*max(nu-1,eta)=1.5, so not excluded by that test.
* WCI worst-case uniform decoder test: xi=1.3, beta*max(k,q,nu-1,xi+q-1)=1.05, so not excluded by that test using those given ceilings.
* HOW: override the n^0.6 high-footprint events; h=0.6, xi_tail=1, z=1.4; beta*max(0.6,0.4,0.4,0.5,0.4)=0.9<1. Thus those jointly uniform co-SAT promises cannot all hold. This shows a strict improvement of the numerical tests on a heterogeneous profile, not that RBC or WCI could never apply with a different decoder or branch.

Hostile uniform-footprint control: n branching events each of footprint ceil(n^0.4) and actual call time ceil(n^0.4), contiguous after memory allocation. The native CM is soft-Theta(n^1.4). For any H<=n^h with h<1, at least n-H events remain; Z_E>= (n-H)*n^0.8 = Omega(n^1.8). Thus no such sparse override improves the weighted exponent for that decoder. This is a scoped negative result about the proposed selection procedure. Another decoder might be faster or a different branch easier. No universal transfer from CM to favorable tail is possible just by sorting events. No Shannon entropy amplification is inferred; the same source and shared descriptors drive all choices. Information transfer consists of authenticated complete-state boundaries with exactly specified ordinal metadata.

**Factor pushing an algorithm into a forbidden region:** for the actual encoded formula scale n, fixed bounded-word RAM model, uniform joint selected-branch guarantees of section 1 and final B, HOW excludes beta*max(h,k,q,nu-1,z-1)<1 unconditionally. On original scale N the admission exponent beta*b<d-1 forces the contradiction. This is not an unrestricted SAT lower bound. The new tail parameter can provide more pressure than a uniform worst-case lookup cost but only with a genuinely favorable profile.

**Challenge to completing the proof:** prove either a mandatory transformation from collapse to subcritical joint promises or a contraction of the effective floor r-1 itself. Since r>=nu, generic polynomial-time algorithms with native CM exponent nu>=2 are not forced to cross this frontier. The heterogeneous profile does not imply that general algorithms have such a tail. The uniform-footprint control disproves that inference. A fixed-prefix diagonal argument alone does not establish a nonrelativizing or nonalgebrizing separation. No such closing transfer is established here.

Next experiment: replace pointwise cold calls by an authenticated shared decoding DAG over a replay block, charging all query scheduling and persistent decoder state as part of the snapshot, and prove an actual weighted total-time improvement for a specified circuit class. A proposed low-space evaluator alone does not imply this.

## 5. Mandatory Williams audit

* FLMV [1], Thms 3.3-3.4: quasilinear nondeterministic RAM-to-multitape simulation and polylog-time local Cook formula access are used at each padded fixed-polynomial scale. These are not a deterministic RAM-to-tape conversion. Space, virtual-input access and certificate acquisition are accounted for above.
* Buss-Williams [2], Thm 1.1, establishes the ceiling 2cos(pi/7) for its zero-space-exponent alternation-trading rules R0-R2, with deterministic random-access SAT time n^c and workspace n^o(1) excluded for c below that value. For fixed c>1, 0<s<1 and c+s<2, Thm 9.18 and Def 7.11 give the positive-space master criterion: an ABE-achievable triple (m,v,l), generated by their operations A,B,E from seed (1,c+s-1,1), with c*m*s<1 and rho=c(c+l*s)*v/(c+s)<1 iff a refutation exists within that framework. HOW's joint branch-specific weighted time and native CM are not a deterministic peak-space bound of this form. No extrapolation beyond the scope, no numerical master-test crossing inferred from HOW.
* Williams [3], Thm 1.1: deterministic or co-nondeterministic Circuit-SAT time 2^m poly(m^p)/f(m) on m variables, m^p gates for every fixed p, with superpolynomial f, implies NEXP not contained in P/poly. Thm 1.2 assumes O(2^((1-delta)m) poly(gates)) for fixed delta>0 and yields an E^NP exponential circuit lower bound. P=NP implies these algorithmic premises, not a contradiction to either conclusion. The input scale m is not n in HOW. ACC [4] is a restricted constant-depth, fixed-modulus circuit class; its known NEXP lower bound is not an unrestricted choice-index bound. Limited-nondeterminism amplification [3] Thm 1.6 requires uniform small-witness speedups preserving polylog workspace across all fixed verifier exponents, not merely a favorable weighted footprint. No transfer from hard output circuits to mandatory branching tail is established.
* Williams [5] proves for deterministic multitape time T>=input length a simulation in O(sqrt(T log T)) space. No simultaneous polynomial time or low-CM guarantee is implied. Shalunov [6] improves bounded-fan-in circuit evaluation space to O(sqrt(C log C)); his separate quasilinear-time multitape evaluator is not a joint guarantee. The September 25 2026 one-writable-tape preprint [7] gives soft-O(T^(2/5)) space with binary clock and polylog-space initial-symbol access, explicitly unrestricted time. None guarantees cold decoder q or tail z small enough. The December 9 RAM fine-grained completeness preprint [8] is a potentially useful way to preserve input scale in a future joint transfer, not itself a low-CM or fast exact replay theorem. No independent use of low-space and fast-time algorithms as if they were one implementation.

## References

1. Fortnow, Lipton, van Melkebeek, Viglas. Time-Space Lower Bounds for Satisfiability. JACM 2005, Thms 3.3-3.4. https://lance.fortnow.com/papers/files/tst.pdf
2. Buss, Williams. Limits on Alternation-Trading Proofs for Time-Space Lower Bounds. Computational Complexity 2015. Thm 1.1, Def 7.11, Thm 9.18. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
3. Williams. Improving Exhaustive Search Implies Superpolynomial Lower Bounds. SIAM J Comput 2013. https://doi.org/10.1137/10080703X ; author preprint https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf
4. Williams. Nonuniform ACC Circuit Lower Bounds. JACM 2014. https://doi.org/10.1145/2559903
5. Williams. Simulating Time With Square-Root Space. STOC 2025. https://arxiv.org/abs/2502.17779
6. Shalunov. Improved Bounds on the Space Complexity of Circuit Evaluation. CCC 2026. https://doi.org/10.4230/LIPIcs.CCC.2026.3
7. OpenAI. Simulating One-Tape Time in Two-Fifths-Power Space. Preprint, September 25, 2026. https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026
8. Sibgatullin, Williams. Fine-Grained P-Completeness. ECCC TR26-366, December 9, 2026. https://eccc.weizmann.ac.il/report/2026/366/
