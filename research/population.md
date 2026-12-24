# One YES graph against a clocked population

Unconditional restricted construction and equivalences, no separation or priority claim. [Checks](check_population.py). Builds on the [list attack](list_clique.md), [memory cut](reservoir_cut.md) and [effective portfolio](indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md).

## The full target

Use native GCR-7 on 3l vertices with threshold 2l, bit length n=binom(3l,2). This is NP-complete by padding ordinary half-clique on 2l vertices with l universal vertices. Accept any clique of at least threshold. Use a fixed effective binary program coding, polynomial-overhead universal simulation, a separate fixed clock n^k for each candidate, invalid outputs on timeout, and no external advice. There are fewer than 2n programs of length at most floor(log2 n), counting invalid descriptions as failures. For fixed k, a proposed common counterexample plus clique is polynomially checkable. Enumerating all graphs and checking cliques and simulations is an exact exponential procedure for that length.

For every k, arbitrarily large common YES failures exist iff P differs from NP. A fixed polynomial solver eventually appears and fits some clock. Conversely eventual coverage for any fixed k gives polynomial decision by verifying every answer and handling finitely many exceptions. This is not a claim that finding the failures is in FP.

## Simultaneous constructive attack with a separate allowance per candidate

Use a complete b-core and b pairs on 3b vertices, edges between distinct pairs, none within a pair. All endpoints see the core except for the following missing edges. Independently per pair damage one uniform endpoint on a uniform nonempty subset of two designated core edges. Take b>=2. The 6^b graphs are YES with a unique 2b-clique. Let y be the forced b first-endpoint bits.

Candidate i has arbitrary preprocessing but only s_i data-dependent bits entering a fixed suffix (including control, committed outputs or padded external memory replies as applicable), free raw graph access, affine operations and t_i binary ANDs. No independence or shared implementation is required across candidates. The same execution can be shared between candidates. Then

$$
\Pr[\text{some valid answer}]\ \le\ (5/6)^b\sum_i 2^{s_i+t_i}.
$$

Fix all incoming bits, even infeasible ones. Designate one operand of each AND and guess its value. Replace each product by zero or its other operand accordingly. The resulting b output bits are affine in the graph. For every real execution some guess reproduces it. No search over guesses is needed to sample a graph.

For any affine candidate f, expand the indicator of f=y in parity characters over J subset of [b]. Contributions factor across pairs. For a pair in J the forced label switches sign between endpoints. Conditional on each endpoint, a character of the two missing pins has average 1 or -1/3. Half the difference has absolute value at most 2/3. Every other factor has magnitude at most one. Hence success is at most 2^{-b}(1+2/3)^b. A union bound proves the result. The same distribution works even when affine maps differ in every guess. The [list proof](list_clique.md) uses this character estimate after imposing a common circuit restriction. Here the union is over separate states and execution guesses, avoiding a sum of the machines' gate counts at the cost of a smaller individual allowance.

For the short-program population a sufficient condition for success probability at most 1/2 is max_i(s_i+t_i) <= b log2(6/5) - log2(4n). This concerns the resource model, not program length alone. Sampling and verifying gives a polynomial-time randomized attack with explicit witness for polynomially executable candidates. For max_i(s_i+t_i)=O(log n) one can deterministically restrict to the first m pairs with 6^m>5^m sum_i 2^{s_i+t_i}, keep the other choices fixed, and enumerate 6^m patterns. The bound is polynomial for polynomial list size. If m>b this does not apply.

Sharp warning: one AND per pair tests whether the first endpoint lost neither designated edge. Thus a short uniform program solves every graph in this distribution in polynomial time. The construction cannot meet the unrestricted target for all k. Even a very long prefix can store the b choices before a zero-gate suffix.

## Deterministic menus versus random padding

Take a base graph of scale l. At scale L=2 l^c for fixed positive integer c append 2(L-l) vertices universal within the enlarged core and L-l isolated-from-core vertices with arbitrary internal bits z. The new threshold is 2L. The isolated part is too small. Discarding the added vertices from any answer leaves at least 2l original vertices. Conversely any base YES witness extends. The padding has binom(L-l,2) free bits and can be generated uniformly. Let n be the padded length.

1. For every fixed polynomial-time enumerable nonempty polynomial-size menu of paddings (possibly depending on the base graph), every c and every k, arbitrarily large base YES graphs with common failure on **every menu entry** exist iff P differs from NP. Indeed eventual coverage of even one such menu would permit trying all entries and all programs and verifying. In the other direction a polynomial solver covers all entries. This also applies to polynomially many efficiently navigable relabelings. It makes the hard requirement simultaneous without assuming a common graph against every possible program length.
2. For every c,k and positive integer e, arbitrarily large base YES graphs with probability of any candidate succeeding on uniform z below n^{-e} exist iff NP differs from RP. If this fails, repeated random paddings and verification give one-sided randomized polynomial time on all sufficiently large YES instances. NO instances cannot yield a projected valid answer. Conversely if NP=RP then the NP language of extendible witness prefixes has an RP algorithm. Amplify its one-sided error below 1/(4 times the witness length) at each step, and build a witness one bit at a time using fresh randomness. This succeeds with probability at least 3/4 by the union bound. Choose c large enough for z to supply all coins. A single fixed program can recover l from L on these lengths, use z as coins on the base graph, and extend the result. It fits some fixed clock at all large lengths. The quantifier over c is essential to this argument.
3. Demanding failure on **every possible padding string** for these templates is false for sufficiently large k even without a complexity assumption. The string can contain the base witness. A fixed program extracts, verifies and extends it. This does not exclude a solver-dependent choice of one bad padding.

Neither equivalence supplies the missing hard core. Moving from polynomial menus to random padding imposes a stronger separation target. No barrier escape follows.
