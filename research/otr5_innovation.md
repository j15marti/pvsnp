# Entropy of successive signed OTR-5 inputs

[Checks](check_otr5_innovation.py) · [Signed family](otr5_common_orbit.md) · [Local encoding](OTR-5.tex)

## What can one answer cover?

Fix a satisfiable compiled CNF B on r variables in the sparse U3822 encoding, with no unused variables. It may include the earlier functional GCR-7 constraints. Let W be its nonempty satisfying set, including the compiled gate variables. A sign shift z changes every literal involving variable i by z_i. The new assignment set is W+z over F2. The fixed role layout lets us extract an assignment from any proposed list without access to the signs: read the choices at the free variable roles. Malformed choices can be mapped to a default. Correctness of the full answer implies membership in W+z. Different shifts have different payloads. We bound search, as decision is constant on this family.

Let z=t+u for u uniform on a linear subspace V of dimension d. Define

    M(V,W) = max_a |W intersect (a+V)|,
    h(V,W) = d - log2 M(V,W).

For any fixed proposed assignment y, success is equivalent to u in (y+t+W) intersect V. The maximum probability for an assignment is exactly 2^(-h), independent of t. For a full selection this gives an upper bound because the other roles must also pass. In particular h=r-log2 |W| for uniform full shifts. For linear W, h=d-dim(V intersect W). The orientation matters even with the same source entropy and the same number of witnesses.

## Correlated stream theorem

For rounds i=1,...,T let shifts z_i=t_i(u_1,...,u_(i-1))+u_i, with independent uniform u_i in fixed subspaces V_i. The offsets are arbitrary functions of the past. Let H=sum_i h(V_i,W). A randomized machine can share all computations and retain all earlier observations. It may process the entire batch out of order. Fix its independent random tape. Suppose that, given a starting description of at most B bits in a fixed B-bit field, its remaining source-dependent observations form a binary decision tree. Count q actual answer bits to probes, including any source-dependent control signals not already determined by the description, previous answers and fixed tape. The description may depend on the entire batch. Independent public setup is free. There is no second uncharged channel to the output. Let Q denote the observed path length.

    Pr[all T selections valid and B+Q <= H-s] <= 2^(-s)    (s>=0).

Proof. For each fixed tuple of proposed assignments the probability of joint validity is at most the product of 2^(-h_i) by conditioning in chronological order on the innovations. This uses no independence of the translated instances. For each fixed description, leaves at depth at most q number at most 2^q by prefix freeness. A leaf fixes the outputs, so its successful mass is bounded by the unconditional fixed-tuple probability. No conditioning on a correct guess is needed. Union over leaves and descriptions and average over tapes. The same proof works with prefix-free joint descriptions and transcripts. With success p>0 and a worst-case budget, B+q >= H+log2 p. This is a lower bound on information delivered, not necessarily on retained space.

A stronger variable-cost form is E[1_success 2^(H-B-Q)] <= 1 by summing Kraft weights. Jensen gives E[B+Q | success] >= H+log2 p. A wire cut with at most q binary wires isolating the dependent inputs from the outputs obeys the same bound, since fixing their values fixes the outputs. All bypasses, including direct input wires, have to cross that cut. It does not bound AND count.

For a sequential service that finishes before the next innovation arrives, condition on the entire preceding history. The old state carries zero information about the next independent innovation. The one-round estimate applies again with no charge for old state and all current source-dependent reads charged. If the service succeeds on every new input with probability at least 1/2 conditional on each past history, expected reads per round are at least max(0,(h_i-1)/2) by the variable-cost inequality. A marginal RP guarantee alone need not be a conditional history guarantee.

## Shared seed and partial success

For shifts z_i=L_i s+t_i from one uniform seed s, let V be the image of the stacked map. Apply the one-round result in the product space with W^T. The bound is dim(V)-log2 max_a |W^T intersect (a+V)|, at most rank of the stacked map. Repeating identical inputs cannot amplify the assignment entropy. In the unique case the exact assignment bound is the stacked rank.

If only j of T lists need to succeed, each fixed subset J of size j has fixed-output success at most 2^(-sum_{i in J} h_i) in the independent-innovation model. Union over subsets and transcripts gives

    Pr[at least j successes and Q<=q] <= min(1, 2^(B+q) sum_{|J|=j} 2^(-sum_{i in J} h_i)).

No simultaneous success on T runs is inferred from per-input success alone.

## Calibration

Take B to be r repeated-literal unit clauses forcing all variables to zero, then shift their signs. Here B denotes the formula, not the description length. The signed instance has unique variable assignment z. Read one distinguishing bit in each third literal's B_0h word (01110 versus 10110). The variable roles now follow z and the intermediate clause values are always one. The layout is fixed, so r reads suffice and r are necessary for exact full uniform recovery. With repeated identical inputs use the cached answer. Thus maximal response entropy and optimal information cost coexist with an easy uniform circuit. An entropy-only proof charging distinct information once cannot force more than the input length. Repeated charged computation would need an independent structural argument.