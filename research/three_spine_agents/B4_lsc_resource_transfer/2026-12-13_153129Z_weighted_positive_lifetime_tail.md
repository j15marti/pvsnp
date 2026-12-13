# B4: Weighted positive-lifetime tail for exact complete-stream MCSP
UTC identifier 2026-12-13 15:31:29. P versus NP OPEN. Scoped unconditional verifier implication and expanded resource exclusion; no collapse-derived controller, unrestricted synthesis lower bound, or bibliographic priority claim.

## 1. Intake and target
Read AGENTS.md, fetched current README and unconditional.txt, targeted relevant entries and newest tail through U2190, checked original U2176, U2146, U2103, U2175, U2188, U2189, U2190; checked pnp README, recent commits and original M49-RCC. This is targeted review, not archive-wide recertification. U2176 removes all negative certificate acquisition in its three-block high mode, but charges the entire positive circuit bank in the first existential block. U2189 removes semantic-child scratch replication from its low mode when total record mass is sublinear; it does not handle the superlinear mass example below. U2190 uses genuine repeatable producer snapshots and minimum-discrepancy scans; the present verifier instead replays one selected occurrence from authenticated checkpoints in a fixed provisional trajectory, without requiring the native producer to be restartable. Target: eliminate the aggregate positive circuit bank when the weighted replay moment is small, without adding a fourth block.

Original sources:
- U2176 https://github.com/j15marti/pvsnp/blob/0b777a0096fb48503e2372806fef4a4917c9e256/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-13_142712Z_selected_emission_dual_tail.md
- U2146 https://github.com/j15marti/pvsnp/blob/18e32e01a386a87f9afe2d71956105afcdd82888/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-13_123212Z_deferred_emission_authentication_tail.md
- U2103 https://github.com/j15marti/pvsnp/blob/328cd01e36ee242c4f88b6f1b99911a84fd01cef/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_094002Z_heterogeneous_tail_strategy.md
- U2175 https://github.com/j15marti/pvsnp/blob/ac49aef693b795db86a5cfb303e49a90406a2fb2/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-13_142856Z_adaptive_semantic_core_fiber_floor.md
- U2188 https://github.com/j15marti/pvsnp/blob/437b2a539cfd19964c602e716821a4975147cd35/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_152450Z_clean_child_mixed_signed_moment.md
- U2189 https://github.com/j15marti/pvsnp/blob/59c03b022b17ba19d7e06b28997c3390c764ad56/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_152614Z_node_local_signed_checkpoint_tree.md
- U2190 https://github.com/j15marti/pvsnp/blob/80d7e5e64ff5473f28c8cb9ea1f14673aa630599/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-13_152752Z_replay_minimum_mismatch_seed_moment.md
- pnp M49-RCC https://github.com/j15marti/pnp/blob/0e3f7f8fa10aa5ac0fe01630b072e06cadef2921/research/agents/nonrelativizing/2026-12-06_SYNTHESIS_ROBUST_CHECKPOINT_CUT.md

Primary literature: FLMV https://lance.fortnow.com/papers/files/tst.pdf Theorem 2.1, PDF indices 3 and 4 verified visually; Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf Theorem 5.2, PDF index 20; MMW https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf Stream-Merge and Theorem 4.1, PDF index 7; Chen et al https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ITCS.2020.70 primary abstract (DOI redirect failed, publisher page worked); Murray-Williams https://theoryofcomputing.org/articles/v013a004/ abstract, local projection exclusion, not a lower bound for all adaptive reductions. Classical checkpointing, dual MCSP semantics and weighted threshold counting credited.

## 2. Weighted positive-lifetime theorem (unconditional implication)
Fix ONE exact uniform deterministic controller G for robust ordinary explicit existential-first QBF2, in bounded O(log M)-bit indexed RAM with polylog bit-simulation overhead, M physical encoded original input length. G correct on all well-formed inputs, service only genuine ordinary complete-MCSP decision streams, arbitrary order, concurrency, adaptivity and no native replay assumption. Each stream declares n, gate cap g<=N=2^n, padded ordinary code length L (binary AND/OR, unary NOT, constant wires, all gates counted), emits all labeled addresses exactly once, closes and receives one decision. All streams closed at halt. Charge all original reads, initialization, native work, emitted bits, routing, failed work and output. On genuine FALSE trajectories assume native T<=M^(t+o(1)), writable bits M^(s+o(1)), concurrently open streams M^(kappa+o(1)), t>=1, s,kappa<=t. Set sigma=max(s,kappa), z=(t+sigma)/2. Microscopic queries as in U2176 (L<=floor(log M/loglog M), finite cases handled) use exact viable-code flags with paid M^o(1) overhead per actual event and live microscopic stream. For remaining streams count <=M^(chi+o(1)), max padded code/header L_i<=M^(delta+o(1)), 0<=delta<1. Here and below L_i includes at least one bit and polylog-sized address/header/identifier overhead may be absorbed; no source-dependent advice is implicit.

For each genuine nonmicroscopic YES occurrence i define its inclusive opening-to-closing lifetime tau_i in native steps of the provisional interpreter (polynomially bounded; microscopic overhead and ordinary handle routing cost M^o(1)). Define the positive cost proxy C_i=tau_i+(N_i+1)L_i. All source reads during lifetime are part of tau_i. Let W_+=sum_(YES i) L_i C_i<=M^(w+o(1)) uniformly on genuine FALSE sources. The sum can be zero. Optional q_+ bounds total padded YES code mass as in U2176.

For every fixed threshold exponent r>=0, there is an exact ordinary Sigma3 NO recognizer on well-formed robust QBF2 inputs with branch exponent
    G(r)=max(chi,z,delta,r,(w-r)_+).
Optimizing r=w/2 yields G*=max(chi,z,delta,w/2). With an independently available global positive-bank bound q_+, use the better of this and U2176, i.e.
    G=min(G*,max(chi,z,delta,q_+)).
These are fixed uniform machines for fixed exponents, with arbitrary fixed positive slack in the clocks. The branch-time claim is not a simultaneous deterministic time-space claim.

### 2.1 First existential block: immutable trajectory and heavy positive bank
Construct U2176's provisional interpreter, including exact microscopic evaluation, opening ordinals, native active handles/offsets, totalized native time/space/count caps, actual read-only source and physically charged reply tape. Guess a complete ordered directory of nonmicroscopic occurrences with headers, proposed sign, and for YES a flag local or banked. For a local YES also store its claimed exact opening and closing step ordinals (polylog bits); for a banked YES store one entire legal circuit. No negative certificate. All records length-delimited with charged offset directory; enforce valid layout and padding bounds before allocation. The provisional execution does not evaluate any of these circuits; all proposed reply bits are provided at actual close, and native G cannot access the bank or verification flags. Opening identities are monotonically assigned, handles carry occurrence ID; reject use/close of nonexistent active handles, duplicate opens of an active handle, and final unclosed streams. Mark actual events by occurrence ID, address, bit, native interpreter step. No table or global emission log is stored.

For honest tape choose local exactly for YES with C_i<=M^r (with constructible rounding/slack), banked otherwise. Since each heavy positive satisfies L_i <= L_i C_i / M^r,
    sum_heavy L_i <= W_+ / M^r.
Total first-block directory and circuit tape costs soft-O(M^chi + M^((w-r)_++o(1))). The verifier does not need to compute C_i or certify this classification: impose the tape bound and separately cap all selected local checks. Misclassification cannot make a wrong sign pass. This distinction avoids needing a cheap global acquisition algorithm. Also write full interpreter checkpoints at intervals of ceil(M^z), initial exact, final genuine provisional halted NO, total record count and handles matched. Checkpoint mass soft-O(M^(t-z+sigma)); replay space includes all native/handle/flag state, not copies of immutable bank. For malformed guesses impose caps with reject/trap.

### 2.2 Universal challenge and final existential block
Use a single universal block to select a baseline checkpoint check, a banked YES emission check, a NO candidate challenge, or a local YES occurrence.
- Baseline: replay any selected interval and compare full endpoints and all transitions/caps. Validate global format, exact initial/final state and occurrence counts. Only after these structural checks ignore out-of-range challenge IDs.
- Banked YES: same replay and selected actual emission equality against the immutable legal circuit; syntax is also checked (once or independently universally selected).
- NO: universally select occurrence and any padded legal circuit D, final existentially choose interval and actual mismatching emission of THAT occurrence. Replay with exact endpoints and evaluate D as in U2176. Invalid D irrelevant after checking the actual header. All candidate bits and scratch paid.
- Local YES: universally select occurrence i. Final existentially write ONE full candidate circuit C fitting its actual cap. Check syntax. Replay from the committed checkpoint immediately before the claimed opening step through the claimed closing step, with actual source and the SAME fixed reply tape. Demand actual opening of i at the claimed start, correct actual header, actual closure of i at the claimed end; check every actual emitted label of i in this inclusive lifetime against C, and verify its count equals N_i. Continue no further than necessary. The actual controller transitions determine emissions, and all intermediate checkpoint agreements have independent baseline challenges; one may compare the full next checkpoint too at additive O(M^z). Abort/reject if the selected replay exceeds its fixed local clock. Native interpreter cannot see C and emits independently of C. No guessed interval subset, no uncharged oracle reply for any interleaved stream, and no restarting an unresolved producer outside this committed path. This test costs soft-O(M^z+C_i) on honest local records; cap it at M^(max(z,r,delta)+slack) for every branch. Even if a false guessed start/end is short, it must coincide with the actual unique open and close of that ID on the common path. Full-lifetime comparison eliminates the need for another universal block after C is chosen.

The third existential block is dummy for deterministic checks. For local YES it has no right to change any previously committed reply, checkpoint, stream ID or source bit. For NO it can locate a mismatch after the universal D, not before.

### 2.3 Soundness and completeness
All baseline checks imply the fixed checkpoints form one deterministic provisional execution. Header and unique-handle discipline binds each local YES replay to that execution and its full interval, regardless of other overlapping queries. Every banked YES has one common legal agreeing circuit. Every local YES has a legal circuit agreeing with every actual emission of that occurrence because its complete lifetime is checked in one existential branch (no per-address witness variation). Every NO has a genuine mismatching emission for each legal candidate. At the first wrong completed reply compared with the actual execution, all earlier replies were correct and hence the closing table is the genuine distinct-address complete table. Either signed condition rules out the wrong reply. By induction every completed reply and final NO is genuine. This uses completeness/distinctness only at genuine-path first errors, not on arbitrary wrong-reply paths. No TRUE-path resource bound needed for soundness. Conversely on genuine FALSE choose the actual checkpoints, reply directory and heavy circuits; every light query has a true witness and fits its charged lifetime clock; every actual NO challenge has an actual mismatch. All checks pass. Finite sizes use ordinary exhaustive evaluation, fixed rational slack and fixed interpreter chosen before lengths. This proves exactness.

### 2.4 Ledger
Each alternating branch pays physical first-block writing, global directory checks, native checkpoint list, selected candidate code bits, selected circuit syntax/evaluation, input accesses, and all local replay/failed work. Cost soft-O(M^chi+M^(w-r)_+ + M^(t-z+sigma)+M^z+M^delta+M^r), with fixed slack. A selected candidate or scratch is not replicated in every checkpoint. Balance z and r proves the statement.

## 3. Automatic bound from live positive mass and strict hybrid exclusion
Let H_+ be maximum total padded code length L_i of simultaneously live genuine nonmicroscopic YES streams (classified retrospectively, not stored by G); assume H_+<=M^(h_++o(1)). Summing inclusive lifetimes over native interpreter time gives the identity sum_i L_i tau_i = sum_steps sum_(i live at step) L_i <= T' H_+, where T'=M^(t+o(1)) includes the replay overhead. Also sum_i N_i<=T' (up to polylog) and N_i>=1, so sum_i (N_i+1)L_i^2 <= 2T' L_max^2. Hence
    W_+ <= T'H_+ + 2T' L_max^2,
    w <= t+max(h_+,2delta).
Trivially h_+<=kappa+delta is a sufficient upper bound (not required if tighter actual bound). This gives
    G* <= max(chi, (t+sigma)/2, delta, (t+max(h_+,2delta))/2).
If h_+<=sigma and 2delta<=sigma, high score is max(chi,z,delta), regardless of total positive code mass. Even without a useful live mass cap, the actual weighted moment can be used.

For an INDEPENDENT exact ordinary Sigma2 NO verifier of branch exponent e on all genuine FALSE sources and sound on TRUE, U2103 one-tail replacement and FLMV Theorem 2.1 exclude simultaneous contracts when max(1,e)*G<1. Start with arbitrary Sigma3 linear-time language, freeze first existential block, replace remaining Pi2 tail by exact Sigma2 NO on its locally encoded negated robust QBF2; merge first existential blocks, time n^(max(1,e)+o(1)). Locally encode whole resulting Sigma2 game to robust QBF2; complement the high NO verifier to get Pi3 time n^(max(1,e)*G+o(1)). Williams Thm5.2 permits actual bit-local reduction reads in polylog time, without materializing the entire virtual output. Strict slack makes this o(n) in ordinary indexed model, contradicting FLMV. No application of a deterministic product bound to alternating branch time.

Example: retain ALL U2146 low-mode hypotheses independently (all-input recursive coverage, exact explicit shrinking children, q and delta actual record mass caps). Take t=7/5, s=kappa=1/2, delta=1/5, q=q_+=51/50, chi=9/10, h_+<=1/2. U2146 gives R=e=41/40; z=19/20, w<=19/10, r=19/20, G*=19/20. U2176's global bank alone gives declared bound 51/50, old score 2091/2000>1. New score 779/800<1. This is a strict comparison of sufficient bounds, not a claim that actual controllers attain them or that no other theorem excludes this profile. The declared mass is physically compatible with volume: e.g. M^.9 streams of padded width M^.12 and table length M^.3 have aggregate mass M^1.02, volume M^1.2, serialized opening/close allowed; the worst-case native budget and width are only caps. The theorem does not need them all to be easy or hard. No use of U2189 for superlinear q.

## 4. Red team, exact tests
- A fresh circuit after a universally chosen single address is not a YES certificate: XOR at zero gate cap is infeasible, but constants fit each selected label. Local YES must check the full actual lifetime with one circuit.
- N_i is NOT an upper bound on tau_i. A stream may emit its first bit, remain open while a long native computation or many interleaved queries occur, then finish. A claimed cheap replay cannot skip that work without a separately authenticated access structure. The weighted bound charges the true lifetime, not merely N_i. The banked alternative handles expensive streams; no universal small W_+ follows from small total stream count alone.
- If an alleged occurrence's opening or closing index can be substituted, the local checker can omit a mismatch. Exact unique occurrence identity, endpoint authentication, complete baseline checks and all actual emitted labels are load-bearing. Code evaluation is not constant per emission; N_i L_i is charged. No unproved gap, small rejecting sample, or negative bank is used in the high mode.
- No construction of the heavy bank by the native machine is asserted. It is an existentially written proof, at paid size, before any universal choice.

Executed exact CPython audit: 34,650 interleavings of three four-event chains (open, two emissions, close), all eight subsets designated YES, six thresholds, 1,663,200 weighted threshold tests. All satisfy weighted-lifetime and heavy-bank inequalities. For all 16 two-input functions, all 24 permutations, zero-gate legal functions {0,15,12,10}: 384 exact full-replay semantic checks, zero discrepancies; 1,968 infeasible-table/order/incomplete contiguous-range cases incorrectly admit a candidate if the full-lifetime requirement is removed. Exact rational resource scores as above. These tests are not executions of an all-input controller or proofs of asymptotic clock bounds. Reproduce:
```python
from itertools import combinations, permutations, product
from fractions import Fraction as F
cnt=checks=0
L=(2,3,4); T=12
for a in combinations(range(T),4):
    rem=[i for i in range(T) if i not in a]
    for b in combinations(rem,4):
        c=[i for i in rem if i not in b]; p=(a,b,c); cnt+=1
        span=[u[-1]-u[0]+1 for u in p]
        costs=[span[i]+3*L[i] for i in range(3)]
        for mask in range(8):
            I=[i for i in range(3) if mask>>i&1]
            h=max(sum(L[i] for i in I if p[i][0]<=j<=p[i][-1]) for j in range(T))
            assert sum(L[i]*span[i] for i in I)<=T*h
            W=sum(L[i]*costs[i] for i in I)
            assert W<=T*h+2*T*max(L)**2
            for R in (1,5,10,15,20,25):
                mass=sum(L[i] for i in I if costs[i]>R)
                assert R*mass<=W
                checks+=1
assert (cnt,checks)==(34650,1663200)
C=(0,15,12,10); full=wrong=0
for f,order in product(range(16),permutations(range(4))):
    def matches(d,lo,hi):
        return all((f>>order[j]&1)==(d>>order[j]&1) for j in range(lo,hi))
    assert any(matches(d,0,4) for d in C)==(f in C); full+=1
    for lo in range(4):
        for hi in range(lo+1,5):
            if (lo,hi)!=(0,4) and f not in C and any(matches(d,lo,hi) for d in C): wrong+=1
assert (full,wrong)==(384,1968)
t,s,d,h,chi,q=F(7,5),F(1,2),F(1,5),F(1,2),F(9,10),F(51,50)
z=(t+s)/2; w=t+max(h,2*d); r=w/2
R=max(q,(q-d)/(1-d))
e=max(R,(max(t,R)+max(s,d))/2,d)
G=max(chi,z,d,r,w-r)
assert max(1,e)*max(chi,q,z,d)==F(2091,2000)
assert max(1,e)*G==F(779,800)
```

## 5. Closure audit and next target
MARKED CONTRADICTION: assume P=NP. Fix ordinary polynomial implementations of all relevant fixed PH predicates before parameters vary. MMW's lex stream merge operates on actual N=2^n emitted table bits with short PH queries; the U2188 cap-n median audit addresses conditional O(N) final-only word-RAM synthesis. Neither supplies an original-scale all-input QBF2 controller or a weighted positive-lifetime moment guarantee. Directly generating the assignment table of an arbitrary encoded matrix may require exponential actual volume in M; a succinct source pointer does not count as a table. No near-linear exponent for an arbitrary fixed polynomial decider is implied. END MARKED CONTRADICTION.

The new high mode needs no negative certificate bank and may tolerate superlinear total positive mass. It still pays the global nonmicroscopic reply directory and heavy positive bank and needs a separate exact low mode unless the high contract is used in a different verified trade. Next smallest target: derive actual source-authenticated controller/low-mode coverage (e.g. on U2184 diagnostic families, with the separately required global soundness lift) meeting chi<1/e, (t+sigma)/2<1/e, delta<1/e, and weighted moment w<2/e, where e is independently attained and at least 1; a sufficient replacement for the last is t+max(h_+,2delta)<2/e. The source construction and all actual emissions remain charged. No reason to assume these from qualitative collapse. For high-count streams, removing the global reply directory needs an independent quantifier-order-safe mechanism, not just local YES witnesses.

Barrier audit: ordinary exact gate semantics and checkpoint/tail trading, no established nonrelativizing collapse-to-controller implication. Relativized gates require their own wire/query evaluation and robust reductions. No constructive large useful circuit property established, no natural-proofs bypass, no algebrization bypass. MMW small-oracle upper bounds and Chen et al locality warning remain relevant to direct LSC lower bounds. No ETH/SETH, cryptographic hardness, exact counting, or free oracle/source access. No proof assistant certification. P versus NP OPEN.
