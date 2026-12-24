# Exact cost of preparing a readable state on paired GCR-7 graphs

Unconditional, scoped to the [paired graph promise](reservoir_cut.md). No novelty or separation claim. [Finite checks](preparation_checks.py).

## Result

Take a complete r-core and b pairs with no edges within a pair and all edges between different pairs. The only variable pins are the two r-bit missing-edge rows per pair to the core. At least one row per pair is zero. Add r isolates for half-clique, k=b+r>=2. A witness chooses the whole core and one clean endpoint per pair. Count binary ANDs with affine maps and arbitrary fan-out free.

A prefix computes s summary bits with p ANDs. A deterministic decoder receives the summary, can compute arbitrarily and can adaptively ask q parity queries of the original pins. It has no other input-dependent channels. Let q0 count only queries on the all-clean run. Then

$$p+s+q_0\ \ge\ br.$$

In fact s may be replaced by the rank of the affine summary slopes after the prefix restriction below, and q0 by the additional independent rank of the queries there. For every s>=b and worst-case parity budget q>=0 the exact minimum preparation cost is

$$p_{\min}=\max(0,br-s-q).$$

For q=0 and s<b success is impossible by the 2^b distinct forced answers. With s=b and no rereads, even unlimited decoding requires b(r-1) preparation ANDs. The minimum total AND count with free raw input access and no cut requirement is also b(r-1).

## Proof and deterministic attack

Run at zero missing edges. Fail immediately if the returned witness is invalid. Stay on a linear subspace through zero. In topological order fix one operand of each prefix product to its actual value at zero. Earlier products are affine on the surviving space, so each step imposes at most one homogeneous equation and makes that product affine. Next fix the s summary bits to their zero-input values. Finally impose the parity answers of the decoder's zero-input run. By induction the entire adaptive query transcript and final answer stay fixed.

Now vary only the b rows belonging to the endpoints marked by that answer. This space has dimension br. Every graph there remains YES because the other endpoints stay clean. Every nonzero vector destroys the marked clique. Thus the imposed equations must have rank br on these columns. Otherwise Gaussian elimination finds a nonzero kernel vector and the opposite endpoints exhibit a valid clique. This attack takes polynomial time in the explicit prefix, query descriptions and observed decoder execution length, without any bound on other decoder paths. For a full circuit apply the same argument to all products followed by the b first-endpoint bits and zero queries.

## Matching constructions

Use one designated row per pair. Let h=min(br,s+q). Partition the br positions into h nonempty chunks contained in individual rows. This can be done because h>=b. Start with one chunk per row. Split off h-b singletons one at a time, always keeping a nonempty residual chunk in each row. Assign max(0,h-s) of the split singletons to raw queries. The remaining chunks fit in s bits. Store one cleanliness bit per stored chunk using size minus one products. The decoder checks all chunks of each designated row and selects it if clean, otherwise its partner. Preparation uses br-h products. For total cost compute b full cleanliness bits directly.

## Arbitrary crossing memory and a full suffix

If the suffix has t ANDs and unrestricted raw input rereads, its direct raw linear forms in the two operands per product and b first-endpoint outputs have rank d<=2t+b. Querying a basis lets an unbounded decoder simulate it. Thus p+s+d>=br in addition to p+t>=b(r-1) and the previous d>=r(b-s). Large s or d can make the preparation inequality vacuous. A further version for a large memory counts only the distinct bits read along the clean run, assuming all access is by individual probes and all other incoming state is charged. Fix those prefix bits instead of the whole summary, including any directly passed control bits. The same transcript induction applies to interleaved parity queries and probes.

These bounds constrain the same work and must not be added. For s>=br raw copying suffices for zero preparation on this slice with unrestricted decoding. Even s=b suffices with polynomial preparation. At b=r the tight total bound is linear in adjacency length. This construction cannot force superpolynomial preparation. For full SAT, existence of an FP state generator and an FP decoder is equivalent to polynomial-time witness search by composition in one direction and storing the answer in the other.

Background on multiplicative complexity: [Boyar and Find](https://arxiv.org/abs/1407.6169).
