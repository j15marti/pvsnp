# PWC49. Active cuts, local candidate lists and shared witness recovery

Unconditional counterexample to a proposed lower-bound criterion. This changes PWC48's odd prime to a binary extension field and uses exactly half-size lists. It makes no claim about the original odd-prime promise or a complexity-class separation.

## Model and result

Take large k divisible by four, $w=\lceil2\log_2 k\rceil+4$, $K=\mathbb F_{2^w}$, $E=\mathbb F_{2^{2w}}$, $q=|E|$, $d=kw$, $n=3d/2$, $m=2n$. Choose m distinct points in K. The witness is a polynomial of degree below k over E. In a fixed K-basis write it as $(u,v)$ with each component a polynomial over K. Evaluation at these points respects the decomposition.

There are two groups of n rows. In the first impose $A_i(v(x_i))=b_i$. In the second impose

$$B_i(u(x_i))+h(v(x_i))=c_i.$$

Here each A and B is a public nonzero binary linear functional on K, h is the product of the first two coordinate bits, and the m independent right-hand bits are the input. Each row is a list of q/2 allowed field values. Every second-group list is nonaffine because its defining bit has degree two. Full incidence input costs $N=mq$ bits. Reading membership at zero recovers each right-hand bit on the template promise. Conversely every incidence bit is affine in that row's bit for fixed public data.

We choose the maps so the following hold simultaneously.

1. Every input has zero or one witness. Flipping **any** single row bit of **any** YES gives NO.
2. For a $1-2^{-\Omega(d)}$ fraction of splits taking n/2 rows per group per side, every fixed half has exactly $2^{d/2}$ local witnesses. Each can individually become the unique answer. Every half also has NO completions. The same splits work for all inputs.
3. Even the union of two independent local candidate lists needs exponentially many entries to cover all YES inputs of one good split. Yet one shared polynomial-size circuit finds the witness and decides feasibility across all splits.

## Simultaneous rank proof

View each group as an n by d binary evaluation matrix before adding h. Sample each functional independently and uniformly among nonzero maps. A fixed nonzero component polynomial vanishes at at most k minus one points. Elsewhere its probability of passing a homogeneous row is less than half. A union bound over polynomial, deleted row and group bounds failure of full column rank after any one deletion by

$$2n\,2^d\,2^{-(n-k)}.$$

For a fixed half-group of size $l=3d/4$, any dependency must use at least k rows because evaluation on up to k points is surjective by interpolation. For a given support of size at least k, expose all but k supported functionals. The remaining k evaluation dual spaces form a direct sum of dimension d, so at most one tuple cancels the exposed sum. The probability of dependence is at most

$$2^l(2^w-1)^{-k}=2^{-d/4+o(1)}.$$

Taking four half-groups and averaging over splits gives exponentially small expected bad fraction. Markov's inequality at threshold $2^{-d/8}$ together with the deletion bound gives a simultaneous choice. These estimates establish existence, not a deterministic efficient test for the fraction of good splits. Public maps occupy mw bits. The solver below works with supplied maps without testing that fraction.

## Forward counting and backward reconstruction

First solve the full A system for v. Compute h at the second group and solve the corrected B system for u. Check all rows. Full column ranks give uniqueness. If a first-group bit changes, all remaining first rows force the old v, contradicting the change. For a second-group change v is fixed and the remaining second rows force the old u. Thus even rows moving between cuts are consequential.

For a good half there are $2^{d-l}$ choices of v, then $2^{d-l}$ choices of u per v. Every pair prescribes its entire missing half uniquely. Distinct pairs prescribe distinct completions by global injectivity. Flipping a missing bit of any such completion gives NO.

On any good cut form a bipartite graph of YES pairs of halves. Each vertex has degree $D=2^{d/2}$, and each edge has a distinct witness. If left and right independently output at most L and R candidates per vertex, their union covers at most fraction $(L+R)/D$ of the edges by counting incidences. This also holds in expectation with shared randomness independent of the input. A deterministic interactive protocol producing at most L candidates per side per transcript with at most t communicated bits covers at most $2^{t+1}L/D$ by summing the bound over leaves. This counts explicit candidates, not compact descriptions of sets. Thus even two unbounded local generators fail with short lists, while a joint generator succeeds.

## Decision, memory and circuit charges

Fix v to zero by setting all first bits to zero. The B image has dimension d in the direct sum of two l-bit spaces and projects onto each. Modulo the pure-left and pure-right subspaces, each of dimension d minus l, this image is the graph of an isomorphism on $2l-d=d/2$ bits. Indeed two right partners of one left differ by a pure-right vector, and conversely. Selecting matched representatives gives an identity submatrix of order $2^{d/2}$. Thus deterministic exact communication is at least d/2 bits by monochromatic rectangles and at most m bits by exchange. An unrestricted XOR-AND circuit with g products gives a protocol with $2g+2$ bits by sending left contributions to both affine operands of each product, retaining products on the right and exchanging output contributions. Hence $g\ge d/4-1$.

For a fixed good half followed by its complement, a one-pass exact machine needs at least d/2 bits of fixed-width state at the boundary by the distinct identity rows. At j row bits before that cut it needs at least d/2 minus j bits in the worst case. More strongly, under uniform identity representatives the earlier state plus the j pending bits determines the representative index. The state has entropy at least d/2 minus j. For variable strings its expected length is at least d/2 minus j minus O(1), since each state has probability at most $2^{j-d/2}$ and counting short strings gives the bound. Summing through j up to d/4 gives $\Omega(d^2)$ cumulative bit-steps on some run, including control. With p fixed passes in the same order, simulating handoffs gives $(2p-1)S+1\ge d/2$ for S bits of state. Arbitrary random access invalidates this handoff model.

For fixed maps use linear left inverses on both groups, then test d independent syndrome bits (d/2 per group) for zero. This costs at most n products for h and d minus one for the final conjunction. The witness vector itself costs at most n products with arbitrary answers allowed on NO. Masking its 2d bits on NO costs at most 2d additional products. Conversely any generator correct on YES with arbitrary outputs on NO gives decision by verifying its output at cost at most n plus m minus one extra products. No multiplication is charged twice across cuts.

Dense public inverse, syndrome and evaluation maps take $O(d^2)$ bits and XOR gates. Computing them by binary elimination and building evaluation matrices from supplied field data takes conservatively $O(d^3 w^2)$ bit operations with schoolbook arithmetic and $O(d^2)$ working bits. A full list scan adds O(N) bit reads if required. With public matrices, sequential dense evaluation uses $O(d^2)$ bit accesses and O(d) scratch bits, hence $O(d^3)$ cumulative scratch bit-steps excluding input and public matrices. Charging resident storage adds its size per step. These are upper bounds, not RAM lower bounds.

## Iterating gate elimination

Apply the repository's [consequential switch lemma](consequential.md) to any r distinct row bits of the decision function F, replacing them by $x_i+b'_iy_i$ with fresh controls. Then

$$MC(F_{\rm switched})=MC(F)+r.$$

For completeness, after j eliminations write the original controls as Dv' plus an offset depending on x,y, with D constant of full column rank r minus j. In the earliest product with a nonzero free-control coefficient in either operand, solve that operand for one free control to make it zero. This uses only affine combinations of other controls and earlier control-independent wires. Delete the product. The remaining free coordinates retain an identity minor. If this stalls with free controls, the output slopes in them are constant and must vanish by y=0. Choose a nonzero row i of D and set y to the unit vector there. Varying a free control then toggles only bit i of the argument of F. Regardless of the offset this compares the two values of F at that bit for arbitrary other bits, contradicting sensitivity. After r eliminations restore the original F by y=0. The forward circuit computes the r products once. This is a statement about the exposed switch encoding, not extra intrinsic cost on ordinary lists.

The example leaves a specific obstruction. Exponential explicit local lists and active cuts can coexist with short shared descriptions of conditional solution spaces. A separation must exclude efficient joint recovery even after such descriptions and their reconstruction costs are allowed. The triangular solver supplies a counterexample to using these cut statistics alone.
