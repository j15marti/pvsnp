# 02 | XOR/AND circuits, nonlinear gates and gate substitutions

[All classes](../README.md) · [Plain-text registry](../LowerBounds.txt) · 53 entries

| Proof | Source | Lower bound and restrictions |
|:--|:--|:--|
| [LB020001](LB020001.md) | U0697 | The explicit three-AND Boolean function has an existential projection of exact multiplicative complexity four, and independent conjunctions amplify the respective counts to 4r-1 and 5r-1. |
| [LB020002](LB020002.md) | U0698 | The explicit four-AND function projects to degree seven and therefore needs at least six ANDs, giving the stated asymptotic 7/5 lower threshold for universal multiplicative overhead. |
| [LB020003](LB020003.md) | U0708 | The minimum AND count needed to output every gate function of a Boolean circuit equals the dimension of the gate-function span modulo the affine input span, with a polynomial-size XOR reconstruction. |
| [LB020004](LB020004.md) | U0714 | For a Boolean generator with r seed bits, degree cap d and g AND gates, rank-one affine hitting requires n&lt;=min(sum(i=1..d) binomial(r,i),r+g), and the stated monomial construction attains the bound. |
| [LB020005](LB020005.md) | U0913 | For the stated authenticated clause-local guards, rational coverage modulo the specified power of two forces some contributing term to exceed the source degree threshold in combined AND count, affine codimension and dyadic precision. |
| [LB020006](LB020006.md) | U1070 | For explicit AND/XOR/NOT DAGs and low-AND formula trees. separate black-box oracle scope, f\_t on 2t+1 bits has no nonzero translation period, needs exactly t AND gates and rank 2t+1 in every exact affine factorization. |
| [LB020007](LB020007.md) | U1144 | Evaluating the trace family jointly on every x and a coefficient set of density above 3/4 needs at least ceil((R+m-1)/2) AND gates for trace-map rank R. |
| [LB020008](LB020008.md) | U1148 | For a transitive binary code of dimension R, preprocessing A bits followed by q AND gates cannot predict coverage alpha at error delta on a density-mu promise unless A+2q+b&gt;=alpha R(1-H2(delta))+log2(mu). |
| [LB020009](LB020009.md) | U1190 | For a guard with a AND gates and h affine output tests, every nonzero degree-d integer coefficient c forces a+h+v2(c)&gt;=d. |
| [LB020010](LB020010.md) | U1201 | Every nonempty fiber of a g-AND, t-output circuit contains through each point a flat of codimension at most g+t, forcing g&gt;=c-t when all such flats have codimension at least c. |
| [LB020011](LB020011.md) | U1202 | For all pairwise products of k bits the exact AND requirement at any target agreement is the least g whose sharp agreement curve beta\_k(g) reaches that target. |
| [LB020012](LB020012.md) | U1238 | The selected scalar of the canonical odd-Tseitin strategy has full Boolean degree n, forcing s+g+q&gt;=n for a fixed XOR-AND-NOT circuit with s cached bits, g AND gates and q adaptive affine replies. |
| [LB020013](LB020013.md) | U2356 | Unique S-bit midpoint challenges in the fixed dyadic game require ≥S−1 AND gates in scalar AND/XOR/NOT representations. |
| [LB020014](LB020014.md) | U2368 | On the stated Q1 slice, deterministic XAG sign recognition needs ≥M^(1/2−o(1)) ANDs and existential recognition ≥M^(1/(2p)−o(1)) given SAT evaluator exponent p. |
| [LB020015](LB020015.md) | U2443 | Shared binary nonlinear fingerprints on independent canonical deletions require A+b≥W to isolate zero with A AND gates and b output bits. |
| [LB020016](LB020016.md) | U2523 | On the canonical PIAC family every normalized direct XOR/AND gate graph has chronological operand rank d with d+1=Ω\_k(n^(k/3)). |
| [LB020017](LB020017.md) | U2794 | Some N-bit tables require Ω(√N) AND gates even allowing arbitrary affine auxiliaries and parity or existential projection at fixed relative distortion &lt;1/2. |
| [LB020018](LB020018.md) | U2810 | Even with arbitrarily many ordered alternating quantifier blocks in XOR/AND/NOT matrices, some m-input tables need Ω(2^(m/2)) binary AND gates. |
| [LB020019](LB020019.md) | U3083 | For ≥15/16 of balanced k-input tables, a single sound existential affine-AND residual with constant coverage needs Ω(2^(k/2)) AND relations even with private affine state. |
| [LB020020](LB020020.md) | U3093 | Exact L-pair inner product under adaptive affine control of leaf codimension r and k terminal AND gates requires r+k≥L, with agreement ≤(1+min(1,2^(r+k−L)))/2. |
| [LB020021](LB020021.md) | U3232 | A one-mode joint decoder covering the sparse ball of positive radius on N bits requires b+M≥N for b parameters and M nonlinear gates with free affine operations. |
| [LB020022](LB020022.md) | U3240 | Covering all shared-minterm sparse YES tables by 2^p modes with b seeds and M nonlinear gates each requires V(N,w\*)≤2^p V(b+M,w\*) for binary ball volume V. |
| [LB020023](LB020023.md) | U3241 | The Cartesian path incidence bank has exact multiplicative cost 2r−1, or p+q−1 after coordinate restriction to p,q positive live controls. |
| [LB020024](LB020024.md) | U3247 | Exact fixed-code equality or sparse-ball membership for 0≤t&lt;N on N bits requires ≥N−1 nonlinear gates, and affine adaptive exact source binding needs rank N. |
| [LB020025](LB020025.md) | U3258 | For the coded pair-product bank with an all-ones codeword, multiplicative complexity is r and remains ≥r−t on affine restrictions of codimension t≤r. |
| [LB020026](LB020026.md) | U3265 | An acyclic XOR/AND generator with 2≤b&lt;N seeds and one mode covering the radius-w sparse ball needs b+M≥N+⌊log₂w⌋. |
| [LB020027](LB020027.md) | U3272 | Multiplication over GF(2^r) on a codimension-t affine flat, t&lt;r, needs ≥2r−t−1 ANDs, and the free-coefficient scalar trace needs ≥2r−t on linear flats. |
| [LB020028](LB020028.md) | U3273 | In entropy-efficient two-bank sparse-cover generators at q=N^α with β&lt;α&lt;1, nonlinear gates plus mixed gates total ≥2N−o(N) when mixed gates are counted twice. |
| [LB020029](LB020029.md) | U3280 | A single XOR/AND generator covering the radius-w sparse ball with b&lt;N seeds requires w&lt;min(2^(k+1),3(1+k+binom(k,2))) for k=b+M−N. |
| [LB020030](LB020030.md) | U3287 | Entropy-efficient sparse regeneration at w=Θ(N^β/poly(n)) and balanced Θ(log N) banks with small constant forces Ω(N log N) semantic gate-bank incidences. |
| [LB020031](LB020031.md) | U3289 | A k≥2 dimensional quadratic output space modulo affine with minimum nonzero polar rank ≥2d, d≥3, needs ≥d+k ANDs with free affine operations. |
| [LB020032](LB020032.md) | U3303 | Multiplication in GF(16) on every affine codimension-two flat requires exactly six AND gates with free affine operations. |
| [LB020033](LB020033.md) | U3304 | Single-mode sparse-ball coverage on b&lt;N seeds requires w&lt;(k−t+2)2^t for hidden seed dimension t and k=b+M−N, giving b+M≥N+w−1 for linear fingerprint decoders. |
| [LB020034](LB020034.md) | U3310 | For a single sparse-ball generator, a full selector recovering t hidden seed bits needs m≥max(0,w−k+t−1) ANDs for k=b+M−N. |
| [LB020035](LB020035.md) | U3316 | One shared m-AND list of L sparse-input selectors with an extendible candidate needs w&lt;m+3L V(h,2), or w&lt;m+L(h+2) under affine locality. |
| [LB020036](LB020036.md) | U3319 | GF(16) multiplication on any affine hyperplane requires eight affine-input products without feedback, and mixed codimension-three flats need ≥5 unrestricted ANDs. |
| [LB020037](LB020037.md) | U3322 | Shared partial selectors of m ANDs and H candidates fail on ≥V(N−D,w−D) sparse tables for D=m+H(k−t+2)2^(t−ℓ)≤w in the chronological chart model. |
| [LB020038](LB020038.md) | U3333 | Exact sparse-ball decoding from a full-row-rank b&lt;N binary fingerprint requires b+M≥N+w+2^⌊log₂w⌋−2 for M actual AND gates. |
| [LB020039](LB020039.md) | U3335 | GF(16) multiplication on codimension-three affine flats needs exactly four ANDs if trace normals lie in one field line and five otherwise, even allowing nonlinear feedback. |
| [LB020040](LB020040.md) | U3337 | The joint XOR/AND decoder of a rank-b fingerprint incurs ≥min\_{0≤ρ≤r}2^ρ V(N−b−1,w−ρ−u) errors under the stated dyadic restrictions r+u≤w. |
| [LB020041](LB020041.md) | U3342 | For acceptance cap 2^B and a codimension-ρ core containing a lifted sparse ball, actual nonlinear gates satisfy m≥N−B−1+t₀−ρ+D+&#124;T&#124;−&#124;C&#124;+Σp\_v under the compatible partition. |
| [LB020042](LB020042.md) | U3345 | Exact serial sparse-ball encoding and decoding with e&lt;w encoder ANDs and b+e&lt;N requires b+M−N+2e≥w+P2(w−e)−2. |
| [LB020043](LB020043.md) | U3353 | Exact finite computation excludes 968 of 1120 normalized three-product prefixes for seven-AND GF(16) hyperplane multiplication when the first output-span intersection is at gate three. |
| [LB020044](LB020044.md) | U3355 | Extracting normalized support lists on Ball\_w with arbitrary occupied order and zero unused slots requires 2^m≥binom(⌈kN/w⌉,w−k)/binom(w,k) for eligible k and m ANDs. |
| [LB020045](LB020045.md) | U3360 | On Ball\_w with w≤N/2, normalized sorted support-list encoding and decoding require combined AND count e+M≥N+(w−2)(n+1). |
| [LB020046](LB020046.md) | U3366 | Computer-assisted closure excludes all 1120 normalized tight three-product prefixes for seven-AND GF(16) hyperplane multiplication, forcing first output-span intersection at gate four. |
| [LB020047](LB020047.md) | U3369 | For normalized support selectors correct at zero and singletons, exact coverage at w=N^(β+o(1)) with deviation rank o(w log(N/w)) needs ≥(log₂e−o(1))w mode bits. |
| [LB020048](LB020048.md) | U3375 | Unique-source circuit-code verification covering all genuine YES tables requires m≥N+((1−β)/⌊1/β⌋−o(1))sn nonlinear gates at fixed β. |
| [LB020049](LB020049.md) | U3378 | For acceptance size ≤2^B, a mixed-label suffix-interface fiber in the stated XOR/AND decomposition requires ≥N−B−1 prefix ANDs. |
| [LB020050](LB020050.md) | U3383 | On X containing zero and another word, h≥1 outputs that mark every nonzero point but vanish at zero need exactly max(0,ρ(X)−h) nonlinear gates, with ρ the linear isolation codimension. |
| [LB020051](LB020051.md) | U3384 | Under δ-biased YES inputs with target rank gain d, exact recovery by 2^p fixed sketch decoders of ≤M nonlinear gates requires p+M≥d if 2^p δ&lt;1/2. |
| [LB020052](LB020052.md) | Affine Checkpoints §1–3 | On the full Gap-MCSP promise, a binary separator needs m≥N−B+k−1 nonlinear gates. The branch average improves this when restrictions make extra gates affine. |
| [LB020053](LB020053.md) | Chronological Rank §1, 2, 3 | With free affine gates, a nonzero violation vanishing on all size-s address tables needs ≥D−1 multiplications and has optimum (1+o(1))s log₂ s at s=floor(N^β/(cn)). |
