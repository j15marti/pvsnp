# CAS-A3: Exact literal-anchor receipt coverage and the high first-tape budget
UTC run identifier 2026-12-14 01:08:58. P versus NP OPEN. Scoped unconditional representation/resource exclusion, not a general lower bound or literature-priority claim.

## 1. Intake and load-bearing target
Read current AGENTS.md, README opening, registry relevant entries and tail through U2335, shared directive, original U2184/U2260/U2268/U2271/U2275/U2276/U2306/U2322, and recent U2330/U2331/U2333/U2335. Historical pnp U1063 multichannel accounting reviewed; its obsolete general SAT frontier is not used. Targeted source review, not archive-wide recertification.

The first milestone remains acquisition of the actual U2306 relational endpoint high on the unchanged U2184 Q1. Test a concrete replacement for the unacquired small-rank/endpoint-circuit premise: put a sparse physical list of literal native configurations in the first tape and authenticate each requested coarse endpoint by an exact signed forward replay from the latest listed anchor. Can nonuniform, work-dependent anchor placement or additional inner subdivision make the illustrative t=1.7,s=.5,f=.8,kappa=.5 high feasible? Answer: no within this literal-replay format, even granting optimal anchor placement and ignoring additional certificate tariffs. This is a direct failed acquisition inference on the actual high interface, not a new unrelated circuit family.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2306 https://github.com/j15marti/pvsnp/blob/12ffec18d30f86a0aa38319fdb64523f4d898120/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_230337Z_relational_coarse_endpoint_high.md
- U2322 https://github.com/j15marti/pvsnp/blob/1904de783052d9b2867a83ef523aeef1f9d67038/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_000606Z_receipt_bound_true_trajectory_transposition.md
- U2330 https://github.com/j15marti/pvsnp/blob/6120b1c4a4083e625cdbf63c6ebdea0e8bd26d7e/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-14_004020Z_nonlinear_batch_binding_footprint.md
- U2331 https://github.com/j15marti/pvsnp/blob/ceebd958ead641eaf1fefa6085ec19879ec61f25/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-14_004731Z_self_reduction_circuit_high_same_tail.md
- U2333 https://github.com/j15marti/pvsnp/blob/edd6fb820faece98243056c4c511ee69838c1f6d/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-14_005529Z_dense_universal_slice_transport.md
- U2335 https://github.com/j15marti/pvsnp/blob/1968b6fbba7daa718264793a0310d97c026f884a/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-14_010200Z_prefix_oracle_signed_table_high_audit.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Primary literature verified: Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds, https://people.csail.mit.edu/rrw/automated-lbs.pdf, Lemma 3.3 and following model discussion p A:7 (screenshot inspected); Cook and Reckhow, The Relative Efficiency of Propositional Proof Systems, https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf, Proposition 1.4 and p38 (screenshot inspected). Classical checkpointing, interval covering and alternation trading are credited.

## 2. Exact literal-anchor covering theorem (unconditional)
Keep the exact U2306 native G and high verifier skeleton. On a given genuine FALSE descriptor where G accepts, consider its fixed padded native horizon T integer ticks, and actual coarse checkpoint times 0=t_0<t_1<...<t_X=T. Each state is a full canonical S-bit record; all anchor records literally include these S bits even if some bits happen to be zero. The initial state at 0 is available by actual native initialization, paid separately. Only internal t_i need P receipts. A common pre-u root stores K literal anchors at arbitrary integer ticks, not necessarily coarse boundaries, with paid addresses and physical states. Receipt checking must replay the exact forward native transitions from one of these anchors (or 0) to its selected t_i, visiting every intervening tick, including any padding ticks. It may use the original dual-signed query witnesses but cannot use semantic jumps, compressed state records, backwards computation, or uncharged alternate states. Every receipt has complete checking work at most B, hence spans at most B native ticks; additional witness and query tariffs can only reduce its reach.

Theorem: even granting all authentic anchors and ideal unit tick cost, the exact minimum number K_min of additional anchor records that can cover all internal target times is given by this greedy interval-cover rule:
- cover all targets <=B from the free time-zero anchor;
- at the first remaining target t, place an anchor exactly at t and cover all targets through t+B; repeat.
If L=max_i(t_(i+1)-t_i) is the largest coarse gap, then for any literal-anchor receipt coverage with K additional records,
    T <= (K+1)(B+L).
For equal coarse gaps L and X intervals, put h=floor(B/L). The ideal minimum is
    K_min=ceil(max(0,X-1-h)/(h+1)).
These are necessary for any signed replay implementation; exact sufficiency of the count alone concerns the ideal unit-tick reachability model, not actual receipt checking costs.

Proof: the leftmost uncovered target t must be covered by an interval [a,a+B] with a<=t. Moving that anchor to t retains every covered target at or to the right of t and can only extend rightward reach. All earlier targets were already covered. Exchange inductively, including the fixed free initial anchor. This proves greedy optimality, even for arbitrary adaptive/nonuniform placement given the whole actual trajectory. For the bound, group the internal target times, including 0, in greedy blocks of span <=B. There are at most K+1 groups. The gap from the last point of one group to the first of the next is at most L, and the terminal T lies at most L past the last internal point. Sum all group spans and all intervening and terminal gaps. Equal gaps give h targets covered after time zero and h+1 per additional interval until the remaining targets are exhausted. QED.

The root length is at least K*S physical bits by the declared literal format. This is a representation budget, not an entropy lower bound on arbitrary programs. Nonuniform selection of anchors, complete foreknowledge of native computation and free mathematical existence of its witnesses were all granted.

## 3. Application to actual U2306 high acquisition (unconditional implication)
Fix the unchanged U2184 Q1 physical M=m^(A+o(1)), and one actual native G with the U2306 soundness premises. Let T=M^(t+o(1)), S=M^(s+o(1)) denote the literal padded horizon and full fixed state width. Use the original U2306 inner-list challenge: the universal tape can hold at most M^(f+o(1)) physical bits, and each genuine macro's full literal dual-signed replay must fit M^(f+o(1)) charged work as required in its honest-run completeness proof. Hence f>=s; number of macros in any selected coarse interval <=M^(f-s+o(1)); their literal tick lengths <=M^(f+o(1)). Thus L<=M^(2f-s+o(1)). This holds for unequal coarse intervals and unequal macro sizes as long as each genuine interval respects those physical caps. The schedules may be any fixed ordinary addressable native partition with all index work charged; the original equal-sized U2306 partition is a special case.

If the actual P checker uses the literal-anchor receipt format, B<=M^(f+o(1)). Since f>=s, B+L<=M^(2f-s+o(1)). When t>2f-s by a fixed strict margin, K must grow at least as M^(t-2f+s-o(1)); therefore the whole first tape obeys
    kappa >= t+2s-2f,
or equivalently
    kappa+2f >= t+2s.
If t<=2f-s the argument does not give a positive anchor count or impose kappa>=s: the initial anchor alone may suffice. In the positive-anchor regime, kappa<=f gives f>=(t+2s)/3. For the ideal literal uniform schedule this necessary exponent frontier is sharp up to slack: choose coarse gap M^(2f-s), M^(f-s) macros of duration M^f, and store every internal coarse boundary. The first tape then has exponent t+2s-2f. Actual initialization, serialization, replay, legal tapes, query and witness overhead can increase f or kappa, not decrease the bound; this is not an unconditional high-acquisition theorem.

Prospective numbers t=1.7,s=.5,f=.8,kappa=.5 violate the necessary condition by .60: 2.10<2.70. Specifically for x=.6,y=.3, coarse gaps have exponent 1.1, exceeding selected endpoint replay exponent .8. Every internal coarse checkpoint needs its own literal anchor, and the physical first tape has exponent 1.1. No redistribution of literal anchors and macros with f=.8 improves this. To keep kappa=.5 with t=1.7,s=.5, the literal format needs f>=1.1 (or f>=1.1 to avoid the positive-anchor regime). The strict original A=1.21,beta=.98,delta=.61 cannot fit even the optimized literal route: f<.98/1.21 and kappa<.61/1.21 imply kappa+2f<2.124, versus required 2.7. At f=.8,kappa=.5, literal horizon would need t<=1.1. This is not a lower bound on actual native time, nor proof that a native controller with these rates exists.

## 4. Actual high matrix and malicious-root audit
This is a concrete specialization of the existing U2306 matrix, not an alternative tail:
  root w = sorted unique (anchor_time, full_state) records, fixed padded cap;
  P(m,w,i,C,a):
     validate root, selected actual coarse index, physical widths and clocks;
     choose the latest stored anchor at or before the actual t_i (or time zero);
     replay every native tick to t_i using the actual source decoder;
     for each explicit semantic query verify its actual signed witness in a;
     reject invalid witness, wrong sign, missing input, cap failure or wrong endpoint;
     accept iff the resulting full state equals C.
  R_H: retain EXACT U2306 totality, uniqueness and native interval challenge tags,
       using this P and the original dual-certified full inner-list discrepancy test.
All replay uses the actual clocked G, its fixed exact sign services and complete states. The root cannot alter G, t_i or source IDs. A fixed ordinary word machine with O(log M)-bit words parses the entire root, accesses the actual Q1 decoder, checks each explicit query/witness, clears scratch and charges every failed computation. Receipts are physically written and capped. Latest-anchor selection is deterministic; every successful P receipt from that state computes the same exact successor. An arbitrary malicious root need not contain genuine anchors, and can give false endpoints, but the U2306 availability/uniqueness and actual macro replay induction establish soundness of winning roots. Honesty is used only for coverage: the actual anchor bank with valid complete receipts must exist before u, and each selected replay must actually fit its full cap. No extra alternating block or assumed efficient witness search.

In this same realization, retained root/universal/last tapes, scratch, state, buffers, initialization, source/code decoding and outputs all fit only if the actual f budget holds; live writable bits <= branch time up to word overhead. A cumulative mutable-footprint CM_work bound <=(T_branch+1)(S_branch+1) is conservative and is not a circuit-move complexity claim. No deterministic FLMV/Williams forbidden region is inferred from alternating branch work.

Scope countercontrol on actual Q1: choose a fixed low code rejecting every descriptor, with any fixed B. Its original U2184 progression has Q1 FALSE. A fixed family-sound partial G can recognize just that index and accept after a literal padded long run, carrying a clock and otherwise zero-filled S-bit state. The true coarse checkpoints have a direct indexed decoder returning the proper clock and zeros in soft-O(S) time. A compact nonliteral P can authenticate those states despite the literal anchor count bound. This rules out interpreting the covering theorem as a lower bound on general relational circuits, or treating padding ticks as inherently sequential work. G is not claimed complete on all FALSEs. Even perfect rank-one or sparse data on this trace does not license replacing literal anchor records by compressed ones without changing the checker.

## 5. Marked contradiction attempt and remaining edge
Assume P=NP only for this paragraph. Fix actual ordinary polynomial deciders/search implementations for the finitely many fixed explicit PH services before fractional scales; denote their actual relevant exponent p. If a macro invokes at most M^h queries of physical width M^j, complete ordinary deterministic evaluation costs up to M^(h+pj+o(1)), in addition to source reads, construction and native ticks; use a tighter charged query-mass bound when proved (pnp U1063). A signed NP receipt alternative under collapse provides polynomial proof bounds on the explicit query but not the necessary receipt/verification exponent or acquisition of a compact common root. Even granting zero extra query/witness tariffs, literal tick coverage at t=1.7,s=.5 cannot produce the desired high profile. Cook-Reckhow polynomial proof-system existence supplies no prescribed exponent; U2276 is an optimistic refutation diagnostic and cannot become sound U2260 low admission via this argument. No reflection or oracle is assumed. End marked contradiction attempt.

Next smallest target: for the same actual G, construct a fixed nonliteral P whose singleton coarse endpoints on required FALSEs are obtained by source-authenticated semantic jumps, or establish substantially improved simultaneous native t,s and actual macro tariffs. The anchor theorem quantifies why plain checkpoint reallocation cannot substitute for that missing property. U2331's global truth circuit may replace query receipt work but does not eliminate literal trajectory ticks or the need for a native controller; U2335's dense-prefix exclusion likewise cannot provide a cheap local rule. U2333 permits density-one joint coverage on its actual slice; it does not create the missing high acquisition. Once high H is fixed and complete, U2260 still requires its exact same-tail sound low coverage; U2268/U2271 remain candidates, not derived here.

## 6. Exact finite test
Executed exhaustive Python enumeration: T=1..9, every subset of internal target times, every integer B=0..T, brute-force every anchor subset (arbitrary integer times). Compared greedy count to optimum, and T <= (K+1)(B+L) on every instance. 4,608 cases, zero discrepancies. Integer calibration M=10^10 gives T=10^17, S=10^5, X=10^6, B=10^8, L=10^11; exact equal-grid minimum 999,999 additional anchors, requiring 99,999,900,000 literal state bits versus a prospective 100,000-bit root. This is illustrative arithmetic, not an implemented native QBF run or asymptotic benchmark.
Reproduction:
```python
from itertools import combinations
checks = 0
for T in range(1, 10):
    for mask in range(1 << (T-1)):
        points = [j for j in range(1,T) if mask >> (j-1) & 1]
        L = max(b-a for a,b in zip([0]+points,points+[T]))
        for B in range(T+1):
            greedy = []
            for j in points:
                if j > B and (not greedy or j > greedy[-1]+B):
                    greedy.append(j)
            opt = next(k for k in range(len(points)+1)
                       if any(all(any(a <= j <= a+B for a in (0,)+A)
                                  for j in points)
                              for A in combinations(range(1,T),k)))
            assert opt == len(greedy)
            assert T <= (opt+1)*(B+L)
            checks += 1
print(checks)
```

Barrier audit: the covering/counting argument is combinatorial and applies to oracle-relative native ticks under matched literal restrictions; it does not turn the BGS barrier into a separation. No natural useful/large truth-table property or general circuit-size lower bound is shown; no nonalgebrizing step is proved. Williams' speedup and model caveats are credited without transferring deterministic exclusions. High acquisition from collapse OPEN; same-H low acquisition OPEN; P versus NP OPEN.
