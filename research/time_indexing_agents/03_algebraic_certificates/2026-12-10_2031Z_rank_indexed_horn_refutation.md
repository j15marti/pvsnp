# HRI-1: rank-indexed relational Horn refutations and an explicit IPS representation separation

**December 10, 2026. Algebraic certificates track, iteration 2.** Unconditional scoped construction and representation lower bound; conditional admission application only. P versus NP remains open. This is a synthesis of classical Horn closure and polynomial calculus with charged succinct proof indexing, not a claim of priority for Horn SAT or polynomial calculus.

## 1. Intake and change of target

Read the current [README](../../../README.md), [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [CRF-1](../01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md), and [effective portfolio synthesis](../../indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md). The current README recognizes the co-nondeterministic source C_d and the single-slowdown CO-SACL frontier; the algebraic track previously had no committed directory. The prior coefficient-index rule for Boolean quotient polynomial calculus (PC) is valid, but source authentication, degree overflow and compact coverage needed specification.

Rather than assuming small ordinary IPS circuits or PIT derandomization, use a well-founded, local proof of a contradiction in a succinctly presented Horn fragment. It will give a concrete example of large compression *even when every source clause is indispensable*, and a general sound way to pass from a rank index to indexed degree-bounded PC. It will not prove that arbitrary co-source Cook-Levin instances have such proofs.

## 2. Model and rank-refutation theorem

The external source is a fixed, ordinary, deterministic multitape accessor G(z,i), on actual input z of N bits, that returns the ith clause (and the valid index range) of a specific CNF F_z, not a prover-selected formula. Let the variable and clause counts n,m be at most H^O(1), H=N^d for a fixed d. Metadata and their checks are charged. Assume maximum clause width w is fixed, and the accessor has charged time G, including source input access. Any claimed reduction from a source decision problem to F_z must separately be established, including exact source binding and access cost.

A Horn clause has the form U -> v, where U is a set of antecedent variables and v a consequent, or U -> false. Facts have U empty. Normalize duplicates and discard tautological clauses; all indices and widths are checked against G. A certificate consists of a terminal negative-clause index and a fixed-decoder representation A of the following fields for every variable v:

* mark M(v) in {0,1};
* if marked, integer rank r(v) in [1,n] and support-clause index i(v) in [1,m].

The decoder may return these fields bitwise, with O(log(n+m)) calls per field. Unmarked variables need not have usable ranks or support clauses. All dependencies, code not fixed, and terminal index are charged to the certificate length B; Q is the worst actual time of one decoder call on the full input, with a timeout. No random-access advice assumption is made.

**Theorem HRI-1A (unconditional).** There is an exact two-block test for existence of a rank refutation, with deterministic local branch time

    V = O((N+B+Q+G+1) poly(w,log(n+m+2)))

in a standard multitape model, including all scans, field reconstruction, and range checks. The universal address selects a variable (or the terminal/metadata check); the certificate is shared globally. The test is sound for UNSAT of the actual source CNF, even if it contains non-Horn clauses not used by the certificate. It is complete with an unrestricted representation budget when the source is Horn and unsatisfiable.

Proof. For each marked v check that G(z,i(v)) is the genuine Horn clause U -> v and every u in U is marked with r(u)<r(v). Check that the chosen terminal source clause is U -> false with every u marked. Ranks are bounded and strict, so induction on r shows every satisfying assignment of the entire source would set every marked variable to 1. The terminal clause rules out such an assignment. If the Horn formula is unsatisfiable, repeatedly add heads whose antecedents have been added, beginning with facts. Assign each added variable its first-addition position and the clause responsible. At most n variables are added. If no negative clause has all antecedents in this closure, the assignment setting exactly the closure to 1 satisfies every positive and negative Horn clause, contrary to UNSAT. Therefore some terminal clause is available. The explicit array uses O(n log(n+m+2)) bits plus the terminal index, and a sequential scanner suffices for decoding. This is the classical Horn least-model argument [1], repackaged for exact shared index admission. Each local branch accesses O(w) clauses/fields and can copy or rewind its tapes at the stated cost. Invalid indices cannot be turned into true source clauses. Soundness does not require reconstructing the whole least model. QED.

For arbitrary non-Horn sources the same test certifies only a contradictory Horn subtheory, so it is deliberately incomplete. All ranks and witnesses are fixed by the outer guess; choosing independent support witnesses after a universal challenge without a common well-founded structure would be a different certificate.

## 3. Exact algebraic translation, without general PIT

Use the ring R = F_2[x_1,...,x_n]/(x_i^2-x_i). A Horn clause U -> v is encoded by its falsification polynomial

    F_U,v = (product_{u in U} x_u)(1+x_v) = 0,

and a negative clause U -> false by F_U,false = product x_u = 0. The PC rules in R are addition and multiplication by one variable, using the Boolean reduction automatically [2]. They preserve zero on every Boolean solution.

For each marked variable v derive P_v=1+x_v. Let h=1+x_v for a positive clause, and h=1 for a negative clause. Given a current derived line

    R_T = (product_{u in T} x_u) h

and a previously proved P_a=1+x_a with a in T, construct

    L = P_a (product_{u in T\{a}} x_u) h

by single-variable multiplications and, when h=1+x_v, one addition of P to x_v P after the antecedent products. Then

    R_T + L = (product_{u in T\{a}} x_u) h.

Iterate over all antecedents. A positive clause yields P_v; the terminal negative clause yields 1. Every intermediate polynomial has degree at most w (where w counts the entire clause, including the head if present). O(w^2) elementary operations per used clause suffice. This constructs an ordinary Boolean quotient PC refutation from a valid rank certificate; it is the local unit-propagation case of classical PC simulations [2].

**Theorem HRI-1B (uniform indexed translation).** From a valid rank certificate construct a *virtual*, coefficient-indexed PC refutation of degree at most w with O(n^2 poly(w)) slots, whose rule metadata and individual coefficients are computable in time O((N+B+Q+G+1) poly(w,log(n+m+2))) for fixed w. The translated index may retain A and fixed translation code; it need not materialize the virtual proof or its coefficient table.

Proof. Order virtual blocks lexicographically by (rank,variable), with a fixed O(w^2)-length block at every pair (r,v). Block (r,v) is active iff M(v)=1 and r(v)=r. Its input axiom is obtained from G(z,i(v)). Each required antecedent unit is at the earlier block indexed by (r(u),u), in a fixed designated final slot. Use the elimination identity above, allocating a constant number (for fixed w) of micro-slots and padding as needed. Inactive blocks and unused slots can be filled with the zero polynomial: a global initial block introduces any genuine source axiom (e.g., the specified terminal clause) and its sum with itself, and zero can be reused as 0+0. If the active final unit must occupy the last slot, it can be copied by adding this zero. The terminal block is after all other blocks and derives 1. The clause accessor is called directly, not replaced by an unverified description. All antecedent rank queries, range checks, rule metadata and micro-polynomial coefficients are computed by O(poly(w)) lookups and bounded-size local symbolic operations on variable IDs of logarithmic length. Rank comparisons ensure strict backward references. For fixed w, even explicit expansion of a micro-polynomial (at most 2^w possible monomials on its local variables) is a constant-factor cost. The virtual proof-line address has O(log(n+m+2)+log(w+1)) bits. The construction is uniform and does not sort or enumerate the n^2 slots in order to answer a query. QED.

A separate general coefficient checker for degree-D quotient PC encodes a monomial as a canonical sorted list S of at most D distinct variable IDs (D+1 for overflow checks). Coefficients outside the declared degree bound are zero. For variable multiplication,

    [x_S](x_i P) = 0                           if i not in S,
    [x_S](x_i P) = [x_S]P + [x_(S\{i})]P       if i in S.

The addition rule is coefficientwise XOR. Universal checks must include degree D+1 in multiplication steps, to exclude a silently truncated high-degree result; check actual source axiom coefficients, correct line order, and final coefficients of 1 as well. For constant D and source width, each check is bounded by polylog address work and a constant number of decoded coefficients. No general formal PIT is invoked. Induction in the unique square-free monomial basis proves soundness. If D grows, its address length D log n and all local computations must be charged; this is not a free unrestricted-degree verifier. The rank construction supplies explicit completeness only in its Horn fragment.

## 4. A genuine representation separation: all axioms indispensable, but the index is tiny

**Theorem HRI-1C (unconditional).** For each h>=1, the source Horn chain

    x_1, (not x_i or x_(i+1)) for 1<=i<h, not x_h

has an O(polylog h)-bit rank/PC index with O(polylog h) ordinary multitape lookup time when specified by h in binary, but every ordinary bounded-fan-in (fan-in at most two) explicit IPS certificate for this clause encoding has at least h internal gates. The lower bound includes general, nonlinear placeholder IPS, not just Hilbert-like IPS.

Proof of indexed upper bound. Set M(v)=1, r(v)=v, i(1)=the first fact, i(v)=the immediately preceding implication for v>1, and choose the final negative unit as terminal. All fields are arithmetic on binary IDs and h; a fixed program describes them, with polylogarithmic clock, and can alternatively be encoded by an ordinary polynomial-in-log(h) circuit. The trusted source generator is the explicit chain rule, not a certificate-supplied replacement formula. For this chain use an even simpler indexed degree-two PC proof with O(h) slots: from P_i=1+x_i and F_i=x_i(1+x_(i+1)), derive x_(i+1) P_i, add P_i, then add F_i to obtain P_(i+1). At the end add the unit polynomial x_h to P_h. Every line and rule is recovered by division by a fixed block length, and coefficients by comparison of a constant number of variable IDs. This yields a polylog index and local query time without expanding h lines. The verifier can in fact recognize this fixed template directly by arithmetic, although the general rank verifier uses two quantifier blocks.

Proof of explicit IPS lower bound. The chain is minimally unsatisfiable: dropping the first fact permits all zeros, dropping the last negative unit permits all ones, and dropping the ith implication permits the assignment that is one through i and zero thereafter. More generally, for *any* minimally unsatisfiable CNF with m clauses, choose Boolean assignment a_i satisfying all clauses except clause i. Let F_i be the usual falsification polynomials, so F_i(a_i)=1 and F_j(a_i)=0 for j!=i. Boolean axiom polynomials vanish at a_i. Any IPS polynomial C(x,y,z) satisfies C(x,0,0)=0 and C(x,F(x),x^2-x)=1 as formal identities [3]. At a_i these conditions imply

    C(a_i,0,0)=0,  C(a_i,e_i,0)=1.

Hence C depends on each of the m distinct clause-placeholder inputs y_i. This elementary dependence argument holds even if identities are only required on Boolean inputs. A binary-fan-in circuit with one output and m distinct required input leaves needs at least m-1 internal gates: the connected output cone has at least m+g vertices and at least m+g-1 edges, but at most 2g incoming edges to internal gates. Therefore g>=m-1. The chain has m=h+1, so g>=h. QED.

This is not a new IPS circuit lower bound of superlinear size in the *expanded* formula length, and does not apply if the original axiom system is replaced, if gates have unbounded fan-in, or if the verifier supports virtual indexed gates rather than an explicit circuit. The point is the exponential separation on the binary h scale, or h=N^d vs polylog N on a fixed-polynomial source scale, between two representation formats for the *same source-bound contradiction*. No lower bound on all refutation systems follows. In particular the chain is easy to refute directly, and its source decision is trivial.

Finite executable control: exhaustively checked n=1,...,10; every assignment was tested for clause violations and every deleted clause had a satisfying witness. Checked 16,388 instances of the step identity on Boolean assignments, with no discrepancy. This is a sanity check, not evidence for general asymptotic coverage.

## 5. Resource ledger and connection to PACD/SACL

For the rank verifier, write B=N^(b+o(1)), Q=N^(q+o(1)), G=N^(g+o(1)) and a=max(1,b,q,g), with fixed w and fixed d. All fixed decoder and accessor descriptions are charged if not part of the fixed verification machine. The existential certificate is supplied by guessing, not obtained free through deterministic preprocessing. A full deterministic branch takes N^(a+o(1)); space including resident input copies/index and work tapes is O(N^(a+o(1))) for the explicit sequential implementation. Cumulative visited footprint CM is at most N^(2a+o(1)) in the baseline-one model, and a resident charged B-bit index held for R steps costs at least BR under the repository convention. Local field payloads are O(w log(n+m+2)) bits, but this is NOT the total computational information-transfer cost: scans, copied advice and all decoder/accessor work are included in V. Standard fixed-tape time-to-circuit simulation gives gate size O(V log V) [4] for the branch evaluator; no simultaneous independent low-space bound is assumed. Explicit forward closure may take expanded-size work and is not claimed to construct a subcritical index.

Under NP=coNP, using the uniform unary-clock slowdown gamma of PACD, a sound co-source reduction to this source system plus rank admission would have nondeterministic time exponent gamma*a. Thus if an actual co-source C_d admits a locally accessible UNSAT-preserving reduction and such rank certificates covering all but a vanishing fraction of accepted inputs at infinitely many lengths, with gamma*a<d-1, the existing PACD cylinder theorem contradicts collapse. This is a conditional specialization of CO-SACL, not a proof of its premises. On the deterministic D_d track under P=NP, two-block admission has exponent gamma^2*a; the chain subclass itself has no diagonal coverage guarantee.

For the chain specified by h=N^d, even constructing and reading the binary h description costs polylog N after any charged input scan. Thus the constructive index has b=q=0 at exponent scale on the compact source, except when the chosen decoder explicitly scans the original N-bit input, in which case charge q>=1. Source binding is genuine for this specific family. If the formula were provided explicitly, rather than by a trusted generator, reading its actual N_input bits must be charged; do not exchange those input scales.

## 6. Failed transfer attempts and remaining blocker

1. The explicit IPS input-dependence lower bound cannot be used as a superpolynomial SAT lower bound. Indeed the same source has an exceptionally small virtual PC proof. Nor does a compact virtual proof yield an equally small ordinary IPS circuit with all m independent placeholders.
2. The rank argument cannot refute arbitrary non-Horn Cook-Levin encodings. For example, the 2-CNF containing the four clauses (x or y), (x or not y), (not x or y), (not x or not y) is unsatisfiable but its Horn subtheory is satisfiable at x=y=0. Thus no rank refutation of this form can cover every unsatisfiable formula without a new source reduction or new inference rules. Adding arbitrary extension axioms would require separate conservative/source-bound justification.
3. A deterministic circuit may be encoded by dual-rail Horn rules, one for each input pattern of a fixed-fan-in gate; the unique derivable rail at each gate is its actual value. A refutation with output rail as negative target is then a proof of a deterministic output, not a certificate of nonexistence of an accepting nondeterministic branch. The co-source needs the latter. Encoding all branches explicitly would generally cost exponential size in H, and no compact shared rank construction is known.
4. General IPS formal identities still entail PIT; the coefficient-indexed verifier above is a different representation with an explicit degree/metadata contract. The Grochow equivalence between deterministic Cook-Reckhow p-simulation of IPS and PIT in NP [5] cautions against assuming a generic deterministic IPS admission shortcut. Known PC degree lower bounds [6] likewise cannot be bypassed merely by compressing coefficients while retaining a fixed degree bound.
5. A template that covers the chain only does not overcome EPD's effective-portfolio obstruction. Adding a sound recognizer for this subclass changes no general coverage theorem. No nonrelativizing or nonalgebrizing closure follows.

**Next experiment:** extend the rank index to source-bound *relational* rules whose states are signed gate equalities or polynomial identities instead of actual true gate values. Demand a well-founded rank order and bounded local arity, then test whether substitution/composition compresses those ranks without recovering the dual-rail value table. Explicitly seek a compact refutation of the PACD co-source for all branches, rather than one rejecting branch; this is the unresolved coverage step. A useful hostile control is an unsatisfiable non-Horn source whose Horn closure is satisfiable, as above. No retained epsilon theorem for arbitrary nonlinear histories has been established.

## References

[1] W. F. Dowling, J. H. Gallier, Linear-time algorithms for testing the satisfiability of propositional Horn formulae. J. Logic Programming 1(3), 267-284 (1984). https://doi.org/10.1016/0743-1066(84)90014-1

[2] M. Clegg, J. Edmonds, R. Impagliazzo, Using the Groebner basis algorithm to find proofs of unsatisfiability. STOC 1996, 174-183. https://doi.org/10.1145/237814.237860

[3] J. A. Grochow, T. Pitassi, Circuit complexity, proof complexity, and polynomial identity testing: the ideal proof system. JACM (2018). https://arxiv.org/abs/1404.3820

[4] N. Pippenger, M. J. Fischer, Relations among complexity measures. JACM 26 (1979), 361-381. https://doi.org/10.1145/322123.322138

[5] J. A. Grochow, Polynomial Identity Testing and the Ideal Proof System: PIT is in NP if and only if IPS can be p-simulated by a Cook-Reckhow proof system (2023). https://arxiv.org/abs/2306.02184

[6] M. Alekhnovich, A. Razborov, Lower Bounds for Polynomial Calculus: Nonbinomial Case (2003). https://m.mathnet.ru/php/archive.phtml?jrnid=tm&option_lang=eng&paperid=403&wshow=paper

**Status:** HRI-1A/B/C are proved for the stated formats, with an elementary proof and finite sanity check; independent review pending. The PACD/CO-SACL implication is conditional. No global contraction, full co-source reduction, unrestricted proof-system lower bound, or P versus NP separation is claimed.
