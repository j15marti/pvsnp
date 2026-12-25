# Hidden products with two or three extra gates

[Finite tests](check_otr4_lift.js). This note sharpens [U3763](otr4_excess.md) for the exact five-bit OTR-4-v2 family of [U3760, Section 4](otr4_stability.md). We use [U3753](compressed_pairs.md), [U3760](otr4_stability.md) and [U3763–U3764](otr4_excess.md) in their original binary model.

## Results

There are $n=3g$ independent pairs, $P_i=x_i y_i$. The two answers in each triple are $P_1+P_2,P_2+P_3$ in local indices. This is affinely equivalent, given the input, to the complete unique witness on the specified frames. Denote the answer by $F=MP$. The three columns in each block are the nonzero vectors in its own binary plane. Require an exact circuit on the entire data cube. All affine operations, sharing and retention are free, with no depth or intermediate-degree bound.

Modulo affine functions of the data let $V$ be the span of the retained AND labels and let $P^*$ be the span of the individual products. Put $h=\dim(V\cap P^*)-2g$ and $m=g-h$. At budget $n+e$, for integer $e\ge0$, we prove

$$
m\le \max\{e,\lfloor(3e-2)/2\rfloor\}.
$$

In particular, for $0\le e\le3$ the exact minimum of $h$ is $\max(0,g-e)$ by the matching construction in U3763. Thus **eleven gates cannot erase all hidden dimensions on three triples**. Twelve suffice. Four triples need sixteen gates for full erasure.

The two steps below give the following individual improvements.

1. **U3765.** In the U3763 notation, $b=e$ implies $m\le e$. Thus if $m>e$ then $2m\le3e-1$.
2. **U3766.** If $b=e-1$ and $t=2m-b$, then $m\le e$. Combining with U3765 gives the displayed bound. The proof handles a gate that becomes redundant only on a chosen restriction.

## 1. Background and a second use of the visible gates

Apply the normalization and projection in U3760 and U3763. Remove gates affine in preceding labels and data by substitution. This does not change $V$. Take the space $Z$ of block values of the annihilator of $V\cap P^*$ inside the diagonal coefficient space. Each annihilator vector is constant within each triple. Choose $m$ pivot triples $T$ on which $Z$ projects onto all patterns. In particular, no single product from a pivot triple belongs to $V$.

Recall the following conclusions of those proofs.

* The projection space $D$ has dimension $t\le2e$. A pair is private when its column belongs to $D$. Write $p$ for their number. Write $X$ for the private data and $Y$ for all other data.
* Exactly $n-p$ visible gates are products of raw affine forms in $Y$ with jointly independent slopes, supported within their respective nonzero column cosets. These slopes give a basis on $Y$. Write $W$ for the visible span modulo affine functions. The sum of products of each nonzero coset is in $W$.
* Each pivot triple has zero, one or three private pairs. Call these types A, B and C. Let $b$ count type B. U3763 gives $2m\le t+b$ and $b\le e$.

Let $F_Y$ be the answer with all private products replaced by zero. By the whole-pair specialization in U3763 Section 2, all components of $F_Y$ together span at most $e$ dimensions modulo $W$ and affine functions. Indeed the specialization preserves all visible labels and leaves at most $e$ additional gates. Only this dimension bound is used from the specialized circuit. In what follows we return to the original circuit.

For every B pivot, **both** nonprivate products individually belong to the answer span of $F_Y$ because the adjacent sums span all two-element sums within the triple. Choose one such product per B pivot. These $b$ choices are independent modulo $W$ by pairing with $Z$.

### When $b=e$

The chosen products span all of $F_Y$ modulo $W$. Pairing with arbitrary pivot values shows that the two nonprivate products of each B pivot are equal modulo $W$. Likewise the two answers of any A pivot lie in $W$ because their coefficient parities vanish on all pivots and nonpivots. But its three columns are in distinct nonzero cosets. Since each visible gate is supported on just one coset, a two-product sum in $W$ crossing those cosets would put each summand in $W$, impossible. There are no A pivots.

### When $b=e-1$ and $t=2m-b$

In the dimension count of U3763 Section 1, equality means the nonpivot column planes retain their full joint dimension $2(g-m)$ in the quotient, and the $b$ B directions are independent modulo their span. Each A column is represented outside the pivots, as proved there. Therefore the B cosets are disjoint from all other blocks and each consists of its two nonprivate products. Their sum belongs to $W$.

An A pivot would now add two independent dimensions to $F_Y$ modulo $W$ beyond the $b$ choices. Indeed any nonzero combination of its two answers has support in two distinct classes disjoint from the B classes. Membership modulo those B choices would force an individual product into $W$ by restricting to its class. This contradicts $b+2>e$. So again there are no A pivots. Also every nonpivot pair is nonprivate by the full dimension on the nonpivot planes.

## 2. Constructing the restriction

In both cases every B pivot has a sum of two nonprivate products in $W$, neither summand in $V$. In the raw affine coordinates of the visible gates the sum has a unique expression modulo affine terms. Its polar matrix has rank four, so exactly two visible gates occur. The image of the matrix is the span of their four slopes, which therefore equals the coordinate space of the two original pairs. These two visible gates are confined to this four-variable block. The blocks for distinct B pivots are disjoint.

Use their affine operands as coordinates $(a,b',c,d)$ in one such block. The visible products are $ab'$ and $cd$. One original nonprivate product has a quadratic term crossing the two coordinate pairs, since otherwise it belongs to $W$. Keep the two coordinates of that cross term free and fix the other two to zero. Both visible gates vanish and both original products now equal the same new pair product modulo affine terms. The second assertion follows because their sum belongs to the two-gate span modulo affine terms.

Perform this independently on each B block. Fix all remaining visible coordinates to zero as well. Keep every private input free. This is an affine section of the original data. On it, the restricted answer modulo affine terms consists of the $p$ private products and $b$ new products. Each new column is the sum of the two nonprivate columns, hence equals the B block's private column. All $p+b$ columns are nonzero. In particular the three columns of each C pivot occur just once each.

Place the visible gates first, since they are raw products. On the section the remaining circuit costs at most $p+e$. Its minimum is $p+b$ by U3753. The following lifting observation will be used on returning to the full cube.

### Lifting a class supported solely on private data

Suppose the restricted residual labels are independent modulo affine functions. Apply the U3760 projection to that circuit. For every surviving gate both operands on the section contain **no coefficients on previous residual labels** by the reverse induction in U3760 Section 2. Those coefficients are fixed wiring constants. As all original visible labels became constants on the section, the same surviving operands on the full cube consist of raw affine forms plus combinations of original visible gates. These combinations depend only on $Y$.

Consider a nonzero class of this second projection supported only on private C pairs. Its surviving gate operands thus have the forms $u_j(X)+A_j(Y)$ and $v_j(X)+B_j(Y)$ with independent private linear forms $u_j,v_j$ spanning precisely the class coordinates. No surviving gate of another class uses these private coordinates. The second projection kills the other, nonsurviving, residual output coefficients on the full cube as well. Choose a projected output mask selecting the class. Compare the masked identity at two values of $Y$ with the same $X$. The target difference has no dependence on $X$. The only coefficients of the class variables on the circuit side come from

$$
\sum_j \big( u_j(X)\,\Delta B_j + v_j(X)\,\Delta A_j \big).
$$

Independence forces every difference to vanish. Consequently these gates are unchanged up to constant shifts of their operands and the class sum belongs to the original $V$ modulo affine functions. This comparison uses the full output identity, since mere recovery after restriction would not suffice.

## 3. U3765

When $b=e$ the section is at the exact minimum. All residual labels are independent modulo affine functions or the cost could be reduced. The second projection has dimension zero by U3753. Each C product forms a singleton class and lifts into $V$. This is forbidden on pivots. Hence no C pivot exists, and $m=b=e$. In particular $m>e$ forces $b\le e-1$.

## 4. U3766

Assume $m>e$, $b=e-1$ and $t=2m-b$. There are $q=m-b\ge2$ C pivots. The section has at most one gate above optimum. Every private pair belongs to a B or C pivot.

### Case I. Independent residual labels on the section

Apply U3760 to the residual circuit on the section. The new projection has dimension $t'\le2$. In its quotient let $b'$ be the number of C pivots having exactly one column sent to zero. The three columns of each C pivot consist of its own two-dimensional plane as before.

Any C pivot with no zero column must have each of its three distinct projected columns represented outside the C pivots. Otherwise that class sum lifts by Section 2. It contains one product from this pivot and possibly products from other C pivots, with none from outside them. Pairing with $Z$ equal to one at this pivot and zero on all other pivots is impossible. This also rules out a class shared by two C pivots with no outside column.

The projected output column span has dimension at least $2q+b-t'$ because the section has $q$ C planes and $b$ independent B directions. The preceding paragraph bounds it above by $b+b'$. Hence $2q\le t'+b'\le 2+q$. Since $q\ge2$, equality forces $q=b'=2$. Both C pivots have one zero column, and their respective remaining directions are independent modulo all projected B directions. Their two nonzero classes are therefore separate, each supported only on its C pivot.

By the lifting observation the visible gates of these two classes use only their own private data up to constants. In each class neither individual product can lie in the section's new visible span. If one did, restriction to that class alone and the full-cube lifting just proved would put it in $V$. Consequently one product per class gives two independent directions modulo the section's visible span. But setting the newly private products to zero exposes these two directions as answers, and U3763 whole-pair specialization allows at most one additional gate. This contradiction concludes Case I.

### Case II. A residual label becomes redundant on the section

There is room to remove only one dependent gate. Let $H$ be its original label plus the affine expression in raw inputs and earlier residual labels that equals it on the section. Extend this expression off the section by the same affine coordinates. Then $H=0$ on the section. Substitute the expression plus $H$ for the removed gate in later wiring and outputs, keeping $H$ as an explicitly computed discrepancy on the full cube. This is a change of notation, not an extra free gate.

After removal the section is optimal. By U3753 all remaining gates have no coefficients on preceding remaining labels in the rewritten wiring. Returning to the full cube, their operands may also contain $H$ and arbitrary affine combinations of the original visible labels. For each C pair there is exactly one corresponding gate with output vector $c_i$. Its two independent slopes on this pair give invertible local coordinates $u_i,v_i$, so $P_i=u_iv_i$ modulo affine functions. On the full cube the gate has form

$$
G_i=(u_i+A_i+\alpha_i H)(v_i+B_i+\beta_i H).
$$

Here $\alpha_i,\beta_i$ are bits, and $A_i,B_i$ are independent of all C variables. All remaining non-C gates have operands independent of C variables except possibly through $H$. Their output vectors have zero C components by U3753. In the output on the C planes allow also an arbitrary constant vector coefficient $d$ on $H$ from the substitution. Only gates after the removed gate can have a nonzero coefficient of $H$ in an operand.

Call $i$ active if $(\alpha_i,\beta_i)\ne(0,0)$. The active columns together with $d$ must span the $2q$-dimensional C space. Otherwise choose a mask annihilating them but selecting some inactive column. In that equation the corresponding pair occurs only at its own gate and in affine wiring. Comparing its two linear coefficients with those of the target forces $A_i,B_i$ constant, putting $P_i$ in $V$. Hence the active columns have rank at least $2q-1\ge3$.

Fix all variables except the coordinates of active pairs. For this fixing $H$ has degree at most two in the active coordinates. Indeed all remaining gates preceding the removed gate are independent of active coordinates, since a gate for an active pair must follow it and every other preceding gate has no such raw slope. The removed gate has two operands affine in the active coordinates, and the correction expression is affine there as well.

Expand the C equations using $H^2=H$. After cancellation of the matching $u_i v_i$ terms, the result is

$$ H\,L=K $$

where $K,L$ are affine vectors in the active coordinates and the linear part of $L$ is

$$
\sum_{i\ \mathrm{active}} c_i(\beta_i u_i+\alpha_i v_i).
$$

Its rank is at least three. Choose three independent affine components of $L$ as coordinates $z_1,z_2,z_3$. Since $H z_j$ is affine and vanishes on $z_j=0$, it must be $\lambda_j z_j$ for some bit $\lambda_j$. Intersections $z_i=z_j=1$ force the same bit $\lambda$ for all three. Thus $H+\lambda$ is supported on a codimension-three subcube. A nonzero degree-at-most-two Boolean polynomial has relative weight at least $1/4$ by U3764, so $H=\lambda$ for this fixing.

Therefore $H$ is independent of **all active coordinates** on the full cube. In the output equations compare the coefficients of $u_i,v_i$ for any active pair. Only its gate and the raw affine output contribute, so $A_i+\alpha_i H$ and $B_i+\beta_i H$ must be constant. Again $P_i$ belongs to $V$. This contradiction also excludes Case II.

## 5. Consequences and limits

If $m>e$, then $b\le e-1$. For $b\le e-2$, U3763 gives $2m\le2e+b\le3e-2$. For $b=e-1$, Section 4 excludes $t=2m-b$, so $2m\le t+b-1\le3e-2$. This proves the stated bound. For $e=0,1,2,3$ it implies $m\le e$. The construction spending one extra gate on each of $\min(e,g)$ triples from U3760 gives equality.

The first numerical gap is now $e=4,m=5$, hence at least five triples. At $g=5$ this asks whether nineteen gates can erase all hidden directions, with twenty sufficient. Necessary parameters are $t=8$ and $b\in\{2,3\}$. For $b=2$ the section has up to two spare gates. For $b=3$ the initial projection count is no longer tight and disjoint B blocks have not been justified. Neither case is assumed realizable.

The finite tests enumerate low-dimensional projections, changes of coordinates in a visible block, the lifting coefficient test, and the affine multiplier check. They do not exhaust all circuits. The argument concerns exact deterministic computation. The shared-error example of U3761 remains applicable to unrestricted randomized computation. The four-gate-per-triple upper bound is linear, so these results alone imply no class separation or oracle-barrier conclusion.
