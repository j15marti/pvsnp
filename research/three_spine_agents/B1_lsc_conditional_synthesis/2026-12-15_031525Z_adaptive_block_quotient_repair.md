# B1 adaptive: exact block-quotient repair radius and nonlinear indexed admission

Directive V2026-12-14-0823PT and all 0834/0839/0935/0943 additions. B1 CACC indexed ROCC (6b1ca40a5d448191917c1c1343082467), subsequent run; independent initialization U2581 retained. Intake 2026-12-15 03:15:25 UTC. P versus NP OPEN. New scoped composition of classical covering radius, block-image geometry and U2714; no bibliographic priority claim for coding-theoretic redundancy bounds.

## 1. Intake and independent choice

Read current AGENTS.md, both README openings, relevant registry entries and tail through U2728, original U2714 proof sections, pnp M49 PACOV-1/2, pnp CM_Forbidden_Region_Status_2026-11-22.md and original Oracle-Levin proposition in latex/semantic_coverage_fwld.tex. Registry search for block covering radius/rank deficit found no exact matching entry; past-context search located BDO-1, APQ-1, affine-interface quotient and block-cut work (related, not independently reread or relied on here), U2714 and single global parity query limitations. No archive-wide novelty certification; historical CAS originals and full PIAC library not reopened. Primary references for coding geometry, multistage sampling, Meyer and barriers below.

Rolling window 02:15:25–03:15:25 UTC, latest substantive proof commits and actual mathematical excerpts retrieved for all 15 streams. Subsequent task-result refresh independently returned all 15 latest result bodies (reviewed openings; A4 completed 03:15:46, just outside initial intake but its proof commit was in window). Commit timestamps below, not task timestamps.

|Stream|UTC commit|SHA prefix|Inspected mathematics|
|---|---|---|---|
|A1|03:06:34|0db5d089|relational-volume slack and transposition prefix rigidity|
|A2|03:10:48|e9794a00|scale-free soft-score fiber capacity|
|A3|03:11:34|c295839e|degree-k legal phase product expansion and mass|
|A4|03:14:40|09f8ed0c|observable diamond local confluence|
|A5|02:22:44|35ab82f5|modular cyclic generator/Nakayama recurrence|
|B1|02:20:03|5f56303e|shared/private sparse-list Q6 admission|
|B2|02:36:33|48aee26c|one-wide-block marginal-penalty terminal|
|B3|02:30:08|1dc6299f|batch support likelihood and dictionary control|
|B4|02:38:04|f80c75f7|stochastic support footprint crossing|
|B5|02:43:17|663a4a31|pinned facial triangle primitives and hardness|
|C1|02:41:21|8df694f9|prefix-reconstructed fold and sparse innovations|
|C2|02:49:05|32b7f034|all-response common-bank transport|
|C3|02:54:56|7c98f1c7|acquisition/verification repair coupling|
|C4|02:59:24|e0ed8d45|centered soft-frequency and witness recovery|
|C5|02:55:42|eff103b4|chronological nonlinear surprisal accounting|

Commit URLs https://github.com/j15marti/pvsnp/commit/<prefix>. Targeted proof passages, not independent end-to-end certification. Latest completed task results checked separately. A1's relational volume and C4's positive witness recovery sharpen endpoints but lack acquisition; A4's symbolic inverse cancellation shows that expensive semantic cut acquisition is not compulsory; A5/C1 require actual compact recurrence or sparse innovations. B2 requires the particular independent product game; A3 degree-sensitive dual bounds do not transfer to ordinary code. B5 U2720 narrows the native constructive lane negatively (pinned restricted problem NP-complete, not separation). A2/B3/B4/C2/C3/C5 require actual score/observation/footprint restrictions and cannot be imposed on arbitrary algorithms. CAS same-H high and low acquisition remains open, PIAC aE(k)<k unproved. Select PACOV + U2714 as a concrete way to relax shared-rank and affine-predicate requirements without confusing local assignment choices with a globally valid witness. No claim of comparative closure probability.

## 2. Exact weighted repair theorem for arbitrary block-local nonlinear costs (unconditional)

Fix an actual finite linear map A over GF(2) (the same argument works over any finite field), mapping ONE common witness a to a tuple of block observations y=(A_b a)_b. Let V=im A, U_b=im A_b, U=direct product U_b, so V is a subspace of U with surjective projection to each U_b. Let p_b>=0, sum p_b=1. For ANY block costs f_b:U_b->[0,1], including nonlinear predicates or averages thereof, define
 g=min_(y in V) sum_b p_b f_b(y_b),
 g_ind=sum_b p_b min_(u in U_b) f_b(u).
Let t=dim U-dim V=sum_b rank A_b-rank A. Define W=U/V, quotient map pi, W_b=pi(embedded U_b), and weighted block covering radius
 r_p=max_(z in U) min_(v in V) sum_(b:z_b!=v_b) p_b.
Then
 0<=g-g_ind<=r_p<=tau_p<=sum_(i=1)^min(t,N) p_(i),
where N is number of blocks, p_(i) are weights in nonincreasing order, and
 tau_p=min{sum_(b in J)p_b: sum_(b in J) W_b=W}.
For t=0, empty sum and radius zero. Uniform p gives g-g_ind<=min(1,t/N).

Proof: independently minimize each f_b to get z in U. A nearest v in V changes only blocks of total weight <=r_p, increasing objective by at most that weight; relaxation lower bound immediate. To repair an arbitrary z, represent pi(z) as sum of elements from W_b for b in a spanning set J, lift each into U_b, and subtract their embedded sum. This places z in V and changes only J. A spanning J of <=t blocks exists by greedily adding a block with a new quotient direction, stopping at full dimension. These facts prove the inequalities without any computation/acquisition claim.

Exact worst-case statement: for fixed actual A, blocks and weights, the supremum over ALL [0,1]-valued local cost families of g-g_ind equals r_p. Choose a farthest z and f_b(u)=1[u!=z_b]; independent optimum is zero and true optimum is exactly its distance to V. Also r_p=max_(s in W) min{sum_(b in J)p_b:s in sum_(b in J)W_b}; this follows from the same syndrome representation and repair. Thus the optimal representation-independent local-cost relaxation error is the weighted block covering radius, not the total rank, shared rank or even t alone.

Equivalent reservoir qualification: J spans W iff projection of V onto the other blocks is their full product, equivalently rank(A_(outside J))=sum_(b outside J)rank A_b. Proof: for arbitrary z outside J, existence of an extension in V is equivalent to ability to correct any syndrome by changes inside J. Thus a cheap repair reservoir can replace the t/N bound even when t is large. Explicit ranks computable by Gaussian elimination on the fully materialized A; no compact succinct rank/reservoir qualification inferred. Weighted blocks can be zero-weight; t bound can be vacuous with a heavy essential block.

Sharpness and controls:
- Uniform N>=2t, t disjoint equality pairs of scalar observations (y_2i=y_2i+1), remaining independent coordinates. Local ranks all one, global defect t. Pin one member of each pair to 0 and the other to 1, with all remaining target bits independently chosen. Independent optimum zero; genuine optimum t/N exactly. Therefore t/N cannot be improved generally, even on elementary affine unit tests.
- Single global even-parity code V on N>=2 scalar blocks has t=1 and every projection onto one block surjective. Odd pin word has g=1/N; even word g=0. Uniform gap bound sharp for t=1. Independently optimal assignments need not be globally feasible.
- Hamming parity-check example: take columns all nonzero t-bit vectors, N=2^t-1, t>=2. Every nonzero syndrome is repaired by one scalar block; every local projection is surjective (each column is sum of two other nonzero columns). r_p=1/N but t/N is larger. Exact weighted block radius can be much better than rank-only estimate.
- High t not hard: N copies of a single observation bit have t=N-1, and optimum of affine unit pin objective is min(two pin counts)/N; explicit computation trivial. Even a large rank defect says nothing by itself about time. A shared-rank-1 description qualifies under U2714 although it fails the small-defect condition.

This theorem deliberately permits arbitrary nonlinear local costs, unlike pure affine projection. Any fixed gate predicate can be a local cost on its input/output Boolean observations. Actual variable identity across blocks is retained in V; only the approximation discards correlations, and only with the proved quantitative tariff. This addresses nonlinear local checks, not universal source conversion.

## 3. Indexed independent-block sampling and fixed six-block receipt

Source contract: ordinary explicit finite circuits C(x,b,j,i,k), H(x,b,j,z) of complete length S. Here x has m bits (include polarity in x if applicable), b has beta bits, j has ell bits, i selects one of q local observations, k has w bits indexing original global assignment coordinates. For each block b, A_b consists of the q observation rows for every j, coefficients generated by C. A local test computes cost H(x,b,j,z) in {0,1} on q actual observation bits z. All indices and widths charged; padding selects a genuine row/coordinate or a formal zero. Uniform b,j over powers of two, arbitrary weights only with an explicitly paid sampling map that induces the required distribution. Let every rank A_b<=R for all qualifying x. No promise of low global/shared rank. The genuine objective is g_x, independent objective g_ind,x from Section 2.

Fix 0<epsilon,delta<1, eta=epsilon/2. Draw common iid bank of P blocks and Q rows, independently, using uniform indices; sufficient
 P=ceil(((m+1)ln2+ln(2/delta))/(2 eta^2)),
 Q=ceil(((m+beta+R+1)ln2+ln(2/delta))/(2 eta^2)).
Reason: Hoeffding plus union over all x for outer sampling of true per-block minimum gives error <=eta with failure <=delta/2. For inner sampling union over x,b and <=2^R attainable block vectors (not all assignments) gives uniform error <=eta with failure <=delta/2. Taking minimum preserves sup error. Thus simultaneously for every qualifying x, |g_sample,x-g_ind,x|<=epsilon, and
 g_sample,x-epsilon <= g_x <= g_sample,x+epsilon+r_p,x.
Use t_x/2^beta or authenticated reservoir weight instead of radius if available. No product P*Q bank materialization; all Q row indices are shared across blocks. This is a finite Hoeffding union argument, not an invocation of exact counting. It works for arbitrary nonlinear H on these actual local observations.

For one fixed bank, exact threshold g_sample<=L/(P Q) admits an ordinary Q6 formula:
 exists budget integers z_i for each sampled block
 forall sampled block position i
 exists R flagged column IDs K, claimed Q-bit local loss vector v
 forall row position j
 exists q*R coefficient bits u
 forall coefficient position (local output a, list index s):
   sum_i z_i<=L, wt(v)<=z_i, v_j=H(x,b_i,j_j, (XOR_s u_(a,s))_a),
   u_(a,s)=flag_s*C(x,b_i,j_j,a,K_s).
Range checks, routing, exact integer arithmetic, invalid selector handling, and full source circuitry charged. For each actual block the rank promise ensures every image vector is realized by <=R columns of that block's original global-coordinate matrix, possibly different lists for different blocks. Each selected local vector is in the correct block image, but NOT claimed to be simultaneously extendable to V. Section 2 is the only justification of the global approximation. If duplicate sampled blocks occur, separate existential choices do not reduce the per-block minimum; it is the same function each time. Physical length soft-O(S+P(beta+log(Q+1)+1)+Q(ell+1)+R(w+q+1)+q+m+1), assuming usual bounded-fanin circuit encoding; explicit source costs and multiplexer/gate bit overhead included. Compare U2714: no common shared list R0 at all. For q=poly(m), factor q is subpower of 2^m. No product P Q and no global assignment reconstruction. A separate rank-capped image membership admission is possible as in U2700/U2714; no universal rank-defect cap or cheap reservoir is inferred.

Under H=P=NP fix actual fixed-PH decider for the explicit bounded Q6 language before choosing exponents; its time is polynomial in total physical Q6 encoding, NOT in log R. For single input and promised rank/gap qualifications, sampling banks and evaluating Q6 at an integer threshold gives a bounded-error algorithm with explicit costs polynomial in S,P,Q,R,q,w,etc.; choose constant failure and use the usual BPP containment in Sigma2^P intersect Pi2^P to obtain a deterministic polynomial promise-gap separator under H (can define total language via Lautemann's covering test with arbitrary behavior outside promise). No claim of deterministic common-bank acquisition this run. Common bank existence suffices for nonuniform description counting when its bits are charged. Bank construction failure probability <=delta and random bits P beta+Q ell. No hidden oracle queries or full witness storage; rank/reservoir premises require separate authentication or genuine promise.

## 4. Exact qualitative bypass fails even at rank defect one

Let F on ell bits be an arbitrary ordinary Boolean circuit; N=2^ell>=2. Build actual A with N scalar rows and N-1 columns indexed by 1..N-1: row 0 is all ones, row b>0 is unit column b. RHS h_b=F(b). Image is exactly even-parity code. Every local rank is 1, defect t=1, all local optima 0. Genuine optimum is 0 iff parity(F outputs)=0, else 1/N; source circuit for A has size poly(ell), and RHS circuit F is explicitly supplied. Exact consistency on this family is co-OPLUS-P complete (equal to OPLUS-P by closure under complement), by parity-Circuit-SAT. Upper bound and hardness both immediate from this same representation; no explicit N expansion. The coefficient matrix is source-independent and only h depends on F. For ell=0 handle separately by direct evaluation; can ensure ell>=1 in reductions without duplicating all satisfying assignments (append a bit constrained zero).

Therefore no universal exact qualitative theorem follows solely from small defect, even if every local rank is one and A has an extremely simple ordinary generator. H=P=NP does not establish P=OPLUS-P. Beigel–Maciel's oracle with P^O=NP^O and OPLUS-P^O=EXP^O refutes a fully relativizing derivation of exact consistency from H on oracle-RHS sources: the same coefficient matrix works unchanged, F may use O gates, and the ordinary query lengths are paid. This is a genuine countermodel to that proposed inference, not a separation in the ordinary world. Constant-gap approximation is unaffected: the parity example's gap is exactly 1/N.

## 5. Joint H*, PACOV crossing, and win-win audit

H=P=NP gives PH=coNP=P by fixed-depth collapse, E=NE and EXP=NEXP by time-constructible padding with explicit 2^O(m) or 2^poly(m) padded input length and fixed ordinary polynomial simulation. BPP=P follows from Sigma2 containment, not exact #SAT. Fixed explicit equivalent-circuit minimization uses Sigma2 plus bounded search, but no existence of small output. Meyer's theorem (Williams ICM survey Thm 5.5) gives EXP not subset P/poly, and under EXP=NEXP also NEXP not subset P/poly. Fixed-depth PACOV construction M49 chooses a canonical W in E under H: explicit table length 2^m, fixed quantifier depth chosen to include Q6 and complements, bounded PH prefix extension, 2^m calls of fixed polynomial cost, 2^O(m) total. Counting gives k-log2 sum_(i<=e)binom(k,i)<=ell_code+m+2 for every code in the fixed semantics. Exact bit-access circuits require Omega(2^m/m) gates for that W, not every EXP language. No exponential algorithm compressed by fiat.

DAG:
 H -> joint H* [proved under H];
 H -> canonical PACOV W in E and hard against small ordinary circuits [proved under H];
 H -> ordinary fixed-PH bounded optimization on explicit inputs [proved under H];
 H -> actual two-polarity W-source with one g=0, other g>=gamma, local observation rank <=R and weighted repair radius <=gamma/4 on NO polarity [OPEN];
 source + qualified common bank with error <=gamma/8 -> Q6 threshold gamma/2 distinguishes: YES sample<=gamma/8, NO sample>=5gamma/8 [proved];
 same-source sound common code + sufficient coverage -> PACOV counting contradiction [proved conditional].
Require qualifications on ALL admitted predictions, or a soundly authenticated mask; cannot assert only on a subset and ignore wrong predictions outside it. Both polarity input addresses included in sampling union. For fixed gamma>0, poly(m) address/arity widths, S=2^(v m+o(m)), R=2^(rho m+o(m)), and correct zero-error coverage 2^(-theta m+o(m)), the physical code exponent is max(v,rho), because P=O(m), Q=O(m+beta+R). Strict crossing max(v,rho)+theta<1 suffices; no SAT exponent multiplies the physical code size. New qualification is radius <=gamma/4 (sufficient t<=gamma 2^beta/4), not a low shared rank. For inverse-polynomial-in-2^m gamma, charge 1/gamma^2 and widths explicitly; do not apply constant-gap exponent unchanged. Uniform construction is not asserted for subcritical code. This is a weakened conditional target compared to U2714, not a derivation of its premise from H.

Win-win: For any actual NO with g>=gamma, either g_ind>=gamma/2 (local independent tests carry constant inconsistency, sampled Q6 applicable if rank bounded) OR g_ind<gamma/2 (r_p>gamma/2 and t>gamma N/2 in uniform model, or every spanning correction reservoir has weight>gamma/2). The latter is a rigorously necessary correlation condition, NOT a lower bound against ordinary algorithms; paired equality controls show exact high defect can be easy. Counterexample to universal exact branch via parity above. Cross-branch attempt using H->explicit minimization and H->W hard fails: neither yields actual cheap reservoir or low local rank. Ancestor bypass using U2725 relational volume might avoid absolute polarity prediction but requires actual authenticated signed relations with high independent rank; none acquired here. Other branches: U2714 low shared rank and present low correction radius are complementary; high t with low shared rank can be easy. B5 native pinned restricted class NP-complete, does not rule out P=NP. No proof of separation or P=NP.

## 6. Comprehensive resource and oracle ledger

Physical scales S (ordinary complete generator), ell,w,beta,q port widths; expanded matrix size J=2^beta*2^ell*q*2^w bits before repeated rows, local rank R, coupling defect t<=sum rank A_b, block covering radius <=1. Explicit rank qualification: poly(J) time/space; no succinct equivalent claimed. Q6 receipt size and random sampling cost above; H-dependent time poly(full receipt), space<=time, actual source circuits paid. Common bank not free. Global witness materialization could be exponential; not needed for numerical promise because repair existential, not algorithmically produced. No free CM/input accesses or inverse-gap costs.

|Region|Theorem/model|Test result|
|---|---|---|
|Williams/FLMV/Lipton–Viglas|SAT polynomial t,s product Omega(N^(phi-eps)), Thm 4.11, random-access model; historical small-space bounds sqrt2, phi, 2cos(pi/7) with respective hypotheses|No simultaneous native SAT bound; H permits large c,s. N physical SAT input not block-address width.|
|Information transfer/query/communication|Section 4 parity raw table needs all N bits for deterministic exact oracle decision (flip unqueried bit); local block correction t coordinates only|Scoped oracle model, source circuit may be analyzed, no unrestricted transfer.|
|CM/head moves|original CM=sum_t S_t including indispensable stored input; T_odd explicit Omega(N^2) under no free input copy|No same-execution residence lower bound for our succinct source; no forced head moves.|
|Entropy|log2 index [U:V]=t; block covering radius and PACOV description entropy|No Shannon-to-time transfer or compulsory retained state.|
|General circuits/Kannan/counting|Meyer, PACOV strict max(v,rho)+theta<1|Missing actual same-source conversion and qualification.|
|Oracle-Levin|Kt<=c(Kt^NP+1) under H with charged oracle queries, circuit to Kt O(C log(C+m)+m)|No unbounded same-object ratio; all output and query lengths charged.|
|Proof complexity/pebbling/branching programs|fixed Q6 admission, scoped parity reduction and exact repair|Not unrestricted proof-size/time bound.|
|Hierarchy|P^O != EXP^O; NP != NEXP ordinarily|Refutes universal relativizing exact admission from H in Beigel–Maciel model; not H ordinarily.|

No strict forced entry in any union of these regions, no justified recurrence c'=1+(c-1)/2. Ordinary oracle audit: BGS equality oracle (PSPACE complete) permits P^A=NP^A; finite repair/sampling identities hold with arbitrary supplied coefficient tables. Exact parity inference separately falsified by Beigel–Maciel oracle. Algebraic oracle audit: Aaronson–Wigderson separation convention requires NP^tildeA not subset P^A for all A,tildeA to algebrize; Thm 5.1 exhibits NP^tildeA=P^A for PSPACE-complete A with its multilinear extension. New finite arguments remain valid for coefficient tables induced by arbitrary oracle implementations; no source conversion exploiting a special ordinary nonalgebrizing property derived. Exact parity oracle countermodel by itself is not a countermodel to every algebraic-oracle variant (indeed multilinear evaluation over suitable fields can reveal aggregate parity); do not overclaim. Natural proofs: no unconditional constructive large useful property against all small ordinary circuits established; conditional PACOV counting and scoped code properties do not establish one. No ETH/SETH or cryptographic assumptions.

## 7. Executed finite audit and next target

Reproducible Python exact finite enumeration (seed 2729), 160 random matrices with arbitrary nonlinear integer costs normalized to [0,1], 5 paired equality controls, 7 parity-code controls. 29,677 assertions: 172 quotient size, 8,648 weighted repair, 8,648 block-count repair, 8,648 exact radius witnesses, 960 arbitrary nonlinear cost, 2,081 reservoir bounds, 5 sharp paired equalities, 7 parity quotient and 508 parity residual cases; zero failures. Script block_quotient_repair_audit.py delivered with run. Numerical sampling rates proved symbolically, not independently tested in this audit. No claim finite tests establish asymptotic source acquisition.

Next smallest target: derive a genuine compact, source-authenticated repair reservoir or small weighted block covering radius on the actual canonical PACOV verification source, while retaining its constant gap and local observation rank. Work backward from necessary high-defect condition t>gamma N/2 when local gaps vanish: seek actual low-cost correction directions, not just low local rank or syntactic block decomposition. If low-radius fails, investigate relational volume U2725 to exploit forced global coupling without assuming it computes hard-table bits. Neither branch currently closes.

References (reviewed primary passages and related literature):
- U2714 original https://github.com/j15marti/pvsnp/blob/5f56303e6898f985c6de33dc9fdc6f88f66d8f67/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-15_021630Z_adaptive_block_angular_rank_banks.md ; M49 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-06_M49_PACOV_PARTIAL_AUTHENTICATION_COVERAGE.md .
- Elimelech, Firer, Schwartz (2021), Generalized Covering Radii of Linear Codes https://www.ece.mcmaster.ca/~schwam10/publications/MSjrnl55.pdf (related covering-radius literature; elementary proof here).
- Hoeffding 1963 https://doi.org/10.1080/01621459.1963.10500830 ; Shapiro 2006 On complexity of multistage stochastic programs https://bpb-us-w2.wpmucdn.com/sites.gatech.edu/dist/4/1470/files/2021/03/MP-com.pdf (related conditional sampling); Lautemann 1983 https://doi.org/10.1016/0020-0190(83)90044-3 .
- Beigel and Maciel, Circuit Lower Bounds Collapse Relativized Complexity Classes (1998 abstract, 1999 work) https://citeseerx.ist.psu.edu/document?doi=45542a53d4aef17836e344f48a7abecadd4a317e&repid=rep1&type=pdf#page=8 ; oracle result cross-checked against https://www.cs.umd.edu/~gasarch/open/oracles.pdf sec 4.4.
- Williams ICM survey Theorem 5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf (p17), alternation trading Thm 4.11 https://people.csail.mit.edu/rrw/automated-lbs.pdf (p18); FLMV https://lance.fortnow.com/papers/files/tst.pdf .
- BGS https://doi.org/10.1137/0204037 ; Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf Thms 5.1,5.3 (p23); Razborov–Rudich, Natural Proofs (1997).
