# Sparse-kernel sketch residual (SKSR-1)
2026-12-12 UTC | A3 residual algebra | scoped unconditional compiler; separation OPEN.

## 1. Intake

Read AGENTS.md, relevant README sections, registry entries/tail through U1681, original [U0465 PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [U0341–42 ABRM](../../closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md), [U1670 TDIR](2026-12-12_061226Z_trace_dual_infeasibility_residual.md), [U1667](../A2_authenticated_history/2026-12-12_060636Z_quadratic_shear_factor_delta_checkpoint.md), [U1681](../A1_canonical_source/2026-12-12_065750Z_ordered_mixed_polarity_admission.md), and pnp [GD11](https://github.com/j15marti/pnp/blob/main/research/hcl201/guarded-dag/2026-11-24_1100_GD11.md). Checked recent commit list; relevant registry entries U0413, U0640, U0949, U1556 concern distinct projection, dual or simultaneous evaluation interfaces. Targeted inspection, not full certification of the 931 kB registry. This iteration directly replaces the U1670 trace-dependent dual selector with a common row-wise sketch, avoiding universal challenge dependence and any need to emit the whole dense matrix. No priority claim for linear duality, rank condensers or polynomial fingerprinting.

## 2. Sparse-kernel inclusion and exact replay residual (unconditional)

Fix d>=3 before N grows. Retain U1670's actual ordinary finite-alphabet multitape native source, H=N^(d-1), full external input, literal initialization, static dual/pullback identities, all-chart legality and genuine trace and endpoint semantics. Keep all other source-bound tests, V_other, separately charged. For checkpoint t let D_t be the dictionary of indexed GF(2) rows of the current chart A_t and the next dual pullback K_t (distinct tagged row IDs, common seed domain R, padding if needed). Use distinct IDs for different row types. These rows are authenticated by U1670's other residuals, not assumed true merely because a certificate supplies them. Let C be an upper bound on dictionary size, J on checkpoints, and m on the number of equations in one locally consistent bad-event trace (including the one possible endpoint equation). All are polynomially bounded at fixed d. R=0 is trivial; m>=1. Write a_{t,i} in GF(2)^R for a row.

The common outer witness now supplies an indexed ordinary accessor for signatures s_{t,i} in GF(2)^k, charged full-vector output/evaluation Q_s. There is no requirement that the verifier recompute a hash of an exponentially or polynomially long dense row. Instead require the exact ONE-SIDED condition for all t and every subset I of at most m distinct dictionary rows:

    XOR_{i in I} s_{t,i}=0  =>  XOR_{i in I} a_{t,i}=0.       (K)

An ordinary existential violation of (K) guesses t, I (sorted distinct valid IDs, size <=m), and one genuine seed-column address c. It checks the entire k-bit signature sum equals zero and the actual column sum equals one. This is an exact Boolean test, not probabilistic PIT.

For any list of <=m row occurrences (including repeats), let M be the original trace matrix and S the corresponding signature matrix. Then (K) implies ker(S^T) subset ker(M^T): any left vector selects a subset of occurrences, repeated IDs cancel mod 2 and the remaining support is <=m. By finite linear duality this is equivalent to im(M) subset im(S). Conversely if this inclusion holds for every such list then (K) holds, using the list I itself. Hence for every RHS h,

    exists z: Mz=h  =>  exists y in GF(2)^k: Sy=h.          (1)

Note direction. For source soundness we need only an overapproximation, not exact hash computation and not equality of images.

Use U1670's locally consistent bad traces with their authentic RHS, including genuine old/write delta and the appended next-dual row when applicable. A second existential violation guesses a locally consistent bad trace and ONE k-bit y and checks all signature equations Sy=h. The same y is used for all its rows, not independent per-row seeds. If actual bad trace exists, U1670 gives Mz=h, and (1) gives a violating y. Therefore UNSAT of both residuals plus all other static, legality and initialization obligations suffices by induction to prove genuine native co-acceptance (no accepting branch). One outer witness binds both residuals and all charts. No accepting or rejecting sampled branch stands for universal safety.

Completeness for a specified already safe legal chart family: if signatures preserve the kernel in both directions on sparse sets, then im(M)=im(S) for every trace, and both new residuals are UNSAT. A supplied one-sided sketch may introduce spurious feasible traces and be rejected; never silently discard them. No trace-conditioned dual strategy P from U1670 is required.

## 3. Small signature width exists, but acquisition is not free

Let A=J*sum_{j=1}^{min(m,C)} binom(C,j) bound the number of nonempty sparse sums over all checkpoints. Choose one binary linear map F: GF(2)^R -> GF(2)^k uniformly at random, and set s_{t,i}=F(a_{t,i}). For any fixed nonzero sum, probability of mapping to zero is 2^-k. With k=ceil(log2(A+1))+1 the union bound is strictly below one. Zero sums always map to zero. Thus one common map simultaneously preserves every sparse kernel, with k=O(m log(C+1)+log(J+1))=soft-O(m) at fixed d. Use identity if R is smaller. This is an existence argument, NOT an efficient dense-map construction or algorithmic error probability.

A seed-efficient alternative: encode each row by polynomial p_{t,i}(X)=sum_{c=0}^{R-1} a_{t,i,c} X^c over GF(2); evaluate at one point in GF(2^k), choosing 2^k>max(1,R)*A. Each nonzero sparse sum polynomial has <=R-1 roots, so there exists a common point avoiding all. Represent the value by k binary coordinates; evaluation is GF(2)-linear, hence both directions of the sparse kernel hold. Width remains O(log(R+1)+m log(C+1)+log(J+1)). This does not license a free evaluation of a dense indexed polynomial. For the submitted accessor, only (K) is checked, so no separate irreducibility or claimed polynomial-evaluation certificate is required for soundness. For existence of the example accessor below, take a genuine irreducible field modulus and point as explicitly charged witness data.

Dense structured example: dictionary rows a_j=(1,...,1,0,...,0), with j leading ones for 1<=j<=R. Full row rank is R, with large dense rows. The row polynomial is sum_{c<j} X^c. Compute simultaneously X^j and this sum by doubling (P_{2j}=P_j^2, S_{2j}=S_j+P_j S_j; append one term for odd indices). A fixed routine computes a whole signature in poly(k,log R) bit time (schoolbook field arithmetic suffices), with only modulus and point of O(k) bits plus row address. For m=O(1) and R polynomial in N this is polylogarithmic; no dense row or trace-dependent selector is emitted. This illustrates actual compact signatures for one high-rank dictionary, not a proof of safe charts for arbitrary native code. Original row entries are computed by a comparison. Arbitrary succinct indexed rows may not have this evaluation algorithm.

Near-optimal width limitation for the arbitrary dictionary interface: take C identity rows, m>=2. All subset sums of <=floor(m/2) signatures must be distinct under (K), since their equality would give a nonempty zero sum of <=m signatures with nonzero original sum. Therefore k>=log2(sum_{j=0}^{floor(m/2)} binom(C,j)). For m=2 this is log2(C+1); a fixed one-bit signature does not suffice. This is a restricted sketch width bound, not a computational lower bound for SAT.

## 4. Charged residual length and moment

Keep U1670's exact trace checker with max length L, actual full physical source/metadata X and outer witness length B including all accessors and caps, and max complete indexed original coefficient/offset/native operation cost Q>=1. Count Q_s as full signature output, including k bits and all evaluation costs, on all clocked calls. Use the ABRM U0341 sorted transcript method for immutable source and witness reads and for native trace latest-write validation. Guessed indexed replies are authenticated before accepting a violation. Repeated trace row IDs are legal. Malformed required outputs or timed-out accessors count as violations; malformed challenge IDs do not. For zero seed domain (K) is vacuous but a valid signature with zero width suffices. Fixed caps and explicit unary clocks included.

The kernel violation machine costs soft-O(1+N+B+X+m(Q+Q_s+k+1)); the replay violation machine costs soft-O(1+N+B+X+(L+1)Q+m(Q_s+k+1)). Inner products cost O(k) per row; sequential tape scanning/reset of the common y is charged. On the fixed tape model, exact explicit SAT residuals of these same quasilinear lengths and deterministic build times follow by the tight NQL SAT reduction (Schnorr 1978; Williams author manuscript Theorem 2.1); physical source/certificate hardwiring and clock scale are paid. If the reduction uses CNF, convert it to ordinary bounded-fan-in Boolean circuit in quasilinear encoded length. B and X are charged afresh in each residual unless a separately proved authenticated sharing compiler applies. No hidden arbitrary oracle gate. The new bounds trade U1670's Q_P+(L+r+1)Q for a row-wise signature accessor and m*k cost, so not a universal numerical improvement; it eliminates the synthesis of a trace-dependent dual map. Can choose between sound modes under a fixed portfolio clock.

For a group g, write Z_g for the sum of its two charged lengths plus all separate static checks and extraction; count any repeated source scans explicitly. If both individual residuals have length <=Z_g, their gamma moment is <=2 Z_g^gamma (or use exact lengths; separate static residuals additional). Let P0 include witness, source scan, preprocessor, all extraction, emitted lengths, routing, sorting, verification setup and failed work. The ABRM sum and maximum budget is unchanged: if sum_i V_i<=P0<=N^(alpha+o(1)), max_i V_i<=N^(lambda+o(1)), then sum_i V_i^gamma<=N^(alpha+(gamma-1)lambda+o(1)). Merely shortening the seed does not make these estimates true; in particular H/L groups with full N-bit scans already cost H*N/L. Avoid double counting by only using an actual authenticated grouping implementation, not declaring source input free.

MARKED CONTRADICTION: Assume NP=coNP. Fix actual ordinary explicit Circuit-UNSAT NTM exponent gamma before choosing d. If fixed-d sound certificates with this full moment profile cover all but vanishing distinct accepted external inputs on a common infinite length sequence, and max(alpha,alpha+(gamma-1)lambda)<d-1, U0341–42 produce one subcritical ordinary nondeterministic admission. Fix rational slack u strictly between the budget and d-1 and use one hard clock on all branches, including failed guesses. Same branch T=O(N^u), S_work=O(N^u), CM_work=O(N^(2u)), or input-inclusive CM=O(T(T+N)), fixed-cut bit traffic O(T). U0465 forces the missed fixed eventual positive-density self-prefix, contradiction. END MARKED CONTRADICTION. This is not a deterministic Williams transfer. U1666 disjunctive or U1681 mixed-polarity selector routes require their own exact semantics; the present singleton co-source result does not certify right-branch transport.

## 5. Falsifiers and executed exact audit

- Zero sketch on a single nonzero row: violates (K). Conversely taking M=0 and a nonzero S satisfies (K) but may introduce feasible h=1; sound but incomplete. Reversing the inclusion is unsafe: M=[1], S=[0], h=1 hides a real bad trace.
- Per-row seeds fail even for identical nonzero rows with inconsistent RHS (0,1). Repeated row occurrences must cancel in the kernel challenge; independently chosen per-trace signatures not authenticated by the same shared dictionary are not allowed.
- A rank bound of m on each local matrix does not by itself give one global width m sketch: identity rows with m=2 and C>=4 need >=3 bits. The union-bound overhead is paid.
- No ability to decide PIT or find a short evaluation routine for general coefficient circuits is inferred from the existence of a good point. IPS/AXIOM-style hashes cannot substitute for (K).
- Exact Python audit: all 512 binary 3x3 dictionaries and 64 binary 3x2 sketches, 32,768 pairs; checked equivalence of (K) and image inclusion for every singleton and pair, 5,545 satisfying pairs, zero discrepancies. Also for each of 512 dictionaries enumerated all 64 binary maps 3->2, found at least one preserving all sparse sums in every dictionary. Small dimensions happen to permit width 2; no asymptotic inference.

Reproducible code:
```python
from itertools import product, combinations
def xorrows(rows,idx):
    s=0
    for i in idx:s^=rows[i]
    return s
def images(rows,width,idx):
    s={0}
    for j in range(width):
        c=sum(((rows[i]>>j)&1)<<l for l,i in enumerate(idx))
        s |= {x^c for x in s}
    return s
idxs=[i for k in (1,2) for i in combinations(range(3),k)]
checks=good=found=0
for M in product(range(8),repeat=3):
    im=[images(M,3,i) for i in idxs]
    for S in product(range(4),repeat=3):
        cond=all(xorrows(S,i)!=0 or xorrows(M,i)==0 for i in idxs)
        assert cond==all(a<=images(S,2,i) for a,i in zip(im,idxs))
        checks+=1;good+=cond
    ok=False
    for P in product(range(4),repeat=3):
        S=[xorrows(P,[j for j in range(3) if row>>j&1]) for row in M]
        ok |= all((xorrows(S,i)==0)==(xorrows(M,i)==0) for i in idxs)
    found+=ok
assert (checks,good,found)==(32768,5545,512)
```

## 6. Literature, barrier audit and next edge

Forbes and Guruswami, [Dimension Expanders via Rank Condensers](https://www.ias.edu/sites/default/files/math/csdm/14-15/ForbesGur.pdf), Definition 2.4 visually verified, provides general seeded rank-condenser context, not an indexed compact-evaluation theorem; our finite-family elementary union bound is proved above. Schnorr, [Satisfiability is Quasilinear Complete in NQL](https://www.khoury.northeastern.edu/home/viola/classes/papers/Schnorr-SatNQL.pdf), abstract and introduction retrieved (full PDF open failed); Williams, [Automated Proofs of Time Lower Bounds](https://www.cs.cmu.edu/~ryanw/automated-lbs-full.pdf), Theorem 2.1 visually verified for multitape tight reduction. The linear duality and finite-family root argument themselves can relativize. Ordinary source semantics are still necessary and no bypass of relativization, natural proofs or algebrization has been established. No ETH/SETH or cryptographic hardness.

Next smallest target: on genuine canonical PACD charts, construct one indexed compact row-signature accessor for actual initial-read and endpoint rows, and prove a group cover with total physical authentication and extraction below alpha=(1-delta)d and maximum residual length exponent lambda=o(d), including all chart acquisition. Even though the sparse-kernel width always exists for any supplied affine chart, neither succinct row evaluation nor safe charts nor the native self-prefix coverage follows. Investigate geometric-series/block-polynomial evaluation on actual signed-DAG derived rows and U1667 shears only with explicit source equivalence; nonlinear seed feasibility is not linear and this compiler does not directly transfer. P versus NP remains open.
