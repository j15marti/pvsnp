# GCR-7 | Three overlapping matches across an algorithm and its circuit

Unconditional, scoped to deterministic exact search. Compare [competing point tests](competing_point_tests.md) and [continuations](continuations.md). No claim of separation or priority.

## A genuinely used third choice

Let K = 2^r, r positive. A data pair u,v encodes the triple (u,v,u XOR v) of r-bit words. A query a,b encodes (a,b,a XOR b). Report any coordinate where the triples match. Promise at least one. Two matches imply three. Every label is uniquely forced somewhere (use word differences (0,d), (d,0), (d,d) for nonzero d).

This is an affine pin restriction of ternary pairwise compatibility. Use one three-valued selector and 3r pinned helpers per copy. For label i and helper (i,j), allow the pinned pair exactly when bit j of the corresponding words agrees. All other selector labels pass that helper. All unrelated pairs are allowed. Thus every satisfying assignment exposes a valid label. In particular the third test overlaps both earlier registers. This is a simple subfamily, not a hardness transfer.

For h copies allow the data vector to range over ANY nonempty set C of h word pairs, including correlated or repeated pairs. Queries can be chosen independently. Each copy must be promised. Give the solver two binary label bits per copy, or three one-hot indicators from which those bits are affine. A constant-size injective binary encoding of three labels also permits affine conversion on valid outputs.

## Exact one-way obligation

Two distinct data triples differ in at least two coordinates i,j. Choose a query agreeing with the first at i and the second at j. There is exactly one completion by XOR. It cannot agree with either at the remaining coordinate, since two matches would imply equality, contradicting the other assigned coordinate. Hence the two required outputs are unique and different. Apply this in each differing copy. In equal copies choose the identical query.

Thus any data-only message from which a receiver with the query can always solve must distinguish all of C. The exact fixed-length one-way cost is ceiling(log2 |C|), attained by indexing C. With unrestricted data it is 2rh bits. For comparison, two independent uncoded words with two possible matching labels cost exactly r bits per copy. Sending the first word suffices, and restricting data to (u,u) and using mixed queries proves necessity. The ternary construction doubles this one-way cost on the same raw data length.

## Whole circuit, without an arrival time assumption

Work over GF(2). Grant ALL data-only and query-only functions for free. In topological order retain each binary AND output only if independent modulo the span of earlier retained products and all local functions. Write t for the resulting dimension. This counts joint nonlinear directions after arbitrary linear cancellation. Every original gate signal is a sum of a data function, a query function and a linear combination of earlier retained products (including itself when retained).

A one-way message supplies the data contribution to each of the two operands of every retained gate plus those of the 2h output bits. The receiver reconstructs retained products in order and reads the answer. Therefore

$$
2t+2h\ge \lceil\log_2 |C|\rceil.
$$

For full data, t is at least h(r-1). This holds for every DAG including a clocked algorithm unrolled with memory, bypasses and control logic, provided its input pins are formed affinely as above. A joint signal in initial memory must be accounted for at its source or charged as advice. An identical argument adds b to the left side if b extra data-dependent bits are sent directly to the receiver. The argument is existential about compression. Finding span decompositions efficiently is not assumed.

For every prefix of a circuit let V be the span of local functions and products computed so far. A suffix must introduce at least max(0,h(r-1)-dim(V/local)) additional independent directions on full data. These differences telescope. Summing the deficits at different cuts would overcount.

## Adaptive algorithms

In a deterministic binary protocol with a fixed answer vector at each leaf, take all diagonal inputs (data equals query). At a leaf reporting labels i_j, pick in each copy a different coordinate k_j. The vector of k_j words is injective on diagonal data reaching the leaf. Otherwise cross one data vector with the other query. The rectangle property puts the cross at the same leaf. Every copy is promised via k_j. Correctness forces the i_j matches as well, hence equality in every copy. A leaf contains at most K^h diagonal points. Worst-case communication is at least log2 |C| - rh bits. This uses the standard [protocol rectangle argument](https://www.timroughgarden.algorithmsilluminated.org/w15/l/l4.pdf).

For full data this is rh. Sending all u and then v costs 2rh plus at most 2h to announce answers. If a private receiver gives the output, subtract at most 2h from the lower bound by appending the answers. A machine implementation with a simulation using at most B bits per step including all address, timing and control information and fixed leaf answers therefore takes at least rh/B steps. No such simulation is assumed for an arbitrary machine. Circuit complexity and execution time are not additive costs.

## Forward solver and exact reuse obstruction

Test u=a and v=b. Favor label one on the first match, label two on a second match without the first, otherwise label three. The promise makes the default valid. With r-1 ANDs per equality and one priority AND, 2r-1 ANDs per copy suffice. For identical data across copies, the one-way cost drops to exactly 2r even if the queries vary. For identical data and identical queries the entire computation can be shared. For full data the bound adds across h tasks, but their independent data length grows proportionally. No divergent restoration recurrence follows.

## Finite check

For r = 1,2,3,4 the separating-query rule was checked for respectively 6,120,2016,32640 unordered pairs by taking the first two differing coordinates and verifying that the XOR completion differs from both remaining words. The proof applies to every r.
