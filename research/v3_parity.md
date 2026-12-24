# Framed OTR-345-v3: a one-bit spine for RP versus NP

[Tests](check_v3_parity.py) · [one-error cube compiler](otr_v3_cube.md). Scoped lower bound and exact equivalence. No separation or novelty claim.

## Family

Use a single-output AND/OR/NOT circuit C with u>=1 primary bits. For a shift z in {0,1}^u, add u wires for y_i=x_i XOR z_i, each a copy or NOT, then compute C(y). Compile via the cube. For a copy use addressed table 0011 with inactive input the local mode, for NOT use 1100 with inactive input its complement, and for both use the primary bit when active. Both selectors are the mode. This is the natural copy extension of the compiler. The frame I(C,z) has length N independent of z. Every encoded bit is affine in z for fixed C: fields in each switching record depend only on its single shift bit. The standard initial witness is constant over shifts. No external shift advice is needed. Take u as public layout metadata or read it from the input identity row prefix. For clarity use public u and give the predictor only u, the frame, the canonical start and a mask.

All pair counts, the single initial violation and local cube bound persist. Full solutions correspond bijectively to accepting y with primary bits x=y XOR z. For unique C denote its solution by w. Let P be a clocked bit predictor. With uniform mask a and independent coins U define

$$b_P(C,z)=\mathbb E_{a,U}(-1)^{P(I(C,z),a;U)+a\cdot(w\oplus z)}.$$

Suppress public arguments. Absolute bias permits a predictor with the wrong sign.

## Exact target

RP differs from NP iff for every fixed polynomial clock exponent k and integer c>=1, at arbitrarily large lengths N there is one unique C with

$$\mathbb E_z\max_{|P|\le\lfloor\log_2 N\rfloor}|b_P(C,z)| < N^{-c}.$$

Programs are uniformly simulated on each frame under clock N^k, with invalid outputs mapped to a fixed bit. This even allows different best programs for each shift and arbitrary preprocessing inside the clock.

If RP=NP, amplified prefix search and verification give a fixed polynomial solver with success at least 7/8 on all unique frames. Its parity predictor has bias at least 3/4, contradicting the displayed condition for some clock.

Conversely, failure of the condition gives fixed k,c and the reverse bound for all sufficiently large unique C. Put e=N^(-c). Since the maximum lies in [0,1], at least e/2 of shifts have some predictor with absolute bias at least e/2. Sample a shift and try all fewer than 2N programs in both polarities. Recover a list of candidates by the following Hadamard argument.

Choose l with L=2^l-1 the smallest such value at least 16u/e^2. Draw l independent uniform masks. Enumerate every guess of their l true parity labels. For the correct guess all nonempty subset XORs give correctly labeled, pairwise independent uniform masks. For each unit vector e_i query the predictor on each subset mask XOR e_i with fresh coins and subtract the known subset label over GF(2). For the right program and polarity each vote has signed mean at least e/2 toward x_i. Pairwise independence and Chebyshev bound the wrong-majority probability by 4/(Le^2). A union bound gives the whole primary input with probability at least 3/4. Guess enumeration avoids needing any true labels. Verify by evaluating gates and constructing the full active witness, or by testing C(x XOR z). The L+1 guesses and all other costs are polynomial. Repeat independently. Finite exceptional sizes can be handled exhaustively.

Apply Valiant–Vazirani to SAT, then use an ordinary circuit for the isolated constraints, retaining the original variables as inputs. Unique cases arise with inverse-polynomial probability on YES. Verification prevents acceptance of NO even on unsuccessful isolation. This yields SAT in RP. The mask is an external query, not another v3 instruction.

## Unconditional budget bound

For every fixed unique C, let a predictor be a distribution over XOR-AND circuits independent of z,a with at most q binary ANDs per seed, arbitrary affine operations, cancellation and sharing. Even the circuit choice can depend on C. Then

$$\mathbb E_z |b_P(C,z)|\le \min(1,2^{q-u}).$$

For a fixed seed, substitute the affine frame. Branch on one operand of each AND in topological order. On each branch the gate is zero or the other operand, hence affine. The inputs (z,a) are partitioned into at most 2^q affine leaves, with affine predictions. On a leaf the sign of the prediction times the leaf indicator has normalized Fourier l1 norm one: the indicator of a nonempty affine space of codimension t has 2^t coefficients of magnitude 2^(-t), and multiplication by a character permutes them. By triangle inequality the full sign f has Fourier l1 norm at most 2^q. For a fixed z, the mask coefficient at w XOR z equals the sum over shift frequencies s of f-hat(s,w XOR z) times the character at z. Taking absolute values and summing over z uses each Fourier coefficient once since z maps bijectively to w XOR z. Divide by 2^u and average over seeds by convexity. This proves the bound.

A list of L predictors thus has expected best absolute bias at most L times the bound. For L<2N, q<=u-(c+1)log2 N-1 suffices for the exact target's inequality on this restricted list. It does not cover unrestricted polynomial clocks. For 0<=q<=u a C-specific circuit that knows w can compute parity on q shifted coordinates and ignore the rest. Its bias is one exactly when the remaining shifted bits vanish and zero otherwise. This attains the bound. In particular C testing equality to a public target is easy. The theorem charges the parity response and cannot alone charge finding w. A polynomial solver is allowed u or many more gates. A proof must separate shift handling from finding the unknown base witness across a uniform family. No barrier crossing is claimed.

## References

[Hadamard list decoding](https://www.dsteurer.org/complexity12/notes/listdecoding-hadamard) and [Valiant–Vazirani isolation](https://cs-people.bu.edu/mbun/courses/535_F26/lectures/lec18.pdf).
