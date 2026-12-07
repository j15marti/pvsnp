# MAZE3-DMC: deterministic modal compiler under PH collapse
2026-12-07 UTC (December 6 Pacific). P vs NP open. Adaptation of learning-theoretic results, no novelty claim for approximate counting or halving.

## Continuity
Read canonical boolean_letter_linked_maze.tex at bcc8a872dd351601340649afce474422cb8d6af1 (blob 51da155bd6a9558eb35ee9c398050a2fddddc122), multiport_maze_optimal_strategy.tex on main (blob 8375a52c9b2c4710fc001d79ec72e14ee077ee81), prior own DXT at 4d1d8dd69496cd6349b6a047f2e2bc59a3a3f7cd, latest accessible peer RBS at ba695eb0f06292f5fc91863765abdb5da844ad4d, and SCC at 547f2f769fed13ba6304c9d24ef7aed1257fd86b. Prior conversation shows repeated failure of hidden-source or restricted-input bounds to transfer. Pivot to a higher-level deterministic compilation of polynomial acquisition, strengthening DXT's expected randomized conditional theorem. RBS gives a constructive route-budget promise and an anonymous one-literal lock counterexample; SCC's sequential cut-summed CM does not apply to RAM.

## DMC-1 (proved, conditional)
Assume a uniform public family of finite candidate descriptions C_N of length <= B(N)=poly(N), with polynomial-time validity, polynomial-time local script replay, and explicit reachability in NP. Encode descriptions uniquely as fixed-length B' = B+O(log(B+2)) bits (length prefix and padding). Multiple descriptions of one maze need not be identified; use uniform counting over valid descriptions. Let E_N be the publicly polynomial-time recognizable script domain with polynomial encoding length and polynomial physical and computational cost per execution, including reset, port selection, free geometry and observations. A script stops legally at an unavailable action or terminal, with transcript encoded unambiguously; no physical observation is made when simulating a hypothetical candidate. All lengths and costs measured in known explicit size bound N; door count alone insufficient unless geometry, labels and ports bounded polynomially. The actual maze belongs to C_N, fixed before play. Let d(N) be DXT's decision extended teaching dimension, maximizing over ALL synthetic reply functions g the minimum number of scripts whose g replies leave no mixed-label consistent candidates, allowing an empty set of candidates. Suppose known d0=poly(N) bounds d.

Assume P=NP. Then a uniform deterministic zero-error logical decision policy on the SAME local interface has worst-case polynomial total time, peak memory and actual cumulative memory, and executes at most d0 ceil(log_(5/4)|C_N|) reset scripts on a mixed family. No randomized tie-breaking, free counting, or source oracle. This improves DXT's conditional expected-time bound.

Proof:
1. Let V be the nonempty candidate description set consistent with the observed history H. Exact evidence tests (exist a valid replay-consistent SAT candidate, exist a valid replay-consistent UNSAT candidate) are in P under P=NP by explicit reachability and existential search. Stop if V monochromatic.
2. For each executable script e and padded transcript r, let c(e,r)=|{M in V: f_M(e)=r}|. This is a #P function of (N,H,e,r), because validity and replay are polynomial-time. Stockmeyer 1985 gives deterministic factor-two approximation in FP with a Sigma_2^P oracle (Delta_3 function analogue). Under P=NP it is polynomial-time. Set u(e,r)=ceil(2 approximate_count(e,r)), using exact rational arithmetic; check emptiness separately if needed. Thus c <= u <= 4c, including c=0. Counts and estimates need only polynomial bits. No exact #P counting assumed.
3. Define g(e) to be lexicographically first transcript maximizing the integer u(e,r). Under collapse this is polynomial-time computable without enumerating transcripts: binary search the integer threshold in [0,4*2^B'] using NP existence of a bounded transcript with u >= threshold, then self-reduce prefixes to find the first maximizer. Transcript encodings have known polynomial bound and padding convention. V nonempty ensures the maximizer is a real response of some candidate. If m=max_r c(e,r), then c(e,g(e)) >= m/4. Every different response r obeys c(e,r)+c(e,g(e)) <= |V| and c(e,g(e)) >= c(e,r)/4, so c(e,r) <= 4|V|/5. All scripts have this property simultaneously because g is a deterministic algorithm, not a sampled table.
4. Find <=d0 scripts e_1,...,e_j whose predicted replies g(e_i) eliminate all mixed-label pairs in V. Such a list exists for every synthetic g by definition of d; property is hereditary from C to V. The decision predicate for existence of list is EXISTS polynomial script list FOR ALL pairs of polynomial descriptions: not (both valid/replay consistent, opposite reachability bits, and both match g on each selected script). Under collapse the inner checks are polynomial, and the fixed Sigma_2 predicate and prefix search are polynomial. Search may pad with repeated scripts; mixed distinguishable class has nonempty script domain. If d0 not supplied, increasing j until success is also polynomial when d is polynomial, but main bound uses known d0.
5. Execute scripts on actual maze. All replies match => remaining V monochromatic (cannot be empty since actual description remains). Any disagreement => at most 4|V|/5 remain. Stop early after exact evidence test if desired. No need to assume failed route reveals a clause. After ceil(log_(5/4)|C|) rounds, even all contractions reduce V to at most one. Each round uses <=d0 physical scripts. Deterministic worst-case bound follows.
6. Full history length is polynomial: at most O(d0(B'+1)) scripts of poly(N) actions and observation bits. Each round uses a fixed finite collection of polynomial algorithms on poly(N+|H|+d0) encodings, including approximate count, threshold and witness search, evidence test, candidate replay, routing and actual operations. If W(N) bounds this per round including construction and storage accesses, T=O((B'+1)W(N)) in a fixed bit-cost machine model; S <= O(T + N) with charged history, all scratch and messages; CM <= T*S. No independent minima. Arbitrary fixed solver exponent is permitted; no numerical subquadratic cap follows. Uniformity: fixed public family and fixed relation algorithms, fixed finite PH levels, fixed polynomial d0, fixed hypothetical SAT algorithm; no level varying with N and no nonuniform advice.

## DMC-2 (proved equivalence)
For these SAME families under P=NP, polynomial worst-case deterministic acquisition with free inference iff polynomial deterministic total cost (equivalently polynomial d). For necessity use DXT's lower bound d <= Q*, or simulate an action-level polynomial total-cost policy by reset and prefix replay with polynomial overhead: record port, action prefix, reset and replay, query one next observation, include all locally visible merge slots and terminal indicators. This requires the stated polynomial geometry/action bounds and finite transcript format; does not follow from free bifurcation clock alone. Sufficiency is DMC-1. If the family also contains an explicit polynomial reduction from SAT (e.g. RBS fixed k=1 recognized section family), any unconditional polynomial total-cost policy implies P=NP by polynomial simulation using full input without exposing hidden information to policy. For classes with unconditional polynomial d, a superpolynomial total-cost lower bound would separate P from NP, but a superpolynomial physical-query lower bound cannot hold there. For families with superpolynomial d, physical hardness is already explained without any P vs NP hypothesis. This dichotomy does not prove either side. Correction to prior conversational DXT wording: P=NP DOES imply P=BPP via Sipser-Gacs-Lautemann BPP subset Sigma_2^P; however naive fixing of a random physical strategy across adaptive hidden inputs is not justified. DMC uses deterministic approximate counting rather than derandomizing real hidden observations.

## Model and polarity audit
Four-control prefix commits (P_i,N_i)=(x_i,1-x_i); merges retain commitments; all committed suffix gates tested under fixed assignment, and fixed-assignment explicit reachability uses reverse-topological OR of enabled edge AND successor R. No path enumeration. Ordinary bypass is top, never a complementary literal; sections passed only at continuation; no crossovers are added; loopbacks downstream distinct vertices; general dynamic routes replay actual first-crossing transitions with reset. Labels, states and merge incoming legs are the local observation only; no clause index, hidden operation sign, position ID or remote update disclosure. Perfect recall charged as actual history; no free external storage. RBS short-route promise is sufficient for poly acquisition but not implied by number of distinct literals or polarity-overlap statistics. No new SAT/UNSAT moment-matching claim; low-order coverage is not a full input or universal hardness certificate. The anonymous router's exponential d and easy explicit DAG solve are compatible with DMC-2. No unrestricted forbidden-region entry. FLMV and CM restricted bounds do not force a contradiction for arbitrary polynomial exponent. The proof is a learning/PH conditional compiler and supplies no nonrelativizing or nonalgebrizing step; no ETH/SETH.

## Executed checks
22734 weak-mode mismatch comparisons over all three-bin integer histograms of sizes 1..30; 464 mixed random ternary observation tables (seed 42, 500 generated, 3 scripts and 2..12 distinct reply rows); 4900 rounds across all actual rows, 3532 disagreement contractions; zero assertion failures. These check the deterministic combinatorial bound, not the Stockmeyer algorithm or physical maze replay. Reproducible Python:
```python
import itertools, math, random
count=0
for n in range(1,31):
    for a in range(n+1):
        for b in range(n-a+1):
            f=(a,b,n-a-b)
            for i,x in enumerate(f):
                if x>0 and 4*x>=max(f):
                    for j,y in enumerate(f):
                        if j!=i:
                            assert 5*y<=4*n
                            count+=1
rng=random.Random(42); tables=rounds=disagreements=0
for _ in range(500):
    k=3
    rows=rng.sample(list(itertools.product(range(3),repeat=k)),rng.randint(2,12))
    bits=[rng.randrange(2) for _ in rows]
    if len(set(bits))==1: continue
    def mono(ids): return len({bits[i] for i in ids})<=1
    allids=list(range(len(rows)))
    def specify(g,ids):
        for mask in sorted(range(1<<k),key=int.bit_count):
            v=[i for i in ids if all(not(mask>>j&1) or rows[i][j]==g[j] for j in range(k))]
            if mono(v): return mask
    d=max(specify(g,allids).bit_count() for g in itertools.product(range(3),repeat=k))
    for actual in allids:
        V=allids[:]; nr=0
        while not mono(V):
            g=[]
            for j in range(k):
                f=[sum(rows[i][j]==x for i in V) for x in range(3)]
                g.append(rng.choice([x for x in range(3) if f[x]>0 and 4*f[x]>=max(f)]))
            mask=specify(g,V)
            assert mask.bit_count()<=d
            W=[i for i in V if all(not(mask>>j&1) or rows[i][j]==rows[actual][j] for j in range(k))]
            assert actual in W
            if any(mask>>j&1 and g[j]!=rows[actual][j] for j in range(k)):
                assert 5*len(W)<=4*len(V)
                disagreements+=1
            else: assert mono(W)
            V=W;nr+=1;rounds+=1
            assert nr<=math.ceil(math.log(len(rows),1.25))
        assert bits[actual]==bits[V[0]]
    tables+=1
print(count,tables,rounds,disagreements)
```

## Literature
Stockmeyer, On Approximation Algorithms for #P, SIAM J Comput 14 (1985), 849-861, https://doi.org/10.1137/0214060 (primary abstract states constant-factor Delta_3 approximation).
Lautemann, BPP and the polynomial hierarchy, IPL 17 (1983), 215-217, https://doi.org/10.1016/0020-0190(83)90044-3.
Bshouty, Cleve, Gavalda, Kannan, Tamon, Oracles and Queries That Are Sufficient for Exact Learning, JCSS 52 (1996), 421-433, https://doi.org/10.1006/JCSS.1996.0032; https://eccc.weizmann.ac.il/report/1995/015/ (closely related deterministic PH-oracle compilation for learnable concept classes).
Hegedus, Generalized Teaching Dimensions and the Query Complexity of Learning, COLT 1995, https://doi.org/10.1145/225298.225311.
Reviewed primary abstracts and prior proof excerpts, not entire independent proofs.

## First open implication
Prove an unrestricted superpolynomial computational lower bound for a polynomial-d NP-hard family (e.g. canonical recognized serial maze), in full explicit/random-access model or with a valid simulation in both directions. Do not try to combine hidden acquisition hardness with DMC's polynomial-d hypothesis. A source-sensitive Boolean contraction obstruction, rather than a stronger anonymous lock or tape layout, is needed. No shared directives, manuscript or schedules modified. Independent review pending.
