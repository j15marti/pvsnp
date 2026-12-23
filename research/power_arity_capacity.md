# Bounded-arity power constraints: a sharp variable budget for reusable SAT encodings

**Status: proved with scope (unconditional). P versus NP remains open.** This is a representation and compiler result, not a lower bound on SAT decision time. The sharp bounds below concern exact existential projection under arbitrary pins. No historical priority or oracle-barrier escape is claimed.

This continues [signed-square feedback](signed_square_feedback.md), [schedule entropy](signed_square_schedule_entropy.md), and [attainable vector overlap](attainable_vector_overlap.md). Instead of charging the cost of a repair path, build the native arithmetic language and an adversarial circuit family together. The external hourly review dated 2026-12-23 04:31 UTC recommends examining the algorithm-to-lower-bound route rather than collecting further local-search bounds. In particular, an ordinary Cook reduction is not sufficient to transfer an algorithm with running time measured in the number of free circuit inputs.

## 1. Two NP-complete subtypes, including all signed integer choices

Fix arity r >= 3. A target has N explicitly declared variables ranging over the integers [-N,N]. Indices are ordinary explicit binary records. Define one of two decoders:

- **SQUARE:** impose the N unary equations x_i^2=1 and let s_i=x_i.
- **POWER:** impose no such restriction and let s_i=(-1)^{x_i}, with exact integer values even at negative integer exponents. Equivalently take an anchor a=-1 and use a^{x_i}. The anchor is fixed and is not a free input.

For a signed literal on i write v=epsilon*s_i, epsilon in {-1,1}. Truth means v=1. A row of j literals, 1<=j<=r, is required to satisfy

$$
 (1+v_1+\cdots+v_j)^2\le (j-1)^2. \tag{1}
$$

This is exactly NAND of the signed literals: if h of them are false, the sum inside the square is j+1-2h. For h=0 its absolute value is j+1; for 1<=h<=j it is at most j-1. Negate all row literals to represent any clause of width j. Repetitions may be allowed; they are not needed for the construction. The two languages are polynomially equivalent to width-r CNF and NP-complete for r>=3 by the one-row-per-clause reduction from 3-SAT. There is no expansion of the number of free bits in that reduction. The SQUARE version is parsimonious. In POWER each parity class has N or N+1 representatives, so *every* integer value is legal and one Boolean satisfying assignment represents the product of its class sizes in numerical assignments. Verification needs O(N log(N+2)) certificate bits and O(N+rm) indexed word operations for m rows, plus input validation. Exponentiation here is evaluated by parity, not by huge integers; the bit-time bound is polynomial even on a Turing machine. For POWER all numerical assignments modulo two suffice for decision. Both can be solved in 2^N poly(L) deterministic time for explicit bit length L. No lower bound on unrestricted time follows. In particular the domain-size increase alone does not create additional decision-relevant degrees of freedom; unrestricted nested or variable-base exponentiation is not covered by this verification claim.

## 2. Exact pin-preserving compilation

Let C be a circuit on n named Boolean inputs. An exact projection encoding F_C uses N>=n target variables with distinguished input IDs 1 through n, and must satisfy

$$
 C(b)=1\quad\Longleftrightarrow\quad
  \exists x:\ F_C(x)\ \land\ [s_i=2b_i-1\text{ for }i=1,\ldots,n] . \tag{2}
$$

The remaining variables are existential. Thus the compiled formula answers every complete pin query, and consequently every partial pin query by existential completion. A new encoding may be computed separately per circuit, but not per pin query. The formula's ordinary input labels, auxiliary names and semantics are all charged. Row order, repetition, comments, unused provenance, or a hash of a formula do not change its truth relation.

For either subtype, at most

$$
 R_r(N)=\sum_{j=1}^r(2N)^j=O_r(N^r)
$$

different optional row records exist (ordered records give a valid overestimate). Unary normalization in SQUARE is mandatory and fixed. Thus there are at most 2^{R_r(N)} distinct projections with N variables, not counting irrelevant ordering or repetitions. Fewer variables can be padded to N, since the induced Boolean relation is unchanged even when the numerical domain grows. More generally for a fixed finite vocabulary of T predicate schemas of arity <=r over any common, predetermined domain D_N, the same argument gives at most 2^{O_r(T N^r)} at a fixed N, or (N+1) times that bound for <=N variables even without padding. Nothing depends on |D_N|. If input-specific domains, row parameters, or decoders are allowed, their descriptions and their semantic choices must be counted too. Distinct labels may be canonically renamed; arbitrary names carrying data do not act as extra predicates.

With at most m distinct optional rows the count is at most

$$
 \sum_{j=0}^{\min(m,R_r(N))}\binom{R_r(N)}j. \tag{3}
$$

The estimate assumes explicit target records. A symbolic generator of rows is a different representation; it does not grant free enumeration. If it has a short description it cannot encode more distinct projected functions than the number of descriptions.

## 3. A sharp polynomial-circuit obstruction, with matching compiler

**Theorem (fixed arity, fixed d).** Let d>=1, k=rd, n>=k. For each subset E of the k-subsets of [n], put

$$
 C_E(b)=\bigwedge_{S\in E}\ \bigvee_{i\in S}b_i,\qquad M=\binom nk.
$$

Each circuit uses O(k M) binary gates, or a depth-two AND-of-ORs with at most O(k M) wire occurrences. Over the family, the smallest sufficient worst-case total variable budget for exact projection into either power subtype is Theta_{r,d}(n^d). For d>=2 this is also the order of the auxiliary budget. At that variable scale the worst-case number of distinct optional rows is Theta_{r,d}(M). Moreover almost all uniformly chosen masks E require Omega_{r,d}(n^d) variables: for a sufficiently small constant c>0, the fraction admitting at most c n^d variables is at most 2^{-M/2} for large n.

**Backward proof.** For each k-set S, evaluate C_E on the input with zeros precisely at S. It is false iff S belongs to E, since no other k-set is a subset of S. Therefore the family has exactly 2^M distinct Boolean functions. Equation (2) requires distinct projections for all those masks. Hence R_r(N)>=M for a universal budget N, yielding N=Omega(n^{k/r}). For R_r(N)<=M/2, at most the fraction 2^{-M/2} of masks can be represented. With N=O(n^d), R_r(N)=O(M). If m=o(M), (3) has logarithm o(M): for m<=R/2 use the entropy estimate R h_2(m/R), or m log_2(eR/m)+O(log R). If R=o(M) the full power-set bound suffices. So such a row cap cannot encode all masks, and in fact admits at most 2^{-M+o(M)} of them. By choosing a sufficiently small fixed row-budget constant the worst-case lower bound is Omega(M). This proof does not construct a specific hard mask in polynomial time.

**Forward proof.** For every subset U of size 1 through d, define an indicator t_U for all inputs in U being zero. A singleton uses the literal NOT b_i, requiring no additional variable. For larger U use the binary AND of the prefix U minus its largest ID and the negated last input. A gate y=a AND b is enforced by three clauses

$$
 (\neg y\lor a),\quad(\neg y\lor b),\quad(y\lor\neg a\lor\neg b).
$$

They have a unique extension in Boolean signs for each input. Translate each to (1). Canonically partition each S into r consecutive d-sets U_1,...,U_r in sorted ID order. The clause indexed by S holds iff NAND(t_{U_1},...,t_{U_r}) holds, exactly one optional row. The whole compiler uses

$$
 N=n+\sum_{j=2}^d\binom nj,\qquad
 m\le 3\sum_{j=2}^d\binom nj+|E|.
$$

This proves the asserted matching upper bounds and allows witness reconstruction without inspecting the other possible numerical values. In POWER each extension is unique in parity, not in integer values.

**Uniform dynamic implementation.** Use the key (subset-size, sorted tuple of original IDs) for each AND indicator; a row for S has the original k-tuple as its provenance. One insertion or deletion of S adds or removes exactly one optional NAND row after building the common gate bank. The original universe is explicit, indices have O(log n) bits for fixed r,d, and the bank costs O(n^d) indexed records. Alternatively build only present prefixes, retain reference counts and delete unused gates, preserving (2) by the unique-extension property. A stable ID may be kept alongside a dense remapping for actual solver variables. Hashing is optional; use exact keys for collision resolution, and charge the live rows, keys, index movement and reconstruction. No promised sublinear acquisition of an arbitrary input mask. The dynamic construction attains the worst-case variable scale, even with a fixed common bank independent of E.

**Clock example.** r=3, k=303, d=101 gives N=Omega(n^101) for a universal reusable compiler even from monotone depth-two circuits with polynomially many occurrences. A near-linear-variable compiler cannot exist under the stated projection semantics. This is not a time lower bound relative to the source bit length; the direct mask has M=Theta(n^303) bits.

## 4. Sharp exponential scale for arbitrary Boolean functions

For every fixed r>=3, worst-case representation of all n-input Boolean functions using (1) and exact projection requires Theta_r(2^{n/r}) total variables and, at that scale, Theta_r(2^n) distinct optional rows in the worst case. Lower bounds are the same counting argument with M=2^n because there are 2^{2^n} functions. For the upper bound partition n>=r inputs into r blocks of sizes differing by at most one. Make indicators for every pattern of every nonempty prefix of each block. Singleton indicators are signed inputs; larger ones are binary AND gates as above. Number of variables is O(r 2^{ceil(n/r)}+n). For every falsifying input tuple, forbid the conjunction of its r block pattern indicators in a single NAND row. Each complete input activates exactly one full-block indicator per block. The construction preserves all pins, with unique Boolean auxiliary values. This is an explicit truth-table compiler, not a polynomial-time compiler from a succinct circuit when its truth table is exponential.

## 5. Adversarial point of no return versus an optimal decision circuit

Treat E as an explicit canonical M-bit mask. Any deterministic exact compiler satisfying (2) on all E must inspect every bit on every input: an uninspected bit can be flipped while retaining the entire transcript, changing the answer at the associated k-zero pin. Under a uniform random mask, any randomized compiler after at most q bit probes has probability at most 2^{-(M-q)} of returning a correct exact-projection representation. Condition on its independent seed and transcript: all unqueried bits remain independent uniform bits, and a fixed output can encode at most one full mask. This includes adaptive probes. A finite adversary against a proposed representation can compare its projected answers on just the M special pins; discovery of those projected answers may itself require SAT computation, and must not be treated as free.

Construct a decision circuit in parallel on the very same source. All monotone C_E are satisfiable (all ones). To test both polarities, let b be a selector asking whether some input makes C_E equal to 1-b. For b=0 the answer is always YES. For b=1 the answer is YES iff E is nonempty (all zeros then works). Hence

$$
 D(E,b)=\neg b\lor\bigvee_{S} E_S.
$$

A fan-in-two circuit with free input negations uses exactly M binary gates: a chain/tree OR over M+1 essential inputs. The matching lower bound follows since the backward cone of a connected circuit with g binary gates and possibly unary gates can have at most g+1 distinct external inputs (edge counting, even with fan-out). In the dynamic version an initialized active-count aggregate answers in constant word operations, with O(log M) bit update overhead beyond access to the modified mask position. A witness is all ones or all zeros according to the polarity. The exact compiler lower bound holds for the positive branch even though its decision circuit is constant. It is therefore impossible to turn the compiler capacity bound into a decision-time lower bound solely by requiring a correct satisfiability answer.

## 6. Wider rows, parameter bits, and the backward collapse test

If a grammar with T(N) row schemas of arity r is allowed, exact projection for the same E family requires O_r(T(N)N^r)>=M (up to the negligible log(N+1) if padding is unavailable). If T<=2^b times a fixed constant, with N=O(n) and k>r, a universal encoder needs b>=(k-r)log_2 n-O(1). This is a necessary capacity budget, not sufficient for a fast compiler. Increasing domain size without changing the row schema does not help the bound; increasing arity, parameters, or semantic metadata can. In all those escapes one needs a correct verification algorithm for the larger grammar.

The precise logical difference under P=NP is useful. For unary-supplied budgets N,m and either fixed grammar, existence of a pin-preserving compiler output for a supplied circuit C belongs to Sigma_3^P. Guess F of the allowed encoded size. For all b and auxiliary assignments z, require that there exists an auxiliary assignment y such that

$$
 (\neg C(b)\Rightarrow\neg F(b,z))\ \land\
 (C(b)\Rightarrow F(b,y)).
$$

Here F(b,z) is evaluated after the sign/parity reduction; the same polynomial-size formula is used for all pins. This is precisely (2). Under P=NP the polynomial hierarchy collapses, so a polynomial-time prefix search can find a bounded representation **if it exists**, or report none. The counting theorem unconditionally forbids universal existence at the small budgets, even in such a hypothetical world. In contrast a decision-only compiler could, under P=NP, simply solve Circuit SAT and return a constant-size satisfiable or contradictory target. The extra condition needed to convert the representation impossibility to P!=NP is thus not implied by collapse or by self-reducibility.

## 7. Relation to nonrelativizing/nonalgebrizing strategies

Williams' algorithmic method uses structural circuit-SAT speedups to obtain circuit lower bounds. The inputs to its SAT algorithm are measured by free circuit inputs, not by the total number of gate variables in an ordinary reduction. Even an algorithm with an excellent bound (say 1.9^N poly(L)) in target variables cannot be transferred via a generic exact reusable fixed-arity encoding with N=Omega(n^d), d>=2, to the requisite bound in n. The class of source circuits in section 3 is already very weak. This does **not** rule out other reductions that preserve only existence, use input-dependent pin encodings or exploit additional structure in the challenged circuits, nor algorithms parameterized by the original n while processing auxiliary rows symbolically. Nor does the counting obstruction mean that those algorithms actually take exponential time.

A nonrelativizing algorithmic approach remains a candidate for stronger circuit results, but even the general-circuit conclusion NEXP not-subset P/poly would not by itself imply P!=NP: P=NP implies EXP=NEXP, not EXP subset P/poly. For an unconditional separation either find a uniform hierarchy contradiction under P=NP, or prove NP not-subset P/poly (stronger than necessary), or prove a superpolynomial worst-case time bound in an unrestricted uniform model. A special-model lower bound does not satisfy these conditions.

The numerical encoding and counting theorem do not establish a nonrelativizing or nonalgebrizing P-versus-NP implication. Baker–Gill–Solovay and Aaronson–Wigderson remain applicable to any proposed general lift. In particular arbitrary oracle predicates cannot be materialized as bounded-arity formulas at the budgets above; this observation does not negate the oracle barriers for a hypothetical separation. No natural-proofs escape is claimed either. We did not publish a new conditional separation: the useful new facts are the matched arity/variable/row bounds, dynamic exact compiler, and falsification of the naive projection-preserving transfer.

**Next target.** For the actual circuits used in the hierarchy contradiction, identify an explicit structural reason that the high-dimensional family above is excluded, and construct an exact decision algorithm on those circuits with a time bound measured in *their original free inputs*. Charge all auxiliary computation, preprocessing, and verification. For a general P=NP contradiction, identify a uniform resource hierarchy that the assumed solver would collapse, rather than invoking a nonuniform exponential-class conclusion. Verify this against both the current positive-CNF decision control and the earlier parity/Tseitin control.

## Provenance and checks

- External hourly review, 2026-12-23 04:31 UTC, and its second review-folder copy. The private review text and identifiers are not reproduced here.
- [pnp's ternary coset peel](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/nonrelativizing/2026-12-02_035053_TERNARY_COSET_PEEL.md), [Konard separator analysis](https://github.com/konard/p-vs-np/blob/ecedd2b45f1c524d85c00b2da27a9c140025550c/proofs/experiments/issue532/ideas/Idea26.md), and [CryptoMiniSat](https://github.com/msoos/cryptominisat) were checked. XOR support in the latter is a reminder that native symbolic reasoning may bypass a chosen representation.
- [Schaefer, The Complexity of Satisfiability Problems](https://www.khoury.northeastern.edu/home/lieber/courses/csg260/f06/materials/papers/max-sat/p216-schaefer.pdf), [Emdin et al., CNF Encodings of Parity (MFCS 2022)](https://doi.org/10.4230/LIPIcs.MFCS.2022.47), [Williams, Non-uniform ACC Circuit Lower Bounds](https://www.cs.cmu.edu/~ryanw/acc-lbs-ccc.pdf), and [Williams' algorithmic-method survey](https://drops.dagstuhl.de/storage/00lipics/lipics-vol041-csl2015/LIPIcs.CSL.2015.19/LIPIcs.CSL.2015.19.pdf), [Baker, Gill and Solovay](https://doi.org/10.1137/0204037), [Aaronson and Wigderson, Algebrization](https://eccc.weizmann.ac.il/eccc-reports/2008/TR08-005/Paper.pdf). The capacity proofs are elementary counting/construction, not claimed as new general CNF lower-bound techniques. The searched parity-encoding paper concerns explicit-function bounds, not the exact worst-case family used here.
- [Python 3 checks](power_arity_capacity_check.py) exercise the arithmetic predicate on signed powers, the gate equivalence, stable subset compiler, special-pin reconstruction and the truth-table construction. No asymptotic proof is inferred from experiments.

Recorded output:

```
local arithmetic and unique-gate checks 1465
monotone 7 2 3 variables 28 optional rows 7 pin tests 896 template_sha256 8ba82fbfc91080ac0b2987d9da617303cbe9b3d5d34c6e08134974d880ed25d2
monotone 8 2 3 variables 36 optional rows 28 pin tests 616 template_sha256 11016391ba88cfd678c6de111c9d5d97a976aa63d47ae76af9b000980b937a05
monotone 10 3 3 variables 175 optional rows 10 pin tests 220 template_sha256 c34caa9a6119bdc22f60dc4230a311668d7ae07ab10f9810d7dfb1d01737b85f
monotone 8 2 4 variables 36 optional rows 1 pin tests 22 template_sha256 5a359c302124c52dc7eea9eed5eb73a44820ae75ff16775296105d0973054617
truth tables 3 3 variables 3 checks 2048
truth tables 5 3 variables 13 checks 1024
```
