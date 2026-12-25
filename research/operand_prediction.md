# Predicting internal operands from an answer, and limits of gate deletion

25 December 2026, Pacific time. [Finite checks](check_operand_prediction.js).

These are unconditional results in specified models. They address the concentration question after [U3788 and U3789](coupled_masks.md). We distinguish the number of possible values of an internal vector from the number of AND gates that compute it. There is no class separation or claim of historical priority.

## U3790. Successful computations that resist prediction even given the answer

### A correlation bound for a prefix followed by quadratic tests

All functions are Boolean or binary vectors. Inputs X are uniform on n bits. Let F have m output bits. Assume that for every nonzero output parity e, flat of dimension at least k and nonzero direction d parallel to that flat,

    | E_x (-1)^(e dot (F(x)+F(x+d))) | <= eta

on the uniform flat. Let P(X) list X and the labels of at most n-k-1 binary AND gates with free affine wiring in topological order. Write

    rho = sqrt(2^(-n) + (1-2^(-n)) eta).

For every quadratic (degree at most two) Q in these formal coordinates,

    | E_X (-1)^(e dot F(X) + Q(P(X))) | <= rho.

Indeed square the mean by sampling X and X+d independently, so d is uniform. For each nonzero d use the direction-preserving partition of U3789. For completeness, when processing an AND on affine operands A,B on the current cell, split on an operand with zero derivative in direction d if one exists. Otherwise split on A+B. In either case the product becomes affine and d stays parallel. Each split costs at most one dimension. At the end P is affine on each cell of dimension at least k+1. The derivative of Q(P) is now affine. Split once more on that derivative, which is invariant under d. The derivative of Q(P) is constant there, so the assumed bias bound applies. The direction zero contributes 2^(-n). This proves the claim. The final split is why we reserve an extra dimension. Compare [Braulov et al.](https://arxiv.org/abs/2612.22834) on pair preservation.

Consequently, for any simultaneous system S of quadratic equations in P and any target v,

    | Pr[S and F=v] - 2^(-m) Pr[S] | <= (1-2^(-m)) rho.

Expand the indicator of S as the **average** of signs of binary combinations of its equations. Each combination is quadratic even if the system has many equations. Then expand equality F=v in characters and bound each nonzero character by the preceding estimate. This elementary identity is related to the signed quadratic expansion in [U0003, Section 4](https://chatgpt.com/library?file_id=libfile_77941a32189481919d4abfde7ff1232e&account_id=personal). We only use the displayed averaging identity. Efficient enumeration of the expansion is unnecessary.

### Predict the inputs to every remaining multiplication

Fix any shared XOR/AND circuit with compact answer W. The cut may follow any initial p gates with p<=n-k-1. Let D(X) be the ordered vector of the two actual operand bits at each remaining AND. Its length and the number of remaining gates are unrestricted. Keep P for the prefix coordinates. Suppose success implies W belongs to a fixed set A of at most M possible answer words, and each such word w determines F(X)=v(w) on success. The set A can be a superset of attainable successful answers.

Allow an arbitrary table indexed by the full answer w. In entry w choose an affine map L_w(P) and a list Z_w of at most J distinct constant correction vectors. All the choices can depend on the implementation. Define covered to mean W in A and

    D(X) + L_W(P(X)) in Z_W.

Then

    Pr[success and covered] <= 2^(-m) Pr[covered] + J M (1-2^(-m)) rho.       (1)

To prove this, fix w and z in its list. Substitute the predicted operands L_w(P)+z in all remaining products. Each proposed gate label becomes a quadratic in P. Require that every proposed operand equal the circuit's affine wiring expression in P and preceding proposed labels. Also require that the wired answer equal w. These are simultaneous quadratic equations S_{w,z}. They are necessary and sufficient for the circuit to output w with the indicated operand values, by induction in gate order. Thus the systems for different (w,z) are disjoint, even on unsuccessful inputs. Apply the previous estimate to each and sum. We do not assume the verifier itself is quadratic. We use only the necessary condition F=v(w).

This proof permits each listed prediction to be a different affine function, if the covered events are disjoint. Without disjointness the leading term is the sum of event probabilities times 2^(-m), bounded by J times 2^(-m). A further extension allows a predictor to compute b auxiliary ANDs after seeing w, provided p+b<=n-k-1. For fixed w append those gates to P before the proof. They may be different in every entry. This is a prediction bound, not a requirement that solvers employ such predictors.

Every estimate holds for mixtures selected independently of X, even if the cut and predictions depend on the random tape. Average before selecting an input. In particular if every successful run is covered, there is one fixed X with success over tapes at most 2^(-m)+JM rho.

### An explicit multibit coupled-mask application

Modify [U3788](coupled_masks.md) by replacing its last scalar equation with m equations. The following details specify the change. Use its N raw bits (X,Y) with n=N-O(log N) bits in X, its r=N seed equations with right sides G_i(Y), and the same core H with s<=N^(1/3) vertices. Use t=O(log N) triples and h polylogarithmic free pairs as there. The other r+m pairs have first bits V. In row i the left side is

    V_i + U_{l_i(tau)} + (C_H)_{1+((i-1) mod s)}.

Here U contains the h free first bits, C_H is the selected core mask, and l_i is 2 if tau=i and 1 otherwise. The tag ranges from 0 through r+m. The last m right sides are the m bits of F(X). Keep the original ordinary affine extractor E(X,W) for the cyclic color test at the adjusted input length, with threshold h-1. Its threshold is separate from k of F. The padding argument in U3788 applies because the new raw mask is still O(N). For fixed data, core solution and colors, the proposed masks as U varies form an h-flat. Therefore the passing fraction differs from (2/3)^t by o((2/3)^t) with the U3788 parameters. Every core solution extends. No promise of unique witnesses is used. The decision reduction and [U3758 OTR-4-v2 compilation](otr4_matrix_prefix.md) still apply. W is the compact mask, excluding all verifier trace wires.

Fix a YES H, tag and Y. On all successful executions W determines F(X) by the last equations. Even though W has order N bits, the number of possible answers at these fixed parameters is at most

    M = 2^(s+h+m) 3^t.

Indeed core, U, colors and the m-bit value determine every other coordinate, including all r seed responses. Counting the whole trace as if it had that same range would be unjustified.

Use [Li and Zhong, Theorem 1 and Definition 2](https://arxiv.org/pdf/2304.11495), the explicit multibit directional affine extractor at any fixed positive entropy rate. Its error is exponentially small and it has linear output length. For a nonzero translation the joint comparison with a uniform independent first word implies the displayed derivative bound with eta at most twice the statistical error. Truncation preserves this. Choose k=ceil(delta n) for fixed 0<delta<1, then c>0 so rho<=2^(-cn) eventually. Choose m=floor(mu n) for fixed mu>0 smaller than both the available output rate and c/4. With J<=2^(cn/4), (1) gives

    Pr[success and covered] <= 2^(-mu n+1) + 2^(-cn/2+o(n)).

In particular, for any solver with inverse-polynomial average success, the conditional fraction of its successful runs captured by **any** such answer-indexed lists is exponentially small. The same estimate holds under joint averaging over independent Y and coins, allowing separate predictions for each Y and tape. It gives no claim about every individual answer word. For a deterministic solver of inverse-polynomial success, an affine representation modulo prefix and answer bits of dimension d for all remaining operand functions on the successful domain would give a list of at most 2^d corrections. Thus d>cn/4 up to integer rounding. This conclusion is independent of circuit redesign. More quantitatively, at J=1 the best chance of guessing the correction D+L_W(P) from W and the tape alone, conditional on success of probability p>0, is at most (2^(-m)+M rho)/p. The guess can be a different most likely value for each answer and tape. This is an averaged guessing bound, not a worst-case conditional bound.

A second regime uses Theorem 2 of the same paper. Take its sublinear k, restrict the core to s<=n^a for a sufficiently small fixed a>0, and choose a so that the available output length and negative base-two logarithm of rho both exceed n^(2a) eventually. Take m=floor(n^a), J<=2^(n^a). Then the same argument gives 2^(-Omega(n^a)) coverage of successful executions in absolute probability, allowing a prefix of n-o(n) gates. The smaller core bound can still be attained by polynomial padding. Neither regime needs a new unproved assumption about balanced circuit signals.

### Why this does not close the separation

The bound includes arbitrary shared implementations, but the charged object is coverage by affine predictions with corrections. Exponentially many different corrections can fit into linearly many bits. A solver need not explicitly enumerate, separately construct, or retain a list of them. A single computation can serve many different cuts. The theorem does not sum dimensions across cuts. The new verifier still permits the deterministic extension control of U3788 by reserving pairs away from U_1,U_2 and computing F directly once the core is supplied. In particular a polynomial-size extension circuit can itself satisfy the prediction lower bound. Granting arbitrary computation of X to the predictor for free would also let it simulate the circuit.

## U3791. Concentration alone cannot guarantee a removable AND

Use the suffix input map T of [U3789](coupled_masks.md). For the final j products record the two affine contributions from raw inputs and prefix labels per product, leaving out contributions from earlier suffix products. The concentration statistic is Pr[T(X)=T(X')] on independent uniform inputs. Both examples have 2j independent coordinates modulo affine inputs.

### Exact scalar minimum, with collision probability approaching one

Take j+1 disjoint blocks of d>=3 bits. Compute each full product P_i by a chain, retaining its penultimate product Q_i of d-1 bits. In the suffix set

    g_1=P_1 P_2,     g_l=(g_(l-1)+Q_(l+1)) P_(l+1)   for 2<=l<=j.

There are n=(j+1)d inputs and (j+1)(d-1)+j=n-1 AND gates. Because Q_i P_i=P_i, the top degree monomial of g_j is the product of all inputs, with coefficient one by induction. Any q-AND circuit has degree at most q+1. To see this, write its affine output in the input and gate variables, then expand gate variables from last to first, reducing squares after each substitution. Each replacement of one variable by a product of two affine forms raises maximum degree by at most one. Thus **no exact redesign saves a gate**.

Here T lists P_1,P_2 and the pairs Q_i,P_i for i>=3. These are distinct nonlinear monomials, so its coordinates are independent modulo affine inputs. Yet

    Pr[T=0] >= 1 - 2*2^(-d) - (j-1)*2^(-(d-1)).

For d=3+ceil(2 log2(j+1)) the collision probability tends to one. This example concerns exactness. It has an easy approximate answer. We do not claim every optimum has this cut or this concentration.

### A sharp randomized vector example

On input (a,x_1,...,x_(2j)), require the full output

    T_i = a x_i for 1<=i<=2j,     Z_l = T_(2l-1) T_(2l) for 1<=l<=j.

At the indicated cut the T values have an atom of probability at least 1/2, hence collision probability at least 1/4. All 3j output functions are distinct nonlinear monomials, so dimension modulo affine inputs forces 3j gates and the displayed circuit attains it. In the free-mixture model the best worst-input joint success with 3j-1 gates is **exactly 5/6**.

For the upper bound choose a=0 with probability 1/3 and a=1 otherwise, and uniform x independently. In any deterministic short circuit, a nonzero output parity annihilates all its AND columns and therefore reads an affine function. The corresponding target parity is zero on a=0 and a nonzero sum of selected x_i and disjoint pair products on a=1. If the affine readout has nonzero x slope, its error on a=0 is 1/2. If the slope is zero, on a=1 it disagrees with a constant on at least 1/4 of x. Indeed a nonzero linear parity is balanced. When a product occurs, fix all other coordinates and the restriction to that pair has an odd number of ones in its four entries. Either way the total error is at least 1/6. Average over tapes to obtain one input with at least that error.

For attainment use two types of tape.

* With probability 1/3 omit T_1, reporting x_1+c(1+a) for a fair bit c. Compute Z_1 as x_1 T_2, which is exact. All other coordinates are exact. Error is 1/2 at a=0 and zero at a=1.
* With probability 2/3 compute all T and omit Z_1. Report v T_1 + u T_2 + uv a for independent fair constants u,v. At a=0 this is exact, and at a=1 its error bit is (x_1+u)(x_2+v), which is one with probability 1/4 at each fixed input. All other coordinates are exact.

Each tape uses 3j-1 ANDs and every input has error 1/6. The mixing weights are allowed because the distribution over circuits is free. Fixed finite fair-coin tapes can approximate these weights. This example charges visible outputs, so it does not assert the same lower bound outside the answer span. The two examples refute unrestricted concentration-to-deletion rules. They do not rule out a deletion theorem that makes essential use of the target extractor or of a special core relation.

## Provenance and remaining question

The direction-preserving partition, answer encoding and previous skew example come from U3788–U3789. U3790 uses the vector version of directional extraction and a quadratic consistency test for the whole suffix. U3791 tests the proposed converse to the balanced case. The [recursive history result](otr4_history.md) counts predictions against fixed exponential-length tables. Here the verifier is polynomially described and the exponential quantity counts distinct correction possibilities. Neither quantity is a superpolynomial lower bound on general circuit size. No argument here establishes nonrelativization or nonalgebrization.
