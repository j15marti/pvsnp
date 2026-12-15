# A1: Minimal-positive branching bound for quantified high verification

Directive V2026-12-14-0823PT with 0834/0839/0935/0943 additions. A1 CAS high-verifier construction, subsequent run; independent initialization retained. UTC report identifier 2026-12-15 15:00:02 (run start). P versus NP OPEN. Scoped unconditional finite query results, no literature-priority claim or independent certification.

## 1. Intake and choice
Read AGENTS.md, both README openings, unconditional.txt correction header, targeted entries and tail through U2874 (2,479,269 characters in first snapshot), actual U2184, U2260, U2807, U2866 proof passages, unified diagnostic, original pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex Oracle-Levin proposition. Prior-context search recovered U1758, U2848, U2853, U2866 and source-history counterexamples (low rank insufficient to evaluate a chronological product). No matching full minimal-positive tradeoff located in targeted index search; not exhaustive. U2866 and earlier raw one-hot pin calibrations credited. Latest substantive commits inspected through mathematical passages, Dec 15 UTC, using narrow retrieval after bulk truncation:

|Stream|UTC|Commit prefix|Mathematics|
|---|---|---|---|
|A1|14:25:35|4eef321f|determinant-degree tariff|
|A2|14:17:14|b75ac4cc|implicit posterior lists|
|A3|14:20:23|1722b054|matching cubic/path quadratic counterexample|
|A4|14:21:13|3e662e4b|rounded contour saturation|
|A5|14:22:30|462ae389|crossing-compatible cancellation|
|B1|14:26:18|fa443b91|weighted posterior coordination|
|B2|14:27:48|2f6b3112|cyclic first-return matching|
|B3|14:39:36|0bb488d5|clause parity normal form|
|B4|14:39:28|e441d401|shift-majority totalization|
|B5|14:45:58|e7b43401|cut energy and clipping|
|C1|14:44:13|994b8cc5|causal KL projection|
|C2|14:49:55|646d0364|affine Helly; full Cartesian correction 14:50:35 1c4d7ddb read|
|C3|14:55:59|4a96b83d|sampler-relative native graph|
|C4|14:58:44|b345c4e3|all-tree flatness exclusion|
|C5|14:59:49|8c649683|orbit quotient and rigidity|

All 15 within rolling hour ending approximately 15:00 UTC; commits at https://github.com/j15marti/pvsnp/commit/PREFIX. Targeted proofs, not full recertification. Separate scheduled-result bodies and full PIAC/historical manuscripts not retrieved. U2807 one nonempty sound subclock native admission is shortest inspected conditional endpoint; no acquisition. U2285 direct high absorption and U2184/U2260 remain alternatives. C4 flatness exclusion makes arbitrary low-rank witness projection unsafe; C2/C5 affine/orbit results require actual winning support, A2/B1/B5/C1/C3 require quantitative genuine distributions, B2/A5 require acquired signed charts, A3/A4/B3 need structural premises; B4 gap totalization does not guarantee microscopic replay. CACC/PIAC fixed exponent and planar productive exchange remain open. Select a different red-team question: can changing rank representation, restoring a final existential tape, or guessing a common bank escape the raw independent-table lower bound? Work backward from the actual required first/last tapes; prove a tight finite tradeoff independent of rank and then isolate the source-specific acquisition requirement. Related classical PPZ satisfiability coding lemma uses critical clauses and random order; our proof uses deletion-minimal supports and a bounded branching tree, not that theorem.

## 2. General minimal-positive branching theorem (unconditional)
Fix a finite independent Boolean input X in {0,1}^D, a total Boolean predicate P(X), and a fixed deterministic raw-bit query verifier
 H(X)=exists v in {0,1}^h forall u in {0,1}^a exists z in {0,1}^ell R(X,v,u,z).
Each deterministic branch has at most q adaptive raw cell reads; arbitrary computation independent of unread cells is allowed. All input-dependent common preprocessing, if any, is one fixed deterministic raw-query algorithm with at most p reads, independent of u,z (may depend on v). No free source-dependent advice; any such advice is in v. Let Q=p+q*2^ell. Soundness means H(X)=1 implies P(X)=1 on ALL inputs; completeness may be partial. Let M_k be a specified family of distinct deletion-minimal positive supports of size k>=1 (all strict subsets negative, not necessarily global monotonicity).

For any fixed v, at most Q^k members of M_k are accepted (Q=0 accepts none). Therefore
   |M_k intersect H^{-1}(1)| <= min(|M_k|, 2^h Q^k).
This is a counting inequality, not an algorithm to enumerate all u,z efficiently.

Proof: start with the all-zero partial support S. At any node of depth d<k which is contained in a target minimal positive support, P(1_S)=0. Fixed-v soundness supplies at least one u with every z rejecting on 1_S. Collect the raw addresses read by preprocessing on that baseline and all rejecting z branches at that u, at most Q distinct addresses. Every fixed-v accepted extension T in M_k containing S must set at least one of these addresses outside S to 1; otherwise the preprocessing and each of the deterministic rejecting transcripts agree with the baseline, contradicting acceptance. Branch on each such address and adjoin it to S. If a partial support is already positive, it has no strictly larger minimal positive extension and can be pruned; if no such addresses exist, no target extends S. At depth k each leaf represents at most one target. At most Q children at each of k levels proves bound. This tree is a proof object; no free deterministic search over all universal challenges or witness branches is asserted. With variable per-witness budgets replace Q by the maximum over negative baselines and fixed v of the preprocessing plus union of rejecting-branch addresses for one rejecting u, or any proved uniform upper bound.

Second necessary inequality if at least one minimal positive support of size k is accepted:
   p + q*2^a >= k.
On the genuine accepted X fix a winning v, and for every u choose one accepting z. Union the addresses read during preprocessing and those accepting branches. Deleting any one of the k marked cells gives a negative table. If the deleted cell was not read, all chosen accepting paths remain identical and H accepts that negative table. Thus every marked cell is in the union. This argument is on the SAME X and v, not two existential witnesses.

## 3. Row-nonemptiness tradeoff and matching construction
Take X in {0,1}^{L x N}, P iff every row nonempty. The N^L one-hot tables are exactly the minimal positives. A sound verifier covering fraction alpha>0 of these tables must satisfy, for Q>=1,
   h >= log2(alpha) + L*max(0,log2(N/Q)) 
only when Q<=N for the displayed positive term; when Q>N the trivial h>=0 is stronger than log2(alpha). Equivalently h >= max(0, log2(alpha)+L log2(N/Q)) and p+q*2^a>=L. For p=0, Q=q*2^ell, and full coverage,
   h/L + ell + log2(q) >= log2(N)   and   a+log2(q)>=log2(L).
Here q>=1. If q,N,L powers of two and q*2^ell divides N (or equals N), exact equality of the first inequality is attainable with a=log2 L:
 partition each row into consecutive groups of q*2^ell columns; first tape stores one group ID per row; universally select actual row i; final ell-bit tape selects one q-column subblock of that group; read its actual q cells, accept iff any is 1. Sound for all tables; a nonempty row always has an appropriate group/subblock. Fully paid h=L log2(N/(q*2^ell)), a=log2 L, ell, q raw reads. For arbitrary sizes use ceiling/padded groups, reject invalid selected subblocks and accept irrelevant out-of-range universal row challenges. If group size exceeds N use one group. A random-access implementation reads the actual group ID from first tape and all needed addresses; time O(h+a+ell+q log(LN+2)) conservatively with full first tape charged, or O(a+ell+q log(LN+2)) after charged random-access tape availability. Space O(h+a+ell+log(LN+2)) or less with read-only first tape, output one bit. No uncharged preprocessing.

This unifies the common-bank and zero-first-tape limits of U2866 without assuming rank, matrix factorization, polynomial entries or a particular determinant. For L=2^b, N=2^c, p=0, and h polynomial in b+c with b growing sufficiently quickly, ell >= c-log2(q)-h/2^b. The last witness must retain almost the entire address width if raw query depth is small. Example L=N=2^m, h<=m^10, q<=m^10: ell>=m-10 log2 m-m^10/2^m. No contradiction: standard forall row exists col uses ell=m, h=0, q=1. Restoring the final witness can be exactly sufficient. Perfect matching in an explicit t-by-t independent edge matrix has t! minimal positives of size t: the same theorem gives h>=log2(t!)-t log2 Q for full coverage, despite perfect matching in P. This is a representation constraint, not an unrestricted hardness proof.

## 4. Algebraic and source-specific counterexamples; second repair
The raw branching proof cannot be applied to dense affine observations: the set of changed raw cells detected by one parity observation may be enormous. On one-hot tables, checking each row parity=1 covers every one-hot with no common certificate and one affine reply per universal row, sound on the entire Boolean domain but incomplete on even nonempty rows.

In the special model p=0, ell=0, q=1 binary affine reply (not raw cell) per universal choice, a fixed-v accepted set is an affine flat or empty: each challenge either accepts all, none, or one affine hyperplane. A nonempty sound flat A has each row projection an affine flat avoiding zero. For each row choose a nonzero linear functional equal to 1 on its projection (extend a basis of the direction space; offset outside it). These L equations on disjoint row coordinates are independent, so |A|<=2^(L(N-1)). Covering all (2^N-1)^L true tables thus requires
  h >= L log2(2-2^(1-N)).
This special-case density bound is sharp for a single fixed-v rectangle (not asserted sharp for total cover). In larger odd prime characteristic >N, U2866's row population via canonical multilinear-extension averaging supplies a direct exact single row test; field values and actual evaluation must be paid. Arbitrary AW low-degree extensions need not equal that canonical multilinear extension. Neither the raw nor the affine lemma excludes such access.

Source syntax escape is explicit: take X(i,j)=p(i) AND [j=g(i)] for supplied total ordinary circuits p,g. The all-row test is exactly forall i p(i). A zero-first, zero-last verifier evaluates p(i) on genuine syntax, without reconstructing or querying the independent table. If source promises p identically 1 by construction, even constant acceptance is correct on that promise. Thus a transfer from independent cells to the actual fixed U2184 family would be unjustified. This is not merely an encoding-cost caveat: the proof's minimal-positive variation can leave the allowed family.

## 5. Actual high R_H and CAS implications
From original U2184 section 2, Q1(m) is the fixed robust explicit QBF2 reduction of the m^A-clock simulation exists v L_j(m,v), where j=nu_2(m), v width floor(m^delta), and low L is its actual two-block bounded game. The explicit QBF2 matrix B_m(x,y) is generated by the fixed bit-local decoder; no table membership oracle. Let actual legal quantifier widths be a_m,b_m with encoding length M=m^(A+o(1)). The exact ordinary high mode is
  H(m)=exists dummy forall x exists y NOT B_m(x,y).
Executable matrix: decode actual addresses and actual Q1 matrix; evaluate on supplied x,y; return complement. Invalid challenge padding totalized using actual canonical legal widths; reject invalid witness. This is sound and covers every genuine FALSE by quantifier negation. It has kappa=0, but straightforward charged explicit evaluation/time including x,y is M^(1+o(1)) in a suitable bit-local ordinary evaluator, or larger in other models. No Af<beta follows since A>1>beta. Actual row table X_m(x,y)=NOT B_m(x,y); prior U2866 rank-zero equivalence is at expanded scale.

Candidate source-specific list verifier, not acquired: guess a full ordinary indexed response circuit G before x, with bounded auxiliary z; interpret G(x,z,j) as proposed y bit j, replay genuine NOT B_m with virtual witness access. The true R_H checks actual source, not a relaxed chart, and rejects malformed G, incorrect lengths or timeout; existential G,z supply sound witnesses. Completeness requires one capped G such that every x has some z producing genuine y on each FALSE m. Pay full encoded G length B, all x,z, every addressed y bit and decoder operation, matrix replay, and failure. For an authenticated replay using t_y witness reads at cost T_G per indexed bit and T_0 other work, branch time >= physical choice costs and upper bounded by their sum plus T_0+t_y T_G (with routing/log overhead charged); kappa<=log_M(B+O(log M)), f<=log_M(total cap). Need simultaneous Af<beta and A kappa<delta, plus U2260 actual-tail compiler or U2285 direct absorption with b<1. Neither small G nor cheap replay follows from P=NP. Standard witness search only at physical M scale, with fixed polynomial exponent p; after fixing p, padding or enlarging source does not reduce this exponent. New raw query theorem rules out a universal black-box microscopic certificate compression, but does not prove the candidate impossible on actual syntax.

## 6. Joint consequence DAG and win-win
H=P=NP -> PH=P (fixed depth), coNP=P, fixed explicit bounded PH optimization and minimum-equivalent-circuit search (candidate size bounded by explicit input circuit; no small-size guarantee). H -> E=NE and EXP=NEXP by unary time-constructible padding and fixed polynomial solver (2^O(n) or 2^poly(n) cost). Independently H -> same canonical E hard table: at physical N=2^m, choose lex-first truth table with no circuit of size c*2^m/m, c sufficiently small by circuit counting; existence unconditional, prefix extension in fixed Sigma2 (exists complete table, forall explicit candidate circuit, compare all 2^m bits in polynomial N); H permits O(N) polynomial-N queries, so uniform E construction. This gives Meyer's EXP not subset P/poly and NEXP not subset P/poly under H, matching Williams survey Theorem 5.5. Thus conjunction H* equivalent H. Standard hardness-vs-randomness yields BPP=P from this exponential E circuit hardness, not an implication BPP=P -> H. Easy witness Murray-Williams requires a uniform fixed circuit exponent for all NP languages; witness size not subcritical automatically.
Branches on actual cheap high G/replay: if acquired and actual tail also fits, U2184/U2260 contradicts H (or U2285 direct root absorption when its distinct conditions hold). If not acquired, generic raw-table bound permits this branch; no contradiction. Other jointly necessary branches: same canonical E hard table and its explicit polynomial-N synthesis coexist, since one is circuit size in m and one time in N. To cross need source-specific depadding of actual bit evaluator below hard circuit bound, not a different witness. U2807 native admission alternative remains exact conditional endpoint: fixed sound nonempty negative admission plus charged subclock search produces a member of its own excluded range. H gives search at expanded clock, not the necessary strict saving. No actual strict crossing, proof remains open.

## 7. Full resource / barrier audit
Raw model original physical table D=LN independent bits; virtual address widths log L+log N are not input size. Per path q reads, common p, h/a/ell physical tapes; no bound on free local work in lower bound. For constructive grouping charge all bits, query routing, retention, failure and output as section 3. On actual source M=m^A, no raw independent variation; replay exponent and first tape not acquired. In deterministic expanded solver time M^p, work space <= time plus physical input; no guarantee of smaller simultaneous bounds.

|Region|Exact applicable inequality or scope|Current comparison|
|---|---|---|
|Williams 2013 Thm 4.11|ordinary random-access SAT deterministic polynomial t,s: ts=Omega(M^(phi-epsilon)) for each epsilon>0; subpoly-space time threshold 2cos(pi/7) separately|no simultaneous deterministic SAT upper crossing; alternating query budget not such time/space|
|FLMV 2005|deterministic random-access SAT c<phi, some positive excluded space exponent d(c); Lipton-Viglas small-space sqrt(2) regime|no proved small-space transfer|
|Information transfer / query|2^h Q^k>=alpha |M_k|, p+q2^a>=k on fixed minimal-positive table|tight in stated raw model; source syntax counterexample|
|CM|pnp definition sum_t S_t including needed resident input; explicit quadratic family Omega(N^2) under stated physical assumptions|no transfer to compressed code or alternating branch; charged upper (T+1)(S+1), no crossing|
|Head moves|at least number of compulsory distinct reads only in matched sequential acquisition model|no superpolynomial matched claim|
|Entropy|log2 count of minimal-positive supports yields coverage inequality; affine density special case|not physical work or SAT entropy-to-time|
|Circuit|counting canonical E source under H, Kannan fixed-degree hierarchy, Williams ACC restricted, Murray-Williams easy witnesses with fixed exponent|no compact source-specific depadding or unrestricted size bound|
|Oracle-Levin|FWLD Kt(z)<=c(Kt^NP(z)+1) under H for explicit charged queries; unbounded ratio sufficient|not proved; our query bound does not give ratio|
|Proof complexity / pebbling|certificate grouping construction and deletion branching; known restricted history bounds|no universal authenticated chart/trace acquisition|

Ordinary oracle audit: all deletion branching arguments relativize to a raw-query model with fixed auxiliary oracle independent of X. Arbitrary X-dependent oracle gates can reveal the row predicate and invalidate the transcript premise. BGS PSPACE-complete oracle yields P^A=NP^A; no proof of an indispensable inference incompatible with that world. AW Definition 2.3 separation convention requires NP^{Atilde} not subset P^A for every extension; Theorem 5.1 PSPACE oracle with MLE has NP^{Atilde}=P^A, while Thm 5.3 gives NP^A not subset P^{Atilde} for some multiquadratic extension. Our explicit odd-field MLE and parity examples already show that raw-cell proof is not robust to algebraic acquisition. This does not certify nonalgebrizing separation. Natural proofs: no claimed large constructive property useful against unrestricted P/poly; finite soundness on minimal positives only. No hidden cryptographic hardness, ETH/SETH or circular call to full diagnostic truth.

## 8. Finite computational checks
Using integer bit masks for truth tables, construct all depth<=q decision functions recursively from constants by bit-conditioned choice; OR closure with exactly 2^ell choices; AND closure over either unrestricted finite universal domain or exactly 2^a choices. For each resulting sound fixed-v predicate compare number of accepted one-hot tables with min(N,Q)^L; for fixed a also require zero if q*2^a<L. Exact unrestricted-domain cases (L,N,q,ell)=(2,2,1,0),(2,3,1,0),(3,2,1,0),(2,2,1,1),(2,2,2,0): 9882 distinct predicates across cases, 1092 sound. Fixed-a cases (L,N,q,ell,a)=(2,2,1,0,0),(2,2,1,0,1),(3,2,1,0,1),(2,3,1,1,1),(3,2,1,1,1),(2,2,2,0,1): 7288 predicates, 229 sound. All tested inequalities hold; all 308 affine flats including empty for 2x2 checked, 55 sound, maximum 4 accepted full tables. Total 17,478 predicate-case checks; duplicate functions across parameter cases are counted separately. An additional large unrestricted closure case was truncated at >1M and excluded from exact counts. No asymptotic validation claim.

Reproduction pseudocode:
 D={constant0,constant1}; repeat q times: D={if(bit_i,A,B): A,B in D, i legal}.
 repeat ell times: D={A OR B:A,B in D}.
 F={constant1}; for each element D once, F=F union {f AND d:f in F} (unrestricted universal domain).
 For fixed a instead repeat 2^a times F={f AND d:f in F,d in D}.
 Filter predicates whose truth set is subset P; count one-hot intersection. Affine test uses all nonzero linear functionals and both right hand sides in the same AND-closure procedure.

## 9. Next target
Seek a native-syntax response circuit G with cheap authenticated replay on actual U2184, using chronological cut dependency and separate address-aware witnesses rather than a common full-history chart. Specifically prove bound on the number and cost of genuine source/witness reads needed for the verifier, then prove uniform acquisition or nonuniform existence of one G fitting both strict caps. Test on actual universal simulated low codes, not arbitrary independent matrices or only easy synthetic slices. U2807 and CACC/PIAC remain alternatives, with fixed exponents and no claimed closure.

References:
- Paturi, Pudlak, Zane, Satisfiability Coding Lemma (1999), https://scholar.lib.vt.edu/ejournals/CJTCS/cjtcs-mirror/articles/1999/11/contents.html (related critical-clause method).
- Williams, Algorithms for Circuits and Circuits for Algorithms, Thm 5.5, https://people.csail.mit.edu/rrw/ICM-survey.pdf (p.17 visually inspected).
- Williams, Alternation-Trading Proofs, Thm 4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf (p.A:18 visually inspected).
- FLMV, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf (abstract visually inspected).
- Murray-Williams, Easy Witness Lemma, https://eccc.weizmann.ac.il/report/2017/188/ .
- Baker-Gill-Solovay, Relativizations of the P=?NP Question, DOI 10.1137/0204037.
- Aaronson-Wigderson, https://www.scottaaronson.com/papers/alg.pdf , Thms 5.1, 5.3 (p.23 visually inspected).
- U2184 original https://github.com/j15marti/pvsnp/commit/4da02adfb15609a84ec58ee2a564627ad5416fb3 ; U2260 https://github.com/j15marti/pvsnp/commit/2d991db3ba7af6a497964e908003bd67b7dba265 ; U2866 https://github.com/j15marti/pvsnp/commit/4eef321f29ee8034161d5fba0f21564d42f65692 ; U2807 https://github.com/j15marti/pvsnp/commit/eab09e171b804451ec9e03d9d73bde6d3df3acd1 .
