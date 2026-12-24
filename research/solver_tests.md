# What a finite YES test suite can certify about a minimum solver

GCR-7 half-clique. Unconditional scope results and a conditional construction, no separation or priority claim. [Checks](check_solver_tests.py).

## Representation

At fixed n,k let X be all n-vertex graphs containing a k-clique, N=binom(n,2). Use k ordered slots of n bits each. A witness puts a single one per slot, with distinct pairwise adjacent chosen vertices. The order is free. This polynomial-size output is equivalent for polynomial-time search to membership vectors of size at least k by selecting and ordering k marked vertices. We make no equality claim about exact AND minima in the two formats. Count binary ANDs with affine operations, fan-out and arbitrary cancellations free. NO behavior is unconstrained.

Let C be any fixed prefix exposing m bits f(x), including the raw pins. Put B(m,d)=sum_{i=0}^{min(m,d)} binom(m,i). A test suite is a subset of X. All bounds count graphs, not the cost of testing every program.

## 1. One suite for all replacements of the entire suffix

For any r>=0 there exists a suite of at most B(m,r+3) graphs such that every suffix with at most r ANDs passing the suite is globally correct on X. Arbitrary rewiring, arbitrary intermediate affine combinations and arbitrary final readout are permitted simultaneously.

Use the following violations over F2 for outputs y. For each slot use one plus its row sum, and each within-row product of distinct bits. Between slots forbid repeated vertices by their product. For two distinct vertices u,v in different slots use the product of the selected bits times 1+x_uv. All violations vanish exactly for valid witnesses.

As formal polynomials of the feature pins each violation has multilinear degree at most r+3. Initially it has degree at most three in features and gate labels. Eliminate products last to first. A multilinear monomial contains the current label at most once and substitution increases degree by at most one. This counts a shared gate once even when both outputs use it. Evaluate all square-free monomials through degree r+3 at f(x), for x in X. Choose graphs giving a row basis. Every violation vanishing on the basis vanishes on X.

At a minimum s-AND solver, freeze any prefix of p<s gates. Set r=s-p-1. No such suffix passes the suite since it would give a smaller solver. In particular one polynomial suite excludes every simultaneous affine replacement of an arbitrary nonempty terminal block with arbitrary affine readout. Indeed the basis for the first s-1 gates also handles every shorter prefix with affine readout. The degree bound is polynomial in m for fixed r. It need not be polynomial for growing r. A suite reducing global correctness to finite correctness need not make synthesis on that suite easy.

## 2. Arbitrary internal deletions, including downstream repair

Fix t internal product positions in the prefix. Replace each by any affine function of raw pins and earlier wires and keep all other prefix gates with the same wiring. Then allow an arbitrary r-product suffix as above. Take m to include the raw pins and all original prefix gate labels. In this bound m includes the original raw and prefix labels.

Run the prefix with the t selected labels clamped to each bit vector z. Keep all 2^t resulting feature lists as formal features together with the raw pins. For each z the event that the replacements actually generate z is the product of t affine agreements on the clamped list. By induction only the genuine z has this event. On each branch multiply the event by each suffix violation. Its degree is at most t+r+3 in that branch's m features. Therefore a basis of the concatenated branch monomial rows suffices, of size at most 2^t B(m,t+r+3). 

For fixed t,r use the simpler concatenated construction and take a union over the at most binom(p,t) position sets. In particular t=2,r=1 tests every way to remove two internal gates, repair them affinely in order, and spend one product on a redesigned output stage. For a minimum solver with p=s every such repair fails somewhere in this one polynomial suite. The remaining internal gates are frozen. This does not cover arbitrary redesign of the intervening gates.

## 3. How large must a minimum-exclusion suite be?

For any M distinct YES tests and a prefix whose affine evaluation columns have rank R on those tests (include the constant), one can realize any prescribed witness table on them using M-R more ANDs. While the current column space is proper there are two columns in it whose product leaves it. Otherwise it is a subalgebra separating the M points via the raw pins, hence contains every singleton indicator by multiplying agreeing literals. Each step adds one dimension. At full rank every desired output column is affine in available wires.

Thus a suite excluding all r-product continuations needs M>=R+r+1. For an unrestricted test suite excluding all solvers below the minimum s this gives M>=R+s with R computed on raw pins and the constant. This lower bound concerns a shared suite, not solver-specific counterexamples.

## 4. Why unrestricted nearby correctness is different

If the feature list includes the outputs of a correct solver, certifying all r-product continuations requires at least 2^{r+1} YES tests whenever r+1<=N-binom(k,2). Keep a fixed k-clique intact, so the remaining edges realize all patterns on r+1 chosen pins. For any pattern omitted by the tests, compute its indicator using r ANDs on literals and flip one bit of one output slot. That slot now has zero or two marks on the omitted pattern. The altered circuit passes all tests and fails on a YES graph. This holds also for testing all circuits of size at most s+r given a size-s correct circuit. It does **not** give this exponential lower bound for testing all circuits of size s-1.

## 5. Using the assumption

If P=NP and a polynomial circuit budget is fixed, the bounded statement that some candidate passes all YES inputs has a polynomially bounded existential circuit description followed by universal graph and witness bits. The [polynomial hierarchy](https://cseweb.ucsd.edu/classes/wi16/cse200-a/Jiawei10.pdf) collapses under the assumption. Binary search and fixing description bits yield a canonical minimum. For polynomial-sized feature rows the suite basis is also constructible under the assumption. Ask whether a graph with a k-clique has a row outside the current span. Its witness and row are polynomially checkable. Repeat until no independent row exists. This use of the hypothesis provides the adversary and the solver with the same power. The finite obligations can coexist with correctness, and no incompatible obligation or oracle barrier escape follows.
