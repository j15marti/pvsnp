# Parity checkpoint extension frontier (PCEF-1)
2026-12-12 10:11:27 UTC | A2 authenticated history | scoped unconditional representation lower bound and paid extension repair. P versus NP remains open.

## 1. Intake and purpose
Read AGENTS.md (256265fc), targeted README (6a91afb4), registry through U1727 (7ab7088c, relevant entries and tail), original [U0465 PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [U0341–42 ABRM](../../closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md), [IHD/IDC](../../../latex/indexed_history_diagonalization_2026-12-10.tex), [U0593 AXIOM-LOCAL](../../indexed_history_agents/09_dependency_fast_forward/2026-12-11_0258Z_AXIOM_LOCAL_WEIGHTED_HISTORY_ADMISSION.md), [U1471–72 cold ledger](../../closure_expansion/12_source_coverage/2026-12-11_1933Z_cold_ledger_cone_coverage.md), [U1713 SGSR](2026-12-12_090349Z_symbolic_guard_separator_receipts.md), [U1582 SSUP](../A1_canonical_source/2026-12-12_015705Z_suffix_selected_universal_promise.md), latest registry entries U1725–27 and actual [U1727 gap-bitmap](../A1_canonical_source/2026-12-12_100057Z_gap_bitmap_self_selector.md), and [pnp DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md). Targeted reading, not exhaustive revalidation of the registry or native interpreter. U1439 already gives a different real-degree limitation on a parity checkpoint; U1713 separates disjoint blocks from overlaps; U1577 warns that proof validity does not force bit recovery. Here arbitrary *overlap* of bounded scopes is allowed, and a two-sided checkpoint bitmap error can be quantified. The positive repair uses paid extension bits and an exact native transition lift, not a changed source. No priority claim for PPZ, Tseitin extensions, or auxiliary-variable induction.

## 2. Robust parity checkpoint fiber theorem (unconditional)
Let n>=1, 1<=k<=n, and E and O be the even and odd parity halves of the n-dimensional Boolean cube. Consider a finite family of R row relations F_i(v,z_i), v in {0,1}^n and h_i auxiliary Boolean bits z_i. Each row is a conjunction of arbitrary Boolean factors involving at most k coordinates in total (it suffices that after fixing z_i each factor mentions at most k original coordinates). No acyclicity, disjointness, or common partition needed. The accepted projected set A is the union over i of the existential projections of F_i. All restrictions on eligible auxiliary assignments must be encoded in the factors or be included as fixed assignments; no independent uncharged global predicate on v,z_i. Define L=sum_i 2^h_i, C=|A intersect E|>0, e=|A intersect O|. Then
    log2 L >= log2 C - n + (n/k)(1-e/C).                     (1)
In particular for exact parity coverage C=2^(n-1), e=0:
    sum_i 2^h_i >= 2^(n/k-1).
If h_i<=h, log2 R+h >= n/k-1. More generally if C >= (1-eps_plus)2^(n-1), e<=eps_minus 2^(n-1), eps_plus<1, then
    log2 R+h >= (n/k)(1-eps_minus/(1-eps_plus)) -1+log2(1-eps_plus).
For eps_plus=eps_minus=eps<1/2, a strictly positive linear-in-n exponent survives fixed k. These are checkpoint representation error bounds, not probabilities of correctness of an unrestricted SAT solver.

Proof: freeze a row and auxiliary assignment. Each factor is equivalent to a conjunction of clauses of width <=k (one forbidding clause for each false local assignment); this expansion is only for the mathematical lower bound, not free work by an algorithm. The L possible frozen rows are k-CNFs. Assign each covered even v to one frozen row containing it (fixed arbitrary tie rule). Let j(v) be the number of its Hamming-distance-one neighbors not in A. Every such neighbor fails the chosen frozen row. In particular a critical clause for the flipped variable exists. Summing over covered even v, at most n e neighbor incidences can point to covered odd vertices, since each odd vertex has n even neighbors. Thus sum j(v)>=n(C-e). Use Paturi–Pudlak–Zane's satisfiability coding lemma: for a common uniformly random variable permutation pi, encode v in its assigned formula by writing only the bits not forced by a unit clause at their position. Each critical variable is forced with probability at least 1/k, so expected code length <=n-j(v)/k. For fixed pi each frozen formula's code is prefix-free on its satisfying assignments: sequential decoding reconstructs the assignment and stops only once all n variables are determined. Summing Kraft inequalities across labels gives sum_v 2^(-ell_pi(v))<=L. Some pi has average length <=n-(n/k)(1-e/C), by averaging. Jensen gives C*2^(-average length)<=L, proving (1). The error-bound corollary follows by the monotonicity in C and e of the right side (C>0); use L<=R*2^h. For n divisible by k and h=0 exact sharpness: partition into n/k blocks, one row per even parity pattern of block parities; each row enforces its pattern by k-local parity factors. There are 2^(n/k-1) rows, exactly the bound. The original PPZ lemma already supplies the exact auxiliary-free combinatorial bound; the robust fiber union and its authenticated native application are the present scope.

An explicit row bank with at least one bit per row therefore has exponential physical length for fixed k, h=o(n), even when overlapping and even with a fixed symmetric representation error eps<1/2. A succinct indexed row generator need not physically list its rows: in that case the result bounds its index bits plus auxiliary width, NOT the generator circuit size or verification time. A global affine parity factor of scope n escapes the fixed k hypothesis; so does a circuit with appropriately many paid extension bits.

## 3. Native PACD parity checkpoint and exact lift (unconditional)
Use the exact U0465 common fixed-tape finite-alphabet NTM model; x is the complete N-bit input with an eligible fixed code prefix. Let n=N, d>=4 fixed, H=N^(d-1). Construct one fixed ordinary program which uses the input tape only as a length counter: for the first n-1 positions choose independent nondeterministic bits, write them successively, and track their XOR in finite control. At the last position write that XOR. A lookahead at the input endmarker distinguishes the last position, using a constant number of moves per bit (or two scans). Reset heads, erase the accumulated parity from control and enter a fixed checkpoint header with identical other work cells on every path. On the subsequent deterministic scan, compute parity from scratch, accept iff it is odd, otherwise reject. A nonbinary symbol may also be rejected or accepted; only the binary subcube is used. Choose fixed-length transition sequences per input symbol and fixed reset phases so the checkpoint has time j=O(N) independent of all choices. The whole program runs O(N) before the native clock for sufficiently large N. Every actual path has even parity and rejects; every odd binary counterfactual checkpoint with the same header, other work cells and heads accepts within the remaining clock. Exactly 2^(n-1) distinct even checkpoint values are reachable for EACH external x on this fixed prefix. This is a simple easy rejecting cylinder, not the admission's own selector.

For an inductive row cover as in U1713, every actual checkpoint appears in some row with the literal header and label <=j. For any projected odd checkpoint in such a row, following the actual accepting continuation would contradict verified closure and acceptance exclusion. This argument also holds for lifted rows whose edges have an authenticated extension update for EVERY represented lifted configuration and every actual action. Fix all other native cells at their checkpoint values. Therefore A=E for the union of eligible rows restricted to the binary checkpoint subcube; Section 2 gives the bound on explicit bounded-scope rows and auxiliary width. Unlike U1713's disjoint-block example, arbitrary overlapping native scopes of fixed k still require exponentially many explicit rows when h=o(n). This is not an unrestricted history or circuit lower bound.

Paid extension rule: for a row predicate J(c,z), include one shared explicit initial extension z0 and for every native guarded action from that row a deterministic total Boolean update G(c,z) (which may depend on the literal action). Verify the pulled-back target-row predicate J'(c',G(c,z)) on every lifted source satisfying J and the actual action guard. Verify exact literal native headers and updates, correct labels <=t+1, no reachable accepting row, and all actual actions enumerated. Use exact local implication receipts only when their antecedent factors occur in the genuine row. Initialization and induction imply that every native path has a represented extension; no new native machine steps, no existential ghost choice per challenge, no additional universal-existential layer. A ghost map is a verifier object, not a source action. Requiring a global arbitrary existential lift at every edge instead of an explicit update would need a separate quantifier and cost analysis. It is insufficient to check only that some extension of some successor is safe.

For this parity program there is an explicit lift with n+1 bits g_0,...,g_n. Map blank to 0, and at every stage enforce g_0=0 and g_j=g_(j-1) XOR v_j, using ternary relations on binary cells and the corresponding fixed blank semantics on unwritten cells. During generation keep the already written cells binary, remaining cells blank, and pin g_j=p for all j>=i, where i is the count written and p is the actual finite-control running parity. When writing bit b at i+1, use g'_j=g_j XOR b for j>=i+1, otherwise g'_j=g_j. All individual updated factors follow from a constant number of old factors plus actual action pins; the newly written factor follows from the old blank relation and the new bit. Last write b=p makes g'_n=0. For reset, all ghosts are unchanged. In checking phase keep g_n=0 and pin the running parity control to g_l after l checked cells; updating the control to its XOR with the next bit follows from the next ternary relation. At the final scan the control must be zero by g_n=0, so any accepting edge has an inconsistent guard. Include rows for literal head positions, all constant-size control subphases and the actual initialization. The only transition modifying a work bit is a specified generation write. All additional head moves, input-length lookahead, resets and final halt have explicit unchanged-ghost checks. This is a construction for the stated program, not a generic compact lift acquisition algorithm.

There are O(N) stages and O(1) possible headers per stage, O(N) factors, ghost update records and local receipts per row. Every local check contains O(1) symbols/bits plus O(log N) identifier/routing costs, provided actual source guard and transition are extracted with charged indexed reads. All row constraints and local implications have constant free arity. No need to copy the whole update circuit into each residual: the specified coordinate-wise update is substituted only on the target scope, and its actual record is authenticated; all its coordinates are emitted once per edge. Therefore Q+sum L_v=soft-O(N^2), max L_v=polylog N, and unconditional ABRM exhaustive local checks give one ordinary sound NTM time soft-O(N^2) for this particular native cylinder. Use an ordinary hard cap with strict slack; normalize to common tapes. The all-branch cap, setup and full x scan are paid. Conservative simultaneous S=soft-O(N^2), working CM=soft-O(N^4), input-inclusive CM no larger in exponent, fixed-cut bit traffic O(T). No deterministic RAM SAT or Williams exclusion claim. The physical extension bank is charged, not a random seed supplying free parity responses. Cold ledger U1471–72 may reuse exact typed local checks only with authentic source, row, action, coordinate and parent data; no digest identity assumption.

Generic repair limit: for any ordinary row circuit I(c), gate-value extension bits can encode its membership as width-three factors and an output pin, using a unique satisfying extension for every accepted c. A source-authenticated explicit gate evaluation update on c' makes this a valid induction interface if the original transition implication holds. But proving that implication may require the entire gate circuit, and constructing/checking its update may dominate Q or max residual length. Tseitin width alone does not bound either ABRM moment. Arbitrary local constraints with omitted ghost updates can admit invalid source claims; e.g. an odd checkpoint cannot be made even by assigning an unverified parity summary bit zero. Random sampling cannot authenticate the semantics of that bit. This is why the exact lift, not merely the existence of short local clauses, is needed.

## 4. Closure and one-slowdown accounting
The restricted parity example yields alpha=2, lambda=0, so the local moment remains soft-O(N^2) for any fixed gamma. Its admission can soundly reject only on the given recognized native code (and any other independently verified cases); it does not cover the eventual self-prefix. Unconditionally PACD forbids any globally sound subcritical ordinary NTM with near-complete distinct-input coverage. In particular a general extension compiler that made every residual a constant-arity directly enumerable test and total work subcritical could not have the required coverage, regardless of collapse.

MARKED CONTRADICTION ONLY: assume NP=coNP. Fix the actual ordinary explicit Circuit-UNSAT verifier exponent gamma, independent of d, then choose a fixed d and scheme. U0341–42 yield the common witness budget max(alpha,beta_gamma)<d-1, or sufficient alpha+(gamma-1)lambda<d-1 where Q+sum L_v<=N^(alpha+o(1)), max L_v<=N^(lambda+o(1)). Uniformity, common witness and physical clocks must be in place before selecting the admission's actual native self-prefix. If near-complete distinct external co-positive coverage along infinitely many lengths (or U1582's exact promise variant) followed, U0465/U1582 contradict it on that prefix/selector. END CONTRADICTION. The needed existence is not proved here. IHD's deterministic accepting-history two-block compiler costs c^2 a in its stated model; ca is available only after a sound ordinary existential verifier already exists (or the relevant one-block construction). ABRM retains the outer guess nondeterministically and charges one gamma slowdown per local residual. Do not convert the restricted NTM time to a deterministic SAT time-space claim. For the U1727 two-sided gap target, the robust inequality (1) only quantifies a CHECKPOINT representation error on uniformly distributed parity bits; it is not an error bound on q(x) over external x, much less on the actual self-selector. No probability-to-complexity transfer is asserted.

## 5. Exact tests and counterexamples
Executed independent Python audit: 113,414 single-fiber k-local-definable sets on n<=4 (all subsets inspected via the intersection of allowed local projections), 20,000 random unions of 1..8 such sets, and 12,266 exhaustive parity prefix-lift generation and checking transitions through n=10. Zero discrepancies. For a single fiber or union with C>0 tested log2(number of fibers)>=log2 C-n+n/k*(1-e/C); for zero odd contamination also tested the PPZ bound; for generation checked exact ghost vector against independently recomputed prefix parities after every possible write, including forced last parity bit. These verify finite combinatorial relations, not uniform native interpreter implementation or asymptotic self-prefix coverage. Reproduction follows.
```python
from itertools import combinations
from math import log2
import random
rng=random.Random(1728)
checks=0; definable={}
for n in range(1,5):
    U=1<<n; even=sum(1<<v for v in range(U) if v.bit_count()%2==0); odd=((1<<U)-1)^even
    for k in range(1,n+1):
        patterns=[]
        for scope in combinations(range(n),k):
            ms=[0]*(1<<k)
            for x in range(U):
                ms[sum(((x>>j)&1)<<i for i,j in enumerate(scope))]|=1<<x
            patterns+=ms
        ds=[]
        for S in range(1<<U):
            cl=(1<<U)-1
            for m in patterns:
                if not S&m:cl&=~m
            if cl!=S:continue
            ds.append(S); C=(S&even).bit_count();e=(S&odd).bit_count()
            if C:
                assert log2(C)-n+n/k*(1-e/C)<=1e-10
                if e==0:assert C<=2**(n-n/k)+1e-10
            checks+=1
        definable[n,k]=ds
assert checks==113414
pair=0
for (n,k),ds in definable.items():
    U=1<<n;even=sum(1<<v for v in range(U) if v.bit_count()%2==0);odd=((1<<U)-1)^even
    for _ in range(2000):
        l=rng.randrange(1,9);S=0
        for j in range(l):S|=rng.choice(ds)
        C=(S&even).bit_count();e=(S&odd).bit_count()
        if C:assert log2(l)+1e-10>=log2(C)-n+n/k*(1-e/C)
        pair+=1
assert pair==20000
checks=0
for n in range(1,11):
    for i in range(n):
        for v in range(1<<i):
            p=v.bit_count()%2;g=[(v&((1<<j)-1)).bit_count()%2 for j in range(n+1)]
            for b in ([0,1] if i<n-1 else [p]):
                w=v|(b<<i);gp=[a^(b if j>=i+1 else 0) for j,a in enumerate(g)]
                assert gp==[(w&((1<<j)-1)).bit_count()%2 for j in range(n+1)]
                assert gp[-1]==(p^b)
                if i==n-1:assert gp[-1]==0
                checks+=1
    for v in range(1<<n):
        if v.bit_count()%2:continue
        g=[(v&((1<<j)-1)).bit_count()%2 for j in range(n+1)]
        for j in range(n):
            assert g[j]^((v>>j)&1)==g[j+1];checks+=1
        assert g[-1]==0
assert checks==12266
```
Finite tests use exact truth sets and parity arithmetic; floating log comparisons only for numerical inequality checks. They are not exact rational proofs of the logarithmic inequality; the proof is Section 2.

### Integer-only rerun
Replaced each logarithmic comparison in the single-fiber and union controls with an equivalent integer inequality. For C>0 multiply (1) by k*C and exponentiate:
    (L*2^n)^(k*C) >= C^(k*C)*2^(n*(C-e)).
Move the power of two to the left when C-e<0. Python arbitrary-precision integers eliminate all rounding tolerances:
```python
def bound(n,k,C,e,L):
    if C==0:return True
    t=k*C; d=n*(C-e)
    lhs=(L<<n)**t; rhs=C**t
    if d>=0:rhs <<= d
    else:lhs <<= -d
    return lhs>=rhs
```
Repeat the single-fiber and union loops with this function (L=1 or the number of selected fibers). Executed: all 113,414 single-fiber cases and 20,000 union cases passed again, using a fresh same-seed stream interleaved by (n,k). The 12,266 parity-transition comparisons were already integer-exact. No additional asymptotic inference.

## 6. Literature, barriers, next target
Paturi, Pudlak, Zane, [Satisfiability Coding Lemma](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/PaturiPudlakZane_1997_focs.pdf), FOCS 1997, printed pp. 567–569, Section 2, Lemma 2, visually checked p.569; published [CJTCS 1999 version](https://cjtcs.cs.uchicago.edu/articles/1999/11/contents.html). The frozen-fiber proof is an application and extension of their prefix-code argument, not a new PPZ theorem. Abadi and Lamport, [The Existence of Refinement Mappings](https://www.microsoft.com/en-us/research/publication/the-existence-of-refinement-mappings/), LICS 1988, and Lamport/Merz [Auxiliary Variables in TLA+](https://arxiv.org/abs/1703.05121), give the established refinement/auxiliary-state context; retrieved author publication and abstract, not a full verification of their completeness theorem. Here the lift is explicit and its soundness is elementary induction.

The combinatorial theorem relativizes as a statement about fixed local Boolean factors, even with arbitrary factor truth tables. General oracle transition calls are not guaranteed to have small ordinary bounded-scope circuits or paid extension updates. No demonstrated bypass of relativization, natural proofs or algebrization; no constructive large useful property of general truth tables supplied; no free algebraic oracle simulation. No cryptographic assumption, ETH/SETH, or unrestricted lower bound.

Next smallest target: source-specific *transition-coherent extension acquisition* for the actual native self-prefix, with a common witness, Q+sum L_v<=N^((1-delta)d+o(1)), max L_v<=N^(o(d)+o_N(1)). Identify a collapse-sensitive residual not reducible to cheap local gate checks by fiat. Width-three definitional lifts only help if actual edge verification can be divided into source-bound, charged low-moment receipts. The PPZ bound explicitly rules out curing all bounded-scope checkpoint models merely by adding overlapping factors or a small number of summary bits; exact parity extensions exhibit a concrete escape and its cost. The proposed general compact acquisition remains unproved. P versus NP open.
