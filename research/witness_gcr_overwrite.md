# Witness-selected overwrites on the GCR-SAT-v5 cyclic background

23 December 2026. U3708. One affine selector bit per round permits polynomial-time witness recovery. Two bits per round suffice for NP-completeness. A prime-indexed replay exhibits a false NO for a specified checked-YES solver.

## 1. One witness determines the entire history

Use the cyclic arithmetic background in GCR-SAT-v5 §5. With a fixed final anchor, drop the selected sign constraints to expose the free bits $w_i=U_i-1$. The cyclic menus and anchor comparisons force the two other entries of each triple to $1$ and $q$. Every bit vector $w$ has a unique such numerical extension. Require a public affine system $Aw=d$ over $\mathbb F_2$ on the free bits. Selected signed edges can also be included as affine equations. The terminal pin below is on the overwrite output.

Start with two rows holding tags 0 and 1. Their smaller-tag index is the fixed start bit $s_0$. In round $i$, evaluate the stated affine selector or selectors on the **same** witness $w$. Read the smaller-tag index $s_{i-1}$ and apply the round's public truth table. If the table returns address $y$, write tag $2i$ there and tag $2i+1$ to the other row. Both writes change an old tag. The index after both writes is exactly $s_i=y$. A YES witness satisfies the background and yields the requested final index $\tau$. The input lists all rounds explicitly. Each choice and both writes can be checked in time polynomial in the input length, and the whole trace is uniquely determined once $w$ is known.

This extends the U3705 physical trace with new selector rules. The unmodified fully signed chain fixes its entire bit witness, so it supplies no independent choice of addresses. The construction uses the v5 grammar with explicit added clauses. To compile the affine system and step tables into that grammar, realize each with Boolean gates of fan-in at most two and Tseitin clauses of width at most three. Allocate a cyclic $U$ bit for every gate output. A literal asserting that an encoded bit is zero is $V(U,X_0,X_1)$ with the v5 anchored $X$ variables, and the complement asserts one. Each Tseitin clause is thus an OR of at most three legal arithmetic comparisons. Anchor the enlarged cyclic instance with its own domain size. The internal gate values extend any valid source witness uniquely. This compiles the existence of an accepting replay. The prime ledger stays external to the clauses, as in [U3707](nonce_gcr.md).

## 2. One selector per round admits exact backward solving

Let the sole control be the affine form $h_i(w)$. For either fixed control value, the truth table restricts to a unary Boolean map on $s_{i-1}$. It is constant or bijective, with a unique description

$$s_i=a_i(w)s_{i-1}\oplus c_i(w).$$

For each selector value, $c_i$ is the table value at state 0 and $a_i$ is the XOR of the values at states 0 and 1. Each is an affine function of one bit, so both are affine in $w$. Call $a_i=0$ a reset. A reset can change which writes occur despite erasing the preceding state's effect on the final index.

Partition the witnesses by their last reset, or the absence of a reset. For a proposed last reset at $j$, solve

$$Aw=d,\qquad a_j(w)=0,\qquad a_i(w)=1\ (i>j),\qquad
c_j(w)\oplus\bigoplus_{i>j}c_i(w)=\tau.$$

There is no condition on the earlier round types. In the no-reset case require $a_i(w)=1$ for all $i$ and $s_0\oplus\bigoplus_i c_i(w)=\tau$. These $r+1$ affine systems cover every witness. Any solution lifts to a checked accepting replay, and an accepting replay lies in its indicated branch. Elimination therefore gives both exact decision and witness extraction in polynomial time. The solver may keep the entire history and emit it after solving. With two consecutive toggles controlled by each of $k$ independent witness bits, all $2^k$ possible choices give distinct accepting histories and the solver still uses the same polynomial algorithm.

The algorithm also handles two-control rounds when little independent extra information reaches the tables. Choose one of the two controls at each such round. If $Aw=d$ is consistent, let $h$ be the rank of the chosen control vectors on its solution space, meaning the rank of their linear parts restricted to $\ker A$. Enumerate the $2^h$ attainable joint values of those controls using a basis of that restriction. Pin each vector in the affine system and substitute the pinned inputs into the affected tables. Each branch now has at most one control per round. The resulting witness search costs $2^h\operatorname{poly}(N)$ for explicit input length $N$, even when the same unpinned controls recur across many rounds. This is an upper bound.

## 3. Two selectors per round suffice for NP-completeness

Use start and target both 1. Allow the one-control toggle $s\mapsto s\oplus g$ and the two-control rule

$$s\mapsto s\land\neg(u\land v).$$

For each clause $\ell_1\lor\ell_2\lor\ell_3$ of 3-SAT, introduce three witness selector bits $e_1,e_2,e_3$. The affine background requires $e_1\oplus e_2\oplus e_3=1$. Use three rounds testing the three pairs $(e_i,e_j)$ and three more testing $(e_i,\neg\ell_i)$. A test resets the index to zero just when its two controls are true. During the tests zero is absorbing. Surviving the three pair tests implies at most one selector is true, so the affine equation forces exactly one. The other three tests require the literal it selects to be true. A satisfying source assignment extends by choosing a true literal per clause, and every accepting trajectory projects to a satisfying source assignment.

Prepend two toggles driven by one fresh unconstrained $g$. They restore the initial index and ensure every YES instance produced by the reduction has at least two valid witnesses with different first overwrite addresses. These toggles are optional for hardness. The reduction from 3-SAT has six test rounds per clause plus the two toggles, uses only coordinate tests and negations, and is polynomial. Membership in NP follows from replay. In the other direction, the verifier can be compiled into an ordinary SAT query by the same gate definitions used in §1. Both translations preserve recoverable witnesses.

## 4. What the certified false NO establishes

The [replay script](check_witness_gcr.py) checks the formula $x_1\lor x_2\lor x_3$. It runs a specific polynomial-time candidate that solves the affine background, checks that single witness against the complete trajectory, and returns NO if the trajectory fails. This candidate checks every YES, shares one witness across all rounds, and keeps every row version. Its first witness sets all $x_i=0$ and selects $e_3$. It returns NO. The same input accepts $x_1=1,e_1=1$, with all other non-anchor bits zero. Flipping the free $g$ gives a second accepted trace with a different first overwrite address. Each of the three prime ledgers names the query at 2 and the report at 73, with distinct run names. Each write cites the superseded row, query, witness, and before-state. Run `python3 research/check_witness_gcr.py --emit /tmp/witness-gcr-replays` to reproduce them.

On the two-control NP-complete family, the claim that **every polynomial-time candidate with checked YES has some false NO** is equivalent to $P\ne NP$. If such a candidate has no false NO, its checked YES answers and completeness give a polynomial decision algorithm. Conversely, if $P=NP$, SAT self-reduction finds a full witness of the gate compilation in polynomial time whenever one exists. Projecting and replaying that witness gives a checked YES, with all old states and all shared dependencies recorded if required. The argument allows candidate clocks with any fixed polynomial exponent. Given a candidate and its polynomial clock, an exhaustive search of instance and witness pairs would halt on a verified false NO for every such candidate exactly in the separation case. The enumeration supplies neither an unconditional termination guarantee nor a polynomial runtime bound.

The one-control theorem supplies an exact counterexample to a universal argument based only on witness-dependent overwrite order and retention. The two-control construction gives a genuinely coupled NP-complete target and a higher bar for any proposed lower-bound argument. The prime-labelled replay verifies one error after an actual candidate has returned NO. For separation the missing step still has to use the explicit candidate computation to force a false NO across the unrestricted polynomial-time class. This note establishes no relativization or algebrization barrier crossing.
