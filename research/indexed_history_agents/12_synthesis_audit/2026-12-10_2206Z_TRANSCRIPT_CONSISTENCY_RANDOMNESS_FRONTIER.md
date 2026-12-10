# TCR-1: Transcript-consistent admission and a logarithmic-randomness frontier

December 10, 2026, 22:06 UTC. Synthesis iteration 3. **Status:** unconditional charged simulation of bounded-randomness classical interactive verification, including private coins and multiple noncommunicating provers; unconditional co-source coverage obstruction and conditional deterministic-source obstruction. This is a quantitative, source-matched application of classical bounded-randomness interactive-proof simulation, not a priority claim for IP with logarithmic randomness being NP. P versus NP remains open.

## 1. Source intake and reason for the new direction

Retrieved the current [README](../../../README.md) (observed blob 739ad4516639c04102dba020dbf558436b2a5705), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, confirmed identical to the actual [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md) (9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1), [EPD](2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), and [RMA](2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md) (6769cf41078b5f73faf48ce92db205676c8d7d6b).

Relevant actual reports retrieved this round:
- [IPR](../../time_indexing_agents/06_proof_integration/2026-12-10_2156Z_incidence_paired_refutation_address_barrier.md), blob 7461ae297d7acefc8bf548d737b60e9b28e050e5: incidence checking removes the degree cost but extension-free algebraic refutations can require exponentially many virtual records. Address length must be charged. 
- [WIR](../../time_indexing_agents/03_algebraic_certificates/2026-12-10_2130Z_width_free_relational_resolution.md): conservative ordered extension definitions and incidence checks give exact width-independent extended-resolution admission, not polynomial-record coverage.
- [VSI](../../time_indexing_agents/02_epsilon_contraction/2026-12-10_2130Z_virtual_separator_interpolation.md): under NP=coNP a padded canonical hard table can obstruct even nondeterministic separator summaries. This does not lower-bound all relational proofs.
- [SCM](../../time_indexing_agents/04_resource_barriers/2026-12-10_2144Z_cumulative_memory_shifted_checkpoint.md): averaging checkpoint residues charges actual cumulative memory, not an independent peak-space optimum.
- [PMR](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md): actual ordinary co-source has a locally accessible constant-width tableau; Tseitin pairing examples do not supply general coverage.
- [RTA](../../time_indexing_agents/04_resource_barriers/2026-12-10_2036Z_RAM_sparse_trace_admission.md): sparse advice and sorted RAM execution records permit charged nondeterministic trace checking without assuming deterministic quasilinear RAM simulation.
- [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md) and [TDQ](../09_dependency_fast_forward/2026-12-10_2034Z_TIME_VARYING_DUAL_SEMANTIC_QUOTIENT.md): output-preserving fixed-clock indexing retains E-wide circuit easiness; exact observable quotients avoid irrelevant values only on the proved source class.

Cross-read the actual [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER guarded pivot](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [RCA range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching and reflection](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI requires common-source acquisition, the wrapper has a hereditary-coverage failure, RCA charges actual local state and alternations, and Levin nonhit admission requires genuine coverage before extracting a missing output. AXIOM-LOCAL is present as a source-binding idea in IHD, not a proved universal contraction theorem. This round is a focused integration, not a fresh independent certification of every report in all twelve directories.

RMA-1 permits an arbitrary bounded-error verifier if an entire causal prover strategy has a small explicit representation, with charged evaluation. What if honest provers are computationally unbounded, or even require enormous strategy circuits? For logarithmic verifier randomness, one can avoid that premise entirely. Crucially, independently guessing each successful transcript is UNSOUND with private coins or hidden future public coins. A common causal strategy has to be enforced.

## 2. Charged verifier model

Let x be an ordinary N-bit source, or a validated compact fixed-prefix source descriptor (binary N and prefix code). Fix one uniform verifier V with a public constructible hard clock Q(N) on every seed and every legal interaction, and a public coin cap r(N). Pad unused independent uniform random bits so there are exactly K=2^r equally likely full seeds. Private coins need not be revealed. Use a standard bounded classical message protocol: prover-visible incoming messages and their boundaries, public request/round tags, and own earlier replies determine the prover view. No timing side channel, hidden seed-dependent information, uncharged long-message read, entanglement, or communication between separated provers. Count total communication and message/address processing in Q, including message boundaries and all received bits. Overlong replies and timeouts reject. It is sufficient to use a fixed finite number of classical provers; the usual synchronous or explicitly requested message model suffices. The verifier may be adaptive and use polynomially many rounds. No bound is placed on prover computation, total strategy representation, or its construction.

On a YES source some strategy achieves acceptance probability at least 2/3; on a NO source every strategy achieves at most 1/3. The gap can be promised. Define exact admission A(x) to mean that a common strategy achieves probability at least 1/2. It accepts every YES and rejects every NO. Classical randomized strategies are mixtures of deterministic strategies (fix the entire random tapes of all provers), so the maximum is attained by deterministic strategies in this finite clocked game. This is statistical, not computational, soundness.

## 3. TCR-1A: exact nondeterministic simulation with no strategy-size premise

**Theorem.** On the ordinary fixed-tape sequential model, A is decidable nondeterministically in time

    O((M + 2^r (Q+r+1)) (1+r+log(Q+M+2))^O(1)),

where M is the actual one-time source handling cost, including any initial scan to obtain N and validate a compact prefix. In particular for r=O(log N), Q=N^O(1), and M=soft-O(N), the bound is soft-O(N+2^r(Q+1)). For a verifier receiving a compact descriptor directly the N term is replaced by its polylogarithmic setup cost, before the external scan. The exponent is uniform for a fixed verifier and constructible bounds. This does not require a succinct strategy circuit or an honest prover that runs efficiently.

**Proof.** Enumerate all seeds in their canonical binary order. For each seed, simulate the actual verifier with exactly that seed, nondeterministically supplying each response as needed. Record the result and each prover's local conversation, not the hidden seed. Enforce the actual verifier's message and clock semantics on every branch. Count accepting seeds exactly, compare twice the count with K, and reject if below threshold. Read-only source heads can be reset after each invocation in O(Q+1) moves because they travel at most Q positions from their fixed start. The original explicit input is not recopied per seed. Reset only touched scratch and counters. Use a fixed compact descriptor when specified. The total communication over all invocations is O(KQ); all generated bits and seed enumeration cost O(K(Q+r+1)) up to logs. 

It remains to test that the guessed conversations are realizable by one fixed strategy per prover. Encode each local transcript as a finite token string, including incoming-message bits and delimiters and outgoing-message bits and delimiters. Use disjoint token types; order all outgoing-bit and outgoing-end tokens contiguously in the finite alphabet. Include the explicit request tags that the prover sees. Termination at a completed message is allowed; an overlong or partially delivered message is normalized to a bounded canonical legal response, or rejection. A disagreement in response length is a disagreement at an outgoing-end token. When public messages differ, strategies may legitimately differ. The local conversation includes previous own replies so the causal view is well defined even within a response.

Sort the local transcripts lexicographically, separately by prover. For every pair of adjacent records, find the first differing token if both records have one. Reject if both are distinct outgoing tokens at this first difference. A strict prefix that ends at a valid message boundary is not itself a conflict.

Why adjacency suffices: for any common history prefix h at an outgoing decision, all records beginning with h form a contiguous interval of the sorted order. If at least two distinct outgoing next tokens occur, their next-token groups are consecutive within the outgoing-token block. Some adjacent pair across these groups has exactly h as its common prefix and differs at those outgoing tokens. Thus every inconsistent reply is detected. Conversely such an adjacent pair explicitly specifies two different replies to the identical local history. For adaptive protocols the explicit request tag fixes when it is a prover decision; a verifier-controlled halt or different request is not an outgoing decision disagreement. 

If no inconsistency is found, define the prover's deterministic strategy on every reached local view by the common recorded response, and arbitrarily elsewhere. This is a finite mathematical extension, not an efficient construction requirement. Induct along each seed's actual execution: the reconstructed strategy yields exactly its guessed transcript, since the true verifier with that seed is deterministic given replies. This proves soundness even for malicious guessed transcripts and even if a prover cannot see the verifier's current private random string. Completeness follows by guessing the transcripts of a successful deterministic strategy. Multiple noncommunicating classical provers are handled by projection to each prover's own view and the same per-prover consistency argument.

For time accounting, multitape merge sorting variable-length, self-delimiting transcript records costs near-linear time in their total encoded length times the logarithm of the record count. More explicitly, comparing front records and rewinding the losing prefix costs at most a constant times the length of the emitted winner plus delimiters (a strict-prefix winner is handled likewise); each merge pass therefore costs linear total record length up to counters and headers, rather than max length times every comparison. There are O(log(K+1)) passes for a fixed number of provers. A final adjacent-record scan rereads each record at most twice, with the same bound. Source parsing, all tape copying, resetting, accepting-seed counter arithmetic and fixed verifier simulation overhead fit the displayed bound. There is no quadratic factor in the number of rounds, no guessing a separate prover program for each coin seed, and no uncharged dictionary lookup. QED.

The classical implication 'logarithmic randomness gives NP' is known [1]. Here the time exponent, source scan, private-coin consistency and common-source diagonal consequence are explicit. This is not a new characterization of IP.

**PCP variant.** A PCP uses one immutable proof string, not a prover who can adapt its response to previous queries. Instead of conversation consistency, record every (proof address, answer bit) from every seed, sort by address, and check that equal addresses have equal answers. All queried addresses and answers are charged in Q. The resulting finite partial map extends to an arbitrary complete proof, even if its declared length is enormous; check actual address ranges and all length metadata. For random-access proof reading, no explicit proof-length B is required in the admission bound. This is not the same as treating every queried bit as independent.

**Bounded-word RAM variant.** For the ordinary RAM verifier of RTA with word/address width polylog(N), hard native clock Q, explicit shared read-only source, and all proof/prover communication charged, guess each native execution trace and verify chronological control plus memory consistency by sorting scratch accesses by (seed, address, time) and source accesses against the genuine source once. Include any static advice as genuine charged data, not an oracle. The joint consistency scan for the prover responses is then performed on the recorded local conversations as above. The correct deterministic trace exists for each fixed seed and response sequence and is unique up to padding; bad traces fail verification. For logarithmic r, the total nondeterministic ordinary tape time is soft-O(N+2^r(Q+1)), with the polylog-word costs included. This uses RTA's sorted trace method, not a claim of an efficient deterministic RAM-to-tape simulation. A virtual input needs a trusted charged generator or one shared explicit table.

## 4. The co-source diagonal frontier (no collapse assumption)

Fix d>=3 and the actual PACD C_d: the complement of a clocked nondeterministic simulator which, on a valid code prefix p and total input length N, accepts if one branch of machine M_p on the entire x accepts within N^(d-1) simulated steps. Malformed codes reject for C_d, and common-tape overhead gives C_d in coNTIME(O(N^d)). For compact instances restrict to x=p followed by zeros; parse and validate this family once, and reject outside it in an admission restricted to that family. All fixed prefix codes eventually fit. If V is only defined on compact inputs, use precisely that restricted domain, not a claim of density on arbitrary suffixes.

**Theorem TCR-1B.** Let V be any fixed uniform gap-sound protocol as above, sound on every negative C_d input in its declared domain, with

    r <= lambda log_2 N + O(log log N),
    Q <= N^(q+o(1)),
    lambda,q >= 0 fixed.

If lambda+q < d-1, a fixed accepting diagonal prefix is missed by gap completeness at every sufficiently large N. In the explicit-input domain the entire corresponding positive-density cylinder is missed. For compact-only admission, the zero-suffix family of the prefix is missed, not necessarily its cylinder.

Proof. Fix positive rational upper caps with strict slack so all uniform clocks are explicit. TCR-1A gives a sound nondeterministic admission with time N^(max(1,lambda+q)+o(1)). Compile it to the fixed common-tape model with its actual overhead. The strict gap absorbs polylogs and constants. Take its own code p*. On the cylinder (or on its compact member), C_d(x)=1-A(x) once the clock dominates every admission branch. Soundness forces A(x)=0 and C_d(x)=1. Any complete proof would yield A=1. The count of cylinder inputs is 2^(N-|p*|), hence their explicit-domain density is fixed positive. QED.

This holds even when the honest prover is unbounded, the strategy is enormous, and interaction has arbitrarily many clock-bounded rounds. A PCP with arbitrarily long proof is also covered via the address-consistency rule. For an effective externally sound portfolio use EPD's common prefix and clocked enumeration; each fixed member with a strict gap is missed eventually, with member-dependent threshold. For a single possibly unsound protocol in the explicit domain, on the admission's own cylinder C_d=1-A regardless of soundness, so a correctly aligned 2/3 versus 1/3 gap on 1-o(1) of all explicit inputs at infinitely many lengths is impossible at the same subcritical exponent. One-sided global soundness is needed for the stronger assertion that this cylinder is entirely accepting.

At d=3 the necessary condition for universal gap coverage is lambda+q>=2, independent of index description size and independent of P=NP. Thus polylog verification with, for example, (1+o(1))log N verifier coins cannot cover all eventual accepting compact prefixes of C_3. This is an unconditional obstruction, not a contradiction in the current theory. The converse resource endpoint is unsurprising: an ordinary nondeterministic admission can be viewed as a zero-randomness interactive verifier taking its actual branch time, with the prover supplying branch choices. Randomness and verifier time trade off; low randomness alone is not a speedup.

### Deterministic IHD source

For D_d, use the same exact NP admission and the single uniform unary-clock slowdown under P=NP. If c is an explicit, model-matched SAT exponent and quasilinear Cook-Levin is applicable, the compact-source time exponent is

    max(1,c*(lambda+q))

with fixed positive slack chosen after c is fixed. The outer scan is outside the compact reduction; the simulated nondeterministic verifier receives only the binary descriptor. For explicit sources use c*max(1,lambda+q). Otherwise replace c by the fixed unary-clock conversion exponent. Soundness and self-prefix negation exclude coverage when the corresponding exponent is strictly below d-1. This is one slowdown, without a compact prover-strategy hypothesis; it does not contradict P=NP alone.

## 5. Relation to RMA-1, FCIC-1, RIDC-1, and the attempted closing step

For polynomial-length randomness r=N^(tau+o(1)), exhaustive coin enumeration is generally superpolynomial and TCR-1 does not replace RMA-1. If a charged finite causal strategy of length B=N^b and complete verification cost Q=N^q exists, RMA-1 gives a two-block predicate with exponent max(b,q+tau,2tau), and PACD then charges one co-nondeterministic slowdown under NP=coNP. For logarithmic randomness, TCR-1 removes the need for any small strategy and needs no collapse for C_d. If both bounds apply, use the cheaper actual implementation; do not take each one's best time and workspace separately.

A sufficient new *conditional* closing contract is: under NP=coNP, for C_3 there exists a fixed statistically gap-sound classical protocol, including an arbitrary prover, with lambda+q<2 that covers each eventual accepting compact prefix infinitely often. This would contradict TCR-1B and give NP!=coNP, hence P!=NP. Under P=NP the D_3 counterpart has c*(lambda+q)<2. Unlike FCIC/RIDC this contract does not reconstruct values, and it does not assume a short strategy. But the co-source contract is already impossible without assumptions, by TCR-1B, so it must be derived FROM the hypothesized collapse to obtain a proof. Simply proposing such a protocol unconditionally is a refuted claim, not a successful compression conjecture. General RMA with superlogarithmic randomness still has an open coverage condition.

**Attempt to derive this via PCPs: fails at the original scale.** Under NP=coNP, a fixed unary-clock conversion gives a nondeterministic decider for the co-source of time at most N^(gamma*d+o(1)) on explicit inputs (possibly better for a particular source, but not guaranteed). Under the compact descriptor the logical clock is still N^d, even though the descriptor is O(log N). Ben-Sasson–Sudan quasilinear PCPs [2, Thm 2.2] use log(t)+O(log log(t)) random bits for nondeterministic time t; subsequent efficient-verifier results distinguish PCPs of proximity, proof access, and exact language verification. Even granting an efficiently generated exact PCP with that randomness and polylog(N) verification on the compact descriptor, the generic converted budget is lambda=gamma*d, not below d-1. This is a guarantee, not a lower bound on every PCP; obtaining a smaller exponent is precisely the missing transfer. A PCP for an accepting branch of U_d has the wrong polarity for C_d. A PCP of proximity to a different satisfiable source cannot replace exact source-binding. Constant proof-query count does not reduce the number of random seeds. Classical private/public conversion or round reduction [3,4] is not a randomness exponent contraction; the constant-factor changes and verifier overhead also need to be charged.

IPR/WIR provide exact algebraic/relational checking of virtual proof lines with potentially many indispensable records. A single bad record can be rare. Applying a PCP/gap amplifier to a complete expanded verification computation pays that computation's size; applying one directly to the succinct relation requires an additional theorem with explicit randomness and verifier costs. Extension-free exponential record lower bounds do not apply automatically to WIR's conservative extension format. No general nonrelativizing short proof or source-bound gap amplifier follows from these facts.

Next target: derive an original-scale, source-bound PCP or interactive proof of *universal rejection* with an independently justified decrease of lambda+q under the collapse assumption, or, for superlogarithmic r, a compressed causal strategy with RMA's retained epsilon. A candidate improvement should identify the true source language, the actual verifier time, seed length, and any strategy cost, not just the proof's output size. E-wide output compression remains blocked by FCIC-SU. Relational certificates are worth pursuing, but their gap soundness and coverage are still distinct.

## 6. Hostile controls, resource ledger, and finite check

Private-bit guessing: V tosses a hidden fair bit s, receives one bit b without revealing s, and accepts iff b=s. Independent per-seed transcripts all accept; no real prover exceeds acceptance 1/2. The two transcripts have identical prior views but different outgoing tokens, so TCR rejects the inconsistent witness. For a PCP, asking the same address on different seeds and requiring opposite bits gives the analogous counterexample. For public coins, future unreleased coins likewise cannot determine earlier responses. For multiple provers, checking the full global conversation instead of each local view would incorrectly permit communication. No quantum-entangled prover simulation is claimed.

Finite control performed in Python: for four equally likely seeds, exhaust all 256 binary verifier message tables for a private-coin two-reply game, and all 256 candidate response families per table; compare adjacent-token consistency against enumeration of all deterministic causal strategies. Repeat for two separated provers each receiving a one-bit query. 65,536 candidates in each model, zero mismatches. This tests the consistency combinatorics, not the machine-time asymptotics or the general coverage contract. Reproduce:

~~~python
from itertools import product
V0,V1,VE,P0,P1,PE=range(6)
P={P0,P1,PE}
def consistent(ts):
    ts=sorted(ts)
    for a,b in zip(ts,ts[1:]):
        for x,y in zip(a,b):
            if x!=y:
                if x in P and y in P: return False
                break
    return True
pairs=list(product(range(2),repeat=2))
choices=list(product(pairs,repeat=4))
single=multi=0
for bits in product(range(2),repeat=8):
    expected={tuple((a,f[bits[2*s+a]]) for s in range(4))
              for a in range(2) for f in pairs}
    actual=set()
    for answers in choices:
        ts=[(P0+a,PE,V0+bits[2*s+a],VE,P0+b,PE)
            for s,(a,b) in enumerate(answers)]
        if consistent(ts): actual.add(answers)
    assert actual==expected
    single+=len(choices)
for bits in product(range(2),repeat=8):
    expected={tuple((f[bits[2*s]],g[bits[2*s+1]]) for s in range(4))
              for f in pairs for g in pairs}
    actual=set()
    for answers in choices:
        t1=[(V0+bits[2*s],VE,P0+a,PE)
            for s,(a,b) in enumerate(answers)]
        t2=[(V0+bits[2*s+1],VE,P0+b,PE)
            for s,(a,b) in enumerate(answers)]
        if consistent(t1) and consistent(t2): actual.add(answers)
    assert actual==expected
    multi+=len(choices)
print(single,multi)  # 65536 65536
~~~

The explicit nondeterministic simulation stores at most soft-O(N+K(Q+r+1)) bits in the bounded-log-randomness regime, counting generated transcript data and scratch. Its same-run time is of this same order, so a loose joint bit-CM upper bound is the square of that scale times polylogs, not a small-space guarantee. A retained B-bit table over R steps contributes at least BR in the repository's charged-residency convention. Cross-seed causal consistency is a real information-transfer obligation; the private-bit example disproves independent seed transcripts, but gives no unconditional polynomial-exponent information lower bound for arbitrary source-aware verifiers. The deterministic verification portion, with all guessed bits explicitly supplied, has ordinary bounded-fan-in circuit simulation of size O(t log t) for time t in the fixed-tape model. This is a circuit for checking a transcript certificate, not for constructing it, solving the original co-source or evaluating all strategy responses. All circuit encodings, gate operations and CM costs remain charged. No mandatory transfer from restricted resource bounds to arbitrary SAT algorithms is established.

## 7. Mandatory Williams audit and model-matched composition

**Alternation trading.** Williams's subpolynomial-space SAT exclusion holds for each fixed c<2 cos(pi/7) on the specified random-access model. Buss–Williams [5] prove that this endpoint is the ceiling for their formal R0–R2 framework, not an upper bound on actual SAT hardness or an achievable SAT algorithm. For fixed 1<c<2, 0<s<1, c+s<2, the positive-space master characterization (Theorem 9.18) is a refutation iff an ABE-achievable triple (mu,nu,l) satisfies c*mu*s<1 and rho=c(c+l*s)nu/(c+s)<1. Seed (1,c+s-1,1). In the max composition of Lemma 7.23 set

    mu'=max(mu1,rho1*mu2),
    1/nu'=1/((c+s)*mu1)+1/(rho1*nu2),
    l'=l2+1.

Use the actual subsumption and domain rules. Checked Lemma 7.23 and Theorem 9.18 against the full primary manuscript. This fixed-parameter calculation is not valid for arbitrary large c; neither the earlier 29/50 local slope certificate nor the ceiling extrapolates to c=infinity. TCR is a nondeterministic admission for a clocked co-source, not a simultaneous deterministic SAT time-space simulation. No new master-theorem crossing is obtained. SCM shifted checkpoints can exploit the actual CM of a specific deterministic run, but the time/space of the collapse decider or a gap-amplified verifier is not thereby constrained.

**Algorithms to circuit lower bounds.** Williams [6, Thm 1.1] assumes Circuit-SAT on v variables and v^k gates, for every fixed k, in (co-non)deterministic time 2^v poly(v^k)/s(v) for a superpolynomial savings s, and concludes NEXP not subset P/poly. Thm 1.2 assumes fixed exponential savings 2^((1-delta)v) poly(gate count), and yields a language in E^NP with exponential-size circuit lower bound in the stated nonuniform sense. Under P=NP general Circuit-SAT has polynomial time in explicit encoded gate-list length (Tseitin reduction with charged encoding), so both algorithm premises hold, and E^NP=E by simulating the charged NP queries in exponential time. But P=NP does not imply NEXP subset P/poly; there is no contradiction without an additional circuit upper bound, which FCIC-SU identifies as a serious premise. The unconditional ACC result [7] is NEXP not subset polynomial-size ACC (constant-depth fixed-modulus unbounded fan-in Boolean circuits); stronger restricted results do not convert to general circuits. TCR/RMA strategy decoders and transcript checkers are unrestricted circuits; no ACC containment is given. Even if a checker is ACC, its size can be N^q on O(log N) seed bits, exponential rather than polynomial in that seed length. Applying polynomial-size-in-v SAT savings at v=O(log N) without checking the size regime is invalid. Likewise a sublinear-in-log-N savings in the exponent only affects subpolynomial factors at the original N scale, and cannot erase a fixed positive exponent margin. Williams's 2024 circuit-analysis self-improvement [8] has explicit size/time premises, not a general consequence of arbitrary polynomial SAT. The logarithmic-randomness exhaustive simulation is not a new faster general Circuit-SAT algorithm.

**Square-root space.** Williams STOC 2025 [9] gives O(sqrt(t log t)) space for deterministic multitape time t>=input length. Shalunov CCC 2026 [10] directly gives O(sqrt(C log C)) space for evaluating explicit bounded-fan-in C-gate circuits, and discusses the separate quasilinear-time tape/circuit conversions. Neither says the same space-saving algorithm runs in the original time, nor do they apply directly to a nondeterministic strategy guess. Fixing the transcript certificate makes its checker deterministic; the space theorem can then lower the checker's workspace with separately charged read-only transcript access, but not its time exponent or transcript-description length. It cannot be substituted into SCM's CM sum unless the same execution also meets the time/footprint budgets. Repeated application to the same time bound does not create geometric retained-epsilon contraction. Sibgatullin–Williams, Dec 9 2026 [11], treats fine-grained P-completeness on RAMs and quasilinear reductions; no generic deterministic quasilinear RAM-to-tape simulation or general SAT exponent bound follows. RTA's nondeterministic trace method is the model-matched substitute used here.

**Barrier audit.** Transcript consistency, exhaustive coins, and the diagonal itself are essentially relativizing if an appropriate oracle machine model and matching simulation are supplied. They do not circumvent Baker–Gill–Solovay or the algebrization barrier. A successful contraction would need a specific ordinary-computation property, and mere algebraic encoding is insufficient. No natural-proof claim (constructivity, largeness, and usefulness must be established in the appropriate circuit regime), no ETH/SETH, no cryptographic soundness, no free uniformity or uncharged oracle advice. The new theorem eliminates one tempting shortcut; it does not supply the required nonrelativizing closing property.

## Primary references

1. Interactive proof systems with polynomially bounded strategies, Structure in Complexity Theory, 1992. https://doi.org/10.1109/SCT.1992.215403 (classical logarithmic-coin NP characterization).
2. Ben-Sasson and Sudan, Simple PCPs with poly-log rate and query complexity, SIAM J Comput 2008, Thm 2.2. https://people.csail.mit.edu/madhu/papers/2005/rspcpp-full.pdf ; Ben-Sasson, Goldreich, Harsha, Sudan and Vadhan, Short PCPs verifiable in polylogarithmic time, CCC 2005. https://salil.seas.harvard.edu/publications/short-pcps-verifiable-polylogarithmic-time
3. Goldwasser and Sipser, Private coins versus public coins in interactive proof systems, STOC 1986. https://www.cs.toronto.edu/tss/files/papers/goldwasser-Sipser.pdf
4. Leshkowitz, Round Complexity Versus Randomness Complexity in Interactive Proofs, Theory of Computing 2022. https://doi.org/10.4086/toc.2022.v018a013
5. Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity 2015, Lemma 7.23, Thms 5.5, 9.18. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
6. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, SIAM J Comput 2013, Thms 1.1–1.2. https://doi.org/10.1137/10080703X ; https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf
7. Williams, Nonuniform ACC Circuit Lower Bounds, JACM 2014. https://doi.org/10.1145/2559903
8. Williams, Self-Improvement for Circuit-Analysis Problems, STOC 2024. https://doi.org/10.1145/3618260.3649723
9. Williams, Simulating Time With Square-Root Space, STOC 2025. https://arxiv.org/abs/2502.17779
10. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026. https://doi.org/10.4230/LIPIcs.CCC.2026.3
11. Sibgatullin and Williams, Fine-Grained P-Completeness, ECCC TR26-366, 9 December 2026. https://eccc.weizmann.ac.il/report/2026/366/

Analytical Markdown manuscript with reproducible finite control; no PDF compilation requested for this note. Independent mathematical review remains pending. **P versus NP remains open.**
