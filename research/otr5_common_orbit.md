# One formula, many signed OTR-5 instances, all short controllers

[Encoding](OTR-5.tex) · [Generated circuits](otr5_generated_portfolios.md) · [Finite checks](check_otr5_common_orbit.py)

This is an exact characterization and an unconditional conditional-probability estimate. The hard side of the dichotomy is not proved.

## A fixed sparse family

For a signed 3-CNF F with m clauses discard unused variables and renumber, so the number of variables is at most 3m. Use a fixed canonical order for the search below. Add m fresh variables forced to zero by repeated-literal clauses. Include the GCR-7 mixed-bit test from the linked note with m terms addressed to those fresh variables and a=b=c=ones at the first term and a zero elsewhere. It is always true on the forced assignments. Alternatively use a nonconstant redundant check: for any witness bit u use two terms with the same address and opposite c values, both a=b=1. Their XOR is one. Use the forced version for definiteness. This is a hardness embedding, not a lower bound contributed by the mask. A less degenerate extension follows below.

Compile the test by a fixed linear-size functional gate encoding with repeated literals to reach width three. Remove any unused variables. Write B for this CNF, r for its variable count, x for r plus twice its clause count. Then r and x are Theta(m). Map B by U3822 with alternating padding to length N=Theta(m^2). For every z in {0,1}^r flip each occurrence's sign by the corresponding z bit before encoding. Write X_z for the result. The layouts have identical length. Distinct z give distinct payloads: every variable occurs and the signed clause words distinguish the signs, including the third sign. Assignment w maps to w XOR z, since each literal truth is preserved. Recompute the internal clause roles. Any verified selection on X_z yields a solution of F in polynomial time. The 2^r images change actual clause words, not padding. Some symmetries may be easy to normalize.

## A stronger active mask option

For each original clause let u be its first literal truth and v the OR of its other two literal truths, defined by functional gates. Replace the clause by the requirement that the XOR of u and (1 XOR u)v equals one. This is a two-term GCR-7 mixed bit using products 1 times u and v times the complement of u (wire v into the second operand as a witness-dependent pin). Equivalently use G(p,q)=pq[u XOR v(1 XOR u)] and take the mixed difference at zero. The result is u OR v. This uses the generalized mixed difference interface rather than the public-b-only special case. Use fresh product and XOR variables, force the result, and encode every gate by its truth table. The output has exactly one extension per satisfying assignment, r=Theta(m), and all sign translations above still work. This version needs no added zero variables. It is an explicit recoding of OR and has no claimed independent hardness.

## One universal experiment

Let c,d,k be arbitrary fixed positive integers. At length N enumerate every binary program p of length at most floor(c log2 N), at most 2 N^c programs, on a fixed universal machine with a clock of N^d simulated steps and at most N^d random bits. Give each program X_z. Count success only on a verified selection. This includes any generator followed by its circuit evaluator, and any adaptive sequence of attempts, retained memory, OS and verifier fitting the total clock. For generator-only programs include the evaluator in the controller. All program descriptions are included even when they depend nonuniformly on N or F.

Define s_p(z) as the success probability and

    H(F) = E_z sum_p s_p(z).

**Dichotomy.** RP differs from NP iff for every c,d,k and every positive integer b there are infinitely many clause counts m with a satisfiable F such that

    H(F) < N^(-b-k).

Consequently on a fraction greater than 1-N^(-b) of that single orbit,

    sum_p s_p(z) < N^(-k).

In particular every controller simultaneously has success below N^(-k) there. For deterministic controllers every one fails on every such image. Even running all programs once with arbitrary correlations between their random tapes succeeds with probability below N^(-k), provided each tape has its prescribed uniform marginal. An adaptive controller with its own random bits is covered as a whole under its clock. This does not cover adversarial conditioning on previously hidden tape outcomes.

**Proof.** If the expectation bound fails for some parameters, all sufficiently large satisfiable formulas have H(F) at least N^(-b-k). Sample z uniformly and choose a program uniformly from the list (or sample a fixed-length index with invalid indices treated as failures). The success probability is at least N^(-b-k-c)/2 with the uniform list. Verify, unmask and repeat polynomially often. The running time is polynomial in the original formula size. On NO instances verification never succeeds. Solve finitely many smaller normalized formulas by brute force. This gives 3-SAT in RP. Conversely under RP=NP, prefix search with amplified one-sided extension queries and final verification gives a fixed randomized polynomial-clocked controller with success at least one half on every YES image. For sufficiently large d its program occurs in the list at every sufficiently large N, contradicting the bound. Markov's inequality gives the fraction statement, and the union bound gives joint failure. No independence of the programs is needed.

The equivalent high-density statement alone also suffices for separation when quantified over all clocks. The common formula depends on the clock and desired exponents. No single finite input defeats every program.

## Description length and residuals

For fixed parameters on every qualifying m, take the lexicographically first normalized satisfiable F satisfying the expectation test and then the first good z. They can be found by finite exhaustive enumeration of all tapes, programs, assignments and shifts. Their joint plain description complexity conditional on m is O(1). Unconditionally it is O(log m). Nevertheless no deterministic program of length at most floor(c log2 N) running for N^d steps on X_z prints any valid selection. The short description uses unbounded time. An instance efficiently constructible *with its witness* cannot meet that time-bounded exclusion once the program and clock fit.

For a realized portfolio with one trial per program let R be the fraction of the orbit left uncovered. If each program uses a uniform tape on each image, E[1-R] <= H(F) even with the same tape reused across images. Hence Pr[R <= 1-N^(-k)] < N^(-b). This is simultaneous residual preservation under the stated expectation hypothesis.

## Exact limit

The proof does not bound H(F) from above unconditionally. An efficient solver can read the signs, exploit a convenient coordinate system, or solve the source directly. In particular even an exponential orbit of a forced assignment can be easy. A counting argument about arbitrary circuit descriptions cannot establish this expectation estimate. The log-length controller restriction is essential for the polynomial uniform sampling argument. Free polynomial advice would change the target.