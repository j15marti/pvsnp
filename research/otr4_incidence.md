# Reducing the loss in adaptive prefix deletion

Scoped unconditional refinements of [U3759](adaptive_prefix.md) using [U3758's five-bit OTR-4-v2 interface](otr4_matrix_prefix.md). [Finite checks](check_otr4_stability.py). The first refinement changes only the proof distribution. The second uses different linear maps at the same raw input dimensions. Neither removes more than a linear number of gates.

## Common transfer

Use a fixed polynomial-size verifier for a child search relation on $k$ data bits. On parent inputs $(x,y)$, with $y$ a nonzero $r$-bit vector, the child data are $L_y x$, with $L_y$ of full row rank $k$. Every parent answer projects by fixed wires to a valid child answer and each child YES has a valid extension on every encoding. All frame input pins are affine in the raw data and controls. As in U3759, allow an input-independent distribution on circuits with at most $q$ binary ANDs each, with unrestricted affine wiring, retention and sharing. Success $p$ is required on every YES input jointly across output bits.

For *any* probability law $\mu$ on the allowed controls put

$$ \rho=\max_{v\ne 0}\Pr_{y\sim\mu}[v\in\operatorname{row}(L_y)]. $$

For $0\le t\le q$ a parent solver yields a child mixture costing at most $q-t$ with worst-YES success at least

$$ \max\{0,p-(2^t-1)\rho\}. $$

Indeed, fix the circuit and use U3759's adaptive splits through the first $t$ gates. On a branch the old labels are affine in the free coordinates with slopes independent of $y$. If any operand has a nonzero slope, split on one such operand and solve a pivot, even if its mate is constant on the branch. This preserves slope independence. If both slopes vanish no split is needed. A leaf has direction independent of $y$, annihilator $H$ of dimension $a\le t$ and unconditioned mass $2^{-a}$ at each $y$. The probability that $H$ meets the row space nontrivially is at most $(2^a-1)\rho$.

Sample the circuit, control and unbiased path before seeing child input $z$. On a good leaf solve $L_y x=z$ by affine substitution with remaining free coordinates sampled uniformly. On a bad leaf return a dummy answer. For comparison, sample the circuit independently of $y$ and uniform $x$ conditional on $L_y x=z$. Each good leaf has the same conditional mass $2^{-a}$ because its map is onto. Thus all good contributions match for every fixed $z$, and the remaining mass is at most the stated loss. A deterministic exact parent needs only one good leaf and control for an exact section when the loss is below one. These are existence statements about circuits, with no uniform section-finding requirement.

## 1. Unchanged sliding rows

For $r\ge2$ use the original $k+r-1$ coordinates of $x$ with $z_i=\sum_{j=0}^{r-1}x_{i+j}y_j$ for $0\le i<k$. Interpret coefficient vectors as binary polynomials, with constant term first. The transpose sends $u$ to the ordinary polynomial product $uy$. It is injective for nonzero $y$.

The original maximum incidence $M$ over all nonzero controls need not be $O(r)$ when $k=r$. At $k=r=11$, let $v$ be the product of all five monic irreducibles of degrees one through three. Its degree is ten and it has 32 divisors. Every divisor and complementary factor fits, giving 32 controls through this vector, above $2r$. For an infinite family take all irreducibles through degree $d$, with count $s$, and set $k=r=1+\deg v\le 1+ds$. Then $M\ge 2^s$, with $s$ growing at least exponentially in $d$ up to a polynomial factor as shown below. This does not contradict U3759's $2^k-1$ bound.

Instead, choose $\mu$ uniform on monic irreducibles of degree $D=r-1$. If a nonzero $v$ lies in the row space then $y$ divides $v$. Distinct such divisors cost $D$ degrees apiece, so

$$ \rho\le\frac{\lfloor(k+r-2)/D\rfloor}{I_D}\le\frac{2(k+r-2)}{2^{r-1}}, $$

where $I_D$ counts the irreducibles. For completeness $2^D=\sum_{j\mid D}j I_j$, by partitioning the elements of the field of size $2^D$ by their minimal polynomial degree. Each irreducible of degree dividing $D$ supplies exactly its degree in distinct roots. Proper divisors contribute at most $\sum_{j=1}^{\lfloor D/2\rfloor}2^j\le 2^{D-1}$ for $D\ge2$, and $I_1=2$. This proves the bound.

Thus for $k$ polynomial in $r$ one can delete $r-O(\log r)$ gates with inverse-polynomial loss, choosing the logarithmic margin to suit the required exponent and assuming enough gates to delete. More explicitly, $t\le r-2-\lceil\log_2(k+r-2)\rceil-c$ gives loss at most $2^{-c}$. The parent must work on every control, hence also on this subset. This argument would need revision for an average-input solver.

## 2. Different rows at the same raw dimensions

Suppose $1\le k\le r$, $r\ge2$. Use a field $K$ of size $2^r$, a fixed linear injection $J$ of the $k$-bit space into $K$ and a binary linear projection $\pi$ of $K$ onto $r-1$ bits with one-dimensional kernel. For nonzero $y\in K$ take

$$ L_y^\top u=(u,\pi(yJ(u))). $$

The first coordinates give injectivity. For a fixed nonzero vector $(u,w)$ in the image, $u$ must be nonzero, and multiplication by $J(u)$ permutes the field. Each $w$ therefore gives at most two controls. For $w\ne0$ there are exactly two. Uniform nonzero controls yield

$$ \rho=\frac{2}{2^r-1}. $$

For $t\le r-1-c$ the loss is at most $2^{-c}$, with $c$ a nonnegative integer. This incidence maximum is optimal for uniform controls at these dimensions when $k\ge2$. Indeed $(2^r-1)(2^k-1)>2^{k+r-1}-1$ for $k,r\ge2$, so some nonzero vector must appear twice. This proves optimal maximum multiplicity, not optimal transfer loss. For background on subspaces with disjoint nonzero parts see [Partial Spreads in Random Network Coding](https://arxiv.org/abs/1306.5609).

To implement the parent, give affine data sites for $x=(a,b)$ and $y$ by U3758. Row $i$ is $a_i$ plus the inner product of $b$ with $\pi(yJ(e_i))$. The latter vector is a fixed linear map of $y$. Hardwire its binary coefficients, never products of variable input bits, into the frame layout. XOR of two earlier bits uses word 00010 with first two operands reading one bit twice and route to the other bit. An AND accumulated into a parity uses the same word with two distinct operand positions and route to the old accumulator. Selector zero chooses opcode 0001. Use at most $O(kr^2)$ sites plus the verifier, with logarithmic address overhead. These extra intermediate witness sites are charged. Field bases are fixed at each length. The conclusion is nonuniform.

Both constructions allow U3759's witness-selected pairs for $k=2d$ by computing all rows and reading row $2i$ or $2i+1$ according to the child witness bit in the verifier. Surjectivity is required for the entire $k$-bit vector before selection. In either construction the kernel dimension of $L_y$ is $r-1$. A leaf of codimension greater than $r-1$ cannot map onto the child. Constant or already affine gates may disappear without a split, but the argument does not force such savings. The polynomial cost of producing the rows precludes a superpolynomial lower bound from these rows alone.
