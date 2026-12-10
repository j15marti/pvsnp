# DDS-1 / HSS-1: degree–density obstruction and hierarchical semantic summaries

December 10, 2026, 21:24 UTC. Epsilon-contraction track, iteration 3. **Status:** exact scoped lower bound against flat local polynomial consequence compression; a sound fixed-two-block hierarchical alternative; an explicit structured family separating the two representations; conditional PACD coverage target, not P versus NP separation. No priority claim for Reed–Muller distance, resolution or polynomial reasoning.

## 1. Intake and model

Reviewed the latest [README](../../../README.md), [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [PACD-1](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [PMR-1](../06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), and our [SSC/SRC](2026-12-10_2021Z_shared_seed_and_refutation_cover.md) and [DSA-1](2026-12-10_discounted_separator_amplification.md). The new PMR note gives an actual ordinary-machine local tableau accessor and paired-monomial verification. SRC identifies deletion-only covers. Here we attack the intermediate alternative: compressing arbitrary local constraints into low-degree semantic consequences on shared boundary variables, rather than storing their witnesses or extracting a small UNSAT core. We then distinguish flat from recursively composable summaries. The technique is not an application of the unproved near-linear circuit composition premise of Murray–Williams [3].

N is original explicit input length, H=N^d, d fixed. Computations and verification use fixed finite-alphabet multitape machines, with all data reading and writing charged. Boundary variables A=(A_1,...,A_m), private variables w_j disjoint outside A; genuine region constraints F_j(x;A,w_j) are obtained from a trusted uniform source accessor. Let P_j be the projection of satisfying assignments of F_j onto A. For a group S of region labels, P_S=intersection_{j in S} P_j, by exact gluing. A semantic consequence f(A)=0 of S is valid iff f vanishes on P_S. This does not assume P_S is affine or efficiently decidable. Work over GF(2) in the square-free Boolean quotient.

## 2. DDS-1: exact degree/density threshold

**Lemma 1 (classical polynomial distance, proof included).** A nonzero Boolean polynomial f of degree at most r<=m has support size at least 2^(m-r). Write f=g+x_m h with deg(g)<=r and deg(h)<=r-1. If h=0, the support is twice that of g and induction applies (if r=m the bound is trivial). If h!=0, for every point with h=1 exactly one of the two extensions has f=1, so the support is at least that of h, hence at least 2^(m-r). The base m=0 is immediate. A product of r distinct coordinates attains the bound. This is the minimum distance of binary Reed–Muller codes [1,2].

**Theorem DDS-1A.** If each local region excludes at most delta of all boundary assignments (uniform measure), then any nonzero polynomial consequence of degree <=r of a group of at most K regions requires

    K delta >= 2^(-r).                                      (1)

More precisely the union of the K bad sets must have measure at least 2^(-r). Proof: support(f) is contained in the complement of P_S, which is the union of the bad sets. Apply Lemma 1 and the union bound. If (1) fails, every such summary is the zero polynomial. Consequently arbitrary downstream processing that relies solely on these zero equations, with no access to source constraints or other nontrivial facts, cannot refute the source. This does not require an assumption about proof length, number of summaries, or their circuit complexity.

The point is a necessary condition for the very existence of informative local summaries; compressing their representation, increasing their number, or arranging the same vacuous summaries in a DAG does not help. It complements the linear-size minimum core obstruction of SRC, which addresses deletion only, and the PMR construction, which allows high-degree monomial multiples and many virtual records. DDS is not a lower bound for general polynomial calculus, IPS, Frege, or unrestricted algorithms.

## 3. Tight hostile control with a compact source

Take m=floor(log_2 H), J=2^m. For every a in {0,1}^m there is one region forbidding exactly A=a, so P_a={0,1}^m minus {a}. Its long clause C_a is the disjunction of all mismatching literals. To obtain genuinely bounded-width regions, convert this OR to a chain of two-input OR gates with fresh private variables and constrain the output true using standard constant-width definitional clauses. Each region then has O(m) clauses and private bits, with labels of O(log H) bits. Satisfying projection is unchanged. Region generation from a binary address takes polylog(H) ordinary bit time (and O(N) if the input length must be scanned). Thus this is a uniform compactly generated UNSAT family, not an arbitrary externally supplied truth table. The full conjunction has Theta(H) regions, is UNSAT, and every proper subset of whole regions is SAT (choose the missing a). Each local bad set has density 1/J.

By DDS-1A a nonzero degree-r consequence of a flat group needs

    K >= 2^(m-r), equivalently K*2^r >= J.                   (2)

This is sharp: fix a prefix p of length r and group exactly those regions whose forbidden assignment extends p. Their bad sets cover precisely the prefix subcube. The indicator I_p(A)=product_{i<=r}(A_i if p_i=1 else (1+A_i)) is a degree-r consequence of that group. Using all 2^r prefixes yields inconsistent equations I_p=0, since their sum is 1. Hence the minimum possible group cap for a flat degree-r summary refutation is exactly 2^(m-r).

For fixed r, explicit generation of even one informative group needs Omega(H) region records in this family. If K=N^(k+o(1)), then the necessary condition becomes k + r/log_2 N >= d-o(1). To keep k=o(d) at fixed d and arbitrarily large N, the degree must scale at least (d-k)log_2 N-O(1). Thus allowing fixed-degree consequences after local grouping cannot establish subpower contraction universally. This says nothing about a semantic proof that never materializes those groups. Factored polynomials of logarithmic degree can be very short; degree is not an index-size or time lower bound.

## 4. Feature-rank formulation (exact criterion for the flat linear-combination method)

Let V_r be the vector space of square-free polynomials of degree <=r in m bits, dimension D=sum_{t=0}^r binom(m,t). For each allowed group S let L_S={f in V_r : f|_{P_S}=0}. Its annihilator is the span of the feature evaluation vectors (A^T)_{|T|<=r} for A in P_S. Let L=sum_S L_S. The precise linear-combination refutation criterion is

    1 in L  iff  there is no common feature vector y in intersection_S L_S^perp with y_empty=1.

Indeed such y is exactly a linear functional vanishing on L and assigning 1 to the constant polynomial. If 1 is outside L, extend a basis of L by 1 and define this functional. The converse follows by applying it to 1. If the criterion succeeds, at most D individual local consequences suffice: choose a basis of L from the union of the L_S, then express 1 in that basis. For r=1 this is the usual affine-hull relaxation; it is complete when every projected relation is affine (including empty relations). For general r the feature vector need not be the evaluation of a real Boolean assignment. Failure of the criterion may occur even on UNSAT, as in (2). At r=m every indicator of a bad boundary point belongs to some L_{single region}, so an UNSAT source has 1 in L by summing all point indicators. This last representation is exponential in m and is not a compression theorem.

This gives a finite-dimensional test for whether a proposed flat abstraction has enough information before trying to shrink its witness index. A PMR-style pairing can check cancellation in a chosen sum of rows; but local entailment must still be independently verified, for example by checking the entire relevant local assignment universally. A low feature rank or a small basis does not bound the local row description or verification cost.

## 5. HSS-1: hierarchical summaries with one shared index

**Theorem HSS-1A (soundness and fixed alternation).** Fix a source-bound CNF F with a trusted local clause accessor. Supply one common index I of a virtual proof DAG of R nodes. R is publicly bounded, with binary identifiers of O(log R) bits. Each node supplies a Boolean expression f_v over authentic source variables, a nonnegative integer rank with bit length bounded by the public node-label budget, and either:
* a legal list of authentic source clauses such that their conjunction implies f_v=0; or
* a list of children u of strictly smaller rank, with the implication (all f_u=0) => f_v=0.

The root must have literal expression 1. Fix an explicit grammar for expression encodings (e.g. bounded-fan-in Boolean circuits or factored Boolean formulas) and finite budgets for arity, record lengths and every decoder call. Check well-formedness of the entire selected record, labels, child IDs, rank decrease, and the relevant implication on a universally selected assignment to the union of variables appearing in the local data. Variable labels shared between child expressions and parents refer to the same bits; use a canonical sorted union and consistent assignment positions. Invalid syntax/timeouts reject, and malformed challenges are ignored only outside the prescribed public domain. Leaf clauses are read from the genuine source; no untrusted replacement topology or axiom is accepted.

The resulting admission has the form

    exists I forall (node v, local assignment z): V(x,I,v,z)=1.

It is sound: any assignment satisfying F makes every leaf zero; induction on strictly increasing ranks then makes every node zero, contradicting the literal root 1. No need to reconstruct a globally consistent assignment or to choose new witnesses depending on universal challenges. There is no alternation cost proportional to the DAG depth. The verifier is complete for any DAG meeting these syntax and resource budgets whose stated implications are true, not for every UNSAT instance at a small budget.

**Charged resources.** Let B be index bits, J_a the maximum total universal challenge length, Q_all the worst total time of retrieving one record and all required child records, G_all the actual cost of generating and reading all leaf clauses of a selected leaf, W the maximum explicit local expression/variable-label/assignment data length, E the time to sort/join labels and evaluate local expressions on the selected assignment (include parsing, checking ranks and root). Define

    V_total = O~(N+B+J_a+Q_all+G_all+W+E).
    a = max(1,b,j_a,q_all,g_all,w,e)

for the corresponding polynomial exponents. All quantities refer to one ordinary sequential branch including setup and timeout enforcement; if decoder reads the complete index repeatedly those scans are in Q_all. The certificate is guessed in B time, not produced by a free constructor. On a fixed local-write machine, space <=O(V_total) and cumulative memory CM<=O(V_total^2) as conservative same-execution upper envelopes; if B bits are resident over t charged steps then CM>=Bt. Explicit inter-tape copying and interface communication are charged to V_total, with one-way cut costs determined by the bits actually needed; this is not a claim of independent high-entropy transfers. The whole index is shared, not a separate witness per node. A circuit decoder or evaluator must include actual gate-list length and simulation cost in B,Q_all,E. Under NP=coNP, PACD's uniform unary-clock elimination yields a sound nondeterministic admission in N^(gamma a+o(1)) time; the simulated machine's space is bounded by that actual time and its CM by its square. There is no imposed small-space property beyond these envelopes.

The distinction from DSA-1 is that nested local computations are replaced by explicit semantic implications in a shared authenticated DAG; the local branch cost does not incur a separate hierarchy slowdown per level. This does not prove that small shared indexes exist, especially when the expressions involve a large number of variables or have complex generation.

## 6. Exact hierarchical escape on the hostile family

For the family in Section 3, use the complete binary prefix tree of depth m. Node p of length t represents f_p=I_p in factored form (a product of t literals as above). The root is I_empty=1. Children are p0 and p1, with smaller rank m-(t+1) than the parent's m-t. At a leaf a, the genuine clause C_a (or its bounded-width private OR-chain encoding) implies I_a=0. At each internal node,

    I_p = I_{p0} + I_{p1}

as a Boolean function, so if both children vanish, the parent vanishes. This checks the local semantic implication even without evaluating the identity symbolically. The root is therefore impossible on any satisfying assignment.

There are 2J-1 virtual nodes, yet one uniform decoder, given (t,p), outputs the node expression and both children in poly(m) time. The genuine source accessor returns the leaf OR-chain and its private labels in poly(m) time. There are O(m) local variables and O(m log H) local description bits. The decoder has fixed code; the source-specific index needs at most O(log H) bits of public clock metadata (indeed the index can be empty when derived directly from N,d). Universal challenges include all local assignments, not a sample. Internal checks never need to enumerate a subtree. All costs, including reading the original length and checking its clock, fit O~(N+poly(log H)) time and O~(N+poly(log H)) peak space. Hence a<=1+o(1) in the exponent accounting, independently of d, and CM<=N^(2+o(1)). No free source or large hardwired table is used.

There is also an exact depth obstruction for this restricted implication format. If a node's descendants contain K distinct authentic singleton-forbidding regions, its nonzero polynomial consequence of degree r has K>=2^(m-r), by soundness of the sub-DAG and Lemma 1. For fan-in at most k>=2, if each leaf uses just one region, height h from that node to its deepest leaf satisfies k^h>=K, so h>= (m-r)/log_2 k. The binary tree attains equality h=m-r at prefixes of length r. It realizes successive degree reductions without increasing alternations. This is a sharp mathematical explanation of why flattening the DAG into small explicit groups loses the gain. A sound rule deriving arbitrary semantic consequences without listing descendants is outside the flat model.

This is a real retained horizon-exponent improvement for this structured source family, not evidence of hardness of its decision problem (it is always UNSAT). In particular it cannot directly be substituted for the actual PACD universal simulator's co-source. It is compatible with the earlier hard-output controls because it proves a relational contradiction, never recovers a history.

## 7. Narrow conditional target and next experiment

For the actual PACD C_d, use the locally accessible constant-width tableau from PMR-1A as source clauses. A uniform HSS certificate format with shared decoder and

    a_J <= kappa*d*prod_{i<=J}(1-epsilon_i)+K_J,
    sum_i epsilon_i=infinity,  K_J independent of d

and vanishing missed density on accepted inputs along infinitely many lengths would yield NP != coNP: choose J with gamma*kappa*prod<1/2, then d sufficiently large for gamma*a_J<d-1; apply PACD-1B. A weaker direct sufficient condition is any such sound two-block certificate covering almost all accepted inputs infinitely often at exponent a=o(d) across unbounded fixed d. This is an implication, not a proof of the certificate-existence hypothesis.

The next experiment is to test an actual tableau *block projection* whose boundary includes head/state choices: determine whether the projection admits a small family of factored separator predicates with a uniform implication DAG, rather than first materializing all local witnesses or low-degree consequences. The exact DDS tradeoff is a hostile control: when bad boundary sets are very sparse, requiring all summaries to have fixed degree after shallow grouping provably fails. A successful hierarchy must retain semantics with succinct support descriptions and independently bounded assignment-check length. The mere existence of a full resolution tree does not ensure that its node-label function has a small circuit/index. Large configuration width, semantic formula generation, and proof-DAG index complexity remain open. No nonrelativization or nonalgebrization claim; no ETH/SETH or circuit-hardness conjecture used.

## 8. Executed finite control

Independent finite enumeration of all nonzero GF(2) polynomials in m=1,...,4 variables of degrees 0,...,min(m,2), using Gray-code coefficient updates: 2,249 polynomials; observed exact minimum weight 2^(m-r) in each class. Exhaustively checked 348,502 prefix-indicator evaluations over all assignments, prefixes and internal nodes for m=1,...,9; no discrepancies with I_p=I_p0+I_p1. These are finite checks, not substitutes for the proofs.

## References

1. D. E. Muller, "Application of Boolean algebra to switching circuit design and to error detection," Transactions of the IRE Professional Group on Electronic Computers EC-3(3), 6–12, 1954. https://doi.org/10.1109/IREPGELC.1954.6499441
2. I. S. Reed, "A class of multiple-error-correcting codes and the decoding scheme," Transactions of the IRE Professional Group on Information Theory 4(4), 38–49, 1954. https://doi.org/10.1109/TIT.1954.1057465
3. C. D. Murray and R. R. Williams, "Easiness Amplification and Uniform Circuit Lower Bounds," CCC 2017, Lemma 4 (a conditional near-linear circuit composition premise for space-bounded machines, not a general semantic compression theorem). https://doi.org/10.4230/LIPIcs.CCC.2017.8
4. T. J. Schaefer, "The complexity of satisfiability problems," STOC 1978, affine constraint class. https://doi.org/10.1145/800133.804350
5. PACD-1, PMR-1, SSC/SRC, DSA-1 and the semantic frontier, repository links in Section 1.

**Conclusion:** DDS-1 is an unconditional scoped obstruction with a matching flat grouping construction. HSS-1 proves sound shared hierarchical verification and demonstrates a strong retained improvement on a specific compact source, without implying general certificate coverage. P versus NP remains open; independent mathematical review pending.
