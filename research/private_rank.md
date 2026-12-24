# GCR-7 balanced private-rank rigidity, forced cut crossing, and sparse dual join

24 December 2026. Scoped unconditional results, strengthening [U3717/U3718](affine_walsh_join.md), with [finite checks](private_rank_check.py). FP versus FNP and P versus NP remain open. No hardness assumption or claim of priority for standard Walsh identities is used.

## 1. Interface

Use the explicit odd-width w >= 3 one-zero-pin reversible program of [U3710](one_pin.md). At an arbitrary cut U=V composed with W let a=p composed with W inverse and b=h composed with V, where h is terminal parity. Both are balanced. Let Z be the number of 01 cut discrepancies, equal to the number of 10 discrepancies and to the number of accepting full initializations, by [U3713](cut_density.md). All free and borrowed bits count. N is the full encoded ordinary circuit size.

Use the dependence spaces L_a,L_b of U3717 (or any valid linear dependence spaces). J=L_a intersect L_b with dimension t, d_a=dim L_a-t, d_b=dim L_b-t, d_0=w-t-d_a-d_b. Extend a basis of J separately to bases of the two spaces. In these coordinates a=a(j,u), b=b(j,v), on each j the private variables u,v independent, each pair having precisely 2^d_0 lifts. Write A=2^d_a, B=2^d_b, x_j=#u with a(j,u)=1, y_j=#v with b(j,v)=1. In particular

    Z = 2^d_0 sum_j (A-x_j)y_j
      = 2^d_0 sum_j x_j(B-y_j).

Separate balance, stronger than merely equal discrepancy orientations, gives sum_j x_j=2^(t-1) A, sum_j y_j=2^(t-1) B for t>=1. For t=0 the two functions are independent and balanced, so Z=2^(w-2).

## 2. Sharp balance-constrained private variation

**Theorem 1.** For t>=1 let m_a be the number of shared syndromes with 0<x_j<A, and m_b similarly. Every nonzero m_i is at least two. Moreover

    2Z >= 2^d_0 [B m_a + A m_b - 2 c],

where c is the number of syndromes mixed on both sides. Thus
- m_a>0 implies Z>=2^(w-dim L_a), and m_b>0 implies Z>=2^(w-dim L_b).
- If both are positive then Z>=2^d_0(A+B-2).
- If Z<2^(w-dim L_a), a factors through J, and likewise for b.
- If Z=1 and w>=3 then d_0=0 and one of the two dependence spaces is the full w-dimensional space. In particular the two-positive-private-dimensions alternative of U3718 is impossible in this width range, not merely constrained to t=w-2.

Proof. Separate balance makes each sum an integer multiple of its private-domain size. If exactly one term were strictly between zero and that size, the sum would not be divisible by it. On a mixed-a-only syndrome the number of discrepancies of both orientations, before multiplying by 2^d_0, is at least B; on a mixed-b-only syndrome it is at least A. If both are mixed it is

    x(B-y)+(A-x)y >= A+B-2.

This bilinear expression attains its minimum on the rectangle [1,A-1] x [1,B-1] at a corner. The corner values are A+B-2 or (A-1)(B-1)+1, whose difference is (A-2)(B-2)>=0. Summing proves the inequality, ignoring nonnegative contributions from constant fibers. If both m_i>0 then A,B>=2 and c<=min(m_a,m_b), so B m_a+A m_b-2c >= 2(A+B-2): remove the common two guaranteed mixed incidences on each side, or use monotonicity in the two counts of the expression with c=min. If only a varies, each mixed-a syndrome contributes at least B even if the other side also varies, since each b-private assignment has at least one disagreeing a-private assignment. Therefore 2Z>=2^d_0 B m_a>=2^(d_0+1) B, and d_0+d_b=w-dim L_a. The other bound is symmetric.

For Z=1 integrality gives d_0=0. If t=0 then independent balance gives Z=2^(w-2)>=2. If t>=1 and both private dimensions are positive, any mixed syndrome on either side forces Z>=2 by the preceding bound. If neither varies, the two outputs are constant on fibers; each disagreeing 01 fiber contributes A B>=4. Both cases contradict Z=1. Hence at least one private dimension vanishes; combined with d_0=0, the other dependence space is full. The same argument applies to Z/2^d_0=1 on the effective quotient if its dimension is at least three.

Sharpness of the two-private bound for t>=2 and d_a,d_b>=1. Write j=(s,j') with one common bit s and t-1 common control bits j'. Set a=s XOR [j'=0 and u=0], b=s XOR [j'=0 and v=0]. These are balanced in s. Only the syndromes (s,0) are mixed, with counts (x,y)=(1,1) or (A-1,B-1). Thus Z=2^d_0(A+B-2). Both row spaces are intrinsically minimal: a minterm of at least two control bits has a derivative in any nonzero control direction equal to 1 at exactly two points, neither identically zero nor identically one. Hence the only translation period on the relevant coordinates, including s, is zero. The same holds for b. The construction is realized by two explicit reversible controlled toggles, with the parity gather as in U3710 and its polynomial dirty-workspace compiler if native rows are needed. Every borrowed or extra free bit multiplies the full count; the assertion of exact equality uses d_0 including those bits at the logical cut. It does not claim a native ancilla-free construction for every parameter.

For Z=0, U3717 already gives factorization through J and agreement of the two values on every syndrome. The positive-count restrictions above distinguish scarcity from exact equality; no density-based lower bound applies to all NO circuits.

## 3. Forced nearly full shared dependence during a rare-witness run

For a scalar Boolean function f define the intrinsic period space K_f={v : f(z+v)=f(z) for every z}, a linear subspace, and intrinsic dependence L_f=K_f perpendicular. This is a valid dependence space because f is constant on cosets of K_f; every other valid dependence space contains it. Define r_f=dim L_f.

**Theorem 2.** Suppose 0<Z<2^(w-2), and put ell=floor(log2 Z), R=w-ell. On every cut, max(r_a,r_b)>=R. In particular, if Z=1, one side always has full intrinsic rank. Moreover some single native product row has both its immediately preceding and following cuts satisfying

    dim(L_a intersect L_b) >= w-2 ell-2.

If this lower bound is negative it is vacuous. A supplied syntactic dependence space cannot have smaller shared intersection than the intrinsic intersection.

Proof. At any cut use the intrinsic spaces in Theorem 1. The independent t=0 case is excluded. If either function varies over its private coordinates, its rank is at least R by Theorem 1. If neither varies, both intrinsic spaces equal J by minimality. At least one shared syndrome has 01 and each such syndrome has exactly 2^(w-t) lifts, so Z>=2^(w-t), giving t>=R. This proves the first claim without an assumption on the rank of an arbitrary solver circuit.

An invertible affine gate preserves intrinsic rank. For a Toffoli G toggling one target by the product of two control lanes, K_f intersected with the two control-coordinate kernels is a subspace of K_(f composed with G): for each such v, G(z+v)=G(z)+v. Its codimension in K_f is at most two. Applying the argument again using G inverse=G gives |r_(f composed with G)-r_f|<=2. When moving the reversible cut across a native row, both scalar functions change by composition with that row (or its inverse, equal here), so each rank changes by at most two. At the initial cut r_a=1, and at the final cut r_b=1. Since R>=3, some cut first has r_a>=R. Immediately before it r_a>=R-2 and r_b>=R by the first claim. Immediately after it r_a>=R and r_b>=R-2. The crossing cannot be affine. The dimension of the intersection of two row spaces is at least the sum of their dimensions minus w. This proves the result.

This argument matches the simultaneous expansion/contraction motivation precisely as an intrinsic structural necessary condition *on the public reversible evaluation trace*. It does not force a different circuit to evaluate that trace. The unique-full-witness promise is not established NP-complete; the U3710 dirty-workspace compiler generally duplicates witnesses, which is why the quantitative Z bound matters. For Z polynomial in the input length and w much larger than log N, the crossing rank is w-O(log N). This is not by itself a time or gate lower bound.

## 4. Forward: sparse dual joins without a full shared-syndrome table

**Theorem 3.** In the supplied XOR/AND interface of U3717, build disjoint affine leaf partitions on each side by branching on affine first operands and finally on the readout, discarding inconsistent cells. For each nonempty cell P let D_P be its dimension, and let e_P be the dimension of its projected image under J. Define the actual sparse budget

    B_sparse = sum over cells on both sides 2^(t-e_P).

Then all four cut outcome counts and a state of any nonempty outcome are obtainable in deterministic poly(N) B_sparse bit time and space, without enumerating the entire shared space of size 2^t. The U3717 mixed primal/dual algorithm and unstructured branching remain alternatives; one may race the deterministic algorithms with polynomial overhead. This bound counts the actual partition built, not the least partition over all circuits and not merely the final distinct Fourier coefficients.

Proof. A cell projects to j_0+E_P with e_P=dim E_P, and contributes c_P(j)=2^(D_P-e_P) on that affine subspace and zero elsewhere. Its integer unnormalized Walsh transform is 2^D_P (-1)^(v dot j_0) for v in E_P perpendicular, and zero otherwise. Gaussian elimination gives a basis of E_P perpendicular; enumerate its 2^(t-e_P) elements and accumulate exact coefficients in a sorted dictionary for the cell's output and side. This charges every coefficient contribution including cancellations. Each partition has at most its number of nonempty leaves at each depth because every surviving node has a descendant leaf; testing inconsistent children also costs only polynomial overhead per surviving node. Thus producing the cells and coefficients costs poly(N) B_sparse. Address bits, sorting, and integer arithmetic (coefficients and products have O(poly(N)) bits) are included.

The joint count from U3717 followed by Walsh Parseval is

    count(i,l) = 2^(-w) sum_v hat A_i(v) hat B_l(v),

where A_i and B_l are the full-state fiber histograms. Use a merge of sorted dictionaries, not a dense Walsh transform. This is exact.

For witness extraction repeat the count on a progressively fixed prefix of the common coordinates j, choosing a nonempty child each time. After k fixed shared coordinates, the normalization is 2^(-(w-k)); the fiber size remains 2^(w-t). A nonempty intersection of the old projected affine space with the prefix equations loses at most k dimensions, so its codimension in the remaining t-k coordinates is at most the original t-e_P. Restrict each cell by the prefix equations, recompute a point and basis and enumerate its shortened dual support. Therefore at most t+1 recalculations cost poly(N) B_sparse. On the final syndrome choose a matching cell from each side, solve their compatible affine equations together using the independent private coordinates, and invert W for a 01 witness. No test of semantic optimality or uncharged oracle is needed.

Example: two selectors a=s XOR D[u], b=s XOR D[v] on a shared bank of 2^k data bits D and a shared bit s, with distinct private k-bit addresses. A recognized explicit multiplexer circuit can first branch on its own private address bits and then on the selected affine output, obtaining 2^(k+1) cells per side. This is a valid alternate affine decision partition on rows of the dependence spaces, generated and checked by the stated circuit simplification (branch on addresses, constant-fold the mux, then branch on output). Each projected cell has codimension one in the common data and s space. Here B_sparse=O(2^k), whereas 2^t=2^(2^k+1). Thus the sparse bound allows a polynomial-time exact join for large shared rank. This easy family is an algorithmic control, not a candidate hard family. The general theorem does not presume this alternate branching strategy exists, or can be found optimally.

## 5. Backward: sparse witnesses force large exact Walsh support at the crossing

**Theorem 4.** At any YES cut, write S_a=#nonzero Walsh coefficients of A_0 and S_b=#nonzero Walsh coefficients of B_1. Then

    S_a S_b >= 2^(t+d_0)/Z.

In particular the exact sparse representation of the two histograms together requires at least 2 sqrt(2^(t+d_0)/Z) nonzero entries (and the cell budget of Theorem 3 is at least this large). At the forced crossing of Theorem 2 the bound is at least 2 sqrt(2^(w-2ell-2)/Z), exponential in w for ell=O(log N) and w sufficiently larger than log N.

Proof. The nonzero fiber counts H(j)=A_0(j) B_1(j)/2^(w-t) are positive integer multiples of 2^d_0 by the independent-private formula. Thus #supp H<=Z/2^d_0. For a nonzero function H on F2^t, unnormalized Walsh Parseval and Cauchy-Schwarz give

    2^t ||H||_2^2 = ||hat H||_2^2
        <= #supp(hat H) ||H||_1^2
        <= #supp(hat H) #supp(H) ||H||_2^2.

Consequently #supp(hat H) >= 2^(t+d_0)/Z. The Walsh transform of a pointwise product is proportional to convolution of the Walsh transforms; its support is contained in the sumset of their supports, of cardinality at most S_a S_b. The displayed inequality follows, and arithmetic-geometric mean gives the total-entry bound. Aggregating the cells cannot produce more nonzero entries than contributions, so the same lower bound holds on B_sparse. The crossing statement uses only t>=w-2ell-2 and d_0>=0. For Z=0 the product H vanishes identically and the uncertainty argument has no force.

The lower bound is on an exact explicit spectral representation needed by a particular join method at a particular cut. It holds even after exact cancellation in that representation, not only for the raw number of gates or leaves. It does NOT imply that polynomial search must materialize the two histograms, select that cut, use a Fourier representation, or even distinguish exact counts. A recursive algorithm could use a different cut, skip counting, or exploit circuit structure. The uncertainty bound does not establish hardness of implicit access to coefficients. [U3711](quadratic_cut.md) shows large affine covers on an easy NO instance, and [U3723](edit_teaching.md) shows an exponential fixed-test family with direct easy dynamic search. These are mandatory safeguards against interpreting representation growth as solver growth.

### Explicit easy SAT and NO controls for the new spectral obstruction

For a family with n core input bits, use U3710's dirty-workspace compiler on F(x)=AND_i (NOT x_i). Its balanced tree has O(log n) depth, so it uses q=O(log n) free borrowed and padding bits and a polynomial number of native rows. The accepting predicate on the zero pin is exactly F. There are exactly Z=2^q accepting full initializations, w=n+q+1, and the all-zero initial state is a witness. The family has a constant-output witness selector (w output zeros), even without an inverse evaluation. For n>=3 the hypotheses of Theorem 2 hold and ell=q. Its forced crossing has t>=n-q-1; Theorem 4 requires S_a S_b>=2^(n-2q-1), hence at least one histogram has 2^Omega(n) nonzero Walsh coefficients. This is a superpolynomial explicit representation cost in the polynomial-length native input. Thus a transfer that takes *any* valid witness selector on these instances and requires it to materialize the two exact histograms at the forced crossing with polynomial overhead is false, even on a polynomial-size easy family. Finding a non-bypassable predicate of the selector rather than the verifier's evaluation history is indispensable.

There is also an easy NO control where spectra are dense. Use the reversible prefix A toggling s by the n-bit zero minterm, with q freely borrowed bits restored. Follow it by A inverse and the parity gather, so terminal parity is the original pin s. The entire program is NO. At the logical middle cut a=b=s XOR [x=0]; both have intrinsic dependence rank n+1 for n>=2, independent of the restored borrowed bits. On the common s,x coordinates compare a to the function s: the signed difference has value +1 at (0,0), -1 at (1,0), and is zero elsewhere. Its Walsh coefficient is 2 for every frequency with s-frequency 1 and zero otherwise. The function s contributes only at the zero frequency and the pure s frequency; at the latter the coefficient is -2^n, so for n>=2 there is no cancellation. Accordingly both complementary full fiber histograms have at least 2^n nonzero common frequencies (with the lift factor 2^q). Yet the NO result follows directly by cancellation of the prefix and its inverse. Theorem 4 supplies a *necessary* lower bound for rare YES counts, not a universal upper bound or a hardness dichotomy for NO.

## 6. Bidirectional closure, barrier audit, and current review

The strongest useful forward result is the exact sparse join and self-reduction, with all partition and coefficient construction charged. The backward result is the compulsory high intrinsic rank at a crossing for scarce satisfying initializations and an exponential bound on sparse spectral representation there. The two meet on the representation, not yet on the resource of an arbitrary witness selector. A reduction from an arbitrary polynomial witness circuit to this exact two-histogram representation with polynomial overhead would close that local gap, but is unsupported and the easy examples warn against it. Even such a transfer needs a uniform hard family or uniform-input-length quantifier, plus robustness to changed witness multiplicities and bypassed cuts. Do not quietly substitute the explicit verifier cost for the selector cost.

The two review folders were screened, including the 1431Z review and the 06:35 PST 97-commit review dated 24 December. Their audit-group sqrt(N) result and the direct-sum/locality questions concern a distinct search-circuit route; [audit_groups](audit_groups.md) shows a square-root residual group obstruction but does not supply the missing compulsory spectral representation. [pnp RRC-1](https://github.com/j15marti/pnp/blob/95dbb0c592e1b62cce33d98a823ab0105a78a24c/research/agents/nonrelativizing/2026-12-03_1300Z_SYNTHESIS_RANK_RESET.md) explicitly charges rank discovery and includes an exponential rank-reset failure even when a root is easy, a relevant control. [konard/p-vs-np](https://github.com/konard/p-vs-np) distinguishes its verified finite-machine inclusion from the unresolved separation; there is no transferable separation theorem in the checked README.

The source-specific rank-step proof uses ordinary local row semantics; the other identities are finite combinatorics, valid for opaque functions as well. An arbitrary reversible oracle gate can change dependence rank by more than two, so the crossing proof need not extend to that model; this failure of a lemma to extend is not evidence that an FP/FNP separation has been proved nonrelativizing. [Two-pin extensions](two_pin_extensions.md) gives a one-query exact decision and O(w) witness queries with a canonical large-prime multilinear inverse-pin extension, so the one-pin algebraic-access route cannot be claimed to bypass algebrization. Compare Aaronson and Wigderson, [Algebrization: A New Barrier in Complexity Theory](https://www.scottaaronson.com/papers/alg.pdf), and Golovnev et al., [On the limits of gate elimination](https://doi.org/10.1016/j.jcss.2018.04.005). The exact ordinary input list and functional output are essential, but we have not proved a nonrelativizing or nonalgebrizing separation. No new conditional separation is asserted.

Priorities: (1) find a reusable original-core-pin obligation whose verified selector cannot bypass the high-rank crossing, rather than charging a fixed evaluation schedule; (2) prove a charged reduction from search circuits to a representation-independent obstruction, or find a counterexample; (3) use the two-pin split versus joint extension control to test the actual nonalgebrizing bridge; (4) connect a valid superpolynomial uniform search bound to SAT self-reduction and/or a checked hierarchy contradiction; (5) independently test whether direct-sum amplification of universal audit groups survives sharing and the known locality/gate-elimination limitations. The strongest result here is the new sharp rare-witness condition and spectral budget obstruction, not a class separation.

## 7. Finite controls

The independent deterministic checker enumerates 12,204 balanced pairs of private count arrays, 144 sharp parametric controls, 4,388 sparse Walsh count checks including prefix restrictions and uncertainty, and 210 balanced three-lane Toffoli rank-step checks. All passed. These finite tests supplement, not replace, the algebraic proofs.
