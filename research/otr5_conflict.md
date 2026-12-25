# Conflicting obligations on overlapping inputs

[Checks](check_otr5_conflict.py) | [Earlier sharing example](otr5_overlap.md) | [U3821](OTR-5.tex) | [U3708](witness_gcr_overwrite.md)

## One answer bit

Let X,Y be m-bit strings. On region i, X is either zero or the ith unit vector, with Y unrestricted. Require the bit F=X dot Y over F2. Every two distinct regions intersect on all 2^m inputs with X=0 and agree there. Each individual region costs exactly one AND, since F=X_i Y_i there and a nonconstant product of independent bits is not affine. On their union the exact cost is m, even if the circuit is arbitrary elsewhere. Compute all m products and XOR for sufficiency. No simultaneous answers are requested.

## General slope lemma

Let X be uniform on a finite set D of size M, and Y independently uniform on m bits. Require the single bit a(X) dot Y XOR h(X). Even grant every function of X free. For a fixed XOR-AND circuit with q binary ANDs and free affine operations, define K_q as the largest number of X in D whose slopes a(X) lie in any affine subspace of dimension at most q. Then

    Pr[correct] <= 1/2 + K_q/(2M).

Take the earliest AND having an operand with nonzero Y slope. All earlier ANDs depend only on X. Its chosen operand is L(Y) XOR g(X) with a fixed nonzero linear form L. Condition on this bit, which is fair independently of X. Solve for one pivot Y coordinate. The remaining coordinates stay uniform independently of X. The gate becomes zero or its other operand, saving one AND. Substitution is affine in the remaining Y with fixed linear part, plus free functions of X. Repeat separately on each branch.

At a leaf of depth d<=q, original Y equals B W XOR c(X), where B has full column rank m-d and W is uniform independent of X. X remains uniform. The output has one fixed W slope v, regardless of X. The true slope is B^T a(X). Unless these agree the answer is correct exactly half the time. The equality restricts a(X) to an affine flat of dimension d. This proves the bound after averaging leaves and independent random tapes. Exact solvability requires the affine dimension of the slopes in ANDs. It also suffices with free X functions by expanding in a basis of slope differences and using one AND per basis direction.

For D={0,e_1,...,e_m}, a(X)=X, h=0, the slopes are affinely independent. Thus K_q=min(q+1,m+1). Exact restoration needs m gates. If per-input bit correctness is at least 1-epsilon then q>=m-2 epsilon (m+1). This is tight in average success by computing q fixed products and guessing zero elsewhere. The estimate is for bit prediction. A verified search solver with success only 1/2 need not contradict it. On guaranteed YES inputs one can amplify by verifying repeated proposals, charging all extra gates.

## A larger family on the same data

For masks b use overlapping regions D_b={0,b}. Individually each nonzero b costs one AND by taking any X coordinate in its support times b dot Y. Across all masks the slopes fill the cube, so K_q<=2^q and absolute average advantage is at most 2^(q-m-1) for q<=m (apply the same bound to the complemented output). Exact cost is m. Here exponentially many regions force only linear cost. Each fixed nonzero b is a public parameter for the individual circuit and is absent from the universal circuit.

## Encoding

Use fixed U3821 blocks, one constant option per X,Y bit with corresponding value and opcode, then two options in increasing value order per product and XOR role computing the dot product. No final test is needed. The serialized bits are affine in the data. The last binary start has two fixed possible values, so a differing bit decodes the answer up to complement. Every output position bit is affine in its role value. Thus the full linked position task has exactly the stated exact costs on the unit regions and union. For arbitrary mask regions the individual one-gate statement only concerns the scalar projection, since the full trace may need additional products.

In U3708 pin X,Y as affine data and enforce product variables by constant-size clauses and XOR by affine equations. For each clause use the three selectors with odd parity, pair exclusions and selector-implies-literal checks, starting and ending at state one. Zero is absorbing. Any accepting replay gives the true dot product in a designated cyclic bit (complement the low bit of U=1+w). The lower bound transfers to full restoration. A linear upper bound follows by choosing the first true literal per clause. On a unit region only one product check has two varying inputs, all other product checks can select a true literal using at most one varying bit per clause, hence free affine operations there. Functions of the two active bits use one shared product. The numerical extension uses two fixed values per bit. These statements assume the U3708 affine background and witness convention, not a requirement to output additional arbitrary machine traces.

## Scope

The lower bound concerns one universal circuit answering one input at a time, including arbitrary sharing, cancellation and retention. These restricted instances are all satisfiable, so they say nothing directly about decision hardness. The slope dimension is at most the number of Y bits. A superpolynomial conclusion would require a different invariant or a further argument.