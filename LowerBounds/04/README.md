# 04 | Tapes, streaming, time, space, state and movement

[All classes](../README.md) · [Plain-text registry](../LowerBounds.txt) · 173 entries

| Proof | Source | Lower bound and restrictions |
|:--|:--|:--|
| [LB040001](LB040001.md) | U0199 | For exact MCSP streaming, affine width after t bits is ≥t−L, giving quadratic cumulative storage in the stated regime, and q\_t ANDs leave w\_t+q\_t≥t−L. |
| [LB040002](LB040002.md) | U0211 | For positive nondeterministic one-way streaming with ≤2^L accepted strings, periodic YES inputs require Σ\_i H(C\_i)≥(N−p+1)log₂&#124;U&#124;−pL over full configurations. |
| [LB040003](LB040003.md) | U0212 | At threshold n² and polynomial upper gap, almost all specified periodic YES inputs need Ω(2^n n² log n) cumulative workspace on every accepting positive nondeterministic streaming branch. |
| [LB040004](LB040004.md) | U0425 | In the declared bounded-word model, a deterministic SAT work-CM exponent mu and a co-nondeterministic SAT time exponent alpha must satisfy alpha(mu−1)≥1. |
| [LB040005](LB040005.md) | U0426 | For fixed sound SAT solvers with α(μ−1)&lt;1, a generator produces UNSAT instances on an eventual positive-density cylinder exceeding the deterministic CM cap or every short rejecting-branch cap. |
| [LB040006](LB040006.md) | U0429 | Under the declared joint branch and local-feasibility solver promises, the exponents satisfy beta(alpha nu−1)≥1, yielding the plastic-constant floor in the matched single-solver case. |
| [LB040007](LB040007.md) | U0430 | If one common rejecting branch has CM exponent nu and at most n^eta choice events, with a final rejecting-branch solver of exponent beta, necessarily beta max(nu−1,eta)≥1. |
| [LB040008](LB040008.md) | U0433 | For the stated same-branch CM, branching-footprint, index-size and decoder-time promises, beta max(k,q,nu−1,xi+q−1) must be at least one. |
| [LB040009](LB040009.md) | U0435 | A shared choice index and exceptional-choice list with the stated joint native and residual weighted costs must satisfy beta max(h,k,q,nu−1,z−1)≥1. |
| [LB040010](LB040010.md) | U0438 | Under the original hybrid resource contract, beta max(h,k,nu−1,z−1)≥1 or q≥1, because current decoder execution is charged but discarded rather than retained at every stage. |
| [LB040011](LB040011.md) | U0439 | For θ&gt;0, same-branch memoized replay requires β max(0,h,k,ν−1,ν−(1−q−δ)/θ)≥1. The θ=0 case is separate. |
| [LB040012](LB040012.md) | U0440 | Every table outside a finite easy class has a compact parent-circuit and next-bit certificate for its first dead prefix, and no sound nondeterministic one-way NO branch can halt before reading such a prefix. |
| [LB040013](LB040013.md) | U0446 | The all-offset splice argument gives expected cumulative memory Omega(N s log s), peak space Omega(s log s), and near-full pattern information at almost every input cut in the declared exact streaming model. |
| [LB040014](LB040014.md) | U0456 | The explicit sorted distinct-address INDEX family gives expected space Omega(N) and CM Omega(N²) for every fixed bounded-error one-pass partial-MCSP decider, including the stated mask-advice tradeoff. |
| [LB040015](LB040015.md) | U0457 | On the anchor promise, an exact deterministic forward-output transducer needs O(S)+O(A+(D+1)log(D+A+2))≥Θ(N), giving quadratic CM for sublinear YES-prefix capacity. |
| [LB040016](LB040016.md) | U0472 | Every sound winning sequential controller for the array-selector game needs p state bits, or p−1 after the available causal period deletion, regardless of certificate and local computation budgets. |
| [LB040017](LB040017.md) | U0499 | With constant initial charged workspace and bounded local growth, T≤CM≤T max(1,S), S²=O(CM+1), and CM=O(T²). |
| [LB040018](LB040018.md) | U0500 | The padded equality communication construction gives CM=Omega(n²/log² n) for deterministic SAT with one sequential read-only input head and a fixed number of locally growing work tapes. |
| [LB040019](LB040019.md) | U0528 | For deterministic halting on one work tape with fixed machine constants, CM≥T+Σ\_s max(0,T−q(n+2)s a^s), hence CM=Ω(T[1+max(0,log(T/(n+2)))]). |
| [LB040020](LB040020.md) | U0533 | In the restricted full-state forward-replay model, K stored checkpoints and Q replay steps cover the horizon exactly only if (K+1)(Q+1)≥H+1, and equal intervals attain the bound up to rounding. |
| [LB040021](LB040021.md) | U0832 | Under the manuscript's serialization and local-reduction contracts, fixed-level QSAT\_k excludes simultaneous caps mu+(k-2)sigma&lt;k and sigma&lt;1, with the separate space condition unnecessary at k=2. |
| [LB040022](LB040022.md) | U0833 | In the matched random-access and reduction model, no deterministic QSAT\_k solver has simultaneous exponents tau and sigma satisfying tau+(k-1)sigma&lt;k for fixed k&gt;=2. |
| [LB040023](LB040023.md) | U0883 | For the declared charged execution convention, T&lt;=CM&lt;=T S\_max and elementary O(log N)-bit transfers imply total transferred bits O(T log N). |
| [LB040024](LB040024.md) | U0897 | If a complete physical restart decoder meets the declared common clock and state-length contract, cumulative memory is at least the sum of the joint block-description deficits across all qualifying deadline windows. |
| [LB040025](LB040025.md) | U0906 | One fixed locally indexed Boolean skeleton has pinned-input promise families of explicit length n^{q+o(1)} whose decision languages lie outside coNTIME(o(n^q)) for each fixed q&gt;=2, despite compact soft-O(n) source descriptions. |
| [LB040026](LB040026.md) | U0918 | One oracle A satisfies P^A=NP^A while fixed even-depth QSAT\_k^A requires exponents at least 2^(k/2-2), so the collapse supplies no common polynomial exponent over all fixed depths. |
| [LB040027](LB040027.md) | U0929 | For an n-vertex DAG, minimum cumulative parallel black-pebbling cost lies between n and n(n+1)/2 and an optimum has the stated polynomial-size binary matrix certificate. |
| [LB040028](LB040028.md) | U0972 | Leaving n-x unfixed Boolean variables makes brute-force search polynomial n^d precisely at x=n-d log2(n), up to the declared rounding. |
| [LB040029](LB040029.md) | U0981 | Summing a size-m decision cost m^K over all successive restriction scales gives Theta(n^{K+1+o(1)}) in the declared wrapper and does not remove dependence on K. |
| [LB040030](LB040030.md) | U0993 | For the declared batch layout, the optimized joint exponent is 1+a+b when b&lt;=1/(1+a), and b+a/(1-b) otherwise, giving exactly two on the line a+b=1. |
| [LB040031](LB040031.md) | U1002 | For the declared exact sign-stream expander sources without rereads, one common YES distribution forces Omega(n) expected complete-state size and Omega(n^2) expected serialized cumulative memory across every permitted order. |
| [LB040032](LB040032.md) | U1034 | Under the faithful explicit-query and replay contracts, complete QSAT\_k evaluation with a SAT oracle requires w\_j+(k-2-j)s&gt;=k-1 for every weighted memory moment 0&lt;=j&lt;=k-2 when peak-space exponent s&lt;1. |
| [LB040033](LB040033.md) | U1036 | On the connected prism query family, canonical nearest-witness selection incurs Omega(QM/log M) total witness edits despite O(r log n) edits per query transition and a common witness requiring only n/3 initial edits. |
| [LB040034](LB040034.md) | U1037 | For full QSAT\_k with k&gt;=3 and the stated witness-edit replay, every admissible window exponent x satisfies max(s+x,lambda,eta(lambda))&gt;=1 for lambda=a-(k-2)x. |
| [LB040035](LB040035.md) | U1061 | Making n^u fully charged calls on size n^delta to a fixed SAT implementation of exponent K costs n^{u+delta K}, so selection does not erase the solver exponent. |
| [LB040036](LB040036.md) | U1066 | For exact deterministic QSAT\_k with N^delta macro-stages, N^s persistent bits and N^lambda total transition time per stage, max(lambda,(delta+lambda+(k-1)s)/k)&gt;=1. |
| [LB040037](LB040037.md) | U1069 | All-input QSAT\_k RAM partitions with segment-count, live-import, duration and local-write exponents r,i,a,w require max(r,i,(a+(k-2)w)/(k-1))&gt;=1. |
| [LB040038](LB040038.md) | U1075 | With explicit fresh SAT calls and external state including query buffer of exponent beta&lt;1, exact QSAT\_k requires external clock exponent omega&gt;=k-1-(k-2)beta. |
| [LB040039](LB040039.md) | U1118 | In the stated bit-RAM model exact uniform decision for succinct acyclic Horn instances with the specified height parameter q needs time exponent tau&gt;=q/2. |
| [LB040040](LB040040.md) | U1119 | Under the matched bit-local QSAT\_k transfer, the simultaneous global time and space exponents alpha,beta obey alpha&gt;=1 and alpha+(k-1)beta&gt;=k. |
| [LB040041](LB040041.md) | U1135 | Under the stated long-distance reread model one accepting input has R\_k+CM\_first/Q&gt;=L for distinct repeated misses and state bits charged at original reads. |
| [LB040042](LB040042.md) | U1164 | On the declared uniform source, pointwise error at most 1/3 and expected q=o(n log n) force expected pathwise cumulative memory at least N^(2-o(1)). |
| [LB040043](LB040043.md) | U1170 | For class-wide Sigma\_kTIME[N^H] coverage with bounded local CNF generation, the matched three- and four-block checkpoint branch exponents must each reach H whenever applicable. |
| [LB040044](LB040044.md) | U1172 | For the stated simultaneous time, space and CM exponents c,d,mu every fixed r&gt;=1 requires max(f\_r(c)(mu+(r-1)d),c^r d)&gt;=1 with the specified checkpoint recurrence. |
| [LB040045](LB040045.md) | U1186 | Under the adjacent-head schedule and uniform vertex-cover law, expected cumulative memory is at least log2(3/2)\*2^(-2 Delta-1)\*sum\_i m\_i for induced crossing matching sizes m\_i. |
| [LB040046](LB040046.md) | U1196 | Static convolution in the stated restart model forces 8 E[CM\_ser]+32T+32tau&gt;=tau\*d\*gamma with tau=floor(r/(8w)). |
| [LB040047](LB040047.md) | U1197 | Computing the specified labelled bilinear output sequence from random-access inputs requires expected serialized cumulative memory plus time Omega(d^2/w), even with adaptive output order, under the charged separated-reply and restart-state contracts. |
| [LB040048](LB040048.md) | U1200 | For exact adaptive read-once evaluation of the expanding-graph quadratic parity function, the complete restart-state model forces quadratic expected bit cumulative memory, including the stated bounded-error and fixed-word extensions. |
| [LB040049](LB040049.md) | U1220 | For the indexed upward numerical height construction, bounded-height feasibility is coNP-complete even at a fixed height, while polynomial-height feasibility is PSPACE-complete and excludes uniformly subpolynomial deterministic space in the specified encoding. |
| [LB040050](LB040050.md) | U1230 | In the specified randomized higher-QSAT model with cd&lt;1, complete time and space exponents c,d require c+(ell-2)d&gt;=ell-1. |
| [LB040051](LB040051.md) | U1232 | The hybrid randomized higher-QSAT schedule forces min(c/ell+d,(c+(ell-2)d)/(ell-1))&gt;=1 when cd&lt;1 in the charged simulation model. |
| [LB040052](LB040052.md) | U1234 | With exact catalyst restoration, the clean cumulative memory of the stated one-pass model is Omega(n^2) in the worst case regardless of dirty capacity. |
| [LB040053](LB040053.md) | U1268 | In deterministic one-pass finite-alphabet streams without replay or free storage, the MCSP equality family forces auxiliary space Omega(n^2 log n) and cumulative memory Omega(2^n n^2 log n) on infinitely many YES inputs. |
| [LB040054](LB040054.md) | U1318 | For the exact signed-(2,2) 3CNF gadget with one sequential input head, head motion H, reversals R and visited-cell space S satisfy H(S+1)=Omega(N^2/log N) and (R+1)(S+1)=Omega(N/log N), with the stated same-run cumulative-memory refinement. |
| [LB040055](LB040055.md) | U1339 | In the specified sole-tape fixed-origin model almost every diagonal input simultaneously forces time Omega(N^2) and cumulative memory Omega(N^3) for each fixed solver. |
| [LB040056](LB040056.md) | U1340 | For separate T5 diagonal decision family. same sole-tape model, t=Ω(N²/log N), CM=Ω(N³/log² N). |
| [LB040057](LB040057.md) | U1364 | For the stated stationary search conditioned on basin A, expected exit time is at least 1/(4Phi), expected CM at least (h-1)\_+/(4Phi) and expected peak at least h. |
| [LB040058](LB040058.md) | U1387 | For full bit-local QSAT\_k with j&gt;=1, k&gt;=2j+2 and space exponent s&lt;1, one-sided accepting paths need moment exponent m\_j&gt;=j+1 under complete charged serialization. |
| [LB040059](LB040059.md) | U1407 | In the fixed visited-work model with local SAT encoding, one-sided UNSAT recognizers require α(m−1)≥1 for nondeterministic time α and deterministic cumulative-memory exponent m. |
| [LB040060](LB040060.md) | U1423 | For fixed local-head UNSAT recognizers, αm≥2 or β(m−1/α)≥1 for accepting-time exponents α,β and work-CM exponent m in the stated encoding. |
| [LB040061](LB040061.md) | U1461 | In the fixed local-head UNSAT model, accepting live-area exponent λ≥1/η+1/α for nonreachability time exponent η and UNSAT time exponent α. |
| [LB040062](LB040062.md) | U1473 | A local-policy grammar of size exponent k on the same UNSAT accepting path as work-CM exponent m requires α max(k,m−1)≥1 for UNSAT accepting-time exponent α. |
| [LB040063](LB040063.md) | U1514 | Fixed-degree address area J\_D for local-head UNSAT recognition has exponent λ≥1/η+1/α for nonreachability and UNSAT time exponents η,α. |
| [LB040064](LB040064.md) | U1515 | The copied-word native source needs Ω(N²/polylog N) fixed-degree absolute-address area on almost all of its rejecting half-cylinder. |
| [LB040065](LB040065.md) | U1559 | Source-relative live-area exponent λ≥1/η+1/α in the local-head UNSAT model with charged point challenges and time exponents η,α. |
| [LB040066](LB040066.md) | U1601 | Every exact SAT decider and sound partial controller encounter arbitrarily large hybrid failures above the log-log cutoff at (q,r,v,h)=(1.201,1.2001,1.1001,.5001). |
| [LB040067](LB040067.md) | U1605 | For a fixed joint-polynomial SAT solver, sound monotone hybrid controllers at exponents (1.284,.545,1.128) miss arbitrarily large UNSAT roots under the specified cutoff. |
| [LB040068](LB040068.md) | U1608 | Uniform UNSAT runs with common baseline k, word decoder q, deviation mass ν and fixed sound complete co-SAT rejection exponent β require β max(k,q,ν+q−1)≥1. |
| [LB040069](LB040069.md) | U1610 | For each d≥2 some collapse oracle with physically stored queries forces exact polynomial oracle-SAT deciders to have joint time, space and CM exponents ≥(d,d,2d) on an unbounded sequence. |
| [LB040070](LB040070.md) | U1626 | With fixed polynomial SAT solver, immutable weighted-cost child ports and strict child moments, the monotone hybrid at (q,h,β,κ,v)=(1.285,.545,.7,.1,1.05) misses unbounded UNSAT roots. |
| [LB040071](LB040071.md) | U1628 | Exact polynomial SAT runs with baseline k, decoder q, marked interval count ρ, remaining deviation duration ν and sound complete co-SAT exponent β require β max(k,ρ,q,ν+q−1)≥1. |
| [LB040072](LB040072.md) | U1630 | For a physical-query collapse oracle, complete sound existential or MA/AM UNSAT admissions force time and space Ω((N/log N)^d) with probability ≥1−2ε−o(1) on common hard roots. |
| [LB040073](LB040073.md) | U1643 | Reorderable source-bound SAT escrow plans with N^1.285 credit, .545 frame and descendant caps and fixed jointly polynomial solver must miss arbitrarily large UNSAT roots. |
| [LB040074](LB040074.md) | U1646 | With a fixed jointly polynomial SAT solver, nested ordered streaming filters under .545 workspace, 1.285 child moment and N^.285 scans cannot cover all large UNSAT roots. |
| [LB040075](LB040075.md) | U1649 | Under the stated first-read and transient-area conditions, exact polynomial SAT with co-SAT exponent β cannot sustain q&lt;1 and max(k,ρ,ν−1,0)&lt;λ&lt;1/β on every large UNSAT run. |
| [LB040076](LB040076.md) | U1651 | For a physical-query collapse oracle, b-block FALSE-QSAT\_k winning strategies on hard roots require time and space Ω((N/log N)^(d^j)) on some play for even k≥2j+b+2. |
| [LB040077](LB040077.md) | U1661 | For a fixed joint-cap SAT solver, private-state ternary controllers under pathwise N^1.285 escrow and .545 frame space miss arbitrarily large UNSAT roots with the specified tail policy. |
| [LB040078](LB040078.md) | U1662 | With jointly checked deviation and pin intervals, the stated first-read conditions exclude q&lt;1 and max(k,ρ,π,max(ν,ω)−1,0)&lt;λ&lt;1/β on all large UNSAT runs. |
| [LB040079](LB040079.md) | U1663 | Authenticated streaming-filter hybrids at .555 space with N^.285 scans, N^.84 page fills and the stated strict child moment miss arbitrarily large UNSAT roots. |
| [LB040080](LB040080.md) | U1665 | Physical-query oracle stochastic FALSE-QSAT\_k portfolios force time and space Ω((N/log N)^(d^j)) with probability ≥1−2ε−1/m on hard roots for even k≥2j+b+2R+2. |
| [LB040081](LB040081.md) | U1677 | For the joint-cap SAT solver and sound private-state escrow model, unbounded UNSAT roots defeat all dyadically allocated seeds at N^1.288 credit and .545 space. |
| [LB040082](LB040082.md) | U1678 | With authenticated filters and strict child moment, even weighted LRU hybrids at .555 space, N^.285 scans and N^.84 actual fills miss arbitrarily large UNSAT roots. |
| [LB040083](LB040083.md) | U1682 | At the specified SAT caps a growing prefix of any fixed effective globally sound partial UNSAT portfolio misses common arbitrarily large roots. |
| [LB040084](LB040084.md) | U1692 | Even with authenticated tail forks, sound joint-cap SAT escrow controllers at (1.289,.545,1.834) time, space and CM miss common arbitrarily large UNSAT roots. |
| [LB040085](LB040085.md) | U1693 | Authenticated dyadic LRU streaming hybrids under the scan and child moment contracts with offline fill budget N^.84/8 miss arbitrarily large UNSAT roots. |
| [LB040086](LB040086.md) | U1694 | With absolute override intervals and full endpoint gluing, uniform UNSAT runs cannot meet the stated joint override-cost, residual replay and co-SAT clock contraction conditions. |
| [LB040087](LB040087.md) | U1695 | Effective sound UNSAT portfolios with streamed padding lengths at (t,s,κ,λ)=(1.286,.545,.002,1.001) miss common arbitrarily large roots at every listed length. |
| [LB040088](LB040088.md) | U1708 | Common value and last-change RAM anchors with demand-only overrides cannot jointly meet the stated retained PACD certificate and selected-check budgets on all required runs. |
| [LB040089](LB040089.md) | U1709 | With the respective strict scan, moment and replay contracts, authenticated GreedyDual streaming SAT hybrids miss unbounded UNSAT roots at both (1.286,.555) and (1.276,.570). |
| [LB040090](LB040090.md) | U1711 | Sound eventually complete existential-first b-block FALSE-QBF\_k admission with immutable prefix exponent w&lt;1 and deterministic tail requires c+(k−b)s≥k−b+1. |
| [LB040091](LB040091.md) | U1721 | Sound adaptive SAT escrow with persistent root-interval trees, unfolded piece caps and fixed joint-cap solver still misses unbounded UNSAT roots at (1.289,.545) time and space. |
| [LB040092](LB040092.md) | U1723 | Even shared finite-state interval summaries on root-flat ropes miss arbitrarily large UNSAT roots at (1.276,.570) under the stated moment, live-piece and charged replay contracts. |
| [LB040093](LB040093.md) | U1725 | On genuine runs with guarded demand relays the retained PACD cascade precludes the stated simultaneous subcritical guard and value budgets. |
| [LB040094](LB040094.md) | U1726 | Eventual 2/3 versus 1/3 FALSE-QBF\_k admission with b blocks and sublinear prefix, coins and space requires c+ρ+(k−b−1)max(s,ρ)≥k−b. |
| [LB040095](LB040095.md) | U1728 | Eventual bounded-gap FALSE-QBF\_k admission with b blocks, sublinear prefix and space and polynomial read-once randomness requires c+(k−b)s≥k−b. |
| [LB040096](LB040096.md) | U1738 | Under strict moment and live-piece caps, authenticated mixed scan/index-cache hybrids still miss unbounded UNSAT roots at (1.276,.570). |
| [LB040097](LB040097.md) | U1739 | Given a fixed exact polynomial reference, no single effective finite-return-sound wrapper generator strictly improves the actual joint UNSAT radius of every exact polynomial solver. |
| [LB040098](LB040098.md) | U1740 | Tagged RAM repairs with a fixed clocked decoder cannot meet the specified simultaneous subcritical repair and mixed demand budget on all required runs. |
| [LB040099](LB040099.md) | U1742 | With sublinear prefix and baseline exponent s₀&lt;1, eventual sound FALSE-QBF coverage by bounded-growth tails requires excess area exponent e≥2 or c+r s₀≥r+1. |
| [LB040100](LB040100.md) | U1753 | One near-worst UNSAT sequence excludes all strict seed-adjusted radius improvements in the fixed sound self-envelope interpreter with seed weight 2^ℓ(ℓ+1)(ℓ+2). |
| [LB040101](LB040101.md) | U1754 | Even with bounded fragment batches and union-volume charging, the stated sound finite-state rope hybrids miss unbounded UNSAT roots at (1.276,.570). |
| [LB040102](LB040102.md) | U1755 | The exact minimum constant-tag interval count over all authentic no-write-compatible RAM completions with fixed pins equals the sum of the specified per-address path optima. |
| [LB040103](LB040103.md) | U1757 | With sublinear immutable prefix, occupancy threshold and above-threshold excursion length, eventual sound bounded-growth FALSE-QBF\_k tails require c+(k−b)s≥k−b+1. |
| [LB040104](LB040104.md) | U1768 | With the stated acquisition and moment caps, adding the root-only selected affine quotient mode to the (1.276,.570) hybrid still leaves arbitrarily large UNSAT exceptions. |
| [LB040105](LB040105.md) | U1769 | Exact-budget RAM demand pin optimization contains vertex cover and exhibits an unbounded ratio of integral to fractional record cost on explicit metadata. |
| [LB040106](LB040106.md) | U1770 | Within the fixed finite-return-sound sequential-seed interpreter a common UNSAT sequence excludes every strict improvement in the depth-weighted time and space radius. |
| [LB040107](LB040107.md) | U1771 | For eventual sound FALSE-QBF\_k coverage with sublinear prefix and r=k−b, the stated multilevel occupancy and streak simulation exponent must be ≥1. |
| [LB040108](LB040108.md) | U1815 | The frozen private-support amplifier image of locally complete proper 3-CNF inherits the specified simultaneous time and space exclusion despite disabling elementary elimination modes. |
| [LB040109](LB040109.md) | U1818 | Under subpower degree-d ANF feature count, full tagged-memory dyadic compression on winning strategies cannot meet the specified simultaneous time and leaf caps. |
| [LB040110](LB040110.md) | U1832 | Exact tagged-memory ANF quotient DAGs cannot sustain the stated joint subcritical time and residual-count profiles on covered runs, with equality fills obstructing fixed-order compression. |
| [LB040111](LB040111.md) | U1860 | The alternating-pair order forces n^(1.46−o(1)) scanning time for the specified key-interval bisection and filtered-run merging method. |
| [LB040112](LB040112.md) | U1881 | Prefix-transparent one-pass cap-arity MCSP with a common hint compatible with a≤b requires Ω(min(2^a,b log(b+2))) continuation bits on some length-2^a input. |
| [LB040113](LB040113.md) | U1886 | Exact deterministic random-access robust QBF₂ solvers require time and writable space exponents t+s≥2 even with read-only length advice of exponent a&lt;1. |
| [LB040114](LB040114.md) | U1891 | Exact or fixed-factor gap optimization of constant counterexample banks on the false two-block CAS promise with supplied fallback requires ordinary time and space exponents t+s≥2. |
| [LB040115](LB040115.md) | U1894 | Robust QBF₂ deterministic profiles require (c+(h−1)s)A^(h−2)≥h for each fixed h≥2 with A=max(1,(c+s)/2), including advice a with aA^(h−2)&lt;1. |
| [LB040116](LB040116.md) | U1897 | Distinct-address partial MCSP with unsupplied prefix masks of size b=Θ(n+2^h/h) in the stated h range forces Ω(b log(b+2)) peak and Ω(2^n b log(b+2)) cumulative state. |
| [LB040117](LB040117.md) | U1902 | Exact one-pass cap-n MCSP on permutation-matching cofactors needs Ω(n log n) midpoint bits. |
| [LB040118](LB040118.md) | U1914 | One-pass positive-only partial-mask optimum tracking needs mh bits for the late challenge, or at least (1−H₂(ε))mh bits with error ε. |
| [LB040119](LB040119.md) | U1920 | Exact one-pass partial MCSP on distinct addresses with unsupplied b-gate prefix masks requires Ω(b log b) state bits despite a short suffix. |
| [LB040120](LB040120.md) | U1922 | A common-suffix family of cap-n lexicographic canalizing YES tables requires Ω(n log n) retained bits for exact minimum synthesis. |
| [LB040121](LB040121.md) | U1943 | Exact local singleton witness readout for the paired-literal partial gadget on robust width-three SAT requires 1+τ+σ≥φ. |
| [LB040122](LB040122.md) | U1949 | Robust QBF2 simultaneous resource exclusions transfer to the bit-local image with adjacent opposite occurrences per named outer variable. |
| [LB040123](LB040123.md) | U1961 | For the compact-mask disjointness family, bounded-error p-pass partial minimum synthesis needs p(S+log I)=Ω(2^h) on I-bit records. |
| [LB040124](LB040124.md) | U2007 | Exact distinct-address cap-n partial synthesis with d&lt;D/q bits of join-semilattice state needs ≥log₂ binom(q,q/2) side bits on the stated prefix-mask family. |
| [LB040125](LB040125.md) | U2028 | Exact SAT controllers with adaptive complete append-only MCSP, polylog gate caps, polynomial table volume and subpower concurrency exclude (t,s)=(1.5,0). |
| [LB040126](LB040126.md) | U2029 | Exact SAT and robust QBF\_k controllers with physical polylog fixed-PH queries inherit ordinary forbidden profiles, including QBF2 at (1.4,.5). |
| [LB040127](LB040127.md) | U2030 | Explicit subpower queries reducible in polynomial time to the source or its complement preserve strict SAT and robust QBF\_k time-space exclusions. |
| [LB040128](LB040128.md) | U2033 | Exact robust QBF\_k controllers with fractional same-contract children, charged τ-moment, space σ and polylog fixed-PH queries need τ+(k−1)σ≥k. |
| [LB040129](LB040129.md) | U2035 | Exact SAT and robust QBF\_k controllers with fixed-PH calls bounded by the stated iterated-log caps inherit strict ordinary time-space exclusions. |
| [LB040130](LB040130.md) | U2047 | Robust QBF2 adaptive complete lex MCSP controllers with serialized streams and cap exponent δ&lt;1/15 cannot attain (t,s)=(1.4,.5). |
| [LB040131](LB040131.md) | U2048 | Exact robust QBF\_k distinct-address stream controllers with charged compact prefix merges and short decisions require A+(k−1)max(s,p)≥k. |
| [LB040132](LB040132.md) | U2049 | For a fixed computable subpower query cap dominating U2035 caps, strict ordinary SAT and QBF\_k exclusions persist under the stated fractional child budgets. |
| [LB040133](LB040133.md) | U2060 | FLMV time-space exclusions persist on the length-regular QBF2 image with ≤3 occurrences per inner variable and adjacent opposite-sign outer occurrences. |
| [LB040134](LB040134.md) | U2062 | Exact robust QBF\_k lex-stream controllers under the semantic median contracts for k≥3 inherit the stated joint exclusion, including (3,1.7,.5,.2,.4,.2). |
| [LB040135](LB040135.md) | U2064 | Restartable cap-arity QBF\_k stream controllers under charged seed and replay contracts exclude t&lt;A≤2 with ν/2&lt;1 and A+(k−1)max(s,ν/2)&lt;k. |
| [LB040136](LB040136.md) | U2081 | Exact robust QBF2 controllers with adaptive concurrent nonrestartable complete cap-arity streams require max(χ,ν/2,(t+max(s,κ))/2)≥1. |
| [LB040137](LB040137.md) | U2083 | Exact robust QBF\_k controllers with irreplayable arbitrary-order cap-arity streams inherit the stated randomized time lower bounds at subpower space and concurrency. |
| [LB040138](LB040138.md) | U2084 | Upward reply-robust SAT controllers on the stated genuine complete cap-arity streams with subpower workspace and concurrency exclude t&lt;1.759. |
| [LB040139](LB040139.md) | U2086 | Serialized restartable complete cap-arity QBF2 controllers exclude (t,s,ν)=(1.4,.5,1.4) under the stated charged evaluation contract. |
| [LB040140](LB040140.md) | U2100 | Exact robust QBF2 arbitrary-order concurrent irreplayable complete cap-arity stream controllers need t+max(s,κ)≥2 when ν≤t. |
| [LB040141](LB040141.md) | U2101 | Mixed robust QBF2 controllers with complete cap-arity streams, polylog fixed-PH calls and strict fractional reduced-child A-moment need A+max(s,p,κ)≥2. |
| [LB040142](LB040142.md) | U2108 | Sound nondeterministic fixed-tape evaluation of all clean code-bearing CLEAN-REACH\_r queries needs t+(r−1)s≥r at s&lt;1 for fixed r≥2. |
| [LB040143](LB040143.md) | U2113 | Local left-positive robust QBF\_k controllers with coherent sparse accepting codes and charged positive recursion need P^m(P+dσ)≥d+1 for the stated m,d. |
| [LB040144](LB040144.md) | U2120 | Full sound robust QBF\_k FALSE recognition with branch work P, workspace S and consumed-choice exponent R requires max(R,(P+(k−1)S)/k)≥1. |
| [LB040145](LB040145.md) | U2129 | Exact arbitrary-order QBF2 complete MCSP controllers under signed dead-prefix recursion require max(q,(A+B)/2)≥1. |
| [LB040146](LB040146.md) | U2143 | Exact QBF2 lex MCSP controllers with sublinear-mass sound prefix-cylinder banks must attain compiled exponent E≥1 under the specified width limits. |
| [LB040147](LB040147.md) | U2144 | Mixed QBF2 controllers with the stated pivot cuts or quantified-query contraction and charged children require A+max(s,p,κ)≥2. |
| [LB040148](LB040148.md) | U2160 | Exact complete lex MCSP stream controllers under the sparse median contract exclude E&lt;1, including (t,s,δ,χ,κ)=(1.4,.5,.08,1.15,0). |
| [LB040149](LB040149.md) | U2161 | Mixed QBF2 cap-arity stream controllers with higher-level subpower queries covered by fractional strategies or charged smaller children need A+max(s,p,κ)≥2. |
| [LB040150](LB040150.md) | U2174 | Exact robust QBF2 complete streams combining direct, lex block and sparse median channels need A+B≥2 under strict physical moment and local work caps. |
| [LB040151](LB040151.md) | U2177 | Arbitrary-order complete QBF2 streams with sublinear aggregate signed-record mass and the specified paid local work need A+B≥2. |
| [LB040152](LB040152.md) | U2182 | Deterministic VHB evaluation at fixed roots needs worst-case exponent γ≥min(R\_T,R\_S) when this minimum exceeds one. |
| [LB040153](LB040153.md) | U2188 | Exact mixed QBF2 stream controllers need A+B≥2 under compiler-image coverage, strict moments and sublinear aggregate near/far record mass. |
| [LB040154](LB040154.md) | U2197 | Exact deterministic VHB evaluation with σ&lt;min(R\_T,R\_S,R\_B) requires γ+σ≥R\_T+min(R\_T,R\_B). |
| [LB040155](LB040155.md) | U2204 | Charged shared epoch anchors and interleaved stream replay need A+B≥2 under the specified journal and lifetime coverage. |
| [LB040156](LB040156.md) | U2212 | At balanced VHB roots r, accepting branches with indexed transition-choice circuits cannot cover all YES queries when max(σ,δ)&lt;r and γ+σ+δ&lt;2r. |
| [LB040157](LB040157.md) | U2221 | Strictly bounded exact arbitrary-order QBF2 complete MCSP controllers with fractional physical caps require a scale of M^(1−γ−o(1)) calls of width M^(γ+o(1)). |
| [LB040158](LB040158.md) | U2227 | Existential VHB recognition at balanced root r&gt;1 with γ≥r and σ&lt;r/γ requires γ+σ≥r+r²/γ for full YES coverage. |
| [LB040159](LB040159.md) | U2235 | Strict native-resource MCSP controllers require arbitrarily large genuine FALSE sources with a bin of ≥m^(1−γ−o(1)) heavy occurrences under semantic mass charging. |
| [LB040160](LB040160.md) | U2237 | At t+max(s,κ)&lt;2, exact fractional-cap MCSP controllers require ≥m^(1−γ−o(1)) distinct heavy functions on arbitrarily large genuine FALSE sources. |
| [LB040161](LB040161.md) | U2242 | Balanced-root VHB existential recognition with subpower visited space needs γ≥2r by finite checkpoint depth, with a stronger joint exclusion at positive space. |
| [LB040162](LB040162.md) | U2250 | Robust QBF2 routed MCSP controllers need max((t+Aβ+max(s,κ+β))/2,q₀,t−θ)≥1 with q₀ charging core, child, advice and residual distinct dense mass. |
| [LB040163](LB040163.md) | U2282 | Robust QBF2 controllers accepting at the first complete MCSP YES reply require max((t+σ)/2,c)≥1 under the specified genuine FALSE prefix caps. |
| [LB040164](LB040164.md) | U2337 | Literal replay anchors with horizon T, replay cap B and maximum coarse gap L require K≥T/(B+L)−1 extra anchors. |
| [LB040165](LB040165.md) | U2397 | For the canonical fixed-PH hard family, online bounded-word RAM time n^(t+o(1)) with 2t&lt;k forces reachable ROM footprint and decoder size ≥n^(k−t−o(1)). |
| [LB040166](LB040166.md) | U2505 | On the compact indexed U2492 family, a deterministic halting machine needs space n^(k/2−o(1)), rising to n^(k−o(1)) for log T=n^o(1). |
| [LB040167](LB040167.md) | U3239 | For deterministic exact one-pass OPS Gap-MCSP in any fixed order, total continuation entropy is ≥b(N/2−L) for b=Θ(s log s) and L=log₂&#124;F\_K&#124;. |
| [LB040168](LB040168.md) | U3255 | Deterministic OPS Gap-MCSP on one one-way input and one unit-motion work tape needs mean time Ω(Nr) or schedule entropy Ω(r) on the constructed r-wise YES law. |
| [LB040169](LB040169.md) | U3269 | Exact deterministic or nondeterministic Gap-MCSP on one one-way input and one two-way unit-motion work tape requires Ω(N^(1+β)/(log N)^4) worst YES accepting time for fixed 0&lt;β&lt;1. |
| [LB040170](LB040170.md) | Affine Checkpoints §1, 2, 5 | For a one-pass exact Gap-MCSP separator in any fixed raw-bit order, cumulative complete state widths satisfy ∑ b\_i ≥ k(N−k+1−B)/2, even with spliceable nondeterminism. |
| [LB040171](LB040171.md) | Affine Checkpoints §1, 7 | For Gap-MCSP with a pausable one-way input and one unit-motion work tape, worst shortest YES time is Ωβ(N^(1+β)/log N), even for nondeterministic machines. |
| [LB040172](LB040172.md) | U3419 | For deterministic random-access SAT time exponent t with mask-free reconstruction of every sufficiently large UNSAT run (shared b, total private r, preprocessing p, query q), both [b+max(p,q) ≥ 1 or r+q ≥ 1] and [b ≥ 1/t² or max(p,q) ≥ 1/t or r+q ≥ 1/t+1/t²] are necessary. |
| [LB040173](LB040173.md) | U3661 | For every fixed ε&gt;0, almost all parity UNSAT inputs admit no input-adaptive LB040172 representation with both (B+1)max(P,Q) and (R+1)Q ≤ N^(1−ε), even for any fixed finite portfolio. |
