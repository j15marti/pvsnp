# Translated search with no unique answers

This extends [address-first elimination](address_first.md), section 3. All results concern exposed inputs and binary AND count with free affine maps over GF(2), fan-out and arbitrary sharing. No complexity class separation is claimed.

## A bound from several witness sets

At one size take a relation R with at least one solvable input. Let S be the minimum AND count to select any valid padded witness on solvable inputs. For a fixed affine mask M with n=2m output bits, set

    L_F = span { M(w)+M(w') : w,w' valid for F }
    L = intersection over solvable F of L_F,  l = dim L.
    b = max dim E such that E intersects each L_F^perp only at zero.

Add independent n-bit inputs W and a_1,...,a_d. Require a valid w and all of

    Q(T), a_1 dot T, ..., a_d dot T
    T = W + M(w),  Q(X,Y) = X dot Y.

Let S+ denote the resulting minimum. Then

    d(n-b) + max(0,m-l) - l <= S+ - S <= dn + m.

In particular **the increment is exactly dn+m when b=0 (which also forces l=0 since b is at least l by choosing a dual space pairing perfectly with L)**, even if every input has many answers. A subcollection of solvable inputs suffices to certify b=0. Intersection is taken after applying the mask.

### Proof

An optimal selector followed by direct products gives the upper bound. In any joint solver eliminate the address pins first. At the earliest AND with a remaining address in an affine operand, solve that operand to zero for one such pin and substitute everywhere. Earlier ANDs are independent of the remaining pins, so substitution is acyclic and deletes at least one AND. Keep all unsolved pins even if unused. The lifted address is Uu+v(F,W) with U injective by its surviving identity rows. All outputs are affine in u with slopes independent of F,W because no remaining AND reads u. Every lifted query remains legal on solvable F.

Write B for the slope of M(w) in u. Each column belongs to every L_F by comparing two answers, so rank B <= l. For h in ker B the mask stays fixed along h. The change of dot output i is therefore

    (U_i h) dot (W + M(w)),

a constant independent of W,F,u. If U_i h is orthogonal to L_F for some F, its pairing with the mask is constant on that fiber. Varying W freely forces U_i h=0. More generally the whole space E_i=U_i(ker B) meets each L_F^perp trivially.

**Important dimension detail.** Trivial intersection with each orthogonal complement alone does not imply dim E_i <= l. This is why the first pass uses b.

One can even replace b in the bound by the largest dimension of E for which every fiber of masks projects onto the entire dual of E under dot pairing. Indeed, fix F and u. For all h in ker B simultaneously, the restriction of the functional M(w) to E_i equals that of W plus a fixed functional by the displayed change formula. Varying W realizes every functional. This sharper parameter is at most b since orthogonality to all differences would forbid surjectivity on any nonzero direction. Keep l unchanged in this refinement.

The first pass leaves at most db+l pins by injectivity on ker B and rank-nullity. For the second pass fix u and eliminate W in the same manner. With k surviving pins z, W=Vz+c(F) with V injective. The new mask slope C again has image in L. Thus T has slope V+C of rank at least k-l. Since Q(T) is affine in z, taking second differences makes this image totally isotropic for the nonsingular alternating form swapping the halves. Its dimension is at most m by containment in its orthogonal complement. This deletes at least max(0,m-l) further gates. Fix the survivors. The remaining circuit still selects for R, proving the bound.

## Example with every answer ambiguous

Take all graphs on 2k vertices with at least two k-cliques, k>=2, and use incidence vectors as masks. For any pair i,j take a complete graph on k+1 vertices containing i,j, remove edge ij and isolate the rest. Exactly two k-cliques remain, with difference e_i+e_j. These lines have zero common intersection. For b, the all-ones vector is orthogonal to every such line, but more is needed. Every binary vector has two equal coordinates, so it is orthogonal to at least one such line. Hence b=0. The exact increment is 2kd+k.

To transfer ordinary solvable half-clique search on 2r vertices to this promise, add two mutually nonadjacent vertices each adjacent to every old vertex. Any old r-clique extends in two ways to size r+1. Every returned (r+1)-clique contains at least r old vertices. Keeping the first r old members takes polynomial time. On a negative input no valid answer can pass verification. This reduction does not preserve exact AND count.

## Why both parameters matter

For two fibers with mask sets {00,10} and {00,01}, l=0 but b=1 via the line through 11. A selector can force T to have even parity by flipping the available coordinate according to W's parity. With the fiber selected by one bit this costs one AND. Both coordinates of T then coincide, Q(T) is linear in T, and each address costs one AND. Thus S=0 and S+ <= d+1 < 2d+1 for d>=1. In particular an intersection argument alone would give a false theorem.

The additive charge is linear in the new pins. The upper bound shows precisely why repeating these wrappers cannot by itself force superpolynomial growth in total explicit input length. The argument gives no lower bound for the original selector and establishes no oracle barrier escape.

Related background: [Boyar and Find, Multiplicative Complexity of Vector Valued Boolean Functions](https://arxiv.org/abs/1407.6169).
