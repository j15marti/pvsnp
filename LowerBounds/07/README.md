# 07 | Communication, storage, advice, coding and interfaces

[All classes](../README.md) · [Plain-text registry](../LowerBounds.txt) · 159 entries

| Proof | Source | Lower bound and restrictions |
|:--|:--|:--|
| [LB070001](LB070001.md) | U0136 | In the Hamming-ball syndrome family, every attainable g-region partial sum has minimum rejecting projection rank exactly m−g, so all tests with g+q&lt;=m−1 pass. |
| [LB070002](LB070002.md) | U0239 | The two-point width-four family requires k=Θ\_t(2^(m/floor(t/2))) bits for a common linear sketch and degree-t detector, with quadratic optimum 2^m−2. |
| [LB070003](LB070003.md) | U0414 | For a payoff on h interface bits with common period space P, a summary supporting every additive continuation needs at least h−dim P bits and the linear quotient attains the bound. |
| [LB070004](LB070004.md) | U0432 | A constant-work-memory machine whose unique rejecting choice string equals its input has instances requiring almost-linear ordinary choice-circuit size, while an input-aware decoder remains easy. |
| [LB070005](LB070005.md) | U0469 | For affine recovered vectors the minimum separate message lengths equal the two private coefficient ranks, while the INDEX selector needs an entire array message despite a one-bit output. |
| [LB070006](LB070006.md) | U0484 | For uniform raw bits, any signature making full linear observations conditionally independent needs at least dim(U intersect V) bits, achieved by their common functional quotient. |
| [LB070007](LB070007.md) | U0505 | Among outputs of length h+2, some string has conditional Levin cost greater than h, and bounded program enumeration finds one in 2^O(h) times a polynomial in the conditioning input. |
| [LB070008](LB070008.md) | U0535 | When the sender input cannot be reread and the output has 2^r possible values, exact recovery requires ≥r message bits and local physical growth costs Ω(r²) cumulative footprint. |
| [LB070009](LB070009.md) | U0599 | For a planted-prefix table, exact coverage by encoded predictors requires description length at least the number covered up to logarithmic overhead. |
| [LB070010](LB070010.md) | U0601 | On a suitably completed finite table, sound independent parity predictions require description length at least their rank up to the calibration overhead. |
| [LB070011](LB070011.md) | U0602 | Hypercontractive tails yield a finite table where every length-ell predictor of distinct width-w parities satisfies squared correlation at most 4(2ell+3)^w times its answered count. |
| [LB070012](LB070012.md) | U0603 | Partitioning answered parity rows into K independent classes gives subgaussian correlation variance KC and a finite simultaneous calibration bound delta² C/K≤4(ell+3). |
| [LB070013](LB070013.md) | U0605 | On a common finite table, causal list predictors require code length covering the binomial tail cost of their hits up to the stated overhead. |
| [LB070014](LB070014.md) | U0606 | For adaptive bit predictions committed before disclosure, code plus message length must cover the Hamming-ball surprise up to the simultaneous calibration overhead on a finite table. |
| [LB070015](LB070015.md) | U0608 | For parity predictions independent of prior disclosed rows, a finite table forces code plus message length to cover the entropy deficit up to the stated overhead. |
| [LB070016](LB070016.md) | U0865 | The counting argument supplies one table whose every nonempty orbit-block subset has the stated near-full time-bounded conditional description length even given its complementary blocks. |
| [LB070017](LB070017.md) | U0896 | For any fixed side input, decoder and numerical time cap, one m-block table makes every nonempty block subset require at least its total bit length minus the stated subset-index overhead in time-bounded conditional description length. |
| [LB070018](LB070018.md) | U0927 | For every fixed theta&lt;1, no map gives every explicit Boolean circuit an equivalent standalone binary description of length at most the circuit encoding length to the power theta, even with unlimited computation. |
| [LB070019](LB070019.md) | U0973 | Any deterministic summary sufficient for every legal future continuation must distinguish all continuation-equivalence classes, and therefore needs at least log2(kappa) bits. |
| [LB070020](LB070020.md) | U0978 | Two deterministic executions with identical retained state, identical legally accessible source information and identical future inputs cannot produce different continuations, so an exact continuation summary must retain or recover every relevant distinction. |
| [LB070021](LB070021.md) | U0987 | A hash index with exact verification cannot merge distinct semantic classes, so it retains all R distinct representatives independently of the hash width. |
| [LB070022](LB070022.md) | U0988 | For the unique-witness unit-CNF family, an h-bit summary and q named restrictions leaving at most ell free variables can cover all witnesses only if h+log2(q)+ell&gt;=n. |
| [LB070023](LB070023.md) | U1032 | An exact source-free uniform decoder of every response in the terminal-linear permutation QBF family needs worst-case descriptor length at least log2(m!)-1 bits. |
| [LB070024](LB070024.md) | U1062 | Every intact-packet binary hierarchy of the k-by-k Tseitin torus exposes at least 2^(k/2) attained rows at a raw local boundary on either truth label. |
| [LB070025](LB070025.md) | U1083 | For the specified prefix-advised online replay family with r exits, e errors and charged description length K, every allowed replay satisfies 2^K sum\_{i&lt;=e} binom(r,i)&gt;2^r. |
| [LB070026](LB070026.md) | U1092 | In the specified accepting cross-cut replay, a D-bit descriptor and q foreign probes must satisfy D+q&gt;=m log2(4/3), with D&gt;=m(1-H2(q/m)) for q&lt;=m/2. |
| [LB070027](LB070027.md) | U1095 | Soundly routed labels for K distinct canonical table points with e first-representative errors require B&gt;=K-log2(sum\_{i&lt;=e} binom(K,i))-2m-2. |
| [LB070028](LB070028.md) | U1121 | Without history side channels the exact persistent strategy checkpoint needs chi(G) states and ceil(log2 chi(G)) bits. |
| [LB070029](LB070029.md) | U1122 | Optimal randomized causal endpoint discrimination with q labels has minimum error (1-gamma\_q)/2 for the specified max-min edge-separation value gamma\_q. |
| [LB070030](LB070030.md) | U1124 | A k-block two-rail decoder of length ell on the matched canonical table must satisfy c-log2 V(c,e)&lt;ell+2m+4 for coverage c and errors e. |
| [LB070031](LB070031.md) | U1129 | In the causal profile model exact deterministic communication with Bob output and exact one-way summary both require ceil(m log2 K) bits. |
| [LB070032](LB070032.md) | U1150 | For the canonical hard truth table, an s-bit shared affine-fact generator of rank r with at most e basis errors must satisfy r-ceil(log2(sum\_{j&lt;=e} binom(r,j)))&lt;=s+2(m+1). |
| [LB070033](LB070033.md) | U1151 | When right contexts can pin a point and no left rereading or feedback is allowed, an exact one-way subspace-interface message requires at least 2^r bits. |
| [LB070034](LB070034.md) | U1159 | At least three quarters of the stated seeds rule out three-quarter agreement by every encoded decoder pair within the specified description cap for the canonical table. |
| [LB070035](LB070035.md) | U1162 | The exact context-independent XOR support message requires K bits to distinguish all 2^K-1 nonempty supports under the allowed fixed equality contexts. |
| [LB070036](LB070036.md) | U1167 | Deterministic one-way export of the guarded CNF separator without other source access needs exactly M=2^(b-1)-1 bits. |
| [LB070037](LB070037.md) | U1199 | Under the fixed replay clock, complete deterministic OR-list or XOR-list strategy code requires W&gt;floor(Delta)-3 bits for the corresponding ambiguity deficit. |
| [LB070038](LB070038.md) | U1204 | For a hidden uniform L-bit truth table and a late independent selector, exact retained state requires L bits, while average error epsilon requires L(1-h2(epsilon)) information bits and the corresponding charged idle-gap cumulative memory. |
| [LB070039](LB070039.md) | U1231 | Exact catalytic cache restoration with subsequent binary source probes requires s+E[q]&gt;=H(Y) and worst-case s+q&gt;=log2(range size). |
| [LB070040](LB070040.md) | U1245 | For the stated approximate mismatch model the total error over s targets is at least s(s-1)/2+sum\_{j&lt;s} parity(j), attained at every s. |
| [LB070041](LB070041.md) | U1248 | For the constructed length-local oracle and D=2^n an exact short-access decoder needs more than D-ceil(3log2(n+2))-2 bits. |
| [LB070042](LB070042.md) | U1267 | A fixed finite-group compiler passing the stated short inverse, multiplication, commutator and nonidentity tests must contain 2^n independent commuting A5 copies and therefore needs at least 2^n log2(60) bits for a globally fixed-width carrier. |
| [LB070043](LB070043.md) | U1282 | A source releasing lambda independent bits per clock tick supplies exactly floor(lambda T) bits of entropy by time T, so serially captured fresh blocks have total length at most the elapsed capture time. |
| [LB070044](LB070044.md) | U1283 | A candidate list of at most 2^w strings chosen before a fresh uniform b-bit block is released contains that block with probability at most 2^(w-b). |
| [LB070045](LB070045.md) | U1284 | If arbitrary coordinates of an unavailable K-bit payload must be decoded exactly from retained state and an r-bit side channel, some side-information fiber requires at least K-r retained bits. |
| [LB070046](LB070046.md) | U1285 | A late permutation of payload addresses preserves the K-r no-reread state lower bound whenever the legal challenges can reach every payload coordinate. |
| [LB070047](LB070047.md) | U1350 | Exact two-party equality modulo a public codimension-k binary subspace requires at least k complete transcript bits on average over the uniform equality diagonal, including all remote information and metadata. |
| [LB070048](LB070048.md) | U1361 | A faithful fixed-width code for r live nonzero w-bit words at U addresses requires at least log2(binom(U,r)(2^w-1)^r) bits over the full state class. |
| [LB070049](LB070049.md) | U1369 | Without source reacquisition, a reusable summary distinguishing q continuation histories needs at least log2(q) bits, and full reconstruction of uniform k-bit data from an s-bit cache plus adaptive w-bit reads requires s+w E[Q]&gt;=k. |
| [LB070050](LB070050.md) | U1524 | A sound hard-table acceptor with independent private matching/reset scopes and repeated labels requires e+b(w+floor ln(1/δ))&gt;h0=Θ(n log n). |
| [LB070051](LB070051.md) | U1544 | For the specified locally factorized two-sided admission, common header and challenge-receipt cap L must satisfy L≥r\_min+log₂ δ at projected coverage δ. |
| [LB070052](LB070052.md) | U1577 | Exact no-reread parity-response summaries on the authenticated triangular stream need m bits despite a common all-cut rejection invariant. |
| [LB070053](LB070053.md) | U1603 | At active scale 2^r=Θ(s²), deterministic semantic descriptions covering every size-s competitor need Ω(s log s) bits in the worst case. |
| [LB070054](LB070054.md) | U1688 | Under the stated volume bound, a clocked code with subpower 2^b and other compact parameters cannot attain 1/u true-ball density on every prescribed canonical K₀-subset. |
| [LB070055](LB070055.md) | U1705 | Block-factored noisy affine label charts on the canonical hard source cannot meet the required likelihood gain on every K₀-subset with subpower 2^b, 2^τ and other compact parameters. |
| [LB070056](LB070056.md) | U1716 | Complementary truth-table factors require an exponentially large Boolean message at the prescribed two-piece separator in the forbidden-mask network. |
| [LB070057](LB070057.md) | U1760 | A functional chart for the paired-write NTM’s reachable tapes at one header requires Θ(H) parameter bits or equivalent chart-selection capacity. |
| [LB070058](LB070058.md) | U1765 | Under subpower clocks and amplification, conditional descriptions below (1−ε)log₂ s bits miss the required inclusion quantile on ≥(1/3−o(1))s positive canonical inputs. |
| [LB070059](LB070059.md) | U1778 | On ≥(1/3−o(1))s common positive canonical inputs, each subpower-capped anchor-blind program averages success ≤(1+o(1))s^(−1+ε) for exact restrictions. |
| [LB070060](LB070060.md) | U1789 | Exact source-blind validity summaries for K valid Boolean read keys require ceil(log₂(3^K+1)) fixed bits without log access. |
| [LB070061](LB070061.md) | U1805 | Exact contextual summaries of fixed-trace reads and writes over K typed keys with q symbols need (q²+q+1)^K+1 distinct classes. |
| [LB070062](LB070062.md) | U1816 | Affine tag requests with specified side coordinates need linear payload equal to completion minrank, and arbitrary advice covering fraction δ needs ≥dim Cl(W)−dim W+log₂ δ bits. |
| [LB070063](LB070063.md) | U1857 | Exact context-blind joint semantic states for threshold-sized circuits with singleton continuations require Ω(s log s) bits. |
| [LB070064](LB070064.md) | U1873 | Source-blind auxiliary rules covering the worst case of the near-threshold hard shell require ≥s/4−o(s) bits under the specified field and subpower transcript and advantage caps. |
| [LB070065](LB070065.md) | U1879 | Exact random-access sliding-window distinct-count parity with polynomial clock and time plus space exponents &lt;2 needs Ω(m) external bits on 1−o(1) of uniform inputs. |
| [LB070066](LB070066.md) | U1924 | Adaptive serialized MCSP queries on SAT equality require Ω(m) combined source-crossing, reply, abandoned-work and framing cost on accepting diagonal runs. |
| [LB070067](LB070067.md) | U1941 | Bitwise-OR sketches distinguishing all co-singleton masks need at least 2^n−1 bits even given their counts. |
| [LB070068](LB070068.md) | U1973 | The two-half width-three QBF2 family with log log M+O(1) shared inner bits needs Ω(M/log M) deterministic cut communication even on NO. |
| [LB070069](LB070069.md) | U1985 | Shared binary affine keys strictly preserving semantic lexicographic order on cap-n functions need ≥2^(n−1)+1 bits. |
| [LB070070](LB070070.md) | U2018 | Fixed source-independent decoders covering all D! owner maps in the factored YES permutation family need Ω(D log D) description bits. |
| [LB070071](LB070071.md) | U2027 | For partitioned MCSP controllers on the stated disjointness families, charged switch and crossing-stream cost must meet the randomized communication lower bound. |
| [LB070072](LB070072.md) | U2034 | On complementary QBF2 scenario unions, d-output self-contained feature codes need H+1+2^d≥N and sound deterministic checking needs Ω(N) inspections. |
| [LB070073](LB070073.md) | U2109 | With exact high mode and subunit hybrid score, length-wide full-key hitting sets for the specified diagnostic require Ω(M/polylog M) serialized bits. |
| [LB070074](LB070074.md) | U2123 | With exact high mode at subunit hybrid score, length-wide signed repair requires Ω(M/polylog M) bits and M^(1−o(1)) gates in the specified encoding. |
| [LB070075](LB070075.md) | U2173 | Every winning table on the generated TRUE QBFs differs in &gt;⌊N/4⌋ bits from any ⌊N/16⌋-bit program and advice decoded within N^ε steps per bit. |
| [LB070076](LB070076.md) | U2209 | On the k-bit split inner-product diagnostic, complete factored admission needs K≥(2^k+1)/2 reusable records for FALSE or ≥(2^k−1)/2 for TRUE. |
| [LB070077](LB070077.md) | U2220 | Rank descriptions covering arbitrary explicit permutation orders need Ω(N log N) bits even on dense cap-n YES tables. |
| [LB070078](LB070078.md) | U2234 | Covering all N! permutation orders by p-lane shuffle descriptors requires H+N log₂ p+1≥log₂(N!). |
| [LB070079](LB070079.md) | U2252 | Independent-row OR-of-MCSP inputs require Ω(Dg)=M^(1−o(1)) combined explicit routed and residual dense mass even with unlimited raw reads. |
| [LB070080](LB070080.md) | U2272 | Arbitrary literal table headers force some self-contained accepting-branch indices of serialized length Ω(2^k) under the specified cut interface. |
| [LB070081](LB070081.md) | U2287 | Faithful native universal-tape generation with the stated paid projection test needs total seed width W+U≥N for family-sound complete acquisition. |
| [LB070082](LB070082.md) | U2288 | Under affordable projection checks, relational native-tape generators with fiber cap B need W+U+log₂ B≥N even when receipts are wider than N. |
| [LB070083](LB070083.md) | U2289 | For adaptive Q1 tails with affordable all-positive replays and subunit Σ₂ shadow, complete sound acquisition requires W+U+Z+⌈log₂ max(1,K)⌉≥N. |
| [LB070084](LB070084.md) | U2290 | Faithful native-fiber substitution with subunit nonemptiness and minimum-membership tests requires W+U≥N for complete sound Q1 acquisition. |
| [LB070085](LB070085.md) | U2292 | Under subunit nonempty replay, canonical tests and the stated quantified shadow, adaptive relational acquisition needs seed bits plus log request count ≥projection width. |
| [LB070086](LB070086.md) | U2330 | For arbitrary inconsistent blocks of minimum conflict g and batch cap B, exact nonlinear binding needs ⌈g/B⌉ cells and max(0,g−B) adaptive block observations. |
| [LB070087](LB070087.md) | U2381 | Split-parent fractional receipt policies require M^(1−o(1)) cost per success when witness-blind, or M^(1−θ−o(1)) with M^θ common summary bits. |
| [LB070088](LB070088.md) | U2395 | Given the specified canonical bit evaluator, common explicit sound partial banks for the calibrated one-bit native strategy require Ω(N) mass. |
| [LB070089](LB070089.md) | U2458 | A canonical table has relative error &gt;1/4 against all S-bit totalized public-coin descriptions under the specified unary padding and round caps. |
| [LB070090](LB070090.md) | U2459 | With polynomial next-message circuit caps, a canonical arbitrary-round table is &gt;1/4 distant from every capped public-coin description. |
| [LB070091](LB070091.md) | U2460 | In separated causal equality on D objects with diagonal completeness c and cross soundness s, shared-prefix capacity on any leaf mass &gt;1−c+s is ≥ceil(log₂ D). |
| [LB070092](LB070092.md) | U2492 | A cap-free canonical L-bit family disagrees with each totalized public-coin description of length ≤S on &gt;L/4 inputs, even with unbounded causal policies. |
| [LB070093](LB070093.md) | U2502 | Matching all t-bit marginals on the literal independent GOS grid requires entropy ≥max(t,log₂ Σ\_{i≤⌊t/2⌋} binom(P,i)) for t≤P. |
| [LB070094](LB070094.md) | U2515 | For the raw GOS parity-grid DAG with raw anchors and indegree d, minimum KL deficit equals the number of groups with &gt;d+1 unanchored bits. |
| [LB070095](LB070095.md) | U2611 | On good rows of a fooling bank, error-free Q\_d predictors covering c bits require description length ℓ&gt;c−L with the stated dyadic union overhead L. |
| [LB070096](LB070096.md) | U2628 | For sufficiently large fields, on ≥3/4 of N-bit sources a partial Hadamard predictor meeting coverage c₀/2 and advantage η₀/4 needs &gt;N−ceil(log₂(64/(η₀²c₀)))−4 bits. |
| [LB070097](LB070097.md) | U2636 | With linear left-kernel distance and uniform capacities, constant exact unit-refutation packing mass requires Ω(M) bits of pin entropy loss. |
| [LB070098](LB070098.md) | U2637 | On typical Reed–Solomon sources, full-recall relation codes need ℓ+L≥Σ log₂(q/l\_z) over the t smallest fibers, t≤k, with the specified union overhead L. |
| [LB070099](LB070099.md) | U2657 | For independent bit clusters of size &lt;K on the outer GOS polynomial law, mean fold-bit advantage ε needs conditioning surprisal ≥2Nℓε² nats. |
| [LB070100](LB070100.md) | U2670 | For the colored cube syndrome game at score λ&gt;1/2, the conditional accepted law has Shannon entropy ≥m(2−1/λ) bits. |
| [LB070101](LB070101.md) | U2674 | In stochastic minimax MDS omission, thin hits are typically excluded for σ+θ+μ+α/g&lt;1 at suitable field scale when selection information is ≤α ln K+o(ln K) and gap is g. |
| [LB070102](LB070102.md) | U2675 | In minimax MDS omission, retention below fraction θ of required coverage forces successful-read information ≥(1−θ)g ln(k/(ht))−ln 2 at gap g. |
| [LB070103](LB070103.md) | U2679 | Every uniform-credit router for the copied-input d-stage OR incidence game with opposed pins needs ticket width b≥d, even for a selected seed subset. |
| [LB070104](LB070104.md) | U2688 | With one common adaptive linear MDS transcript and B nonlinear side bits, weighted variable-list retention U satisfies E exp(hU−h ln(1+λ)−d̄ ln((1+λq)/(1+λ)))≤2^B. |
| [LB070105](LB070105.md) | U2692 | For d fixed nonsystematic MDS sites with d(t+1)≤k and t deterministic adaptive reads per site, simultaneous success p requires common nonlinear summary range M≥p q^d. |
| [LB070106](LB070106.md) | U2694 | For global MDS gap verification with a frozen maximizing policy, its full bit cost is ≥Δ−log₂ q, using the neighbor-gap entropy deficit Δ from rejecting reads. |
| [LB070107](LB070107.md) | U2696 | For MDS positive relative certificates at fixed width t≥1, constant coverage and success with q=k^F, F&gt;1, force log\_q M≥k−O(1+k^max(0,1−(F−1)/t)) common symbols. |
| [LB070108](LB070108.md) | U2702 | For q=k^F, F≥3, packed MDS soft likelihood excludes sparse selectivity when max(σ,β)+δ+μ&lt;1 and ζ+δ&lt;1 for code, side, read, inverse coverage and rank exponents. |
| [LB070109](LB070109.md) | U2710 | For noisy MDS recall with fixed width t, constant success and coverage, J=O(k^γ) and q=Θ(k^F), F&gt;1+γ, common summary and code require k−o(k) field symbols. |
| [LB070110](LB070110.md) | U2723 | Chronological affine MDS prediction with nonlinear observations incurs Pr[any code/prefix gain G−(J−I)≥(S+1)ln2+x]≤exp(−x) for code cap S. |
| [LB070111](LB070111.md) | U2726 | For polynomial field size, MDS reward ratio R≥k^(1+Δ), Δ&gt;0, and support width o(log k), constant success requires ≥k−o(k) common information and code symbols. |
| [LB070112](LB070112.md) | U2732 | For adaptive joint MDS routing up to k sites, any compatible leaf with score product ≥2^G has union probability ≤2^(S+B+1−G) at code cap S and prefix-free transcript cap B. |
| [LB070113](LB070113.md) | U2733 | For causal MDS routing on εk fresh sites, retained selectivity ≥k^ν on fraction k^(−μ), ν&gt;μ, is typically excluded if code plus paid bits are o(k^(1−μ) log k). |
| [LB070114](LB070114.md) | U2738 | There is an R-bit source on which every eligible ℓ-bit clocked causal protocol with ℓ≤R has prefix capital &lt;2^(ℓ+2ceil(log₂(ℓ+1))+8). |
| [LB070115](LB070115.md) | U2741 | For polynomial q, MDS noisy support with constant robustness, width o(log k) and reward R≥k^(1+Δ), Δ&gt;0, constant success requires ≥k−o(k) combined code and summary symbols. |
| [LB070116](LB070116.md) | U2747 | The exact minimum common-state count for nonlinear independent local rectangles covering linear image V equals q^(dim V−Σ dim K\_i), with K\_i private block spaces. |
| [LB070117](LB070117.md) | U2751 | Diffuse stochastic minimax verification with uniform one-read inclusion, A≤K/2 and constant gap requires Ω(K) minimizing-message bits. |
| [LB070118](LB070118.md) | U2757 | For stochastic MDS summaries with constant posterior robustness, polynomial q, R≥k^(1+Δ) and width o(log k), constant success requires Ω(k log q) expected information. |
| [LB070119](LB070119.md) | U2759 | With perfect per-state completeness, fixed local read cap and linear dual distance, constant target gap requires Ω(N) common label bits even at subexponentially small coverage. |
| [LB070120](LB070120.md) | U2760 | For noisy width-s observation hulls on a t-wise uniform source, log₂(K/γ)≥λ min(ceil(D/s),floor(t/s)) whenever δQ^s/ρ&lt;a&lt;1 with the specified λ. |
| [LB070121](LB070121.md) | U2765 | At the zero-soundness MDS access threshold with uniform raw basis sampling, minimizing bits W≥(K−A)log₂((M−A)/(K−A−1))−log₂(q/(q−1)). |
| [LB070122](LB070122.md) | U2771 | On the calibrated N-bit table, constant-gap singleton proximity by bounded-clock ratio-of-count scores needs Ω(N) total common description and bin overhead. |
| [LB070123](LB070123.md) | U2775 | For precommitted labels of width-s observation tests rejecting a target ball, I(Y;Z)≥L(1−δ/θ)₊−log₂ C at honest rejection δ with the specified density constants. |
| [LB070124](LB070124.md) | U2780 | For full doubled-degree outer fibers and uniform off-grid line t-subsets with A+t&lt;K, W+N log₂ q−H(μ₋)≥max(1,D/[t(A+1)]) times the binary KL divergence. |
| [LB070125](LB070125.md) | U2786 | On the calibrated table, a sound ℓ-bit predictor pair with separately optimized local policy dictionaries covers at most ℓ+m+2 addresses. |
| [LB070126](LB070126.md) | U2790 | At fixed alphabet and read cap, linear independence and target radius, m=Ω(N) reused-label rounds with fixed relative slack force Ω(N) combined source and coin information. |
| [LB070127](LB070127.md) | U2796 | For batch affine observations and nonlinear auxiliary information, W+B≥2(&#124;p−q₀&#124;−√(Δ ln2/2))₊²/[ln2(ρ+1/m)] at rank contraction ρ. |
| [LB070128](LB070128.md) | U2804 | Under predictable s-read replay without free source replies, I(Y;Z&#124;R)≥L(1−r/θ)₊−log₂ C and I(R;Z&#124;Y)≥m d₂(δ‖r) for actual and frozen rejection δ,r. |
| [LB070129](LB070129.md) | U2808 | For M scored adaptive affine rounds retaining source replies, total source, label and hidden auxiliary information is ≥M d\_Ber(p‖q) against the history-conditioned reference. |
| [LB070130](LB070130.md) | U2811 | With m independent nonmembers and postselected shared label Z before current suffix access, coverage p&gt;a requires I(Y^m;Z)≥m[d₂(p‖a)−D₀] at the given graph leakage. |
| [LB070131](LB070131.md) | U2817 | For K independent predicted binary code rows and q distinct unscored raw reads, innovation count J≥K−max(0,q−d+1) at minimum distance d. |
| [LB070132](LB070132.md) | U2821 | For late independent parity targets and cumulative Fourier-degree-limited observations, advantage ε requires 2^W Λ≥Kε² for W source-label bits and shifted support congestion Λ. |
| [LB070133](LB070133.md) | U2831 | Adaptive Fourier-overlap prediction requires B+I(Z;X,S)+Ψ≥E[r−log Λ−log((K+1)binom(K,E))] with residual rank r and overlap Λ. |
| [LB070134](LB070134.md) | U2841 | For independent uniform Hankel seed and M-bit source held separately, interactive full syndrome prediction at constant success needs M−O(1) crossing bits. |
| [LB070135](LB070135.md) | U2884 | For h duplicated OR levels the exact optimal bounded fair tape requires h−1 bits. |
| [LB070136](LB070136.md) | U2894 | Exact-value conversion of the doubled OR layers to a binary game with fair tape requires R′≥2a+h−2 tape bits. |
| [LB070137](LB070137.md) | U2902 | Every universal native distribution supported on M≤2^s−1 outputs has maximum parity bias ≥√((2^n/M−1)/(2^n−1)). |
| [LB070138](LB070138.md) | U2938 | For g disjoint b-bit parity blocks, partial sub-no-signaling constraints of size ≤t give value 2^−min(g,floor(t/b)), requiring t≥gb to match full value. |
| [LB070139](LB070139.md) | U2950 | Preserving j independent authenticated nonzero Test-7 triples by nonzero additive shifts at success ρ without further queries requires ≥j log₂(q²/(2q−1))+log₂ ρ side bits. |
| [LB070140](LB070140.md) | U2951 | On g disjoint uniform Test-7 triples, conditional independence of P₀ and X given h seed bits forces success ρ≤2^h[1−(1−1/q)^3]^g. |
| [LB070141](LB070141.md) | U2971 | For m abstract nonzero mismatch characters, the worst-case linear-mask zero-policy mass guarantee 2^−floor(log₂(m+1)) is sharp. |
| [LB070142](LB070142.md) | U2977 | Every additive question-local mask has zero-shift mass ≤2^(−max\_{proper S} dim D\_S), sharp for two provers even with nonlinear noise. |
| [LB070143](LB070143.md) | U2978 | A 2^k-attempt rare-event game of value ≤1/8 forces ≥k+1 fractional bits in the specified dyadic upper-potential format. |
| [LB070144](LB070144.md) | U2985 | In the full-projection three-by-two doubling game without the zero gadget, every perfect law requires denominator 2^L after L doublings. |
| [LB070145](LB070145.md) | U2987 | On ≥15/16 of N-bit tables, bounded fixed-depth quantified predictor pairs of length ℓ≤N, coverage C and error η&lt;1/2 require ℓ+2ceil(log₂(ℓ+1))+4≥C(1−H₂(η)). |
| [LB070146](LB070146.md) | U3024 | On ≥31/32 of tables of size N=2^m, joint k-tuple list descriptors with list sizes &lt;2^(d+1) need ℓ+⌈log₂Σ\_{i≤d} binom(N,i)⌉&gt;N−3m−5. |
| [LB070147](LB070147.md) | U3026 | For ≥31/32 of N=2^m tables, exact k-tuple list descriptions of length ℓ≤N/2 and proper-list density ρ require ℓ≥ρ(N−k+1)/k−O(m) for k=poly(m). |
| [LB070148](LB070148.md) | U3027 | For k=m² and N=2^m, proper tuple lists at error 2^(−2k⌈log₂m⌉) require &gt;N−⌈N/√m⌉ description bits on all but a 2^−Ω(N/√m) fraction of tables. |
| [LB070149](LB070149.md) | U3055 | A union of individually sound native-negative receipts in fixed-order width ⌊log n/(log log n)^4⌋ needs label length ℓ≥αn−o(n) for constant density under cap ⌊αn⌋. |
| [LB070150](LB070150.md) | U3164 | Except on &lt;1/16 of tables, every satisfied valid correlated-advice descriptor with packing bound U requires ℓ+2⌈log₂(ℓ+1)⌉+6≥−log₂U even after postselection. |
| [LB070151](LB070151.md) | U3233 | Exact OPS Gap-MCSP separators need ≥(N−L\_K)/2 bit wires across regions of ≤r raw inputs, or ≥N−L\_K output bits for disjoint one-shot summaries. |
| [LB070152](LB070152.md) | U3235 | For 1≤w≤q≤N a fixed-mode cover of the weight-w sparse ball needs w log₂(N/q)+O(w) index bits with ≤q raw parameters plus nonlinear signals per mode. |
| [LB070153](LB070153.md) | U3251 | Covering systematic codewords with ≤t errors off k information coordinates needs 2^k V(N−k,t)≤Σ\_j 2^h\_j V(d\_j−h\_j,t) for affine mode dimensions d\_j and code intersection dimensions h\_j. |
| [LB070154](LB070154.md) | U3290 | For robust central splice cuts in the stated Gap-MCSP orders, deterministic communication c\_j with p common certificate bits and rank-k affine sketch needs c\_j+p+2k=Ω(S). |
| [LB070155](LB070155.md) | U3311 | Exact Gap-MCSP with q≤N^(1−δ) integer histogram scopes and shared preprocessing t+k=o(N) forces almost all raw columns to have incidence ≥3. |
| [LB070156](LB070156.md) | U3326 | For fixed-beta Gap-MCSP with q integer histogram scopes and a shared nonlinear sketch, t+k+L=Ω(N/((q+1)log(q+2))) under the block-collision conditions. |
| [LB070157](LB070157.md) | U3343 | Exact fixed-beta Gap-MCSP via a balanced read-once prefix merge tree needs ≥(log₂P+2)(N−L) materialized bit slots for periodic YES budget P. |
| [LB070158](LB070158.md) | U3379 | For rank-b linear fingerprints injective on the coset-constant YES domain, all but ≤2^(n−ℓ−1) translations require defect ≥(N−b)/(N/K−1), also charged in seed transport. |
| [LB070159](LB070159.md) | October LB-0007 | On the proper width-three family P\_n(a), exact projected witness recovery without source access needs 2^n distinct summaries and exactly n fixed-length bits at optimum. |
