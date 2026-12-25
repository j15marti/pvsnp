# From one missed input coefficient to many defective tapes

[Finite controls](check_otr4_joint_tapes.py) | [Prefix frame](otr4_error_floor.md) | [Why affine tape certificates fail](otr4_tapes.md)

For a machine at encoded length N, pad random tapes to a common R. Let beta be the fraction of tapes on which at least one promised single-defect input of this length gets an incorrect repair. Here a malformed output counts as incorrect. Fix an output register bit of a fixed-format candidate, using a default string for abstentions and charging any decoding. A wrong bit implies failure. We study a circuit with Q binary ANDs on the joint raw instance and tape, with free affine maps, constants, full retention and unrestricted fanout. Fixing one tape can reduce its cost.

## Coefficient transfer

Let I(x) be any affine encoding of promised length-N inputs for x in a binary d-cube. Write h(x) for the true bit and C(x,r) for the candidate bit. Form

    B(r) = XOR over x of [C(x,r) + h(x)].

Suppose B is one on at least one tape. If Q+1<d then B is constant one. Otherwise

    beta >= Pr[B=1] >= 2^(-min(R,Q+1-d)).

Indeed the Boolean polynomial of an AND-count Q DAG has degree at most Q+1. Replace the first AND by a fresh variable and use induction, substituting its quadratic expression only once per multilinear monomial. Affine encoding does not raise degree. Summing over x extracts the coefficient of the full d-fold monomial, leaving tape degree at most Q+1-d, with only a constant added for the target. When Q+1<d the circuit contributes zero.

For a nonzero tape polynomial of actual degree j, fix a degree-j monomial. Every assignment of all other tape variables leaves its coefficient one, so each such fiber contains an odd number of ones. Thus the fraction is at least 2^-j. This is the elementary minimum distance bound for Reed-Muller codes. No common affine subspace of failing tapes is assumed.

More strongly, if beta < 2^-N then on EVERY tape and EVERY such cube of dimension d>=Q+1-N (with d>=0), the output XOR must match the true XOR. On a larger affine family this bounds the degree of every fixed-tape error polynomial by less than max(0,Q+1-N), with the zero polynomial assigned degree minus infinity. Apply the cube result to each coordinate subcube anchored at zero. When the degree threshold exceeds the family dimension the claim is vacuous.

## Application and exact boundary

Use the prefix family with n varying address bits. Its last prefix bit is h(x)=product x_i, with XOR one. If a single tape computes that bit with degree below n (in particular if its restricted computation has at most n-2 ANDs), then for Q<=n+N-1 the desired beta>=2^-N follows. If Q<n-1 every tape fails somewhere. A single pointwise error alone need not imply a missed full coefficient.

For sharpness, compute every correct prefix with n-1 ANDs and emit the correct repair except that the final prefix bit in all copies is changed to

    h(x) + h(x) product_{j=1}^k (1+r_j).

Multiply h sequentially by the k factors, using k additional ANDs. Exactly the all-zero tape prefix is defective, only at the all-ones input. The budget Q=n+k-1 gives beta=2^-k. Taking k=N and N+1 demonstrates the threshold for the subfamily. This is a circuit for that family only. It does not claim correctness on unrelated frames. A solver that simply outputs the true prefixes is perfect there with n-1 gates.

## Transfer and limits

For K distinct inputs used in the cube, some input has failure probability at least Pr[B=1]/K. This follows by the union bound on their failure events. Since K<=2^N, beta>=2^-N over the full promised population similarly forces an input with error at least 2^(-2N). Amplified verified search under RP=NP beats this on every length. Thus it would suffice to establish the beta lower bound for every uniform polynomial-time candidate at some length.

The actual tape degree of B, rather than the full circuit size, can be used even when Q is large. But rare errors can be gated by an arbitrarily long polynomial conjunction as in the sharp example. A proof still needs an unavoidable nonzero discrepancy whose tape support is large enough, or a different argument. The joint degree bound alone stops at a linear gate budget since d<=N for injective affine encodings. No unrestricted separation follows.