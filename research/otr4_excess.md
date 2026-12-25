# Extra gates and hidden products in five-bit OTR-4-v2

[Finite checks](check_otr4_excess.js). Builds on [U3760 and U3761](otr4_stability.md) and [U3753](compressed_pairs.md). These results concern exact readouts on a full cube of inputs to a restricted, easy witness family. They do not imply a complexity-class separation.

## Setting and results

Use the literal U3760 Section 4 frame, with the zero reference, three equal registers, zero routes, affine data pins and two overlapping 01111 records per triple. The complete unique witness and the adjacent sums below are affinely interconvertible given the data. This permits restriction from a solver on the serialized pins. There are $n=3g$ independent binary products $P_i=x_i y_i$. In each triple require $P_1+P_2$ and $P_2+P_3$ (local numbering). Write $F=MP$ and $c_i$ for the columns of $M$. Each block of three columns consists of the three nonzero vectors of its own two-dimensional coordinate plane. Arithmetic on functions is over the binary field.

Charge binary AND gates, with arbitrary affine operations, sharing, depth, retention and cancellation. Modulo affine functions of the data let $V$ be the span of all AND labels and $P^*$ the span of all $P_i$. For an exact circuit put

$$h=\dim(V\cap P^*)-2g,\qquad m=g-h.$$

Thus $m$ counts missing diagonal dimensions. The $2g$ answer coordinates always belong to the intersection. The minimum cost is $n$ by U3753.

* **U3763.** At cost at most $n+e$, every exact DAG satisfies $2m\le 3e$. In particular $h\ge\max(0,g-\lfloor3e/2\rfloor)$. Erasing all hidden dimensions costs at least $\lceil 2g/3\rceil$ extra ANDs. This improves U3760's $\lceil g/2\rceil$. At one extra gate the exact minimum of $h$ is $g-1$.
* **U3764.** If each retained AND label as a Boolean function has algebraic degree at most two, the exact minimum of $h$ is $\max(0,g-e)$. This includes nested circuits satisfying the semantic degree bound. In particular any counterexample to $m\le e$ must use an intermediate of degree at least three. The same lower bound holds on every fixed tape of a fixed fair-coin DAG with joint degree at most two on data and coins at every label and worst-input success strictly above $3/4$.

The matching examples use U3760 Section 3. For each of up to $e$ triples replace its three direct products by two gates per adjacent sum, $(x_i+x_{i+1})y_i$ and $x_{i+1}(y_i+y_{i+1})$. Their private cross term forces equal coefficients in every diagonal readout. This loses one hidden dimension per extra gate.

## 1. The projection and a count of missing dimensions

Identify $P^*$ with its coefficient space. The annihilator of $V\cap P^*$ consists of vectors constant on each triple, by orthogonality to both answers. Denote their block values by $Z\subseteq\mathbb F_2^g$, of dimension $m$. Choose $m$ pivot triples $T$ on which the projection of $Z$ is onto.

Use U3760 Section 2, including its preliminary removal of affine-dependent labels. This preserves $V$ and leaves $s\le n+e$ labels. It gives a subspace $D$ of the answer vector space, of dimension $t\le 2e$. For each nonzero coset of columns modulo $D$, its product sum belongs to $V$. We also need the following details of that proof.

Call $i$ private when $c_i\in D$, and write $p$ for their number. Call gates with nonzero projected output coefficient visible. Their raw affine operand slopes are jointly independent, their operands have no earlier-label terms, and each slope is supported on pairs of its own nonzero coset. In particular the visible gates depend only on nonprivate data. There are exactly $n-p$ visible gates. Indeed for any nonzero coset choose a scalar mask selecting it. The polar image restricted to its data block has dimension twice the number of its pairs. On the gate side this dimension equals twice the number of visible gates of this coset by slope independence and disjoint supports. This gives equality separately in every coset.

Let $b$ count the pivot triples having exactly one private pair. A triple has zero, one or three private pairs because its columns sum to zero. We first show

$$2m\le t+b.$$

In the answer quotient by $D$, further factor out the span of all columns outside $T$, of dimension at most $2(g-m)$ before this further quotient. In any pivot triple with no private pair, each of the three original cosets modulo $D$ is distinct and nonzero. Each must occur outside $T$. Otherwise its full class sum would pair to one with the member of $Z$ taking value one at this pivot and zero on the other pivots. This contradicts membership of the class sum in $V$. Hence all three columns vanish in the further quotient. A pivot triple with three private pairs contributes nothing. A pivot triple with one private pair contributes at most one dimension because its two surviving projections coincide. Thus $2g-t\le 2(g-m)+b$, as claimed.

## 2. U3763. Specialize a whole pair at a time

The extra fact is $b\le e$. We give the circuit substitution carefully since deleting just one operand while fixing the same side of every pair in advance need not work.

Keep all visible gates unchanged. At each stage all unprocessed private pairs remain completely free. Processed pairs have product zero. Pick the earliest remaining AND with an operand containing a nonzero raw coefficient of any unprocessed private variable, after expanding affine wiring. Such a gate must exist while a private pair remains. Otherwise, by induction all remaining ANDs ignore the free private pairs and the outputs would be affine in those variables, contrary to a nonzero column of a still required product.

Suppose the chosen operand contains $x_i$ (interchange names if needed). Set $y_i=0$ and solve the operand equation for $x_i$ to make that operand zero. This expresses $x_i$ affinely in remaining raw variables, constants and earlier gate labels. All those earlier labels ignore every unprocessed private pair by the earliest choice. Thus substitution into later gates and outputs is acyclic and uses no new AND. Delete the chosen gate, replacing its value by zero. The pair product is zero even if the substituted variable depends on other free pairs. The remaining pairs are unrestricted. Previously imposed zero products stay zero under composition. No visible gate is changed or deleted. These substitutions may be nonlinear as functions of data and need not preserve the original retained space.

After $p$ steps, at most $s-p-(n-p)\le e$ gates besides the visible ones remain. The outputs are exactly $F$ with all private products set to zero. For each of the $b$ pivot triples pick an adjacent sum containing its private pair. The specialized answer is a single nonprivate product of this triple. These $b$ products are linearly independent modulo the **original visible span and affine functions**. Indeed any dependence among them modulo that span would also be a dependence modulo $V$ on the full original cube, since all functions in the asserted relation ignore private variables. Pairing with members of $Z$ having arbitrary pivot values forces all coefficients to vanish.

The new gates can add at most $e$ dimensions to that unchanged visible span. This proves $b\le e$ and hence $2m\le t+b\le3e$. In particular the argument never assumes that the other gates retain their original functions.

## 3. U3764. Quadratic labels and surplus columns

### Flattening without changing the span

Remove redundant labels as before. For an AND of operands $A,B$ the four indicators of their joint values are $AB,A+AB,B+AB,1+A+B+AB$. Each has degree at most two by the hypothesis. All are nonzero, since a missing cell would express the gate affinely in its operands. A nonzero Boolean polynomial of degree at most two has weight at least $1/4$ as a fraction of the cube. For example, freeze all variables outside a maximum-degree monomial. It survives on each resulting subcube. Since these four cells partition the cube, all have weight exactly $1/4$.

For completeness a quadratic of weight $1/4$ is the product of two affine functions. Reduce its alternating polar matrix to nonsingular two-by-two blocks and a radical by an invertible linear change of basis. Its polynomial is a sum of $r$ disjoint pair products plus an affine function. A nonzero linear term on the radical makes it balanced. Otherwise complete each pair by translations to remove the linear terms, leaving a constant. Its absolute sign bias is $2^{-r}$ by independence of the pairs. Weight $1/4$ forces $r=1$ and the constant after translations is zero. Thus every remaining gate label, in particular $AB$, can be implemented directly by one product of raw affine forms. This replacement preserves its function, the budget and the retained span.

### Projecting away one excess direction at a time

Start with $D=0$ and project the identity $MP=\sum_j d_jG_j$ modulo affine functions to the current answer quotient. Count only nonzero projected columns on both sides, with multiplicity. Write $N$ for their number on the data side and $S$ on the gate side. Always $S\ge N$: the span of the images of all scalar polar matrices on the data side has dimension $2N$, and all those images lie in the span of $2S$ gate slopes. Projected-away gates cost nothing in this comparison because all gates have been flattened.

If $S>N$, some nonzero coset has strictly larger gate multiplicity than data multiplicity. Adjoin a representative to $D$. Only that coset becomes zero among previously nonzero cosets. Other cosets may merge but their counts still add. Hence the nonnegative difference $S-N$ drops by at least one. In at most $e$ steps equality holds and $t=\dim D\le e$.

At equality the $2S$ slopes are independent and span exactly the live data coordinates. The polar-image intersection argument of U3753 Section 2 now gives every nonzero class sum in $V$. Explicitly, for each mask the selected slope span equals the selected data span. Intersecting over masks selecting one gate's projected column confines its slopes to the pairs of that class. Restricting to this block recovers its sum modulo affine functions. Section 1 gives $2m\le t+b\le e+m$, hence $m\le e$.

### Randomization and scope

For fixed data, each output error bit of a jointly quadratic fixed DAG is a degree-at-most-two polynomial of the independent fair coins. If nonzero, its probability of being one is at least $1/4$. With worst-input joint success above $3/4$, all tapes are therefore exact. Apply the deterministic result separately to each tape. This does not cover free random selection of entire circuits, or circuits merely quadratic in the data after coin fixing.

The cubic gate labels in U3761 evade the flattening argument. For exact unrestricted circuits we do not know how to remove high-degree intermediates while preserving both cost and retained span. Nor does an arbitrary extra budget force recurrence: the explicit four-gate construction on each triple ends with $h=0$ and has no higher-degree intermediates. All bounds concern one linear-size computation on an easy restriction, with no oracle-barrier conclusion.
