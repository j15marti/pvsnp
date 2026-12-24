# Coordinated selector restrictions on a compiled GCR-7 solver

Unconditional structural results, no separation. See [internal controls](internal_controls.md), [switching budget](switching_budget.md) and the [gate elimination literature](https://doi.org/10.1109/FOCS.2016.19). No priority claim.

## One algorithm, many specializations

Use compact search returning any clique of size at least k, or zero on NO. Work over F2 with affine maps free and binary ANDs paid. Write S(n,k) for its minimum AND count. Compile a clocked deterministic algorithm by unrolling its configurations, including control, memory access and output into Boolean circuits. A polynomial clock gives polynomial-size uniformly constructible circuits by scanning the polynomially many accessible cells at each step. Normalize wires into affine forms in inputs and earlier products. Algorithm time and compiled size are two descriptions, not additive charges.

Let d=n-k, d+2<k, 1<=t<=d. Choose B of size d+2 and T of size t inside B. Use the Q=binom(d+2,2)-binom(d+2-t,2) internal edges meeting T as selectors b. Let x be all other pins. With nonselected edges touching T zero, vertices of T have degree at most d+1 and cannot enter a witness. The graph outside T stays unrestricted. With x zero the answer is always zero. For each selected edge e set x to the nonselected edges of the k-set consisting of its endpoints and the exterior of B. Every k-clique must contain an exterior vertex whose closed neighborhood is exactly this set. The answer on either endpoint is therefore b_e for every b. These tests force outputs even for variable witness sizes.

## Rank loss beyond the number of equations

Let C be any correct circuit with s ANDs. Impose p independent affine equations on b, with right sides affine in x. Write b=Dv+h(x), D constant of column rank Q-p. Let r be the nonlinear rank of the specialized gate span modulo affine functions on the remaining cube. Then

$$
S(n-t,k)\le r-(Q-p).
$$

Indeed prune dependent products in topological order, using affine substitutions of earlier wires. The resulting r-product circuit still passes all tests on the slice. Take the first product with a nonzero free v coefficient in one operand. Force that operand to either prescribed bit, solving for one v pivot. Its offset uses x and earlier products independent of v. Substitute everywhere and replace the product by zero or its other operand. The untouched free rows retain full column rank in the original selector parametrization because the new embedding is injective on each x fibre. If no pivot is possible with a free bit left, all output slopes in those bits are constant. The all-zero x test forces them to vanish, while the test for any nonzero row of the current D forces a nonzero slope. Contradiction. After Q-p deletions restore the graph outside T. This proof never assumes uniqueness on arbitrary YES graphs.

Writing L=s-r gives the bound s-S(n-t,k)>=Q+(L-p). Maximize the surplus L-p over all slices, including p=0. The baseline Q and the surplus are disjoint by construction. There is no license to sum losses from incompatible slices. For a minimum parent circuit, if H is the loss under ordinary isolation of T, then the savings still available after pruning that isolated circuit are at least

$$
\max(0,Q+\max(L-p)-H).
$$

This independently lower-bounds the redesign term, even though the cheaper selector might choose a different valid clique.

## Uniform specialization and branching

Exact functional rank need not be efficiently available. Instead prune using any sound explicit identities, for example affine operands that are constant, equal or complementary, repeated products, and unused gates. With r replaced by the surviving count the proof is unchanged. Given a slice and a string of Q-p branch bits, the remaining substitutions and ordinary simplifications take polynomial time in the description. No minimum circuit oracle is needed. For fixed x and deterministic pivot choices, the branch strings biject onto the slice of b. At each step the tested operand splits each current fibre exactly in half. The strings describe alternative specializations, not paid work of the original algorithm. They can yield identical residual circuits.

A useful comparison is the function on b,y,z returning (g(z), b AND y componentwise). For a minimum implementation of g and Q independent switches its optimum is MC(g)+Q by the same pivot argument applied to the switch outputs, with y=0 and y=e_i. On every rank Q-p affine slice of b (offset affine in y,z), the remaining circuit needs at least MC(g)+Q-p by that argument. Thus L<=p for every slice of the displayed minimum circuit. Even exponentially many branch labels and an arbitrary hard core do not force positive surplus in this general model. This comparison uses independent switches, not native graph inputs.

## Coordinated paths and the quantitative gap

Take n=3l,k=2l with l even and at least 4. Use t=l/2 then drop l universal vertices (one at a time), reducing the threshold each time. Dropping coordinates suffices. The resulting state is (3l/2,l). The first step guarantees Q=3l²/8+3l/4 before any surplus. More generally partition those t isolations into groups and interleave the universal steps. Slack d changes only on isolation and k changes only on universal steps. Restrict the schedule to steps satisfying d+2<k for the selector argument. Ordinary restrictions remain available everywhere. The Q terms telescope when every isolation uses this argument. Sum only consecutive savings on the same path.

For polynomially compilable algorithms there is a stronger quantifier than a single canonical trace. Start with a compiled circuit at scale 2^r and chain any allowed specializations without re-minimizing. Each live count s_i can be reduced by an actual amount a_i including certified simplifications and pivots. The sum of -log(1-a_i/s_i) telescopes to log(s_start/s_final)=O(r) down to scale 4. Counts stay positive by restricting to an isolated candidate k-set. Even nonuniformly chosen successful paths obey this bound. Re-minimizing gives a separate version for minimum circuits.

Thus a polynomial hypothesis bounds every such path. The guaranteed Q terms alone sum geometrically to O(l²) over scales. To beat an arbitrary polynomial size one still needs an unbounded average logarithmic contraction across scales, or a different contradiction. No lower bound of this strength is established for native compact search. Neither oracle barrier is resolved.
