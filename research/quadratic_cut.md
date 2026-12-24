# Exact affine cover bounds at a reversible GCR-7 cut

24 December 2026. This note uses the [U3710 interface](one_pin.md). The question is whether an explicitly given sequence of reversible local gates maps any state with pin p=0 to odd terminal parity. The gate list and dimensions are public. The candidate witness is the initial state. Let the affine cover number be the minimum length of an explicit list of affine subspaces whose union is exactly the specified set. Affine subspaces may overlap and may be projected from larger affine spaces. A projection of an affine subspace is still affine.

This follows the representation-versus-solver distinction in [U3168](https://github.com/j15marti/pvsnp/blob/3c030395740d2b201dda82721e24ff7d69b8322e/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-16_115926Z_self_referential_affine_cover_field_counterexample.md). The new statements concern exact minima for the one-pin interface, including both sides of a cut on a NO instance.

## The affine geometry

Let q(x,y)=x·y over GF(2), with k≥1 bits in each vector. Its polar form is B((x,y),(x',y'))=x·y'+x'·y. If q is constant on a coset v+L, taking second differences forces B restricted to L×L to vanish. Nondegeneracy gives dim L≤k. If dim L=k, then L equals its orthogonal complement. The condition for constancy on v+L is B(v,l)=q(l) for all l in L. The map from cosets of L to linear functionals on L given by v↦B(v,−) is bijective. Since q restricted to L is linear, there is exactly one constant coset. All other cosets have signed sum zero. Summing first over y gives the total signed sum of q as 2^k, so the unique constant coset has value zero.

It follows that an affine subset of q=1 contains at most 2^(k−1) points. There are (2^k−1)2^(k−1) ones. Fixing each nonzero x gives a matching affine cover, with one affine hyperplane in y per x. Thus the cover number is exactly 2^k−1.

For either graph p=q(x,y)+b with b fixed, projection onto (x,y) is injective. An affine subspace in the graph projects to a subspace on which q is affine. Its direction is again isotropic by second differences, so it has at most 2^k points. There are 2^(2k) graph points. Fixing x gives one affine graph over y per x, so its cover number is exactly 2^k. All three bounds survive arbitrary free workspace by projecting away workspace for the lower bound and taking a product with the workspace cube for the upper bound.

## Native YES instance with k product gates

Use one pin p in lane zero, k triples (target,x_i,y_i) in consecutive lanes, and one unused lane if needed for odd width. Apply the affine operation that toggles p by the parity of every other lane while preserving them. It uses a reverse sweep of neighbor CNOTs on the suffix, one CNOT to lane zero, and an undo sweep on the suffix. Now apply one native Toffoli in each triple. Terminal parity is p+q(x,y). Thus on p=0 the complete accepting set has exact cover number 2^k−1. There are O(k) rows and lanes, so a dense explicit constant-width row encoding has O(k²) bits with dimensions charged. The lower bound is superpolynomial in that encoding. Yet selecting x=y=e_1 gives a witness immediately. The number of lists or retained systems needed to describe the **entire** witness set places no corresponding constraint on search for one witness.

## Native NO instance with two large cut sets

Use the reversible toggle A that writes p←p+q(x,y) while preserving every other lane. Compile each toggle by x_i y_i using the CNOT routing from U3710 and restore the routing afterward. The forward prefix is A. The suffix first applies A inverse, then gathers parity into p as above, so the complete circuit has terminal parity equal to the original p. At the cut, the forward states from p=0 and the backward states from odd terminal parity are exactly

    forward:  p = q(x,y)
    backward: p = q(x,y)+1.

Both affine cover numbers are exactly 2^k, even with arbitrary choice of the affine pieces and projected affine auxiliary variables. Their disjointness has a short certificate. Verify the prefix and suffix gate identities and add the two equations to obtain 0=1. The compiled sequence has O(k²) native rows, using O(k) lanes. This rules out deducing a general time lower bound from the sum of the two minimum affine cover sizes. The same expression serves both directions.

## Put the affine cover bound inside an NP-complete family

For a nonempty 3-CNF F(x), introduce independent u,v of length k≥1 and use the U3710 compiler on F(x) AND (u·v). For precision, encode the Boolean product and XOR computation by an acyclic circuit and its 3-CNF gate constraints with extension variables, fix its output to one by a unit clause, and compile the resulting formula. Every complete assignment of the data bits has at most one valid extension in the gate variables. Accepting initial states exist exactly when F is satisfiable, since u=v=e_1 is available. A satisfying x is recovered from any accepting state, and any satisfying x extends to a witness in polynomial time. Taking k equal to the source variable count gives a fixed polynomial-size reduction.

Fix any satisfying x and project the accepting slice onto (u,v). The image is exactly u·v=1. Any affine cover of the full accepting set must restrict and project to a cover of that slice. Therefore at least 2^k−1 pieces are necessary on every YES instance in this compiled family. This remains an affine representation lower bound. A solver that receives the source formula, or a compiler provenance record from which it can recover the source formula, may solve F directly and then fill the product coordinates. No assumption of source recovery from arbitrary gate lists is needed. NP-completeness and exponential affine cover size can coexist without the latter furnishing a lower bound for the decision problem.

## Adversarial edit and dynamic comparison

Changing only the terminal parity requirement complements the accepting set in the native YES family. The new set is q=0. Its cardinality is (2^k+1)2^(k−1), so the maximum affine piece size 2^k gives a lower bound of only 2^(k−1)+1. For the edit itself, fixed witnesses x=y=e_1 and x=y=0 suffice for alternating requests. Every previous full witness fails the flipped requirement, yet a two-entry cache suffices. For provenance, use the exact gate list, boundary and reduced affine equations as memoization keys. Hash collisions can be resolved by full equality. This may deduplicate affine pieces and cannot reduce the proved minimum for an explicit cover.

A solver may retain equations of small degree and share them across the cut. On the NO family retain the same q on both sides and cancel it. On the YES family retain q and choose the displayed witness. On the guarded family an affine decomposition of the quadratic factor is optional. The dynamic affine solver remains useful when dimension and the count of surviving systems stay small. Materialization bounds apply only when producing exact covers is required.

## Transfer

A proof using these cover minima would need a conversion from every efficient solver to an explicit affine cover at a comparable cost. The native YES and NO families defeat a universal conversion of this kind. A weaker proposal would have to name a representation that permits shared nonlinear equations and identify a cost that is unavoidable for decision or one-witness search. Internal edits, canonical indexing and provenance do not supply that cost. The proof is algebraic and makes no claim of bypassing either relativization or algebrization.

[Checks](quadratic_cut_check.py) exhaustively test the native YES realization for k=1 through 4, the three-lane NO cut, and the affine dimension bounds for k=1 through 3.
