# Periodic splice entropy and cumulative-memory lower bounds for low-threshold MCSP (PSE-1)

**2026-12-10, magnification/witnesses track, iteration 1.** Status: unconditional deterministic streaming information-persistence theorem and a quantitative low-threshold CM lower bound; conditional magnification target sharpened, not reached. No claim of a P-versus-NP separation or priority over the literature.

## 1. Reviewed source and model

Reviewed the [curated README](../../../README.md), [time-indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex) (blob 9adda406d3e199c095258ccfcbb69630498dfd5f), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), and [streaming section of the December 9 proof frontier](../../../latex/proof_frontier_2026-12-09/03_streaming.tex). Also reviewed the new [CRF-1](../01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md), [DSA-1](../02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md), and [SAC-1](../04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md) agent notes. The earlier streaming manuscript proves small-space slow updates and a one-way communication upper bound. Here we prove a persistent lower bound on the same exact decision problem, not merely one cut or a peak memory requirement.

Let N=2^n, let s=s(n)>=n^2 be a circuit gate cap with s log s=o(N), and let Y be the set of N-bit truth tables computed by ordinary bounded-fan-in Boolean circuits with <=s gates over a fixed complete basis (AND/OR/NOT suffices). The input arrives lexicographically, with the same charged self-delimiting length header as the repository streaming section. There is one one-way read-only input tape and a fixed finite number of ordinary two-way work tapes; the magnification target can restrict to one work tape. The machine is deterministic, exact, and fixed independently of n, with no free clock, readable output tape, or uncharged mutable storage. At a cut t, take the full charged work configuration immediately after advancing past t truth-table bits and before consulting bit t+1. For t=0 include the processed header, but not the first truth-table bit. Input position and header are public at each cut. Work state includes control, head positions, visited intervals and their contents. The charged footprint w is the total visited work cells (or their bit capacity under a fixed alphabet); CM=sum over actual transitions of max(1,w). This is the repository's visited-footprint convention, not a claim about arbitrary sparse address RAM allocation.

Use a fixed padded circuit code with length L=O((s+n)log(s+n))=O(s log s), including constants, gate types, predecessors and the output. Thus |Y|<=2^L. Take L an integer upper bound. All logs below are base two. No time bound on the decider is assumed for the unconditional theorem.

## 2. A large periodic family of easy tables

**Lemma PSE-1A.** There is a power of two k=Theta(s log s), k<=N, such that every k-bit string p repeated N/k times is in Y, for all sufficiently large n.

Proof: an arbitrary function on m bits has a circuit of at most C 2^m/m gates for an absolute C. For self-contained verification, split the inputs into b=floor(log m)-1 low bits and m-b high bits, so m/4<2^b<=m/2 (weak inequalities at endpoints suffice). Construct all 2^(2^b) possible Boolean functions on the low bits, using separate O(2^b)-gate multiplexer trees if necessary. Their combined size is O(m 2^(m/2)). For each high-input pattern select the corresponding available low-bit function; a multiplexer tree on the high bits combines those outputs using O(2^(m-b))=O(2^m/m) gates. The first cost is negligible. This is a coarse Shannon-Lupanov upper bound with a direct proof, not a circuit-hardness assumption.

Choose k as the largest power of two below c s log s for sufficiently small fixed c>0, and m=log k. Then m=Theta(log s), Ck/m<=s, and k=o(N). The repeated string is the table of an arbitrary function of just the low m address bits, ignoring the remaining n-m bits. Hence it has circuit size <=s. QED.

Choose P uniformly from {0,1}^k. Write X(P)=P repeated N/k times. Every X(P) is a YES input and H(P)=k. Every contiguous block of k bits in X(P), including at nonaligned positions, is a rotation of P, so it identifies P.

## 3. Exact entropy deficit theorem by splice resampling

**Lemma PSE-1B (general splice bound).** Let a deterministic one-way-input decider accept a set Y of N-bit strings with |Y|<=2^L. Let X(P) be an accepted family indexed by a uniform k-bit P such that every tested block of length k identifies P. Fix any increasing cuts t_0,...,t_h where t_(j+1)-t_j=k and each cut is reached before reading its next bit on every X(P). Assume the work configuration S_t(P) suffices to continue the machine on the remaining suffix, with no dependence on uncharged elapsed time. Then

    sum_{j=0}^{h-1} H(P | S_(t_j)(P)) <= log |Y| <= L.        (1)

Equivalently, since S_t(P) is deterministic given P,

    sum_{j=0}^{h-1} (k - H(S_(t_j)(P))) <= L.

Proof: produce a random accepted string by stitching together segments of the known YES computations. Draw P_0 uniform, emit the first t_0 bits of X(P_0), and compute its cut state s. At cut t_j, draw a fresh pattern uniformly from the fiber {p:S_(t_j)(p)=s}; emit the next k bits from that pattern. Because the current state is identical, the next cut is reached at the corresponding state of the selected pattern. The selected pattern has uniform marginal distribution: if s has probability equal to its fiber size divided by 2^k, conditional uniform resampling gives each p probability 2^-k. Inductively the next state has the original distribution of S_(t_(j+1))(P). After the last cut select any compatible pattern and emit its remaining suffix, which leads to acceptance. The machine need not be able to perform this resampling efficiently; it is an external counting argument.

Conditioned on the preceding emitted bits, the current state is fixed. The next k bits identify the newly drawn pattern, so their conditional entropy is the log of the fiber size. Its expectation is precisely H(P|S_(t_j)(P)). By the entropy chain rule, the entropy of the complete spliced output is at least the sum of these nonnegative quantities. Every output is accepted, so its entropy is at most log |Y|. QED.

This argument does not require the spliced strings to remain periodic; it relies on exact acceptance and the small total number of YES strings. A state may contain an arbitrary nonlinear representation; the argument never assumes the pattern is stored verbatim. The proof also applies to other locally injective encoded families with known small support inside Y.

## 4. Apply all offsets, not just disjoint block boundaries

Correct deciders may stop early. However, any accepting run that stops after inspecting at most t truth-table bits accepts every continuation of those bits. For t<N-L this would produce 2^(N-t)>2^L accepted strings, impossible. Consequently all the periodic YES runs reach every pre-read cut t<=M=N-L-1 (for large n), independent of whether the algorithm consumes the full stream after a NO.

For each r=0,...,k-1 apply (1) at cuts r,r+k,... with final cut at most M. Every t in {0,...,M-k} belongs to exactly one such progression as a block start. Thus

    sum_{t=0}^{M-k} (k-H(S_t)) <= k L.                         (2)

In particular, for any fixed 0<delta<1, at most L/delta of these cuts have H(S_t)<(1-delta)k. A cut is an input-position index, not an arbitrary wall-clock time. With k=Theta(L) in order of magnitude and L=o(N), almost every input position requires near-full pattern information in the work state. In contrast to a one-cut communication statement, this forces persistence across an entire long run.

**Theorem PSE-1C (unconditional low-threshold CM lower bound).** On the uniform periodic YES distribution above, any exact fixed deterministic streaming decider has

    E[CM] = Omega(N s log s).
    max_input CM = Omega(N s log s).
    max_input peak space = Omega(s log s).

Proof: A work configuration of total visited footprint w has a prefix-free description of length O(w+1): encode the finite control and the constant number of visited intervals relative to origins, head positions, and their finite-alphabet contents. Integer metadata costs O(log(w+2)) per tape; ordinary tape motion bounds the visited intervals. Hence H(S_t)<=C_M E[w_t+1], with a machine-dependent constant C_M. Equation (2) implies sum_t H(S_t)>=(M-k+1)k-kL=Omega(Nk). Different cuts are reached at distinct transitions (except possibly the initial cut, whose contribution can be dropped). Thus CM dominates the sum of cut footprints, up to an irrelevant initial term and fixed alphabet factor. Taking expectation and using k=Theta(s log s) proves the CM bound. The peak-space statement follows from the entropy at any cut with H(S_t)=Omega(k), or from the averaged footprints. No multiplication of maxima attained on different inputs is used. QED.

A stronger concentration statement follows from the same argument. Choose a sufficiently small machine-dependent constant a>0 so that there are <=2^(k/4) configurations with footprint <=a k for large k (the prefix code or direct count proves this). At a fixed cut, states whose fibers have size <2^(k/2) collectively cover at most 2^(3k/4) patterns among those small configurations. States with larger fibers have probability <=2 H(P|S_t)/k by Markov's inequality applied to log fiber size. Therefore

    Pr[w_t<=a k] <= 2^(-k/4) + 2 H(P|S_t)/k.
    E[number of small-footprint cuts] <= (M-k+1)2^(-k/4)+2L.

As s>=n^2 and k=Theta(s log s), N2^(-k/4)=o(1). Markov then gives, for any fixed eta>0, probability at least 1-O(L/(eta N)) that all but eta N of the tested cuts have footprint >a k. This is a distributional persistence result on easy truth tables, stronger than a worst-case CM bound alone.

For s=n^2 the bound is Omega(N (log N)^2 log log N). For s=2^ceil(sqrt n) it is Omega(N 2^ceil(sqrt n) sqrt n), which remains N^(1+o(1)). No superpolynomial separation follows from either bound.

## 5. Magnification comparison and barrier

The December 9 frontier already proves, by exact circuit prefix maintenance, that under P=NP low-threshold MCSP[s] can be decided in one pass using N poly(s+n) total ordinary time and poly(s+n) peak space, including compilation to one work tape by charged scans. McKay-Murray-Williams' Theorems 1.2 and 4.1 give related stronger oracle-model statements [1]; the ordinary fixed-Sigma_2 predicate is sufficient for existence of a bounded circuit matching a prefix, and repeated prefix decisions recover one. Thus under collapse the same algorithm has CM<=N poly(s+n) (the polynomial power may grow when multiplying the two upper bounds). At s=n^2 this proves the following sufficient target, weaker than the earlier fixed N^1.01 time crossing:

    MCSP[n^2] has no exact one-work-tape length-informed decider
    with worst-case CM O(N (log N)^K) for any fixed K
    => P != NP.                                               (3)

The analogous total-time target, excluding all N polylog N bounds, is also sufficient. These are exclusions of a union over all fixed K; they are not a particular log-power lower bound. For (3) it suffices that each decider and each K violate its claimed bound infinitely often. PSE-1C proves only a particular polylogarithmic factor, not (3).

The entropy ceiling at every cut is k, so this entire particular splice experiment supplies at most order N k bits of cut-state entropy. Moreover the earlier unconditional slow-update algorithm retains O(L+n)=O(s log s) work bits. Thus state information alone cannot prove a superpolynomial-in-s storage requirement. For the periodic-input family specifically, recognizing the simpler periodicity language needs only O(N+poly(k+n)) time and O(k+n) space: preallocate k marked cells, copy the first period, compare subsequent periods by sequential scans, rewind the work head between periods while pausing input. Preallocation may use polynomial time in k+n; both tested thresholds make that overhead N^o(1). This is not an MCSP decider on other easy tables; it demonstrates why forcing almost-full memory at every cut does not force costly head motion or update computation.

The oracle barrier is also concrete. An ordinary Sigma_2 decision oracle can implement the prefix extension test on O(L+n)-size encodings, and self-reduction generates a new circuit with polynomially many short queries. Charging query construction, buffers, one-work-tape simulation, and oracle calls at unit reply cost gives an unconditional N polylog N oracle algorithm when s=n^2. CHMY's one-tape lower bound (Theorem 15, rev. 1) tolerates arbitrary short oracle queries at the high thresholds N^mu, mu>1/2 [2]. It cannot simply be extended as an oracle-robust proof to s=n^2. Our splice bound itself remains valid with fixed deterministic oracle transitions if the full query/work state is charged and the oracle supplies no mutable persistent state; it does not bypass relativization or algebrization. The target (3) would require bounding ordinary computation, not just states or free oracle transitions.

The P=NP upper bound does not require small witnesses for arbitrary NP verifiers: it exploits the maintained prefix circuit and a fixed short-input extension predicate. The Murray-Williams easy-witness result assumes a uniform fixed circuit-size exponent across NP languages [3], unavailable from P=NP alone. Ren-Williams' recent near-maximum lower bound for E with promise-MA queries and one advice bit [4] does not establish a low-threshold streaming lower bound, nor ordinary E hardness unconditionally. Williams' square-root-space simulation [5] does not ensure an efficient one-pass stream or bound its CM. These are failed transfers, not added assumptions.

## 6. Finite check and next experiment

As a sanity check, enumerated all 4096 supersets Y of the four periodic strings of length N=4,k=2. At each cut used the exact residual-language equivalence class of a periodic prefix as its minimal deterministic ordered state. Computed H(P|S_t) via log fiber sizes. Checked (1) for both offsets (8192 inequalities): maximum LHS minus log|Y| was zero, no violations (double precision tolerance 1e-10). This is a finite check, not the proof.

Next experiment: replace the simple periodic rotation with block-dependent permutations that admit small address circuits, keeping each k-bit block injective in P. Equation (1) still applies, but arbitrary permutations could make local retrieval require work-tape motion or recoding. Attempt a time-sensitive crossing-sequence bound charging transitions between block reads, and explicitly test whether it exceeds **every** polynomial in s+n rather than merely a fixed power of s. A naive fixed-power latency lower bound cannot close (3); a pure entropy/cut argument is capped by the stored pattern size. Use ordinary-machine computation in the update phase, not an unrestricted table of transitions. The nonrelativizing and nonalgebrizing obligations remain open.

## References

1. D. M. McKay, C. D. Murray, R. R. Williams, *Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes*, STOC 2019, Theorems 1.2 and 4.1. https://doi.org/10.1145/3313276.3316396 ; author PDF https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf
2. M. Cheraghchi, S. Hirahara, D. Myrisiotis, Y. Yoshida, *One-Tape Turing Machine and Branching Program Lower Bounds for MCSP*, ECCC TR20-103 rev.1, Theorem 15 and Lemma 16. https://eccc.weizmann.ac.il/report/2020/103/revision/1/download/
3. C. D. Murray, R. R. Williams, *Circuit Lower Bounds for Nondeterministic Quasi-Polytime from a New Easy Witness Lemma*, SIAM J. Comput. 2020. https://doi.org/10.1137/18M1195887
4. H. Ren, R. Williams, *Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries*, ECCC TR26-118 rev.1, July 2026. https://eccc.weizmann.ac.il/report/2026/118/
5. R. R. Williams, *Simulating Time With Square-Root Space*, STOC 2025. https://arxiv.org/abs/2502.17779
6. P. Beame, N. Kornerup, *Cumulative Memory Lower Bounds for Randomized and Quantum Computation*, ICALP 2023. https://doi.org/10.4230/LIPIcs.ICALP.2023.17 (context for CM, not the claimed periodic splice theorem).

**Bottom line:** a matched low-threshold deterministic streaming CM lower bound and near-every-cut information-persistence theorem are established in the specified model. The required ordinary computational overhead beyond all polylogarithmic factors is not proved. No threshold repair, collapse exponent, or circuit lower bound is assumed free; P versus NP remains open.
