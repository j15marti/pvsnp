# Framed OTR-345-v3: one error, local paths and same-input nonlinear cost

Unconditional scoped result. [Checks](check_v3_same_input.py). Combines the [cube](otr_v3_cube.md) with reverse pivots from [U3751](otr_random_cost.md). Compare the [per-seed product theorem](v3_products.md). No separation or publication priority claim.

## Same data, no product-domain assumption

Let x range over any nonempty promise Y. Allow common free input features H(x), possibly just x. A required vector Q of length D is generated in order by D binary ANDs with free affine operations on H and earlier products. Take Q to be those product bits. Assume 1 and H span a space modulo which Q's coordinates are linearly independent as functions on Y. H itself need not be independent. Let R(x) be any additional nonempty witness relation on this very same Y, with no independence condition between R and Q.

In a single fixed XOR-AND DAG with independent fair coin **inputs**, arbitrary fan-out and retention, write B_Q(p) for least AND cost of finding an R-witness given H,Q for free, with probability at least p on each x. Let T(p) require both Q and an R-witness given only H. Then for 0<p<=1,

$$T(p)=\min_{0\le j\le D,\ 2^j p\le1}\{D-j+B_Q(2^j p)\}.$$

This extends the independent-padding argument by providing the correct nonlinear features to the residual circuit instead of specializing their underlying data. The residual may become easy. No charge is made for a computation twice.

**Upper bound.** Evaluate the first D-j products, guess the entire remaining suffix with independent fair bits and feed this vector into a fresh residual solver. Correct guesses occur with probability 2^(-j) regardless of correlations in Q.

**Lower bound.** For an s-product solver write predicted Q as A(H)+CU+MG, where U denotes the coins, G the ordered AND outputs and A affine. Put j=D-rank(M) and take a full row basis L of the left kernel. Success implies

$$LCU=L(Q+A(H)).$$

LC has rank j. Otherwise a nonzero row combination cancels every coin and gate. Positive success at each x makes the resulting nontrivial parity of Q affine in H everywhere on Y, a contradiction. For each x the equations thus hold on exactly a 2^(-j) fraction of tapes. Given H,Q, sample those tapes uniformly by taking free coin coordinates and solving for pivots affinely. Conditional success is at least 2^j p.

Now row-reduce the output equations MG=Q+A(H)+CU using reverse gate order. Each of D-j pivots expresses a gate in terms of H,Q, conditioned coins and strictly earlier gates. Substitute in increasing order, rewrite every surviving operand and residual output and delete the pivot products. On initially successful runs all values agree by induction, even if a pivot had arbitrary fan-out. The residual costs at most s-D+j. This proves the claim. All rewrites use polynomial-time linear algebra given the DAG. This proof does not assume an oracle for deciding the promise independence hypothesis.

For p>1/2 the charge is exactly D+B_Q(p). At p=1/2 and D>0 it is min(D+B_Q(1/2),D-1+B_Q(1)). A tape choosing the whole DAG externally for free is a different cost model.

## Recursion and ceiling

Take several batches in sequence, with each batch independent modulo all prior free columns and affine inputs. For p>1/2 the charges telescope to the sum of their sizes plus the last residual cost. For general p at most floor(log2(1/p)) total missing pivots can be paid by conditioning, since the conditional thresholds multiply. Equivalently apply the theorem to the concatenated vector. Affine dependence can be removed batch by batch if the redundant columns are affine in earlier ones on the promise. Repeating an identical batch adds nothing. This accounting is additive even when the same bits are used at every level.

If Q is available only by affine projection of the requested output, the extraction still gives the corresponding lower bound with the residual tasked to return that output. The upper bound requires that a residual answer and Q suffice for free output assembly. For a general expensive Q the lower bound still holds, but the constructive upper bound needs the stated product order.

## A literal one-error v3 realization

Use the [cube compiler](otr_v3_cube.md) with a fixed verifier circuit on data x and optional guessed witness bits. The verifier may use products of x. Add coordinates for the desired ordered products. Inactive nonmode outputs must be zero. For each data bit use width-5 opcode 10000 or 10001 according to x_i, selecting the corresponding mode bit itself as both operands. For actual switching one may instead take inactive sources equal to the mode, active sources equal to the root mode, and both selectors equal to the local mode. On a full solution the modes are one. The single variable opcode bit is affine in x. For each product use addressed AND with inactive operands the mode and active operands the requested earlier sites. Direct monomials built by adjoining one variable per step suffice. Leave the original input-guess, verifier, feedback, copy and mode checks in place. Size the cube using all nonmode sites. No new opcode or new independent data is needed.

Every complete repair now contains Q on original data x. The unique initial failed check and the local cube path bound still hold. For the exact formula let R include **all** remaining computational coordinates, including intermediate gate values. Every successful repair projects to Q,R and vice versa by affine copying, constants and complementation. The frame and initial candidate are affine in x, and x is read at fixed opcode positions. Thus the formula applies to whole-mask production, including direct global replacement. For an arbitrary verifier the independence condition must be checked on YES data. For example take a total relation requiring equality of a guess to a specified function of x, so Y is the whole cube. Independent squarefree monomials then qualify.

## Small example

On three bits require ab,bc,ac,abc, computing abc from ab. The same data feed a residual task returning a xor b xor c. Its free-feature cost is zero. Complete success strictly above half costs four ANDs and half costs three. The latter guesses the last product. An extra copy of abc adds zero. For a nonzero residual instead charge ab,bc,ac first and let the residual demand abc. Even with all three free, abc is not affine in those features and needs one AND for success above half. Both decompositions give four. The bundled compiler uses the identity acceptance test (constant YES in the active branch) and the latter product chain.

## Limits

The simultaneous-error bound concerns paths, not unrestricted solvers. The global nonlinear cost counts required explicit coordinates and so cannot by itself exceed frame length. The construction still admits shared forward evaluation after guessing verifier inputs. The open step is forcing a large residual cost after free features, or proving an extraction for implicit computations without assuming these values are returned. Neither a superpolynomial lower bound nor an RP separation follows.
