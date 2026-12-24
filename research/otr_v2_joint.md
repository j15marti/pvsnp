# OTR-345-v2: additive cost of a quadratic tag and arbitrary repair

[Finite checks](check_otr_v2_joint.py) · [Earlier mask proof](otr_chain.md). This is an explicit fixed decoder using the v2 selection interface, not a claim for every codebook. No RP separation.

## Selection rules

Take r>=1 stages, M=2^l choices with l>=1, and D>=r. Use S of length n=rM+2D, containing r consecutive binary masks X_i, followed by U,V of D bits each. Use fixed length-derived parameters, e.g. l=floor(log2 r)+1, D=rM and infer r by length (other lengths reject). The three layers have n-2,n-3,n-4 overlapping starts. Assume n-4>=2rl. Each layer uses the first 2rl starts as complementary selector pairs: choose exactly one of starts 2j and 2j+1 (zero based) encoding bit 0 or 1. Ban selection elsewhere. Counts are x=y=z=rl. Zero selection fails all pairs. Every repair has the same weight.

Write the three decoded vectors in l-bit blocks A_i,B_i,C_i. Split U,V into r matching nonempty intervals, lengths differing by at most one. Let h_i be the binary inner product on interval i. Enforce

* C_i is h_i repeated l times.
* B_i=A_i XOR C_i.
* The mask bit at address B_i is one.

For a concrete 56-type convention the width gives the instruction layer, the word supplies its leading bit as payload and suffixes are aliases. Reading S[t] uses the leading bit of a window starting at t, or the corresponding offset in the last window at the boundary. Selected width-3 instructions check the mask at the B address, width-4 check the corresponding XOR bit, width-5 check its interval tag. Pair validity and counts are global. Cache interval products once. This permits positional operands and random access to S and W. The compact check costs O(n log n) bit work in a random access model. No freely supplied relation tables. All three layers are used, but a solver can compute tags and marked positions separately. The number of repairs is the product of the mask weights.

## General composition lemma

Let P be any nonempty-promise search relation on X with worst-case exact deterministic parity decision tree cost Q(P). Require a P answer and the tags on independent U,V. Allow any invertible output recoding with free decoding at the leaves. The mixed parity cost lies between

$Q(P)+D \quad\text{and}\quad Q(P)+D+r.$

Upper bound: query all U bits, then one parity of V per nonzero interval of U. For the lower bound simulate a joint tree on X alone.


Maintain all tag inputs compatible with the simulated transcript as a fiber f(X)+K, with f affine and K linear, initially the entire 2D-dimensional tag space. Whenever a queried parity is nonconstant on K, answer zero for free. Choose a direction of K toggling the parity to adjust f affinely and cut K by the homogeneous equation. Otherwise the answer is an affine query on X alone. Every real X following the simulated branch retains the entire stated fiber.

At a leaf on a promised X, the XOR of all tags, U dot V, must be constant on this fiber. Its polar form is the nondegenerate alternating form u dot v' + u' dot v. Constancy implies K is totally isotropic, so dim K<=D by K contained in its orthogonal complement. Therefore at least D questions were answered for free on every promised path. The remaining queries solve P, proving the lower bound. This works for arbitrary mixing and adaptive query order. With any nontag output and a conditioned search task whose solution depends on the tag, the argument requires a valid projection to a solution of P for every tag.

For nonempty masks the earlier supported-kernel proof gives Q(P)=r(M-1). When at least one mask still has two supported directions it gives three promised inputs without a common marked position, and those inputs lift through the tag fibers. Conversely if the tag dimension is still too large a four-point second difference on one fiber contradicts a fixed answer. A circuit with t ANDs needs at most t parity questions to make every wire affine on the branch. Ask only rl further parities to read B; tag outputs then are affine on the fiber, sufficient for the same polar argument. Thus

$$t\\ge r(M-1)+D-r l.$$

The scan plus dot products and free XOR recoding costs O(rM+D) ANDs. The bound is linear in the encoded length.

## Memory and coins

With t0 preparation ANDs, S0 retained bits and q adaptive raw input probes followed by arbitrary computation from the accessible data, exact deterministic recovery needs t0+S0+q>=Q(P)+D. Simulate the preparation, then read the state bits as parities. Full retention makes this cut bound vacuous; the whole-circuit bound still charges both phases.

For randomized computation on fixed nonempty masks and uniform U,V, any fixed tape with p parity queries and affine final predictions has average success for the XOR of the tags at most (1+2^(p-D))/2. Each leaf indicator expands as an average of signed parity characters, and every normalized Walsh coefficient of the inner-product sign has magnitude 2^(-D) by summing over V first. Multiplying by an affine prediction just shifts frequencies. Sum over at most 2^p leaves, then average tapes. Thus for worst-case 2/3 success, p>=D-1, applicable to t ANDs or t0+S0+q. For half success, predict two nonempty disjoint groups of tags and use the three nontrivial Fourier characters of the pair: with group dimensions d1,d2 the success is at most (1+2^(p-d1)+2^(p-d2)+2^(p-D))/4. This forces p>=min(d1,d2)-1 for r>=2.

Independently, on uniform singleton masks with fixed tags the earlier state-counting bound gives success at most 2^S0 times sum_{j<=min(q,r)} binom(q,j) divided by M^r. The randomized bounds need not add. Crossing the linear ceiling needs a new computational lower bound beyond parity queries, since all n bits can be queried.

Checks cover all 256 small payloads for r=2,M=2,D=2 and 360 small adaptive joint trials. They test decoded selections and affine adversary invariants, not a preexisting instruction interpreter or the asymptotic separation.
