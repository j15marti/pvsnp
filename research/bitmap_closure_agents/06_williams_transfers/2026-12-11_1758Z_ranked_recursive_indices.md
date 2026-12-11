# Ranked recursive proof indices: one slowdown, retained descriptions, and address validation

Date: 2026-12-11, 17:58 UTC (09:58 Pacific). Primary track: Williams transfers. Status: scoped composition lemma and candidate-validation reductions proved below; finite controls executed; canonical source coverage and P versus NP remain open. These are additions to the research program, with no claim of priority over the implicit-proof literature.

## 1. Question tested and source intake

The proposed closing step was to replace the correctness checks of a compact signed proof index by recursively indexed proofs, hoping to decrease the exponent at each level. This iteration tests the actual global certificate and its admission, including shared decoders and all earlier descriptions.

Read the current README at blob 666e62367e0e9559998a2a2830725cd6fd2a4716, relevant statements and proofs in both December 10 time-indexing and semantic-acceptance manuscripts, PACD/CO-SACL and EPD, the requested 0311Z coefficient-span and 0426Z hierarchical-tensor notes, the 1714Z indexed-extension and 1738Z source-adapter notes, and original pnp BD13. The independent backup review covered ASSE-1, ABRM-1, and PEN-1. The subsequently posted 1744Z guarded-normal-form note was also read. Source paths and pinned identifiers appear below. The original morning chat was not independently recovered; the actual repository notes and the user's supplied SRGD specification were used. This is mathematical source review, not formal certification of the whole repository.

The source adapter from 1738Z separates nondeterministic choice and deterministic propagation. For each fixed native machine, its local clause accessor is compact in the input and binary address lengths. That theorem does not construct a compact refutation. The earlier coefficient-span and tensor results likewise charge width, interfaces, authentication and actual source conversion. This iteration keeps those distinctions.

## 2. Proved composition lemma

### Model and certificate grammar

Fix an ordinary finite-tape source machine and its actual bounded computation encoding Gamma(x). Native variables have canonical source addresses. Let N=|x|, and let A include the construction, description and access cost of the authenticated source adapter on this scale.

A certificate consists of explicit, topologically encoded Boolean decoder circuits D_0,...,D_J. Their total serialized length is G=sum_j G_j. Each decoder includes its support and label outputs, assertion evaluator, shared guard and multiplier computations, and any complement-mask logic. A row has at most k local Boolean support ports and at most ell predecessor assertions. All source bits, guard bits and multiplier inputs used by that row count toward support. The maximum fully qualified address length, including context, rank, variable namespace and tags, is Lambda.

Structural metadata, support names, row kinds and predecessor pointers depend only on the fixed source, candidate and row address. They cannot depend on the universal truth-assignment bits. Extension definitions have bounded fan-in, or their explicit decomposition and fan-in are charged.

A macro row may have a body whose conclusion is its claimed assertion. Its body may import only authentic native premises or earlier assertions of its caller, with exactly matching actual formulas after the charged literal substitutions. A replacement formula is not accepted merely because it has the same local variable count. More general substitutions require their explicit expression circuits or total acyclic extension definitions.

Use the following finite global ordering. A row is a path of bounded row-number fields. A macro's primitive descendants have its path as a prefix; its summary has that prefix followed by an END marker larger than any child field. Canonical padding makes addresses comparable lexicographically. Thus every body row precedes its summary, and the whole expansion of an earlier caller row precedes every row inside a later caller row. Reject candidates whose imports or dependencies do not decrease this order. A bounded depth is supplied and charged; circular calls are not allowed.

Check actual child-list bounds, valid context prefixes, padding and the existence of the designated endpoint. The endpoint must decode to the required false conclusion; declaring all addresses invalid cannot pass.

Every macro's body endpoint must likewise exist as a valid earlier row. A dedicated challenge checks equality of that endpoint's predicate and the macro summary on every consistent local valuation.

Extension names are globally scoped. One implementation names an extension by the complete address of its defining row. That row must decode as an extension definition with exactly this name on its left side. Its right side is a total Boolean function of native variables and earlier extension names. A support-slot challenge checks that a referenced owner exists and has this kind; definition challenges check the dependencies. A single deterministic owner decoder makes the definition unique. A macro cannot privately redefine another macro's extension. Shared native variables retain the same canonical names everywhere.

Support-slot validity also checks the namespace, range and source authentication of each native ID. The source budget A includes the aggregate access required by these challenge modes; an initial-bit accessor is not free random access.

### Soundness theorem

If every source match, definition, import, local implication, final conclusion and ordering check is valid, a final false assertion proves that Gamma(x) is unsatisfiable.

Proof. Suppose a native assignment satisfies Gamma(x). Total acyclic definitions extend it to one common valuation of all extension variables in all contexts. Induct in the finite global order. Native premises and definition equations are true. An imported assertion equals an already established true assertion. Each primitive consequence is true because all its predecessor assertions are true and the checked implication is valid on their common valuation. Every macro summary equals its already established body conclusion. Therefore the final assertion is true, contrary to its being false. This uses ordinary finite induction, with no assumption that the verifier can certify its own soundness. QED.

This argument permits shared hubs, repeated native variables, signed links and distributed interfaces. It depends on actual named assignments and exact implication. It does not replace existential accepting support by parity.

### One universal block and the charged cost

All decoder descriptions are guessed once. One universal challenge specifies a test kind, a context/row or support slot, and the values needed by that local check. Duplicate canonical labels must receive identical underlying bit values before complement masks are applied. An inconsistent assignment is an illegal challenge and is not a counterexample: the violation predicate returns false on it. A malformed candidate, such as a forward reference or wrong source binding, does have a witnessing legal challenge.

Write G_route for the actual size and construction cost of a circuit that resolves one requested row, including every ancestor decoder, substitution and address operation. A conservative violation-circuit bound is

\[
 K=\widetilde O\!\left(N+A+(\ell+1)
       \bigl(G_{\rm route}+(k+1)\Lambda\bigr)\right).
\tag{1}
\]

The tilde suppresses logarithmic encoding and sorting factors, not unspecified interpretation costs. Predicates are evaluated on formal local support ports by circuitry included in the decoders. No exponentially long formula is emitted for free.

For the direct-name grammar, where each level outputs already canonical full variable IDs and includes literal substitutions in its explicit circuitry, decoding one context follows one spine. Copying each D_j once along that spine gives

\[
 G_{\rm route}=\widetilde O\!\left(
       \sum_{j=0}^{J}G_j+(J+1)\Lambda\right).
\tag{2}
\]

A general nested interpreter, dynamic substitution table, or expression-valued substitution uses its measured or proved G_route instead. In particular, arbitrary table selection is not a unit operation. Support-owner checks can use separate universal test modes and a selected support slot, avoiding an uncharged simultaneous lookup of every owner. Local implications still gather all their actual support ports.

Topologically ordered gate lists can be copied and renumbered by sequential scans in tilde-O(K) emission time in this grammar. Evaluation of an arbitrary K-gate circuit is not claimed to have the same deterministic multitape time. A local violation can instead be witnessed by an input assignment and gate-value transcript, with wire consistency authenticated by charged sorting. Equivalently retain its actual ordinary nondeterministic violation-check time V_U rather than identify gate count with deterministic runtime.

The resulting relation has the form

\[
 \exists W=(D_0,\ldots,D_J,\text{headers})\quad
 \forall q\quad V(x,W,q)=1.
\tag{3}
\]

There is one universal block, independent of J. Under NP=coNP, the fixed unary-clock complement simulation can be applied once to the entire inner violation test. Let T_D include witness writing, source acquisition, emission and all other direct work; let V_U include the inner check's actual encoded input, clock, labels and reduction costs. If T_D<=N^{a_D+o(1)} and V_U<=N^{a_U+o(1)}, a fixed slowdown gamma gives a sound nondeterministic admission in

\[
 N^{\max(a_D,\gamma a_U)+o(1)}.
\tag{4}
\]

This is a proved conditional accounting implication. It is not a deterministic SAT execution and not a theorem that small certificates exist. No repeated factor gamma per macro level is needed after valid flattening.

## 3. Why the proposed exponent recurrence still does not follow

### Retained-description lemma

In the explicit certificate convention above, |W|>=G_j for every j, and |W|>=G_0. Writing the witness alone incurs that many ordinary bit steps. For fixed J and constant ell, with polylogarithmic Lambda and G_j=N^{g_j+o(1)}, the description exponent is max_j g_j. It is not g_J alone.

Thus the proposed numerical recurrence

\[
 g_{j+1}=\theta g_j+C,\qquad 0<\theta<1,
\]

does not imply an aggregate decrease if D_0,...,D_{J-1} remain in the witness or are separately materialized. This is a statement about this declared representation and execution, not a lower bound on all encodings of correlated descriptions. An earlier decoder can be removed only if a new final certificate is independently authenticated against the original source, or if a smaller common generator supplies every required bit at charged cost. A small generator's existence does not give fast evaluation of its generated circuits.

The positive result therefore reduces nested admission accounting to one collapse application, while the attempted contraction of retained descriptions fails. Repeating correctness layers without removing those descriptions does not solve this missing step.

### Per-address witnesses do not supply a cheap common index

The premise forall z exists pi forall t R(x,z,pi,t) does not give a small common circuit I with forall z,t R(x,z,I(z),t). Finite choice yields a table whose size and access must be paid.

Under P=NP, lexicographic witness synthesis is possible on the complete local instance. If m includes the source, queried address z, witness cap W_cap, challenge length and verification clock, a fixed Sigma_2 decider runs in m^sigma for some fixed sigma. At most W_cap prefix queries yield a witness in O(W_cap m^sigma) time. When these sizes are N^a, this gives at most N^{a(sigma+1)+o(1)} by this construction, not a proved o(d) exponent. This is an upper estimate, not a lower bound on every selector. NP=coNP alone does not supply this deterministic synthesis argument.

### Primary-literature comparison

Krajicek's implicit proofs explicitly pair a compact proof generator beta with a proof alpha of its correctness statement. Compact syntax does not supply alpha. His Lemma 4.2 is especially relevant: for P p-simulating EF, iP is p-equivalent to [iP,P]. Merely iterating the correctness-proof slot need not increase proof strength. These statements concern polynomial simulation, not the precise charged exponents required here [1].

The June 2026 Pudlak-Thapen abstract reports equivalences between quantified and narrow implicit proof systems. Its indexed abstract and author listing were verified; full-paper retrieval failed, so no detailed new theorem from it is used in this derivation [2].

## 4. New scoped reduction: zero support does not eliminate address validation

Let C be an ordinary Boolean circuit on m input bits, and Q=2^m. Use the fixed contradictory source containing the empty clause, represented as the native assertion false.

Construct an indexed candidate with rows 0,...,Q. Row 0 is the authentic false premise. Every row i>=1 also asserts false and has one predecessor:

\[
 p(i)=
 \begin{cases}
 i-1,& C(i-1)=0,\\
 i,& C(i-1)=1.
 \end{cases}
\]

All local implications are false implies false, hence true. Every assertion has k=0 native-variable support and fan-in ell=1. Row labels use m+1 bits. The index has O(|C|+m) gates, with ordinary serialization and construction charged.

The strict-rank requirement holds at every row exactly when C is unsatisfiable. Moreover, inspecting only final-row ancestry still detects a defect when one exists: starting at Q, the predecessor walk reaches a self-loop at one plus the largest satisfying assignment of C. A bad address is a polynomial-size certificate. Therefore validation of these arbitrary supplied candidates is coNP-complete.

This is not a shortest-proof lower bound: the chosen source already has a one-row refutation. A verifier allowed to delete declared steps or replace the candidate by a different proof is solving a different validation task.

There is also a variant with ordering guaranteed by construction. Keep row 0 as the source false axiom, let row 1 be true, and make row j+2 assert 1-C(j), inferred from row j+1, for j=0,...,Q-1. Append false inferred from the chain endpoint and row 0. Every predecessor strictly decreases, all support is empty, and fan-in is at most two. If any C(j)=1, its first such occurrence makes a true-to-false implication invalid. If none exists, every implication is valid. All declared rows lie in final ancestry. Thus local semantic validity is coNP-complete even after cyclic references are excluded syntactically.

These are unconditional reductions. They do not assume P differs from NP, and they remain compatible with NP=coNP or P=NP. They show exactly why constant local support, simple inference, or a regular source does not by itself justify dropping the universal address test.

## 5. SRGD reconstruction and actual coverage test

The backward scalar-linear suffix construction is

\[
 W_H=\operatorname{span}\{A_{\rm terminal}\},\qquad
 W_i=\operatorname{span}
 \{f\circ F_i(\,\cdot\,,u):f\in W_{i+1},\ u\text{ legal}\}.
\]

On the stated authentic total-transition domain, induction identifies the span of actual suffix predicates. All basis functions vanishing initially is equivalent to every accepting predicate vanishing on every legal branch. This exact space may be large.

State-dependent identities

\[
 \phi_{\rm next}(F_i(s,u))
     =\sum_r c_r(s,u)\phi_r(s)
\]

preserve simultaneous zeros once the identities, initialization, transition legality and terminal link are authenticated. They allow relative relations to avoid reconstructing every intermediate value. The shared extension grammar above composes such certificates while retaining native correlations.

The previously reported K=tilde-O(N+A_k+(ell+1)G+(ell+1)k) is recovered from (1) at one level with polylogarithmic full labels and charged fixed-radius source conversion. Extra multiplier support, guards, labels, output ports and source access must be included. Wider labels require the explicit k Lambda term.

For an independently authenticated degree-at-most-two map on k independent chart bits, its constant, singleton and pair coefficients are determined by F(0), F(e_i), F(e_i+e_j), giving exactly 1+k+binom(k,2) tests. This does not certify a degree promise. The cubic v_1 v_2 v_3 defeats every weight-at-most-two test.

For an explicit quadratic presentation with products of affine operands, select one operand from each product. If their linear parts have rank rho, there are exactly 2^rho nonempty affine fibers; on each selected operands are constant and the map is affine. Charge operand selection, Gaussian elimination, emitted fibers and branch work. For the fixed presentation with graph-edge products x_i x_j, optimal selected rank equals minimum vertex-cover size and is NP-hard. This is not a theorem about optimal re-expression of arbitrary signed circuits.

Original BD13 joins actual witnesses only with compatible shared interfaces and single-occurrence linear consumers in its bilinear tree model. Repeated nonlinear uses require joint features or paid occurrences. For example x and 1-x each has a nonzero value separately, but their product is zero on every common assignment. Likewise two accepting paths may have XOR parity zero while existential acceptance is true. Signed arithmetic alone cannot replace reachability or authenticated provenance.

### Projected canonical-source coverage

Apply the composition verifier to the actual fixed PACD source C_d, not a prover-chosen replacement. Fix d before N tends to infinity. The existing PACD theorem applies to the complete admission machine after its decoder grammar, all construction costs, and collapse simulation are fixed.

If (4) has exponent u<d-1, its own fixed source prefix p_A satisfies, for every sufficiently large N,

\[
 \forall x=p_Ay,\ |x|=N:\quad C_d(x)=1,\quad A(x)=0.
\]

The missed external input mass is at least 2^{-|p_A|}, with denominator 2^N. It is not a fraction of witness-proof pairs. This is the existing PACD consequence specialized to the new complete checker, not a new diagonal theorem. EPD likewise prevents an effective sound portfolio from evading its charged source test merely by adding successive wrappers.

Consequently the current construction proves soundness but does not prove vanishing missed projected mass. We have not instantiated the full native interpreter and self-prefix bytes in the finite checker, and do not report synthetic examples as a coverage experiment. The candidate-validation reductions in Section 4 use a fixed easy source and do not establish hard-source proof-length lower bounds.

The missing sufficient lemma remains: for unbounded fixed d, independently establish actual C_d coverage with a_D(d)+a_U(d)=o(d), or directly max(a_D,gamma a_U)<d-1 under NP=coNP, for one fixed admission across the claimed lengths. Finite J may be chosen after gamma, then d, then the asymptotic N. Letting exponents or advice change freely with N is not allowed.

## 6. Same-execution ledger and mandatory Williams audit

For every chosen ordinary execution let T include construction, guessing when relevant, rank discovery, branch expansion, access, copying, admission and reductions; let S be its peak charged live storage. Define cumulative memory CM=sum_t max(1,s_t). Then T<=CM<=T max(1,S). An explicitly retained B-bit index for R steps contributes at least BR in this resident-footprint convention. These inequalities are bookkeeping, not an independent SAT lower bound.

A fixed finite-alphabet tape cut transmits O(T) symbols on that execution. Stronger information-transfer statements need a mandatory cut task with its no-reread and output assumptions. A conservative O(T^2) tableau circuit represents a fixed deterministic computation or a nondeterministic branch with choice bits as inputs; it does not decide a quantified admission for free. Circuit construction is charged when used. If CM means circuit moves, that requires a separate defined model; no such transfer is assumed here.

### Exact fixed-exponent SAT test

Use full explicit SAT encoding length n and one deterministic execution in the model admitted by the cited theorem. For 1<c, 0<=epsilon<1, c+epsilon<2, set R(mu,nu,L)=c(c+L epsilon)nu/(c+epsilon). The base triple is (1,c+epsilon-1,1). Buss-Williams Lemma 7.23 gives

\[
 \mu'=\max(\mu_1,R_1\mu_2),\quad
 \frac1{\nu'}=\frac1{(c+\epsilon)\mu_1}+\frac1{R_1\nu_2},
 \quad L'=L_2+1 .
\]

Theorem 9.18 requires an ABE-achievable triple with BOTH R<1 and c mu epsilon<1. Completeness concerns those inference rules. Base-only iteration is incomplete at positive epsilon [3]. The separate subpolynomial-space result excludes every fixed c<2cos(pi/7)=1.8019377358... with space n^{o(1)} [4].

The exact check c=17/10, epsilon=3/100 after two left-base compositions gives R=342112053259/376018913000<1 and c mu epsilon=78544131/10^9<1. This verifies an existing exclusion point, not a new bound. An existential certificate and a separate low-space algorithm do not meet this simultaneous deterministic requirement.

### General Circuit-SAT and ACC

Williams's older quantitative theorem requires c>=1, a monotone unbounded a(n), n<=S(n)<=O(2^n/(n a(n))), and D(n)/(S(n)+n^8)^c>=Omega(n^4 a(n)). A co-nondeterministic algorithm taking O(2^n m^c/D(n)) excludes S(n)-size universal witness circuits for NTIME(2^n) [5].

The later Theorem 1.3 is stronger than requiring superpolynomial savings in every audit: for a circuit class containing AC0 and closed under composition, a sufficiently large fixed k with SAT time O(2^n/n^k) for every fixed n^c circuit-size regime excludes polynomial-size nonuniform circuits from that class for NTIME(2^n). Unrestricted Boolean circuits qualify [6]. This consequence alone is compatible with P=NP.

Our proof-index validator is not such a class-wide solver. Charge gates, wires, source binding, emitters and any added inputs. A conversion adding Theta(m) Tseitin variables can destroy savings measured against the original 2^n assignments. ACC applications retain fixed depth and fixed modular basis; arbitrary signed sharing does not supply either restriction.

### Newer space results checked

| Primary result | Verified scope and accounting consequence |
|---|---|
| Williams, STOC 2025 [7] | Multitape time T has an O(sqrt(T log T))-space simulation. Its time is not the source time. |
| Shalunov, CCC 2026 [8] | Bounded-fan-in size-s circuit evaluation uses O(sqrt(s log s)) space. Charge the source-to-circuit conversion. |
| OpenAI, September 2026 [9] | Official scope states O(T^{2/5} polylog T) space for one writable tape/head, fixed read-only heads and specified polylog-space accessors; time unrestricted. Formal certificate not rerun here. A quadratic multitape-to-one-tape conversion would give exponent 4/5 in the original time. |
| Sibgatullin-Williams, ECCC 26-223 [10] | Stronger external-memory simulation and unbounded-fan-in circuit results. Gate count is not encoded wire count. |
| Li-Tell, revised ECCC 26-233 [11] | Conditional average-case results based on range-avoidance assumptions; not an unconditional worst-case premise. |
| Sibgatullin-Williams, ECCC 26-366, December 9 [12] | Explicit fine-grained RAM/multitape conversion consequences. Its mention of a newer OpenAI RAM claim was not independently verified here and is not used. |

No time, space, circuit, CM or communication estimates from separate optimizers are combined. Explicit Boolean gate identities and ranked implicit proofs were the attempted nonrelativizing route; this iteration establishes no genuinely nonrelativizing/nonalgebrizing mandatory transfer. Source inspection or arithmetization alone does not prove that status.

## 7. Secondary backup audit, separate from the primary result

ASSE-1's affine alias inversion is correct when each inner F_A(B) retains A's alias partition. Replacing it by B's partition prematurely is false: a two-occurrence constant-residual control has energy 6, while the changed convention gives 8. The actual note uses the correct convention. Its stated same-run bounds are T=O((P+1)^4(L+1)^12 2^{2b}), S=O((P+1)(L+1)^4). Thus P=N^pi, L=N^lambda and b<=beta log_2 N give exponents 4pi+12lambda+2beta and pi+4lambda, before extra source binding.

ABRM-1's tilde-O(2^r L) residual mode is nondeterministic, using guessed gate values and authenticated logs. It is not a deterministic sequential circuit evaluator. The inequality sum_i L_i^gamma <= (max_i L_i)^{gamma-1} sum_i L_i is sound. If a shared G-bit circuit is copied into t explicit residuals, their total serialized length and construction include tG. Immutable source access does not create a free evaluation oracle inside SAT instances.

PEN-1's projected energy formulation uses external-input mass correctly. Its explicit phase states T=O((B+1)^20(J_terms+1)), S=O((B+1)^8), separately from source acquisition. Merely including a binary variable count in the serialized B is insufficient: the constant amplitude F(w)=1 on W witness bits has E=sum_w F(w)^2=2^W and an exact integer accumulator needs W+1 bits. If W=2^h is implicit and the description has B=O(h), no polynomial-B exact accumulator envelope follows. The safe repair is to charge numerical dimensions, using B*=B+W (and any other omitted dimensions) in the implementation envelope. If only W<=B^c is known, carry the fixed exponent c through the bounds; the displayed powers 20 and 8 are not automatically preserved. This is an encoding caveat for the general phase bound; PEN's concrete native family has W=O(N) and is unaffected. It is not a lower bound on all symbolic representations of powers of two or all SAT algorithms.

Its normalized moment denominator also needs the factor 2^N: a safe common denominator is 2^N D^(4q+1), rather than just D^(4q+1). For N=1, A(x)=x and integral coefficients (D=1), the normalized zeroth moment is 1/2. The extra N denominator bits are already charged, so this correction changes no stated conservative exponent.

## 8. Executed controls, limitations and next experiment

The companion complete Python script uses only exact Boolean operations and rational arithmetic.

| Control | Observed result |
|---|---:|
| Single-parent dependency structures on 1 through 5 rows | 8,476 |
| Graph/valuation combinations | 259,384 |
| Valid ranked derivations | 153 |
| Valid ranked derivations with false final row | 0 |
| Locally valid unranked cases with false final row | 21,022 |
| Boolean functions on 0 through 3 address bits | 278 |
| Address records checked per reduction | 2,122 |
| Full rank, final-ancestor, and ordered-semantic outcomes versus independent UNSAT truth | All 278 agree in each test |
| Macro paths / descendant comparisons / ordered-sibling comparisons | 120 / 306 / 6,834 |
| Namespace, repeated-variable, parity/support and cubic-degree controls | Passed |
| Binary witness-width exact accumulator checks / normalized denominator control | 10 / 1, all passed |
| Exact Buss-Williams two-inequality check | Passed |

The smallest circular false proof is one false row citing itself. Separate extension names constrained to 0 and 1 have a common valuation; identifying those names destroys it, demonstrating why unique owner definitions are required. No finite test establishes asymptotic coverage, runs a full native PACD interpreter, measures the theorem's machine envelopes, or implements the complete macro compiler.

Reproduce from this directory:

    python3 2026-12-11_1758Z_recursive_index_iteration_check.py

The JSON output is committed alongside the note. The generalized statements in Sections 2 and 4 are established by their proofs, with finite tests as controls.

Next experiment: attempt a source-bound replacement certificate that removes D_0 instead of retaining it. Use one actual local window of the globally composed checker, including source-access and address-validation logic. Combine guarded normal-form identities with a single shared decoder, measure its emitted G_route and all retained bytes, and verify that its conclusion still matches the original source. Include the C-address gadget above to test whether a claimed syntactic guarantee merely hides the same universal check. Success on an easy fixed cylinder is insufficient; the target remains the complete checker's own canonical prefix. If no authenticated size decrease is obtained, pivot to the maximum-versus-total residual-size tradeoff of ABRM rather than add another correctness layer.

## Repository sources

1. [Time-indexing manuscript](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f; [semantic-acceptance manuscript](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f.
2. [PACD and CO-SACL](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), blob 9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1; [EPD](../../indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), blob 60d31c65a37cb88a70cd5d9f933ac5e0cf9e532a.
3. [Coefficient-span contraction](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0311Z_bitmap_coefficient_span_contraction.md), blob d7f74fdf08cd945dc00a1e66c603014a8fdaa081; [hierarchical tensors](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0426Z_hierarchical_tensor_contraction.md), blob beb0321e6fb7f83ff67775efd7735505f2cf02f0.
4. [Indexed extension refutations](2026-12-11_1714Z_indexed_extension_refutation.md), blob e245a089e894b158a2244737312ddf5a9a9816fa; [regular source adapter](2026-12-11_1738Z_regular_source_adapter_and_binary_clock_limit.md), blob efa091c747a813ffaf288c82f2f06362337991bc.
   [Quadratic guards](2026-12-11_1525Z_signed_relational_quadratic_guards.md), blob 9bb13f347b235568b55a5e9f16e83500e83e199e; [backward observables](2026-12-11_1528Z_backward_sparse_signed_observables.md), blob ec039e620e5aaf430e66d09ff0ae8f7eb4fb359c.
5. [Original BD13](https://github.com/j15marti/pnp/blob/main/research/constructive-shared-hubs/multisign-dag/2026-11-24_1920_BD13.md), blob af436c10f5843abb12ae6b629b6ad394ab7f9ddc.
6. [ASSE-1](../10_synthesis/2026-12-11_1733Z_alias_stratified_signed_energy.md), blob 0fbf71498b3270674a85362578d9ab44d18a7d97; [ABRM-1](../../closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md), blob 1aa237043f55b2fa2c363c1a1721b25fc8fe757c.
7. [PEN-1](../../closure_expansion/12_source_coverage/2026-12-11_1736Z_projected_energy_normalization.md), commit 38cc3ba313f9e11a958f661c4c6465cf4800f699; [guarded normal forms](../../closure_expansion/16_nonrelativizing_transfer/2026-12-11_1744Z_guard_normal_form_reflection.md), commit 98429b2c3df6de99fed595814989f91eacdbead4.

## Primary literature

[1] J. Krajicek, Implicit proofs (2004), Definitions 1.1 and 3.1, Lemma 4.2. https://www2.karlin.mff.cuni.cz/~krajicek/implicit.pdf

[2] P. Pudlak and N. Thapen, Quantified propositional calculi and narrow implicit proofs (2026), indexed abstract only verified here. https://arxiv.org/abs/2606.10535

[3] S. Buss and R. Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds (2015), Definition 7.1, Lemma 7.23, Theorem 9.18. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf

[4] R. Williams, Alternation-Trading Proofs, Linear Programming, and Lower Bounds. https://people.csail.mit.edu/rrw/automated-lbs.pdf

[5] R. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, Theorems 1.1 and 3.2. https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf

[6] R. Williams, Non-Uniform ACC Circuit Lower Bounds, Theorem 1.3. https://people.csail.mit.edu/rrw/acc-lbs.pdf

[7] R. Williams, Simulating Time With Square-Root Space, STOC 2025. https://arxiv.org/abs/2502.17779

[8] Y. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026. https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.CCC.2026.3

[9] OpenAI, Simulating One-Tape Time in Two-Fifths-Power Space, official formalization scope, September 2026. https://github.com/openai/math/blob/main/lean/docs/137.md

[10] D. Sibgatullin and R. Williams, Space-Efficient Simulations Beyond Multitape Turing Machines, ECCC 26-223. https://eccc.weizmann.ac.il/report/2026/223/

[11] Z. Li and R. Tell, Trading Time, Space, and Alternations: General Plasticity for Algorithms from Hardness of Range Avoidance, ECCC 26-233, November revision. https://eccc.weizmann.ac.il/report/2026/233/

[12] D. Sibgatullin and R. Williams, Fine-Grained P-Completeness, ECCC 26-366, December 9, 2026. https://eccc.weizmann.ac.il/report/2026/366/

