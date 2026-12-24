# GCR-7 | Nonlinear cost of choosing a live block

24 December 2026. Unconditional bounds on the [ternary chain restriction](ternary_no_flats.md), with a promise only on satisfiable inputs. No separation or priority claim.

## One static search task

Use a row chain of p positions and r synchronized column chains of p positions, p,r >= 2. Each chain has values L,P,R with successive pairs LL, LP, PR, RR. Forbid R first and L last. Each chain has one pivot P. Constrain the column copies to agree pointwise. The PP compatibility between row i and column j of copy a is the independent bit $x_{ija}$. All unused pairs are allowed. Thus $m=p^2$ blocks of r bits give $N=mr$ free data pins. Write $q_{ij}=\prod_a x_{ija}$. A valid assignment chooses any pair with $q_{ij}=1$. The full input is an affine pin substitution. N counts independent pins, not a serialized instance.

Give the circuit all inputs, arbitrary affine combinations over GF(2), constants, retention and fan-out for free. Count distinct binary ANDs in the output DAG. Prime IDs may name these gates once each. Rebuilding a circuit on a changed input is outside this static measure. Use one-hot indicators for the values of each position, so row and column pivot bits $R_i,C_j$ are exposed affinely. We also analyze an alternative output of one indicator per block. No requirements apply on NO inputs.

## Recovering the decision backwards

Let $F=\bigvee_{ij}q_{ij}$. Its unique multilinear polynomial has degree N since $1+\prod_{ij}(1+q_{ij})$ has the full monomial once. If t products have been computed, the product of any l >= 1 affine readouts of all available wires has degree at most t+l. Eliminate the last product by treating it as a formal variable and multilinearizing before substitution. Replacing that variable by its two affine operands increases degree by at most one. Iterate. This is the usual multiplicative complexity degree argument. See [Find and Boyar](https://arxiv.org/abs/1407.6169).

Every correct selector satisfies, on the entire cube,

$$F=\bigoplus_{ij} q_{ij}R_i C_j.$$

On YES exactly one term survives. On NO all q vanish even for malformed reports. Thus $N\le r+t+2$. For a one-hot block report $Z_{ij}$ replace $R_i C_j$ by $Z_{ij}$, giving $N\le r+t+1$. The identities are tests in the proof and impose no obligation to materialize the left side. In particular one must not charge the auxiliary verification products to the solver.

## Matching forward construction

Order the blocks. Compute the first m-1 products with $(r-1)(m-1)$ gates. Compute running ORs through block m-1 with m-2 more. Successive XOR differences of these ORs mark the first live block. Default to the last block if none was seen, using the complement of the last running OR. On YES this is valid. Row and column indicators are affine sums of the resulting one-hot vector. Prefix and suffix sums give all remaining chain labels.

Thus the exact block-report cost is $N-r-1$ and the full chain cost lies in $[N-r-2,N-r-1]$. For arbitrary binary labels with b output bits identifying the block, equality to each codeword is a product of b affine readouts. The lower bound becomes $N-r-b$. For arbitrary fixed injective constant-bit encodings of each of three chain labels, the three codewords are affinely independent over GF(2), so each indicator is an affine readout on valid outputs. The same chain bound applies.

## Many genuine failures at once

Write l=2 for chain reports or 1 for block indicators. Suppose $rk>t+r+l$ for some $1\le k\le m$. Pick any k blocks and independently fix each outside block to any of its $2^r-1$ dead patterns. On this subcube the decision has degree rk and the tested sum has smaller degree. Their XOR has odd truth-table weight because the coefficient of its full monomial is one. Every disagreement is a genuine YES search failure. Some malformed reports might escape the test.

There are $\binom mk(2^r-1)^{m-k}$ such subcubes. A failing input with a live blocks, a >= 1, belongs to at most $\binom{m-1}{k-1}$ of them, since every live block must be free. Therefore the number of distinct failing inputs is at least

$$\left\lceil (m/k)(2^r-1)^{m-k}\right\rceil.$$

This counts inputs, not executions or independent gate charges. Exhaustive testing within a subcube need not be efficient. For a distribution over circuits with the same budget the same lower bound holds in expectation, so some YES input has failure probability at least this bound divided by $2^N-(2^r-1)^m$.

## Why the final NO branch remains different

For this restriction a shared decision circuit uses N-1 ANDs by computing all products and their OR. The full degree proves optimality. The NO condition itself is the conjunction of m local dead-block tests. The same circuit supports every restriction in the counting proof. On a dead input the backwards identity is automatically zero and certifies no historical action of a solver. A general adversary cannot infer a computation trace or a superpolynomial cost from the number of failures below a linear threshold. No transfer to the self-referential verifier, unrestricted superpolynomial bound, or oracle barrier escape is claimed.
