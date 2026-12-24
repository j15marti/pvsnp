# GCR-7 | Joint recovery at the parity NO cut

24 December 2026. Unconditional probe bounds for the interface of [the isolated recovery note](no_cut_probes.md). P versus NP remains open.

## Forward and backward conditions

The prefix maps u to x=(u,XOR(u)), with n bits at the interface. The suffix returns YES exactly on odd parity. The common cut predicate must cover all reachable x and exclude all YES continuations, so it is exactly even parity. XOR gates use constant-size Boolean relations with shifted GCR pins. Each pinned source has a consistent gate witness. We analyze the specified interface. The solver of a pinned source need not produce any such certificate.

Let F(x,y) be any conjunction of constraints on at most w bits each, with existential projection exactly even parity, n>w>=3. A joint decoder sees x through adaptive coordinate reads. It may use arbitrary sharing, computation, retention and private coins. It emits a partial assignment to y, leaving h bits unspecified, with their positions chosen adaptively. Success means that **some** completion satisfies F for the actual x. No fixed witness selector is required. Let q count distinct coordinates read. Put b=w-1.

## Joint probe theorem

For uniform even x and independent coins, with E the success event,

$$
\mathbb E[{\bf1}_E\,2^{(n-q)/b-h}]\le 2.
$$

Consequently for real t >= 0,

$$
\Pr[E\ \land\ n-q\ge b(h+1+t)]\le 2^{-t}.
$$

Every always-correct deterministic decoder satisfies $q+b(h+1)\ge n$ on **every** even input. In particular full recovery requires at least $n-w+1$ distinct reads. With s bits of arbitrary x-dependent side information the expectation bound is $2^{s+1}$ and the tail threshold replaces h by h+s. That extension is distributional.

**Proof.** Any constraint mentioning only input bits is tautological, since every pattern on fewer than n coordinates extends to even parity. After all auxiliaries are fixed the remaining constraints thus have arity at most b. Fix the coins. At a reachable leaf with m=n-q positive, the unread bits are uniform on a parity class of size $2^{m-1}$. This follows by fixing the answers on the path, including repeated reads. The reported partial witness is constant at the leaf.

For each of the at most $2^h$ completions, forbid each rejected local pattern by a clause. The resulting width-b CNF on m bits has only isolated solutions since flipping one unread bit breaks parity. It has at most $2^{m-m/b}$ solutions by the satisfiability coding lemma. Indeed, along any solution each variable has a clause uniquely satisfied by its literal. Visit variables in random order, propagating a unit value when forced and guessing fairly otherwise. Along this solution each variable is forced at least when last in its chosen clause, with probability at least 1/b. Convexity gives probability at least $2^{-m+m/b}$ of producing that solution. Sum over disjoint outcomes.

Thus conditional success is at most $2^{h+1-m/b}$. The bound also holds for m=0. Multiply by the leaf weight and average. Markov gives the tail. Exact success at each reachable leaf yields the pointwise claim. For side information, run each of the $2^s$ fixed advice strings separately and sum the nonnegative expectations. The selected run is covered by this sum, even if the advice depends on the input.

## Sharp examples and sharing

Take n=kb and k>=2. Let y contain the k block parities and internal bits of a binary XOR tree checking that their sum is zero. Width is at most w. Read the first k-1 blocks and infer the last parity on the even promise. Compute the tree and return all bits. This attains n-b probes. The same family attains the success bound with h=0 when j whole blocks remain unread, for each 1<=j<=k. Guess their parities uniformly subject to the one remaining parity equation. Success on every even input is exactly $2^{1-j}$. These are sharp examples for the displayed parameters, with no optimality claim for general h.

The fixed-zero witness succeeds on $2^{n-k}$ of the $2^{n-1}$ even strings. Direct enumeration verified that count and the inferred last parity for b=2,3,4 and k=1,2,3,4 (k=1 is a boundary check). A direct reproduction counts strings x for which every b-bit block has even popcount.

For a decoder with arbitrary parity probes, k-1 queries recover the block parities on the promise. With ordinary bounded fan-in gates, one shared tree uses n-1 XORs to compute all block parities and their combined parity. Label each producer with one prime and reuse its label. The union charges n-1 XORs, zero ANDs in the free-XOR metric. A cached vector of k-1 block parities permits zero raw reads and attains the advice bound with equality. This illustrates exactly which retained information must be charged. Prime labels and their bit costs are separate from the probe metric.

## Limits for reflection

The weighted estimate applies at a single common interface. A proof rank that strictly decreases can still reuse all lower ranks. For instance define two records per level, each above level zero citing both records of the preceding level. A root citing both top records has exponentially many paths and only linearly many distinct records. This remains true with unique primes. Neither rank descent nor the joint bound supplies a compact sound proof of the trained program's own final NO. A fixed input, a time-dependent cut, or a history-dependent selector requires separate accounting. No oracle barrier escape follows.

Background: [Paturi, Pudlak and Zane](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1999_cjtcs.pdf), [CNF Encodings of Parity](https://arxiv.org/abs/2203.01082). No priority claim.
