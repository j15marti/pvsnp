# GCR-7 | Simultaneous static mask tests with shared multipliers

Unconditional scoped bounds. Extends [late masks](late_mask_vector.md) and [repeated cuts](repeated_witness_cut.md). No timing promise, separation or novelty claim.

## One static template

Take b blocks of d >= 1 independent Boolean mask bits a_j and data u_j of matching widths. Write

$$Q_j=\prod_{\ell=1}^d(1+a_{j\ell}+u_{j\ell})$$

over the Boolean ring. Each test checks equality. All blocks share k-1 bits z. Request in block j the k pins

$$Q_j z_1,\ldots,Q_j z_{k-1},Q_j x_j.$$

Either the x_j are distinct private inputs or they are a single shared x. Pin all inputs at once in a shifted 1,2 Boolean GCR template. Use constant-width truth-table clauses for each factor, a product chain and the final products. Every completion returns these pins. This is a family of single static instances, with one circuit required to handle all pinnings of each size. A single fixed numerical instance permits hardwiring.

Arbitrary affine maps, constants, retention and sharing are free. Count binary ANDs. The upper bound b(d+k-1) includes the full trace. Mask coordinates can be any invertible affine mixing of the bd independent bits. For example take successive cumulative XORs of whole blocks, so the last test reads all blocks.

## Exact static cost with private final inputs

The minimum is b(d+k-1). Even with all k inputs shared it is between b(d+k-1)-(b-1) and b(d+k-1).

Proof. Fix u=0. Restrict the shared z bits to zero one at a time. Each step kills b output functions independent modulo affine inputs, by their distinct top monomials. In the span of affine inputs and all AND wires, quotient by affine inputs. Restriction induces a surjection to the restricted span modulo restricted affine inputs. Its kernel has dimension at least b. In topological order delete each AND affine in inputs and surviving earlier ANDs, substituting its affine expression everywhere. Thus b gates can be saved per step even with mixed intermediates. This is an existence argument without an efficient dependence test.

After b(k-1) savings, multiply the b surviving outputs using b-1 extra gates. The result has degree bd+b for private inputs or bd+1 for a shared x. A circuit with t ANDs has degree at most t+1. Indeed substitute the latest AND in a product of r affine forms in the available wires. Collect terms containing that wire using Boolean idempotence, so substitution raises maximum product length by at most one. Iterate from r=1. Subtract b-1 and restore the savings to obtain the bounds. Independent chains achieve the upper bound.

## Any subset of masks, unlimited complementary information

Select any h >= 1 blocks. Grant every function of all inputs except these hd mask coordinates for free, including all precomputed state independent of them. Count only ANDs whose output function depends on at least one selected coordinate. In either variant their number is at least

$$h(k-1)+hd+1-h=h(d+k-1)-(h-1).$$

Indeed replace every independent gate by a free function. Repeat the restriction argument on selected outputs modulo the space of all complementary functions plus linear mask forms. Each step still loses h dimensions by the mask monomials times z. The surviving aggregate has full mask monomial with nonconstant coefficient equal to the product of the surviving x inputs. With t gates, regard all free complementary functions as formal Boolean generators. Degree is at most t+1 before evaluating generators. At degree hd the full mask coefficient could only be constant, hence t >= hd. Subtract h-1 combining gates as before. The same lower bound holds for the original implication masks with factors 1+a(1+u), by fixing the selected u to zero.

These inequalities hold simultaneously but counts for overlapping sets cannot be added. They force functional dependence within a static computation. They imply no chronological arrival order. Cache entries already dependent on selected masks require counting their construction. Prime identifiers can name gate occurrences without charging fan-out twice.

## Execution and limits

For a fixed clocked Boolean implementation unrolled through T ticks with at most P binary AND sites per tick, including routing, memory selection, firmware and control, PT bounds the AND count from above. This applies to the full symbolic execution, with halted states padded. The lower bound concerns worst-case clocks under that accounting. It does not charge the same physical gate twice in a single tick.

There is a linear circuit in the explicit mask and output dimensions. Invertible mixing preserves independent coordinates. For identical tests and fully shared multipliers, one chain and one vector suffice for every block. Thus this proof cannot infer amplification from repeated addresses or challenges alone. A solver-specific extraction of many independent obligations from a compact witness without paying their explicit dimensions remains open.

Background on the model: [Boyar and Find](https://arxiv.org/abs/1407.6169).
