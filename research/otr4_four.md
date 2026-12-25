# Four excess ANDs on the five-bit OTR-4-v2 triples

[Finite certificate checker](check_otr4_four.cpp). Builds on [U3753](compressed_pairs.md), [U3760](otr4_stability.md), [U3763–U3764](otr4_excess.md) and [U3765–U3766](otr4_lift.md). This is a computer-assisted proof for a restricted witness family. The only enumeration is the four-pair linear algebra lemma below.

**Theorem.** For every $g\ge1$, on the literal frames of U3760 Section 4, the minimum hidden diagonal dimension at budget $3g+4$ is $\max(0,g-4)$, even with unrestricted intermediate degrees. In particular erasing every hidden diagonal on five triples requires twenty ANDs. Nineteen suffice to leave exactly one dimension. Three and fewer extra gates were settled in U3765–U3766.

Use exact correctness on the entire binary input cube. All affine functions, sharing, retention and cancellation are free. The input pins and the unique witness in this family are affinely interconvertible with the independent data and required answers as in U3760. With $n=3g$, write $P_i=x_i y_i$ and $F=MP$. Each triple asks for its two adjacent sums. Its three columns are the three nonzero vectors of a private two-dimensional answer plane, in direct sum across triples. Work modulo affine functions of the data. If $V$ is the span of all AND labels and $P^*$ the span of the products, write $h=\dim(V\cap P^*)-2g$ and $m=g-h$.

Assume a violation. By U3766 the only possibility is $m=5$. Choose five pivot triples as in U3763. No individual product of a pivot belongs to $V$, and a diagonal combination supported on pivots in $V$ must have even coefficient parity in each. Indeed the annihilator values are constant on each triple and range freely on the five chosen pivots.

## 1. The first projection forces fresh inputs

Remove affine-dependent labels by substitution as in U3760. There must still be $n+4$ ANDs by U3766. A gate is marked if its two raw operand slopes increase prefix rank by less than two. The total rank is $2n$, so the sum of rank deficits is eight. Let $D$ be the span of the marked output columns, $t=\dim D$. A product pair is private if its column is zero modulo $D$. Denote the private data by $X$, the other data by $Y$, and the number of private pairs by $p$. For pivot triples with zero, one, or three private pairs use types A, B, C respectively. Write $b$ for the number of B pivots.

By U3763, $10\le t+b$, $t\le8$ and $b\le4$. U3765 excludes $b=4$ and U3766 excludes $b=3,t=7$. Thus $t=8$ and $b=2$ or $3$. Every gate increases rank by at least one. Otherwise the eight units of deficit could not supply eight independent marked columns.

U3760 gives exactly $n-p$ visible gates, those with nonzero projected output columns. They are products of raw affine forms, with jointly independent slopes spanning the $Y$ coordinates. Within each nonzero column class the gate operands are confined to that class and the sum of gate labels equals the sum of the original products modulo affine terms. Put these gates first. Each was originally unmarked, so its two slopes were independent modulo the entire earlier prefix. Moving it earlier does not reduce the rank increment of any gate it passes. Consequently in the remaining circuit of $p+4$ gates **each gate has a fresh raw slope on $X$**, independent of earlier raw slopes on $X$. Here and below expand affine wiring before taking raw slopes.

## 2. Affine sections of visible blocks

In a class of $s$ pairs the $2s$ visible affine operands are coordinates grouped in pairs. Setting each such coordinate pair on a line through zero makes that visible product affine in the line parameter, since $u^2=u$. Constant assignments are also allowed. The polar matrix of a quadratic is the matrix of $f(x+y)+f(x)+f(y)+f(0)$. Joint rank means the codimension of the common radical of the scalar output polar matrices.

If the class contains a pivot product, that product must contain a cross term between two different visible coordinate pairs, or it would belong to $V$. Retain just the two variables of the cross term and set the other coordinates to zero. The restricted block supplies joint rank two. Indeed the original columns within a nonzero class are independent: at most two come from any triple, and the planes are independent. Thus no nonzero vector of product coefficients within the class disappears. We call this a contribution of one unit, two independent input directions.

**Four-pair lemma.** If all four pairs in a class are pivot pairs, it supplies two units on a four-variable section.

In visible coordinates the four original pairs of linear forms constitute an orthogonal decomposition into symplectic planes for the standard alternating form with four two-by-two exchange blocks. This follows by polarizing equality of the two sums of products. An invertible matrix preserving this form also preserves the dual form, which has the same matrix. Choice of basis inside a plane does not change its product modulo affine terms. An original plane equal to a visible coordinate plane would expose the original product, impossible here.

The checker enumerates all nondegenerate two-planes using the two smallest of the three nonzero vectors as representatives, then all unordered orthogonal decompositions by increasing plane indices. For each decomposition without a coordinate plane it tries the $3^4$ choices of nonzero line direction in each visible plane. It requires one choice for which the four restricted polar matrices have zero common radical. For restricted forms $u,v$ the matrix is $uv^\top+vu^\top$. The program checks the row rank and separately checks every nonzero candidate vector in the radical. The exact counts are

    planes=5440 total=1523200 exposed=4423 certified=1518777

As a check on completeness, in dimension $2j$ there are $(2^{2j}-1)2^{2j-1}/6$ nondegenerate planes by counting ordered symplectic bases. Multiplying for $j=4,3,2,1$ and dividing by $4!$ gives 1,523,200. Run with a C++17 compiler as indicated in the source. The conclusion uses joint rank, without assuming that all restricted outputs are themselves disjoint pair products.

For disjoint blocks the contributions add: the data variables are disjoint and there are no cross terms between blocks. Even if output coordinates are shared, testing a radical vector against a direction in a single block tests that block alone. If the chosen sections supply $k$ units, the target on the section has joint rank $2(p+k)$. All visible gates become affine. The $p+4$ remaining gates must have at least that many raw operand directions by the translation argument in U3753: a common kernel translation preserves every product label and gives constant output differences. In particular $k\le4$.

## 3. Which pivots remain?

Modulo the span of the nonpivot columns in the first quotient, the pivot columns span at least $10-t=2$ dimensions. Every A column is represented outside the pivots by U3763. Thus at least two distinct B classes have directions independent modulo the nonpivot span. Such classes contain only B pairs, two per contributing B triple. An A pivot would supply three more distinct nonzero classes separate from those two, each containing a pivot product. That would give at least five units. Hence there are no A pivots.

When $b=2$ the two B classes are separate and supply two units. When $b=3$ either three distinct classes supply three units, or one of the two independent classes contains four pivot pairs and the other contains two. The four-pair lemma then gives three units in total. Use exactly $k=b$ units and fix all other visible coordinates to constants. On this section the C pivots occupy $q=5-b$ untouched triples of private data. All other components of the restricted quadratic target lie in the other answer planes.

## 4. Projection on the section and discrepancies on the full cube

Normalize the residual circuit **on the section** by removing gates affine in the raw pins and preceding retained gates. If $r$ gates are removed, $r\le4-b$ by joint rank. For each removed gate keep a discrepancy $H_j$ on the original cube, with value zero on the section. Substitute the affine correction plus $H_j$ into later gates and outputs. This introduces no assumption of free computation in the original circuit.

Here is the precise form of a discrepancy. Every gate still has a fresh $X$ slope after substitutions: these add only combinations of earlier raw $X$ slopes. Use a fresh operand as coordinate $u$ and, if necessary, add that operand to the other so it has no $u$ coefficient. This changes the product by the first operand, an affine wiring correction over the current pins and earlier labels. On the section the gate being removed is affine in those pins and earlier labels. Differencing in $u$ forces the other operand to be constant on the section. Since preceding retained labels are independent modulo affine functions there, its coefficients on those labels must vanish. Subtract its constant times the first operand. The discrepancy has form

$$H_j=U_j\left(E_j(Y)+\sum_{\ell<j}a_{j\ell}H_\ell\right),$$

where $U_j$ has a fresh $X$ slope. The correction uses the operand itself, so earlier discrepancy terms in it are kept during substitution. The multiplier in parentheses cannot be identically zero on the full cube, since otherwise the original gate was already affine-dependent. A translation in $X$ toggling the fresh slope while annihilating preceding raw slopes preserves all earlier labels and discrepancies. In particular, whenever $E_1(Y)=1$, $H_1$ is balanced over $X$.

Apply U3760's marking procedure to the remaining independent labels on the section. Their raw slope deficit is $2(4-b-r)$ by joint rank. Project out their marked output columns and also all answer planes other than those of the $q$ C pivots. The remaining answer space has dimension at least

$$R=2q-2(4-b-r)=2+2r.$$

The reasoning here uses only the following extension of U3760. The reverse induction on fresh operands requires a quadratic target and independence of retained labels, both true on the section. It forces each surviving gate to have no coefficients on earlier retained labels. After projection the target modulo affine terms consists solely of C products, so U3760's polar-image intersection applies literally. Each surviving gate uses two independent slopes in its own nonzero C column class, and these slopes are jointly independent across surviving gates. The vanishing coefficients on preceding retained labels are wiring constants. Therefore on the full cube the operands are the same linear forms in the C data plus functions of $Y$ and linear combinations of the $H_j$. In particular there are no other raw $X$ terms, since all $X$ were free on the section.

## 5. Bounding the effect of two discrepancies

Fix $Y$ and expand the projected full-cube equations, cancelling the correct quadratic terms in $X$ from the section. Write $d_j$ for the direct output coefficient of discrepancy $H_j$. For $r=2$ we have

$$ K(X)=H_1 L_1(X)+H_2 L_2(X)+H_1H_2 w, $$

where $K,L_1,L_2$ are affine vectors in $X$, and $w$ is constant. The linear part of each $L_j$ is independent of $Y$. It has image equal to the span of the surviving output columns of all gates using $H_j$ in at least one operand. Indeed each such gate contributes its column times a nonzero combination of its two slopes, and these combinations are independent across gates. The constant parts use those same columns and $d_j$. The mixed term uses only columns of gates using discrepancies. For $r=1$ the equation is simply $K=H_1L_1$.

**One discrepancy.** Choose $Y$ with $E_1(Y)=1$. Then $H_1$ is balanced. The affine vectors $K$ and $K+L_1$ each vanish on at least half the cube. Their linear ranks are at most one. If both have rank one, their zero sets are the two complementary half-cubes of $H_1$, so their linear parts use the same scalar linear functional. Thus the rank of the linear part of $L_1$ is at most one in every case. Projecting away those active gate columns and $d_1$ loses at most two dimensions.

**Two discrepancies.** Choose $Y$ and a value $h$ of $H_1$ for which the second multiplier is one on a nonempty fiber $S=\{X:H_1=h\}$. Such a choice exists by nonredundancy on the full cube. The fiber occupies at least half the cube because $H_1$ is zero or balanced for fixed $Y$. A fixed fresh translation $\delta$ for $U_2$ preserves $S$ and toggles $H_2$ throughout it. On $S$ put $A=K+h L_1$, $B=L_2+h w$. Then $A=H_2 B$, and differencing gives

$$B(X)=\Delta_\delta A+(1+H_2(X))\Delta_\delta B.$$

Both differences on the right are constant vectors. Hence $B$ takes at most two values on at least half the cube. Each fiber of an affine map of rank $a$ occupies fraction $2^{-a}$, forcing $a\le2$. Project away the gate columns active for $H_2$ and $d_2$, at cost at most three dimensions. This kills the mixed term too. The projection works for every $Y$ by the independence of the linear part from $Y$. Now apply the one-discrepancy proof, choosing $Y$ anew. Total loss is at most five dimensions.

## 6. Lifting and completing the count

After those projections the dimension is at least two if $r=0$ or $1$, and at least one if $r=2$. Every still contributing gate has operands free of discrepancies. Some earlier projected classes may now coincide. Their slope spaces remain disjoint and jointly independent. For each resulting nonzero class, compare the output at two choices of $Y$ keeping $X$ free, as in U3765 Section 2. The target differences do not depend on $X$. Independence of all contributing slopes forces the changes in all operand offsets to vanish, by choosing a mask selecting each gate's column. Thus the surviving gates are genuine products of raw affine forms on the C data on the full cube. Each nonzero class has exactly as many such gates as pairs, with the same operand space and its product sum in $V$, by polarization and restriction to the class.

If $r=2$, necessarily $b=2$, and the independent section circuit was optimal. Before the discrepancy projections all C products were in singleton classes, since no rank deficit remained and the C planes were kept intact. At least one of those **gates** still contributes. Its two slopes are an invertible local pair on a single original product, regardless of any later merging of column classes. Its lift puts that individual product in $V$, a contradiction.

For $r=0,1$, the surviving columns span at least two dimensions, because the projected C columns span the quotient. Each nonzero class has even size within each C pivot by the pivot parity test on its lifted sum. Thus a C pivot either contributes no nonzero columns or contributes two equal nonzero columns to one class. Let $j$ be the number contributing. Then $2\le j\le q\le3$. There are at least two classes, so each contains two or four pairs. By Section 2 these newly lifted blocks supply $j$ more units.

To justify counting the extra units, return to the original circuit. The lifted gates compute products of raw affine inputs on their own disjoint C blocks. Replace those gates by direct products of these same forms, preserving their full functions, and place them alongside the original visible gates. Now use the original B sections together with the new block sections. The $2j$ newly visible gates cost nothing on this restriction, leaving at most $p+4-2j$ gates and required joint rank $2(p-2j+b+j)$. Hence $b+j\le4$. The only case left is $b=j=2$, with exactly one untouched C pivot.

In this last case the new section attains the rank minimum. No gate can be affine-dependent there. There is no rank deficit, so the same reverse induction forces every residual gate to have no coefficients on earlier residual labels. Project to the untouched C plane. Its three distinct columns force singleton products by polar-image intersection. The data of this C pivot were left entirely free. Comparing the original equations at different values of all the fixed or sectioned block data as above lifts those singletons into $V$. This contradicts the pivot condition and completes the proof.

The matching upper construction in U3763 spends one extra gate on each of up to four triples, using two mixed gates per adjacent sum and three direct products on each remaining triple. It gives exactly the claimed minimum.

## 7. Scope and next gap

There was no restriction on nonlinear depth, fan-out or intermediate degrees. This result concerns exact diagonal readouts on a family with a linear-cost solver. It does not imply a superpolynomial lower bound, randomized hardness or a barrier-resistant class separation. In particular U3761's shared error is outside the exact hypothesis. In the broader literature see Mirwald and Schnorr, [The multiplicative complexity of quadratic boolean forms](https://www.sciencedirect.com/science/article/pii/0304397592902358). Minimizing gate count alone does not prescribe which functions a circuit retains.

At five extra gates the first potential violation is $m=6$ by U3766. For six triples this asks about twenty-three gates versus the known twenty-four. The deficit can now include a zero-increment gate when $t<10$, and a section may have three spare gates. The fresh-translation and two-discrepancy arguments here do not settle that case.
