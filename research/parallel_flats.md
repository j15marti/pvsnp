# GCR-7 | A succinct parity certificate after eliminating shared products

24 December 2026. Unconditional circuit statements with a specified split of the inputs. P versus NP remains open.

## A common certificate for every subsequent repair

Use binary AND with free affine operations over GF(2), unrestricted depth and fan-out. The original data are $(x,z)$, with $x$ of length $n$ and $z$ of length $k$. A fixed preprocessing DAG has $s$ products. Retain all wires. The adversary sees the DAG before selecting a target point $a$. The repair must compute the equality indicator $[ (x,z)=a ]$ as a function on the whole cube. It can specialize freely to the point. Count all new products, including any re-evaluation. A fixed, retained baseline bit can be XORed into the target without affecting the result.

This is the reversible [half-clique](reversible_guard.md) slice with $n+k$ internal edges when the size is triangular. Outside edges are zero and the edge mask is the complement of $a$. More generally a forced GCR-7 equality bit uses shifted Boolean menus, affine pins and Boolean gate constraints. No extra inputs supply nonlinear hints. Fixed witness shifts merely relabel points on a fixed core slice. If a witness depends on the varying data, the reduction needs a separate proof.

**Theorem.** Suppose at most $b$ preprocessing ANDs have a path from the $z$ pins, $k\ge b+t$, and $2^n>|E|+n+s+1$ for a listed set $E$ of previously repaired data points. There is a polynomial-time construction (in DAG, pin and list size) of a fresh point $a$ and a polynomial-size parity certificate outside $E$ defeating EVERY repair with at most $t$ new products. The same certificate works simultaneously for every target point on its support. No restriction on the functions of $x$ computed by the preprocessing is needed.

**Proof.** In topological order maintain the original tag vector in the form $z=Dv+o(x)$ with $D$ of full column rank, where offsets are affine combinations of inputs, constants and earlier surviving products. Initially $D=I$. At each preprocessing AND, its operands now have constant linear parts in the live coordinates $v$. If neither has such a part, keep its output as an additional function of $x$. Otherwise solve one operand equal to zero for a live coordinate with coefficient one. Substitute throughout and delete the product. This uses only affine combinations of earlier wires, so no cycle is introduced. The remaining original free rows give an identity minor. Each pivot uses a distinct original product reachable from a tag. At most $b$ pivots suffice. Fix surplus free coordinates to zero, leaving exactly $t$.

Every original retained wire on the resulting graph is now affine in the $t$ tags and a list of at most $n+s$ functions of $x$. This includes deleted gate outputs (zero) and all intermediate XORs. Pick $n+s+2$ distinct core points avoiding the projection of $E$, by scanning successive strings. The evaluation rows of those functions with a leading one are dependent. Gaussian elimination gives a nonempty subset $S$ summing to the zero row.

Take the union
$$
T=\{(x,Dv+o(x)):x\in S,\ v\in\mathbb F_2^t\}.
$$
It consists of disjoint parallel affine flats. It avoids $E$, and $|T|=|S|2^t$. Any repair has degree at most $t+1$ in the formal retained generators. Indeed replace its first product by a formal bit, induct on the remaining gates, then substitute the quadratic back into a multilinear representation, increasing degree by at most one. Affine substitution preserves the bound. Parity over $v$ extracts the coefficient of the product of all $t$ tags, which is at most affine in the core features. The dependence on $S$ kills that coefficient. Every point indicator centered in $T$ has parity one. Thus each repair for any such target errs somewhere in $T$, with the error location allowed to depend on the repair. This includes $t=0$.

Verification repeats the symbolic pivots and checks the selected evaluation rows. It never enumerates the flats' points. Gate IDs and parent slots can be recorded for audit. The certificate construction and checking use polynomial time, so their bounded Boolean computations can be compiled into GCR-7. Finding the actual bad input by exhaustive search can still be exponential.

**Overlap and probability.** For $S=\{x_0,\ldots,x_{2h-1}\}$, XOR the indicators of the affine spans of flat zero with each other flat. Each span is exactly the union of the two flats over GF(2). Their common flat occurs an odd number of times, yielding $1_T$. To count targets, take all core rows outside the projection of $E$. At most $n+s+1$ rows belong to no dependence, since those rows are independent. Thus at least $(2^n-|E|-n-s-1)2^t$ different targets have certificates. With $k=b+t$ this gives a fraction near $2^{-b}$ when the excluded fraction and feature density are small. This bound counts targets, not errors per target.

**Sharp threshold in a subfamily.** For $b=0$ and $k=t$, preprocess the indicator of one specified core point in $n-1$ gates. Its full extension to a specified tag value needs at most $t$ additional products. Thus no assertion about every target follows. Conversely if all core indicators are retained, all targets cost at most $t$. In fact for $b=0,k=t,E$ empty, supporting all targets within budget requires at least $2^n-n-1$ preprocessing products by the row argument. This is attained by building each nonsingleton core monomial once from a smaller monomial, then expressing each core point by free XOR and multiplying by the tag literals.

## Why verification needs the structured construction

For any fixed $r\ge1$, checking that the full cube annihilates all products of at most $r$ retained features is parity-P complete, even when every wire of a preprocessing circuit is included. Membership follows by checking polynomially many parities for fixed $r$ (combine evenness bits by AND, realized by independent witness tuples, and complement by one extra accepting path).

Given a circuit $f(x)$ on at least two bits, add $r$ new bits $u_1,\ldots,u_r$ and one AND $u_1 f(x)$. Retain all inputs and wires. In a product of at most $r$ features, full-cube parity requires all $u_2,\ldots,u_r$ as factors. The remaining factor can contribute nonzero parity only through $u_1 f(x)$, yielding exactly the parity of $f$. Thus universal annihilation is equivalent to even parity of $f$, complete by parsimonious circuit encoding and complement closure. The target indicator of the all-ones point always has odd parity. This concerns checking a supplied support, not finding a different certificate. Finite check over all 256 three-bit truth tables and r=1 through 4 verified the factor calculation with the function bit supplied as one feature.

## Static obstruction and open step

A single indexed equality circuit costs $n+k-1$ ANDs using affine comparisons followed by a product. Its degree on a fixed mask gives the matching lower bound. With $k=t$, the certificate forces more than $t$ additional gates for some mask even when the baseline stores arbitrary polynomially many core-only features. The indexed circuit simply spends the linear cost. On the full translated half-clique problem, affine translation followed by the original solver preserves minimum AND cost exactly, by fixing the mask for the reverse inequality. A hard restoration from a fixed trace does not force a static solver to use that trace.

The pivots use input directions. Once all directions are entangled with many more products the guarantee can become vacuous. Neither repeated payments on different traces nor the number of certificate points can be added to the minimum size of one circuit. A further theorem would need to constrain the global evaluator itself. No nonrelativizing or nonalgebrizing separation follows.

Related work: [adaptive products](adaptive_products.md), [single-output repair](repair_split.md), [Find and Boyar](https://arxiv.org/abs/1407.6169), [limits of gate elimination](https://doi.org/10.1016/j.jcss.2018.04.005), [parity counting notes](https://mitsoul.org/resources/18-405/18-405_Spring2024_lecture.pdf). No priority claim.
