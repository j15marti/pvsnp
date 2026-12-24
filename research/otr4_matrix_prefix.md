# OTR-4-v2: keeping every child input after circuit specialization

Scoped unconditional result. Uses the five-bit overlapping-field OTR-4-v2.tex definition, not the signed model [U3755](four_routes.md) or the two-bank model [U3756](otr4_merge.md). Compare the [anchored specialization argument](specialization.md) and [U3751](otr_random_cost.md). Here the same raw data determine the child input. No independent bank of child pins is exposed.

## Interface and theorem

Let R(z,w) be any fixed polynomial-size circuit verifier at a given length, with k>=1 data bits. Search on YES inputs only. Form a family of frames from a binary k by r matrix X and r-bit y. The hidden child data are z=Xy over F2. One may postcompose with any fixed invertible linear mixing. Let B_R(p) be the least AND budget of a probability distribution over XOR-AND circuits that returns valid witnesses on every YES input with probability at least p. Affine maps, retention, constants, fan-out and random selection of the entire circuit are free. Write B_R(0)=0. The same definitions apply to frame search E. We allow full circuit redesign. The cost is for solving the labeled family, with all raw bits available.

For any q-gate solver and 1<=t<=q, 2t-1<r, put

    epsilon = (2^(2t-1)-1)/(2^r-1).

From worst-input success p one obtains a child solver with q-t gates and worst-input success at least max(0,p-epsilon). In particular when B_R(p-epsilon)>0 and p>epsilon,

    B_E(p) >= t + B_R(p-epsilon).

If q<t, padding to t would give a zero-gate child solver contrary to that condition. For deterministic exact solvers the bound is t plus deterministic exact child cost with no loss. On a fixed deterministic circuit the same t gates are removed on a single affine embedding of ALL z. For randomized solvers the hard physical input will be common across random tapes, not a separate counterexample for each.

## Literal encoding

Three m-bit registers satisfy B=A, C=B, C_i=F_i(A) XOR B_route with address zero fixed zero. The active opcode is the first or last four bits of a five-bit field according to a witness selector. Use the source layout: unary m then zero, five bits and thirteen width ceil(log2(m+1)) addresses per site. A direct operand j has triple (0,j,j). A zero route is (0,0,0). Initialize e=1 by 00000 on zeros. Use 00000 for a one pin and 00010 for a zero pin, selector zero and zero operands (opcode 0001 computes UV). Each field is affine in its raw pin. Make sites for all X and y, no z pins. Field 01111 on (e,e,a) selected by b gives 1 XOR ab by the majority-plus-selected-triple rule. Use this NAND followed by a negation to expose each product. Accumulate parities by NAND gates, and compile R similarly. Each free witness bit i uses 01111 on zeros and route (i,0,1), giving its own value. To demand output o true add u=NAND(o,o), then v=NAND(v,u). These are precisely the source's free-bit and acceptance gadgets. Unmentioned routes are zero. Every valid frame answer projects to w, and every valid w extends uniquely. Size O(kr+size(R)+|w|) sites before optional mixing (add mixing cost). Full witness output includes the product sites. Thus this is not a theorem for compact answers omitting all intermediate values, although the simulation below needs only the w projection.

## Delete a prefix and preserve the child

Fix a circuit from the mixture, eliminating random constants first. Order the ANDs topologically (pad shorter branches of a mixture). Expand operands as affine in X,y and preceding AND labels. Collect both raw X coefficient matrices per gate through gate t-1, and one at gate t. Their span H has dimension a<=2t-1. Fix y uniformly nonzero. The row space of X -> Xy consists of matrices u y^T. Each nonzero element of H belongs to it for at most one nonzero y: any nonzero row must be y. Thus nontrivial intersection has probability at most epsilon.

On a good y the k child forms and a basis of H are jointly independent. Fix all basis values arbitrarily. There remains an affine section X(z) covering every z, found by Gaussian elimination. Both operands up to gate t-1 are constant by induction, then one at gate t is constant. Remove all t products. Keeping both operand lists early is essential: freezing only one raw contribution can leave earlier gate labels affine and variable.

## Randomized transfer without a tape-dependent adversary

Sample the original circuit and y independently. On a good pair sample the a basis values and all remaining free variables uniformly. Solve the linear system symbolically with z as the only variable. For each fixed z this produces exactly uniform X conditioned on Xy=z by the bijection of coordinates. All randomness can be chosen before seeing z, including the constants in the affine map. On a bad pair output a dummy answer. Compare with the original solver on y uniform nonzero and X uniform subject to Xy=z, independently of the random tape. The joint distributions match on good pairs; discarded probability is at most epsilon. Thus success on every YES z drops by at most epsilon. If a child z defeats the transferred solver below p-epsilon, averaging gives one fixed physical frame above it where the original mixture succeeds below p. No efficient method of finding such a z is asserted.

The deterministic section gives a concrete counterexample transformer: a failed child witness lifts by substitution. It works on all child inputs using one choice of section. The randomized statement uses free circuit selection. This is a stronger adversarial model than charging random wiring, but the child cost is in that stronger model too.

## Limits

For t=floor(r/4) and r>=4 the loss is below 2^(-r/2). This is a near-preservation of success and an additive gate charge. A raw coefficient span supported in one row on a fixed a-dimensional subspace attains the bad-y fraction (2^a-1)/(2^r-1) for this test. The fraction is not a lower bound on failure of every reduction. With r dimensions in that row the test fails for every y. A solver can compute all child data in kr products and then solve the child, filling in the verifier trace at polynomial additional cost. This construction alone cannot establish superpolynomial overhead, nonrelativization or nonalgebrization.
