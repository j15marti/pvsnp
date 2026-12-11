# What can be proved impossible for signed DAG factorization?

December 11, 2026, Pacific Time.

**Finding.** Two precise claims can be ruled out by elementary arguments: universal small parameters for a fixed two-block factorization, and near-complete subcritical coverage of the canonical co-diagonal source by fully explicit certificates with an ordinary deterministic checker. Neither theorem rules out the full adaptive signed DAG engine or all polynomial-time SAT algorithms. Proving a particular sufficient closing condition false would invalidate that route; it would not itself separate P from NP.

## 1. The statement to be distinguished

The preceding factorization report establishes exact upper bounds when an appropriate representation is supplied and authenticated. Its missing universal guarantee combines source equivalence, representation size, coefficient arithmetic, interface size, total contraction work, and coverage of the canonical source. [1]

There are several different proposed impossibilities:

| Claim to rule out | Status established here |
|---|---|
| Every small formula has polynomially many separable branches and a logarithmic interface in one fixed cut | False, by Theorem 1 |
| A fully explicit sound certificate checker achieves subcritical time and asymptotically complete coverage of the canonical co-source | False, by Theorem 2 |
| Every compact signed DAG can be efficiently contracted by some adaptive exact method | Not ruled out here; even positivity on the Boolean CNF subfamily is equivalent to P=NP |
| Every UNSAT formula requires a large equivalent signed DAG | False: its satisfying-assignment indicator is the constant-zero function |
| Every polynomial-time SAT algorithm must use our factorization architecture | Not established |

The final two distinctions are essential. An UNSAT instance always has a tiny semantic zero representation. The potentially difficult task is constructing or verifying a source-bound derivation of that equivalence.

## 2. Theorem 1: a sharp fixed-partition tradeoff

Let \(x,y\in\mathbb F_2^m\), and let an integer-valued function \(g\) have exactly the equality support:

\[
g(x,y)\ne0\iff x=y.
\]

Suppose, for the fixed partition \(x\mid y\), it has a representation

\[
g(x,y)=h(x,y)\mathbf1[C(x,y)]
\sum_{\alpha=1}^{R}a_\alpha A_\alpha(x)B_\alpha(y),
\]

where \(h\) is a common sign phase, \(A_\alpha,B_\alpha\) are arbitrary real local functions, and \(C\) is an affine guard. After all purely local guard equations are absorbed into the local functions, let \(r_c\) be the number of independent remaining coupled rows.

Then

\[
\boxed{R2^{r_c}\ge2^m.}
\]

### Proof

Set \(\widetilde g=h^{-1}g\). The matrix \(M\), indexed by \(x\) and \(y\), with entries \(M_{x,y}=\widetilde g(x,y)\), is diagonal and has every diagonal entry nonzero. Therefore

\[
\operatorname{rank}_{\mathbb R}M=2^m.
\]

Write the residual guard as \(D_xx+D_yy=e\), with \(r_c\) rows. Character orthogonality gives

\[
\mathbf1[D_xx+D_yy=e]
=2^{-r_c}\sum_{\lambda\in\mathbb F_2^{r_c}}
(-1)^{\lambda^Te}(-1)^{\lambda^TD_xx}(-1)^{\lambda^TD_yy}.
\]

Each summand is a product of one function of \(x\) and one function of \(y\). Multiplying by the \(R\) outer summands expresses \(M\) as a sum of at most \(R2^{r_c}\) rank-one matrices. Rank subadditivity gives the inequality. Arbitrary signed weights and cancellation do not avoid it.

This proves a lower bound even for support-equivalent amplitudes, not only an exact representation of the zero-one equality indicator. It also permits local functions much more general than the affine-quadratic atoms of the preceding report.

### Enumerated separator version

If at most \(k\) original variables are moved into a shared enumerated separator, fix those bits to zero. Also fix the partners of partially removed equality pairs to zero. At least \(m-k\) complete pairs remain. Applying the preceding argument to that submatrix gives

\[
\boxed{k+r_c+\log_2R\ge m.}
\]

Hence one cannot simultaneously guarantee \(k+r_c=O(\log m)\) and \(R=m^{O(1)}\) for every input in this architecture.

The equality predicate has the short CNF

\[
\bigwedge_{i=1}^m(\neg x_i\lor y_i)\land(x_i\lor\neg y_i).
\]

Thus the failure occurs on a simple family, without assuming ETH, SETH, or any unresolved separation.

### Sharpness

For any \(0\le r\le m\), put \(r\) equalities into the affine guard and represent equality on the other coordinates by \(R=2^{m-r}\) singleton rectangles. This attains \(R2^r=2^m\).

### Scope

The theorem survives invertible coordinate changes performed separately on the two sides. It does not survive arbitrary mixing of the sides: set \(y'=y+x\), and equality becomes the single affine condition \(y'=0\).

The Gaussian symbolic primitive from the earlier report also evaluates the equality indicator directly. Its energy is \(2^m\), represented with only \(m+1\) bits. Thus this theorem does not lower-bound the cost of the scalar energy query or the full adaptive engine.

If a particular implementation explicitly enumerates all prescribed separator/character/outer-pair entries, the inequality forces many such entries. A large value of an upper-bound formula alone must not be mistaken for a lower bound on every implementation. Symbolic contraction can bypass that enumeration.

## 3. Theorem 2: explicit subcritical certificates cannot have near-complete source coverage

Fix \(d\ge3\). On a full input \(x\) of length \(N\), a clocked universal nondeterministic machine \(U_d\) reads a prefix-free machine code \(p\), permitted when \(|p|\le\lfloor\log_2N\rfloor\). It simulates \(M_p\) on the entire \(x\) for at most \(N^{d-1}\) simulated steps and accepts if an accepting branch exists within that clock. Code interpretation and clock overhead fit within \(O(N^d)\) in the specified ordinary multitape model. Define

\[
C_d=\overline{L(U_d)}.
\]

This is the canonical co-source used in the PACD note. [2]

Let \(A\) be any ordinary nondeterministic admission machine sound for \(C_d\):

\[
L(A)\subseteq C_d.
\]

Suppose its total branch time, including guessing, retrieval, source authentication, and checking, is \(N^{u+o(1)}\) with \(u<d-1\).

Then there is a constant \(\delta_A>0\) such that, at every sufficiently large length, \(A\) misses at least a \(\delta_A\) fraction of all inputs, all of which are members of \(C_d\). It also misses at least that fraction among the members of \(C_d\).

### Proof

Let \(p_A\) be the fixed code of \(A\). For sufficiently large \(N\), the code is allowed and all branches of \(A\) fit within the source's simulated-step clock. Consider inputs \(x=p_Ay\).

If \(A\) accepts such an \(x\), then \(U_d\) simulates an accepting branch, so \(C_d(x)=0\). Soundness would simultaneously give \(C_d(x)=1\). Therefore \(A\) has no accepting branch on these inputs.

Since the encoded machine has no accepting branch within the clock, these inputs actually satisfy \(C_d(x)=1\). There are \(2^{N-|p_A|}\) such inputs. Set

\[
\delta_A=2^{-|p_A|}>0.
\]

This fraction is independent of \(N\). The fraction missed among accepted source inputs is at least as large, since there are at most \(2^N\) such inputs. This proves the theorem.

The same argument forbids a fast accepting branch on this cylinder even if \(A\) has slower branches. A later acceptance, after the source clock, is not excluded by soundness alone. The global subcritical time bound is what excludes any acceptance by the budgeted admission machine.

### Consequence for our explicit signed DAG format

A bounded certificate can be guessed and checked by an ordinary nondeterministic machine. If its checker authenticates the original source and validates the factorization and exact zero calculation within \(N^{u+o(1)}\), Theorem 2 applies.

On the missed cylinder, no sound certificate can meet all of those simultaneous budgets. At least one part of the claimed contract must fail: representation length, retrieval, source binding, coefficient arithmetic, contraction cost, or completeness within the budget.

The argument does not identify interface size or DAG size alone as the necessarily large quantity.

It excludes complete coverage and missed density tending to zero, including along an infinite subsequence of sufficiently large lengths. It does not exclude success on a large but incomplete structured subclass. The missed prefix depends on the checker; this is not a claim that recognizing a preselected fixed prefix is hard.

### Uniform sublinear exponents

If a family of fully explicit checkers had \(u(d)=o(d)\) and the required near-complete coverage, choose one sufficiently large fixed \(d\) for which \(u(d)<d-1\), and apply Theorem 2.

Growing code lengths or multiplicative constants depending on \(d\) do not rescue the claim. Once \(d\) is fixed, they are constants as \(N\) tends to infinity. No effective procedure constructing the checker from \(d\) is needed for this argument.

## 4. Why this does not settle P versus NP

The theorem excludes exponents below the selected source clock. It does not exclude every polynomial exponent. Under a hypothetical polynomial SAT algorithm taking time \(L^p\), a source reduction of length approximately \(N^d\) could take

\[
(N^d)^p=N^{pd}.
\]

That does not supply a sublinear-in-\(d\) exponent and does not contradict Theorem 2.

For the stronger quantified certificate form

\[
A_d(x)=\exists w\ \forall j\ V_d(x,w,j)=1,
\]

one cannot simply treat the universal test as an ordinary deterministic verification. Under NP=coNP, a fixed unary-clock collapse slowdown \(\gamma\) yields the conditional threshold

\[
\max(a_D(d),\gamma a_U(d))<d-1,
\]

with all relevant costs charged. The same missed-cylinder conclusion then follows. [2,3]

Let \(G\) denote the strong two-block compactness-and-coverage statement sufficient to cross that threshold. The audited implication is

\[
NP=coNP\Longrightarrow\neg G.
\]

Proving \(G\) independently would therefore separate NP from coNP, and consequently P from NP. Proving \(\neg G\) independently would show that this proposed closing condition fails. It would not decide P versus NP.

To use a representation impossibility as a P-versus-NP proof, one needs an additional implication saying that every polynomial SAT solver, or the assumption P=NP itself, yields the exact representation contract being ruled out. That implication has not been proved.

## 5. The unrestricted positivity question is already equivalent to SAT

For every CNF \(F\), let

\[
f_F(u)=\prod_{C\in F}(1-\mathbf1[C\text{ falsified by }u]).
\]

This is a compact signed DAG using affine indicators and integer coefficients, and its output is Boolean. Hence

\[
\sum_u f_F(u)^2=\#\mathrm{SAT}(F).
\]

A polynomial-time positivity test for these CNF-generated DAGs exists if and only if P=NP. A polynomial-time exact energy evaluator would compute exact model counts, a stronger requirement not furnished by P=NP alone.

A compiler preserving only the existence of a nonzero assignment is also equivalent to P=NP if the target includes zero and a one-atom nonzero output: under P=NP, decide SAT and emit the corresponding constant. A compiler preserving every pointwise value or the entire satisfying set has a stronger contract. Failure of such a compiler alone cannot exclude decision algorithms.

These equivalences are deliberately restricted to the Boolean-output CNF subfamily. Arbitrary arithmetic DAGs can have large intermediate bit lengths, which would require additional accounting.

## 6. Research implication

The useful proved result is a quantified limitation on the representation and certificate contracts. The fixed-cut tradeoff shows how branching and coupling can compensate for each other. The diagonal theorem proves that the full explicit subcritical verification contract cannot have the proposed coverage.

The remaining research question is whether every hypothetical fast SAT solver must produce a comparably constrained, source-verifiable object. Alternatively, the existing two-block route needs an independent positive compactness-and-coverage theorem. The present impossibility proofs establish neither transfer. P versus NP remains open. [4]

## References

1. [Signed DAG factorization with exact guarded contraction](https://chatgpt.com/library?file_id=libfile_c95d7908d4f081918b9ffafb64e0ad14&account_id=personal). Research report, December 11, 2026.
2. [Polarity-aligned cylinder diagonalization](https://github.com/j15marti/pvsnp/blob/main/research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md). Research note, December 10, 2026. Relevant retrieved blob: `9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1`.
3. [Iterated syndrome-period quotient](https://github.com/j15marti/pvsnp/blob/main/research/bitmap_closure_agents/05_retained_epsilon/2026-12-11_1204Z_iterated_syndrome_period_quotient.md). Research note, December 11, 2026; hybrid placement of deterministic and universal-check costs.
4. [P vs NP](https://www.claymath.org/millennium/p-vs-np/). Clay Mathematics Institute. Current official problem-status page checked December 11, 2026.
