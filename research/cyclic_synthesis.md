# Exact witness synthesis and a multivalued directional guard

25 December 2026, Pacific time. [Finite checks](check_cyclic_synthesis.js). Both results concern specific polynomial-time verifiers. Neither gives a complexity class separation. No priority claim.

## Model and question

Use [U3783 through U3785](cyclic_mask.md). A core H has s vertices in u parts, s at most N^(1/3). A solution is a transversal clique. Besides the core, the submitted mask W has a center, h pairs and t triples, one vertex per part. On raw data Z of length N, evaluate a b=4t bit function E(Z,W). Reduce its integer value modulo 3^t and delete from the center one edge per triple, indexed by the corresponding ternary digit. An otherwise valid mask passes exactly when every digit avoids the selected color in its triple. Extraction is on all raw input and mask bits, including malformed masks. The graph before the deletions is as in U3783.

We use its implicit GCR-7 convention. The [U3758 NAND compilation](otr4_matrix_prefix.md) implements a polynomial-time predicate on the raw pins and submitted bits in OTR-4-v2. A full repair projects to W. We charge binary AND gates of a selector over F2 with arbitrary free affine operations, unbounded fan-out, retention, sharing, cancellation and redesign. A lower bound for projected outputs applies to circuits returning full repairs on this affine encoding. Neither the size of a compiled instance nor the rank of the complete trace is identified with the raw dimension N or the compact mask rank.

## U3786. Exponential preparation and hidden-oracle cost coexist with polynomial explicit synthesis

Write rho=(2/3)^t. Fix rational 0<delta<1/20, h=ceil(delta N), t=floor(lambda N) for sufficiently small fixed rational lambda>0. All asymptotic statements are for sufficiently large N.

**Claim.** There are explicit choices of E satisfying U3783 for which every given core solution extends deterministically in polynomial time at every Z, even for prescribed colors. In a separate experiment with a hidden shift, access to the entire output of E by adaptive queries needs order 1/rho queries for constant worst-case success in returning one accepted mask. Even with the description given, order 1/rho candidates are necessary and sufficient at constant success in the unchanged-candidate model of U3784 on a fixed YES core.

### Construction

For the first b pairs replace the two bits (l_i,r_i) by (R_i,P_i)=(l_i,l_i+r_i). This is invertible. Let U contain every coordinate except R, including P. On legal pairs P is all ones, so we can set R freely without altering U.

Use a binary affine extractor F(U)=(A,B,C) with three b-bit blocks, threshold h-b-2t and error at most 2^(-2t). Pad U to 2N with zeros. The threshold is at least (delta/4)2N for small enough lambda. [Li, A New Approach to Affine Extractors and Dispersers](https://eccc.weizmann.ac.il/report/2010/064/) gives linear output length and exponentially small error at that fixed rate. Choose lambda small enough for both requirements and truncate. Padding preserves dimension.

Decode colors c from the first two bits per triple, assigning the unused pattern a fixed color. Let G_c be the set of b-bit words whose digits avoid c. Its density p_c satisfies

    |p_c - rho| <= 3^t / 2^b,       p* = max_c p_c = (1+o(1))rho.

Indeed each residue count differs from the uniform count by at most one, and exactly 2^t residues work. Let bad(c) be the binary encoding of the residue with digits c. Fix any b-bit shift sigma. Compute Y=A+R+sigma and return the first applicable output below.

1. Y if it belongs to G_c.
2. B if it is outside G_c.
3. C if it is outside G_c.
4. bad(c).

In particular acceptance for a well-formed mask with a core solution is equivalent to Y in G_c.

### Extraction and the explicit algorithm

On any affine flat of dimension at least h, fix R and the two decoding bits per triple. Each nonempty cell has dimension at least h-b-2t. Projection onto U is injective there. Replace (A,B,C) by independent uniform words at statistical cost at most 2^(-2t). Then Y is uniform. A good Y is preserved. On a bad Y the first bad word among B,C, if present, is uniform on the bad set. The exceptional fallback has conditional probability p_c^2. Thus the entire output differs from uniform by at most

    eps = 2^(-2t) + (p*)^2 = o(rho).

This bound survives averaging the cells. It holds for each shift separately. Set sigma=0 for a single uniform explicit family.

Given a core solution and any c, fill all unreserved pairs arbitrarily and set P to ones. Compute A from U. Let y encode the residue obtained by incrementing each c_i modulo three. Choose R=A+sigma+y and complete each pair by its complement. Then Y=y and the verifier accepts. This constructs a polynomial-time right inverse for the U3785 map on a fixed YES core with its solution supplied. Projection in the other direction recovers a core solution. For a varying core the search tasks therefore reduce to each other in polynomial time. No core search algorithm has been obtained.

### What remains exponential

Set d=h+2t, D=N-d+1, a=rho+eps+3^t/2^b. By U3783 the acceptance fraction on any joint flat of dimension at least d is at most a. By U3784, fewer than D ANDs give success at most a over uniform Z on any fixed YES core. In brief, split on one affine operand at each nonlinear gate in topological order. Each branch loses at most one dimension per gate and the final graph retaining Z is an affine flat. For L candidate circuits each below D, any selection of an unchanged answer succeeds on at most L a on average, including mixtures independent of Z. Conversely independent uniform pair choices with fixed core solution and colors give success at least rho-o(rho) per try at every Z by extraction on their h-flat. This proves the claimed preparation rate with randomized lists. In particular even representing the explicit solver's valid outputs by inclusion in such lists on all inputs requires exponentially many entries. This refutes a general cheap decomposition based just on those hypotheses.

Now hide a single uniformly random sigma. Give all other data, including F and a core solution, to an algorithm with no advice correlated with sigma. Fix the target Z independently of sigma. Allow q adaptive classical queries to the full word E at arbitrary inputs of this size, including malformed masks. Conditional on the algorithm's coins, simulate the oracle by always skipping step 1. This transcript is independent of sigma. Each query on that path would trigger step 1 for at most a p* fraction of shifts, since its Y is a translate of sigma. Until the first such trigger every actual reply agrees with the simulation. The simulated final answer can succeed on at most another p* fraction. Therefore

    Pr[success over shift and coins] <= min(1,(q+1)p*).

In particular some shift is at least this hard for the fixed algorithm. Independent random R trials with a legal fixed U and colors give the matching order for every shift. This bound does not apply to an algorithm that can read sigma, including the explicit zero-shift case.

## U3787. A directional lower bound for every exact selector with many legal outputs

This is a **modified verifier**. Use the same N raw bits, the same E and the same h pairs. Add a test on the first membership bits V of the r=h-b unreserved pairs. No further witness bits or input bits are introduced. This test is part of the verifier and is not a property asserted of every U3783 instance.

### A guard with no globally forced nonzero output parity

Let 2 <= L < r, set g=L+ceil(log2 r) and m=N-g with m>=r. Write Z=(x,tag), x of length m. The tag specifies a cyclic interval I of L positions among r and a nonzero L-bit normal v. Use the starting index modulo r and replace a zero normal with the first unit vector. Thus every such tag choice occurs. Put

    S_tag = span{1^r} + {z supported on I with v dot z_I = 0}.

This sum is direct because I is proper. Its dimension is L. Let f on m bits be a k-directional affine disperser, k<=m-1. This means on each flat of dimension at least k, for every nonzero direction a parallel to the flat, f(x)+f(x+a) is nonconstant on that flat. Use the explicit k=O(log m) Boolean family from [Li and Zhong, Theorem 1.4](https://arxiv.org/abs/2404.17013) as used by [Braulov et al., Theorem 1.1](https://arxiv.org/abs/2612.22834). Non-malleability with error below 1/2 for a nonzero translation suffices, since a constant derivative would predict the bit from its translate perfectly.

Require

    V in f(x) x_[1:r] + S_tag.

For every fixed core solution, Z and colors, exactly 2^L values of V are possible. Each extends by U3786. Every individual V bit can take both values on every input, by adding the all-ones vector. Moreover no fixed nonzero linear form on V has its value determined by the input for all inputs. Given such a form, choose an interval containing one position in its support and choose the normal to be a different unit vector in that interval. Flipping that supported position is then allowed. This last property concerns V, not the redundant one-hot coordinates of W.

Conversely for any given nonzero **even-weight** vector e there is a tag such that e annihilates S_tag. Choose any interval and use e restricted to it as the normal if nonzero, otherwise any normal. On that tag every legal output obeys

    e dot V = f(x) (e dot x_[1:r]).

The tag depends on e. This order of choice will let us handle an arbitrary shared circuit.

### Scalar ingredient, credited to Braulov et al.

For clarity we give the argument behind their bound ceil(3n/2)-k for a k-directional affine disperser on n bits. In a circuit with q ANDs one can make the first j ANDs affine on a flat of codimension at most j containing any two specified points. Process in order. For affine operands A,B fix either operand if it agrees at the points. If both change, fix A+B to its common value. In the latter case the product is either A or zero. This proves the restriction claim and rules out q<=n-k by constancy of derivatives of an affine function.

Write q=n-k+p. Collect the prefix contributions to the two operands of each of the last p gates in a map T of length 2p. Specifically each operand is an affine combination of input and prefix gates, plus a linear combination of earlier suffix gates. The output has form c+J(T), where c is an affine combination of input and prefix gates, and J evaluates the suffix using just T. If 2p<n there are distinct points with the same T. Preserve both while making the n-k prefix gates affine. On the resulting flat T is invariant under translation by their difference, so the derivative of the output equals the constant derivative of c. This contradicts the disperser property.

For earlier uses and limitations of this argument see [U3364](three_spine_agents/C2_cas_high_ph_amplification/2026-12-17_135631Z_gate_fibers_guarded_sparse_semantic_decoder.md) and [U3378](three_spine_agents/C2_cas_high_ph_amplification/2026-12-17_144600Z_gate_fibers_anchored_period_quotient.md). Here the disperser occurs on a forced parity slice of a selector. We never assume the sparse acceptance predicate is itself a disperser.

### Tail elimination for a relation

Fix any YES core. Let one q-AND circuit give valid masks on every Z. Write V as an affine vector function of inputs and all AND labels. As in the Boyar and Find elimination argument used by Braulov et al., annihilate the coefficient columns of the last min(q,r-2) labels by a nonzero linear form e. Impose also even weight. At most r-1 homogeneous equations on r coordinates leave a nonzero solution. This uses the circuit before setting the tag.

Now set the tag chosen for e, and restrict x to the nonempty hyperplane e dot x_[1:r]=1. On this entire hyperplane the scalar output e dot V equals f(x), regardless of which mask the circuit selected. Affinely parameterizing the hyperplane costs no ANDs. The restriction is still a k-directional affine disperser in m-1 variables, because an injective affine parameterization preserves dimensions and nonzero directions. The eliminated suffix is unused by this output and can be dropped. The scalar bound is positive, so q>r-2 and

    q >= r-2 + ceil(3(m-1)/2) - k.

The proof works for nonuniform exact circuits and allows completely different implementations at each size. It is not an average-case or RP lower bound.

### Internal dimension and cost audit

Apply the same argument after replacing dependent AND labels by affine combinations of earlier labels and inputs, as in [U3784](cyclic_mask.md). This preserves the exact mask and yields the same lower bound on the dimension of the AND labels modulo affine inputs. On the full Z cube the output span modulo affine inputs has dimension at most h+2t+s-u, by the one-hot identities. Quotienting also by **all** compact answer bits therefore leaves dimension at least

    ceil(3(m-1)/2) - k - 2 - 6t - (s-u).

Here r=h-4t. For L=ceil(log2 N) or L=ceil(sqrt(N)), this is at least (3/2-6 lambda)N-o(N), strictly above N for the chosen small lambda. Even L=floor(r/2) gives exponentially many distinct V and the displayed bound still exceeds N for sufficiently small lambda and delta<1/20. All alternatives for V extend within one static instance. The lower bound is on a single circuit correct across the family, not the cost of hardwiring one answer.

The old joint acceptance upper bound still holds since the test only rejects more masks. We do not transfer the old random-list upper bound to this new task. The guard is evaluated by a polynomial-time function. An explicit solver given a core solution takes V=f(x)x_[1:r] and completes R by U3786. Conversely a valid answer supplies the core solution. Thus this family retains the variable-core NP-completeness by the U3783 reduction, but **all new mask work is polynomial given the core solution**. It is invalid to add independent costs for repeated views of the same f. Nor does the bound establish any exponent exceeding one in N.

### Remaining distinction

An all-instance FP solver can read the predicate, retain the whole input and synthesize a previously unlisted answer. A lower bound must survive this access without charging the same computation repeatedly. These two results do not supply a nonrelativizing or nonalgebrizing separation argument. The hidden-shift experiment is a query problem, and the exact selector argument concerns a fixed Boolean gate model.
