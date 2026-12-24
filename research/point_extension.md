# GCR-7 | Extracting a wrong input and the exact cost of a point extension

24 December 2026. Scoped unconditional results. P versus NP remains open.

## Exact identity

On a finite core domain X with at least two elements, grant any list F of Boolean features of x for free, including raw input coordinates. Allow arbitrary XOR, constants, sharing, cancellation and fan-out. Write m_F for minimum additional binary AND count. For any a in X, t independent bits v and any b of length t,

$$
m_F([x=a][v=b])=t+m_F([x=a]).
$$

The left side also gets v for free. The upper bound multiplies the core indicator by the t literals. For the reverse direction process the proposed circuit in topological order. Maintain the original tags as an affine function of the current free tags, F and earlier surviving products. At an AND, both operands have constant linear parts in the free tags. If neither uses them, retain the product as a core-only function. Otherwise choose a dependent operand and fix it to its value at the distinguished input (a,b), solving for one free tag. Delete the product everywhere, replacing it by zero or the other operand. Each substitution uses only earlier surviving gates. The remaining free original coordinates give an identity minor. Thus every core fiber remains nonempty, the distinguished input survives, and the direction matrix is common to all fibers.

At termination the output is affine in surviving tags with constant slope. If two or more survive, the target on the distinguished fiber is a singleton, impossible for an affine function. If one survives, its required slope is one on that fiber and zero on any other fiber. Hence all t pivots occur. The surviving output equals the core indicator since the distinguished point survives and every other core requires zero. This proves the identity. A one-element core would invalidate the slope argument.

## Constructive refutation with slack

Let h be a nonnegative integer and S a list of distinct core points containing a. Suppose evaluation rows on S sum to zero over GF(2) for all squarefree feature monomials of degree at most h+1, including one. For ANY supplied circuit using at most t+h products, a wrong input can be returned in deterministic polynomial time in the circuit and explicit feature table on S. The algorithm need not enumerate the tag cube.

Run the pivots above, without assuming correctness. Lift test points through the recorded substitutions and evaluate the original circuit.

* With two or more surviving tags, test the four points of a plane through the distinguished point in its fiber. The affine output has even parity and the target odd.
* With one surviving tag, test both extensions over a and one other point of S. The two output slopes coincide and the target slopes differ.
* With zero surviving tags there are at most h surviving ANDs. Their output polynomial in the formal features has degree at most h+1. To see this, replace the first product by a formal bit, apply induction and substitute back into a multilinear polynomial, raising degree by at most one. The output therefore has even parity on S while the target has odd parity. Test the unique lifted extension of each row.

At most max(4,|S|) final candidate points suffice. The algorithm also evaluates the distinguished trace to choose pivots. Affine forms can be maintained as coefficient vectors over core features, surviving products and free tags. All operations are polynomial even with shared subcircuits. This is white-box extraction. It gives no oracle-only query bound.

## Applying this to the original circuit

Use the [parallel flats construction](parallel_flats.md) on a prefix of any proposed circuit. Record the actual number p of independent pivots instead of charging all tag-reachable gates. Each pivot restricts a tag operand to zero. For k original tags, keep t=k-p free. All prefix wires are affine in those tags and M core features, where M can be reduced to their affine rank on a selected row list (include the original core inputs). For a prescribed target, choose pivot constants through that target instead. The restricted target is exactly one point in the new parameters. When testing a baseline XOR correction, XOR the retained baseline back for free.

If the remaining suffix contains at most t+h products and the target row is in the span of the other rows after the degree h+1 lift (constant included), the preceding algorithm returns an actual error of the original circuit. No external demand to make a repair is required. For a prescribed target, both the directions and the dependence test may depend on it. One cannot choose a different target after inspecting a target-dependent prefix and reuse the conclusion.

For a common preprocessing DAG before the target is selected, put

$$
D=\sum_{i=0}^{h+1}\binom M i .
$$

If more than D distinct core rows remain after excluding the projection of previously repaired points, Gaussian elimination on D+1 of them supplies S. Choose any point above S on the restricted graph. The extracted error avoids those previous repairs. This search and verification are polynomial for fixed h. For growing h the lifted matrix may be large. The exact identity itself needs no lift and holds for every h. On the reversible half-clique slice, set outside edges to zero and use the target's complement as the internal translation mask. On the forced equality template all settings give satisfiable instances with a unique answer. A wrong clique decision on an isolated slice need not be a false negative.

## Matching space tradeoff for late inputs

With no preprocessing access to the t tags, supporting every point in t+h extra ANDs is exactly equivalent to supporting every core point in h extra ANDs. With n core bits and s preprocessing products this requires D at least 2^n for M=n+s by independence of the point indicators. For r=h+1 between 1 and n, the binomial bound gives

$$
(r/e)2^{n/r}\le n+s\le r2^{\lceil n/r\rceil}
$$

where the upper bound is achievable for the minimum preprocessing cost. Partition the core into r balanced blocks and store all nonsingleton monomials within blocks. Each local point indicator is free by XOR. Multiply the r indicators and then the t tag literals. Thus the exponential dependence is on the slack even when t is large. At h=0 the exact minimum is 2^n-n-1.

## Limits and checks

The direct test can fail for every cut in a correct circuit. Indeed the indexed equality function on n+t data bits has an optimal n+t-1 product chain of affine comparisons, by degree after fixing the target. Consequently no argument can force the stated cut conditions for all polynomial circuits on that template. A cut on a hard domain would need a separate structural theorem. Reusing an already eliminated coordinate invalidates the identity-minor count unless its new freedom is independently justified. No oracle or algebrization barrier is claimed to be crossed.

A small simulation checked 2,700 random XOR-AND circuits for h=0, two core bits with raw features, all four core rows, and t from 0 through 8. It enumerated the small fibers to simulate the restrictions and found an error in the indicated final tests each time. This checks examples only.

Background: [Find and Boyar](https://arxiv.org/abs/1407.6169), [On the limits of gate elimination](https://doi.org/10.1016/j.jcss.2018.04.005), [reversible edits](reversible_guard.md). No priority claim.
