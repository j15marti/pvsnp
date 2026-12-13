# CAS-A3: Dual-corank-three source-local nonlinear certificate relay
2026-12-13 01:07:11 UTC (iteration identifier). P versus NP OPEN. Scoped exact compiler and interface counterexample; classical matroid facts credited, no priority claim.

## 1. Intake and scope
Read AGENTS.md, targeted current README and relevant unconditional.txt entries/tail through U1932; original U1885/86, U1887, U1911, U1930, U1931, U1932; pnp LSPV-2/455. Registry and README review targeted, not full recertification. Recent U1930 sparse core retirement and U1932 dual-corank-two composition motivate this iteration. U1931 concerns source-local strategy decoders, not a free decoder assumption.
- U1885/86 https://github.com/j15marti/pvsnp/blob/ec21be8bec4dd4ca3c4d085fee3ae181e00d3a77/research/three_spine_agents/C5_cas_lsc_integration/2026-12-12_225421Z_advice_and_microscopic_query_frontier.md
- U1887 https://github.com/j15marti/pvsnp/blob/c75448925afeafc0e9210b3ca5050cea55b9d7d5/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-12_230055Z_affine_universal_profile_convolution.md
- U1911 https://github.com/j15marti/pvsnp/blob/a60663df33430398b808d97efa876f9b88aa2bba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_000621Z_dual_rail_policy_gate_gap.md
- U1930 https://github.com/j15marti/pvsnp/blob/6e8c8e7ac97b84fb1a667bb2b48f386972b108f5/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_005709Z_sparse_matroid_profile_union.md
- U1931 https://github.com/j15marti/pvsnp/blob/a2f9f9483a30cd77943382209c7362fdc6f0c76a/research/three_spine_agents/C5_cas_lsc_integration/2026-12-13_005853Z_source_local_strategy_decoders.md
- U1932 https://github.com/j15marti/pvsnp/blob/e07aea3313711717f124a338fc983f9ee76ffd9c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_010112Z_dual_corank_two_exception_relay.md
- pnp https://github.com/j15marti/pnp/blob/main/research/agents/lspv-2/2026-11-06_LSPV2_RESTRICTED_SEPARATOR_COMPILER455.md

## 2. Corank-three certificate relay (unconditional on checked structural domain)
Use U1887's explicit contiguous factored ordinary source Q = exists h,(a_i) forall y,(z_i): NOT AND_i C_i(h,a_i,y,z_i), with pairwise disjoint private blocks, common outer c-bit header h, common inner b-bit y, physical encoded length M, m factors. For fixed h, Y={0,1}^b, D=2^b, E_i(a)={y: forall z_i NOT C_i(h,a,y,z_i)}, I_i={A subset Y: exists a, A subset E_i(a)}. Each factor's potential support P_i is the union of its E_i(a); require checked |P_i|<=g. Classify exact matroid factors using U1930's fixed-level explicit queries; all others are exceptional. Let U be the union of the matroid factors; check k=D-rank(U)<=3. Outside the structural caps report UNKNOWN, not NO. No promises are assumed about arbitrary QBF sources. For D>mg complete coverage impossible by the checked support caps; do not allocate exponential arrays in that case. For the remaining domain g is polynomially bounded and addresses logarithmic.

Claim: for one fixed header, exact decision including arbitrary exceptional nonlinear factors is possible with
  K = soft-O(m(g+1)(b+1) + D^2(g+1) + mD(g+1)^4)
explicit fixed-level (tagged Sigma3) queries, actual maximum encoded query length J. Local work soft-O(M+K(J+1)), writable bits soft-O(D(g+1)+J+log M). Polylog factors include repeated physical source scans; every query includes actual local C_i, explicit port values and selected subsets, not an oracle pointer into the parent. An ordinary implementation of the query language with work f(J), scratch s(J) adds K f(J) time and s(J) live bits (take nondecreasing bounds). For all headers multiply time and calls by 2^c, not space. A successful header proves YES even if other headers fail admission; NO only if all admitted and fail coverage. No output strategy is promised unless output and further extraction work are charged.

### 2.1 Dual rank and source-authenticated acquisition
By U1932's general dual equivalence, a tuple of exceptional choices can be extended by core choices iff its exclusion union contains a basis of U*. Indeed Y minus that union must be independent in U, equivalently contained in a U basis. Complement gives a dual basis. The same a_i witnesses all points assigned to factor i; disjoint private blocks allow independently obtained a_i across different factors. k=0,1,2 can use U1932. For k=3 the following exact relay avoids general enumeration of all exceptional-factor tuples.

Acquire and check the core via U1930. Its safe retirement preserves the entire independent family, not just rank. Keep the retained factor support lists and a maximum core allocation of rank r=D-3. To test independence of any set X of <=3 distinct ground points in U*, remove X from the ground and the stored allocation, and run shortest augmenting paths on the restricted core. At most |X| successful augmentations plus one failed search are needed, since the starting allocation has size >=r-|X|. Accept iff the resulting rank equals r, by the definition of dual independence. Reject repetitions when testing a tuple. Restore original allocation. Each graph refresh uses O(D(g+1)) actual local independence queries and soft-O(D(g+1)(J+1)) work by U1930; copy/restore is included. The scratch graph, support lists, and two allocations use soft-O(D(g+1)+J+log M) bits. Thus each dual independence test costs O(D(g+1)) real local calls, not one free abstract rank oracle. No retained global matrix or explicit dual representation is assumed. The primary shortest path theorem is Terao ICALP 2023 Lemmas 10-11 and Algorithm 1 (p104:9, visually inspected): https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.104/LIPIcs.ICALP.2023.104.pdf . Classical matroid union: Edmonds and Fulkerson 1965 https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf .

### 2.2 Three ownership patterns and constant singleton bases
Every dual basis has three points. Assign each point to one exceptional factor actually excluding it. The partitions of three are (3), (2,1), (1,1,1). Treat them separately.

(3) Scan actual exceptional factors. Enumerate the <=binom(g,3) triples in each support. For a triple X, check dual independence and the single explicit Sigma2 local query exists a forall (z_x for x in X): AND_x NOT C_i(h,a,x,z_x). Same a for all three. Both true gives a valid cover. Merely independently feasible singletons is not sufficient.

(2,1) For each bit position p of the ordinary distinct factor ordinals, separate the exceptional factors by that bit into two groups. First scan: build a greedy basis B_0,B_1 in U* of the union of potential singleton supports in each group. Retain at most three points and originating factor IDs in each basis. Add a point only if independent of the current basis, using the charged dual test above. Second scan: for each exceptional factor i, enumerate pairs X in P_i, check joint feasibility by one local Sigma2 query, then test whether some point of the OPPOSITE group's basis extends X to an independent triple. This is complete: if a true pair can be extended by a singleton in the opposite group, the latter is outside the closure of X; since the opposite basis spans its entire support union, at least one basis element is outside that closure. Conversely a selected basis point belongs to a different factor, so private witnesses coexist. A bit separates every two different ordinals.

(1,1,1) For every ordered pair of ordinal bit positions p,q, color each factor by the two-bit pattern (four colors). Build one greedy singleton basis for each color as above. Check all triples taking one element from each of three distinct colors. For any three distinct factor IDs, some two bit positions separate all three: first split the IDs nontrivially, then split the remaining pair. Thus any feasible independent triple from distinct factors has a coloring where its members occupy distinct groups. Replace its points one by one by basis elements of their respective groups: if the current point extends the other two, some spanning basis element also extends them, by the closure property. Each replacement maintains independence. This proves completeness without selecting or storing exponentially many global private witness tuples. Every selected triple is sound because distinct colors force distinct original factors. No randomized hashing, collision assumption or nonuniform seed is needed.

For m<=1 use the single-factor case, or one zero bit ordinal convention. Each scan reacquires actual supports and classification as needed via U1930, including failed searches; no m-sized retained directory of classification results needed. O(log^2(m+2)) scans. Factor ordinals refer to physical order. The largest number of dual tests is O(m(g+1)^3 polylog M), and each costs O(D(g+1)) underlying queries. The initial core cost is U1930's bound. All chosen points and actual source factor IDs fit the existing workspace. This proves the stated bounds.

### 2.3 Fixed exponents and source binding
For b<=beta log2 M+o(log M), c<=chi log2 M+o(log M), m<=M^(mu+o(1)), g,J=M^o(1) with fixed polynomial query evaluation, time exponent <=chi+max(1,2 beta,mu+beta), space <=beta. The whole physical source is included in M. Example beta=.4, chi=0, mu=1 gives (1.4,.4); beta=.5, chi=0, mu=.9 gives (1.4,.5). In contrast beta=.5,mu=1 has bound (1.5,.5), no strict slack. These are scoped upper bounds, not achieved for arbitrary source. The same run's CM_work=sum max(1,live writable bits) <= T max(1,S) including query scratch; no independent minima. If a certificate of an actual cover is required, use stored factor IDs and basis X to reconstruct the core allocation avoiding X by the dual test, then query each nonempty allocated subset for one actual a_i by self-reduction; cost and output (possibly linear in M) additional, never free. Unused factors can choose arbitrary a_i. The algorithm does not need minimum global circuit acquisition.

## 3. Rank-four counterexample to constant pair representatives (unconditional, restricted interface)
At rank four the new ownership pattern (2,2) appears. Greedy singleton bases do NOT generally imply a bounded representative list of feasible pairs. More strongly, for any L>=2 take disjoint two-element sets A_1,...,A_L,B_1,...,B_L on 4L elements. Define a rank-four matroid by its bases: all four-subsets except A_i union B_j for i!=j. These forbidden four-subsets have pairwise intersections of size <=2. Basis exchange follows directly: for bases X,Y and x in X minus Y, if |Y minus X|=1 the exchange is Y; otherwise at least two distinct candidate sets share the same three elements X minus {x}, so at most one can be forbidden. Thus at least one candidate is a basis. There is at least one basis and all pairs A_i,B_j are independent (each extends to a basis). For pair family {A_i}, the disjoint two-point extension B_j is possible exactly for A_j. Any subfamily preserving all such extension answers therefore has size L, unbounded at fixed rank four and pair size two. This is an explicit limit of the arbitrary-matroid representative-subfamily interface, NOT a runtime lower bound, NOT a claim the matroid is representable over GF(2), and NOT proof it is the dual of a sparse checked U1930 core. Linear representability could change the picture, but would need source-authenticated acquisition. Classical sparse-paving construction credited; direct basis proof above.

Other controls: (a) one factor with three feasible singletons but no joint pair/triple is not enough; separate ownership patterns essential; (b) using two same-color points from different apparent singleton choices of one factor can falsely accept; (c) rank-three can have loops and parallel classes, handled by exact dual tests; (d) cannot infer corank from local support sizes; (e) cannot treat rank test as free, particularly at beta=.5,mu=1 where the cost reaches the excluded-region boundary rather than crossing it.

## 4. Executed exact audit
Independent finite tests used a direct rank oracle solely to check the combinatorial relay against exhaustive choice unions, not to benchmark acquisition. All 19 nonempty downward-closed families on a three-point ground, all 19^3=6859 ordered three-factor systems; 3000 seeded random systems with 1..6 factors, 3..8 ground points and either rank-three uniform or binary linear matroids (including loops, parallel elements). Zero discrepancies in 9859 coverage comparisons. Separate ordinal color tests: 52360 triples over ID populations 3..34, all separated. Rank-four example L=2,3: 68,489 bases; 9248+637656=646904 directed basis-exchange instances passed, plus all 13 pair-extension comparisons. These do not test actual machine runtime, query compiler or asymptotic acquisition.

Reproducible core of the executed relay:
```python
from itertools import product, combinations
def relay(rank, opts):
    P=[sorted(set().union(*map(set,f))) for f in opts]
    def I(S): return len(S)==len(set(S))==rank(S)
    def joint(i,S): return any(set(S)<=set(o) for o in opts[i])
    def add(B,x):
        if I(B+[x]): B.append(x)
    exact=any(rank(set().union(*map(set,fs)))==3 for fs in product(*opts))
    one=any(I(list(t)) and joint(i,t) for i,ps in enumerate(P) for t in combinations(ps,3))
    two=three=False
    bits=max(1,(len(P)-1).bit_length())
    for p in range(bits):
        B=[[],[]]
        for i,ps in enumerate(P):
            for x in ps: add(B[(i>>p)&1],x)
        for i,ps in enumerate(P):
            for a,b in combinations(ps,2):
                if joint(i,(a,b)) and any(I([a,b,x]) for x in B[1-((i>>p)&1)]): two=True
    for p,q in product(range(bits),repeat=2):
        B=[[] for _ in range(4)]
        for i,ps in enumerate(P):
            for x in ps: add(B[2*((i>>p)&1)+((i>>q)&1)],x)
        for c in combinations(range(4),3):
            if any(I(list(t)) for t in product(*(B[z] for z in c))): three=True
    assert exact==(one or two or three)
    return exact,one,two,three
```
For the exhaustive driver enumerate all masks of subsets of {0,1,2} containing empty and closed under subsets, pass all triples of resulting families with rank=len(set(xs)). For random driver use Random(1933), alternating rank=min(3,len(set(xs))) and GF(2) rank of shuffled columns [1,2,4] plus random 0..7 columns. No priority claim.

## 5. Marked contradiction and open target
Assume FP=FNP in polynomially balanced verifiable-search sense (P=NP). Fix ordinary deterministic tagged Sigma3 query implementation with finite exponent p before taking M large. Every genuinely explicit J=M^o(1) query costs M^o(1) work and space. If all robust ordinary QBF2 inputs could be uniformly converted at original length M to the admitted format with total physical size M^(1+o(1)), b<=.4 log M+o(log M), c=o(log M), g,J=M^o(1), checked core corank<=3 on all headers, paid time M^(1.4+o(1)) and live bits M^(.5+o(1)), then the composed same-machine deterministic solver has exponents (1.4,.5). By U1886's length-regular bit-local transfer and FLMV Corollary 7.12 (l=2), this contradicts 1.4+.5<2. End marked contradiction. No all-input conversion is derived from collapse. FLMV original p27 visually checked: https://lance.fortnow.com/papers/files/tst.pdf (use proof and corollary, not printed antecedent sign typo).

Spine C: the local calls are short but not a recursively applicable all-input QBF2 transformation; no general contraction. Spine B: MMW STOC 2019 p9 Theorem 1.3 visually checked https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf ; complete truth-table compression cannot be charged at CAS symbolic source scale without independent reduction.

Next smallest target: replace the core corank promise by a source-authenticated method to extract an exact bounded-rank nonlinear profile interface for arbitrary inputs, or improve the charged dual-rank access at beta=.5,mu=1. For higher corank, investigate representable-core pair representatives only with paid authentication and explicit query lengths; the rank-four counterexample rules out the unrestricted constant-size pair-list argument. No claim of closure. Classical matroid reasoning is not a demonstrated nonrelativizing hinge; no natural-proof property for general truth tables or algebrization bypass. No ETH/SETH, cryptographic assumption, exact #SAT, or free oracle. Decisions: chose a corank-three extension of current A1/A2 work and deterministic ordinal splitting rather than global policy minimization. Targeted original-source review, no full repository proof recertification.
