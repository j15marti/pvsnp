# U3957. Persistent cost of overlapping subset tests and an exact terminal bypass

Follow [U3956](shared_quadratic_tests.md), the [GCR-7 mixed test](otr5_generated_portfolios.md) and [U3821–3822](OTR-5.tex). All gates below are binary ANDs with affine operations free over the binary field. Costs refer to source parameters, not serialized length.

## One family, three questions

Take n even, k=n/2, and data x. For a subset S put
\[
m_S(x)=\prod_{i\in S}x_i.
\]
First a fixed subset specifies a symbolic test on all x. Second a public mask a specifies S as part of the input. Third an existential witness may choose any weight-k mask. The last two each produce just one bit.

For realization, use functional clauses computing z_i=1+a_i(1+x_i) and their prefix products, with final witness bit y. Pin x, and either pin a or require weight k by a functional counter. Require the GCR-7 mixed difference of pq times y to be one (one active witness slot with both coefficients one and offset zero, other slots zero). Thus y is forced by the overlapping product constraints. This uses a special case of the mixed test, not hardness of the two controls. Compile with U3822 using repeated unit pins. For pinned data every physical bit is affine in at most one pin. Unpinned masks are witness roles. The encoding has polynomial length. Gates in the verifier are not charged as compulsory gates in the solver.

## Arbitrary nonlinear preprocessing

Give a continuation arbitrary functions h_1,...,h_q of x, including any previous products. Let L=n+q. For t more gates, the number of distinct subset tests realizable is at most
\[
B(L,t)=\sum_{j=0}^{\min(L,t+1)}\binom Lj.
\]
This holds even for a different redesigned continuation per subset.

Indeed temporarily treat the L wires as independent Boolean inputs. Every t-gate output has multilinear degree at most t+1. To see this, start from the affine output in inputs and gate symbols. Substitute the latest gate first, replacing its symbol by a product of two affine forms in earlier symbols. Reduce squares after each substitution. Each monomial gains at most one degree per substitution, regardless of fan-out. Now restrict the formal inputs to the graph of the h functions. The dimension of the resulting function space cannot increase. All distinct squarefree monomials on x are linearly independent, as evaluation on subset indicators gives a triangular inclusion matrix. This proves the bound, even if the supplied functions have unbounded degree.

For the middle layer there are M=binom(n,k) at least 2^n/(n+1) tests. Since B is at most (L+1)^(t+1) by padding index lists, if
\[
(t+1)\log_2(L+1)\le n/2
\]
then at most a fraction (n+1) times 2^(-n/2) are cheap. Choosing t+1 as the floor of n divided by twice log base two of L+1 yields an Omega(n/log n) additional cost for almost every mask against any polynomial library. This quantifies over each library separately.

This order is sharp for a suitable polynomial library. Partition x into blocks of floor(log base two n) bits, tabulate all subset products per block by deleting one factor recursively, and multiply one stored product per block. The library costs O(n^2/log n) gates and each fixed test costs O(n/log n) further gates.

## Repetition

Start with an empty circuit. Require each successive answer as a function of all x before revealing the next mask. Retain all products. For r rounds put H=n+rn and b=floor(n/(2 log base two of (H+1))). For sufficiently large n an adaptive sequence forces at least rb gates. While fewer than rb gates have been used, L is at most H, so if b is positive a mask outside the span for b-1 gates exists. Previously answered masks are free and cannot be chosen. If the total reaches rb early the claim already holds. For polynomial r this gives Omega(rn/log n). Even for r=floor(2^sqrt(n)) it gives Omega(r sqrt(n)). This is nonconstructive. It requires r symbolic answers and does not charge a single SAT decision for them.

## Complete redesign and the terminal bit

With all public masks allowed the function
\[
F(a,x)=\prod_i(1+a_i(1+x_i))
\]
has exact cost 2n-1. The degree-2n monomial occurs once, giving the lower bound by the substitution proof. Computing each factor and their product attains it. This lower bound uses unrestricted masks, not the middle-layer promise.

With the weight-k mask existentially chosen the answer is exactly
\[
\bigvee_{|S|=k} m_S(x)=[|x|\ge k].
\]
A binary population count followed by comparison costs O(n) gates. In a balanced tree padded to a power of two, level j uses O(j) gates per addition and O(n/2^j) additions. The sum is linear. Moreover for x of weight k exactly one mask works, so every individual term is indispensable to that particular disjunction. Every term has a private accepting input, yet the whole decision admits a linear computation. An actual mask can also be found by selecting the first k set positions using a running count.

Hence polynomial preprocessing cannot eliminate the recurring cost of arbitrary symbolic tests. Even private accepting inputs for every test do not transfer that cost to the existential decision. No separation follows.
