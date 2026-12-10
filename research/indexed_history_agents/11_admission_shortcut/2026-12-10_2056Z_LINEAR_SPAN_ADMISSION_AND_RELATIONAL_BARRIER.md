# LSA-1: exact linear-span admission, a semantic invariant, and two coverage barriers

**December 10, 2026, 20:56 UTC (iteration start).** Status: scoped unconditional deterministic authentication of structured semantic invariants, conditional single-slowdown diagonal criterion, unconditional counterexample to universal coverage in the product abstraction, and a mixed-order coNP-completeness barrier. P versus NP remains open. No priority claim or formal certification.

## 1. Intake and scope

Retrieved the current [README](../../../README.md) (blob 9700c7e96aed4e1ff681c33860e03ba47382be32), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), our [EDA-1](2026-12-10_1952Z_EXACT_DEGREE_ADMISSION_AND_SUBCUBE_BARRIER.md), [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), [RIDC-2](../08_robust_algebraic/2026-12-10_1126PT_RIDC_CODE_DISTANCE_AND_BRANCHING_WIDTH.md), [SAC-1](../../time_indexing_agents/04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md), [PACD-1](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md) and [EPD-1](../12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md) source bodies/relevant passages. EPD permits effectively enumerable externally sound heterogeneous portfolios, not arbitrary nonuniform soundness. RIDC-2 establishes efficient weighted extensions for supplied ordered branching programs, not the present deterministic universal local-check algorithm. SACL's partial value propagation cannot generally discharge correlations.

Cross-read actual [pnp IHD](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex) (matching blob), [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). AXIOM-LOCAL keyword search returned the IHD manuscript but no separate source; source binding is taken from IHD, not an attributed independent theorem. No change to root README or other tracks.

Use an ordinary fixed-tape deterministic multitape TM M, fixed alphabet and state set, padded absorbing halt, time horizon H=O(N^d), compact fixed-prefix source x=1^i0^(N-i) represented by binary (N,i). A verifier on explicit x parses once, then checks the compact data. All tape accesses, guessed data, construction of explicit checking matrices, parsing, and deterministic running time count. Width is not unit-cost algebra. The proposed checker does not solve general PIT or assume the soundness of an arbitrary guessed proof system.

## 2. Common-order Boolean matrix chains

A field indicator f on m=O_d(log N) Boolean address bits is described by a permutation pi, explicit binary row u, binary column v, and two binary matrices A_{j,0}, A_{j,1} for each layer j. Over F_2,

    f(x) = u A_{1,x_{pi(1)}} ... A_{m,x_{pi(m)}} v.

Every output is a bit. Width W is the maximum dimension; zero-pad smaller spaces as needed, use explicit dense encodings and charge every bit. These are Boolean-domain weighted read-once oblivious branching programs. They are more general than deterministic ordered BDDs: a BDD is represented by one-hot transition matrices. No restriction on Boolean ANF degree. All fields must use one common order on the combined address variables, with identity layers for unused variables. We can guess the common order as part of the index. It is checked as a permutation. Fixing or complementing address bits preserves the order and width; fixing variables can also be implemented by choosing the same matrix at both branches.

**Lemma 1 (exact span test).** For a chain of width D, identity f=0 on the Boolean cube is deterministically decidable by

    S_0 = span{u},
    S_j = span{ s A_{j,b}: s in basis(S_{j-1}), b in {0,1} }.

Accept the identity iff every basis vector of S_m is orthogonal to v. Induction proves S_j is exactly the linear span of reachable prefix rows: linear maps distribute over linear combinations. Thus this test is equivalent to checking all Boolean assignments, not a probabilistic estimate or a claim of formal-polynomial equality for arbitrary circuits. Gaussian elimination on explicit matrices suffices. The linear-span approach is classical in white-box ABP identity testing; our application concerns exactly the Boolean evaluation domain and charged source-bound admission.

**Lemma 2 (synchronized closure).** For K field values f_1,...,f_K in the common order, any fixed Boolean error predicate e(f_1,...,f_K) has a chain of dimension D<=2^K(max(1,W))^K. Express e as its multilinear ANF over F_2. A monomial product of field values is realized by tensoring their rows, selected matrices and columns at each layer, using the same input bit; summing the at most 2^K terms uses direct sums. Constants use width one. This is an exact Boolean identity, including when different fields depend on the same variables. The number K depends only on the fixed source's local checker, not on N.

Local queries at t,j and t+1,j+/-1 fit this model. As in EDA-1, split into polynomially many in m carry/subcube cases for increment or decrement by one, coordinate interval guards, initial markers and input cells. On each case the shifted address maps fix, flip, or retain coordinate bits. No arbitrary dynamic substitution of a decoded head address is allowed. The physical head-marker representation in EDA-1 avoids that operation. Time-only fields are lifted by identity layers on the cell bits. A constant number of coordinate guards and shifts gives polynomially many cases even when the guessed order is not numerical bit order. Check each case separately after fixing its guarded coordinates. Empty cases are ignored only after checking inconsistency of fixed coordinates.

For an explicit certificate of bit length B, a conservative **ordinary sequential bit-time** implementation of all these checks costs

    V <= poly(m+log(B+2)) [(B+1)(D+1)^2 + (D+1)^4].

For each of the polynomially many in m cases/layers, construct dense tensor/block matrices entry by entry, scanning the original certificate if necessary to obtain each of the constant number of factors. This costs O((B+1)(D+1)^2) times polynomial index-handling overhead. Propagate bases by sequential vector-matrix products and elimination on at most 2D rows of length D. With row buffers, scans and rewinds, even a deliberately inefficient O((D+1)^4) bound suffices. More efficient tensor contractions are not needed for the claim. Explicit dimensions and syntax are checked before loops; malformed, overlength or timed-out guesses reject. No exponential scan of the address domain. This bound is conservative and not asserted optimal.

## 3. Semantic certificate, not a complete history

The following product abstraction enlarges the exact-value index class. For every time t, specify a subset S(t) of legal control states and, for every tape k, a subset R_k(t) of possible read symbols. For each cell j of tape k specify a set A_k(t,j) of possible pairs (symbol,head-marker), with a Boolean head-marker. All these sets are represented by their constant number of membership indicator fields. Every indicator is a chain of Section 2. We do not require the allowed pairs to be singleton sets, and we do not infer head uniqueness from the abstraction. Actual machine configurations are legal concrete configurations with one head per tape.

Impose these exact conditions:

1. The actual compact-source initial control and cell pairs belong to their corresponding sets. Every read-only input cell is initialized by its explicit coordinate rule.
2. At every legal time and cell, if (symbol,1) belongs to A_k(t,j), then symbol belongs to R_k(t).
3. For each t<H, for every state in S(t) and tuple of read symbols from the R_k(t), the next state prescribed by the fixed transition table belongs to S(t+1).
4. For each t<H and cell j, for all such state/read choices and all current allowed symbol-marker pairs at j and its adjacent cells on tape k, the next local symbol-marker pair prescribed by the transition table belongs to A_k(t+1,j). The next symbol uses the current marked-head write rule, preserving read-only symbols; the next marker is copied from the neighbor selected by the globally chosen move. Use virtual outside head markers zero, a sufficiently large finite coordinate interval, and require no head exit on allowed boundary updates (or equivalent checked edge rules). An absorbing halt preserves its tape state.
5. At H, every state in S(H) is accepting.

The conditions are stronger than needed in places: we check all finite local choices, even combinations not belonging to a reachable configuration. This is intentional; it is a sound overapproximation, not exact global correlation recovery. Every individual test is a fixed Boolean predicate of a constant number K of indicator bits at shifted or unshifted addresses. Explicitly enumerate the finitely many local alphabet/state choices; this is constant overhead for fixed M. Thus Lemmas 1-2 and the carry partition check the *entire* contract deterministically within V. No generic SAT or PIT subroutine is invoked.

**Theorem LSA-1.** Passing this checker implies genuine M acceptance; no fraudulent certificate can pass on a rejecting source.

Proof: At time zero the true configuration belongs to the product of the indicated sets. Assuming membership at t, the actual read symbols belong to the R_k(t) by condition 2 at the actual head locations. Conditions 3 and 4 therefore include all true next-state and next-cell pairs. Induction to H gives an accepting state. The same induction holds for any legal concrete configuration belonging to the product at any intermediate time and whose subsequent evolution is contained in the checked machine/coordinate model. This stronger property is used in Section 5. Exact singleton sets from an accepting computation satisfy the contract, but may need large width. Unknown work symbols can be left unconstrained whenever the closure proof does not require them. For example, a write-only output tape whose content and head cannot affect other components can be omitted in the fixed machine semantics; merely producing a hard table on it need not obstruct this checker. More generally all symbol possibilities may be retained if the head/boundary and global-control obligations still pass. This is genuine decision certification without requiring recovery of every physical bit.

## 4. One-slowdown conditional exclusion

For fixed rational bounds B<=N^b and W<=N^w (with fixed positive slack as required), set

    a = max(b+2K w, 4K w).

Then guessing the certificate and running the deterministic checker on the compact source costs N^(a+o(1)). Polynomial overhead in m and log B is subpower for fixed d. Under P=NP use gamma from the uniform unary-clock NP language: membership in that language is polynomial with a single fixed exponent gamma. Build the unary verifier clock in N^(a+slack) time; the original input is scanned once outside the inner computation. If a model-matched quasilinear SAT reduction is available, gamma can instead be the actual SAT exponent c (including the bit-length and uniform construction overhead). Consequently sound admission has explicit-input deterministic exponent at most max(1,gamma a)+o(1), with fixed slack.

Apply the original IHD fixed-prefix D_d diagonal to the resulting decider. If

    max(1, gamma max(b+2K w,4K w)) < d-1,

then the decider's own fixed prefix is eventually accepted by D_d, while the sound admission rejects and no passing certificate meets the bounds there at any sufficiently large length. Same verifier, same source and same clock. For D_3, subpolynomial B,W along an infinite sequence on every eventually accepting prefix would suffice to separate P and NP: first fix gamma and K, then choose small positive rational b,w and slack, then obtain the single verifier and its self-prefix. The subpolynomial property on that prefix would give infinitely many passing certificates. No uniform discovery is required.

This is a new restricted **one-block semantic** criterion. It avoids the earlier low-degree entropy term of EDA-1 and permits non-singleton invariants. It does not prove coverage for D_3, and no favorable c or new lower bound is assumed.

## 5. Hostile control: a decision-trivial computation still forces exact values in product abstractions

First an unconditional all-order matrix-width obstruction, strengthening the relevance of the OBDD expander construction to weighted programs on Boolean addresses.

Let G=(V,E) be a bounded-degree simple graph on m vertices, maximum degree Delta, with at least h*floor(m/2) edges crossing every balanced cut, for fixed h>0. Define

    f_G(z) = AND_{uv in E} (z_u OR z_v).

This is an O(m)-gate circuit for fixed Delta. For any order of its m variables, take the balanced prefix/suffix cut. Greedily select a crossing edge uv and remove every crossing edge incident to the closed neighborhood of u or v. At most 2 Delta (Delta+1) crossing edges are removed per selected edge. The selected edges form an induced matching of size

    r >= h*floor(m/2) / [2 Delta (Delta+1)].

Fix every nonendpoint variable to 1. Because the matching is induced, the restricted function is precisely a product of r independent ORs between the two halves. Its Boolean evaluation matrix, with assignments to the left as rows and assignments to the right as columns, is a Kronecker product (up to row/column permutation) of r copies of

    J = [[0,1],[1,1]].

J is invertible over F_2, indeed over every field. The matrix rank is 2^r; restriction selects a submatrix of the original evaluation matrix. For any matrix-chain representation of f_G in that order, the evaluation matrix across the cut factors as a matrix of reachable prefix rows times a matrix of suffix columns, and has rank at most the intermediate width. Hence for **every** order,

    W >= 2^r = 2^Omega(m).

This is not merely an OBDD state-count argument; arbitrary signed/field-weighted rows cannot evade the rank. Bounded-degree explicit expander families on m=l^2 vertices are standard: e.g. the Margulis–Gabber–Galil graph on Z_l^2, with degree eight counting multiplicity, edges from (x,y) to (x+2y,y), (x+2y+1,y), (x,y+2x), (x,y+2x+1) and inverses modulo l. The spectral gap gives uniform balanced edge expansion; deleting loops and parallel copies preserves positive expansion up to a constant, and avoids self-loop clauses. Uniform graph generation and evaluation of f_G take poly(m) bit time; no hard table search or arbitrary length advice.

**Corollary 5a (full value barrier).** Fix d>=3 and choose m=l^2 to be the largest square <=(d-2) floor(log_2 N). Then m=(d-2)log_2 N-O_d(sqrt(log N)). A fixed ordinary machine computes the length, generates the explicit table of f_G at that m, writes it to an addressed designated output tape, and rejects, in N^(max(1,d-2)+o(1)) time. It fits the N^(d-1) diagonal clock. On its eventually accepting fixed prefix of the output-preserving D_d, the output bit function at the padded final time and binary-aligned block of 2^m output cells is f_G. Restricting a matrix chain by fixing time and high address bits preserves width. Therefore exact full-value matrix-chain history coverage requires W>=N^(eta(d-2)-o(1)) for an absolute eta>0, even allowing the best variable order. As in EDA-1, this extraction is for an explicitly addressed output-preserving implementation; arbitrary scattered output recodings require a new transfer proof. It refutes universal subpolynomial full-value width coverage, not ordinary FCIC/RIDC (f_G is circuit-easy).

**Corollary 5b (semantic product barrier, for ordinary sources).** There is also a concrete fixed deterministic source M_d whose decision is always accept, but every product invariant of Section 3 with common-order matrix-chain indicator fields must have W>=N^(eta(d-2)-o(1)) for all sufficiently large lengths.

Construction: generate two copies of the same f_G table on two distinct readable work tapes in aligned blocks of 2^m consecutive cells, say cells [2^m,2^(m+1)-1]. Generate the copies by identical writes, with counters and other workspace on fixed auxiliary tapes. Rewind both heads to a position just before the data. Start a comparison phase: traverse the blocks synchronously, accepting after the entire block only if every paired symbol agrees, rejecting on any mismatch. Do not modify the stored data during comparison. Delimiters and a counter may control termination; modifying a single data bit changes neither. The source always accepts its genuine execution on any input of the selected length; time is N^(max(1,d-2)+o(1)) with ordinary multitape implementation, absorbed in H=O(N^d). The proof uses the actual physical tapes of this constructed source, not an unproved transfer of this particular layout through a universal simulator.

At the time t0 immediately before comparison, every data cell of both tapes has head marker 0. The product invariant contains the actual configuration. If on either tape at any data cell it also allows (1-f_G(z),0), changing exactly that single bit gives a legal alternative concrete configuration that belongs to the product at t0, with the same control, heads and other tape contents. From that configuration the deterministic comparison reaches absorbing rejection by H. But Section 3's stronger induction from any legal configuration in the product would require its final state to be in S(H), contrary to condition 5. Thus every data cell must allow its genuine (f_G(z),0) and exclude the opposite bit with marker zero. Restrict the indicator for (1,0) on one tape at t0 to the aligned address block. It is exactly f_G on the remaining m address bits. Lemma of the balanced cut gives the claimed lower bound.

This is a failure of the **semantic product abstraction itself**, not just exact output recovery. A relational invariant that couples the two tapes can evade the particular obstruction: equality of paired symbols suffices for the comparison phase without specifying each bit, provided the source-bound equality invariant is independently established during generation. The example does not prove an unrestricted relation-width lower bound. It does not show every D_d semantic scheme fails; the product counterexample is for the specified direct ordinary source. Transfer to D_d would require an implementation-preserving reduction of abstract configurations or an explicit diagonal variant with a retained comparison phase. Do not silently transfer.

## 6. A different barrier: independently ordered chains make generic exact checking coNP-complete

**Theorem.** Given two explicit constant-width deterministic read-once oblivious Boolean branching programs, possibly reading their shared input variables in different permutations, deciding whether their pointwise product is identically zero is coNP-complete in their compact explicit description length. Both component functions can be individually satisfiable.

Proof: Given 3-CNF F, replace each literal occurrence by its own new Boolean variable (sign handled in evaluation). Program A reads occurrence variables in clause order, checks satisfaction of each clause, and rejects permanently on the first failed clause. It needs at most three states per layer: permanently reject, current clause unsatisfied, current clause satisfied. At clause boundaries reset the current flag if the completed clause was true. A can be made satisfiable independently if every clause is nonempty, as in 3-SAT. Program B reads those same occurrence variables in original-variable group order. It checks that all copies in each group agree, retaining the first bit until the group ends. At most four states (reject, waiting, remembered zero, remembered one) suffice; the all-zero occurrence assignment passes B. Both programs have length equal to the number of occurrences with an explicitly encoded permutation, and can be constructed in polynomial time. A(x)B(x)=1 iff the occurrence assignment yields a consistent satisfying assignment for F. Therefore product identity is equivalent to UNSAT. The complement has a polynomial-length witness and both programs evaluate in polynomial time. The representation is also a special case of F_2 matrix chains (one-hot deterministic transitions). QED.

This is a generic conjunction/identity barrier, not a proof that every differently ordered history index is hard to check. It pinpoints why merely letting each field choose its own optimal order does not grant a uniform polynomial-time deterministic local-product checker unless P=NP. Under the very collapse hypothesis in IHD such a checker may exist with an uncontrolled exponent, which can reintroduce the inner slowdown. Common order is a genuine tractability constraint, not cosmetic. A promising intermediate notion is a bounded-width joint decomposition of the local product, with its encoding and deterministic validation charged; its universal coverage is unproved.

## 7. Finite reproducible controls

The analytical proofs above are load-bearing. I ran 2,400 deterministic-seeded small matrix-chain checks against exhaustive Boolean assignment evaluation, and eight matching-evaluation rank checks, all passing. Reproduce with Python 3 (no third-party dependencies):

~~~python
from itertools import product
from random import Random

rng = Random(20261210)

def rank_basis(rows):
    basis = {}
    for row in rows:
        while row:
            k = row.bit_length() - 1
            if k in basis:
                row ^= basis[k]
            else:
                basis[k] = row
                break
    return list(basis.values())

def mul(v, rows):
    y = 0
    for j, row in enumerate(rows):
        if v >> j & 1:
            y ^= row
    return y

def zero(a, layers, b):
    span = rank_basis([a])
    for A in layers:
        span = rank_basis(mul(v, M) for v in span for M in A)
    return all((v & b).bit_count() % 2 == 0 for v in span)

count = 0
for m in range(1, 7):
    for w in range(1, 5):
        for _ in range(100):
            a, b = rng.randrange(1 << w), rng.randrange(1 << w)
            layers = [[[rng.randrange(1 << w) for _ in range(w)]
                       for _ in range(2)] for _ in range(m)]
            vals = []
            for bits in product((0, 1), repeat=m):
                v = a
                for A, bit in zip(layers, bits):
                    v = mul(v, A[bit])
                vals.append((v & b).bit_count() % 2)
            assert zero(a, layers, b) == (not any(vals))
            count += 1
print("span cases", count)  # 2400

count = 0
for r in range(1, 9):
    rows = [sum(int((x | y) == (1 << r) - 1) << y
                for y in range(1 << r)) for x in range(1 << r)]
    assert len(rank_basis(rows)) == 1 << r
    count += 1
print("matching rank cases", count)  # 8
~~~

This is not a full simulator, proof assistant formalization, or empirical test of FCIC. It validates only the span recurrence and matching-rank finite cases.

## 8. Literature, audit and next exact obligation

- Raz and Shpilka, *Deterministic Polynomial Identity Testing in Non-Commutative Models* (2005), [paper](https://doi.org/10.1007/s00037-005-0188-8) and [author manuscript](https://www.cs.tau.ac.il/~shpilka/publications/RazShpilka_PIT.pdf). White-box ABP linear-span methods are classical.
- Forbes and Shpilka, *Quasipolynomial-time Identity Testing of Non-Commutative and Read-Once Oblivious Algebraic Branching Programs* (FOCS 2013), [ECCC TR12-115](https://eccc.weizmann.ac.il/report/2012/115/). The known-order black-box hitting set is not needed for the explicit white-box checker; do not import general PIT.
- Andrews et al., *On Closure Properties of Read-Once Oblivious Algebraic Branching Programs*, ITCS 2026, [open primary paper](https://doi.org/10.4230/LIPIcs.ITCS.2026.9), especially evaluation dimension and rank factorization, Theorem 12. They prove nonclosure results for formal polynomial operations, not a Boolean computation-history contraction. Our lower bound is directly on a Boolean evaluation matrix, so it applies to any F_2 matrix chain regardless of formal polynomial extensions.
- Bova and Slivovsky, *On Compiling Structured CNFs to OBDDs*, Theory Comput Syst 61 (2017), 637–655, [open paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6979531/), Lemma 18 and Theorem 19. Expander graph-CNF order obstructions are established; the induced matching rank calculation above is supplied for weighted Boolean-domain programs and the semantic product proof.
- Gabber and Galil, *Explicit constructions of linear-sized superconcentrators*, JCSS 22 (1981), 407–420; explicit graph construction and spectral bound also in Hoory, Linial and Wigderson, *Expander graphs and their applications*, Bull AMS 43 (2006), 439–561, [survey DOI](https://doi.org/10.1090/S0273-0979-06-01126-8), Construction 8.1 and Theorem 8.2.
- Cook, *Short propositional formulas represent nondeterministic computations*, IPL 26 (1988), 269–270, [paper](https://www.khoury.northeastern.edu/home/viola/classes/papers/Cook1988.pdf). The statement counts atom occurrences; use actual encoded bit length and uniform construction (or the safe fixed gamma unary-clock fallback). Parsed proof was retrieved; web screenshot of that mirror failed. Hennie and Stearns, [Two-tape simulation](https://doi.org/10.1145/321356.321362), provides the relevant quasilinear fixed-tape simulation.
- Grochow, *Polynomial Identity Testing and the Ideal Proof System* (2023), [arXiv:2306.02184](https://arxiv.org/abs/2306.02184). Generic Cook-Reckhow p-simulation of IPS for Boolean unsatisfiability is equivalent to PIT in NP. No such assumption or general polynomial proof-length guarantee used.

**Ledger:** exact deterministic verification of synchronized linear-span product invariants is proved; the single-slowdown exclusion is conditional on collapse; full-value common-order width coverage is unconditionally false on aligned hard-table prefixes; semantic independent-product coverage is unconditionally false for the explicit compare source; generic mixed-order product identity is coNP-complete. Space can be bounded conservatively by the charged checker time and explicit index; cumulative bit-memory and transfer costs are not claimed to satisfy a stronger simultaneous bound. No independent input entropy is inferred from the fixed-source time horizon. No cryptographic soundness, random errors, general circuit lower bound, ETH/SETH, or proof of barrier bypass.

**Next target:** a source-bound relational invariant with *shared variables* across local neighborhoods, permitting equality and affine correlations to remain symbolic (e.g. preserve two-tape equality without materializing either value). Require an explicit deterministic proof of each relational preservation identity, a checked common decomposition for the local join, and a subcritical bound for both representation and checker. The comparison counterexample gives a concrete test that every new semantic scheme must pass. A uniform width bound or effective-portfolio coverage on the actual admission-decider prefix still needs independent proof. The current exact checker cannot establish universal coverage and the argument does not close P versus NP.
