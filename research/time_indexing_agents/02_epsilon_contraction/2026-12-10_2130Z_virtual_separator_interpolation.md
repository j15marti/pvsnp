# VSI-1: virtual semantic separators, nondeterministic hard tables, and an interpolation bottleneck

**December 10, 2026, 21:30 UTC. Epsilon-contraction track.** Status: a new conditional obstruction to a precisely specified shared-interface compression format, including arbitrary polynomially many virtual local summaries and a robust version. No unrestricted refutation lower bound, no separation, no priority claim for interpolation or counting arguments.

## 1. Intake and target

Reviewed the [current README](../../../README.md) (blob c325dd6fb86699a06ab3e7ac1dacaf35737d9a72), [time-indexing scalability](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842), [PACD](../06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [PMR](../06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [DSA](2026-12-10_discounted_separator_amplification.md), [SSC/SRC](2026-12-10_2021Z_shared_seed_and_refutation_cover.md), and [DDS/HSS](2026-12-10_2124Z_degree_density_and_hierarchical_summary.md).

HSS demonstrated that hierarchical relational proof nodes can have a shared succinct decoder even when all raw source clauses are indispensable. Does the same approach always work if each child is compressed independently to relations on a shared boundary? This note proves a negative conditional result even when the summaries are arbitrary Boolean predicates, not merely low-degree polynomials. It addresses the co-source under NP=coNP, rather than requiring P=NP as in the previous hard-output obstruction. No full computation history or output truth table need be recovered. The mechanism is a restricted semantic interpolation bottleneck, related to feasible interpolation [1,2], not a theorem that arbitrary proof systems admit feasible interpolation.

## 2. A robust hard function in NE intersect coNE under NP=coNP

Use ordinary fixed finite-tape, finite-alphabet Turing machines. Let NSIZE(s) mean Boolean functions represented by bounded-fan-in Boolean circuits of at most s gates, with existential auxiliary Boolean inputs. A circuit accepts x iff at least one auxiliary assignment makes its output 1. Unused auxiliary variables can be removed and used ones canonically renamed; at most 2s+1 are needed (including a possible output wire). Gate-list descriptions have length O(s log(s+m+2)+log(m+2)) for m ordinary input bits, so there are at most 2^{O(s log(s+m+2))} functions represented when s>=m. Constants are allowed and charged by the same convention.

**Lemma VSI-1A.** Assume NP=coNP. There exist a fixed language f in NE intersect coNE, a constant K>=1, and an absolute c0>0 such that both f_m and its complement have Hamming distance greater than 2^m/4 from every function in NSIZE(floor(c0*2^m/m)), for all sufficiently large m. Fixed ordinary nondeterministic machines for the two polarities run in time at most 2^{Km} (with sufficiently large K absorbing constants).

Proof. Set L=2^m. Count all nondeterministic circuits of size s=floor(c0 L/m) and their Boolean complements. Their number is <=2^{C c0 L+o(L)} for an absolute C. A Hamming ball of radius floor(L/4) about any truth table contains <=2^{h2(1/4)L} strings, where h2 is binary entropy (h2(1/4)<1). Choose a sufficiently small positive rational c0 with C c0+h2(1/4)<1. Then these balls do not cover {0,1}^L for all large m. Select the lexicographically first uncovered table T_m; use a fixed default for exceptional small m.

Here is the uniformity step. On an explicit length-L table, with L also represented in unary if necessary, testing whether a guessed circuit is within distance L/4 is a deterministic polynomial-time computation with an NP oracle: for each of the L ordinary inputs query existence of an auxiliary assignment, then count disagreements. Test both signs. Existence of a close circuit is therefore in NP^NP, and the hard-table predicate in coNP^NP. The predicate that T is hard and no lexicographically smaller length-L table is hard belongs to a fixed finite level of PH (quantification over polynomially long explicit tables and circuits). The language of triples (1^L,m,i) for which the canonical hard table has bit i equal to 1 is likewise in PH: existentially guess T, check its canonical status and the bit. Its complement is in PH as well. Handle lengths with no uncovered table by a fixed explicit default, or hardwire the finitely many exceptions. Since NP=coNP collapses PH to NP, both of these fixed padded languages have ordinary nondeterministic polynomial-time deciders. On input a of length m, generate 1^{2^m}, interpret a as i, and apply the appropriate decider. This takes 2^{O(m)} nondeterministic time with a fixed exponent for each polarity. Counting gives the claimed distance. QED.

This is a padded counting/canonical-selection argument in the spirit of Kannan [3]. Unlike IHD's deterministic E hard-table lemma, it uses NP=coNP alone, counts nondeterministic circuits, and only promises membership in NE intersect coNE. It does NOT assert that NP=coNP implies E has this hard language. Counting alone does not put the canonical table in either nondeterministic exponential-time polarity without the collapse.

## 3. Compact split UNSAT source

For fixed integer r>=1 and original input length N, let m=r floor(log_2 N). Under the collapse assumption, take the machines from Lemma VSI-1A, and create two independently source-bound bounded-computation CNFs

    F_+(A,Y), F_-(A,Z),

where the only common variables are the m boundary bits A, and all tableau/private choice variables Y and Z are disjoint. The first is satisfiable given A=a iff f_m(a)=1; the second iff f_m(a)=0. Their conjunction is UNSAT for every N. One can construct these as ordinary nondeterministic tableau encodings with a padded clock H=N^d, where choose fixed d>=Kr+2. Conversely for all sufficiently large d choose r=floor((d-2)/K), so r=Theta(d) with K independent of d.

The uniform clause accessor needs no explicit table of f. It uses the fixed machine descriptions, symbolic boundary inputs, blank initialization, constant-arity state, choice and head-marker constraints, and canonical time/cell coordinates. Exactly the local-tableau argument of PMR applies to each of the two machines, with boundary input a variable A_j instead of a fixed source bit. Use an O(H+N)-cell interval, absorbing accept/reject states, and independent private label namespaces. The number of sites is O((H+N)^2); clause labels have O(log(N+H)) bits for fixed d. Each requested clause is generated in polylog(N+H) bit time after obtaining N (an ordinary scan of the padding input costs O(N)). Thus the source has a fixed uniform compact specification at the original N scale and constant-width clauses. No hard truth table, accepting witness, or auxiliary machine description depending on N is supplied free. The machines may depend on the collapse assumption, but once chosen they are fixed over all lengths and all d. The source always rejects the conjunction; its decision problem is trivial. This is a hostile control for a compression FORMAT, not a hardness claim for the decision function.

## 4. Virtual separator format and exact extraction theorem

Define a **cut-respecting summary certificate** for a split CNF F_+(A,Y) AND F_-(A,Z) as follows. One shared index I of B bits specifies, through a fixed deterministic clocked ordinary decoder, families of Boolean predicates

    P_i(A), i in [J_+];     R_j(A), j in [J_-].

All predicates are over the common boundary only. They need not have any fixed degree or be explicitly materialized. The number of virtual records can be polynomial in H (with a fixed exponent); more generally allow any legal address length charged within the branch budget. The decoder receives the same original padded source and I, the family flag, legal index and A. It returns the predicate value in at most Q charged steps, including address validation, input/advice access and all evaluation. The finite family bounds must be obtainable and checked within this cost; unused addresses are harmless and invalid computations cannot be used to claim validity.

Exact cut soundness means

    F_+ implies P_i(A)=1 for every i,
    F_- implies R_j(A)=1 for every j,
    no A satisfies all P_i and all R_j.

These are semantic conditions, stronger than merely having a sound proof of the whole conjunction. They apply even if proving individual conditions requires arbitrary auxiliary derivations. Write P(A)=AND_i P_i(A), R(A)=AND_j R_j(A). For the complementary source of Section 3, f(A)=1 implies P(A)=1, and f(A)=0 implies R(A)=1. Disjointness then implies P=f and R=not f. No uniqueness of private witnesses is used.

**Theorem VSI-1B (virtual-interpolant barrier).** Under NP=coNP, for the compact split sources above, any exact cut-respecting summary certificate obeys

    max(1,b,q,j_addr) >= r

if B<=N^{b+o(1)}, Q<=N^{q+o(1)}, and the maximum legal address length is <=N^{j_addr+o(1)}. For polynomially many virtual records j_addr=0. This holds even if certificate discovery and the total number of virtual records are not restricted by a subpower bound and even if the two local entailments are established by a stronger independent proof system.

Proof. Fix a valid index for a length N. Hardwire the source, I, and size/clock metadata into a nonuniform simulation; equivalently provide them as fixed bits of the input tape. On an m-bit boundary a, nondeterministically guess a legal i, evaluate P_i(a), and accept iff it returns 0. This machine accepts exactly not P=not f. It never enumerates the virtual family. The branch clock is T=O~(N+B+Q+address length), with the fixed ordinary decoder and a charged nondeterministic guess. Its nondeterministic choices can be supplied on a sequential choice tape of length O(T), each ordinary step consuming at most O(1) choice bits. Then the deterministic fixed-tape simulation has time O(T) with fixed padding and a clock. The Pippenger–Fischer time-to-circuit simulation [4] gives a circuit of O(T log T) gates on the ordinary input, fixed source and index bits, and choice bits. Existentially quantify the latter and hardwire the former constants to obtain an ordinary nondeterministic circuit on m bits. If constants or choice-tape initialization have extra cost, O(N+B+T) already accounts for them. The gate bound is N^{max(1,b,q,j_addr)+o(1)}. Lemma VSI-1A excludes even an exact circuit of size at most c0*2^m/m = N^{r-o(1)}. Thus any strict smaller exponent is impossible for all sufficiently large N. QED.

This is stronger than just charging the cost of materializing a complete boundary truth table. The family may be exponentially large in its address length, be evaluated lazily, and have a highly shared hierarchical description. An existential selection of one failed virtual predicate extracts a nondeterministic interpolant of the complement, so no collapse slowdown is paid in the extraction. For the analogous deterministic circuit lower bound alone, one would instead need a deterministic search over records or a collapse conversion. This is why the choice of nondeterministic hardness in VSI-1A matters.

For r=Theta(d), a universal separator-first subpower theorem for all such compact sources would contradict NP=coNP. In particular it cannot be obtained merely by composing HSS implications independently within each half and retaining a common decoder of exponent o(d). This is a conditional obstruction and a narrowed sufficient separation hypothesis, not proof that such a universal theorem holds.

## 5. Robust version: approximate local summaries

The previous extraction survives approximate compression if the approximation errors are sufficiently small on the uniform boundary distribution, even without pointwise entailment. Fix one index and define alpha=Pr[f=1 AND P=0], beta=Pr[f=0 AND R=0], chi=Pr[P=1 AND R=1]. If alpha+beta+chi <=1/4, then

    Pr[P differs from f] <= alpha+beta+chi <=1/4.

Proof: false negatives of P have mass alpha. A false positive of P lies in f=0,P=1. If R=0 its mass is at most beta; otherwise it lies in the overlap of mass chi. This gives the bound. Consequently the nondeterministic decoder for not P approximates not f within distance L/4, contrary to VSI-1A whenever max(1,b,q,j_addr)<r. No gap amplification, PCP premise, or randomness is required in this extraction; it is a static inequality about the three errors of the whole aggregate predicates. Local per-record error bounds do not automatically imply the required aggregate alpha,beta bounds. An approximate certificate with these errors is not by itself a sound UNSAT admission. Thus the robust obstruction is not a claim about the soundness of arbitrary randomized proof systems.

## 6. What escapes and why it matters

* Cut-respecting summaries are forced to distinguish the two projected witness relations. A mixed proof may mention private variables from both sides in the same intermediate fact and prove inconsistency without ever producing these aggregates. VSI-1B does NOT extract an interpolant from such an unrestricted proof. In particular, no general feasible interpolation claim for Frege, IPS, or the full HSS format is made. The original easy contradiction f(a) AND not f(a) may be susceptible to a short relational proof of shared algorithmic consistency. Such a proof need not contain any efficient predictor for f.
* The theorem uses a chosen forced cut, not every possible decomposition of the source. It does not establish that a PACD diagonal machine's actual tableau must encounter such a cut, or that these structured UNSAT sources form a missed cylinder for all semantic admissions. The same source can have a constant decision circuit. Embedding the two computations into a universal simulator would still require proving a mandatory cut; an optional embedding is insufficient.
* Exact soundness does not require computing the full internal histories. The new obstruction therefore shows that simply dropping output fields from IHD does not automatically rescue a **separator-first** relational contraction. An interface that forgets private variables can still force a hard Boolean function of the remaining boundary.
* Murray–Williams easiness amplification [5] is a genuine conditional composition result for circuits and specified space bounds; it does not yield the hypothesis needed here. A circuit lower bound for the extracted interpolant also does not transfer to a lower bound for an arbitrary SAT algorithm.

## 7. Resource ledger and next experiment

Index acquisition is existential; no deterministic fast constructor is claimed. The guessed source-bound summary index occupies B bits, plus actual data used by the decoder. For one extraction branch all source parsing, advice scans, copying, address guessing and evaluation fit the stated T; if an explicit communication protocol is used, transmitted data count in T (or in its explicitly simulated cost). Nonuniform hardwiring is used only for lower-bound extraction, not as an uncharged resource in the original verifier. Fixed local-write implementation has peak charged footprint <=O(T+N+B) and CM<=O(T(T+N+B)); if B bits remain resident for t transitions, their cumulative contribution is at least Bt under the repository convention. No independent high-entropy input transfer or simultaneous unrestricted space/CM lower bound follows from the circuit lower bound. Actual proof-admission cost for verifying the three conditions may be larger than Q; this theorem only lower-bounds the shared interface representation and evaluation.

Next: design a mixed-variable HSS/PMR proof of consistency between two ordinary bounded computations that never exports either side's projected acceptance relation. Test synchronized transition invariants first for identical deterministic subroutines with contradictory final tests; then investigate the substantially harder complementary nondeterministic machines from the actual canonical-table selection. A successful retained-epsilon step must preserve global source soundness without committing to a locally complete interpolant. PACD still needs vanishing missed coverage with charged a=o(d) on its own co-source. No such coverage theorem, nonrelativizing closure, or P versus NP separation is established.

## References

1. J. Krajicek, Interpolation theorems, lower bounds for proof systems, and independence results for bounded arithmetic. JSL 62 (1997), 457–486. https://doi.org/10.2307/2275541
2. J. Krajicek, Interpolation by a game, ECCC TR97-015. https://eccc.weizmann.ac.il/report/1997/015/
3. R. Kannan, Circuit-size lower bounds and non-reducibility to sparse sets. Information and Control 55 (1982), 40–56. Primary author report: https://hdl.handle.net/1721.1/149016
4. N. Pippenger and M. J. Fischer, Relations among complexity measures. JACM 26 (1979), 361–381. https://doi.org/10.1145/322123.322138
5. C. D. Murray and R. R. Williams, Easiness Amplification and Uniform Circuit Lower Bounds. CCC 2017. https://doi.org/10.4230/LIPIcs.CCC.2017.8
6. Repository manuscripts and agent notes linked in Section 1.

**Status:** conditional hard-table lemma under NP=coNP; exact and robust virtual-interpolant extraction proved for the specified cut-respecting model; no unrestricted semantic proof lower bound; independent mathematical review pending.
