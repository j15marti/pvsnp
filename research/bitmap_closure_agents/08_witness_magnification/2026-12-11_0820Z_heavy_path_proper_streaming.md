# HPP-1: Heavy-path proper predictors for deterministic streaming MCSP

December 11, 2026 UTC / Pacific. Witness magnification track. New conditional exact deterministic decision/search upper bound with a smaller fixed polylogarithmic factor and a sparse short-query oracle realization. No priority claim or P versus NP separation.

## 1. Intake and decision

Retrieved main README 6e2eac4fd6dfa4e8d68ee37211b6cf9d1b6ca409, time indexing 9adda406d3e199c095258ccfcbb69630498dfd5f, semantic frontier 5ca88c6ea5ae1b86ac5105be2a741a54d194249f, PACD/CO-SACL 9b8e7b4f9a5a6635b3cbc3ad534c9c06dd4b37c1, EPD 60d31c65a37cb88a70cd5d9f933ac5e0cf9e532a, BSC d7f74fdf08cd945dc00a1e66c603014a8fdaa081, HTC beb0321e6fb7f83ff67775efd7735505f2cf02f0, preceding SSL a0cc267bbb0e148bad8e989bf52fcf1305c86497, FMS c339d91b11c779808b70a1589912c0164bcbecf3, DTF 0636Z, PSE, WECT efec07181a4aa015d2b37514ea4dca3087c24241, TDC 8c67fc6f1a06a24dd1fb1b415ab3710b8aa52d5d, RFDC e4be64d29f96546dcadffb8930a8696a1a70e7d1 and recent commit summaries through bb2370e. Selected sections reviewed, not a complete independent certification. FMS/DTF use an improper majority of O(n) explicit circuits, which costs a factor n in the per-bit evaluation. Replace it by a single proper circuit by using *prefix-conditioned* rather than frozen pointwise majority. This is a combinatorial construction, not an assumption that the original pointwise majority has small circuit size.

## 2. Heavy-path lemma with representation-dependent approximate estimates

Fix a nonempty finite family V of L-bit codes of functions on an ordered domain of M points. Distinct codes may compute identical functions. Given a starting prefix that all members of V satisfy, form the binary trie of their remaining output strings, assigning weight to a node equal to the number of codes in its subtree. A heavy path chooses a child of maximum weight at every node. It ends at a nonempty leaf and hence has a representative c in V.

For any proposed c in V and next point i, define W(c,i) to be all codes in V whose outputs match c on all previous remaining points. Define W_b(c,i) to consist of its members predicting b at point i. Thus W(c,i) partitions into W_0 and W_1; its weights depend on the proposed path up to i, not on the actual future stream. Let A_b(c,i) be any deterministic factor-2 approximations to |W_b(c,i)| (zero is exact). Estimates are allowed to depend on the entire encoding of c, including future predictions; this potential representation dependence is handled by slack.

Call c admissible if for every remaining point i,

    4 A_{c(i)}(c,i) >= A_{1-c(i)}(c,i).

Theorem HPP-1A:
1. At least one admissible c exists. Indeed a representative of any true heavy path satisfies the inequality since the true chosen weight is >= its sibling weight and both estimates lie within factor 2.
2. For every admissible c and every point i, the true chosen weight is at least 1/16 of the opposite weight, hence at least 1/17 of the total node weight. This follows from 4*(2|W_chosen|) >= |W_opp|/2.
3. On any fixed input continuation, run the predictor until its first mismatch. The actual version space at that point is exactly W_opp(c,i), because all earlier bits agree with c. It has size at most (16/17)|W(c,i)| <= (16/17)|V|. If no mismatch occurs, c already certifies membership. Therefore successful mismatch replacements number at most floor(L log 2 / log(17/16)); add one failed replacement on a NO instance. The bound is worst-case, not average or randomized.

All claims follow from finite counting and the partition, with no exact #P oracle. In contrast the unconditional pointwise majority of {1000,0100,0010} is 0000, not in that family. A conditioned heavy path always gives a proper representative. Requiring approximate estimates to pick the larger value exactly may introduce circular dependence on the future code representation; the factor-four slack avoids that failure.

## 3. Uniform acquisition for ordinary MCSP

N=2^n is truth-table length. Fix an ordinary finite Boolean basis with fan-in <=2, constants and output, cap s>=n uniformly computable (in particular s=n^2), L=O((s+n) log(s+n+2)) bits of padded valid topologically ordered circuit codes. Model is length-informed one-way read-only input (pausing allowed), one ordinary two-way writable tape, fixed finite alphabet/control, no readable output scratch or random access. Address order lexicographic. At epoch start, represent the true prefix by a previous valid circuit C and a cut i plus the mismatching bit b, or by the empty prefix. A candidate D matches iff it equals C at every address less than i and D(i)=b. Prior successful predicted bits, including all previous epochs, match the CURRENT proper predictor C, so the stored prefix descriptor is correct and no list of older predictors is needed. If mismatch happens at the last point the same search determines acceptance and supplies the code.

For a proposed new D satisfying this descriptor, to form W_b(D,j) count valid size-s codes E such that E(x)=D(x) for every x<j and E(j)=b, for j >= the first unread position. Since D matches the known prefix, these are exactly the appropriate trie weights; no explicit enumeration of the earlier prefix is needed. Membership of E in this relation is coNP in the *small explicit input* (C,D,i,b,j,cap and n) of O(L+n) bits: a violation can be demonstrated by one n-bit address and direct circuit evaluation. Exact validity and prefix constraints are checked independently. Under P=NP this relation is in P, and the counts are #P counts. Stockmeyer 1985 [1] gives deterministic factor-2 approximation in FP^Sigma_2^P; under P=NP this is polynomial time, zero exact. For the universal over j, the bad-address condition is NP under collapse, so checking all heavy inequalities is also polynomial under collapse. Existential code extension with this check is in NP under collapse. Prefix self-reduction finds an admissible D in polynomial time on the small input, or correctly determines no valid candidate. Existence follows from HPP-1A; do not attempt to greedily construct the exponentially long output path in the actual algorithm. This distinction is the principal gain.

Initialize by finding an admissible code for the unrestricted family. Predict subsequent bits using one ordinary circuit only. On mismatch pause input and run the above replacement search on the updated descriptor. If empty reject; otherwise replace by new proper predictor and resume at the next position. If all bits match through EOF, accept and return the current size-s code. No final improper-majority merge is necessary. Correctness exact on all well-formed inputs; cap/length header, EOF and optional scan-to-end convention charged. No randomness. All searches occur only O(L+1) times and cost poly(s+n) in total, including ordinary fixed-multitape-to-one-work-tape simulation of these small-instance computations, all scratch clearing and returning to the explicitly marked home region. Unknown exponent is confined to this additive polynomial.

## 4. Time and simultaneous resources

Reuse DTF's explicit single-segment one-head evaluator with K=1. Put g=O(s+n), ell=ceil(log2(g+2)). One circuit occupies O(g ell) fixed-alphabet tape cells, including gate IDs, two predecessor IDs, one-bit gate values, temporary mobile-key fields and flags. For a current gate mark it, carry an ell-bit predecessor key across each adjacent earlier record by bitwise scans (O(ell^2) per record), compare with permanent ID, carry the one-bit value back in finite control to the marked gate. At most g records per search, constant searches per gate, g gates. This is O(g^2 ell^2) actual sequential moves and accesses, not RAM. A lexicographic input-address increment is O(n ell); global counter/navigation O(n^2+g ell) fits. Layout and initializing at a new address are charged to rebuild. Scratch used for search is in a marked separate interval and need not be traversed per input bit; reuse it, clearing its contents before resuming. Thus for the same machine on the same execution:

    T(N) = O(N (s+n)^2 log^2(s+n+2)) + poly(s+n).
    S_fast = O((s+n) log(s+n+2)).
    S_peak = poly(s+n) including all search scratch.
    CM_visited <= T max(1,S_peak); no fixed known log exponent for visited-footprint CM.
    CM_live <= O(N (s+n)^3 log^3(s+n+2)) + poly(s+n) if cleared scratch is genuinely released under that convention.
    C <= O(T^2) ordinary bounded-fanin unrolling (conservative).
    Persistent prefix information at quiescent cuts O(L+n) bits, not a lower bound on arbitrary information transfer.

Counting input residence if required adds NT. These are simultaneous bounds, not products of independently optimized executions. At s=n^2, N=2^n dominates the unknown additive polynomial, giving

    T(N)=O(N n^4 log^2 n)

under P=NP. Therefore the independently sufficient target is

    MCSP[n^2] notin DTIME_{1,length-informed}[N (log_2 N)^4 (log_2 log_2 N)^2]
       => P != NP.

For any fixed delta>0 an ordinary model-matched lower bound excluding O(N log^(4+delta) N) also suffices. This improves DTF's n^5 log^2 n upper envelope by a factor n, and retains deterministic exact decision and search. It is not a proof of the requisite lower bound.

## 5. Unconditional sparse-query realization and failed transfer

Without collapse, membership of E in the counted relation is coNP. Stockmeyer relative to NP gives factor estimates in FP^Sigma_3^P. A bad address exists in NP^Sigma_3^P = Sigma_4^P. Hence checking a candidate including no bad address is in Pi_4^P; existential prefix extension to an admissible candidate lies in Sigma_5^P. Fix one tagged Sigma_5^P decision language for these queries, not an uncharged reduction to an oracle of unspecified input blowup. The raw query consists of the small prefix descriptor, candidate-code prefix, n and cap. With O(L+1) epochs and O(L+1) prefix-extension queries per epoch, the deterministic oracle implementation needs O(L^2) queries of O(L+n) bits, no queries during the fast phase. At s=n^2, this is O(n^4 log^2 n) queries, length O(n^2 log n), down from DTF's O(n^5 log^2 n) and O(n^3 log n). Query construction, copying, response reads and tape navigation cost only additive poly(n) in the separate query-tape oracle model. This is not a free-oracle algorithm in the ordinary theorem.

Attempted mandatory nonrelativizing/nonalgebrizing transfer: apply CHMY [2] one-tape PRG lower bound. Their rev.1 Theorem 15 is for cap 2^(mu n) with 1/2<mu<1, time N^(2(mu'-o(1))) for 1/2<mu'<mu, and queries of N^o(1) bits. It does not cover cap n^2. Padding unused variables preserves size with constants, so aligning exponential cap with n'^2 requires n' exponential in n and explicit truth-table output doubly exponential. Moreover HPP's separate oracle algorithm proves that any lower-bound method still valid with O(n^4 log^2 n) short calls to this fixed PH oracle cannot establish the new target. The attempted transfer fails on cap and query scale. SSL's unconditional linear-time decision/search at much smaller cap (1-eta)n/log n remains a distinct threshold.

General Circuit-SAT reduction via explicit truth-table expansion takes at least 2^k output bits for k address variables, and both zero and single-minterm functions can have small size. Neither yields a general SAT speedup with the requisite savings or a reduction to sparse violation-circuit UNSAT in WECT. Low-threshold MCSP has a short *code* but the ordinary time bound still includes actual table input; do not compare n^4 to PACD's exponent on N. The BSC/HTC and RFDC dual-cut certificates can provide some short local refutations, while TDC shows representation-specific degree/explicit monomial costs. None prove a uniform heavy-path compiler for arbitrary PACD source admission with a(d)=o(d), or the missing coverage on canonical self-prefix. EPD portfolio likewise does not create coverage. No genuinely nonrelativizing/nonalgebrizing separation is obtained. The short-query locality statement is a precise proof-method limitation, not an unrestricted lower bound.

## 6. Tests actually executed

Python random.Random(20261211). Enumerated every nonempty family of distinct 3-bit functions (255) with all 8 possible inputs; plus 300 random code families of 1..40 functions, allowing duplicate-code outputs, length 4..9 bits, 12 test inputs per family (alternating a family member and a random table). For every epoch and candidate, evaluated true conditioned weights and independently perturbed each estimate by factor 1/2, 1, or 2, including dependence on the code and position. Verified all exact-heavy paths satisfy the slack condition, each admitted candidate has the claimed true mass, existence of a heavy path, the exact integer shrink inequality 17|V'|<=16|V|, and final membership. Chose a random admissible representative in the finite test only; theorem uses deterministic prefix search.

5,640 cases (3,327 YES, 2,313 NO), 13,190 epochs and heavy-path existence checks, 629,488 estimate/weight checks, 9,863 shrink checks, maximum 6 mismatches, zero discrepancies. Not an implementation of collapsed PH search or finite-state tape compilation.

An initially explored alternative was Valiant-Vazirani affine-hash sampling [3] of a single proper code, with progress probability >=1/(16R) per trial where R is the next power of two >=L+2 and r sampled from R choices. For M=|V| choose 2M<=2^r<4M. Pairwise independence gives P(unique x) >=2^-r-(M-1)2^-2r, and at least half the codes predict correctly until the first halving cut (or EOF). Thus expected O(L^2) trials would suffice and a fixed cap gives one-sided bounded error. Executed 1,060 exhaustive singleton-probability checks on all nonempty subsets of code universes L<=3, plus 4,000 random abstract streaming trials, 7,927 successful hash epochs, 42,063 good-set checks, zero discrepancies. This approach is superseded by the deterministic heavy-path theorem for the main time result, but may lower the oracle level if needed. No claim of a deterministic low-level hash selection.

## 7. Mandatory Williams audit

Buss-Williams [4] Def.7.1, Lemmas 7.13/7.23 and Thm.9.18 checked in original journal manuscript, page images 44 and 66. SAT on explicit encoded length n0, deterministic random-access time n0^(c+o(1)), space n0^o(1) excluded for c<2cos(pi/7)=1.8019377. Optimality is within the specified alternation-trading framework. For c>1>epsilon>=0, c+epsilon<2, initialize (mu,nu,l)=(1,c+epsilon-1,1); rho_i=c(c+l_i epsilon)nu_i/(c+epsilon). Maximal composition gives

    mu'=max(mu1,rho1 mu2),
    1/nu'=1/((c+epsilon)mu1)+1/(rho1 nu2),
    l'=l2+1.

With allowed ABE weakening the refutation criterion is exactly rho<1 and c mu epsilon<1 for an achievable triple. HPP is not a SAT algorithm, and provides no c,epsilon crossing or new inference rule.

Williams [5], original Thm.1.1 page 2: one superpolynomial savings function h(k) over 2^k poly(k^r) for Circuit-SAT with k variables, k^r gates, for every fixed r, via uniform deterministic or co-nondeterministic algorithms, implies NEXP not subset P/poly. Thm.1.2: time O(2^((1-delta)k)poly(m)) on arbitrary m-gate circuits gives an exponential lower bound in E^NP. No HPP transfer meets these all-size/savings hypotheses, and NEXP not subset P/poly alone is compatible with P=NP. ACC [6] excludes NEXP from nonuniform polynomial-size constant-depth fixed-modulus ACC, not unrestricted circuits. Williams STOC 2025 [7] deterministic multitape TIME[t] subset SPACE[O(sqrt(t log t))] for t>=input length; separate space simulation, not a simultaneous time bound or one-way streaming preservation. Shalunov CCC 2026 [8] explicit bounded-fanin circuit evaluation space O(sqrt(C log C)), not quantified truth. September 25 2026 one-tape improvement [9] soft-O(T^(2/5)) space for a fixed deterministic one-writable-head machine with initial-symbol polylog-space accessor, unrestricted simulation time; not imported into general multitape or the original fast streaming execution. Sibgatullin-Williams Dec 9 2026 [10] fine-grained P-completeness provides charged quasilinear reductions for specified RAM models, not free sequential access. No separately optimized time/space bounds are combined.

## 8. Closing status and next experiment

Proved conditional improvement: P=NP implies the deterministic exact one-work-tape MCSP[n^2] time envelope O(N n^4 log^2 n), with all unknown collapse powers additive; unconditional combinatorial heavy-path lemma and separate sparse oracle realization. Factor pushing an algorithm toward a forbidden region would be a proved ordinary-model time lower bound excluding this envelope on the same threshold; none is proved here. No new unrestricted resource crossing. Challenge to completing the proof: establish that time lower bound using actual short-query computation or derive a nonrelativizing transfer, rather than treating all local updates as arbitrary oracle replies. Next experiment: leverage the proper predictor's single circuit to replace repeated full evaluations by a charged multi-address traversal with per-bit tape motion subquadratic in s, or prove an ordinary one-tape lower bound for the resulting low-threshold exact membership problem. The periodic splice CM bound is still only Omega(N s log s) and cannot yield the needed time by itself. Independent mathematical review and full finite-state implementation pending. P versus NP remains open.

## Primary references
1. Stockmeyer, On Approximation Algorithms for #P, SIAM J Comput 1985, https://doi.org/10.1137/0214060
2. Cheraghchi, Hirahara, Myrisiotis, Yoshida, One-Tape Turing Machine and Branching Program Lower Bounds for MCSP, ECCC rev.1 Theorem 15, https://eccc.weizmann.ac.il/report/2020/103/ ; McKay, Murray, Williams, Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes, STOC 2019, https://doi.org/10.1145/3313276.3316396
3. Valiant, Vazirani, NP Is as Easy as Detecting Unique Solutions, TCS 1986, https://ics.uci.edu/~vazirani/ValVaz.pdf
4. Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf
5. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf
6. Williams, Nonuniform ACC Circuit Lower Bounds, https://doi.org/10.1145/2559903
7. Williams, Simulating Time With Square-Root Space, STOC 2025, https://doi.org/10.1145/3717823.3718225
8. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html
9. OpenAI, Simulating One-Tape Time in Two-Fifths-Power Space, https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026
10. Sibgatullin and Williams, Fine-Grained P-Completeness, https://eccc.weizmann.ac.il/report/2026/366/
