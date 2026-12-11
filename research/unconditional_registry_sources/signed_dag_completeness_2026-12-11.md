# Constructive completeness for signed DAG factorization

December 11, 2026, Pacific Time.

## Result and scope

We can prove a uniform encoding and evaluation theorem: every deterministic Boolean computation has a compact product of two-atom quadratic-phase factors, with unique internal gate values and an exact forced-variable contraction when its primary inputs are fixed. A fixed correct polynomial-time SAT solver therefore supplies complete, source-authenticated signed computation objects for every UNSAT instance.

This establishes qualitative completeness in the unrestricted signed DAG language. It does not establish that these objects satisfy the narrow resource contract in the preceding impossibility theorem. A separate fixed-calculus transfer can be proved from short certificates for a precisely specified one-sided reflection identity. We give that transfer, define the sound proof rule it requires, and derive the exact exponent that a closing compiler would need to cross.

The gate encoding, circuit simulation, computation-history proof construction, and reflection principle are standard mathematical ingredients. Their role here is to identify which parts of our signed DAG interface are complete and which quantitative claims remain unproved. No claim of a new resolution of P versus NP is made.

## 1. Model and conventions

An affine-quadratic atom on Boolean variables v is

\[
c\,\mathbf1[Av=b](-1)^{Q(v)},
\]

where the affine equations and the polynomial Q are over GF(2), deg Q is at most two, and c is an integer. Amplitudes, sums, squares, and energies are evaluated over the integers.

A signed factor DAG may share subexpressions and multiply or add these atoms. Its description retains products as products. Distributive expansion into an exponentially long sum is not required by the syntax.

For an integer amplitude f on a finite Boolean domain, write

\[
E(f)=\sum_v f(v)^2.
\]

The nonnegative-square identity gives

\[
E(f)=0\quad\Longleftrightarrow\quad f(v)=0\text{ for every }v.
\]

This implication depends on integer or real arithmetic. A modular energy equal to zero would not suffice.

We distinguish primary inputs a, internal gate variables y, and SAT witnesses x. Fixing a formula encoding supplied as input to a solver does not fix every witness assignment of that formula. These variable roles must remain explicit.

Let S denote the full explicit circuit description size, including primary inputs, gate types, and wire references. Let G be its number of internal gates.

## 2. Theorem 1: exact encoding of arbitrary Boolean circuits

**Theorem.** Given a fan-in-at-most-two acyclic Boolean circuit C with G internal gates, one can uniformly construct a signed factor DAG Phi_C(a,y), with constant many atoms per gate, such that

\[
\boxed{\sum_y\Phi_C(a,y)=2^G C(a)}
\]

and

\[
\boxed{\sum_y\Phi_C(a,y)^2=4^G C(a)}
\]

for every fixed primary input a. There is exactly one gate assignment satisfying all local gate relations. The support of Phi_C contains that assignment precisely when C(a)=1.

The construction uses O(G) factors and O(S) serialized information up to ordinary indexing overhead. All local phases are jointly quadratic.

### Proof

Every Boolean function of at most two inputs has an algebraic normal form P over GF(2) of degree at most two. For a gate with fresh output variable z and predecessors u,v, define

\[
g_z=1+(-1)^{z+P(u,v)}.
\]

This is a sum of two permitted phase atoms. It is exactly two when the gate equation holds and zero otherwise:

\[
g_z=2\mathbf1[z=P(u,v)].
\]

For the usual gate basis:

| Gate equation | Phase in the second atom |
|---|---|
| z = u AND v | z + uv |
| z = u OR v | z + u + v + uv |
| z = u XOR v | z + u + v |
| z = NOT u | z + u + 1 |
| z = u | z + u |
| z = 0 | z |
| z = 1 | z + 1 |

Addition and multiplication inside the phase are over GF(2). The outer addition of the two atoms is integer addition.

Put

\[
\Phi_C(a,y)=\mathbf1[y_{\mathrm{out}}=1]\prod_{g=1}^{G}g_g(a,y).
\]

If the output wire is a primary input, use its value in the output guard.

Acyclicity gives a unique gate evaluation y(a), by topological induction. For any other assignment y, at least one gate is inconsistent and its factor vanishes. On y(a), the product is 2^G and the output guard is C(a). Thus the amplitude is either zero everywhere or supported at exactly one point with value 2^G. The two displayed identities follow.

The scale 4^G has O(G) bits. It is best tracked as an exponent during contraction; multiplying a growing explicit power of four at every step would add avoidable arithmetic work.

If primary inputs are also summed over, the same proof yields

\[
\boxed{E(\Phi_C)=4^G\#\{a:C(a)=1\}.}
\]

This is an encoding of arbitrary circuit counting. It is not a polynomial-time counting algorithm.

### An exactly Boolean affine version

The factor of two can be avoided without introducing rational coefficients. For an AND gate z=u AND v, the two forbidden affine sets

\[
H_0=\{u=0,z=1\},
\qquad
H_1=\{u=1,v+z=1\}
\]

are disjoint. Therefore

\[
\gamma_{\land}
=1-\mathbf1[H_0]-\mathbf1[H_1]
=\mathbf1[z=u\land v].
\]

For OR, use the forbidden sets {u=1,z=0} and {u=0,v+z=1}. XOR, NOT, COPY, and constant gates have single affine equality indicators.

More generally, any fan-in-two gate relation is a disjoint union of at most four valid Boolean rows, each an affine point indicator. Thus every gate has an integer affine-atom representation.

Define

\[
H_C(a,y)=\mathbf1[y_{\mathrm{out}}=1]\prod_g\gamma_g(a,y).
\]

Then

\[
\boxed{\sum_y H_C(a,y)=\sum_yH_C(a,y)^2=C(a).}
\]

This version is useful when the desired energy is the actual output bit rather than a known multiple of it.

### Translation to private blocks plus an affine guard

Duplicate each wire occurrence into the private block of its gate, and impose affine equality constraints tying occurrences to their defining wires. Pin primary-input occurrences to their supplied bits.

Each private gate then has at most three local variables and two quadratic-phase atoms. The copied variables introduce no extra multiplicity because the equality guard fixes every copy.

Consequently, the earlier guarded-block factorization language already expresses arbitrary circuits with local factor size two. What can grow is the global coupling carried by the affine guard. Constant local atom count does not imply a small residual coupled rank or cheap unrestricted contraction.

## 3. Theorem 2: a locally checkable contraction for every fixed-input computation

**Theorem.** Once every primary input of C is fixed, the signed network in Theorem 1 admits a sequence of exact forced-variable contractions, in topological gate order. A record of the gate values can be checked in polynomial time in S, and in S polylog S bit work using ordinary sorted wire records.

### Proof

Suppose all predecessors of the current gate have already been fixed. Its output bit is a constant b. Its factor reduces to

\[
g_z=1+(-1)^{z+b}=2\mathbf1[z=b].
\]

For the entire remaining factor context R,

\[
\boxed{
\sum_{z\in\{0,1\}}g_z R(z,\text{rest})
=2R(b,\text{rest}).
}
\]

For the squared-energy calculation,

\[
\boxed{
\sum_z g_z^2R(z,\text{rest})
=4R(b,\text{rest}).
}
\]

The substitution z=b must affect every downstream occurrence and the output guard. Replacing the isolated sum of g_z by two while leaving its other uses untouched would be incorrect.

Since only Boolean constants are substituted, the remaining local phases stay quadratic. Acyclicity makes the next gate forceable. Induction eliminates every internal gate and leaves the output bit with the correct accumulated scale.

The checker verifies the ordered gate descriptions, unique output definitions, primary-input pins, each local gate law, consistent reuse of wire values, and the final scale. On a word RAM this is a linear number of gate and edge operations. For a bit-cost multitape implementation, sort the explicit wire-use records by defining-wire identifier and compare every use with its definition. The sorting and record work is quasilinear in the explicit description length.

This proof certifies the computation of C on a. It does not certify that an arbitrarily supplied C correctly decides SAT.

### What is special about this class

Each factor is pointwise zero or two. Consequently the full amplitude is nonnegative, despite its signed local representation. Testing the first moment for zero is valid for these particular networks. It is not valid for a general signed sum where different supported assignments may cancel.

When primary inputs remain free, topological evaluation cannot assign all gate predecessors Boolean constants. Symbolically substituting polynomial expressions for those predecessors can increase degree or representation size. The fixed-input theorem must not be applied across that change of quantifier.

## 4. Theorem 3: transfer from a fixed correct SAT solver

**Theorem.** Let A be a fixed deterministic SAT algorithm, correct on all valid formula encodings, and suppose its running time on length-L inputs is at most t(L). There is a uniform construction of functional signed networks representing its output. With all formula-encoding bits fixed to F, the Boolean affine network has energy

\[
E(H_{A,L}(F,\cdot))=\operatorname{SAT}(F),
\]

and a rejection output pin instead gives

\[
E(H^{\mathrm{no}}_{A,L}(F,\cdot))
=\mathbf1[F\text{ is UNSAT}].
\]

If t is polynomial, the network family has polynomial size and the forced-variable computation certificates have polynomial length and verification cost.

### Construction and proof

Uniformly unroll the fixed computation of A into a Boolean circuit D_{A,L}. A straightforward tableau construction gives O(t(L)^2) gates. Standard time-to-circuit simulation sharpens this to O(t(L) log t(L)) for fixed machines with one-dimensional tapes, with ordinary polylogarithmic description overhead. [1]

Apply Theorems 1 and 2 to D_{A,L}. Correctness of A identifies the circuit's output with SAT(F). This correctness is a hypothesis of the theorem, not something derived from its local gate constraints.

This is stronger than merely emitting a constant answer after running A: it supplies an explicit source computation and an auditable local contraction. It still charges the computation that produced the answer.

### Decision energy and model count are different targets

For a CNF's original witness indicator f_F(x),

\[
E(f_F)=\#\operatorname{SAT}(F).
\]

For the solver computation, the primary input is the formula encoding F and the summed variables are its internal deterministic gate values:

\[
E(H_{A,L}(F,\cdot))=\operatorname{SAT}(F)\in\{0,1\}.
\]

Thus our decision-preserving transfer does not assume exact counting is available under P=NP. A formula with two satisfying assignments has decision energy one in the Boolean affine solver network.

### A tailored computation-history proof system

For fixed correct A, a certificate of UNSAT can be its computation history ending in NO. The checker verifies the initial configuration containing F, every transition, and the rejecting state.

A full tableau gives the conservative bound

\[
|\pi|=O(t(L)^2),
\qquad
\operatorname{CheckTime}=O(t(L)^2)
\]

under a conventional explicit encoding with t(L) at least L. The signed gate trace provides another representation of the same finite computation.

The resulting verifier is sound because A was fixed and stipulated correct. It is complete because every UNSAT input eventually receives A's NO answer. These are ordinary computation-history proof-system arguments. [2]

There is no requirement to rediscover or prove A's global correctness during every run of this tailored checker. However, replacing the fixed A by an arbitrary guessed program and trusting its NO output would destroy soundness.

This establishes

\[
\forall A\text{ correct and polynomial},\quad
\exists\text{ a sound polynomially bounded system }P_A.
\]

It does not identify a previously fixed signed calculus as efficiently simulating every P_A.

## 5. One-sided reflection as the exact fixed-calculus target

Let c be a length-L formula encoding and x a padded assignment string. Fix a uniform Boolean evaluation circuit U_L(c,x) that returns one exactly when c is a valid formula satisfied by x. Set U_L to zero on malformed encodings.

For an arbitrary proposed decision circuit D(c), define the Boolean residual

\[
\boxed{
R_{D,L}(c,x)=U_L(c,x)\bigl(1-D(c)\bigr).
}
\]

The residual is integer-valued and Boolean. It is identically zero exactly when D never answers NO to a satisfiable valid formula of this length:

\[
R_{D,L}\equiv0
\quad\Longleftrightarrow\quad
\forall c,x,\ U_L(c,x)=1\Rightarrow D(c)=1.
\]

Only this direction of solver correctness is needed to justify its UNSAT answers.

Compile the residual circuit using Theorem 1. If it has G_R internal gates, then

\[
\boxed{
E(\Phi_{R_{D,L}})
=4^{G_R}
\#\{(c,x):U_L(c,x)=1,\ D(c)=0\}.
}
\]

Therefore a source-authenticated exact zero certificate for this one energy certifies the absence of false negatives across all length-L formulas.

For a fixed correct solver A, the network is uniformly polynomial-size if A is polynomial-time. The truth of its zero identity follows from A's correctness. A short proof of the identity in a selected calculus does not follow merely from the short description of the network.

### Relation to our earlier witness-checked completeness law

The December 6 WCL note used a witness selector W_L and the identity

\[
U_L(c,x)\bigl(1-U_L(c,W_L(c))\bigr)=0.
\]

The new residual uses the decision circuit directly. It is an UNSAT-only form of the same reflection principle. It avoids building a satisfying witness by up to n+1 solver calls. It does not remove the need to certify the universal zero identity. [5]

### A sound rule for extracting a fixed-input zero statement

A scalar global-energy proof cannot be restricted by simply declaring that its old contraction sequence still works. Instead, a fixed calculus may include the following explicit rule:

\[
\boxed{
\sum_{c,x,y}f(c,x,y)^2=0
\quad\Longrightarrow\quad
f(c_0,x,y)=0\text{ for every }x,y.
}
\]

Soundness is immediate because every summand is a nonnegative integer. The rule checker only checks the antecedent's certified expression, its variable domain, and the specified constant substitution. It does not recompute the restricted sum.

This is a real inference rule, which must be included in the calculus or simulated with a proved cost bound. Any lower bound for a narrower calculus must be re-established after adding it.

## 6. Theorem 4: reflection-to-refutation completeness

Fix a deterministic certificate verifier Z for exact zero-energy claims about the stated integer signed networks. Assume Z is sound and runs in polynomial time in the full network and certificate length. Construct the following fixed refutation verifier, independent of any particular candidate algorithm.

A proof of UNSAT for F contains:

1. A proposed length-L decision circuit D.
2. A Z-certificate Pi that the canonically generated reflection network Phi_{R_{D,L}} has energy zero.
3. A gate-value trace showing D(F)=0.

The verifier constructs or checks the entire reflection circuit from the explicit D and canonical U_L, verifies Pi, and checks the trace against F.

**Theorem.** This refutation verifier is sound for every proposed D. If a fixed correct polynomial-time SAT algorithm A has reflection certificates Pi_{A,L} whose lengths are polynomial in L, then the resulting refutation system is polynomially bounded. If these certificates can also be constructed in polynomial time, the transfer is uniform and constructive.

### Proof of soundness

Suppose the verifier accepts a proof of F but some x satisfies F. The gate trace gives D(F)=0, so

\[
R_{D,L}(F,x)=U_L(F,x)(1-D(F))=1.
\]

The unique internal extension of that residual circuit makes its signed amplitude nonzero. Consequently its energy is positive, contradicting the soundly certified zero energy. Hence F is UNSAT.

This argument uses the source-bound residual network and a locally checked finite evaluation. It never trusts an arbitrary candidate D merely for being small.

### Proof of conditional polynomial completeness

Choose D=D_{A,L}. Every UNSAT F has D(F)=0. By assumption, Pi_{A,L} is short. The finite gate trace is polynomial-size by Theorem 3. Thus every UNSAT formula has a polynomial-size proof in the fixed verifier.

Let B(L) include the full serialized descriptions of D_{A,L}, U_L, and their residual circuit. Let b(L)=|Pi_{A,L}| and let v_Z(B+b) bound base checking. If the local structural and evaluation work is bounded by a declared polynomial P_0, then

\[
|\pi_F|,\ \operatorname{CheckTime}(\pi_F)
\le
v_Z(B(L)+b(L))
+
P_0(L+B(L)+b(L)),
\]

after increasing P_0 to cover output length. If the base checker already has polynomial cost in its inputs, polynomial B and b suffice for polynomial proof verification.

Proof search is a separate claim. Short certificates need not be efficiently discoverable without an additional search argument or construction.

### Unconditional qualitative completeness is also available

Take Z to include an explicit Boolean branching rule and fully fixed-input gate evaluation. Exhaustively branch on every free primary input; each leaf is checked by Theorem 2. A zero reflection network then has a finite, potentially exponential certificate.

For any individual UNSAT F, choose the O(L)-size decision circuit D_F(c) that returns zero exactly when c=F and returns one otherwise. Its no-false-negative residual is zero precisely because F is UNSAT. Exhaustive branching proves this identity.

Thus the fixed refutation verifier is complete when Z has the exhaustive fallback. Polynomial bounds remain unproved. This separates completeness as finite provability from the resource-bounded completeness required by the research program.

### Why standard proof-complexity results do not supply the missing bound automatically

Polynomial simulation transfers polynomial proof-length bounds, as in Cook and Reckhow's Proposition 1.6. Their general framework does not force every predetermined calculus to simulate every tailored verifier. [2]

Krajicek and Pudlak's Theorem 5.1 gives a relevant conditional bridge: a proof system whose soundness is provable in the specified bounded arithmetic theory S^1_2 is polynomially simulated by Extended Resolution. The formal soundness hypothesis is part of that theorem. It cannot simply be replaced by external correctness of an arbitrary algorithm. [3]

Likewise, under P=NP a fixed polynomial-time proof verifier can be searched efficiently relative to a supplied unary proof-length bound. That does not prove the shortest valid proof lies within a polynomial bound.

## 7. Canonical source transfer and exact clock accounting

We retain the source defined in the preceding impossibility report. [6]

Fix d at least three. On an N-bit input w, the universal machine U_d reads an allowed prefix-free code p and simulates M_p on the full w for

\[
H=N^{d-1}
\]

simulated steps. The currently established actual universal running-time envelope is

\[
T_{U_d}(N)\le O(N^d).
\]

The canonical co-source C_d consists of inputs for which no simulated branch accepts within H.

These two clock quantities are different. We do not silently identify the actual universal time with H.

### Complete transfer under a fixed polynomial SAT algorithm

Quasilinear Cook-Levin reduction, applied to the actual U_d computation, gives an explicit formula K_{d,N}(w) of length at most

\[
L_d(N)\le N^d\operatorname{polylog}N=N^{d+o(1)}
\]

whose satisfiability expresses the existence of an accepting source branch. This use of quasilinear reduction follows standard explicit-machine encodings. [4]

Suppose A is a fixed correct SAT solver with

\[
t_A(L)\le L^{p+o(1)},\qquad p\ge1.
\]

Define the source decision program

\[
B_{A,d}(w)=1-A(K_{d,N}(w)).
\]

Then

\[
B_{A,d}(w)=\mathbf1[C_d(w)]
\]

on every input. Its time is bounded by

\[
T_d(N)\le N^{pd+o(1)},
\]

including the reduction, since p is at least one. Compile this program by Theorems 1 and 2. The resulting Boolean affine network satisfies

\[
\boxed{
E(H_{A,d,N}(w,\cdot))=\mathbf1[C_d(w)]
}
\]

pointwise over the authentic source domain.

This supplies complete coverage and a representation of source membership. It does not preserve the original branch-amplitude function of U_d. That original branch function already has a small verification circuit; deciding whether any branch accepts is the step provided by A.

### Why the baseline does not enter the forbidden range

The preceding diagonal argument excludes a sound ordinary nondeterministic admission machine for C_d with complete or asymptotically complete coverage and total branch time

\[
N^{u+o(1)},\qquad u<d-1.
\]

Our constructed upper bound gives an exponent pd, which does not establish this inequality. A loose upper bound must not be read as a lower bound on every possible implementation.

The explicit construction additionally writes the clock-expanded source formula and its computation representation. A proposed succinct verifier could avoid some expansion only by proving and charging a different source-authentication procedure. Replacing the formula by a short generator description does not turn an ordinary SAT solver into a solver for satisfiability of succinctly represented formulas.

A sharper direct encoding of the simulated M_p computation might replace d by d-1 in the reduction exponent. That requires a separate implementation lemma. It is not needed for the conditional threshold below.

## 8. Theorem 5: the exact quantitative compiler threshold

**Theorem.** Assume the hypothetical solver above exists with exponent p. For arbitrarily large fixed d, suppose a proposed compiler or certificate scheme gives a sound ordinary nondeterministic admission for C_d, with the required complete or asymptotically complete coverage, and total charged branch time bounded by

\[
N^{K+o(1)}T_d(N)^\theta.
\]

Assume K, p, and theta are independent of d, with theta nonnegative, and use the envelope T_d(N) at most N^{pd+o(1)} from the construction. Then the combined contract requires

\[
\boxed{p\theta\ge1.}
\]

For a single fixed d, the excluded condition is precisely

\[
\boxed{K+p\theta d<d-1.}
\]

### Proof

The proposed admission has total branch time at most

\[
N^{K+p\theta d+o(1)}.
\]

If p theta is less than one, choose a fixed integer d large enough that

\[
d>\frac{K+1}{1-p\theta}.
\]

Then K+p theta d is strictly less than d-1. The positive gap absorbs the o(1) term as N tends to infinity.

Let q be the fixed machine code of this sound admission. For all sufficiently large N, q is an allowed source prefix. On every input w=qv, an accepting admission branch would fit within the simulated source clock. U_d would therefore have an accepting branch, so w would lie outside C_d, contradicting admission soundness. Hence no such input is admitted; since its encoded admission has no accepting branch, it actually belongs to C_d.

This misses the fixed fraction 2^{-|q|} at every sufficiently large length, contradicting the proposed coverage. Therefore the combined contract cannot have p theta less than one.

The proof chooses d first and then lets N grow. Multiplicative constants may depend on d. If the overhead exponent is K(d), use the exact inequality K(d)+p theta d<d-1; the same asymptotic threshold follows when K(d)=o(d), but not from unrestricted K(d).

### What must be charged

For an ordinary nondeterministic admission, charge the certificate bits actually guessed or read, source authentication performed by the checker, decoding, integer arithmetic, and the checking computation. Deterministic certificate discovery is not automatically charged if the admission can guess a certificate.

For a deterministic compiler that is itself part of the admission, its generation work is charged. A promise that certificates exist does not establish a deterministic construction; a construction does not by itself establish a subcritical nondeterministic checker.

Any universal validation in a two-block certificate must be eliminated by a justified collapse argument before applying the ordinary nondeterministic theorem.

### Relation to the earlier two-block formulation

If a separate justified collapse analysis supplies

\[
u(d)=\max\{a_D(d),\gamma a_U(d)\}
\]

and a proposed complete compiler gives

\[
a_D(d)\le K_D+p\theta_Dd,\qquad
a_U(d)\le K_U+p\theta_Ud,
\]

then, under those stated hypotheses, the same argument excludes

\[
\max\{p\theta_D,\gamma p\theta_U\}<1
\]

for arbitrarily large fixed d with d-independent additive exponents. This is conditional on the full two-block accounting already being correct; ordinary explicit checking and a universal challenge are not interchangeable.


### Corollary: a retained iterative contraction would close the conditional route

Suppose there is a fixed 0<rho<1 such that, for every fixed number r of rounds, the same complete source-authenticated admission can be implemented within

\[
N^{K_r+o(1)}T_d(N)^{\rho^r},
\]

where K_r is finite and independent of d. This bound must cover the cumulative work and certificate costs of all rounds. It cannot describe only the final small representation while ignoring how that representation is obtained or authenticated.

Under P=NP, choose a fixed correct SAT solver with exponent p. Choose a fixed r for which p rho^r is less than one, and then a fixed d satisfying

\[
d>\frac{K_r+1}{1-p\rho^r}.
\]

Theorem 5 gives a contradiction. Thus this retained iterative completeness theorem, if proved for every hypothetical polynomial solver, would imply P is not NP.

For example, if p=2, rho=1/2, r=2, and the full two-round overhead exponent were K_2=2, then any fixed d>6 would make

\[
K_2+p\rho^2d=2+\frac d2<d-1.
\]

The inequalities are proved. The retained iteration guarantee is not. Local simplifications of individual factors do not establish the bound on the complete authenticated admission. A valid subcritical implementation would have to obtain or verify the contracted object without first paying the full baseline time T_d. Shortening an already completed execution cannot recover time already spent.


## 9. Audited unsuccessful shortcuts

### A short restriction recurrence does not supply a short refutation check

For a formula F on n variables, consider a circuit D(i,x) satisfying

\[
D(n,x)=F(x)
\]

and

\[
D(i,x)=D(i+1,x^{i+1\leftarrow0})
\lor D(i+1,x^{i+1\leftarrow1}).
\]

Together with a zero root, these equalities soundly certify UNSAT by downward induction.

For every UNSAT F, however, D identically zero already satisfies all these conditions. Its existence is unconditional. Checking the leaf identity F(x)=0 for all x contains the remaining problem.

The substantive solver consequence is a uniform construction valid across all formulas, including satisfiable ones. Bare small-certificate existence on the UNSAT instances is not enough in this recurrence format.

### Local factor size two does not control all coupling

The gate construction has two phase atoms per block. After wire privatization, the affine equality guard may connect a large fraction of all blocks. Proving a logarithmic effective interface would require an additional theorem. Small local factors alone do not prove it.

### Fast decision need not preserve a compact full satisfying-set representation

There are bounded-occurrence monotone 2-CNFs with exponential DNNF representation lower bounds. They are nevertheless all satisfiable by the all-one assignment. The decision task and exact representation of every satisfying assignment have different requirements. [7]

This literature result does not directly lower-bound our unrestricted signed networks, but prevents importing full-function compilation lower bounds as if they covered every decision procedure.

### No-false-negative reflection alone does not give coverage

The circuit D identically one has no false negatives and therefore a zero reflection residual. It supplies no UNSAT answers. In Theorem 4, a correct solver supplies the missing complete set of NO outputs; the gate trace enforces each particular output.

Conversely, an arbitrary constant-zero algorithm has valid computation traces, including on satisfiable inputs. Those traces alone are not UNSAT certificates in a solver-independent system.

## 10. Reproducible finite audit

The accompanying standard-library Python program implements both gate encodings, topological forced-variable contraction, a separate local gate-law trace checker, and exhaustive internal-assignment comparisons.

It does not implement a new general SAT algorithm or an arbitrary Turing-machine compiler. The asymptotic theorems above are mathematical arguments, not consequences of finite testing.

Observed results on December 11, 2026:

| Check | Result |
|---|---:|
| Gate truth-table rows, including repeated inputs | 80 passed |
| Random acyclic circuits | 160 |
| Fixed-primary-input circuit cases | 802 passed |
| Exhaustively enumerated internal assignments | 17,956 |
| Deliberately altered gate traces | 802 rejected |
| Formula encodings in the complete toy universe | 16 |
| Formula/assignment pairs for reflection | 32 |

The toy universe consists of one-variable, two-clause formulas, with four presence bits p1,n1,p2,n2:

\[
F_c(x)=(p_1x\lor n_1\neg x)\land(p_2x\lor n_2\neg x).
\]

Its SAT decision circuit is

\[
D(c)=(p_1\land p_2)\lor(n_1\land n_2),
\]

which has three gates. All sixteen encodings were compared against direct witness enumeration.

For c=1111, both clauses are tautologies, so F has two models. The compiled Boolean affine decision energy is one, and its unnormalized quadratic-phase energy is 4^3=64.

The correct decision circuit's one-sided reflection residual has energy zero. Deliberately changing its answer on c=1111 to NO makes the residual energy two, detecting both satisfying witnesses. The always-YES circuit still has reflection energy zero, confirming the one-sided qualification.

Reproduce the audit with:

    python signed_dag_completeness_audit.py --output signed_dag_completeness_results.json

## 11. The remaining theorem, stated without hidden assumptions

The current positive results are exact representation, locally checkable computation, full source coverage under a stipulated correct solver, and a sound reflection-based transfer into a fixed proof format.

A separation through the fixed proof format would require a polynomial reflection-certificate theorem plus a lower bound applicable to that same format, including its allowed specialization rule.

A separation through the source-clock route would require a transfer from the hypothetical solver to a complete, source-authenticated admission whose total charged exponent is strictly below d-1. In the parameterized compiler formulation, this would require a guaranteed contraction with p theta less than one and the stated d-independent overhead.

Neither short reflection certificates nor that strict compression guarantee has been proved here. The fixed-cut rank theorem supplies neither implication by itself.

## References

1. Pippenger, N., and Fischer, M. J. *Relations Among Complexity Measures*. Journal of the ACM 26(2), 361-381, 1979. DOI: 10.1145/322123.322138. [Author repository](https://scholarship.claremont.edu/hmc_fac_pub/597/).

2. Cook, S. A., and Reckhow, R. A. *The Relative Efficiency of Propositional Proof Systems*. Journal of Symbolic Logic 44(1), 36-50, 1979. Propositions 1.4 and 1.6. [Primary manuscript](https://www.cs.utoronto.ca/~sacook/homepage/cook_reckhow.pdf).

3. Krajicek, J., and Pudlak, P. *Propositional Proof Systems, the Consistency of First Order Theories and the Complexity of Computations*. Journal of Symbolic Logic 54(3), 1063-1079, 1989. Theorem 5.1 and Corollary 5.2. [Primary manuscript](https://users.math.cas.cz/~pudlak/propositional.pdf).

4. Naik, A. V., Regan, K. W., and Sivakumar, D. *On Quasilinear Time Complexity Theory*. Section 2, discussion and construction of the quasilinear Cook-Levin reduction. [Author manuscript](https://cse.buffalo.edu/~regan/papers/pdf/NRS95.pdf). Also Williams, R., *Alternation-Trading Proofs, Linear Programming, and Lower Bounds*, Theorem 3.1. [Author manuscript](https://people.csail.mit.edu/rrw/automated-lbs.pdf).

5. Project research note, December 6, 2026. *Witness-Checked Completeness Law*. [Repository file](https://github.com/j15marti/pvsnp/blob/main/research/sequential_handoffs/2026-12-06_CVE_WCL_witness_checked_completeness_law.md). Retrieved blob: 840ba89285fdbe3c5b280ceaf4f0e23ab29c52fa.

6. Project research note, December 11, 2026. *What can be proved impossible for signed DAG factorization?* [Report](https://chatgpt.com/library?file_id=libfile_c74abfed2e688191a126fec028abf934&account_id=personal). Theorem 2 fixes the universal source, simulated horizon, and ordinary admission model used here.

7. Bova, S., Capelli, F., Mengel, S., and Slivovsky, F. *A Strongly Exponential Separation of DNNFs from CNF Formulas*. Theorem 5. [Primary manuscript](https://arxiv.org/pdf/1411.1995). Its structural exponential bound becomes 2^{Omega(N/log N)} when N denotes binary input bit length with explicit variable indices.

