# Five excess ANDs and a general affine section lemma

This note proves two scoped unconditional results. It uses [U3753](compressed_pairs.md), [U3760–U3761](otr4_stability.md), [U3763–U3764](otr4_excess.md), [U3765–U3766](otr4_lift.md) and [U3767](otr4_four.md). The [regression test](check_otr4_five.js) is optional. Section 1 replaces the finite four-pair lemma in U3767 by an argument in every dimension.

**Model.** Use the exact five-bit OTR-4-v2 frames of U3760 Section 4. Over the binary field let $n=3g$, $P_i=x_i y_i$ on $2n$ independent bits. The required answer $F=MP$ gives the two adjacent sums within each triple and is affinely interconvertible with the unique witness given the data. The three columns of a triple are the three nonzero vectors of a two-dimensional plane, in direct sum across triples. Require one circuit correct on the entire cube. Charge binary ANDs, and allow arbitrary affine wiring, sharing, cancellation, retention, depth and intermediate degree.

Modulo affine functions let $V$ be the span of all AND labels and $P^*$ the span of the products. Write $h=\dim(V\cap P^*)-2g$ and $m=g-h$. The hidden dimension counts available affine readouts beyond the specified answers. It does not demand particular physical wires.

**Theorem.** At budget $3g+5$, the minimum possible $h$ is $\max(0,g-5)$. In particular six triples require 24 ANDs for $h=0$, while 23 attain $h=1$. Computing the specified answers alone costs 18 on six triples.

## 1. U3768. Choosing lines in arbitrary blocks

Suppose a $2s$-dimensional binary symplectic space has two orthogonal decompositions into nondegenerate planes $U_i$ and $W_j$. Delete common planes from both and work in their orthogonal complement. Write $d$ for the remaining number on either side.

**Section lemma.** One can choose one line in each remaining $W_j$ so that their direct sum $L$ has zero intersection with every remaining $U_i$. Starting with arbitrary lines, at most $2d$ individual line changes suffice.

Indeed $L=L^\perp$. Call $U_i$ bad if it meets $L$ nontrivially. Its intersection then has a unique nonzero vector $v$, since $U_i$ is nondegenerate. Change the chosen line in a coordinate $j$ where $v_j\ne0$. Any newly admitted vector outside the old $L$ pairs to one with $v$, because only that coordinate contributes. Consequently no other $U$ can become bad.

Take either other nonzero vector $w$ in $U_i$. The two alternatives $w,w+v$ violate exactly the same set $J$ of old line conditions, since $v\in L$. This set is nonempty. If the support of $v$ has size at least two, choose $j$ in it with $J\ne\{j\}$. Both alternatives stay outside and $v$ leaves. If the support has size one, change its sole line. If the plane is still bad, its new intersection vector has nonzero component there and also elsewhere. Otherwise two independent vectors of $U_i$ would belong to that coordinate plane, a common plane already removed. Now use the preceding step. This proves the lemma.

Here is the application to a block of original pairs and the same number of independent affine-operand gates whose sums agree modulo affine functions. On the space of **input translations** use the common polar form of the sums. Take $U_i$ to be the original pair coordinate planes and $W_j$ the gate coordinate planes, varying one pair at a time with other coordinates fixed. These are the required orthogonal decompositions. If a plane coincides, its polar summand coincides as well, since both projections are along the same orthogonal complement. The corresponding product is then an affine readout of the gate. Fix common planes to constants. On the chosen lines all gate products are affine in the parameters.

The original products restricted to $L$ have joint polar rank $d$, where joint rank is the codimension of the common radical. For $v\in L$ in this radical, its component in each $U_i$ pairs to zero with all of $L$, hence belongs to $L^\perp=L$ and is zero. This argument transfers to the original vector answer whenever the original columns within the block are independent. That condition holds in each nonzero class below, which has at most two columns from any triple. Joint ranks add across disjoint blocks even with shared output coordinates, by testing a direction in one block at a time.

We also use the smaller restriction of U3767 Section 2. A product outside $V$ must have a cross term between two gate coordinate pairs. Retain its two variables alone in those gate coordinates. This makes every gate affine and produces one new pair product with a nonzero answer column by the same independence. The entire restriction is on the original inputs.

## 2. U3769. The first projection

Suppose $m>5$. By U3766, $m=6$. Substitute away affine-dependent labels as in U3760. Exactly $n+5$ gates remain by U3767. Choose six pivot triples as in U3763. A diagonal readout in $V$ supported on these pivots has even coefficient parity within each. In fact the annihilator of $V\cap P^*$ in diagonal coordinates is constant on triples and assumes all patterns on the pivots. No pivot product individually belongs to $V$.

Expand affine wiring so each operand is raw affine plus a combination of earlier gates, and denote direct gate output columns by $d_i$. A gate is marked if its two raw slopes increase prefix rank by less than two. The total deficit is ten, since all slopes together have rank $2n$ by the translation argument of U3753. Let $D$ be the span of the marked columns and $t=\dim D$. Call pairs with column in $D$ private, their count $p$, their data $X$, and the other data $Y$.

By U3760 and U3763 there are exactly $n-p$ visible gates with nonzero column modulo $D$. They are products of raw affine forms whose slopes are jointly independent and span the $Y$ coordinates. They split into blocks by nonzero column class, with equal numbers of gates and pairs, identical coordinate spans and equal product sums modulo affine functions. Move these gates first. Each was unmarked, with both slopes independent modulo its entire earlier prefix. Passing such a gate forward preserves every crossed gate's rank increment. Thus the remaining $p+5$ gates have their original increments measured on $X$ alone.

Call pivots with zero, one or three private pairs A, B or C. Let $b$ count B pivots. U3763 gives $12\le t+b$, $b\le5$, $t\le10$. U3765 excludes $b=5$, and U3766 excludes $b=4,t=8$. Hence

$$
(t,b)\in\{(10,2),(10,3),(10,4),(9,3),(9,4)\}.
$$

When $t=10$ all original marked columns are independent and every mark gains one. When $t=9$ and some gate gains zero, that gate is unique, the other marks gain one and all marked columns are independent. The remaining $t=9$ possibility has no zero gain.

At least $12-t$ different visible classes consist solely of B pivot pairs. Indeed after additionally quotienting by the nonpivot span, at least $12-t$ dimensions survive. Each A column already matches a nonpivot column modulo $D$ by the pivot parity argument of U3763. Thus independent surviving classes use B pivots alone, each contributing both nonprivate pairs to its class.

## 3. What a second projection must kill

Restrict the visible data to affine sections making the visible gates affine. Keep $X$ free. Use $l$ independent section parameters with joint polar rank $l$ on the visible part of the target. The full joint rank is $2p+l$. After removing $r$ residual labels affine in raw pins and earlier retained labels on this section, the slope deficit is
$$10-l-2r\ge0.$$
Let $D'$ be the span of the new marked columns in this normalized section circuit. It has dimension at most this deficit. As in U3760, modulo $D'$ every contributing gate has jointly independent raw slopes and no earlier retained label terms. Reverse induction needs only a quadratic target and label independence on the section.

**Column lemma.** Suppose the first marked columns are independent and all original zero-gain gates, if any, have been removed on the section. If the section adds disjoint new pair products on the section parameters, with nonzero columns, then every new pair column belongs to $D'$.

To prove it, process substitutions in order. In a removed label's affine expression the raw $X$ slope belongs to the original $X$ prefix span through that label. Indeed translations annihilating this prefix leave the label and earlier labels unchanged for fixed section parameters. The retained raw $X$ slopes therefore change only by earlier original slopes. The increment on $X$ of a retained gate relative to any subset of earlier retained gates is at least its original increment. A gate of original gain two cannot be removed, because varying two fresh directions gives a nonzero mixed difference while earlier labels stay fixed. It also cannot be newly marked. Thus both the removed gates and the new marks are original marks.

Rewritten output columns of retained gates differ from their original columns only by combinations of removed columns. Hence the surviving original marks have independent columns modulo $D'$ after excluding removals and new marks. Any dependence would lift to one among the original marked columns with the same coefficients on those surviving indices.

Suppose a nonzero class modulo $D'$ contains $a$ old private pairs and $c\ge1$ new pairs. By U3760's polar-image argument it has exactly $a+c$ contributing gates with slopes confined to those coordinates. Their raw $X$ parts have joint rank at most $2a$. At most one of those gates is an original mark, since the projected columns in the class are equal. Each such mark gains at least one by hypothesis. Summing increments over just these gates gives rank at least $2(a+c)-1>2a$, impossible.

**Consequences.** There is no A pivot. Otherwise use the three distinct classes of that pivot and two pure B classes, one cross term in each, fixing all other visible coordinates. If $t=9$ there is even a third pure B class, giving twelve directions, impossible. If $t=10$ the five new pairs leave no deficit, so $r=0$ and $D'=0$, contrary to the column lemma.

Now $q=6-b$ pivots are C. In all classes containing B pivots apply Section 1, fixing unused blocks. No pivot plane can coincide with a gate plane. Hence $l\ge2b$. In two cases we choose the smaller two-variable sections instead.

* For $b=2$ there are exactly two separate pure B classes of two pairs each and $t=10$. Their two new columns are the corresponding private B columns, since the two products in each class sum to an affine function on the section. These independent columns belong to $D'$ by the column lemma. Consequently $r\le2$, and killing $D'$ after projecting onto the C planes loses at most $10-4-2r-2=4-2r$ dimensions there.
* For $b=3,t=9$ the three B classes likewise are separate and pure. If an original zero-gain gate were removed, the column lemma would force three independent B columns into $D'$ of dimension at most $10-6-2=2$. Therefore every removed gate in this case has positive original gain as well.

## 4. Lifting from the section

First take $b=2$ or $3$. Every removed gate has positive original gain, so the discrepancy argument of [U3767 Sections 4–6](otr4_four.md) applies. We detail the hypotheses and losses because the section can now have more parameters and a retained gate can have zero gain.

Keep a discrepancy $H_i$ equal to the original removed label plus its affine correction, zero on the section. Substitute the correction plus $H_i$ throughout the circuit on the full cube. An operand with a fresh $X$ slope can be used as a coordinate, adding it to the other operand if needed to cancel that coordinate and correcting the product using the Boolean square identity. Differencing in the fresh coordinate on the section forces the other operand to be constant there. Its coefficients on retained labels vanish by independence, and its raw $X$ part vanishes since $X$ is free. Thus, with the constant multiple of the first operand absorbed into the correction,
$$
H_i=U_i\left(E_i(Y)+\sum_{j<i}a_{ij}H_j\right).
$$
Here $U_i$ toggles on a translation of the raw $X$ data preserving all earlier labels and discrepancies. In this display $U_i$ is an operand. No independent switch of a gate value is allowed. A multiplier identically zero on the full cube would violate original label independence. Only the removed gates need these fresh translations.

Project onto the $q$ C planes, then quotient by the image of $D'$. Before discrepancy losses the dimension is at least $4+2r$ for $b=2$ by Section 3, and at least $2+2r$ for $b=3$ since $l\ge6$. In either case $r\le2$. The projected target on the section consists of C products. The surviving gate slopes by U3760 span their corresponding C classes and are independent. On the full cube the operands have those same C slopes plus offsets depending on $Y$ and linear combinations of the discrepancies. Indeed the coefficients of earlier retained labels vanished on the section as wiring constants, and all $X$ directions were free.

For clarity, after fixing $Y$ and cancelling the quadratic terms in $X$, the equations for two discrepancies read
$$
K=H_1 L_1+H_2 L_2+H_1H_2 w
$$
with $K,L_i$ affine vectors in $X$ and $w$ constant. The image of the linear part of $L_i$ is exactly the span of projected columns of gates using $H_i$ in their operands, by independence of the slopes. That image is independent of $Y$. There can also be one direct output column per discrepancy.

For one discrepancy use $K=H_1 L_1$ and choose $Y$ making $H_1$ balanced by the fresh translation. The zero sets of $K$ and $K+L_1$ each contain a half cube. If both maps have rank one, those halves are complementary and their defining linear parts agree up to the vector multipliers. Thus the rank of $L_1$ is at most one. Projecting away its image and the direct column costs at most two dimensions.

For two discrepancies first choose $Y$ and a nonempty fiber $H_1=h_0$ on which the second multiplier is one. This fiber has density at least half and is preserved by the fresh translation $\delta$ for $U_2$. There $A=H_2 B$ for $A=K+h_0L_1$ and $B=L_2+h_0 w$. Thus $B=\Delta_\delta A+(1+H_2)\Delta_\delta B$ takes at most two values on that fiber. Its linear rank is at most two. Killing its linear image and the second direct column costs at most three dimensions and kills the mixed term. Apply the preceding one-discrepancy argument with a new choice of $Y$. Total loss is at most five.

Every gate with nonzero remaining column now has discrepancy-free operands. Compare the projected equations at two values of $Y$ with $X$ free. The target differences have no $X$ dependence. For any mask the independent surviving slopes force the changes of the selected operand offsets to vanish. This lifts those gates to genuine products of raw affine forms on the C data on the full cube. Polarization gives the class sums in $V$, even when some classes merged in the final projection.

If $r=2$ at least one dimension survives. Before discrepancy losses all C columns were intact, by the bounds above. Every contributing gate at that stage was confined to a singleton pair. One such gate still contributes and lifts its individual pivot product, a contradiction.

If $r=0$ or $1$ at least four dimensions survive for $b=2$ and at least two for $b=3$. Each nonzero class has even size in each pivot by pivot parity. Therefore each contributing C triple supplies two equal nonzero columns to one class and a zero third column. If $j$ C triples contribute, $j$ is at least the surviving dimension. These blocks use exactly $2j$ gates on $2j$ pairs. By Section 1 they supply $2j$ further joint polar directions, since no pivot product can be exposed.

Replace these lifted gates by direct products computing their same functions and place them first with the original visible gates. This preserves $V$. Restrict the original and new blocks together. There are now $p-2j+5$ residual gates and joint rank at least $2(p-2j)+2b+2j$. Thus $b+j\le5$. This excludes $b=2$. For $b=3$ only $j=2$ remains, with one untouched C pivot and equality in the rank count.

At equality no residual label can be removed and no mark remains. Project just to the untouched C plane. Its three columns are distinct, so all three gates are singleton products on the section. The same offset comparison with no discrepancies lifts them on the full cube. The untouched data remained free. This is impossible.

## 5. Four B pivots

Here $q=2$, $l\ge8$ and $r\le1$. If $r=0$, projecting as in Section 4 leaves at least two C dimensions with no discrepancies. Lifting gives $j\ge2$, contradicting $b+j\le5$.

If $r=1$ then $l=8$ and the remaining section is optimal. The removed gate may have zero gain. We use [U3766 Case II](otr4_lift.md) and spell out why it works with the more general visible blocks. Denote its discrepancy by $H$. Project to the four C coordinates. Each C product has one contributing gate on the section, with invertible local slopes $u_i,v_i$. All other retained gates have zero C output column. No gate has zero full output column, since the contributing slopes alone must span all inputs at equality. For any mask on the other answer coordinates the polar image avoids the C data, so every gate selected by such a mask has both slopes confined to the other data. This uses joint slope independence and covers every gate outside the C singletons.

On the full cube each C gate has form
$$
(u_i+A_i+\alpha_iH)(v_i+B_i+\beta_iH)
$$
with offsets independent of C data. Call it active if either bit is one. The active columns together with the direct column of $H$ span all four C coordinates. Otherwise a nonzero mask avoiding them selects an inactive singleton and comparison of its linear terms puts that product in $V$.

Fix all variables except the active pairs. On these variables $H$ has degree at most two. Every active gate follows the removed gate, and every retained gate preceding it ignores those pairs. The removed product thus has affine operands there and the correction is affine as well. Expanding as in Section 4 gives $HL=K$ with affine vectors and linear rank of $L$ at least three. For three independent affine components $z_i$ of $L$, the affine function $Hz_i$ vanishes at $z_i=0$, so equals $\lambda_i z_i$. The bits coincide by simultaneous assignments of ones. Therefore $H+\lambda$ is supported on at most one eighth of this cube. A nonzero degree-at-most-two function has weight at least one quarter by U3764. Hence $H$ is constant on the active variables for each fixing. Comparing coefficients of each active pair now forces both full operand offsets constant globally, exposing its product. This is the last contradiction.

The construction in U3763 spends one extra AND on each of up to five triples. It attains the claimed minimum.

## 6. Limits and tests

The proof of the section lemma is independent of enumeration. Running the companion JavaScript with Node tests 26,000 generated binary symplectic changes of coordinates in sizes 2 through 14. It checks the intersections and independently computes the stacked polar rank. The fixed seed gives 25,929 line changes, including 2,479 second changes. This is a regression check of Section 1 only.

At six extra gates U3766 permits $m=7$ or $8$. For example the count for $m=7,t=12,b=2$ allows three removals even after charging two independent B columns. The two-discrepancy argument above does not settle that case. The column lemma needs independence of the original marks and control of zero gains. It cannot simply be repeated after moving arbitrarily lifted gates.

This result bounds hidden readouts on a linear-cost family. An exact solver may freely keep them. Even extending the formula to every budget would not force superpolynomial witness generation. U3761 also rules out direct extension to unrestricted bounded-error tapes. No class separation or oracle-barrier claim follows. For context see [Mirwald and Schnorr on quadratic Boolean forms](https://doi.org/10.1016/0304-3975(92)90235-8) and [Bouchet on isotropic systems](https://doi.org/10.1016/0095-8956(88)90055-X).
