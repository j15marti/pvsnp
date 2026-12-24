# High-degree loss before two-anchor elimination

24 December 2026 · [Checks](check_filtered_loss.py) · [Model](audit_groups.md)

These are unconditional bounds. They do not prove a superpolynomial lower bound.

## 1. An actual high-degree loss plus disjoint subsequent deletions

Use the fixed-slot selector model of [U3729](two_anchor.md), with $b=\lfloor\log N\rfloor$, $t=2^b$, $M=M(N)=\lfloor N/(3(b+1))\rfloor$. All logs are binary. Let $L\le N/2$ with $L\ge2$. Choose $1\le R<M-M(L)$, set $D=M-M(L)-R$ and assume $D$ is large. Write

$$
a=b-2\lceil\log b\rceil,\quad K=a\lfloor(M-2^a-R)/2\rfloor .
$$

Assume $a\ge1$ and $1\le d<K$. These conditions and the table space condition of [U3731](rank_budget.md) hold for all large $N$ with $R\le M/2$ and suitable $d$.

Take any correct selector with $s$ binary ANDs and free affine operations, including all sharing and cancellation. Let $V$ be its gate span with all affine functions included on the satisfiable domain $Y$. Write $P_d$ for the space of degree-at-most-$d$ functions restricted to the relevant domain. Define

$$
h_d(V)=\dim V-\dim(V\cap P_d),\qquad
r(V)=\dim V-\dim P_1.
$$

Reserve $R$ slots as repeated negative units at distinct fresh indices. Restrict the other $M-R$ slots to a free template on the remaining indices, with their ordinary $b$-bit fields and the promise of legal indices and satisfiability. Fix the tail. This is an affine inclusion of the template's promise into $Y$. Call the restricted span with its affine columns $V'$. Then

$$
h_d(V)-h_d(V')\ge R,\qquad r(V)-r(V')\ge R,
$$

and

$$
s\ge s(L)+R+2D\log D-O(D\log\log D).
$$

**Proof.** Affine pullback sends degree at most $d$ into degree at most $d$ and gives a surjection on the images of the two spans modulo that space. In particular it cannot raise the quotient dimension. Every nonempty parity of the $R$ designated output coordinates has degree at least $K$ on $Y$ by [U3731, Section 2](rank_budget.md). Those outputs are in $V$, are independent modulo $P_d$, and vanish on the restricted template. This proves both loss estimates, using $d=1$ for the second. They hold even if the implementation was not minimal.

Apply the topological compression of [U3655, Theorem 1](../latex/HC69/HC69.tex) simultaneously to the restricted outputs. The resulting circuit uses at most $r(V')$ ANDs. It works for every legal satisfiable template input. Put the $R$ pinned indices at the very top of the universe. The lower half accommodates the old formula by zero extension. The upper half below the pins accommodates the aligned blocks in [U3729, Sections 3–5](two_anchor.md) since $R+D=O(N/b)$ and the blocks can start at the half boundary. Fill unused slots by tautologies. With $D$ available slots the two-anchor argument deletes at least $2D\log D-O(D\log\log D)$ products from this already compressed circuit while retaining every old YES input. Thus the second deletion count is disjoint from the first. Use $s\ge r(V)$ to conclude. $\square$

In particular the sum of the quotient dimensions over $1\le d<K$ drops by at least $R(K-1)$. With $R=\lfloor M/2\rfloor$ and fixed $L$ this is $\Omega(N^2/\log N)$. This is a sum over thresholds, not a gate count. A single gate can contribute at every threshold. Dividing by $K-1$ recovers only the original linear-in-$R$ charge.

This trades some of the total guaranteed deletions for a certified high-degree component. It does not beat U3729 on total count. The two rank losses of size $R$ refer to the same outputs and must not be added to one another. Nor is the second deletion count automatically a high-degree loss. The triangular substitutions can be nonlinear in the old input.

**Exact boundary of the inference.** If the larger rank is $h$, the affine phase guarantees a fraction $R/h$ when $h>0$. On a near-length step with $R$ pins this is insufficient to beat a budget of order $R/M$ when $h$ is much larger than $M$. The auxiliary template is not automatically the next canonical optimum. [U3733](rank_budget.md) budgets the total rank through the smaller selector cost. It does not assert that minimizing total size also minimizes $h_d$.

## 2. What the satisfiability promise can remove

On the original unrestricted fixed-slot domain [U3730](yes_kernel.md) identifies the entire kernel through degree $7(b+1)-1$. In particular for a degree-$d$ subspace of dimension $u$ modulo affine functions on the full cube, where $1\le d<7(b+1)$, the dimension surviving on YES is at least

$$
u-\binom M2\sum_{j=0}^{d-5(b+1)}\binom{N-5(b+1)}j .
$$

An empty sum is zero. This applies again at the final full smaller encoding with its own parameters if the resulting functions have the required degrees. It cannot be imported unchanged to the intermediate template with excluded indices. U3730 bounds a loss from above. Using that estimate as a lower bound on deletions would reverse the inequality.

For an extension to larger contradictory cores, allow the number of slots to vary independently of the width as in U3730, with every identifier legal. Let $\delta_r(M,b)$ be the smallest degree of a nonzero Boolean function supported only on UNSAT strings having **no** unsatisfiable subformula of fewer than $r$ slots. For $2\le r\le M$, $r\le 2^{b/8}$ and sufficiently large $b$,

$$
(2r+1)b-O(r\log(rb))\le\delta_r(M,b),\qquad \delta_r(r,b)\le (2r+1)(b+1)+(r-1)\lceil\log(r-1)\rceil .
$$

The minimum exists by padding a minimal chain with tautologies and taking a single input indicator. The upper bound is for the isolated $r$-slot problem. In particular the leading coefficient there is exact for each fixed $r$. Extra unrestricted slots could introduce smaller cores. This is a support theorem, not a claim that the full ideal has generators of those degrees.

**Upper bound for $M=r$.** Use $r-1$ literal representatives $L_i$ in distinct fields. Require the $r$ slots to form the chain $L_1$, then $\neg L_i\lor L_{i+1}$ for $1\le i<r-1$, then $\neg L_{r-1}$. Repeat literals to fill slots. The remaining $2r+1$ fields are prescribed by affine bit equalities. Distinct prefixes of length $\lceil\log(r-1)\rceil$ on the representatives force distinct variables. The chain is minimally unsatisfiable, as deleting any link allows a true prefix and false suffix, with the analogous constant settings at the ends.
**Lower bound.** Let the degree be $d$. We may assume $d\le (2r+1)b$. Keep only the slots touched by one maximum-degree monomial and fix all other slots to tautologies. This monomial survives since no strict superset occurs. Fix ignored tail bits to keep a nonzero function. There are $k\le d$ free slots and the support has relative size at least $2^{-d}$ by summing over a highest-degree monomial.

At any support point take a minimally unsatisfiable subformula. It has $j\ge r$ slots and uses at most $j-1$ variables by [Tarsi's lemma](https://www.ac.tuwien.ac.at/files/pub/szeider-jcss-2004.pdf). To see the latter, choose a subset of clauses maximizing the number of clauses minus the number of neighboring variables. The maximum is positive by Hall's theorem, since a matching covering all clauses would satisfy them. The remaining clauses can be matched to variables outside that subset by maximality. Thus the subset is itself UNSAT and minimality makes it the entire core.

With $q=2^b$ a union bound on uniform free fields gives

$$
2^{-d}\le\sum_{j=r}^k\binom kj q^{j-1}((j-1)/q)^{3j}
\le 2q^{-1}(k^4/q^2)^r .
$$

The last ratio is below $1/2$ for large $b$ in the stated range. Taking logarithms gives $d\ge(2r+1)b-4r\log k-1$. This proves the lower bound. $\square$

## 3. Simultaneous survival despite the three tests

A control shows what cannot follow from the three numerical constraints alone. Start with a correct selector on the full domain. Adjoin observations consisting of the products $G m$ where $G$ is the product of $d+1$ distinct free bits and $m$ runs over the degree-$p$ squarefree monomials on another $n$ free bits. Choose these bits from first literals of untouched old slots. The other two literals in each such slot can be fixed opposites, so there is a YES cube with all these bits free. Use $d=O(\log N)$, $p$ fixed and $n$ a positive constant fraction of the smaller input length.

Both before the pins and after the final substitution these observations span $\binom np$ dimensions modulo degree at most $d$. Restrict to the indicated cube and use distinct top monomials. All higher-level construction slots are disjoint from the old fields. The monomials can share $G$ and all smaller partial products at total cost $O(d+n^p)$. Thus a polynomial-sized space of arbitrarily high fixed exponent survives these particular tests without loss. The same observation works for linear $d$ when there are enough free bits.

These auxiliary observations are redundant for SAT. They are **not** a counterexample for a minimum selector. They show why information about actual necessity for the assignment outputs is required. In particular an argument that counts arbitrary internal dimensions without using minimality cannot force a constant fractional loss just from the displayed pins, sparse-parity bound and promise identities.

## 4. Uniformity and oracle tests

[U3733, Section 6](rank_budget.md) allows a uniform contradiction to target one printer of canonical minimum circuits under equality. The pin argument above works independently of the printer and does not constrain how it chooses shared gates. The parity and promise identities concern witness values and persist even for oracle-computed witnesses. The deferred deletion depends on binary gate structure and the resulting ordinary linear bound fails under the [one-bit oracle test](two_anchor.md). None of these facts establishes a complete nonrelativizing or nonalgebrizing separation.

Run the linked checker with Python 3 and assertions enabled. It tests the isolated chain, its degree, and retention on small cubes.
