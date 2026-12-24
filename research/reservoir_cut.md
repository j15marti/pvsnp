# Forced witness bits across an arbitrary machine cut

Unconditional scoped result for GCR-7, building on [clique memory cuts](clique_memory_cut.md) and [joint equations](joint_kernel.md). [Executable construction and checks](reservoir_cut.py). No separation or priority claim.

## The machine

Unroll a fixed polynomial-clock deterministic implementation into Boolean gates. Initialization, firmware, OS, kernel, program, register updates, memory selection, and output routing all belong to the same execution. They are not separate copies of the work. An affine operation is free for this lower bound. Charge binary ANDs including those in control and routing. At a fixed time let the suffix see raw input pins freely and an arbitrary summary of earlier work. Discard any crossing wire reproducible affinely from raw inputs and other retained coordinates. Count the remaining summary bits as s. This can also be any proved upper bound on the number needed. Include committed output bits and input-dependent program choices if used in the answer. Affine dependence can be certified from execution equations, but exact semantic minimization is not required.

In a second model even an arbitrarily large external memory is allowed. Open the suffix at each adaptive read and supply its response bits as additional formal inputs. Include all data-dependent effects of the memory on the suffix, including status and timing where relevant. Normalize the schedule by fixed slots with padding, charging the routing of those slots. If c bits enter directly and at most q reply bits are supplied in the padded interface, s=c+q is valid. It is also possible to keep the memory internal, charging its access circuitry instead. Do not omit a channel from both accounts.

## Graph and theorem

Use a complete core of r vertices and b independent pairs (no edge within a pair, all edges between distinct pairs). There are r possible missing edges to the core on each endpoint. With threshold k=b+r, every witness must use the whole core and one vertex per pair. Pad with isolates to any n>=2b+r. In particular r=b=l works on n=3l, k=2l. All promised graphs have at least one clean endpoint per pair. The solver may return any clique of size at least k, arbitrary on NO.

Write each of both operands of the t suffix products and the b first-endpoint output bits as affine forms in raw inputs x, formal message bits and earlier products. Collect the raw missing-edge coefficients as a matrix L with rank d<=2t+b. For x in ker L every fixed formal message gives constant outputs on this entire kernel, by induction on products. This includes messages that could never actually arise.

**Theorem.** In deterministic polynomial time from L one can construct an affine cube of YES graphs in ker L on which at least m=b-floor(d/r) specified membership bits are forced to run through all patterns (use zero as a trivial lower bound if m is negative). Hence every correct machine satisfies

$$2t+b\ \ge\ d\ \ge\ r(b-s).$$

More precisely if the suffix can receive at most K different messages on the constructed cube, then d>=r(b-log_2 K). Under uniform sampling on the cube its probability of success is at most min(1,K/2^m) for the actual cube dimension m.

## Constructing the cube

Each endpoint contributes a block of r columns of L. Scan the pairs. Maintain a reservoir of independent columns, using only one endpoint per reserved pair. If either endpoint of the current pair contributes r independent columns modulo the reservoir, reserve the pair and add that block. There are at most floor(d/r) such pairs.

Otherwise, for each of its two endpoints there exists a nonzero combination of its own columns lying in the span of the reservoir. Cancel it using reservoir columns. Store the resulting kernel vector for that endpoint. Both vectors stay valid when the reservoir grows. Each has private nonzero support on exactly its own endpoint outside the reservoir.

For each unreserved pair choose one of the two vectors and XOR all choices. Cancellations within a reserved pair never touch its other endpoint, which stays clean. In every unreserved pair precisely the selected endpoint has a nonempty missing row. The opposite endpoint is forced. Choosing endpoint zero to damage forces first membership zero and choosing endpoint one forces first membership one. The XOR is affine in the choice bits and injective by the private rows. A valid witness is immediate, taking the clean reserved partners and the forced unreserved partners.

The solver's message must distinguish every point, since its b outputs are constant for fixed message and the required projections are distinct. This proves the bound and the success estimate. It strengthens the previous ball-volume argument, which forced only approximate agreement with orientations.

## Adversary and time-indexed corollaries

If 2t+b<r(b-s), the constructed dimension exceeds s. A uniform random point gives a verifiable YES failure with probability at least one half. Repeating j independent trials has miss probability at most 2^{-j}. Report only failures verified against the original circuit. Sampling and verification are polynomial in an explicit unrolled description. No deterministic polynomial search for a missing message image is claimed for growing s. If s is logarithmic, enumerate the formal messages at x=0 to find an omitted forced pattern deterministically when m>s.

For r=b=l and t<=Pu with P AND sites and u ticks remaining, a correct machine must satisfy

$$s+2Pu/l\ \ge\ l-1.$$

This applies separately to every cut. If H is the total AND budget for any particular interval ending in a required report, use H in place of Pu. Only disjoint intervals with actual report obligations can be summed. For one final report the same suffix operations can pay at many earlier cuts. The cube may depend on the cut.

A useful refinement counts the number of independent nonlinear directions actually retained. If all live state bits are affine combinations of raw pins and a basis of h nonlinear functions, put s=h. In the open-read model include all non-affine reply information in that basis. The inequality therefore ignores pure copies of the raw graph and affinely recoded redundancy. It does not charge every physical memory bit as useful progress.

## Limits and matching strategy on the slice

On this promise retain the answer for s pairs, then compute cleanliness of one endpoint in each remaining pair with r-1 products per pair. Choose it when clean, otherwise its partner. This uses (r-1)(b-s) suffix products. For b=r and s<=b-2 the new lower bound is within a factor of four of this particular upper bound. At s=b the suffix can be affine. Even a much larger physical memory need only transfer b useful bits here. The construction gives no superpolynomial bound against a solver allowed polynomial memory. Its hard cube hides the data from one specified suffix interface, not from the entire prefix computation. Neither oracle barrier is resolved.
