# 06 | Probes, query access, observation and anti-checkers

[All classes](../README.md) · [Plain-text registry](../LowerBounds.txt) · 207 entries

| Proof | Source | Lower bound and restrictions |
|:--|:--|:--|
| [LB060001](LB060001.md) | U0013 | For hidden-set cyclotomic probes with two-sided error ε, worst-case expected total threshold cost is at least (1−2ε)2^(n−1), sharply. |
| [LB060002](LB060002.md) | U0014 | In the stipulated hidden-set degree-threshold oracle model, the exact deterministic worst-case total threshold budget is 2^(n-1), independent of adaptive choice of orientations. |
| [LB060003](LB060003.md) | U0015 | If q threshold probes cover the assignment cube, their maximum degree obeys log(Dmax)&gt;=log(phi(M))/2-sqrt(V log(q)/2), where V is the sum of squared log(p\_i-1) weights. |
| [LB060004](LB060004.md) | U0209 | Coordinatewise adaptive q-query amplification of a finite YES set A to a target set, mapping every NO δ-far, requires q≥δ(N−log₂&#124;A&#124;). |
| [LB060005](LB060005.md) | U0230 | Fixed amplified shift lists hitting at most one third of the original suffix cube cannot guarantee coverage for all high-density predicates. |
| [LB060006](LB060006.md) | U0443 | Any deterministic coordinate-query encoder preserving every easy table and mapping every other table to distance delta from the target class needs k≥delta(N−log2&#124;Y&#124;), with the stated randomized loss. |
| [LB060007](LB060007.md) | U0450 | For a verifier sound on every partial or total table, each accepting oracle branch reads at least the minimum inconsistent specified subset, and unbounded internal computation achieves that query count. |
| [LB060008](LB060008.md) | U0453 | If H disjoint opposite-polarity neighbors all have easy target extensions, a large majority circuit gap requires P+4k K^(1/t)≥H in the declared preprocessing and per-label probe model. |
| [LB060009](LB060009.md) | U0454 | Under the majority circuit gap, coupled randomized reductions with per-seed probe caps and e\_e+e\_h&lt;1 require P+k(K\_max·binom(2t−1,t))^(1/t)≥(1−e\_e/(1−e\_h))H. |
| [LB060010](LB060010.md) | U0473 | Any k-bit retained summary supporting every exact masked parity with at most q adaptive array probes satisfies 2^k Σ\_(i≤q) binom(p,i)≥2^p. |
| [LB060011](LB060011.md) | U0474 | For a retained binary sketch My, the exact adaptive probe complexity of mask z is its Hamming distance to rowspan(M), with a block Hamming-code construction achieving the displayed tradeoff. |
| [LB060012](LB060012.md) | U0476 | The explicit safe two-pass parity source forces any direct positive Boolean or nonnegative probability label to inspect Omega(N^r) array bits on some cut state, even with an arbitrary fixed index. |
| [LB060013](LB060013.md) | U0480 | The displayed parity history augmentation admits constant-support relational invariant components and regular local checks although every direct label on the original raw-state cut needs p reads. |
| [LB060014](LB060014.md) | U0487 | For the displayed word followed by its inverse, the unique midpoint gauge in direct comparison with identity depends sensitively on all p bits, though relational cancellation is cheap. |
| [LB060015](LB060015.md) | U0503 | An exact parity representation ∃w\_B∀j D with at most V adaptive original-input bit probes on each deterministic branch and no free advice satisfies (B+1)V≥L, attained by block-parity certificates. |
| [LB060016](LB060016.md) | U0537 | Even with arbitrary nonlinear preprocessing, adaptive original-bit queries and free access to its B-bit index, exact prefix parity requires (B+1)(q+1)≥N/4, matched in order by stored block parities. |
| [LB060017](LB060017.md) | U0556 | For the constant-zero routine wrapper, functionality plus fewer than 2^m exact zero point facts cannot prove universal safety because a single unobserved input may be changed to one. |
| [LB060018](LB060018.md) | U0558 | An arbitrary B-flag supplied history index needs B deterministic reads, UQ≥B for U universal challenges of Q reads, or expected at least (p−s)B reads at completeness-soundness gap p−s. |
| [LB060019](LB060019.md) | U0561 | For a positive-distance code and decoding error below half the distance, the product of auxiliary-bit and source-probe budgets with the stated offsets must grow at least linearly. |
| [LB060020](LB060020.md) | U0647 | Dimension counting constructs two high-rank quadratic equations vanishing on any undersized sample while defining density below one third, forcing K≥1+r+binom(r,2)−13r−2. |
| [LB060021](LB060021.md) | U0653 | In the specified oracle-only fiber model, exact rank recovery requires exponentially many queries even when minimum and maximum interval information is supplied. |
| [LB060022](LB060022.md) | U0669 | A linear histogram detecting punctured support on the specified sampler must include the hidden Fourier character in its row space. |
| [LB060023](LB060023.md) | U0677 | An exact decoder restricted to the specified oracle interface requires 2^n queries even for linear-size sources and zero-gate targets. |
| [LB060024](LB060024.md) | U0681 | In the stated oracle-only model, a b-block quantified procedure computing parity of a 2^n-bit table requires time Omega(2^(n/(b+1))) by the cited bounded-depth parity lower bound. |
| [LB060025](LB060025.md) | U0700 | For the stated range 2&lt;=t&lt;=q-1, an oblivious set hitting the support of every nonzero field function represented by at most t terms needs exactly t+1 points. |
| [LB060026](LB060026.md) | U0720 | A recursive oracle with P^A=NP^A still forces N^(d−η) time for answer-pattern exclusion for every η&gt;0, charging query writing at fixed delay d. |
| [LB060027](LB060027.md) | U0736 | For k unknown Boolean functions on H addresses and at most q&lt;=H evaluation queries, the exact optimal worst-case probability of excluding a special pattern is k/(k+1-q/H). |
| [LB060028](LB060028.md) | U0831 | For a hidden uniform n-bit payload and fresh uniform parity query, an s-bit deterministic sketch followed by at most P adaptive w-bit cell probes must satisfy s+log2(sum\_{j&lt;=P} binom(n/w,j)2^(wj))&gt;=n for exact answers. |
| [LB060029](LB060029.md) | U0840 | Below the stated dual-support threshold, restricting the response coordinates gives exact minimum average error 2^(-s), and a resettable locator with error epsilon recovers k labels with probability at least max(0,1-epsilon(2^k-1)). |
| [LB060030](LB060030.md) | U0848 | A truth table with r selected entries has the stated shared decoder of size at most 2(2^floor(d/2)+2^ceil(d/2))+2r, yielding the accompanying oracle-only randomized query lower bound at the canonical boundary. |
| [LB060031](LB060031.md) | U0864 | In the off-grid-only oracle model, exact recovery of one fixed Boolean coordinate requires every distinct conjugate orbit, and randomized success P requires expected orbit count at least L max(2P-1,0). |
| [LB060032](LB060032.md) | U0873 | An exact deterministic hidden-table classifier using Boolean-polynomial replies has total reply degree at least the stated code-codimension bound along its all-zero transcript, with the specified Hamming-entropy correction for the robust promise. |
| [LB060033](LB060033.md) | U1004 | The balanced sign-mode family has identical complete clause-parity statistics across opposite SAT labels, defeating every descriptor-only decider, while exact access to the hidden raw signs requires one probe per cell on the all-zero mode. |
| [LB060034](LB060034.md) | U1018 | Exact identity testing of a hidden XOR bank containing at most s singleton cells needs at least s adaptive parity queries in the stated descriptor-free oracle model. |
| [LB060035](LB060035.md) | U1023 | Exact capped scalar or guard tensor recovery using only positive existential queries on hidden witness sets of size K requires total YES-query arity at least K. |
| [LB060036](LB060036.md) | U1045 | A nonadaptive linear absorber identity valid on all formal s-clause patterns requires q&gt;=sum\_{i&lt;=floor(s/2)} binom(m,i)3^i even for signed real weights. |
| [LB060037](LB060037.md) | U1048 | On the cyclic balanced family with hidden pins, distinguishing the energy-one caps requires some modulus Omega(f) for exact or bounded-error residue-only access. |
| [LB060038](LB060038.md) | U1052 | For the XOR-chain sign-probe family, every YES input requires rk raw probes and inputs with t bad blocks require expected probes at least k(r+1)/(t+1), attained by sequential block scanning. |
| [LB060039](LB060039.md) | U1054 | The constructed recursive oracle satisfies P^A=NP^A yet forces every exact polynomial-time fixed-depth solver, even with polynomial advice, to write a query of Omega(N/log N) bits infinitely often. |
| [LB060040](LB060040.md) | U1055 | For the guarded native equality family every exact decoder with s retained bits and p adaptive source-bit probes needs 2^s sum\_{i&lt;=p} binom(m,i)&gt;=2^m. |
| [LB060041](LB060041.md) | U1059 | On the all-positive fixed-width unit-CNF input, deterministic exact SAT needs Omega(N) raw bit probes or Omega(n/w) w-bit probes. |
| [LB060042](LB060042.md) | U1064 | Under individual table-bit access alone, distinguishing the minimum-weight hard table from every easy single-one deletion forces inspections linear in table length at constant acceptance gap. |
| [LB060043](LB060043.md) | U1076 | In the stated canonical table regime, exact hitting sets for size-g chronological label predicates need support greater than 1+floor((g-1)/4). |
| [LB060044](LB060044.md) | U1085 | For the canonical fixed-depth adaptive-query family, sound controllers with local-work exponent a, call-count exponent v, maximum-query exponent u and coverage N^-d must satisfy max(1,a,v+u)+d&gt;=h. |
| [LB060045](LB060045.md) | U1094 | Identifying an unknown D-defect mask on E named edges needs at least ceil(log2 binom(E,D)) binary group replies, while balanced interval tests achieve the stated near-matching bound without knowing D. |
| [LB060046](LB060046.md) | U1101 | Exact evaluation of the hidden field functional with H nonzero weights forces some transcript with sum\_i t\_i 2^min(e\_i,u\_i)&gt;=H and at least H total access cost for SAT-only queries. |
| [LB060047](LB060047.md) | U1116 | Exact deterministic threshold batches with r rounds and q\_i calls per round require product\_i(q\_i+1)&gt;=R\_all+1 for the declared ordered output variation R\_all. |
| [LB060048](LB060048.md) | U1123 | Weighted midpoint validation requires exactly m worst-case probes under the two-ones promise and m probes on every accepting branch of the stated dense tight instance. |
| [LB060049](LB060049.md) | U1128 | Exact prefix rank with q adaptive probes needs B&gt;=m-floor(m/4) index bits for m=floor(N/(4q)), 1&lt;=q&lt;=N/4, and B&gt;=N when q=0. |
| [LB060050](LB060050.md) | U1141 | Exact black-box identity testing for Boolean ANFs of degree at most D needs exactly sum\_{i&lt;=min(u,D)} binom(u,i) evaluations. |
| [LB060051](LB060051.md) | U1143 | In the constructed relativized parity problem no bounded-error algorithm meets both specified clock and aggregate support caps of order 2^((log2 s)N/(32 log2(N+2))). |
| [LB060052](LB060052.md) | U1147 | Distinguishing small circuits from the stated far promise by bounded-error adaptive binary-linear observations needs s^(1-o(1)) expected reply bits. |
| [LB060053](LB060053.md) | U1152 | Adaptive exact probes of depth q with retained state s and effective rank d require s+log2(sum\_{i&lt;=q} binom(M,i))&gt;=d in the stated dynamic model. |
| [LB060054](LB060054.md) | U1157 | With R equiprobable tapes and B degree-d replies, fixed canonical authentication under the stated acceptance conditions requires (floor(epsilon R)+1)Bd&gt;=w. |
| [LB060055](LB060055.md) | U1168 | When suffix access is by single-mask evaluations only, the universal matching family has 2^m incomparable maximal survivors requiring independent testing. |
| [LB060056](LB060056.md) | U1174 | Exact minimum-or-empty recovery on R opaque items needs R nonadaptive subset-OR tests or ceil(log2(R+1)) adaptive worst-case replies, both tight. |
| [LB060057](LB060057.md) | U1192 | The stated bounded-degree family needs exactly D constant witness words for universal hitting and at least D evaluations on the all-zero adaptive deterministic transcript. |
| [LB060058](LB060058.md) | U1194 | Under opaque threshold access identifying M possible targets in r batches requires at least r(M^(1/r)-1) total worst-case questions. |
| [LB060059](LB060059.md) | U1198 | In the parity-target adaptive probe model, s retained bits and q w-bit probes require 2^s sum\_{j&lt;=q} binom(M,j)(2^w-1)^j&gt;=2^m for sure recovery. |
| [LB060060](LB060060.md) | U1203 | On B independent product banks at fixed k and ell, constant joint success with adaptive lower-degree replies requires cache bits plus twice the reply count to be Omega(Bm) for growing B,m. |
| [LB060061](LB060061.md) | U1211 | Opaque box and rank admission with b=2k and M=binom(b-2,k-1) needs ceil(M/(k+1)) exact deterministic queries or M/(3(k+1)) expected baseline queries at error 1/3. |
| [LB060062](LB060062.md) | U1217 | On the fixed four-variable source, opaque history authentication requires H-1 deterministic isolated-cell inspections or at least (H-1)/3 expected at error 1/3. |
| [LB060063](LB060063.md) | U1224 | For the diagonal nonaxiom and specified decoder caps every fixed candidate-independent audit bank must include all 2^b indices, costing Omega(b 2^b) explicit bits. |
| [LB060064](LB060064.md) | U1237 | For the stated opaque hybrid raw and subset-probe model, worst-case probes are at least ceil(M/C)-1 with C=min(M,2^(s+b)) even under arbitrary interleaving. |
| [LB060065](LB060065.md) | U1241 | Exact opaque defect recovery with prefix-free clean packet length ell, b dense reply bits and R probes requires E[ell]+b+ceil(log2(R+1))&gt;=log2(M-2). |
| [LB060066](LB060066.md) | U1246 | In the canonical mismatch family one batch of q questions has maximum uniform success (1+sum\_{j&lt;d} min(2^j,q))/2^d, bounding required q at any target success. |
| [LB060067](LB060067.md) | U1328 | The padded signed-cycle 3CNF requires exactly n informative sign-slot queries on every input for any exact deterministic adaptive solver with no other sign access, despite identical unsigned incidence across both labels. |
| [LB060068](LB060068.md) | U1346 | The hidden syndrome character model requires at least 2^(m-1)-1 exact adaptive queries in the worst case even with the free rank profile. |
| [LB060069](LB060069.md) | U1351 | With only semantic period membership queries, deterministic exact worst-case cost is at least 2^n and randomized pointwise error 1/3 needs at least 2^n/3 queries on the stated hard case. |
| [LB060070](LB060070.md) | U1370 | For raw occurrence stream, fixed rank query at pivot with three occurrences of key, exact deterministic probe depth min(p,L-p-1), except constant-output boundary cases. |
| [LB060071](LB060071.md) | U1384 | On swapped-rung native prism twins, anonymous contiguous-window signatures require window length at least r+1=Theta(n) to distinguish opposite labels. |
| [LB060072](LB060072.md) | U1415 | With residual min-entropy h after any q cell fixes, a b-bit sketch and adaptive probes of error ε require expected probes ≥(q+1)max(0,1−ε−2^(b−h)). |
| [LB060073](LB060073.md) | U1422 | The dense-parity source requires at least r common sample points for commitments to all codimension-two slices. |
| [LB060074](LB060074.md) | U1430 | On affine domains excluding zero, optimal deterministic parity-selector depth with k sketch bits and probe support B is min{q:(k+1)f\_B(q)≥s} for dual weight s. |
| [LB060075](LB060075.md) | U1434 | An exact all-table flat signed history packet for the running-OR source needs ≥L0 reads in one packet when addresses are table-independent. |
| [LB060076](LB060076.md) | U1459 | Every accepting zero certificate for a deterministic sound coordinate-oracle verifier under the zero-or-one-sparse promise requires all coordinates. |
| [LB060077](LB060077.md) | U1464 | The native rotating dense-parity block-erasure guards require exactly 2m+1 common translated samples. |
| [LB060078](LB060078.md) | U1493 | For a distinct H-edge orbit with an external absorbing sink, every sound deterministic value-oracle endpoint certificate must query all H edges. |
| [LB060079](LB060079.md) | U1495 | Hidden zero versus singleton indicators of all-cut rank ≤1 require 2^h deterministic or ≥2^h/3 expected distinct zero-input queries at randomized error ≤1/3. |
| [LB060080](LB060080.md) | U1497 | Uniform leaf sampling of the false endpoint strategy with exactly one invalid midpoint leaf among H detects the error with probability only 1/H per draw. |
| [LB060081](LB060081.md) | U1498 | Exact midpoint extraction on the native immutable-choice source requires L zero-table bit probes and ≥L−1 direct binary gates, or ≥(L−1)/log H for transcript-fed calls. |
| [LB060082](LB060082.md) | U1540 | Every accepting zero certificate with adaptive linear observations in characteristic p needs (p−1) times the total extension degrees ≥2^k for hidden k-bit-address Boolean tables. |
| [LB060083](LB060083.md) | U1560 | With a fixed descriptor and ≤rp adaptive probes, recovering p independent parities on r+1 fair bits each succeeds with probability ≤2^−ceil(p/(r+1)). |
| [LB060084](LB060084.md) | U1593 | With no correlated trusted advice, all-table multilinear symbol verification at fully non-Boolean addresses requires ≥(1−2ε)M expected trusted bit probes. |
| [LB060085](LB060085.md) | U1595 | A deterministic explicit-opponent strategy committing to comparison or easy equivalence before challenge must inspect all G gate records on E=C. |
| [LB060086](LB060086.md) | U1600 | All-table verification of a nonzero one-coordinate multilinear difference needs ≥(1−2ε)2^r expected trusted probes when all unchanged addresses are non-Boolean. |
| [LB060087](LB060087.md) | U1602 | Deterministic reset-per-bit evaluation on s-gate OR chains needs s record probes for the final bit and cap ≥s/r per shared disagreement-assignment bit. |
| [LB060088](LB060088.md) | U1621 | Listing t&lt;w possible recurrence errors in a layered zero OR table requires min(L−1,w−t) deterministic strong record probes in the worst case, Ω(√s) for balanced layers and small lists. |
| [LB060089](LB060089.md) | U1645 | Exact deterministic systematic indexing of M one-hot B-bit blocks with Mt raw probes requires R≥M log₂(B/(et)) bits, excluding the specified fast clause-subsequence port. |
| [LB060090](LB060090.md) | U1689 | The hypercube odd-charge instance needs ≥n/4 deterministic bit probes to select a certificate, forcing K log₂(n)(h+1)≥n/4 for the per-bit portfolio. |
| [LB060091](LB060091.md) | U1703 | For the specified OR chain, every deterministic explicit output-value accessor requires n record probes. |
| [LB060092](LB060092.md) | U1785 | With o(M) probes, a fixed SAT wrapper’s first-read parity batch requires Ω(L) shared bits for constant coverage and fractional relay cost Ω(L/log n) under the additional clock caps. |
| [LB060093](LB060093.md) | U1826 | Distinguishing every single-bit message flip with raw coordinate anchors can require all M positions, even though polynomial-symbol samples can be shared. |
| [LB060094](LB060094.md) | U1869 | Adaptive coordinate-only trace prediction omitting an essential coordinate has correlation ≤e(e−1)/q for e essential variables, so greater advantage needs full essential access. |
| [LB060095](LB060095.md) | U1876 | Exact parity-chain SAT to polynomial cap-n MCSP maps with independent output-coordinate trees need near-linear probe depth, and independent sliding windows need M^(2−o(1)) total probes. |
| [LB060096](LB060096.md) | U1901 | Exact parity generation into K accepted outputs with B boundary transcripts and q probes per public stage covers at most KB·2^(1−m/q) of even inputs. |
| [LB060097](LB060097.md) | U1907 | Positive adaptive complete cap-arity MCSP reductions for robust QBF2 at t+s&lt;2 cannot bound distinct YES tables by M^ρ for any fixed ρ&lt;1 under polynomial replay clocks. |
| [LB060098](LB060098.md) | U1909 | Robust QBF2 at t+s&lt;2 cannot have a sublinear-power distinct YES bank for microscopic NP queries, or a corresponding NO bank for coNP. |
| [LB060099](LB060099.md) | U1917 | Deterministic next-bit prediction on cap-n YES tables incurs Ω(n log n) errors in the worst case, even with improper predictors and fixed advice. |
| [LB060100](LB060100.md) | U1959 | Proper α-balanced selection from a hidden M-member set via bounded membership witnesses requires total width B≥(1−α)M, even with length advice. |
| [LB060101](LB060101.md) | U2021 | Exact virtual transformations of all raw QBF2 inputs to valid U2017 layouts need A₀+DqB=Ω(M/log M) source-bit reads. |
| [LB060102](LB060102.md) | U2040 | A deterministic H-advice B-probe decoder with bias δ on every m-bit inner-product NO source needs 2^H Σ\_{j≤B} binom(m,j)≥4δ²·2^m. |
| [LB060103](LB060103.md) | U2041 | On the disjoint w-bit row control, exact deterministic response indexing with &lt;w probes covers at most a 2^(H−D) fraction, requiring H≥D for full coverage. |
| [LB060104](LB060104.md) | U2079 | For the fixed multilinear oracle extension, polynomial advice and queries of length ≤m with clock ≤2^(m²/2) cannot cover either sign at designated lengths. |
| [LB060105](LB060105.md) | U2126 | On the all-wildcard checkpoint with p×q payload and H-bit bank, deterministic exact common decoding needs t max(H,q)=Ω(pq²/log(pq)) bit-probe tradeoff. |
| [LB060106](LB060106.md) | U2127 | Exact m-bit parity controllers with r native reads, B completed queries, K YES images and independent depth-q coordinate trees need 2(2K+1)^B exp(−(m−r)/(80q))≥1. |
| [LB060107](LB060107.md) | U2128 | Full product-parity NO coverage with m n-bit blocks, j fallback blocks, r header probes and q probes per test needs H≥(m−j)(n/q−1)−r/q bank bits. |
| [LB060108](LB060108.md) | U2142 | Complete even-parity NO coverage with r adaptive header probes and independent deterministic slots needs H≥G(n−r)−1 common bank bits. |
| [LB060109](LB060109.md) | U2147 | Full even-parity NO coverage with H bank bits, r header probes and K slots with existential responses of q probes needs H+1≥c(n−r)/(q log₂(2K)). |
| [LB060110](LB060110.md) | U2154 | Complementary-parity coverage with D rows, H bank bits, d label bits and L long addresses needs H+2^d+L≥D even with adaptive cross-row probes. |
| [LB060111](LB060111.md) | U2156 | Exact self-contained row-nonempty compilation on D one-hot W-bit rows with H shared bits needs q≥W·2^(−H/D)/e probes per slot for universal coverage. |
| [LB060112](LB060112.md) | U2163 | On the even-parity slice, interleaved read/guess headers and independent slots obey E\_even[Σ\_success 2^(w−g)]≤2 for the actual guess and probe weights. |
| [LB060113](LB060113.md) | U2178 | TRUE-even QBF2 local tuple coverage with q raw bits per relation requires H≥⌈n/q⌉−1 and deterministic sound authentication must read all n bits. |
| [LB060114](LB060114.md) | U2223 | Sound h-bit predictors with q adaptive other-index semantic probes on the constructed S2E table admit fewer than 8q(h+n²+3n+5) entries in the stated range. |
| [LB060115](LB060115.md) | U2229 | Exact coverage of D rows of r independent w-bit parities with H shared bits, L slots per row and P selected probes requires H+D log₂ L+⌊P/w⌋≥rD. |
| [LB060116](LB060116.md) | U2230 | Full parity-chain core coverage needs log₂ K+H+⌊(P+bq)/⌈L/2⌉⌋≥b under the stated partition and pre-challenge root restrictions. |
| [LB060117](LB060117.md) | U2253 | Literal batched matrix counterpolicies for all TRUE sources with shared descriptors and adaptive probes need a≥F and a+b≥1+F for F=(1+d)/2. |
| [LB060118](LB060118.md) | U2267 | Exact nonadaptive OR-of-MCSP-YES reductions of FALSE robust QBF2 in the neutral-pair encoding need max(h,a,c)≥1 on header, bit-time and zero-row costs. |
| [LB060119](LB060119.md) | U2274 | Unique-cut families require 2^W source-blind masks or H₀+b≥W with adaptive reads. |
| [LB060120](LB060120.md) | U2280 | On dense hidden-change AND sources, source-aware advice needs ≥D log₂(2/(1+q/K))+log₂(1−2^(−D)) bits at q candidate probes per row. |
| [LB060121](LB060121.md) | U2281 | Each actual YES row of the stated complete MCSP reduction satisfies Nb≥(M/2−r)(1+⌊(g−CC(f))/(2n+4)⌋) under header and per-bit pair reads r,b. |
| [LB060122](LB060122.md) | U2352 | In the dyadic midpoint game with unique S-bit solution, every raw midpoint bit is essential and omission alone requires ≥S ports. |
| [LB060123](LB060123.md) | U2385 | Deterministic black-box singleton receipt banks with Q₀ setup probes and K maps at Q probes each require Q₀+K(2Q+2)≥2^W. |
| [LB060124](LB060124.md) | U2475 | For robust lex admission with W one-bits, addressed-bit access and fixed side data, some accepting branch reads ≥W(1−s/c) distinct bits given deletion soundness s&lt;c. |
| [LB060125](LB060125.md) | U2522 | Weighted immutable-tape multilinear zero tests on an h-dimensional binary difference space require B≥⌊(h−1)/ℓ\_f⌋/s sample points for positive soundness s&lt;1 and positive numerator. |
| [LB060126](LB060126.md) | U2593 | A universal quantified test bank cannot admit a capped two-predicate coordinate predictor when γ/(2−γ)−B exp(−γ²R/8)&gt;ε and its union test fits the fooling cap. |
| [LB060127](LB060127.md) | U2635 | For perfectly complete private parity gadgets on K input bits, wrong-input violation gap δ requires some check scope to touch at least δK original bits. |
| [LB060128](LB060128.md) | U2638 | Exact universal masked multilinear evaluation without source advice requires Ω(N) coordinate reads and Ω(N²) cumulative live memory under physical residence. |
| [LB060129](LB060129.md) | U2643 | For typical trace-masked sources and sufficiently large field exponent, t=N^(θ+o(1)) adaptive reads and ≤N^σ total code/advice bits cannot attain constant score if 2σ+θ&lt;1. |
| [LB060130](LB060130.md) | U2648 | For random RHS with linear dual distance and uniform capacities, sublinear pins, bank size and combined code plus adaptive RHS reads give exponentially unlikely constant packing score. |
| [LB060131](LB060131.md) | U2668 | For the doubled-degree masked polynomial oracle, recovering all N witness symbols requires NK field evaluations for K mask shares per symbol. |
| [LB060132](LB060132.md) | U2672 | Globally gap-sound stochastic MDS graph verification needs ≥k(p−s) expected successful-path reads per true pair for acceptance p and soundness s. |
| [LB060133](LB060133.md) | U2677 | For h independent field targets with truth feedback and observation/target overlap rank d, ≥a thin-list hits have probability ≤exp(−(h−d)D((a−d)/(h−d)‖J/q)) in the positive-gap regime. |
| [LB060134](LB060134.md) | U2683 | Exact canonical off-grid evaluation in the order-r masked fold model needs ≥K Σ\_{j≤r} binom(s,j)(h−1)^j adaptive field queries. |
| [LB060135](LB060135.md) | U2686 | With uniform field witness and hidden uniform doubled-degree fold, t queries without advice give success ≤q^(−max(0,h^s−floor(t/K))) below relative error (1−D/q)/2. |
| [LB060136](LB060136.md) | U2690 | In MDS minimax games with diffuse successful footprint covers, σ+δ+μ₀&lt;1 and cover-log exponent below diffuseness exponent exclude small-code thin-hit acquisition. |
| [LB060137](LB060137.md) | U2693 | For globally sound soft MDS verification with rank-r common linear sketch only, the read floor is floor(k/(r+1))(1−r/(q−k))(p−s). |
| [LB060138](LB060138.md) | U2703 | For polynomial-alphabet MDS memory of k^(1+α+o(1)) cells, fixed t and sublinear-symbol code/summary, αt+μ&lt;min(ν,F−1) excludes k^(−μ) coverage at list density k^(−ν). |
| [LB060139](LB060139.md) | U2704 | Any exact grouped-fold receipt with U universal bits and t raw reads per branch requires t·2^U≥K for K shares. |
| [LB060140](LB060140.md) | U2706 | Under the diffuse minimax footprint cover, k^(1+α+o(1)) encoded cells of O(log k) bits fail at fixed t when μ&lt;F−1, αt+μ&lt;ν and ϑ+αt&lt;χ with sublinear-symbol advice. |
| [LB060141](LB060141.md) | U2707 | For stochastic neighbor verification with true-path read cap t and U minimizing bits, t·2^U≥Σ\_i max\_v g\_iv for actual positive neighbor gaps. |
| [LB060142](LB060142.md) | U2708 | For k MDS targets with pooled raw reads ≤(1−ε)k and list density k^(−ν), ν&gt;μ, coverage k^(−μ) is excluded when max(code, information exponent)+μ&lt;1. |
| [LB060143](LB060143.md) | U2716 | For polynomial MDS memory with logarithmic cell bits and sublinear-symbol common data, sublinear joint support on many k-tuples is excluded at coverage k^(−μ), μ&lt;min(ν,F−1). |
| [LB060144](LB060144.md) | U2718 | With polynomial MDS memory and sublinear-symbol common data, μ&lt;min(ν,F−1) excludes frequent sublinear successful read unions on many k-tuples at relative selectivity k^ν. |
| [LB060145](LB060145.md) | U2721 | For uniform systematic MDS storage in s alphabet-A cells, E[(product of selectivities)τ\_u]≤binom(s,u)MA^u for common summary range M and all-response u-cell transport mass τ\_u. |
| [LB060146](LB060146.md) | U2722 | For dense linear or MDS claims with paid adaptive policy acquisition, expected rejection-weighted distinct false-input reads across acquisition and verification are ≥K(C−S₀). |
| [LB060147](LB060147.md) | U2737 | With an MDS evaluation dictionary excluding the target, perfect completeness and any soundness gap require adaptive acquisition plus verification reads A+t≥K. |
| [LB060148](LB060148.md) | U2740 | Full ordered suffix recovery by d batches of Q=du+v positive nonnested subset queries needs (1+u)^(d−v)(2+u)^v leaves of capacity at least the candidate count, 0≤v&lt;d. |
| [LB060149](LB060149.md) | U2749 | For disjoint b-bit parity blocks, qualifying literal support requires at least b−2 pins per qualifying block. |
| [LB060150](LB060150.md) | U2755 | Dense suffix rank recovery at distortion η requires ρ(1−H₂(η))≤B+G+log₂(1/(density·success)) for advice B and log branching budget G. |
| [LB060151](LB060151.md) | U2764 | For a masked grid with K shares, the minimum raw pin counts isolating a witness or the entire grid are K b\_q(W) and N(K−1)+b\_q(W), respectively. |
| [LB060152](LB060152.md) | U2769 | For the calibrated suffix ensemble, exact k-bit block success ≥2/3 with k≥B+2 forces B+G+i≥N−O(1) for advice B, log cells G and offset i. |
| [LB060153](LB060153.md) | U2770 | With exact independent K-share masks and no side bits, polynomial q, constant robustness and width o(log k), success at signal ≥k^(1+Δ) needs K(k−o(k)) queries at constant success. |
| [LB060154](LB060154.md) | U2783 | Exact deterministic comparison depth for a product-weighted suffix sum is ceil(log₂ J), where J is one plus the count of supported nonfinal thresholds. |
| [LB060155](LB060155.md) | U2784 | For ℓ≥2 jointly masked copies with full marginal noise rank, no complete row per copy and no side bits, exact recovery needs ceil(ℓk/(ℓ−1)) queries, sharply. |
| [LB060156](LB060156.md) | U2815 | On the calibrated good-code dual word, one decoder with ℓ description bits and q raw reads per syndrome bit at fixed error &lt;1/2 requires (ℓ+O(log M))(q+1)=Ω(M). |
| [LB060157](LB060157.md) | U2825 | For false unequal endpoints with identity transition, checking m response-independent nonadaptive leaves permits coherent single-jump false acceptance ≥1−m/W. |
| [LB060158](LB060158.md) | U2830 | For the calibrated syndrome pair against a fixed seed-independent reply dictionary and ≤Q queries, k independent predicted rows at e errors require ℓ+m+5≥k−log₂ Vol(k,e). |
| [LB060159](LB060159.md) | U2832 | For K Bernoulli sources with some mean ≤1/3, a stable randomized menu of M procedures listing ≤ℓ entries with qualifying inclusion ≥ρ needs M floor(ℓ/ρ)≥K. |
| [LB060160](LB060160.md) | U2834 | Arbitrary saturated cell labels over R realized signatures require R exact black-box evaluations. |
| [LB060161](LB060161.md) | U2838 | For calibrated Hankel syndromes with named nonlinear queries and paid adaptive seed probes, fixed-error local evaluators require (ℓ+O(m))(A₀+1)=Ω(M). |
| [LB060162](LB060162.md) | U2847 | For fixed GF(2^h) of size ≥m+2, the minimum number of exact MLE queries for a target of tensor rank R is ≥R/h. |
| [LB060163](LB060163.md) | U2850 | With independently random multiquadratic extensions and b advice bits, q queries hit a density-v acceptance set of independent code predictions with probability ≤2^(b+κ(q))v. |
| [LB060164](LB060164.md) | U2856 | For calibrated heterogeneous MLE evaluation, resettable local decoders need (ℓ+O(m))(B₀+1)=Ω(√M) and (ℓ+O(m))(V₀+1)=Ω(M) for reply bits and support. |
| [LB060165](LB060165.md) | U2868 | In the mirrored circuit family, exact counting via individual sign queries requires 2^m black-box calls. |
| [LB060166](LB060166.md) | U2869 | A dense-complete sparse-sound two-block tester on N=2^R independent membership bits with polynomial universal width needs ≥R/log₂ 3−O(log R) adaptive reads per branch. |
| [LB060167](LB060167.md) | U2875 | Sound ∃h∀a∃ℓ raw verification admitting one minimal positive k-support requires p+q·2^a≥k for common preprocessing reads p and branch reads q. |
| [LB060168](LB060168.md) | U2958 | Perfect-completeness Reed–Solomon testing with b adaptive queries cannot guarantee rejection above b/q for every noncodeword, sharply for D&lt;b≤q and degree &lt;D. |
| [LB060169](LB060169.md) | U2962 | For polynomial individual degrees &lt;h, coefficient a extraction at worst-case success &gt;1/q needs ≥∏\_i min(a\_i+1,h−a\_i) adaptive evaluations. |
| [LB060170](LB060170.md) | U2967 | On M-point product grids of individual degrees ≤2(h\_i−1), deterministic perfect-sound grid-zero receipts need all M queries on an accepting branch. |
| [LB060171](LB060171.md) | U2970 | For an isolated nonzero-parameter KRR recurrence row without auxiliaries, exact checking needs all h+1 symbols. |
| [LB060172](LB060172.md) | U2980 | For the literal KRR disjointness subfamily with hidden tables, bounded-error evaluation needs t ceil(log₂ q)=Ω(N) and deterministic exact receipts require b+4t ceil(log₂ q)+1≥N. |
| [LB060173](LB060173.md) | U2986 | Covering the native range containing both radius-d Hamming balls while excluding a negative by M conjunctive k-bit envelopes requires Mk≥2d+2, or d+1 for affine parity queries. |
| [LB060174](LB060174.md) | U3004 | For a public-coin parity partition with N=2^b−1 possibilities, one-mark detection via exact single-history prefix counts needs N deterministic or ≥N/3 randomized bounded-error queries. |
| [LB060175](LB060175.md) | U3005 | For a hidden polynomial of degree &lt;D, affine leakage of binary rank r exposing e seeds requires 2^r≥Σ\_{j≤⌊D/2⌋} binom(e,j). |
| [LB060176](LB060176.md) | U3016 | Exact summation or nonzero decision for products of two unknown multilinear factors on m bits costs ≥2^m rank units under deterministic adaptive factor, product and bilinear queries. |
| [LB060177](LB060177.md) | U3019 | For hidden degree &lt;D polynomials in the large-D sampler regime, adaptive binary quadratic queries need Ω(√(D log M)) tests for nonnegligible advantage. |
| [LB060178](LB060178.md) | U3023 | Distinguishing zero from one hit on H for hidden flat indicators with M=&#124;H&#124;&lt;2^s needs M deterministic or Ω(M) bounded-error randomized point queries. |
| [LB060179](LB060179.md) | U3028 | Adaptive affine-bilinear queries for binary rank-R inner product at error ε&lt;1/2 require budget K≥(R+log₂(1−2ε))/log₂3 when each query costs max(1,rank A). |
| [LB060180](LB060180.md) | U3030 | An unknown multilinear factor under the known consistency weight on n occurrence groups of size ≥2 requires 2^n point evaluations even at randomized worst-case error below 1/2. |
| [LB060181](LB060181.md) | U3058 | The affine rejection-certificate interface on independent explicit matrices requires all d³ input bits to be read in the worst case. |
| [LB060182](LB060182.md) | U3061 | For independent explicit matrices the adjoint negative-certificate interface needs Gd² input reads in the worst case. |
| [LB060183](LB060183.md) | U3068 | One-sided row-output matrix-vector equality with rank-one deviations requires Kd² response bits on each accepting receipt path. |
| [LB060184](LB060184.md) | U3091 | Selecting parity among M disjoint D-bit blocks requires ≥M fixed affine sketch rows with fewer than D adaptive raw reads. |
| [LB060185](LB060185.md) | U3097 | For independent weighted raw bits, disjoint parity rows and existential receipts with universal checks, coverage ρ requires P+(s+r−log₂ρ)t≥W including preprocessing P. |
| [LB060186](LB060186.md) | U3104 | Exact point-only zero testing on full-domain affine-AND compositions requires ≥(2^r−1)(m−r+1)+1 queries, r=min(m,2K)≥1 for K total AND relations. |
| [LB060187](LB060187.md) | U3202 | On m witness bits, prefix parity needs m raw probes and a nondegenerate quadratic requires ≥m/2 adaptive linear queries. |
| [LB060188](LB060188.md) | U3205 | For the adjacent-change schedule, a static final sentinel view requires ≥⌈(m+1)/2⌉−1 witness-independent prefix endpoints. |
| [LB060189](LB060189.md) | U3207 | Finding a violated vertex in the complete-graph incidence source needs ≥⌈v²/4⌉ distinct adaptive prefix-coordinate queries in the worst case. |
| [LB060190](LB060190.md) | U3229 | Across finite algebraic collapse-oracle variants, a common sound zero-versus-singleton verifier needs ≥2^N target queries on each accepting zero branch. |
| [LB060191](LB060191.md) | U3230 | A deterministic Gap-MCSP anti-checker using adaptive affine table observations needs rank r plus emitted addresses &#124;Y&#124;≥N−log₂&#124;F\_K&#124; in sum on the stated small-table paths. |
| [LB060192](LB060192.md) | U3238 | Even at augmented rank one a proof-assisted raw-bit verifier for zero against one flipped output must observe every Md output bit on each accepting branch. |
| [LB060193](LB060193.md) | U3245 | At fixed 0&lt;β&lt;1 and S=N^β, genuine anti-checkers using O(S) addresses need Ω(S) labels of each sign and correct generators need Ω(Sn) output min-entropy on the hard sparse law. |
| [LB060194](LB060194.md) | U3261 | An affine adaptive anti-checker valid on NO tables within radius m of a YES center needs rank ≥log₂V(N−T,⌊m/2⌋)−log₂&#124;F\_K&#124; there with ≤T emitted addresses. |
| [LB060195](LB060195.md) | U3291 | Separating affine centers from single flips requires N nonadaptive mismatch-OR observations, or Σ\_j⌈1/ε\_j⌉≥N/4 for robust multiplicative counts. |
| [LB060196](LB060196.md) | U3302 | For a sparse vertical-derivative YES chart with ≥2(L+1) slack, each sound accepting path must read ≥N−L raw bits for the given circuit-count bound L. |
| [LB060197](LB060197.md) | U3307 | For a fixed invertible basis with hard sparse inverse images, adaptive Gap-MCSP anti-checkers on YES tables need r+&#124;Y&#124;≥N distinct basis rows plus raw and emitted addresses. |
| [LB060198](LB060198.md) | U3318 | Membership-only inversion of a marked Gap-MCSP fingerprint fiber needs 2^p(Q+R)≥2K/3 with p advice bits, Q queries, list size R and success ≥2/3. |
| [LB060199](LB060199.md) | U3320 | On the hard field-multiplier basis, exact anti-checkers require local rank r\_L plus global increment k plus y raw or emitted addresses ≥N if D(k+y+1)≤⌊N/10⌋. |
| [LB060200](LB060200.md) | U3321 | Boolean point-query recovery of the marked zero-table seed in the sparse generator family needs 2^p(Q+R)≥(1−ε)2^r with p advice bits and list size R. |
| [LB060201](LB060201.md) | U3336 | At fixed β, randomized anti-checkers of constant success using O(N^β) sampled addresses and O(N^β) summary bits require Ω(N) distinct adaptive raw reads. |
| [LB060202](LB060202.md) | U3348 | On the tensor family with matching ANF moments below order 2k, a deterministic classifier accepting F₀ with cap 2^B needs ≥2^k−B independent extra affine observations. |
| [LB060203](LB060203.md) | U3365 | Exact anti-checker generation using a fixed portfolio of ordered target-hit scans requires 20K\_tot+T\_tot≥N−L\_K across modes. |
| [LB060204](LB060204.md) | U3380 | Under the small-bias rank horizons, bounded interactive stopping portfolios for exact anti-checkers require H+2K\_tot+2√(3K\_tot A)+8A+2M/N²+T\_tot≥N−L. |
| [LB060205](LB060205.md) | U3382 | Under the interactive stopping-portfolio rank horizons, D≥N−L remains necessary with conditional incoming tape entropy given the prelude replacing worst-case message lengths. |
| [LB060206](LB060206.md) | October LB-0002 | An exact deterministic self-contained transporter of the switch-clause 3CNF family must inspect all r switch slots on the satisfiable baseline, even with a common oracle. |
| [LB060207](LB060207.md) | Affine Checkpoints §1, 2, 6 | For fixed adaptive affine anti-checker modes on Gap-MCSP with T total output addresses, unrestricted observations plus hit budgets obey H₀+K≥min(k+1,N−B−T). |
