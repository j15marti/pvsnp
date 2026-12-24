# OTR-4-v2 experiment: a one-seed merge and a single-mux obstruction

24 December 2026. Scoped unconditional results. [Reference implementation](check_otr4_merge.py). This note specifies its own OTR-4-v2 candidate, using the two-bank option of [one-seed OTR-4](otr4_seed.md) with the three consistency tests and intervention idea of [U3752](otr4.md). Section 5 treats the separate [U3755 signed-source model](four_routes.md) directly. No claim about other v2 syntax or separation.

## 1. Records

All arithmetic except counts is binary. A record specifies a five-bit word, one target and ten source indices in order

$$
(i,a_0,a_1,b_0,b_1,c_0,c_1,p,q,r,t).
$$

All indices refer to the same witness. The three operands select from their respective two banks by bits at $p,q,r$ with zero selecting the first. The bit at $t$ selects the first or last four bits of the word. At 0000 the operation is NAND on the first two operands. Otherwise code $b_3b_2b_1b_0$ means $b_0 UV+b_1 UW+b_2 VW+b_3 UVW$. Only two words are needed. Word 00000 is NAND independent of the window. Word 01111 gives

$$J(U,V,W;s)=UV+UW+VW+sUVW.$$

One record defines each site. Repeated indices, forward references and self-reference are allowed. For $N$ sites, the checker uses unary $N$ terminated by zero, a target weight in $1+\lceil\log_2 N\rceil$ bits and the $N$ records in target order with zero-based indices of width $\lceil\log_2 N\rceil$. Use fixed-width unsigned fields. Require in-range indices, correct order, exact length and exact weight. Integer encodings and record addresses are part of the input. A constant source in the formulas below means a reference to a forced site. Equal alternatives give an unselected source.

Use two sites $H=\operatorname{NAND}(L,L)$ and $L=J(H,H,H;H)$. Thus $L=0,H=1$ uniquely. This is the only NAND word. Copy by $J(a,a,a;L)$, XOR by $J(a,b,H;H)$, and complement by $J(a,H,H;a)$. All unused selectors read L.

## 2. U3756. Three families and a live route

Use four registers $A,B,C,T$ of length $m\ge3$ plus a complement for every register bit. Require weight $4m+1$ among $8m+2$ sites. The two constant-site equations, all complement equations and $T_i=F_i(A)$ are common checks. Each $F_i$ is a single J record using only A, its complements and forced sites. Fix $T_0=1,T_1=0$. The other three families are

1. $A_i=B_i$,
2. $B_i=C_i$,
3. $C_i=T_i$ for $i<2$, and $C_i=T_i+\operatorname{mux}(A_{i-1},B_1,B_0)$ for $i\ge2$.

Use a single XOR record with one selected operand for the last rule. When studying subsets of families retain all sites, common checks and weight. Every pair admits exactly one completion per A, hence $2^m$ witnesses. With the first two, copy A. With the first and third, copy B from A and evaluate C. With the second and third, compute $B=C$ in order, since the only referenced B sites are the two initial ones. Complementation automatically gives the right count.

Flip just $B_0$, holding other bits fixed. The change of the third family's violation vector is

$$ (0,0,A_1,\ldots,A_{m-2}). $$

There are $2^{m-2}$ signatures of multiplicity four on each pair. This is a diagnostic on the equation residuals, even though the intervention changes the weight. On the all-zero starting string exactly one record fails, the seed, and the weight also fails. Flipping H alone causes all $4m$ complement equations to fail. This does not force a solver to take that step.

With all families imposed, $B_0=1,B_1=0$ and $A=B=C$. Thus for $i\ge2$ the selected value is exactly $A_{i-1}$ and the full recurrence is

$$ A_i=T_i+A_{i-1}. $$

The two selected sources now have opposite values. Changing the selector alone changes the demanded output on every full solution.

**Parsimonious reduction.** Represent primary inputs and NAND gates by A sites starting at 2. On an input use $T_i=A_{i-1}+A_i$. On NAND of sites $j,k$ use

$$T_i=\overline{A_{i-1}}+\operatorname{mux}(A_j,L,A_k).$$

These are single J records by the XOR rule. The recurrence leaves inputs free and enforces exactly the designated NANDs. Append $t=\operatorname{NAND}(o,o)$ and $u=\operatorname{NAND}(t,u)$ the same way for final output o. When o is zero the last equation is impossible. Otherwise it forces $u=1$. Every satisfying input has a unique extension. The size is $O(m\log m)$, and direct record verification is polynomial, giving NP-completeness. The recurrence cancels in this reduction. Thus even a selector with opposite sources does not prove an extra search cost.

## 3. One record for a hidden pair of products

For inputs $x,y,z,w$ already at A sites, put

$$
F=J\big(z,\operatorname{mux}(x,w,y),\operatorname{mux}(z,x,w);x\big).
$$

Then **$F=xy+zw$**. For $x=0$, J is majority on $(z,w,zw)$, equal to $zw$. For $x=1$, its arguments are $(z,y,\operatorname{mux}(z,1,w))$. When $z=0$ it returns $y$, and when $z=1$ it returns $y+w$. With the same bank wiring, freezing the prefix opcode fails on one of the 16 inputs, and freezing the suffix fails on two. This is necessity for these records, not for every equivalent circuit.

In particular neither product needs an individual witness site. Use $n$ independent pairs $x_i,y_i$, with $3\mid n$. For every triple of products $P_i=x_i y_i$ require only the two adjacent sums $P_1+P_2,P_2+P_3$ within that triple as T bits. In the first $2n$ positions after the two initial sites put the data stream $d_1,\ldots,d_{2n}$ into A by setting the corresponding T sites to $d_j+d_{j-1}$ with $d_0=0$. Each is a constant copy using index H or L. Every input frame bit is therefore affine in the data and the data are recovered affinely by prefix sums of the pin choices. Remaining T sites are the displayed single-record sums on A data. Their A sites are the running sum prescribed by the recurrence. Here $m=2+2n+2n/3$. There is exactly one full witness.

## 4. Transfer of the hidden-product theorem

Computing the entire witness is affinely equivalent on these frames to computing the adjacent sums from the data. Given the sums all other bits are obtained by copies, complements, constants and prefix XORs. Conversely the T slots give the sums directly. Each triple has the three nonzero column labels 10, 11, 01 on its private output rows, so the full matrix has distinct nonzero columns and row rank $2n/3$.

Apply [U3753 and U3754](compressed_pairs.md) with these affine substitutions. The input is exposed, and arbitrary cancellation, fan-out and storage are free in the binary AND count.

* A single fixed DAG with fair coin inputs and simultaneous success **above** $1/2$ on every frame needs exactly $n$ ANDs at optimum. Every such optimum retains all $n$ individual products in its affine wire span, including $n/3$ independent directions beyond the entire answer and input. The cause is the computation of the sums, not an explicit demand for their factors.
* With free independent random selection of a deterministic circuit, half success on every frame needs exactly $n-2$ gates per seed in the worst case. For one triple the curve at budgets 0,1,2,3 is $7/16,9/16,3/4,1$. The joint formula in U3754 allows arbitrary sharing across triples.
* The construction in Section 3 of U3753 works here too: set $\ell=\sum_i x_i$, form $(x_i+\ell)y_i$ and add $\ell(y_i+y_j)$ for each requested pair of indices. Cost $n+2n/3$ suffices for an exact circuit with **no** individual $P_i$ in the affine retained span. Indeed the off-diagonal coefficients force any retained pure product combination to lie in the row span of the adjacent sums, which has even parity in each triple. The original reference uses all nonzero columns for a logarithmic-excess example. Here only the row-space argument is reused, with a larger excess.

Global replacement solves this promised family in polynomial time. Exponential flip signatures, the routed dependencies and the exact-optimum theorem do not entail superpolynomial complexity. The unrestricted verifier reduction and the one-answer cost test are separate statements.

## 5. U3757. Obstruction for the signed single-mux interface

Consider [U3755](four_routes.md) with fixed addresses and sign/constant bits affine in a free data vector $d=(x,y)$ of $2n$ bits. The only compulsory predicates in that model are markers, equalities and single mux rows. Assume no additional nonlinear global test. Let $M$ have positive rank and let its row space contain no weight-one vector. This holds for the adjacent sums above. Write $Z=MP$ in independent output coordinates, discarding dependent rows.

There is **no** implementation in this interface with both properties below.

1. Every d has a valid witness $w(d)$ whose coordinates are affine in $(d,Z(d))$.
2. Every valid witness decodes $Z(d)$ by one fixed affine map of d and the witness.

In particular an exact affine-equivalence transfer to this rival model would need to change a hypothesis. This is not a lower bound on arbitrary nonlinear decoding.

**Proof.** Substitute the proposed witness using formal independent variables $(d,Z)$ in each row. The row difference is an affine form plus a single product $fg$ of affine forms, since $\operatorname{mux}(s,L,R)=L+s(L+R)$. Suppose $fg$ becomes affine in $(d,Z(d))$ on the true graph. We show the product is already affine on the entire formal cube.

Write the nonlinear parts of the substituted f and g as $\alpha P,\beta P$ in the row space of M. If $\alpha,\beta$ are independent, a nonzero two-column minor gives a nonzero degree-four coefficient of $P_i P_j$. No affine combination of d and Z has this degree. If they are dependent and one is nonzero, swap and, if needed, replace g by $g+f$. This changes the product by f, which is affine in the formal coordinates. Now g depends only on d. A nonconstant linear part of g gives a cubic term: for any variable occurring there, take a nonzero coordinate of $\alpha$ in a different pair, possible since its weight is at least two. The resulting triple has just one full pair, so the coefficient cannot cancel. Hence g is constant. If both nonlinear parts are zero, the product on d has polar rank at most two. Each nonzero combination $\alpha P$ has polar rank $2|\alpha|\ge4$. Thus no quadratic part is possible. This proves the claim in all cases.

Each substituted row is consequently formally affine. Since $1,d,Z(d)$ are linearly independent as functions, validity on the true graph makes every row an identity on the formal cube. The same holds for the proposed affine decoding equality with formal target Z. At fixed d one can now vary Z freely and obtain valid witnesses decoding to every Z, contradicting requirement 2. This reasoning allows cycles. It need not survive varying address indices, nonlinear decoding, a global weight filter or the richer J record.

## Checks and limits

The [checker](check_otr4_merge.py) tests all 16 functions, the switched identity, all 64 data settings with ten positions per register, 3,072 completions and flip responses for one frame, 36 two-gate NAND networks and 262,144 pairs of affine expressions for the single-mux obstruction. It parses generated frames and exhausts A for the small solution checks. These are finite controls only. Neither oracle barrier is crossed.
