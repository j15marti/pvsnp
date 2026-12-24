# Stability of hidden products under extra gates

Scoped unconditional results for the five-bit, three-register OTR-4-v2 frame. [Finite checks](check_otr4_stability.py). Compare [U3753, Sections 2 and 3](compressed_pairs.md) and [U3756, Section 3](otr4_merge.md). U3753 establishes the exact optimum and a logarithmic-excess escape for a different compression. Here a linear number of extra ANDs is necessary and sufficient to erase the entire hidden product space on a family of triples. This is a statement about exact computation. Section 5 shows a sharp failure at one extra gate with errors.

## 1. Task and resource

Work over the binary field. Let $n=3g$ with $g\ge1$. There are $2n$ independent data bits and $P_i=x_i y_i$. For each successive triple of products, numbered locally, return only

$$ (P_1+P_2,\ P_2+P_3). $$

Write the answer as $F=MP$. A single deterministic circuit must work on the full cube. Charge binary AND gates with affine operations, fan-out, retention, arbitrary depth and cancellation free. Work in the space of Boolean functions modulo all affine functions. Write $V$ for the span of the AND labels, $P^*$ for the span of the $n$ individual products and $R$ for the span of the answers, of dimension $2g$. For an exact circuit define

$$ h=\dim(V\cap P^*)-2g. $$

This is a dimension of affine readouts beyond the answers. No specific wire or common choice of readouts across all circuits is claimed.

**Theorem.** The minimum cost is $n$. Every exact circuit using at most $n+e$ ANDs has

$$ h\ \ge\ \max(0,g-2e). $$

For each $0\le e\le g$ there is a circuit with $n+e$ gates and $h=g-e$. Thus the cost above optimum for $h=0$ lies between $\lceil g/2\rceil$ and $g$.

## 2. Eliminating exceptional output directions

More generally let $M$ be any matrix with nonzero columns $c_i$. We prove there is a circuit-dependent subspace $D$ of the answer space with $\dim D\le 2e$ such that the retained space contains

$$ \sum_{i:\ c_i+D=a} P_i $$

for every nonzero coset $a$ of $D$. This extends the forward direction of U3753.

In topological order substitute away any AND label in the affine span of the raw inputs and earlier labels. This preserves the retained span and cannot increase cost. This existential simplification has no claimed efficient algorithm. With $s$ remaining ANDs the labels are independent modulo affine functions. Write each operand as a raw affine function plus a linear combination of previous labels. Write the output as an affine vector plus $\sum_j d_j G_j$.

The $2s$ raw slopes have rank $2n$. Otherwise a nonzero translation of the data annihilates all slopes. All AND labels then stay fixed by induction, so the output difference is constant. Its linear coefficients at $x_i,y_i$ are $c_i\delta_{y_i},c_i\delta_{x_i}$, which force the translation to vanish. Thus $s\ge n$. Direct products attain equality.

Mark gate $j$ if its two raw slopes raise the prefix rank by less than two. There are at most $2s-2n\le 2e$ marks. Take $D$ spanned by the output vectors $d_j$ of marked gates. Project the output modulo $D$.

**Claim.** Every gate with nonzero projected vector is a product of its two raw affine operands alone. Their slopes across all such gates are jointly independent.

Prove the first assertion in reverse order. Subtract the contributions of later surviving gates, already quadratic. Use the current two fresh raw affine operands as coordinates $u,v$, extending a basis of the earlier raw slopes. Earlier labels are independent of these coordinates in the sense of not depending on their values. The current gate is $(u+L)(v+T)$ with $L,T$ linear combinations of earlier labels. Select an output functional seeing this gate. The remaining scalar output has degree at most two. Differencing in $u$ gives $v+T$ plus a constant, hence $T$ is affine. Differencing in $v$ gives the same conclusion for $L$. Independence modulo affine functions forces both combinations to vanish. The slopes of all unmarked gates are jointly independent by the prefix rank test. This proves the claim even when marked gates occur early and feed many later gates.

For a scalar output mask on the quotient, polarize the quadratic by taking $f(z+w)+f(z)+f(w)+f(0)$. Its matrix image is the span of precisely the data forms $x_i,y_i$ whose coset is selected. It is also the span of the raw slopes of the selected surviving gates. Indeed each selected pair contributes a nonsingular alternating two-by-two block in independent coordinates. For a surviving gate of coset $a$, intersect over all masks selecting $a$. Each other coset can be excluded by some such mask. Thus this gate's raw slopes are supported only on the data pairs of coset $a$. Restrict a mask selecting $a$ to those pairs, setting other data to zero. The sum of gates of coset $a$ equals the required class sum modulo affine functions. This proves the general assertion.

## 3. Counting independent hidden directions

For triples the three columns in block $j$ are $a_j,a_j+b_j,b_j$ where all $a_j,b_j$ form the standard basis of the $2g$-dimensional answer space. Modulo $R$, a combination of products is represented by its coefficient parity in each triple. Let $H$ be the span in this $g$-dimensional quotient of the class sums just proved. Then $h\ge\dim H$.

Take $z\in H^\perp$ of weight $l$. Among the $l$ chosen triples, every nonzero projected column occurs an even number of times. Hence for any two masks $\alpha,\beta$ annihilating $D$,

$$ \sum_{i\ \mathrm{in\ chosen\ triples}}(\alpha^\top c_i)(\beta^\top c_i)=0. $$

Each chosen block of this bilinear form has matrix $\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$. The form has rank $2l$ and vanishes on $D^\perp\times D^\perp$. In a basis beginning with $D^\perp$, only the last $\dim D$ rows or columns can be nonzero, so $2l\le2\dim D$. Every vector of $H^\perp$ therefore has weight at most $\dim D$. A binary subspace of dimension $d$ contains a vector of weight at least $d$ by setting all pivot coordinates to one. Consequently $g-\dim H\le\dim D\le2e$.

For the upper example, in each of $e$ triples compute each adjacent sum separately using two gates

$$ P_i+P_{i+1}=(x_i+x_{i+1})y_i+x_{i+1}(y_i+y_{i+1}). $$

The mixed term $x_{i+1}y_i$ is private to those two gates and forces equal coefficients in every diagonal readout. That triple contributes only its two answer directions. Use three direct products on each other triple. This gives the stated cost and dimension.

## 4. Literal five-bit frame

Use the [U3758 serialization and reference](otr4_matrix_prefix.md), with $B=A,C=B,C_i=F_i(A)+B_{r_i(A)}$, zero reference, and all routes zero. Use unary site count followed by zero, then a five-bit field and thirteen addresses of width $\lceil\log_2(m+1)\rceil$ per site. Use a 00000 NAND seed on zeros at site one. For each input bit $d$ use word 00010 with selector zero, both first operands reading address $d$ directly and third operand zero. Its first window is 0001 and returns $d$. All serialized pins are affine in the data, which can be read back from the address bits.

For each adjacent sum apply the [U3756 record identity](otr4_merge.md) directly in register A. Write $x,y,z,w$ for the four relevant data values. Use word 01111, selector $x$ and operands

$$ z,\quad \operatorname{mux}(x,w,y),\quad \operatorname{mux}(z,x,w). $$

The mux takes the first alternative at zero. The active operation is $UV+UZ+VZ+xUVZ$ on operands $U,V,Z$. At $x=0$ it gives $zw$. At $x=1$ it gives $y$ for $z=0$ and $y+w$ for $z=1$. Thus the output is $xy+zw$. This uses only the local identity from the earlier candidate, with no extra register or weight condition.

All reads are acyclic. The unique witness is three copies of the seed, data and requested sums, with $m=1+2n+2g$ sites. It is affinely equivalent to the answer given the data. Hence the theorem holds on these frames, including for any solver restricted to them. The family itself has a linear AND algorithm and encoded length $\Theta(n\log n)$.

## 5. Randomized boundary

Use one fixed DAG with two independent fair bits $s,t$. Compute one shared error bit $E=(s+x_1)(t+x_2)$ and $n$ gates $Q_i=(x_i+E)y_i$. Return adjacent sums of $Q$ in the frame. On every data input the whole answer is correct with probability at least $3/4$. Equality occurs when some adjacent $y$ bits in a triple differ.

For **every fixed tape**, the intersection of the retained space with $P^*$ is zero. In any combination of $Q_i$ the coefficient of the cubic $x_1 x_2 y_i$ is the coefficient on $Q_i$, and $E$ cannot cancel it. Then $E$ itself has the off-diagonal quadratic $x_1 x_2$. Even if the true answers are supplied to the readout, no extra diagonal direction is recovered. This concerns exact readouts, not approximate correlation.

Conversely, at most $n+1$ gates with worst-input joint success strictly greater than $3/4$ in a fixed fair-coin DAG implies exactness on every tape by [U3753, raw coefficients and effective coins](compressed_pairs.md). The deterministic bound then applies on each fixed tape. This threshold argument does not cover free selection of entire DAGs.

The proof gives no way to repeat the charge against an arbitrarily larger budget. It also gives no separation or oracle-barrier conclusion.
