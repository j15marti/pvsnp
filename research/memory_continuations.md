# Testing SAT witness continuations through adaptive memory

24 December 2026. Scoped unconditional refinement of [U3737](continuations.md). No class separation.

## Machine boundary

Fix a deterministic machine, a length N, a finite set X of satisfiable 3-CNF inputs, and a time cut. The compact control h includes the instruction pointer, registers, heads, halt status and output position. Put every other source of accessible information into a snapshot of M bits, including the input, work tapes, stack, caches and any accessible outputs. Constants and fixed firmware require no data probes. Count input loading, address computation, instruction execution, reads, writes, branches and output in the original clock. Halted runs may be frozen. A word read of b bits may be expanded into b bit probes. Running a verifier is charged to the solver only if it actually runs one. External testing can use the formula and candidate assignment separately.

Assume a fixed assignment format with append-only committed output. The committed positions are determined by h. A write-only prefix remains part of the checked assignment even when unavailable to the machine. For a buffer that can be revised, include its contents in the snapshot and count all reads needed for final serialization. This also handles a variable order of computing assignment bits. We give the suffix unrestricted deterministic computation between observations for the following information bound.

## Theorem 1. A common test for every adaptive suffix

For each attained control u and each possible signed clause c, form X_uc from the inputs with that control containing c and with no committed literal already satisfying c. Let r_u be the dimension modulo constants of the span of the snapshot coordinates on that control fiber. Write B(r,q) for the sum of binom(r,i) for i from zero through min(r,q).

There exists one subset T of X, of size at most

    min(|X|, sum over u,c of B(r_u,q)),

that detects every failing deterministic continuation with at most q fresh snapshot bit observations on each run. Even affine parity queries on the snapshot are allowed as one observation in the enlarged model. The bound permits arbitrary branch-dependent computations and reuse, repeated overwrites, and different valid answers. A failure is witnessed on the same signed clause. For a word machine using at most Q original word reads of width b take q=bQ. For a finite set of cuts take the union of the tests, capping its size by |X|. In particular polynomially many cuts, polynomially many controls per cut, polynomial memory and fixed q give one polynomial-size test.

Proof. Fix u. Given a transcript of the original snapshot bits inspected so far, simulate the continuation. Every write address and value is determined until the next new observation. A read of a rewritten location is answered by the last write. An untouched location is a snapshot observation unless already known. This is a depth-q decision tree, possibly after truncating unused branches. The argument assumes termination on X. Each path reaching a leaf has indicator given over F2 by a product of at most q affine answers or their complements. One can use a basis of the r_u coordinates modulo constants. Restrict to X_uc. The old literals have already been accounted for, and at each leaf the remaining assignment is fixed. The violation of c is the sum of the indicators of failing leaves because paths are disjoint. Its degree in the basis is at most q, including when the committed prefix contains every literal.

On X_uc keep a basis of evaluation rows of all squarefree monomials of degree at most q in that basis. A violation vanishing there vanishes on the fiber. Union these actual inputs over controls and clauses. The choice is independent of the continuation. This uses the row argument of U3737 with the degree of a decision tree in place of the degree of a circuit. Existence does not supply efficient discovery on an implicit domain. For an explicit truth table Gaussian elimination suffices.

**Word refinement.** For L fixed word locations of b bits each, Q adaptive word probes give the stronger alternative per control and clause

    sum over i=0,...,min(L,Q) of binom(L,i) (2^b-1)^i.

For each location take equality indicators for all but one word value. The omitted indicator is one plus their sum over F2. Each transcript specifies at most Q distinct original locations, since rereads are determined. Its indicator is a product of the corresponding equalities. Expanding omitted values gives the stated monomial count. A partially overwritten word can be simulated by querying the original word once and merging the known changes. For a fixed set of allowed unaligned windows one may count all those windows as locations, even if they overlap. The bound is polynomial for polynomial L, b=O(log N), and fixed Q. It also holds for arbitrary correlated snapshot words. On a full independent word cube these monomials are linearly independent by the tensor product of the single-word bases.

## Theorem 2. Interleaving branches and shared products

Allow each node to compute new ANDs of affine combinations of snapshot bits and earlier gate values, and to branch on any available affine combination. Allow different gates on different branches, and affine output bits from the available values on each leaf. If each path has at most p products and q branch tests, the same proof works with B(r_u,p+q+3). Here snapshot coordinates are freely available as circuit inputs. This is a separate extension of the model.

Indeed, fix a path. Multiply its q or fewer test factors by at most three falsified output literal factors. All are affine in the coordinates and the path's product values. Eliminate the last product by Boolean idempotence as in U3737, increasing degree by at most one per product. The resulting degree is at most p+q+3. The path polynomial agrees with the intended output on its path and is zero outside it. Sum over leaves and use row reduction. Only the products on one path matter for this degree estimate. This gives no bound on the total number of gates in a circuit that explicitly stores every branch.

## Sharp control and a real late-read obligation

Let M data bits range over the weight-q slice with 1<=q<=M. Put their values into tautological signs of a fixed template plus one positive unit y. At the starting cut use one control and the raw signs as memory. For each q-set S, a candidate inspects those q bits and returns y=0 precisely when all are one. It fails on exactly the input with support S. Every common test needs binom(M,q) inputs, although the constant y=1 always works. This matches the leading term for fixed q as M grows.

For a positive selector lower bound use all M-bit strings x, units forcing the data variables, and ordinary constant-width clauses forcing a prefix XOR chain whose last bit is parity. Each XOR uses the four clauses excluding its inconsistent triples. If the last bit is still due, the control is fixed, and all accessible snapshot coordinates are raw bits or functions independent of x except for a single raw bit each, every correct continuation must observe every raw bit on every path on the full cube. An unread position could be flipped while preserving that transcript. More generally on a full residual subcube of d free coordinates with those properties the lower bound is d. The example has a linear size circuit and a running parity bit defeats the late bound once it has been computed. Many such bounds cannot simply be summed when the same earlier work supplies several cuts.

## Uniformity and limits

A bounded-time algorithm can be unrolled with polynomial overhead by tracking every touched cell and using multiplexers for reads and updates. That unrolling and execution are two views of a single computation. The test above covers all alternative suffixes obeying its interface. A completely different prefix can prepare different snapshot functions or encode the answer in the control. With s control bits there can be 2^s distinct controls, and growing probe budgets can make even the word bound superpolynomial. No unconditional superpolynomial time lower bound, nonrelativizing separation or nonalgebrizing separation follows.
