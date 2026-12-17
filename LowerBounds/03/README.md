# 03 | Restricted gate bases, structure, depth and formulas

[All classes](../README.md) · [Plain-text registry](../LowerBounds.txt) · 65 entries

| Proof | Source | Lower bound and restrictions |
|:--|:--|:--|
| [LB030001](LB030001.md) | U0214 | At size n², sound complement Gap-MCSP query certificates need Ω(n² log n) inspections, and separating DNF needs exp(Ω(n² log n)) terms. |
| [LB030002](LB030002.md) | U0684 | When every NOT ancestor cone excludes public inputs, a size-s verifier projecting to monotone f has top-fiber ambiguity A satisfying M(f)&lt;=A(s+1), and an unambiguous verifier supplies one shared witness for all positive inputs. |
| [LB030003](LB030003.md) | U0862 | Every exact checkpoint decision invariant lies between the reachable and accepting sets, so a checkpoint embedding that separates an arbitrary predicate forces the invariant to compute that predicate, without extra gates for bit projections. |
| [LB030004](LB030004.md) | U0878 | The source constructs an always-true game whose every bounded-gap exact residual chain or valid one-sided bank must expose an endpoint computing the designated predicate f and therefore incur at least C(f) gates. |
| [LB030005](LB030005.md) | U0888 | For any f(x)=exists u forall v C(x,u,v), the displayed always-true game forces every winning existential strategy to output the bit f(x). |
| [LB030006](LB030006.md) | U0892 | There are guarded width-two chains with k stages whose exact boundary projection requires 2^k clauses on the original boundary alone although an O(k)-gate circuit represents it. |
| [LB030007](LB030007.md) | U0909 | The constructed true game forces every winning strategy to choose the canonical table and output its specified bit, while its complete indexed source itself has n^{h+o(1)} bits. |
| [LB030008](LB030008.md) | U0920 | For the constructed oracle, fixed-depth correct-polarity invariants of size N^(beta\_k) with admission exponent e must satisfy e max(1,beta\_k)&gt;=2^(k/2-2) for even k&gt;=6. |
| [LB030009](LB030009.md) | U0952 | Uniformly constructed true QBF templates force every winning strategy's designated answer bit to equal the original fixed-depth or arbitrary-depth decision predicate, with the stated explicit source size and block count. |
| [LB030010](LB030010.md) | U0953 | The answer-game construction and ordinary self-reduction give the stated mutual circuit-size bounds between QBF decision functions and full winning-policy circuits, including all addresses and output bits. |
| [LB030011](LB030011.md) | U1098 | Every exact shared circuit pair for the balanced canonical family requires more than floor(M/(128m)) unique gates. |
| [LB030012](LB030012.md) | U1103 | The robust quantified table-selection game forces every winning table outside the specified radius-delta Hamming neighborhoods of all permitted circuit descriptions. |
| [LB030013](LB030013.md) | U1108 | In the anchored bit-preserving transition family, exact checkpoint reproduction includes parity of z when a=1, forcing all parity inputs into the output cone. |
| [LB030014](LB030014.md) | U1153 | Every safety invariant for the constructed marker family for a fixed PSPACE language L restricts to L\_m and needs at least C(L\_m) gates. |
| [LB030015](LB030015.md) | U1182 | A uniformly constructed safe transition system can force every exact full-state decision invariant to encode its chosen hard predicate, separating trivial root verdicts from invariant acquisition. |
| [LB030016](LB030016.md) | U1184 | Exact boundary-only CNF for OR\_i(a\_i AND b\_i) needs exactly 2^k clauses because each clause excludes at most one maximal falsifying assignment. |
| [LB030017](LB030017.md) | U1207 | The projected guarded-reachability relation OR\_j(h\_j1 AND h\_j2) requires exactly 2^r clauses in auxiliary-free boundary CNF. |
| [LB030018](LB030018.md) | U1218 | On the unique height-three family, coverage and accuracy at the stated b,c thresholds force Omega(2^((1-b-2c)n)/n) decoder gates when b+2c&lt;1. |
| [LB030019](LB030019.md) | U1219 | Any feasible rank circuit of b\_V gates forces a Skolem selector of size O((v+1)(b\_V+poly(u+v))), transferring selector size lower bounds to rank circuits. |
| [LB030020](LB030020.md) | U1229 | For the signed-Horn boundary projection NOT AND\_i(a\_i OR b\_i), exact boundary-only CNF needs 2^m clauses of at least m literals each. |
| [LB030021](LB030021.md) | U1242 | For the constant-root games encoding a fixed EXP function f, every s-gate winning policy forces C(f\_n)&lt;=(n+1)s+poly(n). |
| [LB030022](LB030022.md) | U1337 | On the specified graph family DLDD size is exp(Omega(sqrt(tw(G)))) even with read-once decisions, internal complement and DAG sharing. |
| [LB030023](LB030023.md) | U1338 | On bounded-degree monotone graph CNFs the specified witness relation needs DNNF size exp(Omega(tw(G))), giving 2^Omega(N/log N) at linear width. |
| [LB030024](LB030024.md) | U1341 | For formal multivariate independent-set polynomial. nonnegative constants, + and ×, exponential size via useful-product decomposability and DNNF transfer. |
| [LB030025](LB030025.md) | U1528 | For fixed k,q a table on (k+1)ceil(log N) bits has ≥1/4 error against all size-N^k bounded-fanin q-block quantified circuits, including fixed padding fibers. |
| [LB030026](LB030026.md) | U1687 | A full singleton-endpoint sweep for the canonical hard function cannot have subpower ordinary charge with compact inverse and prefix-bit accessors. |
| [LB030027](LB030027.md) | U1751 | Under a paid ordinary component-root map of radius D and the specified majority size gap, the canonical graph robustness value exceeds 1/(4D). |
| [LB030028](LB030028.md) | U1797 | Integrated o(s)-gate ordinary predictors on the canonical source need differential-error budget ≥(1/3−o(1))s log₂ s. |
| [LB030029](LB030029.md) | U1813 | Integrable fixed-k face predictors integrated with o(s) ordinary gates on the canonical function require ≥(1/3−o(1))s(log₂ s)^k/k! incorrect labels. |
| [LB030030](LB030030.md) | U1823 | For packed permutation words and inverses giving canonical hard outputs, ordinary full-word gauge size g and K explicit exceptions cannot jointly yield a subpower product bank. |
| [LB030031](LB030031.md) | U1827 | Arbitrary fixed-k canonical face predictors with subcritical integrated gate count require B+C Q≥(1/3−o(1))s(log₂ s)^k/k! for label errors B and compatibility defects Q. |
| [LB030032](LB030032.md) | U1841 | A common ordinary flagged predictor with 3/4 coverage for the canonical evaluation-basis code over the specified binary field needs ≥s/poly(r)−1 gates. |
| [LB030033](LB030033.md) | U1844 | Fixed trace-one zero-only ordinary flagged prediction on the canonical source requires ≥s/poly(r)−1 gates under the specified inverse-polynomial slack. |
| [LB030034](LB030034.md) | U1878 | Three-variable majority needs exactly four full binary-basis gates in the disjointness-to-cap-n MCSP construction. |
| [LB030035](LB030035.md) | U1880 | A nonmonotone n-essential function retaining all other essential inputs in both cofactors of one input needs ≥n+1 AND/OR/NOT gates, yielding Ω(n log n) one-pass synthesis state. |
| [LB030036](LB030036.md) | U1962 | In AND/OR/NOT cones with e essential inputs and k common pivotal coordinates at opposite outputs, binary gate count b≥e+k−2. |
| [LB030037](LB030037.md) | U1980 | Bounded-degree expander quadratic parity masks require 2^Ω(n) DNNF size, including total size across unions of DNNF batches. |
| [LB030038](LB030038.md) | U1981 | Conjoining a fresh positive and b fresh negative literals to a nonconstant AND/OR/NOT core adds at least a+b gates, with exact wire-absorption correction. |
| [LB030039](LB030039.md) | U1995 | For e essential monotone inputs partitioned into r positive read-once modules, AND/OR/NOT size equals quotient size plus e−r. |
| [LB030040](LB030040.md) | U1996 | The specified monotone alternating chain with one shared variable has exact ordinary gate complexity e for e essential inputs. |
| [LB030041](LB030041.md) | U2009 | Ordinary AND/OR/NOT size with e essential inputs and r maximal unsigned aggregate groups equals quotient size plus e−r. |
| [LB030042](LB030042.md) | U2662 | Frozen final witness blocks of polylogarithmic width and reads cannot achieve constant centered MDS score on typical sources with K^σ code/advice bits for σ&lt;1 at suitable field scale. |
| [LB030043](LB030043.md) | U2781 | Exact planar read-twice degree-two fold representation of a source requiring Ω(2^m/m) gates needs nonlinear branch budget r≥m−3log₂(m+1)−O(1). |
| [LB030044](LB030044.md) | U2981 | Causal oracle-free sum-check policies attaining ≥31/32 for X=zF and Y=1−X over the specified prime field require exponential size for exponentially circuit-hard f. |
| [LB030045](LB030045.md) | U3189 | With an explicit hard M-bit query table a padded readback schedule needs Ω(M/log M) gates for time-only origin prediction even when all mutable reads are constant. |
| [LB030046](LB030046.md) | U3237 | Binary circuits whose acceptance set has log size o(N) and supports growing-wise uniform bits need ≥(8/5−o(1))N gates, including exact OPS Gap-MCSP. |
| [LB030047](LB030047.md) | U3248 | With log acceptance size o(N) and an unbiased r-wise accepted law, r→∞, full binary circuits need ≥(5/3−o(1))N gates even with sharing. |
| [LB030048](LB030048.md) | U3250 | Exact OPS Gap-MCSP separator graphs at fixed β need primal treewidth Ω(N^β) even with arbitrary fixed local relations. |
| [LB030049](LB030049.md) | U3252 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits require ≥(97/58−o(1))N gates via nonlinear control slack. |
| [LB030050](LB030050.md) | U3259 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits need ≥(57/34−o(1))N gates via weighted nonlinear targets. |
| [LB030051](LB030051.md) | U3264 | For fixed 0&lt;β≤1/2, polynomially many nonadaptive arity-N^γ local outputs with β+γ&lt;1 need outer degree and worst rejection certificate width Ω(N^β/log N) for Gap-MCSP. |
| [LB030052](LB030052.md) | U3266 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits need ≥(131/78−o(1))N gates by signed nonlinear control forests. |
| [LB030053](LB030053.md) | U3277 | With a shared affine sketch, Gap-MCSP field-sum rejection via q nonlinear local terms of arity ℓ needs q≥(1−η)(Mj/(emℓ))^j under the block-kernel parameters. |
| [LB030054](LB030054.md) | U3279 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits require ≥(635/378−o(1))N gates via double-raw source accounting. |
| [LB030055](LB030055.md) | U3282 | For full binary circuits accepting radius-q balls around unbiased r-wise centers, r≥4, the gate inequality for 378G gains 1206χ\_M+121χ\_T from neighborhood entropy. |
| [LB030056](LB030056.md) | U3286 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits need ≥(116/69−o(1))N gates via isolated roots. |
| [LB030057](LB030057.md) | U3288 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits need ≥(2638/1569−o(1))N gates by odd-triangle coupling. |
| [LB030058](LB030058.md) | U3294 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits need ≥(3229/1920−o(1))N gates via random matching slack. |
| [LB030059](LB030059.md) | U3297 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits need ≥(53768/31965−o(1))N gates via colored matchings. |
| [LB030060](LB030060.md) | U3306 | Full binary circuits with log acceptance size o(N) and growing-wise uniform accepted bits need ≥(3296/1959−o(1))N gates by length-adaptive fractional matching. |
| [LB030061](LB030061.md) | U3312 | On the binary-gate target graph, a maximum-matching distribution guarantees protected triangle or dummy demands probability ≥1/3 outside one-conflict cycles and ≥1/4 otherwise. |
| [LB030062](LB030062.md) | U3317 | At Gap-MCSP threshold S=n^4, splicing two size-s YES sources into a forced NO requires selector size ≥S−2s−3. |
| [LB030063](LB030063.md) | U3327 | Under the stated shared-core arborescence hypotheses with t≤1, eligible noncomplementary pairs add (1−H₂(3/4))Q\_V/2 to the pivot-adjusted lower bound for 3G. |
| [LB030064](LB030064.md) | U3341 | With disjoint captured controlling-pin pairs of weight W, the binary arborescence gate lower bound for 3G gains (2−log₂3)W−η(W,B−u) under the r-wise accepted law. |
| [LB030065](LB030065.md) | U3352 | Formula forests generating O(N^β)-address anti-checkers with constant success on the specified hard weight-Θ(N^β) law require Ω(N log N) total gates. |
