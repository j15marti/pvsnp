# GCR-7 | Preserve the complete-graph execution when pivoting spokes

Unconditional YES-search bound. Extends [adaptive spokes](adaptive_spokes.md) and [terminal kernel](terminal_star_kernel.md). [Finite controls](anchor_checks.py). No separation or priority claim.

## Claim

For k>=4 and n>=k+2, a deterministic polynomial-time algorithm given any XOR-AND candidate for clique membership on YES inputs either returns a verified YES failure or constructs an (n-1,k) candidate with at least k-1 fewer ANDs. Every child failure lifts to a parent failure. The output may be any clique of size at least k, with arbitrary behavior on NO. The circuit can use arbitrary fan-out, affine maps and cancellations.

Consequently, writing d=n-k>=1, the minimum YES cost is at least

$$ (d-1)(k-1)+2k-3=(d+1)(k-1)-1. $$

Below that threshold the algorithm constructs a failure by recursion. At n=2k this is k^2-2. For n=3l, k=2l it is 2l^2+l-2. The recurrence does not require k>d+2.

## 1. Preserve one actual run

Evaluate on the complete graph. Stop on failure. From its marked set choose w and k-2 other marked vertices B. Designate the k-2 spokes wB as free selectors. All other pins are x. Keep reconstruction wires for the original graph.

In topological order write each operand as an affine form in pins and previous ANDs. At the first AND with a free selector in an operand, set that operand to **its value on the complete graph**, solving for one free selector. Replace the AND by zero or the other operand and substitute globally. Earlier ANDs are independent of remaining selectors. Each operation removes one AND, preserves the complete graph at all-one surviving inputs, and leaves every unpivoted selector literally free. All graph wires are retained by substitution. Reconstruction need not be affine in x.

## 2. A stall gives a YES failure

If a selector wp remains and no AND sees a free selector, its output difference is constant across backgrounds. Test the following, keeping all other free selectors one.

* At all-one x compare wp=1 versus 0. The first graph is the original complete graph and the solver marked w and p. The second is missing wp. Both have a known k-clique outside w, so unchanged output is invalid on the second.
* Make exactly one k-set outside w complete and zero all other x. At either wp setting the degree of w is at most k-2, and the outside answer is unique. Both outputs must be identical.

Thus one test fails. Otherwise exactly k-2 pivot steps finish. Keep gate labels during the substitutions so any additional savings can be counted separately.

## 3. One further product survives the pivots

Let R be all vertices other than w and B. Use the remaining ordinary wR spokes as a vector z. The w output equals one at complete outside graph and all-one z by preservation. It must be zero at complete outside graph and zero z by degree.

Now remove a single edge inside B from the otherwise complete outside graph. At zero z or any unit z the w output must be zero. Indeed at most k-1 neighbors are possible and if there are k-1 they include both nonadjacent endpoints. The outside graph contains a known k-clique since n-2>=k. These tests work for every possible reconstructed wB pattern.

If the w output were affine in x, the latter tests would force every z coefficient to vanish, contradicting the first two tests. Evaluate all tests and report any invalid answer. Passing forces at least one AND coefficient in the affine output expression.

## 4. Recover a completely general child

Set z=0 and retain a pre-rewrite reconstruction map. Keep formal product wires even if an operand specializes to a constant. Solve the latest AND in the w output equation by imposing output zero and substitute the resulting affine expression in earlier wires throughout the suffix. Drop that gate and the w output. No outside edge was restricted. This is a candidate transformation, so the substituted gate identity need only hold where the old w output was zero.

Given an invalid child answer and an outside clique, reconstruct the parent graph using the saved map. The clique still exists. If the original w answer was one, degree already proves failure. Otherwise the solved product has its original value and all later computations agree, so the invalid answer lifts. Compose by evaluating one saved map per level. No test for semantic circuit equivalence is needed.

## 5. Accounting and limitations

Each step uses disjoint actual gate events, with at most linearly many stages and polynomial-size affine wiring tables per stage. Any further sound pruning can be added using the surviving gate identifiers. The bound follows by [the constructive terminal theorem](terminal_star_kernel.md). For k fixed during recursion, if any stage fails, lift immediately. Unrolled deterministic bounded-clock executions qualify when all nonlinear memory and control operations are included.

For general incidence graphs the argument needs a known YES anchor and a second background with a fixed unique answer. Here the outside graphs remain completely arbitrary at the child stage. The proof consumes k-2 independent coordinates and one output per step. Its guaranteed charge is linear in adjacency length at half clique. It supplies neither a size-dependent fractional saving nor a separation or oracle-barrier escape.

Background on the model: [Boyar and Find](https://arxiv.org/abs/1407.6169).
