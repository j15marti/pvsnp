# Prefix-learnable family escape (PLE-1): a hostile control for low-threshold streaming magnification

**2026-12-10, magnification/witnesses track, iteration 2.** Unconditional model-matched escape theorem, a YES-only hardness equivalence, and an explicit obstruction to static prefix lists. These results rule out the proposed public block-permutation experiment as a route to a superpolylogarithmic lower bound on its own YES family. They do not prove a separation or establish priority over learning/streaming literature.

## 1. Sources and model

Reviewed the current [README](../../../README.md) (blob 9700c7e96aed4e1ff681c33860e03ba47382be32), [time-indexing manuscript](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), [streaming section](../../../latex/proof_frontier_2026-12-09/03_streaming.tex) (c64c8d181123628e2407ac99c5205beedb56fae6), [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), and the preceding [PSE-1](2026-12-10_periodic_splice_entropy_cm.md) (1ec8198471c0778decd800a966d44256fdccc5d0). PACD and EPD use sound partial classifiers; below the corresponding object is a sound *fast-on-a-subfamily* streaming recognizer, with an exact fallback.

Let N=2^n, s=n^2 (or more generally n<=s=2^{o(n)} with a polynomial-in-s+n computable cap), and L=Theta((s+n)log(s+n)) the padded code length for fan-in-two Boolean circuits of at most s gates. A promised-correct self-delimiting length header is charged. The input head moves only right or stays still; one two-way ordinary work tape, fixed finite alphabet and program, no free time clock, advice, random access, or output storage. Peak space is visited footprint; CM is the sum of max(1,footprint) before actual transitions. Any multitape procedure below with polynomial-in-s+n space can be simulated by scans of a one-tape encoding, increasing time and CM by polynomial factors in s+n. Gate counts and actual evaluation costs are distinguished.

The established McKay–Murray–Williams streaming reduction [1] and the repository's exact prefix-maintenance proof give under P=NP a uniform algorithm with N poly(s+n) time, poly(s+n) space and N poly(s+n) CM. Unconditionally, the same prefix maintenance is possible with poly(s+n) space and exponential update time by enumerating all circuit codes and all addresses. We use that slow but terminating algorithm as a fallback. No complexity collapse is needed for PLE-1.

## 2. A fast path with a fully exact fallback

**Definition (prefix-list admission).** A fixed ordinary algorithm Learn, with a fixed polynomial budget in s+n, receives the first r=r(n) bits of a table, where r is positive, computable and at most poly(s+n) and N. It outputs at most poly(s+n) circuit descriptions with at most s gates each. For a specified family F_n of YES tables, require that on every x in F_n, at least one of those circuits computes the whole x. There need not be a unique candidate. Learn is total on all prefixes; syntax, cap and agreement with the initial r bits are checked, deleting invalid candidates. The exponent and constants are fixed independently of n; the family itself need not be decidable.

**Theorem PLE-1A.** For every such Learn there is a fixed exact MCSP[s] decider D on the length-informed one-way input, one-work-tape model with:

* unconditional peak space poly(s+n) on **every** input;
* time N poly(s+n) and CM N poly(s+n) on **every** x in F_n;
* termination and correct YES/NO on every other well-formed input, with no near-linear time promise there.

Proof. Read and store the first r bits. Run Learn; check all candidates and discard those not agreeing with this prefix. If no candidate remains, initialize the exhaustive prefix-maintenance algorithm and feed the stored prefix to it internally, charging all work; then resume the physical stream. The prefix buffer is polynomial in s+n.

Otherwise keep the valid, surviving candidate list, which is polynomial in s+n. At each subsequent input bit, evaluate every remaining circuit at the current n-bit address, delete those disagreeing with the newly read bit, and keep one pre-update survivor until it is known that at least one candidate remains. All evaluations, scanning, address increment and storage cost poly(s+n). If the list survives to the end, return YES: a verified ordinary circuit of at most s gates computes the whole table.

If the list first becomes empty at position t (1-based), choose any pre-update survivor C. It matches the actual prefix of length t-1 by induction. Pause the physical input. Initialize exhaustive prefix maintenance and internally replay C(0),...,C(t-2), followed by the actual new bit at t. This exactly reproduces the already consumed prefix; **no original-input reread** is used. If the fallback reports DEAD, reject (or consume the remainder in a DEAD state); otherwise resume it on the physical suffix. The fallback has polynomial-in-s+n space, including its counters and the retained C. It terminates, and computes the exact decision. The one-way input head can remain stationary during internally generated replay. On F_n, a globally correct candidate survives every step, so the expensive fallback is never called. Initialization, evaluation and tape scans therefore give the stated time and CM. Peak visited footprint is polynomial even on fallback runs, since all buffers and scans can be confined to a reusable bounded interval; no elapsed-time counter is needed. QED.

This is stronger than the observation in PSE-1 that a periodicity recognizer is easy: D is an exact MCSP decider on *all* inputs, not a promise-only algorithm. No lower bound on MCSP that uses exclusively the admitted YES family can exclude every near-linear polylogarithmic envelope. The construction also works for a finite fixed union of prefix-list families by reading the longest required initial prefix, running all learners on their respective prefixes, and filtering against the entire stored prefix. Each learner's actual resource exponent is charged; no unbounded portfolio is invoked.

**Corollary PLE-1B (hitting-set obstruction).** Let F_n be prefix-list admitted as above and suppose s log(s+n)=o(N). Then F_n cannot be the locally simple hitting set in the repository's time-sensitive hitting conjecture, even if the generator itself has an enormous seed domain.

Proof. Use only the fast path, treating an empty list as REJECT and a nonempty list at EOF as ACCEPT. It decides a set Z_n with F_n subset Z_n subset MCSP[s] in N poly(s+n) time on all inputs and polynomial space. Its complement accepts every NO instance, hence at least half of all tables for large n by circuit counting; it rejects every F_n member. Since s=2^{o(n)}, its time is N^{1+o(1)}, below the literal N^1.01 budget for sufficiently large n. Therefore it violates the proposed hitting property. QED.

This is a necessary condition on a candidate local PRG/hitting family. It does not rule out generators whose seed recovery/listing is computationally difficult, nor does it make the whole MCSP language easy.

## 3. The public block-permutation experiment fails

Take k=2^m=Theta(s log s) as in PSE-1, with k dividing N. For each block j define a permutation pi_(n,j) of {0,...,k-1}, and set

    X(P)[jk+i] = P[pi_(n,j)(i)],  0<=i<k,

for arbitrary k-bit P. Suppose the permutation values are uniformly evaluable in poly(s+n) ordinary time (all parameters charged), and the resulting table has an at-most-s-gate circuit for every P. For PSE-1's original family the latter follows from Shannon–Lupanov; it must be justified separately for nontrivial permutations.

In the first block, P is recovered by scanning k positions, evaluating pi_(n,0)(i), and writing the received bit into the corresponding position of a k-bit buffer. Sequential tape scans cost poly(s+n), not a free random-access lookup. Hence one can reconstruct every later bit in poly(s+n) time from P and its public address. This works even if no efficient circuit *synthesizer* for X(P) is known: use the reconstructed P plus the fixed generator as the surviving prefix representation. The proof of PLE-1A needs only a known sound YES generator and exact bit evaluation; validity of the generator for the family is a mathematical hypothesis, not a per-input uncharged search. If a mismatch occurs, replay that generated prefix into exhaustive maintenance. On all tables matching the recovered generator accept; on others use the exact fallback. The complement of the pure generator-matching fast path is also a dense fast language missing the whole permuted family.

Thus every *public, efficiently indexable* block permutation of this type is defeated by an exact MCSP decider that is fast on the whole family. The PSE-1 information lower bound Omega(N s log s) survives but cannot be amplified beyond all N poly(s+n) bounds on these YES inputs alone, even by an ordinary-machine time-sensitive argument. An expensive-to-evaluate permutation does not automatically help: the local small-circuit guarantee and cost of uniform index generation must still be established. Unknown permutation parameters that cannot be recovered from the initial block require a different analysis.

## 4. Localize the actual hard inputs: YES-only budget equivalence

Define T_D^+(N), CM_D^+(N) as the maxima over MCSP[s] YES tables at length N, for a fixed total exact decider D. These are not averaged costs.

**Theorem PLE-1C.** In the stated one-work-tape streaming model with s=n^2, the following are equivalent for each resource R separately (R=time or R=CM):

(i) Some fixed exact decider satisfies R_D(N)=O(N n^K) for some fixed K on all well-formed inputs.

(ii) Some fixed exact decider satisfies R_D^+(N)=O(N n^K) for some fixed K on YES inputs alone.

Proof. (i) implies (ii). For the converse, choose a larger integer K and a fixed multiplicative constant so that the known YES bound holds for all n beyond finitely many exceptions. Hardwire a finite lookup procedure for the exceptional n (finite fixed cost; alternatively use a larger finite clock). On all other n, simulate D with a literal budget U=N n^K in the resource in question, aborting and returning NO when the next simulated transition would exceed U. This is sound: all genuine YES inputs finish within the bound and D is exact. NO inputs either finish with NO or time out.

The clock must not use uncharged random access. On one work tape encode each simulated work cell by a block of O(log U+1)=O(n) physical cells, with finite symbols and a visited flag. Carry the O(n)-bit clock in the currently scanned block; on a simulated head move transfer it to the neighboring block using bounded local shuttles in O(n^2) actual transitions. Store and update a footprint counter for visited simulated cells (the visited interval is contiguous, or use the per-block flag), and for CM increment the accumulated charge by max(1,w) before each simulated transition. All integers up to U and a possible overflow fit O(n) bits; any w reached before a budget violation is at most U+1. The input head makes exactly the simulated one-way reads/moves, pausing for bookkeeping. Setup and budget computation are polynomial in n because the binary representation of U has O(n) bits. The simulation's visited footprint is O(n(w+1)+poly(n)) at a step with simulated footprint w, and its transition count per step is poly(n). The abort procedure is charged. For R=time, the simulated transition count is at most U and total ordinary time is U poly(n). For R=CM, since each simulated step has baseline at least one, sum of actual footprints over its poly(n) overhead transitions is at most U poly(n); initialization also fits. To check a would-be first excess before running it, no large extra simulated region is needed. This gives (i) with a possibly larger fixed K. QED.

Consequently the missing magnification target can be stated entirely on easy tables:

    For every fixed total exact decider D and every fixed K,
    sup over YES x of CM_D(x)/(N n^K) is unbounded as n grows.

Equivalently use time. Excluding every fixed polylogarithmic factor on YES alone is neither a stronger assumption nor a weaker assumption than the corresponding all-input exclusion (at the level of existence of algorithms with some fixed exponent). This avoids spending effort on a NO-only distribution, and exposes why PLE-1A matters. A lower bound solely on one fixed public, recoverable subfamily of YES tables cannot prove that target.

**Important quantifier:** this theorem does not assert one universal YES input family on which all algorithms are slow. The adversarial YES input may depend on D, K and n. It also does not equate the time and CM targets with each other.

## 5. A static prefix list cannot cover all easy tables

At s=n^2, every point function delta_a(x)=1 iff x=a has O(n) Boolean gates. For a fixed prefix of r=poly(n) lexicographically ordered addresses, all point functions supported at any of the N-r remaining addresses agree on the all-zero prefix; the identically zero function also agrees. They are distinct entire tables. Any static list of complete circuit hypotheses covering all YES tables on that prefix needs at least N-r+1 entries, far above poly(n).

This refutes universal static prefix-list learning, not efficient incremental prefix maintenance. Point functions themselves are readily handled online by storing the position of the first one and rejecting the point-family hypothesis on a second one. The right target is therefore the **computational difficulty of adaptive hypothesis maintenance**, rather than seed count or static prefix ambiguity.

Hirahara's randomized NP-hardness of partial MCSP [3] concerns arbitrary partial truth tables, not lexicographic prefixes compressed by a current circuit. In particular it gives no deterministic hardness reduction at the required original scale, and no lower bound against all exact ordinary streaming deciders. Ren–Williams [4] proves near-maximum hardness for E with promise-MA queries and one advice bit; neither that advice nor the oracle is available as free state here. The easy-witness lemma with a uniform fixed circuit-size exponent across NP languages [5] is not implied by P=NP. The Williams square-root-space simulation [6] does not give an online efficient prefix updater. These checks prevent using an incompatible hardness result as an uncharged transfer.

## 6. Next experiment and barrier audit

The target remains an ordinary-machine lower bound for the low-threshold problem, ideally exposing a sequence of prefix extensions requiring computationally expensive representation changes even when every complete table is easy. The precise challenge is to show that **every** fixed exact decider has bad YES runs outside its efficiently reconstructible fast paths, with superpolylogarithmic overhead. A promising intermediate question is whether adaptive candidate maintenance on a prefix with a compact witness admits an ordinary-model reduction from a uniform search problem whose hardness follows from deterministic/nondeterministic hierarchy at an appropriate scale. No such reduction is established. Arbitrary partial-MCSP hardness and static ambiguity are insufficient.

PLE-1's replay and clock constructions are elementary and can be relativized in matched oracle models with the oracle cost charged in the same way; they are not nonrelativization or nonalgebrization proofs. The short-oracle prefix-maintenance upper bound in [1] remains an explicit obstacle to an oracle-robust lower-bound technique at s=n^2. Neither ETH/SETH nor an unproved circuit lower bound is used.

## References

1. D. M. McKay, C. D. Murray, R. R. Williams, *Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes*, STOC 2019. https://doi.org/10.1145/3313276.3316396 ; MIT repository https://dspace.mit.edu/entities/publication/d47cf035-39ca-4210-91e8-e5e3051d5deb
2. M. Cheraghchi, S. Hirahara, D. Myrisiotis, Y. Yoshida, *One-Tape Turing Machine and Branching Program Lower Bounds for MCSP*, STACS 2021. https://doi.org/10.4230/LIPIcs.STACS.2021.23 (different, higher circuit threshold).
3. S. Hirahara, *NP-Hardness of Learning Programs and Partial MCSP*, FOCS 2022. https://eccc.weizmann.ac.il/report/2022/119/ (randomized reductions and explicit nonrelativization of the learning result, not of PLE-1).
4. H. Ren, R. Williams, *Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries*, ECCC TR26-118 rev.1, July 2026. https://eccc.weizmann.ac.il/report/2026/118/
5. C. D. Murray, R. R. Williams, *Circuit Lower Bounds for Nondeterministic Quasi-Polytime from a New Easy Witness Lemma*, SIAM J. Comput. 2020. https://doi.org/10.1137/18M1195887
6. R. R. Williams, *Simulating Time With Square-Root Space*, STOC 2025. https://arxiv.org/abs/2502.17779

**Status:** unconditional escape construction, hitting-family exclusion, YES-only budget equivalence and static-list obstruction. The original unconditional PSE-1 lower bound remains valid in its model; its proposed permutation amplification does not close the proof. P versus NP remains open. Independent review pending.
