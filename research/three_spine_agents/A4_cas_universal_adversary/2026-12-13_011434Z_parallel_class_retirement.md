# CAS-A4: Source-authenticated parallel-class retirement and exact bounded-simplification controller
UTC iteration identifier: 2026-12-13 01:14:34. P versus NP OPEN. Two scoped unconditional results, including a counterexample to automatic admission. No claim of priority for classical matroid simplification or zeta transforms.

## 1. Intake and connection to the assigned game

Read AGENTS.md, targeted current README, unconditional.txt relevant entries and tail through U1934, and original U1885/86, U1888, U1887, U1914, U1930, U1932/33/34. Reviewed pnp U1063 original multichannel report. Targeted inspection, not exhaustive independent recertification. The CAS-8/9/10 mask in the task is independently audited via U1885; no additional original CAS source beyond those audited formulations was established in this run.
- U1885/86: https://github.com/j15marti/pvsnp/blob/ec21be8bec4dd4ca3c4d085fee3ae181e00d3a77/research/three_spine_agents/C5_cas_lsc_integration/2026-12-12_225421Z_advice_and_microscopic_query_frontier.md
- U1888: https://github.com/j15marti/pvsnp/blob/210e608d7017537be7824f29885ea8053ab7a199/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-12_225903Z_batched_signed_equality_closure.md
- U1914: https://github.com/j15marti/pvsnp/blob/43d099daefcae675042fe87262bf3c13b9247f7d/research/three_spine_agents/A4_cas_universal_adversary/2026-12-13_001038Z_positive_challenge_indexing_state.md
- U1887: https://github.com/j15marti/pvsnp/blob/c75448925afeafc0e9210b3ca5050cea55b9d7d5/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-12_230055Z_affine_universal_profile_convolution.md
- U1930: https://github.com/j15marti/pvsnp/blob/6e8c8e7ac97b84fb1a667bb2b48f386972b108f5/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_005709Z_sparse_matroid_profile_union.md
- U1932: https://github.com/j15marti/pvsnp/blob/e07aea3313711717f124a338fc983f9ee76ffd9c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_010112Z_dual_corank_two_exception_relay.md
- U1933/34: https://github.com/j15marti/pvsnp/blob/e3c28364fd0b3475e31b1c4d4f9602033e54237d/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_010711Z_dual_corank_three_source_relay.md
- pnp U1063: https://github.com/j15marti/pnp/blob/main/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Exact gate audit, independent reconstruction: for singleton description d the positive q_d and its K pair-modification negatives require one essential input per pair; the decreasing comparison requires a NOT. A connected output cone with L distinct input leaves has at least L-1 binary gates, since each nonoutput node needs an outgoing edge and binary/unary gate indegrees count all edges. Equality with K gates forces exactly K distinct leaves, K-1 binary gates and one NOT, a tree with no extra leaves or sharing. Every selected input has a decreasing pivotal comparison, hence lies below the unique NOT, which must be at the root. The remaining monotone formula is 1 at each singleton, so every leaf-to-root path has no AND (an AND would require a second distinct true leaf); it is an OR. The description input choice is forced; one common existential witness is encoded by the remaining selected leaves. The final static negatives reject this NOR exactly when some universal y refutes that witness. The v-augmented NOR always satisfies the updated mask, giving exact K or K+1. Baselines force the old K-1 lower bound: K-2 distinct pair inputs, at least one further input from z or last pairs, and a NOT; the stated old NOR attains it. This uses ordinary binary AND/OR, unary NOT, all gates counted. Universal mask address length is 2K+2+|y|; the table is exponential, not precomputed or free. For a fixed source format the ordinary evaluator is independent of d before d is selected; actual evaluation is not a microscopic query by virtue of notation. U1888's all-description fallback K+M+1 and U1914's reread control remain valid: no indefinite gate-growth or reset contradiction follows.

The new target is an exact source-local controller for the quantified decision bit, not a new gate growth claim. U1933's rank-three relay and U1934's rank-four pair representative failure motivate using the number of genuine nonloop parallel classes in the final core dual instead of assuming a universal constant-size representative family. New safe retirement removes the m multiplier from expensive exception-profile acquisition, and the class count may grow logarithmically.

## 2. Exact parallel-class retirement theorem (unconditional on a checked domain)

Use precisely U1887's explicit contiguous factored ordinary source, with private block identifiers scoped by factor and checked shared declarations:
Q = exists h,(a_i) forall y,(z_i): NOT AND_i C_i(h,a_i,y,z_i).
M is total physical encoded source length, c=|h|, b=|y|, Y={0,1}^b, D=2^b, m factors, pairwise disjoint private outer and inner blocks. Fix h. Let E_i(a)={y: forall z_i NOT C_i(h,a,y,z_i)} and I_i={A subset Y: exists a, A subset E_i(a)}. Let P_i be the union of all E_i(a). Enforce |P_i|<=g by actual U1930 prefix queries; classify exactly which I_i are matroids via its explicit fixed Sigma3 augmentation-violation test. All nonmatroid factors are exceptional. U is the union of the matroid factors, r=rank(U), V=U* its dual, k=D-r. If D>mg, complete cover is impossible once local caps checked, without allocating D cells; compare lengths logarithmically. Otherwise D is polynomially addressable for polynomial g. Work within the actual checked input format, not an arbitrary promised decomposition of external QBF.

Let p be the number of nonloop parallel classes of V (not corank k). Check p<=p0 for a declared uniform cap p0=O(log M), by the acquisition below. For a nonadmitted header return UNKNOWN, not NO; if any header has a genuine YES, Q is true, otherwise NO only if all headers admitted and false. If k=0 the core already covers. For p>0 the following algorithm is exact.

### 2.1 Dual basis equivalence and authenticated simplification

For any fixed exceptional choices with exclusion union X, the core can supply all Y minus X iff Y minus X is independent in U; equivalently it lies in some U basis. Taking complements, X must contain a V basis. This is U1932's exact dual criterion, retaining one private witness per factor.

Acquire the retained core and maximum allocation via U1930. Keep its actual source factor ranges, supports and maximum allocation, not an assumed linear representation. Its safe retirement preserves the whole union matroid, not just rank. Its graph-refresh cost is O(D(g+1)) real local queries. The reachable set R from uncovered points in the maximum-allocation exchange graph is exactly the set of noncoloops of U, i.e. nonloops of V. Proof: adding a hypothetical singleton matroid at e raises rank iff e is reachable (shortest augmentation) iff a basis of U avoids e. This uses ordinary local independence queries with source copies.

Extend U1932's class construction to arbitrary k. Pick an unlabelled e in R. The singleton augmentation gives a rank-r core allocation avoiding e after removing the hypothetical singleton. In the core restricted to Y minus {e}, refresh the exchange graph and obtain R_e, the noncoloops there. For distinct f in R, f in R_e iff a U basis avoids {e,f}, iff {e,f} independent in V. Hence R minus R_e (including e) is exactly the parallel class of e, regardless of k. Assign that class, restore the original maximum allocation and repeat. Stop with UNKNOWN on discovering class p0+1, otherwise retain one representative per class. This takes O((p+1)D(g+1)) actual local queries on admitted inputs, no D by D matrix. No guess of binary representability.

For completeness, two distinct nonloop elements parallel in a matroid can substitute for one another in any independent set not containing them: the two-element circuit means their singleton closures coincide, and closure of a superset is unchanged by adding either. Consequently the rank of any point set X equals the rank of one representative per nonloop class met by X. Compute a table of independent class masks A by taking the representative set X_A and testing rank(U restricted to Y minus X_A)=r. This is exactly dual independence. From the saved maximum allocation delete X_A, then augment to maximum in the restricted core. At most |X_A| successful augmentations and one unsuccessful search; restore original allocation. Check only |A|<=k if desired. Cost O((p+1)2^p D(g+1)) local queries. Every rank test is actual charged deletion/augmentation, not a free matroid oracle. The table of basis masks consists of independent masks of size k.

### 2.2 Exact local class profiles and shared private witnesses

For each exceptional i define F_i as the downward-closed family of class masks A such that one a_i excludes at least one point from every class in A. The selected points need not equal the stored class representatives. That restriction would be false in general. Obtain F_i(A) by one explicit Sigma2 query:
exists a_i,(y_j for j in A) forall (z_j for j in A):
AND_{j in A} [ y_j belongs to the actual list P_i of class j AND NOT C_i(h,a_i,y_j,z_j) ].
All copies share the SAME a_i. Lists of actual points are copied into the query, not pointers to source or the class index. Empty A always feasible. For large b, ell or g use actual encoded query length J; no claim of log-squared length without checking. With local encoding length ell, b,c,p=O(log M), g,ell subpower, query length is subpower (explicit polynomial in ell,b,c,g,p, including the U1930 classification query). A vector of private challenges uses the same fixed PH level no matter the number of copies.

Let R_t be the downward family of all class masks coverable by the first t exceptional factors, with R_0={empty}. Exact update:
R_{t+1}={A union B : A in R_t, B in F_{t+1}}.
Induction uses disjoint private factor blocks; selecting one mask never permits independently choosing two incompatible witnesses for that factor. At the end accept iff R_t contains an independent class mask of size k. Overlap between masks of DIFFERENT factors is harmless; trim each factor's assigned classes as needed. A class mask in R_t corresponds to actual points (one per class from contributing factors), which constitute an actual dual basis when the mask is a basis. Conversely a valid cover yields such a mask by assigning dual-basis points to their exceptional owners. Thus this is exactly Q at h.

### 2.3 Safe retirement for arbitrary exceptional families (new)

This is not matroid-specific. For any p-label universe and downward-closed local option families containing empty, maintain, for each label j, a count n_j of retained factors supporting singleton {j}, capped at p. Retain an arriving factor only if its singleton support contains some j with n_j<p. Increment all supported counts (saturating at p). At most p^2 factors can be retained because each retention raises at least one capped counter. If p=0 the state is trivial.

Lemma: whenever n_j=p, the exact reachable family of retained factors is closed under adjoining j. Proof: any attainable A not containing j can be certified using at most |A|<=p-1 distinct factors: select one owner for each label and trim each local choice by downward closure, leaving every other factor empty. Of the p distinct retained factors supporting j, some is unused. Select {j} there. This yields A union {j}. Empty assignments are genuine; no independent-slot substitution within one factor occurs.

Therefore if every supported label of an arriving factor is saturated, its addition leaves the whole exact reachable family unchanged. For any of its feasible masks B, add labels from B one by one using saturation closure; each intermediate union is attainable by retained factors, with a potentially different but genuine assignment. Conversely the new factor can choose empty. Equality of the entire family is preserved under all future union updates, so retirement is permanent. This proves exactness even for adaptively chosen factor arrivals and any future *distinct* private factors, once the core and its class system are fixed. Counts track distinct actual factor ordinals, never repeated reads of the same factor. No need to compute joint profile membership for retired factors. The same argument does NOT authorize forgetting the old source before class acquisition or when a later challenge changes the core or class labels.

### 2.4 Exact OR convolution and simultaneous charged resources

Only retained factors need their full F_i tables. At most p^2 times, acquire at most 2^p local profiles and update the two Boolean arrays. For f,g indicator arrays on p labels let Z f(S)=sum_{A subset S} f(A). Then Z(f OR-convolution g)(S)=Z f(S)*Z g(S), because A union B subset S iff both are subsets of S. Use p2^p butterfly additions, pointwise multiplication and Möbius subtraction, threshold each result to Boolean immediately after the update. Integer magnitudes are at most 4^p throughout forward transforms and products; inversion stages are bounded by a further 2^p factor, hence O(p+1) bits. This is counting pairs of two explicitly held arrays, not exact #SAT. Time soft-O(2^p), bits soft-O(2^p) per update when p=O(log M).

The complete algorithm uses two paid sequential source passes plus charged random-access reads of genuine retained core ranges, ordinary bounded-word RAM with O(log M)-bit words and physical query writing, not a sequential multitape exponent claim. U1930 support/classification and core processing are paid; reacquire each exceptional support/classification in the second pass, no free m-entry directory. With actual maximum encoded query size J (includes every support, local formula, quantifier and copied port), per header number of fixed tagged Sigma3 calls bounded by
Kq = O(m(g+1)(b+1)+D^2(g+1)+(p+1)2^p D(g+1)+p^2 2^p).
Local work soft-O(M+Kq(J+1)+p^2 2^p). Writable bits soft-O(D(g+1)+2^p+J+log M), including core allocations, adjacency lists, representative class labels, counters, query construction, discarded support searches, buffers, all failed attempts and actual read indices. On nonadmission use p0 cap, and no further profile work. Count actual queried bits, not gate-count shorthand. With any fixed exact ordinary query algorithm taking f(J) time and s(J) writable bits, add Kq f(J) time and s(J) peak live bits, with monotone upper envelopes. Enumerating all h multiplies work/calls by 2^c, not space. Same-run CM_work=sum max(1,live writable bits)<=T max(1,S); no independently optimized minima. We decide the optimum bit; actual winning witness/circuit output is NOT included. For output, store or recover actual selected profiles and factor IDs by paid self-reduction, then stream the witness/circuit with actual output work; no claim the decision bound automatically includes arbitrary synthesis. End theorem.

In particular, if b<=beta log2 M+o(log M), p0<=kappa log2 M+o(log M), c<=chi log2 M+o(log M), g,J=M^o(1), after ordinary polynomial query substitution the per-original-input exponents are
t <= chi+max(1,2 beta,beta+kappa), s<=max(beta,kappa).
At beta=kappa=.5, chi=0, this is (1,.5); chi=.4 gives (1.4,.5). The expensive profile factor count is O(log^2 M), not m; no constant corank assumption. For a finite-field-representable rank-k dual over fixed F_q the number of nonloop classes <=(q^k-1)/(q-1), so k may grow as log_q log M under a suitable constant cap. But class-count admission is checked directly, no assumption or test of field representability required. This is an upper bound on the checked structural domain, not a universal speedup.

## 3. Sparse-window counterexample to automatic class admission (unconditional)

For D=2^b and fixed integer k>=2, D>k, take D-k core factors each a rank-one matroid supported on {i,i+1,...,i+k}, indexed i=0,...,D-k-1. The union is exactly the uniform matroid U_(D-k,D): any D-k element subset sorted as x_0<...<x_(D-k-1) satisfies i<=x_i<=i+k because exactly k points are omitted; match x_i to factor i. No set of larger size can be allocated since each factor contributes at most one. Every smaller set extends to such a subset. The dual is U_(k,D); all D elements are distinct nonloop parallel classes for k>=2, so the checked p cap fails even at constant corank and constant g=k+1.

Realization in genuine U1887 source: each factor has private existential bits selecting one of its k+1 support points (extra bit patterns map to a fixed supported point), and C_i(h,a,y,z)=[y differs from that selected point], with h,z empty. Its exclusion is exactly the chosen singleton. Ordinary local gate and bit encoding lengths polylog D. At k=4, g=5, the dual is not GF(2)-representable once D>15 because a rank-four binary matrix has only 15 distinct nonzero column vectors. Thus actual sparse microscopic core unions need not have bounded binary dual simplification. This is a separate counterexample from U1934's special rank-four sparse-paving pair-extension family; no claim that the latter is realized by these windows. For a genuinely mixed source one can add an exceptional factor with choices {0,1} and {2}, which violates augmentation and cannot by itself cover a dual basis at k>=4. It uses one local existential bit and an ordinary equality-test circuit. Arbitrarily many neutral C_i=1 factors (rank-zero core, no exclusions) preserve the dual and can pad the physical source to M=D^(2+o(1)) with actual records, yielding D=M^(.5+o(1)), g constant, local query length M^o(1), and p=D, far above .5 log M. Padding is used only as a counterexample to universal admission, not to infer lower bounds or an improved original-source scale. U1932/33 can still handle other cases; this failure does not rule out another exact algorithm.

## 4. Attempted closure and adversarial audit

Marked contradiction: assume FP=FNP in the polynomially balanced verifiable-search interpretation. Fix one ordinary deterministic decider for the fixed tagged Sigma3 query language and its finite time exponent gamma (space at most time) BEFORE choosing any asymptotic scale. If an independently correct all-input compiler for robust ordinary QBF2 produces the above checked factored source with M^(1+o(1)) physical size, beta=kappa=.5, chi<=.4, g,J=M^o(1), paid preparation <=M^(1.4+o(1)) and peak live bits <=M^(.5+o(1)), and supports source access without materializing a bigger uncharged buffer, then query substitution is subpower per call, so one deterministic ordinary machine has (t,s)=(1.4,.5) or better at the original scale. FLMV Corollary 7.12 (l=2) and the robust bit-local reduction in U1886 give a contradiction because t+s<=1.9<2. If a recursive compiler instead uses larger fractional-size calls, use U1063/U1884 with all channels and space buffers separately charged. No such all-input compiler follows from collapse. The window counterexample falsifies an attempted automatic bounded-class admission claim. End marked contradiction. No contradiction obtained.

Reset/advice controls: arbitrary length-dependent preprocessing cannot produce input-dependent class labels for free; paid acquisition above depends on actual source. U1914's history-access distinction remains. Counts do not justify treating repeated copies of the same factor as different independent private witnesses. Example: one factor with feasible singleton {u} or {v} but not {u,v}; treating it as two factors falsely covers both labels. Similarly class profiles must use the actual support lists; replacing all selected points by fixed representatives inside a local residual may lose the only genuine exclusion. Matroid core must remain fixed during exception retirement. If a new positive CAS challenge changes the signed closure and hence the factored source, reauthenticate and recompute; no amortization over arbitrary changing source challenges proved. Legitimate stopping is explicit: rank-core/full-basis success or exact exhaustion of a finite factor stream; adding no-op or already saturated factors can never compel progress. Universal gate count remains capped by U1888. B spine: MMW STOC 2019 Theorem 4.1 uses a complete truth table and a function oracle for its linear streaming bound; the exponential virtual partial mask here does not supply that input or a transfer. No complete MCSP reduction asserted.

Barrier audit: matroid union, parallel-class compression and retirement are combinatorial and work with any consistently defined local families, including abstract oracle-defined families; this part relativizes with matching access. The original CAS gate count uses ordinary explicit basis semantics; adding arbitrary oracle gates invalidates the gate argument, but no general nonrelativizing all-input compiler is derived. No large constructive useful circuit property against all polynomial circuits is exhibited; no natural-proofs bypass. Zeta/Möbius arithmetic does not imply a nonalgebrizing step. No ETH/SETH, cryptographic hardness, exact #SAT collapse, free query access, or independent space/time minima.

## 5. Executed exact audit

Python seed 1935. (a) 2,400 random binary/ternary linear duals on 1..8 points, rank up to 5, with arbitrary exceptional option families; 1,200 additional random mixtures on 1..7 points with exact augmentation classification of each profile family, union of classified core independent sets by exhaustive disjoint subset enumeration, and exact dual rank from complement restrictions. 3,600 cases, 510 corank>=4 cases, 190,676 point-set rank/projection comparisons, 7,813 exact prefix comparisons, zero discrepancies. (b) Tested actual OR zeta/Möbius implementation and capped-count retirement against full exhaustive option-union updates at every prefix: all 15^4=50,625 ordered four-factor nonempty option families on two labels (202,500 prefixes), 1,400 randomized sequences on 0..8 labels (21,677 prefixes), plus eight explicit p^2-retention-cap examples (276 prefixes). Total 224,453 prefix comparisons; 89,519 retired arrivals; zero discrepancies. The tests verified saturation closure itself at each prefix. (c) 62 sparse-window parameter families D=4..16, k=1..5 subject to D>k, 21,747 sorted-basis matching checks, zero discrepancies. The tests use exact small rank tables and explicit options, not the actual charged exchange-graph implementation, full QBF parser, unrestricted gate enumeration or RAM runtime benchmark. They do not prove asymptotic separation.

Core reproducible retirement test:
```python
def subs(mask):
    s=mask
    while True:
        yield s
        if not s: break
        s=(s-1)&mask

def union_update(f,g,p):
    a,b=f[:],g[:]
    for j in range(p):
        for s in range(1<<p):
            if s&(1<<j):
                a[s]+=a[s^(1<<j)]
                b[s]+=b[s^(1<<j)]
    a=[x*y for x,y in zip(a,b)]
    for j in range(p):
        for s in range(1<<p):
            if s&(1<<j): a[s]-=a[s^(1<<j)]
    assert min(a)>=0
    return [int(x>0) for x in a]

def check(p,options):
    R=[1]+[0]*((1<<p)-1); exact={0}; n=[0]*p; retained=0
    for O in options:
        P=0
        for x in O: P|=x
        F={s for x in O for s in subs(x)}
        exact={a|b for a in exact for b in F}
        if any(P>>j&1 and n[j]<p for j in range(p)):
            retained+=1
            R=union_update(R,[int(s in F) for s in range(1<<p)],p)
            for j in range(p):
                if P>>j&1: n[j]=min(p,n[j]+1)
        assert {s for s,x in enumerate(R) if x}==exact
        for j in range(p):
            if n[j]==p: assert all(not x or R[s|1<<j] for s,x in enumerate(R))
    assert retained<=p*p
```
Finite tests used the implementation shown.

## 6. Literature and next smallest target

Primary sources checked: Edmonds and Fulkerson, Transversals and Matroid Partition (1965), theorem/proof 1c, PDF p.5 visually inspected https://nvlpubs.nist.gov/nistpubs/jres/69B/jresv69Bn3p147_A1b.pdf ; Terao, Faster Matroid Partition Algorithms (ICALP 2023), Lemmas 10-11 and Algorithm 1, PDF p.9 inspected https://drops.dagstuhl.de/storage/00lipics/lipics-vol261-icalp2023/LIPIcs.ICALP.2023.104/LIPIcs.ICALP.2023.104.pdf ; FLMV Time-Space Lower Bounds for Satisfiability, Cor.7.12 PDF p.27 inspected (use proof, not printed antecedent typo in Thm7.11) https://lance.fortnow.com/papers/files/tst.pdf ; MMW STOC 2019 Thm4.1 PDF p.8 inspected https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf ; Bjorklund et al. Fourier Meets Mobius (STOC 2007), related fast finite set convolution https://arxiv.org/abs/cs/0611101 (our OR convolution is the simpler union transform, proved directly). Classical BGS https://doi.org/10.1137/0204037 ; Razborov-Rudich https://eccc.weizmann.ac.il/report/1994/010/ ; Aaronson-Wigderson https://eccc.weizmann.ac.il/report/2008/005/ .

Next smallest target: a paid source-authenticated transformation that either exposes a checked bounded-simplification dual or solves the many-class residual via a different exact compressed state, with all private witnesses and original M preserved. U1934 shows constant pair representatives fail for general rank-four matroids; our explicit sparse-window family shows even source-local small-support rank-one cores can have arbitrarily many classes. Seek a general *source-specific* class/cover compression, or another genuine all-input fractional-child contract; do not assume binary representability or automatic class admission. No new unconditional unrestricted resource lower bound or P versus NP separation.