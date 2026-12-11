# Memoized choice replay (MCR-1): separating retained witness size from ephemeral decoding time

Date: December 11, 2026 UTC (December 10 Pacific). Resource track, iteration 9. New scoped derivation, not a P versus NP proof. Independent review and literature priority pending.

## Intake and model

Reviewed root README including its current AIPI-1 and SMA-1 synthesis, time_indexing_scalability_2026-12-10.tex, semantic_acceptance_frontier_2026-12-10.tex, RCA-1 and HOW-1 in this track. Retain the PACD complementary fixed-prefix source C_d in coNTIME(N^d) on an N-bit input; a sound ordinary nondeterministic recognizer of exponent strictly below d-1 misses its own eventual accepting cylinder. The present construction does not rely on hard-circuit assumptions, proof-system transfers, or uncharged advice.

Use HOW-1's fixed ordinary bounded-word RAM, O(log n)-bit words at each fixed polynomial clock, constant branching arity, local updates, polynomial addresses, initially blank work memory, explicit read-only input of encoded formula length n. An exact co-SAT machine has no genuine rejecting branch on a SAT input and has a genuine rejecting branch on each UNSAT input. A timeout is never a genuine rejection. Assume a fixed final co-SAT machine B has a rejecting branch in time n^(beta+o(1)) on every UNSAT formula, beta>=1. The following independent promises concern ONE rejecting branch of a fixed co-SAT machine A on each sufficiently large UNSAT formula. Uniform asymptotic ceilings and a fixed decoder are required. Native time and live native state are charged; s_t=max(1,occupied words) including control and relevant metadata. CM=sum_t s_t<=n^(nu+o(1)), nu>=1. A finite exceptional choice list E (ordinals and choices) and shared decoder index I have sizes n^(h+o(1)), n^(k+o(1)), respectively. On the other events decoder D is deterministic and returns correct legal choices. Maximum charged cold call time <=n^(q+o(1)). All claims below are non-coexistence of explicit resource promises, not universal statements about SAT algorithms.

## 1. Refined HOW: cold decoding time is not a retained witness

The earlier HOW theorem took q*a_j<b at every intermediate stage to absorb the maximum weighted step into the common witness budget. This is sufficient but not necessary.

**Theorem MCR-1A.** With HOW-1's original assumptions including the residual weighted sum Z_E=sum_(e not in E) s_e*c_e <=n^(z+o(1)), necessarily

    beta*max(h,k,nu-1,z-1) >= 1   OR   q >= 1.

Proof. Suppose the strict opposite of both. Choose a fixed rational lambda with max(h,k,nu-1,z-1,0)<lambda<1/beta. Choose fixed large integer d and b=lambda*d>=1, with beta*b<d-1; all estimates permit small fixed positive slack. Set r=max(nu,z). Use the very same weighted shifted-checkpoint construction and full source authentication as HOW-1. At stage j, the actual co-nondeterministic predicate P_j on the entire original input and retained certificate tuple has time exponent a_j, a_0=d. FLMV's quasilinear nondeterministic reduction with virtual padding and local formula bit access [1] yields a virtual F_j of size N^(a_j+o(1)), UNSAT iff P_j is true. A's honest path has weighted CM soft-O(N^(r*a_j)); its largest weighted native step costs soft-O(N^(q*a_j)). With common witness cap N^b, choose weighted replay grid width ceil(N^max(0,r*a_j-b)). The weighted checkpoint lemma in HOW/WCI gives a total native snapshot budget soft-O(N^b) and per-segment weighted time soft-O(N^(max(0,r*a_j-b))+N^(q*a_j)). The index, override dictionary and all earlier witnesses also fit soft-O(N^b) because a_j<=d and h,k<lambda. A local failure verifier selects a segment, restores the charged snapshot, uses the same I and E, checks legal choices, clock and exact endpoint equality, and verifies genuine rejection at the terminal state. Malformed or timed-out replay is a failure. Nondeterministic RAM-to-multitape conversion is quasilinear [1, Thm 3.3]. Thus no-violation is a co-nondeterministic test and the charged exponent satisfies

    a_(j+1) = max(1,b,r*a_j-b,q*a_j).

Unlike descriptions and snapshots, decoder scratch and execution times need not be retained in subsequent witnesses. They are charged in the current verification clock, then discarded. With x=a_j/d in [lambda,1], r*x-lambda <=(r-lambda)*x and r-lambda<1; q*x has q<1. Both terms therefore contract by a fixed positive factor until the cap lambda is reached. The cap is stable. All accumulated existential witnesses remain in a single block, since for each fixed earlier tuple P_j is exactly equivalent to existence of a new witness with no local failure. Choose fixed finite depth J and slack before taking N to infinity; the final co-SAT complement test is reduced explicitly to SAT and the final tuple guessed, followed by guessing B's real rejecting branch. The ordinary nondeterministic admission exponent beta*b<d-1 contradicts PACD. QED.

For example the numerical ceilings beta=2, h=k=.2, q=.6, nu=1.3, z=1.4 pass the old HOW test (1.2) but fail MCR-1A (0.8 and q<1). These are hypothetical joint resource ceilings, not a claimed solver. The same proof applies to WCI with its z=xi+q envelope. This is an improvement in the sufficient condition for refuting joint promises, not a claim that HOW-1 was false.

## 2. Memoized replay by distinct keys

Assume additionally a fixed key extraction rule: at each nonexceptional event, a polylog-time computation on the native state and ordinal returns a key of polylog(n) bits, and D on the formula, I and this key returns the correct choice on the selected honest branch. D has no further dependence on event ordinal, native state, caller state, or prior decoder invocations except what is represented by that key. D is a fresh, deterministic computation with all access costs charged. Constant overhead and polylogarithmic key storage/search factors are allowed. For every contiguous native-step interval of length ell>=1 on the honest branch, the number of DISTINCT nonexceptional keys is bounded by

    K(ell) <= soft-O(n^delta * ell^theta),    delta>=0, 0<=theta<=1.

The bound is uniform in the position and length of the interval. It is not assumed that the same bound holds on malformed proposed certificates; those can time out and fail. The original native CM promise and decoder size, time and exceptional-list ceilings are retained. No Z_E hypothesis is required for the following result.

**Lemma MCR-1B (local batch replay).** Given a complete native snapshot at each endpoint and the shared I,E, the honest replay of an interval of length <=L can be executed with total charged RAM time

    soft-O(L + n^(q+delta) L^theta + snapshot restore/compare + |I|+|E|),

plus charged source/witness handling. Proof: initialize a fresh empty cache per replay interval; use a dictionary keyed by the exact key. At a nonexceptional branch, look up the key. On a miss compute D once and insert its legal result. On a hit retrieve that result. Exactness follows by induction because the decoder is a fixed deterministic function of immutable data and the key. Sorted override dictionary handles exceptional ordinals separately. A deterministic trie or balanced comparison tree gives polylog overhead per operation; only touched cells are allocated/cleared. Every cold evaluation is performed and paid, at most K(L) times on an honest interval. The cache and decoder scratch are not free, but their storage is at most the total charged local time up to polylogs. They are discarded before the next interval and are not part of the native boundary snapshot. A bounded nondeterministic trace verifier can authenticate this deterministic RAM replay (including dictionary operations and decoder executions) by the ordinary quasilinear RAM-to-tape simulation [1]. No persistent cache across universal challenges is assumed. QED.

**Theorem MCR-1C (memoized contraction).** For theta>0, necessarily

    beta * max(0,h,k,nu-1, nu - (1-q-delta)/theta) >= 1.

For theta=0 the necessary condition is beta*max(h,k,nu-1)>=1 OR q+delta>=1.

Proof. Suppose a rational lambda exists with

    max(0,h,k,nu-1)<lambda<1/beta
    q+delta+theta*(nu-lambda)<1.

For theta>0 this is exactly the strict reverse of the claimed exclusion; for theta=0 it is the stated conjunction. Fix d and b=lambda*d>=1 with beta*b<d-1, leaving fixed positive slack. At each stage j use the same local FLMV reduction and honest rejecting branch A of the resulting UNSAT F_j, but choose **unweighted native** checkpoints with interval length L=ceil(N^max(0,nu*a_j-b)). Averaging over the L residue classes of native time indices yields one grid offset with summed native footprint <=CM/L. Add terminal metadata and the implicit initial state, not an uncharged large final snapshot; the last segment checks actual rejection directly. Interior endpoint gaps and initial/terminal gaps are at most L. The snapshot descriptions cost soft-O(N^b) including addresses/control/ordinal, because CM<=N^(nu*a_j+o(1)). Include I and E in that same fixed-exponent budget. This proof uses only unweighted averaging, not weighted-grid claims.

For each proposed tuple, parse it within the charged input and witness budget. A local failure verifier chooses a segment and checks exact native replay using the memoized routine of Lemma 1B; it rejects the proposed certificate for any malformed record, illegal choice, timeout, mismatching state or invalid terminal rejection. On arbitrary bad candidates the bounded deterministic RAM check can have more misses or fail to terminate; an explicit polynomial clock converts that to a local failure, whose trace can be verified nondeterministically. Exact gluing implies that if no local failure exists there is a genuine rejecting branch, even when the chosen I was not generated by the promised construction. No verification of the diversity promise or optimization is needed for soundness. On a true P_j the honest choices and the promised interval diversity guarantee the time ceiling. Thus P_j iff exists new witness P_(j+1), a co-nondeterministic predicate with charged branch time exponent at most

    a_(j+1)=max(1,b,nu*a_j-b,(q+delta)*a_j + theta*max(0,nu*a_j-b)).

No existential response after a universal segment choice is moved ahead of that choice. The local deterministic replay is exact, and its nondeterministic violation simulation is entirely inside the complement of P_(j+1).

Since nu>=1 and a_j>=b, the affine part has nonnegative replay exponent. Write x=a_j/d. In [lambda,1],

    nu*x-lambda <= (nu-lambda)*x,
    (q+delta+theta*nu)*x-theta*lambda
      <= (q+delta+theta*(nu-lambda))*x.

Both coefficients are strictly less than 1. The recurrence is bounded by max(lambda,(1-epsilon)*x) for a fixed epsilon>0, hence reaches lambda in finitely many stages and remains there. All old witness segments, including I and E, remain within the common cap because their initial sizes are at most N^b and the number J of segments is fixed. The maximum decoder scratch and cache are not reused or retained. Fixed small slack in all clocks preserves contraction and the final beta*b<d-1 inequality. As in Theorem 1A the final ordinary nondeterministic admission guesses the full witness tuple, constructs the final local failure SAT formula at explicit length N^(b+o(1)) and guesses B's rejecting branch. The complementary diagonal contradiction is unconditional under the joint resource promises. QED.

## 3. A strict comparison on hypothetical resource ceilings

Take beta=2, nu=1.25, k=.2, h=0, q=.55, delta=0, theta=.5. A native schedule compatible with these numbers has approximately n^1.2 constant-footprint branch events in n^.6 consecutive blocks of n^.6 events each; all events in a block share one distinct key. Count fixed-size counters up to polylog. Any interval intersects at most 2+ell/n^.6 blocks and at most n^.6 blocks overall; for ell up to n^1.2 this is O(1+sqrt(ell)). Suppose cold decoder calls take n^.55 time. The native CM can be <=n^1.25; the cold weighted sum exponent is z=1.75; the number of distinct keys is n^.6, so an explicitly retained per-key table is not within the intended .4d witness cap at stage zero. This is a compatible schedule/cost example only, not a constructed solver or a claim of inherent cold call cost.

HOW numerical factor = 2*max(.2,.55,.25,.75)=1.5. MCR-1A still gives 1.5. MCR-1C gives 2*max(.2,.25,1.25-(1-.55)/.5)=.7. Choose lambda=.4. The normalized recurrence is max(.4,1.25*x-.4,1.175*x-.2), starting at 1. Numerical sequence verified by direct iteration: 1,.975,.945625,.911109375,.870553516,.822900381,.766907948,.701116838,.623812285,.532979434,.426250836,.4. Eleven stages reach the cap; final normalized time 2*.4=.8<1. Choose sufficiently large fixed d to absorb d-1 and clock slack. This illustrates a genuinely stricter numerical test than the previous cold weighted ceilings, not a statement about real SAT machines.

## 4. Hostile counterexamples and exact scope

* Distinct ordinal keys: a fixed bounded-word machine may branch once per native step and use the ordinal as key. Then a segment of ell steps has ell distinct keys, even at constant native footprint. A fresh cache saves no cold calls. The whole sequence may still be compressible by another decoder; this is not a lower bound for all representations.
* Stateful decoder: if the same key can return different choices depending on a hidden caller state, a cache indexed only by that key is unsound. For example a toggling one-bit state returns alternating bits on repeated identical keys. Either include that state in the key or in authenticated native state and charge its evolution, or use a different verifier. A space-efficient Cook-Mertz evaluator does not give the required key consistency automatically.
* For small total key diversity one can guess a dictionary of legal choices without checking that it agrees with D at all, since a genuine native rejecting branch suffices. But its full size (all relevant keys and values) must be charged in the shared existential block. Unbounded distinct keys cannot be treated as free advice. For branch-dependent query schedules, locally guessing arbitrary new values after the universal interval selection would change quantifier structure unless separately authenticated in the shared witness.
* Since the MCR-1C floor contains nu-1, no promise with nu>=2 can be excluded by this recurrence at beta>=1. Neither MCR result removes the native CM floor; the genuine remaining challenge is a model-matched transformation from collapse to joint subcritical branch CM and decoder promises or a different semantic acceptance mechanism. Ordinary diagonalization and memoization alone have not been shown to evade relativization or algebrization.

**Factor pushing an algorithm into a forbidden region:** under the stated joint resource promises on encoded SAT length n, MCR-1A and 1C force a two-block admission on original N-bit fixed-prefix co-source with final nondeterministic time exponent beta*b<d-1; this crossing is proved under those promises without assuming P=NP. No unrestricted SAT resource crossing follows.

## 5. Mandatory Williams audit

* FLMV [1] Thms 3.3 and 3.4 and the proof of the latter give the nondeterministic RAM-to-multitape simulation and on-demand Cook formula bit access with polylog overhead, respectively. Use virtual padding to each fixed time scale and charge accesses to the full input and retained tuple. The final explicit formula is generated and charged. No deterministic quasilinear RAM-to-tape simulation is assumed.
* Buss-Williams [2], Thm 1.1: in the specified classical alternation-trading rules the maximal subpolynomial-space time threshold is 2*cos(pi/7); for positive peak-space exponent s in the domain c>1>s>=0 and c+s<2, Definition 7.11 and Theorem 9.18 give the exact refutation criterion: an ABE-triple (m,v,l) with c*m*s<1 and rho=c*(c+l*s)*v/(c+s)<1. Lemma 7.13 gives (1,c+s-1,1). This iff characterizes the specified derivation system, not all proofs nor the existence of a SAT algorithm. Our path-specific CM and memoized time promises are not a deterministic peak-space bound and cannot be inserted for s. We do not claim to improve the 1.801938 threshold.
* Williams [3], author manuscript Thm 1.1: deterministic or co-nondeterministic Circuit-SAT savings 2^m poly(m^p)/f(m) with superpolynomial f, for m inputs and m^p gates for every fixed p, imply NEXP not subset P/poly; the stronger fixed-exponential-saving hypothesis of Thm 1.2 yields an exponential general circuit lower bound in E^NP. P=NP would meet these algorithmic hypotheses, but the conclusions are compatible with P=NP. The ACC lower bound [4] concerns constant-depth fixed-modulus circuits and is not a general circuit or key-diversity lower bound. Limited nondeterminism results also do not give the required native branch CM plus cache-diversity promises. No transfer of lower bounds for one representation to unrestricted semantic acceptance is used.
* Williams [5] proves space O(sqrt(T log T)) for deterministic multitape time T>=input length; Shalunov [6] proves space O(sqrt(C log C)) for bounded-fan-in C-gate circuit evaluation. Neither asserts this same evaluator runs in near-linear time or has small CM. A time-efficient circuit evaluator can be used as a cold D with its actual cost q; the memoization theorem does not charge only its space. The September 25 one-writable-tape two-fifths-power space preprint [7] allows unrestricted simulation time. Its smaller space exponent cannot replace nu or q. The December 9 fine-grained RAM completeness preprint [8] could preserve input scale in a future transfer but does not yield such cache-diversity or CM promises. No combining separate space and time implementations.
* Williams's 2024 self-improvement [9] concerns stronger quantitative circuit-analysis premises (e.g. Large Circuit SAT with logarithmic variable count relative to gate size); generic polynomial-time SAT does not supply the required fine-grained improvement. Memoization here improves a charged admission rule conditional on local repeated keys; it is not that theorem.

## 6. Resource ledger and next experiment

Source, all previous certificates, I/E, native checkpoints and boundaries are explicitly serialized and charged to N^b at fixed depth; discovery of witnesses is not deterministic preprocessing, only existential guessing is used. Native s_t includes all mutable native state. The local cache and decoder scratch are bounded by the actual local time cap; they can consume up to quadratic CM in that time scale, even with input as read-only. If retained outer witnesses are resident throughout, also charge their length times elapsed time; no simultaneous low-CM claim for the verification or final nondeterministic admission. Key extraction, dictionary access, decoder execution and native boundary restoration and comparison all incur time. Information transferred across replay intervals is exactly the full native checkpoint and shared I/E; within an interval, cached answers are generated from them and native keys, not new independent source information. A supplied circuit is charged by its full encoding and actual evaluator time, not by its number of outputs alone. Uniform machines, polynomial clocks and fixed finite depth are selected before the N limit. No ETH/SETH or probabilistic soundness assumed.

Next experiment: test a stronger per-interval circuit DAG work bound in place of n^q*K(L), exploiting multiple distinct keys that share *actual subcomputations* with immutable arguments. Require a deterministic, authenticated, charged local evaluation schedule and an explicit bound on its union work. To close P vs NP would still require a new native-CM or semantic contraction transfer even if that schedule eliminates every cold decoder penalty. This is not yet proved.

## References
1. Fortnow, Lipton, van Melkebeek, Viglas. Time-Space Lower Bounds for Satisfiability. JACM 2005. https://lance.fortnow.com/papers/files/tst.pdf
2. Buss, Williams. Limits on Alternation-Trading Proofs for Time-Space Lower Bounds. Computational Complexity 2015. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
3. Williams. Improving Exhaustive Search Implies Superpolynomial Lower Bounds. SIAM J Comput 2013. https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf
4. Williams. Nonuniform ACC Circuit Lower Bounds. JACM 2014. https://doi.org/10.1145/2559903
5. Williams. Simulating Time With Square-Root Space. STOC 2025. https://arxiv.org/abs/2502.17779
6. Shalunov. Improved Bounds on the Space Complexity of Circuit Evaluation. CCC 2026. https://doi.org/10.4230/LIPIcs.CCC.2026.3
7. OpenAI. Simulating One-Tape Time in Two-Fifths-Power Space. Sept 25, 2026, preprint. https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026
8. Sibgatullin, Williams. Fine-Grained P-Completeness. ECCC TR26-366, Dec 9, 2026. https://eccc.weizmann.ac.il/report/2026/366/
9. Williams. Self-Improvement for Circuit-Analysis Problems. STOC 2024. https://people.csail.mit.edu/rrw/stoc-self-improvement.pdf
10. Beame, Kornerup. Cumulative Memory Lower Bounds for Randomized and Quantum Computation. ICALP 2023. https://doi.org/10.4230/LIPIcs.ICALP.2023.17 (background; not a transfer of function-specific lower bounds).

Status: scoped new derivations, not independently reviewed. P versus NP remains open.
