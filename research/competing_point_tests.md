# GCR-7 | Restoring two competing point tests from one shared computation

Unconditional tradeoff for static preprocessing and query-specific nonlinear work. No separation. Related [point extension](point_extension.md), [live blocks](live_block_selector.md), and [Boyar and Find on vector multiplicative complexity](https://arxiv.org/abs/1407.6169).

## One compact witness, two competing tests

Let K = 2^r. Data x,y and query a,b are four r-bit words. A single output bit must select X (one) if only x=a holds and Y (zero) if only y=b holds. Either answer works on a double match. No condition on a double miss.

In the three-value compatibility template, use one selector position and 2r pinned helpers. Exclude the third selector value. For the ith x helper the X compatibility pin is $1+x_i+a_i$ and Y is always allowed. Reverse the roles for y,b. The full witness follows affinely from the selector. This is also a binary subfamily. It isolates reuse and cannot establish a ternary gap. For a three-way variant add a third test z=c and restrict it to a fixed miss for the lower bound.

Compute s arbitrary shared Boolean features of x,y, with no charge for their internal cost. Include the original data separately for free. Each fixed query may then use a completely different circuit with t binary ANDs and free affine operations, fan-out and cancellation over GF(2). No requirement to compute the answers for all queries as one output vector.

## The tradeoff

Put
$$
D=\sum_{j=0}^{\min(t+1,r+s)} {r+s\choose j}.
$$
At most $2KD$ queries can admit **any** correct continuation costing at most t from this same stored representation. Hence full coverage requires $D\ge K/2$. For uniform queries, at least $\max(0,1-2D/K)$ of the queries require more than t gates or have an error on a promised input.

Proof. For each cheap query choose one correct implementation. Color the cell (a,b) by its answer on the tie (x,y)=(a,b). In column b fix y=b. Every X-colored cell there requires the exact point function $[x=a]$ on the entire slice. Away from a only Y works. These functions are linearly independent. In row a fix x=a. Every Y-colored cell similarly requires $[y=b]$ as the complemented output.

On either slice only r raw variables vary. Treat those and the s restricted features as formal bits. Any t-product computation is a polynomial of degree at most t+1 in them. Substitute products backwards, multilinearizing before each substitution so that replacing one formal variable by two affine factors increases degree by at most one. Evaluation on the actual features cannot increase dimension. Thus each column holds at most D cheap X cells and each row at most D cheap Y cells. Sum the two charges. This allows all possible redesigns, including query-specific choices of ties. The argument never adds costs of separate executions.

## Choosing a challenge before seeing the tie

For each b mark the addresses a for which $[x=a]$ belongs to the degree-through-(t+1) feature span on y=b. Make the symmetric marks on x=a. If $2D<K$, choose any doubly unmarked cell. Whichever tie answer is given, the corresponding slice has a forced error. One can find the cell by finite truth-table linear algebra. For a proposed continuation, a vector orthogonal to the slice span and pairing to one with the missing point certifies a disagreement on its support. The tie is correct for the chosen target by construction, so the disagreement is a unique-match instance. This extraction can take exponential time.

## Forward and backward costs

* For t fixed the features required are $\Omega_t(2^{r/(t+1)})-r$ by the binomial sum. Split x into t+1 balanced chunks for $0\le t<r$. Store every point indicator in every chunk, using at most $(t+1)2^{\lceil r/(t+1)\rceil}$ bits. A fixed query reads its chunk indicators and multiplies them with t gates. Always favor X on ties. All indicators can be generated in linear cost in the table size by splitting prefix indicators into two children using one product and one XOR. Thus the fixed-t exponential rate is tight.
* For polynomial s, $D\le(1+r+s)^{t+1}$ forces $t+1\ge(r-1)/\log_2(1+r+s)$. Chunks of logarithmic length give the matching order with polynomial storage for specialized queries.
* With no features one query alone needs exactly r-1 gates by the selected tie slice and degree. Even with a,b supplied as input wires, multiplying the r affine equality factors suffices. For one DAG with all answers exposed affinely, count its products as features and take t=0 to get $s\ge K/2-r-1$. The output convention matters.

## Why restoration does not compound here

Every new address may use the same chunk tables. The lower bound charges the union of easy queries once. Repeating it for a sequence of addresses does not prove fresh losses in a static circuit. Specializing a fixed circuit is allowed for the lower bound, while the chunk upper bound assumes free query-specific wiring. A variable-address multiplexer is not free. The direct equality circuit avoids it. To get a stronger result one needs residual tasks whose common preprocessing and post-specialization computation are simultaneously expensive at polynomial budgets, or a separate reason that the savings accumulate along a single chain.
