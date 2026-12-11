# Signed DAG factorization with exact guarded contraction

Research iteration dated December 11, 2026, Pacific Time.

**Status.** The signed DAG and factorization approach supplies an exact computational improvement on a precisely specified class. This iteration derives and implements a blockwise squared-support contraction, extracts the minimum residual affine coupling for a fixed partition, and implements symbolic elimination of affine and quadratic phase kernels. It also applies the method to the reversible guarded-machine family from the recent ideal-transport note. P versus NP remains open. No claim of priority is made for quadratic Gauss summation, affine signatures, Fourier projection, or Gram identities.

## 1. What was recovered and what this iteration adds

The earlier WRAPPER manuscript represents an avoidance predicate as an integer signed sum of indicators of affine intersections. It proves direct factorization when observation spaces separate, and conditional factorization across their common dual observations. The December 11 affine-guard note strengthens this to the finest direct-sum partition of the actual guard normal spaces. Those are existing results to reuse, rather than new claims in this report. [1,2]

The recent quadratic-support note evaluates a squared-support query by expanding all pairs from an explicit list of signed affine and quadratic terms. It explicitly cautions that a small factored DAG does not imply a small expanded list. The recent ideal-transport note separately shows that a polynomial inductive ideal can certify rejection even when an exact full-state backward observable basis has exponentially many entries. [3,4]

The present addition is to preserve the product structure **during** the squared-support computation. Only pairs of local terms are expanded. Shared affine constraints are retained through an exact Fourier projection. A symbolic boundary-contraction primitive can eliminate private variables without listing their assignments or the boundary truth table. The combination is proved below and implemented in the accompanying standard-library Python code.

The benefit is concrete: a supplied product of small signed pieces can have exponentially many expanded terms while its exact support query remains inexpensive. The unresolved issue is whether sufficiently cheap, source-authenticated decompositions cover the canonical inputs required by the proposed separation argument.

## 2. Algebra and representation contract

All assignments are Boolean. Affine equations and polynomial **phase exponents** use the field \(\mathbb F_2\). Signed weights, function values, products, squared values, and their totals use the **integers**. These operations must not be conflated. For example, the integer-valued constant \(1+1=2\) has nonempty support, whereas reduction modulo two changes it to zero.

A local atom is

\[
g(v)=c\,\mathbf 1[Av=b](-1)^{Q(v)},
\]

where \(c\in\mathbb Z\) is explicitly encoded, the affine system is explicit, and \(Q\) has total Boolean degree at most two. Repeated source labels denote the same variable. A change of coordinates must be supplied or derived, its preservation checked, and its construction charged.

For any integer-valued function \(f\) and affine guard \(C\), define

\[
E_C(f)=\sum_{v:C(v)} f(v)^2.
\]

Then \(E_C(f)\ge0\), and

\[
E_C(f)=0 \iff \forall v\,[C(v)\Rightarrow f(v)=0].
\]

This is an exact support test. It does not replace a signed amplitude by its first moment, which could vanish through cancellation despite nonempty support. It also does not use an approximate zero threshold.

## 3. Exact symbolic contraction of one kernel

### Proposition 1

Let \(z\in\mathbb F_2^k\) be boundary variables and \(y\in\mathbb F_2^m\) private variables. Suppose \(A(z,y)=d\) is an explicit affine system and \(Q(z,y)\) is jointly quadratic. Then

\[
K(z)=\sum_y\mathbf 1[A(z,y)=d](-1)^{Q(z,y)}
\]

can be constructed in the form

\[
K(z)=2^e\mathbf 1[A'z=d'](-1)^{Q'(z)},
\]

or as zero, in polynomial time in the explicit description. Here \(0\le e\le m\), \(Q'\) is quadratic, and a minus sign may be placed in its constant term.

### Proof

Eliminate the affine equations, pivoting on private variables first. The feasible boundary values form an affine set. On that set the private variables admit a bijective parameterization

\[
y=y_0(z)+Nt,
\]

where \(y_0\) is affine, \(N\) is fixed, and the free fiber dimension \(d_0\) is constant. The substituted phase remains quadratic in \((z,t)\).

Choose a private quadratic term \(uv\). Write the phase as

\[
uv+uL+vM+R,
\]

where \(L,M\) are affine in the other variables and \(R\) is quadratic. Exact summation gives

\[
\sum_{u,v\in\mathbb F_2}(-1)^{uv+uL+vM+R}
=2(-1)^{R+LM}.
\]

Thus the pair disappears, the coefficient is multiplied by two, and the remaining phase is still quadratic. After all private-private pairs have been removed, every private variable \(w\) occurs only as \(wL(z)\). Use

\[
\sum_{w\in\mathbb F_2}(-1)^{wL(z)}=2\mathbf 1[L(z)=0].
\]

This adds an affine boundary equation. Inconsistent boundary equations give zero. If the internal polar form has rank \(2h\), the coefficient magnitude is \(2^{d_0-h}\). Every step performs polynomial-size affine or quadratic operations. No boundary assignment enumeration is needed.

The mathematical primitive is consistent with the affine-support and quadratic-phase descriptions of stabilizer states and the tractability of affine signatures in the Holant framework. [5,6] The code implements the Boolean real-phase case directly; it does not rely on a quantum simulator.

### Necessary qualification

Joint quadraticity is required. The expression

\[
\sum_{a,b}(-1)^{zab}
\]

equals four at \(z=0\) and two at \(z=1\). It is quadratic in the private variables after fixing \(z\), but is jointly cubic. Its magnitude is not constant on its nonzero support, so it cannot be represented by one atom of the proposition. Splitting on \(z\) produces two valid atoms and must be charged.

## 4. Preserve products while forming the Gram calculation

Partition the variables as \((z,y_1,\ldots,y_B)\), where the private blocks are disjoint. Suppose

\[
f(z,y)=\sum_{\alpha=1}^{R}a_\alpha\prod_{b=1}^{B}f_{\alpha b}(z,y_b),
\]

and each local factor is a signed sum of \(s_{\alpha b}\) atoms,

\[
f_{\alpha b}(z,y_b)=\sum_{i=1}^{s_{\alpha b}}
c_{\alpha bi}\mathbf 1[A_{\alpha bi}(z,y_b)=d_{\alpha bi}]
(-1)^{Q_{\alpha bi}(z,y_b)}.
\]

Define the local Gram entries

\[
G_{b,\alpha\beta}(z)=\sum_{y_b}f_{\alpha b}(z,y_b)f_{\beta b}(z,y_b).
\]

### Proposition 2

\[
\boxed{
E(f)=\sum_z\sum_{\alpha,\beta}a_\alpha a_\beta
\prod_{b=1}^{B}G_{b,\alpha\beta}(z).
}
\]

### Proof

Expand the outer square into its \(R^2\) ordered pairs. For a fixed pair and fixed \(z\), the product consists of factors on disjoint private variable sets. Interchanging their finite sums gives the displayed product of local Gram entries. There is no expansion across the products of local signed terms.

Each \(G_b(z)\) is a real Gram matrix. The entrywise product \(G_1(z)\circ\cdots\circ G_B(z)\) is also positive semidefinite, since it is itself the Gram matrix of the tensor products of the corresponding local vectors. Hence its quadratic form in \(a\) is nonnegative. This provides another check on the exact identity.

Cross terms with \(\alpha\ne\beta\) are indispensable. For two equal functions with weights \(1,-1\), the correct energy is zero; the sum of the two individual energies is positive.

Each local product of two atoms remains an affine indicator times a quadratic phase. Proposition 1 therefore compiles \(G_{b,\alpha\beta}\) into at most \(s_{\alpha b}s_{\beta b}\) boundary atoms. The symbolic primitive can be used before enumerating any remaining boundary assignments.

## 5. Retain all affine coupling between blocks

The factorization above does not authorize dropping a guard that links different private blocks. For example, the local constraints \(y_1=0\) and \(y_2=1\) are individually feasible, but become incompatible when \(y_1=y_2\) is imposed.

Let \(U\) be the coefficient rowspace of a consistent affine guard. In the dual of the fixed variable partition define

\[
U_0=U\cap Z^*,\qquad
U_b=U\cap(Z^*\oplus Y_b^*),\qquad
U_{\rm loc}=\sum_b U_b.
\]

Set

\[
\boxed{r_c=\dim U-\dim U_{\rm loc}.}
\]

All these spaces and their affine right-hand sides can be obtained by Gaussian elimination. Inconsistency is checked first.

Choose a basis of \(U_0\), local complements spanning each \(U_b/U_0\), and a final complement of size \(r_c\). The guard becomes equivalent to boundary-only constraints, local constraints on \((z,y_b)\), and

\[
D_zz+\sum_bD_by_b=e_c,
\]

with exactly \(r_c\) rows. Local complement rows from distinct blocks cannot cancel their private components except through rows already in \(U_0\), which proves the independence of this basis construction.

The residual count is minimal among equivalent row-generated descriptions for this **fixed partition**. Every row involving at most one private block belongs to \(U_{\rm loc}\); fewer than \(r_c\) additional rows cannot span \(U\). This does not optimize the choice of partition or provide a globally optimal compiler.

For the residual guard use character orthogonality:

\[
\mathbf 1[D_zz+\sum_bD_by_b=e_c]
=2^{-r_c}\sum_{\lambda\in\mathbb F_2^{r_c}}
(-1)^{\lambda^T(D_zz+\sum_bD_by_b+e_c)}.
\]

Absorb local guard equations into the local factors and write

\[
G^{(\lambda)}_{b,\alpha\beta}(z)=
\sum_{y_b}\mathbf 1[L_b(z,y_b)=e_b]
f_{\alpha b}(z,y_b)f_{\beta b}(z,y_b)
(-1)^{\lambda^TD_by_b}.
\]

### Proposition 3

The exact guarded energy is

\[
\boxed{
E_C(f)=2^{-r_c}
\sum_{z:L_0z=e_0}\sum_{\lambda\in\mathbb F_2^{r_c}}
(-1)^{\lambda^T(D_zz+e_c)}
\sum_{\alpha,\beta}a_\alpha a_\beta
\prod_bG^{(\lambda)}_{b,\alpha\beta}(z).
}
\]

This follows by substituting the character identity into the definition of \(E_C\), expanding the outer square, and summing independent private blocks. The numerator is exactly divisible by \(2^{r_c}\).

When \(\lambda\) is kept as a boundary variable, its additional phase is bilinear in \((\lambda,y_b)\). Proposition 1 still applies jointly to \((z,\lambda,y_b)\). Individual twisted matrices need not be positive semidefinite. Nonnegativity applies to the completed guarded energy, after summing all characters.

## 6. Cost, bit lengths, and cumulative work

Put \(S_b=\sum_\alpha s_{\alpha b}\), and let \(L\) include the explicit variable references, factor wiring, guards, phases, and binary coefficients. A conservative direct implementation uses

\[
T\le
2^{k+r_c}\left(\sum_b S_b^2+B R^2\right)\operatorname{poly}(L).
\]

All local Gaussian elimination, basis discovery, row retrieval, coefficient arithmetic, and output construction are charged. The accompanying implementation uses nested exact local contractions. Its symbolic marginalizer is implemented and tested separately; the driver does not claim to have built a general recursive optimizer.

For a bit-length estimate set

\[
A=\sum_\alpha|a_\alpha|,\qquad
C_{\alpha b}=\sum_i|c_{\alpha bi}|.
\]

All standard intermediate integer totals fit in

\[
O\!\left(n+r_c+\log(1+A)+
\max_\alpha\sum_b\log(1+C_{\alpha b})\right)
\]

bits. Constants in this bound absorb squaring. A succinct coefficient circuit is not a free substitute for its potentially large output integer.

The bound supplies polynomial time when the explicit representation has polynomial length and \(k+r_c=O(\log L)\). A larger interface can also be cheap when symbolic contraction preserves a small number of affine-quadratic boundary atoms. Neither condition is asserted universally.

Repeated use requires charging the complete execution. One sufficient accounting quantity is

\[
\Phi=\mathrm{cost}_{\rm acquisition}+
\mathrm{cost}_{\rm authentication}+
\sum_{v\text{ contracted}}
2^{k_v+r_{c,v}}
\left(\sum_bS_{v,b}^2+B_vR_v^2\right)P_v,
\]

where \(P_v\) is an explicit polynomial allowance for all local bit work. Shared results are charged when constructed and stored; every recomputation is charged again. A small final message alone is insufficient to bound \(\Phi\).

There is also a simple exact phase rule: if \(f=h g\) and a source-checked identity gives \(h^2=1\), then \(E_C(f)=E_C(g)\). A common sign phase can therefore be removed even if it crosses many blocks. Distinct phases on distinct outer summands cannot be removed independently, because their relative signs affect cancellation.

## 7. Executed controls

The audit uses seed 20261211 and exact Python integers. Small reference procedures enumerate assignments independently. Production Gaussian contraction, symbolic marginalization, and blockwise energy evaluation do not enumerate private-variable cubes. Separator assignments and residual affine characters are enumerated explicitly and charged.

| Verification | Executed count | Result |
|---|---:|---|
| Exhaustive quadratic phases against empty or single-equation systems, dimensions 0 through 3 | 2,346 | No discrepancies |
| Random affine quadratic sums, dimensions at most 9 | 2,000 | No discrepancies |
| Reference assignments examined for scalar kernel tests | 223,736 | Exact comparisons |
| Random symbolic boundary-contraction systems | 800 | No discrepancies |
| Boundary values checked for those systems | 11,221 | Exact comparisons |
| Reference assignments examined for boundary contraction | 43,857 | Exact comparisons |
| Random factored signed functions | 400 | Tested with multiple guards |
| Factored energy versus exhaustive energy | 2,000 | No discrepancies |
| Affine guard decompositions checked on every small assignment | 1,625 | No discrepancies |
| Greatest supported assignment under an upper bound | 100 | No discrepancies |
| Native reversible-machine initial states, widths 1 through 8 | 2,040 | Exact support agreement |

The random factored tests included 1,445 nonzero energies and 555 zero energies. The 375 inconsistent global guards were correctly rejected. The scalar kernel also evaluated a 128-variable quadratic phase exactly, and the marginalizer eliminated a 128-variable example. These are structural checks, not timings for arbitrary SAT instances.

The greatest-support routine decomposes a bounded timestamp interval into binary prefix cubes and uses energy positivity during descent. Prefix constraints are affine, so the guarded contraction applies unchanged. It uses at most \(2n+1\) energy tests for an \(n\)-bit address. This connects the factorized implementation to the existing predecessor-query route. [3]

## 8. A large example with cancellation and global coupling

For \(B\ge2\), consider

\[
f(z,y)=\prod_{b=1}^{B}(1+(-1)^{y_b})
-\prod_{b=1}^{B}(1+(-1)^{y_b+z}).
\]

There are two outer summands, one shared bit, and two local atoms per factor. The unreduced distributive expansion contains \(2^{B+1}\) terms. Direct cancellation of equal phase terms still leaves \(2^B\) nonzero distinct terms in that expansion.

For \(z=0\), the two products cancel identically. For \(z=1\), the only nonzero private assignments are \(y=0^B\) and \(y=1^B\), with amplitudes \(2^B\) and \(-2^B\). Hence

\[
E(f)=2^{2B+1}.
\]

Now impose the single affine equation

\[
z+\sum_by_b=0.
\]

It crosses every block but has \(r_c=1\). The guarded answer is

\[
E_C(f)=
\begin{cases}
0,&B\text{ even},\\
2^{2B},&B\text{ odd}.
\end{cases}
\]

| Blocks | Unreduced expanded terms | Guard | Executed local Gauss calls | Exact energy |
|---:|---:|---|---:|---:|
| 39 | 1,099,511,627,776 | None | 1,248 | \(2^{79}\) |
| 39 | 1,099,511,627,776 | One coupled row | 2,496 | \(2^{78}\) |
| 40 | 2,199,023,255,552 | None | 1,280 | \(2^{81}\) |
| 40 | 2,199,023,255,552 | One coupled row | 2,560 | \(0\) |

The implementation did not construct the expanded term lists or enumerate the private assignments. The large expansion counts follow from the displayed product. This demonstrates exact savings over that expansion procedure, not a lower bound for other algorithms. It is a structured validation family, not the full canonical diagonal source.

## 9. Application to the existing guarded-machine source

The recent ideal-transport family has static inputs \(x_1,\ldots,x_k\) and mutable bits \(y,z\). Stage \(i\) chooses \(b,c\in\{0,1\}\) and performs

\[
z\leftarrow z+b x_i y,\qquad
y\leftarrow y+c x_i z,
\]

in that order over \(\mathbb F_2\). It accepts when the final \(y\) is one. [4]

Its initial states from which some branch can accept are exactly

\[
y=1\quad\text{or}\quad(y=0,\ z=1,\ \exists i\ x_i=1).
\]

To see this, an initial \(y=1\) can keep every update trivial. If \(y=0,z=1,x_i=1\), choose the \(Y_i\) update alone. Conversely the guard \(y=0\land(z=0\lor x=0)\) is invariant under every update.

An integer Boolean indicator for existence of an accepting branch is

\[
f(x,y,z)=y+(1-y)z-(1-y)z\prod_i(1-x_i).
\]

This has two outer product branches after combining the first two disjoint separator predicates, two shared bits, and one private block per \(x_i\). The exact number of accepting initial states is

\[
3\cdot2^k-1.
\]

The implementation compared the factored indicator with an independent exact reachability calculation using the authentic \(Z_i\)-then-\(Y_i\) transitions on all 2,040 initial states for \(k=1,\ldots,8\). It also checked zero energy on both affine pieces of the safe guard. At \(k=64\), it returned

\[
3\cdot2^{64}-1=55,340,232,221,128,654,847
\]

using 1,044 local Gauss calls, without enumerating the \(2^{66}\) initial states.

This is a concrete connection to an existing source family from the current proof attempt. The earlier note embeds that fixed machine in a legitimate canonical prefix cylinder. Specializing to one such cylinder does not establish coverage of all accepted inputs of the full canonical source. The present code checks the displayed transitions and support formula, not a full universal-machine parsing and source-binding compiler.

## 10. What the result does not establish

### General signed DAG syntax already contains SAT

For a CNF \(F\), let \(V_C(u)\) indicate that clause \(C\) is falsified. Each \(V_C\) is an affine-subcube indicator. The small factored signed DAG

\[
f_F(u)=\prod_{C\in F}(1-V_C(u))
\]

is the Boolean satisfaction indicator. Therefore

\[
\sum_u f_F(u)^2=\#\mathrm{SAT}(F),
\qquad
\sum_u f_F(u)^2>0\iff F\text{ is satisfiable}.
\]

Exact contraction of arbitrary compact signed DAGs already contains exact model counting. Efficient positivity testing for all of them would put SAT in P. This is a reduction, not an unconditional running-time lower bound. It also shows why P=NP cannot be used as an unstated assumption of polynomial exact model counting.

The source of global dependence can be made explicit. Give each clause its own three private occurrence bits and impose affine equalities between copies of the same variable. Every clause then has a two-atom local factor, but the affine equalities carry the correlations of the original SAT instance. Absorbing those equalities into coordinates can restore shared original variables; it does not automatically make the remaining separator small. Neither the locality of individual factors nor the simplicity of individual affine equations proves inexpensive global contraction.

### Polynomial ideals require an explicit field translation

The ideal-transport note uses formal identities over \(\mathbb F_2\). A real or integer squared residual directly verifies equality of real-valued functions, not equality under XOR. If a polynomial identity is kept over \(\mathbb F_2\), one must check its sparse formal coefficients in the appropriate ring, or translate its parity residual into a signed phase and charge any increase in degree or term count.

For example, replacing an XOR by ordinary integer addition changes its function. A parity-to-phase conversion may also turn products of quadratic functions into phases of degree above two. No such degree preservation is assumed here. The present contraction can verify real-valued local residuals already in its declared class; it is not a general IPS verifier.

### Representation and verification costs remain distinct

Producing a compact representation, checking its relation to the authentic source, contracting it, and recovering a witness are separate charged operations. A guessed small decomposition is not sufficient unless the same index answers every source challenge consistently. A numerical test on supplied examples does not prove that the necessary representations exist on all required inputs.

## 11. Exact relationship to the current conditional proof

The relevant current proof framework is the polarity-aligned co-source diagonal. It defines \(C_d\) by universal rejection of an ordinary nondeterministic machine whose authentic branch clock is bounded on the original input scale. Its diagonal argument limits subcritical sound admissions and their coverage. [7]

For a source-bound certificate with an outer guessed index, deterministic processing exponent \(a_D\), and residual universal-check exponent \(a_U\), the later hybrid accounting gives, under NP=coNP, an admission exponent

\[
u(d)=\max\{a_D(d),\gamma a_U(d)\},
\]

where the fixed unary-clock collapse slowdown \(\gamma\) does not depend on the chosen fixed \(d\). All input, index, retrieval, source-binding, and arithmetic costs belong in these exponents. [7,8]

The conditional contradiction requires both

\[
u(d)<d-1
\]

and an independently proved coverage statement strong enough to contradict the missed positive-density cylinder. A useful sufficient asymptotic target is

\[
a_D(d)+a_U(d)=o(d)
\]

for unbounded fixed clocks, with the necessary uniformity and near-complete canonical-source coverage along the same length sequence. The contraction theorem here addresses part of \(a_D\) and potentially specific local pieces of \(a_U\). It does not prove coverage or a retained sublinear exponent.

A fully explicit subcritical integer-zero calculation with an ordinary deterministic checker would give a one-block nondeterministic admission. The original diagonal already excludes its near-complete coverage without a collapse assumption. Thus an unconditional claim that the present explicit computations cover the entire co-source would be false in that regime. The conditional route must use the succinct local-check structure or some other justified consequence of the collapse assumption.

No new joint SAT time-space execution has been placed inside a Williams or Buss-Williams forbidden region. The present results do not supply the universal Circuit-SAT speedup required by algorithms-to-lower-bounds transfers. No ETH or SETH assumption is used.

### The specific remaining lemma

The needed statement is a source-specific acquisition and verification theorem: sufficiently many accepted inputs of the actual \(C_d\) must admit one shared, sound index whose local signed factors and guards preserve authentic rejection, whose aggregate acquisition and contraction work is subcritical on the original scale, and whose residual universal checks retain the stated exponent bound. It must remain valid after every necessary conditioning, join, and reuse.

The concrete next target is to apply the signed factor and ideal rules to authenticated transition blocks beyond the already solved reversible cylinder and measure the entire charged index, including coupling and shared-source checks. This iteration supplies the exact contraction component and an executable audit for that work. It does not supply the source-coverage lemma.

## 12. Reproduction and provenance

The package contains the complete Python programs, this note, and the observed result JSON. No third-party Python packages are required.

```bash
python3 signed_dag_factorization_audit.py --output signed_dag_factorization_results.json
```

The default run checks 400 random factored functions, the kernel and boundary routines, the large cancellation examples, and the guarded-machine family. Running the kernel module separately reproduces its own scalar and boundary tests:

```bash
python3 affine_quadratic.py
```

The measured execution time in the JSON is descriptive for this environment and is not used to claim an asymptotic resource bound. No full machine-model implementation, formal proof-assistant verification, universal optimizer, or exhaustive canonical-source coverage test was performed.

### References

1. [WRAPPER_Semantic_Proof.pdf](https://chatgpt.com/library?file_id=libfile_e45c8d4a29288191af46a2820fc93f66&account_id=personal), research working manuscript dated November 30, 2026 Pacific. Current saved document read in this iteration, especially signed affine intersections and the dual-observation separator theorem.
2. [Affine-guard factorization and signed intersection ledgers](https://github.com/j15marti/pvsnp/blob/main/research/bitmap_closure_agents/02_semantic_rewrites/2026-12-11_0650Z_affine_guard_factorization.md), December 11, 2026. Retrieved blob `6e2bc12032a3fc7a8d186c759903594fc3ec8840`.
3. [Signed quadratic-support predecessor contraction with sparse overrides](https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/17_history_compression/2026-12-11_1551Z_signed_quadratic_support_predecessor.md), December 11, 2026.
4. [Signed ideal transport versus exact backward observable rank](https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/16_nonrelativizing_transfer/2026-12-11_1547Z_signed_ideal_transport_exact_orbit_rank.md), December 11, 2026. Retrieved blob `3fc6162affeda1e91625c6ceb047e8f9b777b7ba`.
5. Dehaene J, De Moor B. [The Clifford group, stabilizer states, and linear and quadratic operations over GF(2)](https://arxiv.org/abs/quant-ph/0304125). *Physical Review A*. 2003;68:042318. DOI: [10.1103/PhysRevA.68.042318](https://doi.org/10.1103/PhysRevA.68.042318).
6. Bu K, Koh DE. [Classical Simulation of Quantum Circuits by Half Gauss Sums](https://arxiv.org/abs/1812.00224). *Communications in Mathematical Physics*. 2022;390:471-500. Theorem 19 and Section 5 discuss tractable affine signatures. DOI: [10.1007/s00220-022-04320-1](https://doi.org/10.1007/s00220-022-04320-1).
7. [Polarity-aligned cylinder diagonalization](https://github.com/j15marti/pvsnp/blob/main/research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), December 10, 2026. The definitions and proofs of PACD-1A and PACD-1B were read in this iteration.
8. [Iterated syndrome-period quotient](https://github.com/j15marti/pvsnp/blob/main/research/bitmap_closure_agents/05_retained_epsilon/2026-12-11_1204Z_iterated_syndrome_period_quotient.md), December 11, 2026. Retrieved blob `7137435f342716d76a0ddb8cd796cbf01c08b3b4`; relevant hybrid exponent placement and the limits of mandatory period contraction.
