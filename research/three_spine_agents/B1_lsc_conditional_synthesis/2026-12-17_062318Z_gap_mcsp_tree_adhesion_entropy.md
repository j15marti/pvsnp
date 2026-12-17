# B1 | Gap-MCSP tree-adhesion entropy and exact locality scale

Directive 2026-12-16, five-team assignment, Spine 1 locality. B1 (6b1ca40a5d448191917c1c1343082467); original reporting directory retained. Reference intake 2026-12-17 06:23:18 UTC. Continuation of U3233, not a reinitialization. P versus NP OPEN.

## 1. Intake and prior work

Read AGENTS.md, README openings in both repositories, unconditional.txt header, corrections, targeted treewidth/entropy/CM entries and tail through U3248, original U3233 report, U3239 and U3245 mathematical passages, pnp ASYMPTOTIC-CONE5 and CM_Forbidden_Region_Status, and relevant pvsnp latex/semantic_coverage_fwld.tex passages. Recovered both supplied Recursive_Matrix.md and Layout_Bounds.md from the Library (libfile_29dba315d4c8819181d3cd7c8157d686 and libfile_52106c9861988191a14017079a8e9f51); read both. Their hash-occupancy YES distribution, shared-certificate accounting and planar/expander distinction are credited. Prior index includes other code-neighborhood treewidth applications; not an exhaustive historical priority search.

Actual proof passages from all 15 repository streams were retrieved, not merely titles. Latest located report commits UTC Dec17 unless indicated:
A1 06:08:00 db448e4b U3245 sparse-label output entropy;
A2 05:44:25 efe042b0 U3237, newer U3248 3860853b (report timestamp 06:03:34; exact commit time not independently obtained), arborescence batches and 5/3 linear coefficient;
A3 06:23:21 0166085e U3247 fast Pade and binding (three seconds after intake; earlier report at 05:23:29 in window);
A4 06:22:15 5e81252b U3246 canonical ladder;
A5 05:36:45 1ae674cc U3234 guarded clock;
B1 05:30:06 2e6d42bc U3233;
B2 Dec16 15:31:44 d034a380 U3221, approximately 14h51m old, no inference of inactivity;
B3 05:38:28 8fa37dff U3235 mode budget;
B4 05:39:22 e3bde8c1 U3236 shared paths;
B5 05:48:13 1b34965a U3238 joint spans;
C1 05:52:40 af882ff1 U3239 shifted state entropy;
C2 05:59:28 a5cb6ba2 U3242-43 code controls;
C3 05:56:36 788b44dc U3240 sparse YES ball;
C4 05:57:47 22a8e085 U3241 Cartesian controls;
C5 06:04:56 9266fef7 U3244 clock defect.
Commit URLs https://github.com/j15marti/pvsnp/commit/PREFIX . Reference window 05:23:18–06:23:18; fourteen streams with in-window or immediately refreshed evidence and one stale. Separate completed-result requests attempted for all 15: A1 inaccessible, 14 retrieved, 12 truncated, only A4 (Dec17 05:25:08) within intake hour. Other returns Dec16 (UTC): C4 16:03:57, B1 14:31:41, C5 14:03:41, A2 15:15:28, B2 14:27:31, C1 14:46:41, B5 13:47:31, B3 13:34:21, B4 13:42:25, C2 14:50:23, C3 13:54:21, A3 13:17:13, A5 14:29:08. Not full independent recertification of all peer proofs. Focused searches on treewidth of circuits, local oracle merge construction, hardness magnification, and original collapse/relativization literature.

A1's anti-checker address entropy is not decision-circuit entropy. C1's one-pass splicing suggests a tree analogue; A2's new single-graph accounting and countermodel prohibit globally charging repeated conditioning only once across unrelated cuts. A3's source-binding cost differs from decision; B3/C3 sparse rank concerns representation. A4/B4/C4 shared paths and controls defeat marginal overlap summation. C2 code controls warn that sparse acceptance plus local independence alone does not force superlinear gates. A5/B5/C5 native-clock claims are distinct models.

## 2. Unconditional one-sided tree gluing inequality

Fix N=2^n and fixed 0<beta<1, S=N^beta, s=floor(S/(c n)), K=ceil(S)-1 with OPS's constant c. A is the acceptance set of any total exact separator, so F_s subset A subset F_K (arbitrary gap behavior). By encoding bounded-fan-in circuit gate types, parents and output, L=log2|A|<=O((K+1)log(n+K+2))=o(N). No need to calculate L algorithmically.

Consider any finite Boolean constraint system with N distinct raw input bit variables and auxiliary bit variables, fixed relations of finite scope, accepting exactly when some auxiliary assignment satisfies all constraints. This includes deterministic circuits, one relation per gate enforcing its fixed function and one output-acceptance relation. Every input and output pin is explicit; arbitrary fixed oracle functions permitted. The primal graph has every bit variable as a vertex, each constraint scope a clique. A tree decomposition covers each scope in a bag: the variable-occurrence subtrees pairwise intersect and finite subtrees of a tree have the Helly property. Allocate each constraint to such a bag and each raw bit to one home bag.

Delete an arbitrary set E' of tree edges, forming connected clusters. For cluster i let I_i be raw variables whose home is there. For e in E' let S_e be the adhesion (intersection of its endpoint bags). Draw Y supported on A and choose one satisfying extension Z for each Y (finite choice, not an algorithm). Entropies base two.

THEOREM:
    sum_i H(Y[I_i]) <= L + sum_(e in E') H(Z[S_e]).

Proof. Contract clusters to a tree and root it. Sample the full local assignment to variables in the root cluster from its genuine marginal under Z. Traverse outward in preorder. For each child draw its full local assignment from the genuine distribution conditioned on its parent adhesion having the already sampled value. By running intersection, any variable shared with the already processed clusters belongs to the parent adhesion; hence all samples glue consistently. Every cluster has its original marginal: inductively the adhesion has its genuine marginal and the conditional distribution reconstructs the child law. All constraints hold and the resulting raw assignment X is in A. In the entropy chain rule on disjoint home blocks, conditioning on all previous cluster assignments can only decrease entropy relative to conditioning on previous raw blocks. Under that full conditioning the child block has its genuine law conditioned on its parent adhesion. Therefore H(X) >= sum_i H(Y[I_i]) - sum_e H(Z[S_e]); the root has no adhesion charge. H(X)<=L. QED.

This is a single-edge charge, unlike the two incidences in cyclic-region rectangle bounds. Shared bits appearing on several adhesions are still charged at each edge. No statement that arbitrary partitions can charge a global conditioning bit only once. No computational generation of satisfying extensions, sampling or entropy evaluation is claimed.

## 3. Sharp promise-specific treewidth floor

Take b the largest power of two <= s log2(s)/C0 for a sufficiently large fixed basis-dependent constant C0, and k=log2 b. At fixed beta and sufficiently large n, b=Theta_beta,c(S). All functions on k bits have ordinary circuit size O(b/k). Explicit construction: choose low-bit assignment count q dyadic in [k/4,k/2]; generate all low-bit functions via minterms and OR gates using O(q 2^q), high minterms using O(b/q), and combine the appropriate low function for every high row using O(b/q) gates. For large n these fit O(b/k), including all routing and fixed-basis constant factors. An arbitrary binary linear hash h from n bits to k bits costs O(nk) gates, using a constant-size XOR implementation. Thus for any h and b-bit z the table Y[x]=z[h(x)] is a genuine YES; choose C0 large enough for all fixed beta, eventually n sufficiently large (k/log s tends to one).

For any fixed raw partition I_i with d_i<=b, choose random linear h. Distinct address pairs collide with probability 1/b. Expected sum of distinct buckets over blocks is at least N-sum_i binom(d_i,2)/b>=N/2. Fix a hash attaining this, choose z uniformly. Marginal entropy is exactly the number of distinct buckets per block. Thus sum_i H(Y[I_i])>=N/2. Hash selection depends on the partition, not on the actual table. No free input-dependent advice. Explicit sampling costs nk hash bits, b seed bits and N output bits, O(N poly(n)) straightforward bit work; it is only a proof distribution.

Write t=tw(primal)+1, maximum bag cardinality for an optimal decomposition. Put h0=floor(b/3). If t>=h0 the desired bound is immediate. Otherwise root and binarize the decomposition tree by copying bags (linear node overhead, no width increase), putting each raw home weight on one original or copied bag. Every weight <=t<=h0. Process bottom-up, cutting off a connected residual whenever its home weight reaches h0, except at root. Each detached residual has weight between h0 and 3h0 because there are at most two child residuals of weight <h0 and one bag weight <=h0. Root residual weight <=3h0 too. There are at most N/h0 cut edges since detached home sets are disjoint. Apply the theorem with the hash distribution for this partition. Each adhesion has at most t bits, giving
    N/2-L <= sum_e H(Z[S_e]) <= |E'| t <= (N/h0)t.
Thus in all cases
    tw(primal)+1 >= floor(b/3)(1/2-L/N) = Omega_beta,c(N^beta).
This holds for every finite exact promise separator in this model, including existential Boolean CSPs, arbitrary fixed local relations, arbitrary gap completion, no restrictions on uniformity, total size, fanout or depth.

Ordinary undirected wiring skeleton: include ALL raw vertices. If scalar gate fan-in at most f, expand each bag by the parents of every gate in it. Width cardinality at most (f+1)(tw(wiring)+1). Connectedness follows because for a vertex v the additional child-gate subtrees each intersect its original subtree (the wiring edge is covered). All gate relation scopes are now covered. Therefore
    (f+1)(tw(wiring)+1) >= floor(b/3)(1/2-L/N).
In particular binary circuits have wiring treewidth Omega_beta,c(N^beta). This is not a claim about treewidth definitions that omit inputs. Compared with U3233, no polylog loss from the r-wise independence parameter; the exact exponent is beta. Neither result is a superlinear general SIZE bound.

## 4. Adversarial test: matching upper in the local oracle model

Use exact MCSP<=s as one allowed completion of the gap. Padded circuit code of length b0=Theta((s+1)log(n+s+2))=Theta_beta,c(S) includes types, parents, output, validity bit. Use a balanced binary merge tree on dyadic prefix subcubes; bottom blocks have Theta(b0) raw bits. Each leaf macro returns the lexicographically least padded valid s-gate description extending its restriction, or failure. Each internal macro reads both child codes, their prefix positions (fixed tags), and returns the least code extending the union or failure. If a child failed, propagate failure. The child code need only be correct on its own subcube; no uniqueness of global extension assumed. Induction gives exact decision at root, including all YES and NO. This is the binary version of the MMW merge idea, not a new unrestricted upper bound. A fixed oracle language for individual output bits can include tagged explicit n,s, prefix, two code strings or the raw block, and output index. Feasibility is fixed Sigma2 (exists bounded code, forall address check); lexicographic selection uses fixed-level PH via minimum condition or polynomially many prefix queries. No growing alternation.

Realize each macro output bit with a scalar fixed oracle gate. There are O(N/b0) macros, O(b0) output bits per macro, O(N) scalar oracle gates, each with O(b0+n) input bits, O(N b0) total bit pins (tags and all copies charged). In a vector macro convention, O(N) inter-macro bit wires, but do not confuse scalar pin costs. For primal decomposition put the inputs and outputs of each macro in one bag; connect bags in merge order, add fixed tags/constants locally or include common constant vertices as needed. All constraint scopes and running intersections satisfied, cardinality O(b0+n). Hence exact promise has a fixed-oracle separator of primal treewidth O_beta,c(N^beta), matching lower order.

Consequently the universal width theorem is sharp against arbitrary fixed small-local oracles. It cannot force larger width without using additional ordinary computation restrictions. Under H=P=NP, the fixed PH bit language has a fixed polynomial ordinary implementation exponent p (increase p to cover compilation from time to gates). Replace each of O(N) scalar gates by O((b0+n)^p) ordinary gates: O(N (b0+n)^p)=N^(1+p beta+o(1)); choosing beta after p achieves arbitrary fixed positive excess exponent. Include interface bits and all internal gates of a single replacement in its own attached bag, giving width poly(b0+n); this need not be O(b0) or o(S). Charge all gates, code lengths, wires and tags; uniform generation, if required for a particular threshold, depends on computability of that threshold, not assumed for arbitrary real beta. Nonuniform statement suffices for OPS.

A general low-gate-to-low-width compiler is false as an assertion about arbitrary circuit wiring: bounded-degree expander-code checkers have O(N) gates and can have large treewidth. This is a structural control, NOT a full Gap-MCSP decision circuit or proof about minimum width across equivalent circuits. Likewise a generic arbitrary oracle truth function can need exponential ordinary implementation by counting. Fixed PH collapse gives polynomial cost only for the specific fixed oracle language, not arbitrary truth functions. A1's Omega(S n) anti-checker address-output information (U3245) is not a decision lower bound and cannot be added to width by free summation.

## 5. Proof DAG and cross-branch checks

Independent unconditional branch:
    OPS promise -> small accepted set + hash-lookup YES family -> one-sided tree-adhesion bound -> Omega(S) primal width -> sharp oracle width scale.
Collapse branch H:
    P=NP -> coNP=P, PH=P at fixed levels, BPP=P by PH containment, NP witness search and explicit minimum circuit synthesis (fixed PH feasibility plus charged prefix search);
    P=NP -> E=NE and EXP=NEXP by time-constructible padding at 2^O(n) and 2^poly(n), fixed solver exponent, explicit input writing paid;
    P=NP -> EXP not subset P/poly (Meyer; Williams survey theorem 5.5), hence NEXP not subset P/poly by equality.
All five jointly equivalent to H. Stronger direct hard E construction under H: at M=2^m, counting supplies table outside circuits of floor(c0 M/m) gates; existence of a prefix extension outside all such codes is fixed Sigma2 on explicit M-scale input, existential table then universal code and deterministic mismatch scan. M prefix queries of polynomial physical cost (one fixed exponent) generate lex-first hard table in poly(M), so its bit language is E with circuit size Omega(M/m). That same table is a NO at N=M for all fixed beta<1; correct separator rejects it, no obligation to construct it, so no same-object contradiction. No exact #SAT, compact implicit histories, growing-level PH, or exponent-independent solver assumed.

    H -> fixed PH merge oracle implementation -> N^(1+p beta+o(1)) ordinary separator.
    Missing transfer: actual ordinary separator of that size must incur superlinear gate cost, or H implies a separator with primal width o(S).
    If one fixed epsilon>0 and all sufficiently small fixed beta exclude SIZE(N^(1+epsilon)), OPS Thm1.4 -> NP not subset P/poly -> P!=NP.
Alternative ASYMPTOTIC-CONE5 target: lower-bound excess g(beta)/beta unbounded on a cofinal fixed-beta sequence, using fixed p before beta. Current bound is on width, not size, and its slope in beta is bounded.

Win-win: low-width branch below the explicit threshold is impossible; high-width branch is compatible with both the oracle construction and conditional ordinary upper bounds. Rejecting only low width does not refute H. Necessary conjunction of H consequences and width bound is consistent with current resource inequalities. Hard E language branch fails the required same-object connection; sparse source recovery and anti-checker output costs do not imply decision synthesis. No contradiction from either exhaustive split.

## 6. Resource and barrier audit

Original physical N truth-table bits, address n=log N, s and S as above. One bit per raw/aux variable, pins explicit, scope clique expansion at most f+1 factor in bag cardinality; no bound on number of bags inferred from width. Binarizing and partitioning a supplied decomposition can be done by a traversal polynomial in its explicit representation size (include copied bags). Optimal decomposition acquisition not claimed efficient or necessary to the lower-bound proof. Glue distributions mathematical only, no runtime or storage saving from sampling. Merge code output O(b0) bits each, O(N) scalar outputs, O(N b0) scalar pin work, arbitrary-oracle internal computation uncharged only in the explicitly restricted oracle model; ordinary replacement charges p exponent. No randomized checks. No free re-use of information across edges.

- Circuit size: width<=#vertices, giving no superlinear floor; ordinary essentiality gives at most a linear-scale argument, peer A2 U3248 is a stronger linear coefficient (not independently recertified). Kannan fixed-exponent circuit lower bounds in PH do not give a common same-separator superpolynomial floor. Williams ACC lower bounds concern restricted classes; no conversion to unrestricted circuits here.
- Information transfer: exact inequality above for adhesion bits, including repeated edge charge. Expander control excludes generic conversion from nonlocality to gate count.
- Time-space: FLMV for fixed 1<c<phi excludes simultaneous O(m^c) time and sufficiently small polynomial auxiliary space for SAT; Williams general polynomial product theorem 4.11 excludes c+d<phi in its random access SAT model, and 2cos(pi/7) is a subpolynomial-space time threshold. Lipton–Viglas earlier small-space SAT tradeoff is not a treewidth theorem. Their scale m is physical SAT instance length, not N or n of an arbitrary Gap-MCSP encoding. No matched reduction, same-machine time and space or strict crossing. No numerical extrapolation.
- CM: project original physical live-storage sum_t S_t (including still-needed input) differs from auxiliary state; even linear-time OR may have quadratic input-residence CM under that convention. CM<=T S_max, not reverse. C1 U3239's fixed-order repeated-pass bound not a general circuit evaluation bound; head movement and layout require paid simulation. No such transfer proved.
- Entropy: bit entropies of actual satisfying extension and home marginals, no physical energy/time identification. Local oracle sharpness shows this measure alone insufficient.
- Oracle-Levin squeeze: original manuscript's divergent resource-ratio requirement has no demonstrated time/description-preserving map here; output/address entropy is not time-bounded Kolmogorov complexity of a SAT solver. No uncharged oracle simulation.
- Proof complexity/query/communication/branching programs: existential CSP gluing supplies width floor not proof-length lower bound; any accepting deterministic decision-tree transcript fixes at least N-L bits (accepted subcube), only linear. Fixed-order branching programs from C1 are separate. No unrestricted pebbling/memory-time lower bound.

Ordinary oracle audit: BGS equality oracle (PSPACE-complete) and separating oracle demonstrate pure relativizing P!=NP proof cannot succeed. Gluing works for arbitrary fixed gate relations including oracle queries with explicit pins. Our source promise is ordinary circuit complexity; if source circuit complexity itself is redefined using arbitrary oracles, counting must retain bounded fan-in/charged query encoding. Cannot apply unchanged count to unbounded arity gates counted as unit. No nonrelativizing inference established.

Algebraic oracle audit: AW definition 2.3 uses C^A subset D^tildeA for algebrizing inclusions and C^tildeA not subset D^A for separations. Theorem 5.1 supplies A and multilinear extension tildeA with NP^tildeA subset P^A via PSPACE. Finite field gates encoded as fixed bit relations also obey gluing with charged representation bits. No indispensable inference fails in the required asymmetric extension framework; no nonalgebrization established. Natural proofs: no constructive large useful property against all polynomial-size circuits proved. No cryptographic assumptions used. No circular assumption of the required lower bound.

## 7. Finite tests and next target

Executed local Python audit b1_gap_mcsp_adhesion_audit.py: 121984 glued assignments, 6527 transcript-fiber comparisons, 808 one-sided entropy inequalities, 713 partition-budget checks, 250 hash partition checks, 30720 finite abstract merge tests; no assertion failures. The random ordinary binary DAG tests used networkx approximate primal decompositions, and marginal fibers extracted from global feasible assignments (not independent exhaustive local-feasibility solver). The finite merge uses abstract codebooks, not an actual large MCSP benchmark. Not proof of asymptotic gate complexity.

Iterative changes: attempted repeated cut summation after U3233, rejected globally once charging; adapted C1 conditional splicing to tree clusters; replaced limited-independence marginal scale by the supplied hash-lookup family; tested exact oracle merge upper to determine sharpness and ruled out simply strengthening universal treewidth. Improvement is exact order of primal-width lower bound and one-sided charge on tree adhesions, not an advance in unrestricted exponent. No historical priority claim.

Next test: attempt a decision-specific ordinary gate-to-interface tradeoff for one fixed actual near-linear separator, beyond arbitrary fixed oracle relations. Try coupling A1's sparse-label distribution to A2's same-gate charging, verifying shared raw home blocks and avoiding counting identical signals twice. Sufficient independent target: H yields exact separator with primal width o(S), contradicted by Section 3; or unconditional gate margin g(beta) with g(beta)/beta divergent. Generic high-width/low-size controls and local merge sharpness prohibit claiming this from width alone. Stay on Spine 1.

## References

1. Oliveira, Pich, Santhanam, Hardness Magnification Near State-of-the-Art Lower Bounds, Theory of Computing 17(11), 2021, Thm 1.4 p.6, https://theoryofcomputing.org/articles/v017a011/v017a011.pdf .
2. McKay, Murray, Williams, Weak Lower Bounds on Resource-Bounded Compression Imply Strong Separations of Complexity Classes, STOC 2019, Circuit-Min-Merge, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf .
3. Chen et al., Beyond Natural Proofs: Hardness Magnification and Locality, Proposition 63, https://arxiv.org/abs/1911.08297 .
4. Williams, Algorithms and Circuits survey, Meyer theorem 5.5, and Alternation-Trading Proofs, Linear Programming, and Lower Bounds, theorem 4.11, https://people.csail.mit.edu/rrw/automated-lbs.pdf .
5. Fortnow, Lipton, van Melkebeek, Viglas, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf .
6. Baker, Gill, Solovay, Relativizations of the P =? NP Question, https://doi.org/10.1137/0204037 .
7. Aaronson, Wigderson, Algebrization, definition 2.3 and theorem 5.1, https://www.scottaaronson.com/papers/alg.pdf .
8. Razborov, Rudich, Natural Proofs, https://eccc.weizmann.ac.il/report/1994/010/ .
9. Supplied Recursive_Matrix.md and Layout_Bounds.md, and prior U3233, U3239, U3245, U3248 reports linked above. Classical entropy, tree decomposition gluing and Shannon-style lookup synthesis credited.
