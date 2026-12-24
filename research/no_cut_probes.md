# GCR-7 | Local certificates at a final NO decision

24 December 2026. Unconditional results for a specified interface. P versus NP remains open.

## Forward reachability and backward exclusion

At a fixed program location let R be the set of interface states reached from allowed starts. Let B contain those states from which a forbidden YES is possible. A joint cut predicate I must satisfy

$$ R\subseteq I\subseteq \overline B. $$

These inclusions are sufficient for safety when all paths to YES visit the location and the interface includes every dependency of the continuation. They are necessary for a certificate claiming both coverage and safety of all admitted states. Proving eventual NO also needs termination.

Here is a static Boolean GCR-7 control on n >= 2 data bits. Allow every prefix input u of n-1 bits. At the cut retain only x = (u, XOR(u)). The suffix returns YES on odd parity and NO otherwise. A straight-line implementation overwrites any scratch space with constants before the cut. Encode each bit by 1 or 2 and each XOR by its truth-table clauses excluding the four inconsistent triples. Pin inputs for each individual instance. All instances have a unique gate assignment and the output pin is forced to NO. This is a test family of computations, not the trained solver of [the historical NO problem](history_jobs.md).

Forward execution gives all even x. Backward exclusion forbids all odd x. Thus any *common* predicate is exactly even parity. This exactness depends on the family quantifier. On one fixed run a singleton cut could suffice. Alternatively a deterministic counter can visit all even states at one recurring location by incrementing u, recomputing the check bit and halting after the last check. That version requires an invariant independent of time and has exponentially many visits.

## A bound on the entire distribution of auxiliary read costs

Represent I by a conjunction F(x,y) of arbitrary constraints of arity at most w, with existential auxiliary bits y. Require exact projection. For every even x let a fixed selector produce one valid joint y. Its ith coordinate can be evaluated separately by an adaptive decision tree reading at most q_i original x bits on even inputs. Truncate to that depth with arbitrary defaults on other paths. Allow arbitrary preprocessing independent of x. Access to x-dependent cached values requires accounting for their input probes when evaluating a coordinate in isolation.

Order q_i decreasingly and append zeros. For every h >= 0,

$$ n \le (h+1) w \max(1,q_{h+1}). \tag{1} $$

**Proof.** Leave the h most expensive auxiliary bits existential, padding with unused bits if necessary. Substitute the decision trees for all others. For fixed values of the h remaining bits, each constraint can be decided by at most W = w max(1,q_{h+1}) probes. Forbid each rejecting path by a clause. This yields a width-W CNF, with no bound needed on the number of clauses. All satisfying x are even by projection soundness. Every even x occurs for some setting by the joint selector.

For completeness, the satisfiability coding argument bounds each such CNF by $2^{n-n/W}$ solutions. Each solution is isolated under every one-bit flip. For each variable choose a clause uniquely satisfied by that variable. Visit variables in a random permutation, taking a forced value whenever a unit clause exists and otherwise tossing a fair coin. Along the path to the given solution, a variable is forced at least when it comes last in its chosen clause, with probability at least 1/W. Thus the expected number of guesses along that path is at most n-n/W. By convexity the success probability averaged over permutations is at least $2^{-n+n/W}$. Sum over the disjoint solution events. Covering $2^{n-1}$ even inputs by the $2^h$ settings proves (1).

This uses the parity encoding width bound of [Emdin et al.](https://arxiv.org/abs/2203.01082) after partial substitution. See also the [satisfiability coding lemma](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1999_cjtcs.pdf). No novelty claim is made.

Put $r=\lceil n/w\rceil-1$. For $1\le i\le r$, the right ratio $n/(wi)$ is strictly greater than one. Therefore

$$ q_i\ge n/(wi),\qquad \sum_i q_i\ge(n/w)H_r, $$

where H is the harmonic number with zero initial value. For example n=1024 and w=3 force at least 341 auxiliaries and at least 2189 total isolated probes (rounding the harmonic bound up). This measures the sum of worst-case individual query costs. Maximizing inputs may differ.

## Matching scale and a test against double charging

For powers of two use a balanced XOR tree with one auxiliary per internal node and a zero root constraint. Width is three. For every nonroot subtree of size m, reading its m leaves suffices. Fewer probes cannot determine its parity on all even inputs when m <= n/2, since an unread inside bit and an unread outside bit can be flipped together. The root needs no probes on the promise. Each nonroot internal level contributes n isolated probes. The total is exactly $n(\log_2 n-1)$.

Yet one bottom-up pass evaluates all auxiliaries with n input reads and n-1 binary XOR gates. Give each gate a distinct prime and reuse its producer ID at every consumer. The union of these gate ancestries has n-1 gates. The charge is linear with bounded-fan-in XOR counted and zero in the AND-only metric. Serializing prime names costs additional bits. Thus even tight individual probe bounds cannot simply be added to obtain shared execution time. A changed leaf also needs only one update per tree level.

## Application boundary

The proof covers arbitrary local predicates and arbitrary jointly valid selector choices. It does not cover a selector that reads uncharged history, a global auxiliary proof checked outside the arity bound, or a time-indexed predicate with different coverage at different cuts. To apply this to a candidate solver one must identify its actual reachable and forbidden sets and charge the circuit producing the common selector. A cheap parity interface can be deliberately inserted into an easy solver. The example gives no basis for assigning its costs to all solvers or for claiming either oracle barrier has been crossed.
