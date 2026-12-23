# Actual reads after discarding the busiest positions

**Status.** Restricted deterministic time–space result, following the [ranked syntactic reads note](ranked_rereads.md). This changes the hard restriction and model. It does not convert the old maxima into a single path or resolve P versus NP. The underlying function and rectangle machinery are from Beame, Saks, Sun and Vee (BSSV), [Time-Space Trade-Off Lower Bounds for Randomized Computation of Decision Problems](https://homes.cs.washington.edu/~beame/papers/randomts.pdf), JACM 50 (2003), Corollaries 5.4(i), 6.5 and the construction preceding Theorem 6.6. The refinement here is to truncate on one output, give away positions and union-bound the resulting small fast sets. No priority claim.

## Statement

Fix 0 < β < 1. For at least half of the binary strings y of length 2n−1, the following holds for all sufficiently large n. Indices start at zero. Define

$$
Q_y(x)=\bigoplus_{0\le j<i<n} y_{i+j} x_i x_j.
$$

Let a library of at most $2^{n^\beta}$ deterministic acyclic bit-query branching programs be fixed. Each has at most $2^{n^\beta}$ nodes, knows y, and computes Q correctly on every x (or computes its complement, with labels reversed). Let a_i(P,x) count actual queries of bit i on the unique execution. For uniform x, except with probability at most $2^{-n^\beta}$,

$$
\min_{P}\ \min_{|D|\le\lfloor n^\beta\rfloor}
\sum_{i\notin D}a_i(P,x)
\ \ge\ c_\beta n\sqrt{\log n/\log\log n}.
$$

Both minima may depend on x, including on its complete execution traces. Thus one can discard the busiest positions and even use a free oracle to choose the fastest of the fixed universally correct programs. The same proof allows partial programs which abstain but never give a wrong answer, counting only runs returning an answer. It does not allow a family of unsound guesses with a free correctness oracle. The exceptional inputs depend on the library. All logarithms below are binary.

Since Q has a nonzero quadratic coefficient for these y, fixing all other bits leaves a two-bit polynomial with odd truth-table weight. Both answers have probability at least 1/4. The exceptional probability conditioned on either answer is therefore at most $4\cdot 2^{-n^\beta}$. Subtracting n first probes still leaves the stated asymptotic order in repeated probes alone.

## Proof

Take y satisfying BSSV Corollary 6.5. Its Hankel matrix H has entries y_(i+j). For every square submatrix of order m above $(1024+64\log n)^2$ and below n, its rank over the binary field is at least

$$
d(m)=m/[2(1024+64\log(n/m))^2]-2.
$$

Fix P, D, the values of x on D, and an answer b. Hardwire these values, bypassing the fixed queries. Put u=n−|D|. On the remaining u bits count only probes outside D. Accept precisely runs returning b within (k−2)u probes, rejecting on timeout. A counter expansion costs a factor O(ku+1), so the log-size S is at most $n^\beta+O(\log n)$ for the parameters below. This truncation is exact for the fast event. Every accepted point has true answer b. No claim about correctness on timeouts is needed.

Set η=(1−β)/6 and choose

$$
k=\lfloor c\sqrt{\log n/\log\log n}\rfloor,\quad
q=2^{-40} k^{-16},\qquad r=\lceil q^{-5k^2}\rceil.
$$

For sufficiently small fixed c depending on β, k≥8 eventually, q≤2^(-40) k^(-8), and r≤n^η≤u, since log r ≤ 1 + 5k²(40+16 log k). Let ρ be the uniform fraction accepted on the u-bit cube. If positive, BSSV Corollary 5.4(i) gives an embedded rectangle in the accepted set. It fixes all but two disjoint groups I,J of equal size m, with free choices U and V on them. It has

$$
m\ge q^{2k^2}u/2\ge n^{1-\eta}/4,\qquad
\min(|U|,|V|)/2^m\ge \rho\,2^{-\sqrt q\,m-Sr}.
$$

For the first estimate use $q^{2k^2}\ge 1/r$ and u≥n/2. Restricting Q adds only local and affine terms to the cross term $a^T H_{I,J} b'$. In particular disjointness removes the diagonal issue. Taking the XOR of the four evaluations at two choices from U and two from V cancels every term except the cross difference. Thus the spans of U−U and V−V are orthogonal under this cross matrix. If its rank is d, their dimensions sum to at most 2m−d by rank-nullity. Each set lies in an affine translate of its difference span. Consequently $|U||V|\le 2^{2m-d}$ and

$$
\log(1/\rho)\ge d(m)/2-\sqrt q\,m-Sr.
$$

Here log(n/m) ≤ 2 + 2k² log(1/q), so d(m) is at least a constant times m/(k⁴ log² k) eventually. The ratio of √q m to this bound tends to zero. Also Sr = O(n^(β+η)), while d(m) ≥ n^(1−2η) eventually. Since β+η < 1−2η, the right side exceeds $n^{1-3\eta}$ for all sufficiently large n. This estimate is uniform in the values fixed on D. Average over them.

Finally union over both answers, all programs and all allowed sets D. The logarithm of the count is O(n^β log n) = o(n^(1−3η)). This proves the claimed probability bound, using (k−2)u ≥ a positive constant times n sqrt(log n/log log n). Neither path maxima nor hypothetical inconsistent paths enter the conclusion.

## Coloring and input accounting

Use the [one-edge switch](one_edge_switch.md) without distance padding. Make a fixed Boolean circuit for Q with x and y as external bits. For each bit use two separate Boolean indicators so the initial coloring can be shared. Each optional edge forces its own indicator true by joining it to F. Assert exactly one indicator per pair inside the disabled verifier. Choose both true before activation, and include exactly one optional edge per pair in the data mask. On activation each bit is forced. Encode circuit consistency and output 1 by Tseitin clauses padded by repeated literals, then apply the gated NAE clauses. All optional endpoints use fresh leaves. As in the linked proof, one trigger activates the check and degree stays at most four. This construction is uniform in n. No efficient selection of a rigid y is needed because y is also an input. The lower bound even grants y-dependent preprocessing for a good y.

On the legal masks every varying graph adjacency test is either x_i or its negation once y is fixed. Fixed adjacency and color tests can be contracted. A data probe is counted by the underlying x_i regardless of which of its two edge bits was tested. Thus the theorem transfers to ordinary three-colorability on adjacency bits and to feasibility after the last insertion with initial coloring given. The ambient problems are NP-complete. The legal masks here are a polynomial-time control. The bound is superlinear in n, the independent x length, **not** in the dense graph input length. General compressed graph encodings and arbitrary word probes are not covered.

## Complementary circuit and online control

Pad x with zeros to a power of two. Recursively compute Q on its lower and upper halves with the proper offsets. The cross pairs are obtained by multiplying the halves as binary polynomials and taking the dot product of the product coefficients with the appropriately shifted y. Binary polynomial multiplication by three half-size products (low, high, and product of the two sums) costs O(n^a) Boolean gates for a=log₂ 3. Thus Q costs T(n) ≤ 2T(n/2)+O(n^a)=O(n^a). The graph has O(n^a) vertices. Even a schoolbook loop scanning i,j runs in polynomial time with O(log n) index and accumulator bits.

For fixed y and coordinate flips, store the current scalar, the snapshot gradient $g_i=\bigoplus_{j\ne i}y_{i+j}x_j$ and a list of pending flip indices, with repetitions. Compute Hx by convolution of reversed x with y at offsets n−1+i, removing the diagonal for g. At a flip i, XOR the scalar with g_i and with y_(i+j) for every pending j different from i, then append i. Rebuild after b flips. With logarithmic-word indices, O(n^a) initialization and O(n) working words using depth-first multiplication, the amortized operation count is O(b+n^a/b), hence O(n^(a/2)) with b=ceil(n^(a/2)). This uses a stored copy and derived state, outside the small-space regime. The theorem concerns from-scratch input queries. This update rule maintains the decision bit only.

[Checks](trimmed_hankel_check.py) cover the circuit, rectangle product bound and updates. They do not verify the BSSV theorem, the asymptotic tail or arbitrary compiled graphs. The argument supplies no separation from polynomial time, nor a demonstrated nonrelativizing or nonalgebrizing step.
