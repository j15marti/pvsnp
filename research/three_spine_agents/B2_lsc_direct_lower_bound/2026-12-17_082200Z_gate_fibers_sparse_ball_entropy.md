# B2 gate fibers: entropy debit from genuine YES Hamming neighborhoods
Directive 2026-12-16, five teams, Spine 2, nonlinear gates. Agent B2 (6b1ca40b0dcc8191b20f0acfae894b79), original directory retained. Reference intake 2026-12-17 08:22 UTC, later peer refreshes included. Continuation of U3266; incorporates and checks the newer A2 U3279. Scoped unconditional finite improvement, NOT a new leading asymptotic coefficient or P versus NP proof. Priority and independent recertification not claimed.

## 1. Intake and provenance

Read current AGENTS.md, pvsnp README, relevant unconditional.txt entries/corrections/tail through U3280, pnp README opening, CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex lines 438–467. Original Gate_Fibers.md root lookup returned 404; complete text recovered from Library, result turn59file0. Starting bound 2G >= 3N-6B-3. U3248, previous B2 U3266, A2 U3259 and newer U3279, C2 U3270/71 mathematical proofs retrieved. Targeted searches of both repos for fiber entropy sparse ball partition, then "fiber" "Hamming ball" "entropy" found related fiber/cache bounds, not an identical joint debit in excerpts inspected; this is not exhaustive novelty verification.

Substantive commit times UTC Dec 17 (not filename times), actual mathematical passages reviewed:
| Agent | At 08:22 intake | Later refresh used | Relevant result |
|---|---|---|---|
| A1 | 08:20:05 36ee5c1a | | U3275 sparse-row Schur hash and dense neighborhood controls |
| A2 | 07:11:26 9e626432 (70m34s old) | 08:30:00 2e3a6652 | U3279 double-raw hit and odd-cycle accounting |
| A3 | 07:13:55 757628b8 (68m05s old) | 08:29:35 db67f444 | U3278 succinct fingerprints, extra parity assumption |
| A4 | 08:21:04 c787ab42 | | U3276 cardinality cofactor projection |
| A5 | 07:20:38 5853382d (61m22s old) | 08:24:26 7b51ee0e | native auxiliary history |
| B1 | 07:32:51 5e73f189 | 08:28:43 674021b8 | U3277 genuine sparse ball in affine sketch fibers |
| B2 | 07:43:41 46a4b117 | | U3266 sign-aware forest |
| B3 | 07:38:38 f0cd455e | 08:31:49 b6405d14 | U3280 omitted-output affine certificates for generators |
| B4 | 07:47:28 b23d6ecf | | U3267 read-once/cofactor reconstruction |
| B5 | 07:50:57 95b06265 | | U3268 central-crossing commutator matching |
| C1 | 07:51:09 8b50fb55 | | U3269 single-work-tape bound |
| C2 | 07:56:54 577d84d2 | | U3270/71 robust Schur controls, noisy affine chart capacity |
| C3 | 08:02:00 000f34ed | | U3273 joint generator incidence |
| C4 | 07:59:35 836c7457 | | U3272 field product retention |
| C5 | 07:58:34 eb3e3ea7 | | zero-sum modular packet certificates |

Commit links https://github.com/j15marti/pvsnp/commit/PREFIX . Twelve of fifteen streams in strict intake hour; all fifteen represented by proof excerpts, three older intake reports refreshed. Separate scheduled-result requests failed 15/15 via one interface; alternate peek gave 15/15 result openings (13 truncated), C5 current at 08:00:27, A5 refreshed at 08:25:52, A4 older 05:25:08, remaining results older Dec16. Repository proof excerpts prioritized. No inference of inactivity; no claim of full independent recertification or exhaustive rereading of all historical manuscripts.

A2's new 635/378 coefficient is the actual benchmark, not 131/78. B1's sparse-ball/sketch theorem motivates using real accepting labels, not arbitrary charts. C2's robust Schur power control establishes why richer low-degree YES subfamilies alone do not force superlinearity. A1's new sparse-row construction gives linear-size restricted controls. A3/B3/C3 generator theorems do not transfer to scalar decisions for free. C1 single-tape lower bound does not transfer to arbitrary circuits. A4/B4/C4 shared reconstruction/high rank not gate superlinearity. A5/B5/C5 native/implicit certificate bounds do not bind ordinary gate count.

## 2. Scoped model and entropy lemma

Let A be the nonempty accepting set of a nonconstant total Boolean function on N physical input bits, |A|<=2^B. Ordinary acyclic full binary basis, free constants, complements and fanout, arbitrary sharing/depth. Work in simplified used cone (no dead, unary, constant or repeated-parent gates). Every essential binary gate is XOR-type or a signed AND-type. Let m and x count nonlinear and XOR gates, G=m+x, u unused raw bits, S shared vertices (fanout>=2), R=G-(N-u)+1 excess pins. Define L=B-u. All logs base 2.

Assume a center distribution C is unbiased r-wise independent (integer r>=4), and every radius-q Hamming ball around every support point of C is contained in A, for integer 0<=q<=N. Let Y independent uniform in the radius-q ball around 0. Then X=C+Y (binary addition) is still unbiased r-wise independent and supported in A, without requiring C+Y's representation unique. Set V(d,q)=sum_{j=0}^{min(d,q)} binom(d,j).

Lemma: for any deterministic label P on A with every actual fiber A_p contained in a coordinate subcube of dimension at most D, define chi(D)=log V(N,q)-log V(D,q). Then
 E_X log |A_{P(X)}| <= B-chi(D).
Proof: conditional on C=c, X uniform on c+ball, and each label occurs at most V(D,q) times there, since coordinates outside its free set are fixed and at most q errors occur inside. Thus H(P|C=c)>=chi(D). Also H(P|C=c)+E[log |A_P| | C=c]<=log|A|, from nonnegative relative entropy against probability |A_p|/|A|. Average. The dimension hypothesis can even be replaced by containment in a D-dimensional affine flat, using an injective pivot coordinate projection on that flat. No assumption of uniformity on A. q=0 recovers the old budget.

## 3. Iteration 1: marked fibers pay a strict entropy debit

U3248/U3259 mark every shared vertex, XOR gate and output; each used raw bit belongs to its first mark along its unique forward path (shared raw marks own themselves). Let p_v be owned raw counts, h number nonempty groups, M number multi-raw groups. Fix the vector of actual marks as label P_M. In each group let L_v be the count of local raw assignments giving the fixed mark with other marks as boundary. Original topological induction, in both directions, gives the exact fiber cardinality 2^u product_v L_v; this is not an independent charging of gates. At a shared raw input L_v=1.

Under X, E log L_v >= (p_v-1)/3 for nonempty groups: in signed monotone pieces each bit's orientation is fixed by the tree, and log fiber >= the minority count d; unbiased pairwise independence gives E d >= (p-1)/3 by variance for p>=4 and direct p=2,3. For an XOR root with two nonempty monotone pieces, their same-output fiber sizes a,b and total sizes P,Q give ab+(P-a)(Q-b)>=2^(d+e+1) from a>=2^d,b>=2^e,P>=2^(d+1),Q>=2^(e+1), by checking rectangle corners. One empty side reduces to monotone. Consequently N-u-h<=3L, and sum_{p_v>=2}p_v<=2(N-u-h)<=6L using the old budget.

For a fixed mark label, each singleton raw group is either fixed or has two choices. At most floor(B)-u singleton groups can be free because the actual whole fiber has size at most 2^B. All multi-raw groups can conservatively be counted in full. Thus define
 D_M=min(N, floor(B)+sum_{p_v>=2}p_v), chi_M=chi(D_M),
 B_M=B-chi_M, L_M=B_M-u>=0.
Then D_M<=min(N,floor(7B-6u)). By the lemma all expected local fiber charges now use L_M rather than L. In particular h>=N-u-3L_M, M<=3L_M, and sum of constant-event probabilities of singleton local maps <=L_M. Good shared vertex is non-XOR owning exactly one raw (including shared raw); its local unary map either constant or fixed signed raw, and error against its ideal signed raw proxy is <=its constant-event probability. Thus total proxy error probabilities <=L_M. The pointwise support bound still uses B, not B_M. Can iterate D_M with the sharper h inequality, but no repeated debit against the same label.

## 4. Iteration 2: selected-tree fiber entropy debit

As in U3248 choose one actual outgoing pin per nonoutput vertex. These edges form a spanning tree of the used cone rooted at output with <=2 children per vertex. With t=floor(r/4), cut K<= (N-u+G)/t tree edges by bottom-up connected partition into groups of size <=w=2t-1 (residual child groups smaller than t). Fix as label P_T the values of all distinct vertices with outgoing crossing pins plus global output. For a group, all its incoming crossing pin values are then determined, and its specified boundary outputs are fixed. Its local raw fiber F_j comprises assignments reproducing these values. Even if quotient groups have cycles, induction on the original DAG establishes exact gluing: the entire label fiber is the Cartesian product of local raw fibers and unused bits. At most floor(B-u) groups have nontrivial F_j; each has <=w raw bits. Thus
 D_T=min(N,u+w floor(B-u)), chi_T=chi(D_T).
One may sharpen D_T by summing only the largest floor(B-u) group raw counts. Use the simpler displayed definition.

U3248 local entropy calculation checked: O distinct charged boundary output vertices <=S+1+K. Let b count bad shared vertices. J arbitrary crossing incoming pins <= b+R-S+2K by designating one unchosen outgoing pin for each good source to carry its ideal signed raw plus a mismatch. Good proxy whose owned raw straddles chosen-tree cut is charged arbitrarily, at most K such sources by disjoint owned paths; chosen crossing pins contribute at most K. External designated proxy raw bits are disjoint from the receiver's own raw group, and together their number <=2w<=r. Thus conditional raw entropy before charging arbitrary pin bits, mismatch bits and specified output bits is exactly the raw count. Sum across groups: u+sum E log |F_j| >= N-O-J-E, where E is sum charged proxy mismatch entropies. Set Delta=(S+1+K-O)+(b+R-S+2K-J)>=0. E<=S H2(min(1/2,L_M/S)) if S>0, E=0 otherwise, by concavity. The new label lemma gives
 b >= 2N-u-B+chi_T-2-3K-E+Delta-G.
These are separate valid inequalities for the SAME graph and SAME X. In particular chi_M and chi_T are not asserted to be independent entropy sources.

## 5. Iteration 3: exact coupling to U3279 nonlinear/XOR accounting

Let d_A be maximum dimension of accepted affine flat, Sigma=m+1-N+d_A>=0, and Lambda=m+1-N+B>=Sigma. Sequentially impose at most one affine equation per nonlinear gate to make one operand constant at accepted assignment, then fix output, proving Sigma>=0. More general simultaneous selected signal sets give gain |T|-|Cset|+|F|<=Sigma where T is nonlinear children of selected Cset, and F selected zero ANDs outside T (fix their controlling operand at ordinary cost). Selected signals already in T can be fixed at one extra equation; no duplicate savings claimed. Use Lambda for exact algebra. Define e_X number empty XOR marks, delta=R+x+1-h-b. As in A2 mark counting delta>=R-S+e_X-M>=-3L_M. Use h bound, m=N-B-1+Lambda and tree bound on b:
 (A') Lambda+delta <=3G-5N+2B+3B_M+5+3K+E-Delta-chi_T.
 (B') S-b >=2N-G+Lambda-B-6B_M+5u-2.
For B', use S-b=h-x-1-(R-S)+delta>=h-x-1-M.

P0 shared with all XOR children, Q0 shared with all nonlinear children, Z XOR gates with no shared parent. Count shared-to-XOR pins at least S-Q0+P0 and at most x-Z+e_X (a XOR with two shared parents has zero owned raws). Since x-S=R-S+B-u-Lambda, and delta>=R-S+e_X-M,
 (Cgen') P0+Z<=delta+Q0-Lambda+(B-u)+3L_M.
For each Q0 source choose two distinct actual nonlinear child pins. The target multigraph has degree <=2; a matching of k edges gives k savings via control-set gain (2k distinct targets, k selected sources, possible overlap not charged twice). Therefore Q0<=3Sigma<=3Lambda, giving
 (C') P0+Z<=delta+2Lambda+(B-u)+3L_M.

Reconstruct weighted target count U3259/U3279. GN good nonlinear shared, GR good raw shared; subscript 1 denotes having a nonlinear child, 0 otherwise. Each GR1 selects one nonlinear child, T targets, multiplicities a_t in {1,2}. T1 targets with nonlinear child, T0 otherwise; W=|GN1|+sum_{t in T1}a_t. At most 2L_M members of GN intersect T: assigned shared raw parent's signed operand zero with probability 1/2 forces constant local unary map. For T0 nonshared nonoutput, its unique XOR child either empty/multi-raw (<=2(e_X+M) such targets), singleton with own bit in target branch (constant with probability >=1/2, <=4L_M such targets), or singleton with own bit in other branch (no shared parent, only one such target per Z). T0 shared subset P0 and |GN0|+|GR0|+2|T0_shared|<=2P0+2L_M by disjointness except GN intersect T overlap. At most 2 raw assignments to final output. Hence
 (D') S-b<=W+2(P0+Z)+4e_X+4M+10L_M+2.

Double-raw improvement from U3279 checked on actual selected edges. Let D count T1 sources assigned two raw parents. Their raw pairs disjoint, each source normalized zero with prob 3/4, no one such source is a nonlinear child of another. Choose one nonlinear child per D source. U children singly occupied, P doubly occupied, D=U+2P. At accepted assignment choose all zero D sources for control, T disjoint selected, all selected zero; each distinct hit child gives one saving. By r>=4 collision hit probability 15/16:
 Sigma>=3U/4+15P/16=15D/32+9U/32.
U3266 sign-aware forest: for one outgoing nonlinear edge per source in GN1 union T1, retain zero sources at a fixed accepted assignment. Acyclic forest outdegree<=1 indegree<=2; a nonroot with two incoming retained edges has a controlling signed operand. Select zero sources, gain target when any selected parent and target unselected or controlling selected parent. All gained targets save one affine equation in topological processing. DP with root states selected/unselected F1/F0, d=F0-F1 in {0,1}, proves 2F0>=edge count+d: leaf zero, one child F0=F0_child+1-d_child,F1=F0_child; two children with designated controlling a, other b, F0=sum F0+1-min(d_a,d_b), F1=sum F0+1-d_a; roots unselected. Hence 2Sigma>=sum zero probabilities over distinct chosen sources. Let q' be single-assigned T1 plus GN1 outside T1, overlap o<=2L_M. Single raw target zero >=1/2, good proxy zero >=1/2-error, total errors <=L_M. Thus 2Sigma>=3D/4+q'/2-L_M. W=2D+q'+o<=4Sigma+D/2+4L_M. Substituting double hit bound gives
 W<=76Lambda/15+4L_M-3U/10.
These two inequalities are on same Sigma maximum, not additive savings from different witnesses.

Substitute W,C' and e_X<=delta+M, M<=3L_M in D':
 S-b<=136Lambda/15+6delta+2(B-u)+44L_M+2-3U/10.
Compare B':
 2N-G<=121Lambda/15+6delta+3B-u+50L_M+4-3U/10.
Use delta>=-3L_M to bound Lambda/delta expression by 121(Lambda+delta)/15+31L_M/5. Substitution of A' and exact symbolic elimination yields
 **378G >= 635N-1493B+858u-665-363K-121E+121Delta+9U/2+1206chi_M+121chi_T.** (1)
At q=0 this is U3279's finite main inequality. All gate/fanout counts actual; no overlapping resource costs added. In addition the E upper bound improves when chi_M positive.

Odd-cycle conditional variant: selected target multigraph consists of paths/cycles, omega=number odd cycles minus number odd-edge paths. Matching size (Q0-omega)/2<=Sigma, so replace C' by P0+Z<=delta+Lambda+omega+B-u+3L_M. Repeat: S-b<=106Lambda/15+6delta+2(B-u)+44L_M+2+2omega-3U/10; 2N-G<=91Lambda/15+6delta+3B-u+50L_M+4+2omega-3U/10. Add L_M/5 to replace by 91(Lambda+delta)/15. Thus
 288G >=485N-1253B+768u-515-273K-91E+91Delta-30omega+9U/2+1026chi_M+91chi_T. (2)
No compulsory small omega proved; clean triangle argument U3279 does not control all bad triangles. No new leading coefficient claimed from (2).

## 6. Full Gap-MCSP promise, magnification, failure modes

Let N=2^n, fixed 0<beta<1/2, s=floor(N^beta/(cn)), reject all truth tables of circuit complexity >=N^beta and accept every CC<=s. c at least the fixed OPS constant. Counting full-basis codes gives B=O(N^beta n)=o(N). Use projected GF(2^n) polynomial code (B1 U3233), uniform coefficients degree<r, r=floor(s/(C0 n^2)), with fixed C0 large enough that address circuit cost <=s/3. Polynomial evaluation via Horner and binary field arithmetic O(r n^2), r-wise unbiased via Vandermonde and a nonzero binary projection. Fix integer h0>1/beta. Split address bits into h0 groups of near-equal length, generate shared partial minterms using O(h0 2^ceil(n/h0))=o(s) gates, then each selected support address costs <=h0-1 ANDs and <=1 XOR for accumulation. With q=floor(s/(4h0)), every error of weight<=q has CC<=s/4+o(s); XOR with center still <=s. Therefore full radius-q balls are genuinely YES, no unproved representation closure assumed. r=N^(beta+o(1)), q=Theta(N^beta/n). D_M<=7B=N^(beta+o(1)) as upper bound, D_T<=u+wB<=N^(2beta+o(1)). Standard binomial bounds V(N,q)>=(N/q)^q and V(D,q)<=(e max(D,q)/q)^q give chi_M>=(1-beta-o(1))qn and chi_T>=(1-2beta-o(1))qn. Thus both new credits Omega(N^beta), strictly positive for large n. They are at most B and hence o(N). If G>=2N the asymptotic gate lower bound is immediate; otherwise K=O(N/r)=o(N), E=o(N). Leading bound remains (635/378-o(1))N; the finite right side improves by 1206chi_M+121chi_T, not necessarily the leading coefficient.

Win-win audit: small versus large local zero coverage is already charged through one Lambda, both compatible with near-linear circuit size. Small omega improves leading constant in (2), large omega not contradicted. Repeated copies of a label cannot yield multiple entropy debits: e.g. acceptance one q-ball, singleton partition has H(P)=log|A| but its repeated joint label has the same entropy, not k times larger. C2 U3270 gives actual robust low-degree/Schur partial-YES code membership circuits with O(N log N) ordinary gates, m=N+o(N), acceptance sparse, growing independence and sparse errors; misses a genuine higher-degree monomial YES. A1 U3275 gives a distinct linear-size partial-promise control. Thus no superlinear conclusion from these partial properties or from arbitrary count of representations. The proof of (1) combines two inequalities derived from actual label fibers, not independent entropy demands.

Joint collapse H=P=NP: PH=P and coNP=P, fixed PH explicit bounded circuit minimization/prefix witness synthesis in polynomial physical input size; BPP=P via BPP in PH. E=NE and EXP=NEXP by time-constructible padding, charge horizon and fixed polynomial simulation. For M=2^n, counting yields tables needing alpha M/n gates for a fixed small alpha. Under H, choose lexicographically first such table via M prefix queries to one fixed Sigma2 predicate (exist M-bit table extending prefix, forall bounded circuit code, explicit disagreement scan), collapsed polynomial exponent fixed before n. This gives uniform bit-access language in E requiring large circuits, consistent with Meyer (Williams Thm5.5). Therefore EXP not subset P/poly and NEXP not subset P/poly under H; H* equivalent H. The hard bit-access family is a NO table, not the scalar separator. No small circuits for this same hard family follow, no hardness-preserving depadding. No #SAT or growing PH consequence assumed.

Implication DAG (P proved scoped, H conditional, O open):
 H -> PH=P, E=NE, EXP=NEXP, EXP not subset P/poly [H, established].
 H -> NP subset P/poly -> for each fixed epsilon>0 near-linear Gap-MCSP separators at arbitrarily small fixed beta [H, OPS contrapositive].
 Full promise -> sparse A and robust r-wise centers [P] -> true label fiber budgets with chi_M,chi_T [P].
 Actual binary graph -> A',B',C',D' and nonlinear hit bounds [P, reconstructed prior lemmas].
 Joint -> (1), (2) [P scoped] -> fixed epsilon power lower bound for every sufficiently small fixed beta [O].
 Fixed epsilon power lower bound -> NP not subset P/poly -> P!=NP [published OPS implication].
 Current linear floor and H upper bounds compatible: N^(1+epsilon)/N tends to infinity for fixed epsilon>0. Neither branch of high/low structural slack yields a matched contradiction. No epsilon shrinking with N or varying solver exponent silently.

## 7. Comprehensive resource/barrier audit

Physical scale N=2^n raw truth-table bits, G actual binary gates, 2G incoming pins with multiplicity. Explicit circuit description O((N+G)log(N+G)) bits. Mark/tree formation O(N+G) indexed operations, bit-addressed list evaluation soft-O(N+G) time and storage; different sequential model needs paid simulation. Exact local fiber counts, maximum affine dimension, entropy and label enumeration can be exponentially costly; used as proof quantities only, not asserted efficient acquisition. Randomness only distribution/existence in proof; no randomized recognition assumed. To generate center table explicitly charge rn seed bits, field setup, O(N r n^2) elementary operations plus N-bit output, noise generation and routing. No free queries or failure path. New quantities are entropy bits, not physical time or energy.

| Region | Exact hypotheses / inequality | Current comparison |
|---|---|---|
| Ordinary circuit | Full binary basis arbitrary DAG, (1) | finite increase, linear asymptotic; no N^(1+epsilon) for fixed epsilon |
| Williams Thm4.11 | Polynomial t,s for SAT in specified deterministic model, t*s=Omega(n_SAT^(phi-epsilon)) all epsilon>0 | no matched SAT time-space pair or physical reduction, no slack crossing. 2cos(pi/7) is stronger small-space time result, not general product |
| FLMV / LV | Deterministic random-access SAT time exponent 1<c<phi forbidden with suitable positive space exponent d; historical small-space sqrt2 bound | no same-execution SAT time and workspace upper. FLMV also nondeterministic c<sqrt2 appropriate d |
| Information transfer | Actual boundary O,J and mismatch entropy, r-wise independent local raw before paying pins | no arbitrary communication/cell-probe layout transfer; no independent charge for reused pins |
| CM | Original pnp CM=sum_t S_t physical live storage including indispensable input; explicit tournament acquisition bound Omega(N^2) assumes explicit cells and constant new dependency acquisition | no execution schedule forced by circuit lower bound; no sequential CM, head move, pebbling or branching-program implication |
| Entropy | True fiber gluing, conditional H(P|C) debit, no assumption independent labels | capacity gains bounded by B, physical-energy/time transfer unproved |
| Circuit size other | Meyer conditional hard E/EXP; Kannan fixed-power hierarchy lower bounds for other languages; Williams ACC class-specific | no same-object upper violation, no general-circuit superlinear transfer |
| Oracle-Levin | Original pvsnp semantic_coverage_fwld proposition Kt<=c(Kt^NP+1) under H with explicitly charged queries; bit-access circuit gives Kt=O(C log(C+n)+log N) | no divergent same-object ratio or semantic output production |
| Proof complexity | No unrestricted proof length bound; C1 U3269 one work tape, CHMY formula/BP/AC0 are separate models | no compatible scalar DAG reduction |
| Natural proofs | Razborov-Rudich constructive large useful properties conditional on pseudorandom hardness | no such property against all P/poly established, no cryptographic assumption |

Ordinary oracle audit: BGS equality oracle A=TQBF gives P^A=NP^A=PSPACE by polynomial-space simulation of polynomially many queries and nondeterministic branches. Arbitrary oracle gates do not admit unit-cost signed binary normalization; even charging their query lengths does not provide a small ordinary implementation. Gate-counting steps rely on ordinary fanin-two physical wires. In algebraic-oracle framework AW Definition 2.3 separation NP not subset P algebrizes only if NP^{tilde A} not subset P^A for all admissible extensions. Theorem 5.1 gives PSPACE-complete A and multilinear extension tilde A with NP^{tilde A} subset P^A; evaluation in PSPACE by summing over Boolean points. Theorem 5.3 conversely separates NP^A from P^{tilde A} for another pair. Arbitrary algebraic evaluations may encode a general multivariate function; ordinary signed-binary gate count/actual pin gluing not inherited. No completed nonrelativizing AND nonalgebrizing separation, merely identification of model-specific steps. No circular inference or ETH/SETH.

Primary literature freshly searched for local Hamming/entropy, gate elimination, magnification and barrier limitations, and refined to check model hypotheses. OPS publisher statement at https://theoryofcomputing.org/articles/v017a011/ (Theorem 1.4, 2021); Williams Meyer Thm5.5 p17 https://people.csail.mit.edu/rrw/ICM-survey.pdf and Thm4.11 p18 https://people.csail.mit.edu/rrw/automated-lbs.pdf and AW Thm5.1/5.3 p23 https://www.scottaaronson.com/papers/alg.pdf visually inspected. FLMV abstract https://lance.fortnow.com/papers/files/tst.pdf ; BGS https://doi.org/10.1137/0204037 ; CHMY https://eccc.weizmann.ac.il/report/2019/022/ ; Find/Golovnev/Hirsch/Kulikov full-basis affine disperser https://doi.org/10.1109/FOCS.2016.19 (does not imply lower bounds for arbitrary sparse acceptance completions); Razborov-Rudich https://eccc.weizmann.ac.il/report/1994/010/. No claim of exhaustive literature review or proof of global novelty.

## 8. Tests, decision and next experiment

Executed B2_sparse_ball_fiber_entropy_audit.py: 235 small actual circuit DAGs (explicit unions of translated radius-one balls and random circuits with nonempty robust centers), 940 actual partitions, 6,888 exact fiber product and coordinate support checks, 17,548 conditional entropy checks, 366 partitions with positive credit, 16 exhaustive signed double-raw hit checks, 2 exact symbolic coefficient identities. Zero assertion failures. Entropy comparisons use floating-point tolerance; product, support, hit and algebraic identities exact. Tests do not constitute end-to-end verification on asymptotic high-wise independent Gap-MCSP separators. New theorem proof depends on reconstructed U3248/U3259/U3266/U3279 inequalities; peer recertification still pending.

What changed: previous U3266 used an accepting law without debiting entropy of the mark/tree labels. Full YES neighborhoods now force the actual label entropy, and produce a strict finite increase over the newer A2 U3279 bound; leading constant unchanged. Avoid summing independent-looking lower bounds for overlapping labels, or treating counting of charts/generators as gate counting. The next smallest target is a conditional-entropy increment lemma for an actual nested refinement of shared boundary labels, not repeated marginal entropy. Ask A2 to check A',B' and the new coefficient elimination; C2 to challenge the conditional increments with robust Schur controls, B1 to test whether actual shared affine sketches isolate genuinely new raw support. Specific finite test: for two partitions of the same DAG, enumerate H(P2|P1,C) and residual support sizes; compare incremental budget with the same physical crossing pins and see whether any forced new labels require nonreusable gates. Repeated partitions immediately fail, so impose genuinely new physical outputs or prove compulsory novelty. No superlinear or P versus NP closure.
