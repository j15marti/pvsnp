# B5: Depth-robust cone-coverage audit for literal PCP acquisition
UTC run identifier 2026-12-14 14:40:44. P versus NP OPEN. New scoped finite cone-coverage theorem and source-preserving countertest; not an unrestricted circuit lower bound.

## 1. Intake
Read current AGENTS.md, unified coordination directive, selected unconditional.txt entries/corrections through U2540, original U2184/U2260/U2268/U2271/U2275/U2276, literal U2412 matrix and U2525, recent peer U2532/U2540 and earlier hard-PCPP guard report, historical pnp U1063 charged-channel text, and the complete shared PIAC note (467 lines, libfile_f2dc972e8d588191b8bdcb1d757ba404). Targeted review, not archive-wide recertification. U2531's correction concerns the separate GOS route; no use of that literal sumcheck here. The earlier hard-PCPP guard already excludes generic static proof acquisition on a modified verifier under a FAR-decider premise; do not register that result again. Here the guard is trivially satisfiable by a constant circuit and the new quantitative failure concerns *arbitrary common deletion sets*, not just periodic deletion or cryptographic hardness. U2532's arbitrary free-boundary retraction is not refuted as a semantic method.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2525 https://github.com/j15marti/pvsnp/blob/5b318624d048fdd4dccd63c409821f42882188b5/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_133417Z_periodic_pivot_contractive_jump_cones.md
- U2532 https://github.com/j15marti/pvsnp/blob/2aef380e8cf3edc72a7a3ffe5acfa4a0f7e1da3a/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_135718Z_periodic_free_boundary_semantic_charts.md
- U2540 https://github.com/j15marti/pvsnp/blob/1c39b47df9f8289ad121f5ab975daaa274366d05/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-14_143410Z_projected_guard_path_synthesis.md
- Earlier robust hard-PCPP guard https://github.com/j15marti/pvsnp/blob/bd6480654588b86181283b974f2fe3b018bc035f/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_064745Z_pcpp_robust_hard_static_proof_countertest.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (no recursive SAT return construction inferred).

Primary literature: Blocki, Cinkoske, Lee, Son, On Explicit Constructions of Extremely Depth Robust Graphs, STACS 2022, DOI 10.4230/LIPIcs.STACS.2022.14, https://drops.dagstuhl.de/storage/00lipics/lipics-vol219-stacs2022/LIPIcs.STACS.2022.14/LIPIcs.STACS.2022.14.pdf ; pp14:8–9 screenshots inspected, Section 4 and Corollary 15. Use the stated locally navigable epsilon-extreme graph family (not any hardness assumption). Ben-Sasson et al., Short PCPs Verifiable in Polylogarithmic Time, https://people.seas.harvard.edu/~salil/research/polylogPCP.pdf , Theorem 2.5 and Definition 2.2, pp4–5 screenshots inspected, supplies the base U2412 PCP under its already stated source-runtime premise. The cone-count proof below is elementary; no literature-priority claim.

## 2. Cone coverage versus depth reduction (unconditional finite theorem)
Let G be an N-vertex DAG, with edges parent->child, all vertices numbered topologically. A common reset set S deletes the defining rows at S, treating their bits as terminals. For a vertex i outside S its *full syntactic cone* C_S(i) is the set of distinct vertices encountered by recursively following EVERY parent of each active encountered vertex until S or parentless vertices, including i and reset terminals. Define G_C(S)={i outside S : |C_S(i)|<=C}, for integer C>=1. This is a property of the fixed presentation, not of the minimum circuit computing its bit.

Define D_C(G) as the minimum number of vertices deleted to make the induced remaining graph contain no path of C edges (equivalently every path has at most C vertices).

THEOREM. For every S,
  |G_C(S)| <= N-D_C(G).
Proof: G[G_C(S)] has no path of C edges, because its last vertex would have at least C+1 distinct ancestors along that active path, all included in its full cone. Thus deleting the complement of G_C(S) witnesses the defining minimum. No particular reset grammar, bound on size of S, independence, or efficient acquisition of S is required.

If G is epsilon-extreme depth robust, for every integer e,d with e+d <= (1-epsilon)N, deleting at most e vertices leaves a path of d edges (rounding by one harmless). Consequently
  |G_C(S)| <= min(N,epsilon N+C+1)
for ALL common S. Indeed take e=N-|G_C(S)| and d=C; if e+C fits the robustness inequality a contradiction follows. This bound uses paths only as a lower bound on distinct cones, never path count. In particular global cap C=o(N) can cover at most epsilon+o(1) of vertices as active cone-certified bits. If every nonreset cone is at most C then |S| >= (1-epsilon)N-C-1. The latter statement also holds with arbitrary nonzero free-boundary values; it is a count of discarded defining rows, NOT a storage lower bound for the free assignment.

Stronger tail statement: if A0 is a subset of at least aN nonreset addresses for any common S, then at least max(0,(a-epsilon)N-C-1) of A0 have cones >C. Summing over integer C gives sum_{i in A0}|C_S(i)| >= ((a-epsilon)_+)^2 N^2/2-O(N). This is a lower bound on the aggregate number of explicit cone records if each requested full list is materialized independently, not on any symbolic representation, retained state, or actual unrestricted solver. In particular a positive mass a>epsilon needs linear worst-case cone size.

## 3. Source-preserving guarded affine example (unconditional implication)
Fix any constant epsilon in (0,1/3), and use the cited locally navigable epsilon-extreme depth-robust graph G_N for N=2^b (indegree O(log N); GetParents on complete binary N,i runs polylog N). At each i define the exact signed affine row
  x_i XOR XOR_{j in parents(i)} x_j = 1 XOR (|parents(i)| mod 2).
All-ones is a perfect solution. Define a verifier U_N selecting a uniformly random i and requiring BOTH this actual row and x_i=1. It uses only O(log N) oracle queries and polylog N actual work including parent generation, deduplication, tags, counters and parity. There is no hard table to compute. For a common S, the zero-reset cone decoder outputs zero on S and whenever the full cone exceeds C. On other addresses it can evaluate the exact recurrence; even arbitrary values on G_C(S) cannot increase the following upper bound:
  Pr[U_N accepts] <= |G_C(S)|/N <= epsilon+(C+1)/N.
The unary guard prevents accidental acceptance by discarded/default-zero bits. This scope is essential: without the guard, equations at discarded pivots can hold accidentally; arbitrary free-boundary bits can also defeat the score bound. Merely changing their signs does not justify a stronger theorem.

For a fixed integer t, consider ANY t common reset sets, any caps at most C, and any zero-preserving pointwise combination F of their decoded bits (F(0,...,0)=0; F may depend on address). Its positive support lies in the union of their G_C sets, giving
  Pr[U_N accepts] <= min(1,t*(epsilon+(C+1)/N)).
Select epsilon=1/(8t) before fixing the graph and verifier. For C=o(N), the score is <=1/8+o(1)<1/3. This excludes every such fixed-t bank on that fixed graph, including arbitrary reset sets with no charge bound; it does not exclude a bank count growing with N or a non-zero-preserving aggregator. A per-address independently chosen reset set can leave only the requested pivot active, with its parents terminal and a polylog cone; this does not give a single common reset set covering those addresses. No claim that independent reset choices cannot be combined by some other static circuit.

Retain the exact U2184 Q1(m), physical M=m^(A+o(1)), b=ceil(A*bitlength(m)), N=2^b=M^(1+o(1)). For any actual source-correct base V of U2412, with perfect completeness and soundness <=1/3, form one new fixed verifier V*:
  independently sample genuine V seed and uniform b-bit index i;
  replay V on its own tagged static-proof region;
  run U_N on a disjoint tagged N-bit auxiliary region;
  ACCEPT iff both tests accept.
This is on the UNCHANGED source, with microscopic local work, seed and address widths and query counts. Perfect completeness on every genuine FALSE is preserved using the base perfect proof and the all-one auxiliary region. TRUE soundness is preserved by conjunction. If the guard region comes from any zero-preserving t-bank above with C=M^(c+o(1)), c<1, even perfect base behavior cannot raise V* acceptance to 1/3 eventually.

This is NOT a compact proof-circuit lower bound: a constant-one guard circuit suffices. Indeed any base proof recognizer (deterministic or one-sign) extends to V* by a tagged constant-one guard with near-linear physical encoding overhead (padding and tag wiring charged). Conversely restriction of a compact V* proof to its base region has acceptance at least that of V* and comparable encoded size. Thus existence of a score-good unrestricted compact proof is equivalent up to polylog overhead. This deliberately isolates the weakness of full-cone zero-reset acquisition and improves the residue-specific U2525 countertest to *all* common deletion sets. It does not attack the literal original V, any favorable coordinate representation, alternative rows (the guard admits unary rows), or semantic substitution. A graph representation may be extremely deep while its satisfying bit function is trivial.

## 4. Exact high/low and collapse audit
MARKED CONTRADICTION ATTEMPT: Assume P=NP. First fix actual ordinary polynomial QBF2 and Circuit-SAT algorithms on complete explicit inputs with their finite exponents p>=1 (and encoded circuitization costs). U2412's explicit-source decision on binary m then has 2^O(bitlength(m)) runtime; BGH+ Theorem 2.5 supplies one fixed source-correct V. No PH membership on the short descriptor is assumed. Fix the actual V*, with fixed t and epsilon as above. Only then select any additional fractional root and cone caps relative to the already fixed U2184 parameters.

Use U2412's original construction on V* (a NEW H*, not a change to literal H or a claim about its old progression). For root v=(B,g_1,...,g_d) B is a physical circuit representing P_B(j)=exists w B(j,w)=1, with complete encoded cap M^(rho+o(1)). Amplify V* with O(log M) repetitions sharing P_B; choose generators of affine shift cover of the amplified seed space. Actual deterministic matrix:
  validate all mandatory widths/clocks/encoding;
  universal u supplies y and for every shifted seed a complete hypothetical adaptive transcript and witnesses for claimed ones;
  replay actual shifted verifier computations using supplied bits;
  accept immediately for an accepting replay or a failed claimed-one receipt (after mandatory validation);
  otherwise z selects an actual reached claimed-zero occurrence and supplies a legal B witness;
  accept iff that actual B evaluation is 1.
By the first-disagreement argument in original U2412 this is exactly the shifted-seed OR condition for each y, even for malicious B. Its exact same-H* low replays the identical checks and deterministically ORs actual explicit SAT evaluations B(j,w) with address pinned for remaining claimed-zero occurrences. All circuits, pin bits, witness ports, generation, copies, failed work and routing are physically paid; common extra c empty. For deterministic B, direct canonical-zero-witness evaluation is exact. For a generic root fixed ordinary SAT exponent p is paid. Thus f=kappa=alpha=rho, q=p*rho (q=rho on deterministic root class or sound canonical-zero-witness admission), with strict slack, e=max(delta,Aq). With A*rho<delta<beta<1, p*rho<1, U2260 on the actual fixed pair (L*, complement H*) gives D'<=H*<=1-D', D'=0 and Q1 genuinely FALSE on its own progression. Do not identify it with the literal prior H/L pair.

The guard bound <=1/8+o(1) means that for each such restricted proof the amplified acceptance density is inverse-polynomially small; the polylogarithmic-size affine shift span cannot cover the seed space. No winning root of H* in the zero-preserving t-bank class exists at these scales. No low certificate or U2268/U2271 residual improvement can turn such a losing root into a winning one without violating soundness. This does not rule out unrestricted B, and the original high acquisition problem has not been solved. The new theorem applies to the exact stated graph-encoded presentation with actual local guard; no transfer of a graph depth bound to a general computation time/space or to SAT has occurred. Graph depth is not entropy or actual circuit size.

For literal U2412 V without this auxiliary guard, there is no new coverage theorem; the missing edge is a source-specific semantic representation with small paid cone coverage (or a non-cone decoder). It cannot follow solely from perfect completeness, microscopic query cost, fixed local row generation and triangularity. U2532's arbitrary free-boundary chart method escapes this score bound, but its separate actual semantic-chart acquisition remains open. U2275 and U2276 are diagnostics; the optimistic low predicate is not used. The contradiction is conditional on both acquisitions, neither proved generally.
END MARKED CONTRADICTION ATTEMPT.

PIAC: any analogous paid one-round protocol which commits only a restricted common bank on this guard would lose the completeness gap regardless of its low transcript cost. This is not a protocol for the canonical hard family, nor an E(k) bound. The exact adversarial continuation-cover and full transcript requirements remain those in the shared note. No relativization/algebrization bypass: the graph argument is finite combinatorics and the transfer uses the already specified ordinary verifier; no nonrelativizing claim.

## 5. Executed finite adversarial audit
Exact integer enumeration on all 1024 labeled topologically ordered five-vertex DAGs, all 32 reset sets and C=1..5. 163840 cone/depth-cut comparisons and 163840 guarded score comparisons passed; 157764 strict cone-count inequalities; 394240 two-bank union checks passed. This does not implement the asymptotic depth-robust construction or the complete PCP compiler. Reproduction (Python 3):

```python
from itertools import combinations
N=5
edges=list(combinations(range(N),2))
checks=scorechecks=portfolio=strict=0
for gmask in range(1<<len(edges)):
    pa=[[] for _ in range(N)]
    for k,(i,j) in enumerate(edges):
        if (gmask>>k)&1: pa[j].append(i)
    depths={}; cones={}
    for S in range(1<<N):
        depth=[0]*N; con=[0]*N
        for i in range(N):
            con[i]=1<<i
            if S>>i&1: continue
            depth[i]=1+max((depth[j] for j in pa[i]),default=0)
            for j in pa[i]: con[i]|=con[j]
        depths[S]=max(depth); cones[S]=con
    for C in range(1,N+1):
        mincut=min(S.bit_count() for S,d in depths.items() if d<=C)
        goodsets=[]
        for S in range(1<<N):
            good=sum(1<<i for i in range(N)
                     if not(S>>i&1) and cones[S][i].bit_count()<=C)
            goodsets.append(good)
            assert depths[((1<<N)-1)^good]<=C
            assert good.bit_count()<=N-mincut
            checks+=1
            strict+=good.bit_count()<N-mincut
            x=[0]*N
            for i in range(N):
                if good>>i&1:
                    x[i]=(1+len(pa[i])+sum(x[j] for j in pa[i]))%2
            score=sum(x[i]==1 and
                      (x[i]+sum(x[j] for j in pa[i]))%2==(1+len(pa[i]))%2
                      for i in range(N))
            assert score<=good.bit_count()
            scorechecks+=1
        for i in range(0,len(goodsets),3):
            for j in range(0,len(goodsets),5):
                assert (goodsets[i]|goodsets[j]).bit_count()<=min(N,2*(N-mincut))
                portfolio+=1
print(dict(dags=1<<len(edges),cone_checks=checks,score_checks=scorechecks,
           strict=strict,two_bank_checks=portfolio))
```

## 6. Next smallest target
Stop extending periodic deletion to arbitrary syntactic dependencies by graph geometry alone. Seek a *semantic* representation of the actual U2412 accepting predicates after free-boundary retraction that removes irrelevant deep dependencies and can be queried with explicit small physical inputs; require score >=2/3, fixed evaluator exponent times full input exponent <rho<delta/A, and exact same-H admission. For example test whether a canonical local affine rewrite can preserve enough genuine seed predicates without traversing a full syntactic cone; a trivial unary guard can be rewritten, but no proof of a favorable rewrite on the actual diagnostic progression exists. No claim of proof closure, new universal lower bound or PIAC crossing.
