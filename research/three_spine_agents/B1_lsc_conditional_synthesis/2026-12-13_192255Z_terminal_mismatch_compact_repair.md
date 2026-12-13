# B1: Terminal-mismatch compact repair hardness and raw-stream separation
UTC identifier 2026-12-13 19:22:55. P versus NP OPEN. Unconditional scoped complexity classification, compact-scale resource exclusion and explicit negative-prefix-cover counterfamily; not a general raw-stream lower bound.

## 1. Intake and target
Read AGENTS.md, current README (relevant sections), retrieved unconditional.txt and inspected relevant entries/latest tail through U2249. Opened originals U1895, U1916, U2004, U2143, U2236, U2234, U2237, U2249 and U1881/82. Checked j15marti/pnp README and research/coordination/CURRENT_HANDOFF.md (M49-RCC: restricted cache/raw probe frontier, not a general decision bound). Targeted review, not archive-wide recertification. U2236 asks for a time-sensitive distinction between paid semantic-event implementation and short free oracle access. This report attacks precisely the single terminal mismatch HIT primitive. U2249 groups infeasible dyadic prefixes; the construction also gives a family where no proper prefix is infeasible. U1882 already gives constant-rate FIFO simulation with polynomial tail, so I did not register a restatement.
- U1916 https://github.com/j15marti/pvsnp/blob/dd24f9330ec6981a7878d23dd7f0f3840cffb529/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_002026Z_global_anchor_minimum_prefix.md
- U1895 https://github.com/j15marti/pvsnp/blob/fa38b9be907c8bbef654ac950b7aff0b001c9f68/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-12_232426Z_certified_smallness_stratified_median.md
- U2004 https://github.com/j15marti/pvsnp/blob/4c7b385633c65b5622ec9692fd6c8655e27690b2/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_041939Z_dyadic_cofactor_dictionary_templates.md
- U2143 https://github.com/j15marti/pvsnp/blob/17cb3f6896671035be5f272fa3215396507b4288/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_121832Z_signed_prefix_bank_immutable_bootstrap.md
- U2236 https://github.com/j15marti/pvsnp/blob/535a448e48b92011d1498a027ee8b772ff81edef/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_182919Z_witnessed_interval_seed_acquisition.md
- U2249 https://github.com/j15marti/pvsnp/blob/540c5e8fe9f7fd04df7857048bd5e8e23c0122ae/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_192319Z_dyadic_negative_prefix_cover.md
- U1881/82 https://github.com/j15marti/pvsnp/blob/b496f63e3ec6d0f5af601ed2c9527a533383f6dcb034a52711456f222/research/three_spine_agents/C5_lsc_proof_integration/2026-12-12_195644Z_arity_and_real_time_frontier.md (see current branch path if historical link unavailable).
Primary literature: MMW STOC 2019 https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf PDF indices 7,8 visually checked, including Stream-Merge and Thms 1.2,1.3,4.1; FLMV https://lance.fortnow.com/papers/files/tst.pdf indices 1,3 (Thm 1.1 and model); Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf index 20 (Thms 5.1,5.2); Chen et al. https://arxiv.org/abs/1911.08297 locality abstract (publisher DOI inaccessible). Goldberg, Juvekar, Kabanets https://eccc.weizmann.ac.il/report/2026/091/ abstract and definition: their conditional range-generated implicit gap MCSP is not the exact ordinary cap-n terminal edit problem here. No cryptographic or proof-complexity premise used. No priority claim for classical coNP-hardness of circuit equivalence/minimization or the U2143 gate-count lemma.

## 2. Terminal-mismatch compact repair theorem (unconditional)
Fix n>=2, N=2^n, ordinary binary AND/OR, unary NOT, free constants and primary inputs, arbitrary fanout, every gate counted, topological padded code of physical width L=Theta(n log(n+2)) including input count, size, all gate and output indices and padding. Define TERMREPAIR(P) for every syntactically valid cap-n circuit P with P(1^n)=0 to be 1 iff there exists a legal cap-n D with D(x)=P(x) for all x<1^n and D(1^n)=1. Reject malformed descriptors. This is exactly U2129/U1916 HIT at the final address with a genuine previously feasible prefix; general HIT additionally accepts arbitrary mismatch index and bit. The first existential circuit is O(L) bits; one universal address of n bits checks the entire ordinary equality except the last bit. Syntax/evaluation polynomial in L. Hence TERMREPAIR in Sigma2P.

For an explicit ordinary circuit F on m inputs with g gates, choose n>=max(m+2,g+3), e.g. n=2(m+g+4). Use two most significant guard bits z1,z2, m low bits x and n-m-2 unused padding bits y. Construct
  P_F(z,y,x) = F(x) AND NOT(z1 OR z2).
It has at most g+3 gates <=n and P_F(1^n)=0. The sole function D_F allowed by TERMREPAIR is
  D_F(z,y,x) = P_F(z,y,x) OR [ (z,y,x)=1^n ].
We need not construct D_F within the cap: the expression defines the unique required table. P_F's code is constructed uniformly, without evaluating SAT, and its own prefix is genuine and feasible. The input stream for the semantic argument is the complete table of D_F, never a fabricated unrelated prefix.

Claim: TERMREPAIR(P_F)=1 iff F is UNSAT.
If F is identically zero, D_F is the singleton at 1^n, computed by the n-1 binary AND chain. Its exact minimum size is n-1 because every variable is essential. For every F, all n variables of D_F are essential: D_F(1^n)=1 and all n Hamming neighbors are zero because at least one guard bit remains 1 and none is the terminal assignment. If F has a satisfying x, holding z2=0 and y arbitrary, changing z1 from 0 to 1 changes D_F from 1 to 0. At the terminal assignment, changing z1 from 0 to 1 changes 0 to 1. Thus D_F is nonunate in z1. By the U2143 cone-count lemma (proof next paragraph), no cap-n circuit computes an n-essential nonunate function. Hence D_F has complexity >n, proving both signs.

Proof of cone-count lemma, including constants/fanout: prune gates not on a path to the output, keep all distinct used source vertices (including constants if any), and count directed edges with multiplicity in the connected output cone. If there are b binary gates, u unary gates and n essential inputs, the cone contains at least n+b+u vertices and exactly 2b+u edges. Connectivity gives b>=n-1. If the function is nonmonotone, u>=1; with total cap n, b=n-1 and u=1 are then forced. Edge equality means there are no additional source vertices, and every non-output vertex has exactly one outgoing edge within the cone (each must have at least one). Thus the cone is a read-once AND/OR/NOT tree, unate by pushing negations to leaves. If u=0 the function is monotone. Both alternatives contradict nonunateness. This reasoning depends on the actual counted basis and does not extend to arbitrary oracle gates or XOR at unit cost.

Corollary (unconditional equivalence, not a separation): TERMREPAIR is coNP-hard under uniform deterministic many-one reductions; its recognizable canonical-template slice is coNP-complete, since the exact template parsing followed by checking F identically zero is in coNP. The template slice can be tagged by explicit fixed arity and padding conventions and uniquely parsed from the topological circuit slots; do not claim the entire TERMREPAIR is in coNP or Sigma2-complete. General HIT is at least as hard. If a uniform ordinary polynomial-time decision routine exists on every legal compact TERMREPAIR descriptor, Circuit-UNSAT is in P and hence P=NP. Conversely, MARKED CONTRADICTION ASSUMPTION P=NP: fixed Sigma2 collapses to P, so a single uniform polynomial-time algorithm exists for TERMREPAIR, and for general HIT. END ASSUMPTION. This is an equivalence of open statements, not a proof of either. The restricted YES/NO family has an additive two-gate gap around cap n (YES n-1, NO >=n+1), not a multiplicative gap theorem.

## 3. Compact-scale transfer and actual streaming boundary
Use fixed-field indexed 3CNF as explicit robust SAT source of physical size M, with m variables and c clauses (m<=M; unused padding variables can be avoided or bounded by encoding). Uniformly compile each clause into a fixed six-gate record: three literal gates (NOT for negative, AND of a wire with itself for positive), two OR gates, one AND gate to accumulate the previous clause value (first starts at constant one). Append the three guard gates. Empty clause list handled separately. Choose n=2(m+6c+4), padded P code length ell=O(M log(M+2)); legal variable and gate wire indices translate by fixed offsets. No source-dependent advice. Each output bit can be generated in polylog(M) time and O(polylog M) bits from the explicit source length/header and the indexed original clause field; padded slots are fixed zeros. The full construction if materialized costs soft-O(M), not zero; for a read-only random-access simulation do not materialize it: each requested descriptor bit is computed on demand, including all address translation, metadata, original reads and wire indices. Robust SAT reduction locality is the standard FLMV/Williams Thm 5.2 statement; using fixed-field width-three clause encoding preserves it by the local compilation just described. If the solver accepts both signs, complement its single result to solve SAT.

Consequently the established Williams Thm 5.1 k=1 subpower-space SAT bound transfers to TERMREPAIR on the COMPACT physical scale ell: for any fixed 1<=a<2cos(pi/7), there is no uniform deterministic exact solver with simultaneous O(ell^a) time and ell^{o(1)} space in the bit-indexed random-access model or a standard O(log ell)-bit word RAM with polylog simulation overhead. Strict slack absorbs the local simulation overhead and quasilinear length. FLMV Thm 1.1 likewise transfers with a strictly smaller positive-space exponent than its d for a strictly larger time exponent c<phi. This does NOT claim the exponent bound for the streaming RAM's Theta(n)-bit words when treated as words on ell=Theta(n log n)-bit compact inputs; those words can be much larger than log ell and simulation must be charged. No new SAT lower bound is claimed.

The actual min-prefix semantic predictor is forced on this family just before the last bit: the only possible complete functions are P_F and D_F. If F SAT, D_F infeasible, so all legal surviving codes compute P_F. If F UNSAT, P_F is constant zero and the minimum size is zero while D_F has n-1 gates. Therefore every minimum-size predictor computes P_F in both cases and its prediction at the terminal address is zero. The observed final bit 1 is a genuine mismatch. However the constructed P_F code need not be the particular minimum or canonical code selected by the actual algorithm. We have not computed that code for free, nor any complete internal state. A general streaming implementation can retain additional evidence from all previous bits.

Indeed there is an unconditional O(N)-time, O(n)-bit exact decision/minimum-output algorithm on this promised raw family, and even a sound all-input partial filter: require the terminal bit 1, all bits between the first quarter and terminal bit zero, and allow any first-quarter labels. If these checks fail, return UNKNOWN, not NO. If they pass and the first quarter is all zero, output the n-1 AND chain. Otherwise a first-quarter one provides the decreasing z1 edge, while the terminal singleton provides increasing edge and essentiality as above, so NO. No source circuit or SAT computation is required. Charge every raw bit, counter and output. This provides a strict counterexample to transferring local oracle hardness to full-stream complexity even when the last mismatch is forced by actual minimum-prefix semantics. Constructing or verifying the actual stream from F costs N=2^n raw labels, exponentially larger than M in the reduction; no original-scale contradiction with hierarchy or LSC upper bound.

## 4. Terminal-dead prefix-cover counterfamily
For n>=3 take m=n-2 with no padding and F_S = OR_{j in S} x_j for every nonempty subset S of [m]. Its g=|S|-1 gates plus three guard gates are <=n. D_{F_S} is genuine cap-n NO by Section 2, and every proper prefix (including the length N-1 prefix) is feasible via P_{F_S}. All N/4-1 tables are distinct, since their first-quarter disjunctions are distinct. Hence every sound negative lexicographic prefix cylinder covering any of them must specify the complete table. Even optimal U2249 dyadic signed cover needs >=N/4-1 distinct groups at this same arity/cap: no earlier dyadic or arbitrary prefix suffices. This strengthens the terminal-position feature of the earlier U2143 doubleton counterfamily. It says nothing about the resource cost of a different shared proof (the raw filter above succeeds), whether a real QBF2 controller emits them, or whether they are dense at the actual parent scale. In particular at arity n the width O(n log n) is tiny relative to N; do not infer the U2249 dense mass hypothesis fails without a specified source trajectory. The counterfamily is not another arbitrary conjectured hard distribution.

One guard bit does not suffice for this proof: for constant F=1, P=NOT z and D=NOT z OR AND(other n-1 inputs) is unate, uses n gates for n>=2, and remains feasible after the final edit. Two guards ensure every Hamming neighbor of the singleton is outside P's support. The single mismatch test does not apply to arbitrary basis. No claim of lower bound from the number of version-space states.

## 5. Conditional all-input LSC audit
U1895's certified smallness uses finite isolating hash banks on tuple powers to get a 1.05 approximate count upper guarantee using a fixed Sigma3 predicate, not exact #SAT. Adjacent false/true endpoints bound M between u and 1.05u; testing both side populations against floor(.6u) admits a true median and gives side <=.63M. Membership is coNP on authentic (P,i,b) from actual first mismatch, semantic order is (table, padded code), and comparisons have explicit earliest-disagreement witnesses. U1916's global anchor over all viable codes and closest minimum-stratum neighbor (predecessor if present otherwise successor) gives O(L+n) selections: when the anchor dies all survivors are on one strict selection-epoch side; when it survives at most two neighbor mismatches kill the current minimum stratum, whose index never decreases. At EOF recover a canonical minimum with exact code-prefix decisions, or permanently reject upon exact empty set. This includes genuine NO tables and all finite cases. U2236 independently reduces online oracle to Sigma2 using a physically acquired good bank in FP^Sigma4; original deterministic Sigma3 route avoids bank acquisition and suffices here. U2004's dyadic dictionary is a valid scoped fast path only; no universal bounded cofactor dictionary assumed.

Use w=Theta(n) >=n+1-bit words, shifts, Boolean ops, indexed words, addition. Choose aligned B=2^floor(log2 n) lanes, precompute low input masks and broadcast high bits. O(n) word operations per block, O(1) actual bit compare, at most N/B+O(L+n) blocks including restarts, hence O(N+poly(n)) external ordinary word work. O(L^2) tagged fixed Sigma3 calls of O(L) raw bits by U1916; all internal verifier witnesses polynomial in raw descriptor length but not free ordinary execution. MARKED CONTRADICTION ASSUMPTION P=NP: fix one actual ordinary deterministic polynomial algorithm for that tagged language BEFORE varying n. Query construction, actual evaluation, failed searches, initialization, output and simulation contribute additive poly(n) work and space; therefore one uniform ordinary exact word RAM has total O(N), poly(n) writable bits and poly(n) worst-case update time, minimum final output or NO. END ASSUMPTION. MMW Thms 1.2/1.3 already give polynomial-update magnification, Thm 4.1 linear total time with a multibit function oracle; sparse updates are needed for paid linear total time. U1882's fixed-rate with polynomial postamble also remains valid. No stronger latency exclusion proved.

Sufficient direct target is still: no one uniform exact ordinary deterministic one-pass bounded-word RAM deciding all complete cap-n tables in simultaneous O(N) total time and polylog(N) writable bits (any fixed exponent). A superpolynomial lower bound for arbitrary compact TERMREPAIR is now exactly equivalent to separation, but proving a fixed exponent bound there is insufficient: only polynomially many compact calls occur and even a high fixed exponent remains additive polylog(N). The terminal mismatch construction isolates why local predicate hardness is not yet the weaker all-input streaming lower bound.

## 6. Executed exact controls
Enumerate reachable ordinary functions with at most n gates for n=1..4, using states that are sets of available truth-table values (initial constants and input wires; add each NOT or pairwise AND/OR). Removing repeated values is safe for reachability because replace all uses by the earlier wire. Stop after n additions. Counts: 4,14,84,886; all 988 reachable tables satisfy full-essential implies unate. All 22 terminal-edit gadget tables with n=2..4,m=n-2 exhaustively matched feasibility iff F=0 (for arbitrary truth tables F in this small check, predecessor gate legality not required; the theorem separately enforces g+3<=n). For n=2..9 and 0<=m<=min(3,n-2), all 1420 arbitrary F tables checked for exact single edit, terminal neighbors, both z1 edge signs iff F nonzero. 502 distinct OR-subset terminal-dead tables across n=3..10 checked for exact distinctness, legal gate count and shared predecessor prefix. One-guard feasible counterexample checked in cap-4 enumeration. Zero discrepancies. Tests are semantic controls, not asymptotic computation or formal certification.

Reproduction core (Python, bit position = integer assignment):
```python
from itertools import combinations
def cap(n):
    N=1<<n; full=(1<<N)-1
    base=tuple(sorted({0,full,*[sum(((x>>j)&1)<<x for x in range(N)) for j in range(n)]}))
    states={base}; reachable=set(base)
    for t in range(1,n+1):
        nxt=set()
        for vals in states:
            new={full^a for a in vals}
            for a,b in combinations(vals,2): new.update((a&b,a|b))
            new.difference_update(vals); reachable.update(new)
            if t<n:
                for v in new: nxt.add(tuple(sorted((*vals,v))))
        states=nxt
    return reachable
def signs(tt,n,j):
    return {((tt>>x)&1,(tt>>(x|(1<<j)))&1)
            for x in range(1<<n) if not x&(1<<j)}
def gadget(f,m,n):
    P=sum(((f>>(x&((1<<m)-1)))&1)<<x
          for x in range(1<<n) if not (x&(3<<(n-2))))
    return P,P|(1<<((1<<n)-1))
for n in range(1,5):
    reach=cap(n)
    for tt in reach:
        ss=[signs(tt,n,j) for j in range(n)]
        assert not (all((0,1) in s or (1,0) in s for s in ss)
                    and any((0,1) in s and (1,0) in s for s in ss))
    if n>=2:
        for f in range(1<<(1<<(n-2))):
            assert (gadget(f,n-2,n)[1] in reach)==(f==0)
for n in range(2,10):
    for m in range(min(3,n-2)+1):
        for f in range(1<<(1<<m)):
            P,D=gadget(f,m,n)
            assert P^D==1<<((1<<n)-1)
            assert all((0,1) in signs(D,n,j) for j in range(n))
            assert ((1,0) in signs(D,n,n-2))==bool(f)
for n in range(3,11):
    m=n-2; out=set()
    for S in range(1,1<<m):
        f=sum(1<<x for x in range(1<<m) if x&S)
        P,D=gadget(f,m,n); out.add(D)
        assert S.bit_count()-1+3<=n
        assert D&((1<<((1<<n)-1))-1)==P
    assert len(out)==(1<<m)-1
```

## 7. Barrier audit, failed transfer, next smallest target
Relativization: the structural lemma depends on counted ordinary gate fanin and unateness; adding oracle gates can defeat it. This does not establish a nonrelativizing separation or bypass any barrier. Natural proofs: a simple structural sufficient property for nonmembership of one small circuit class is not a constructive large useful property against all polynomial circuits; no cryptographic hardness used. Algebrization: no algebraic oracle simulation or general transfer established. Locality: short-oracle streaming upper bounds from MMW and U1916/U2236 are compatible with this compact coNP-hardness and lower bound; the reduction's supplied circuit is a whole compact input, not an independently specified locally computable query to the actual state of every streaming algorithm. We do not exclude free PH gates using a technique that ignores their implementation. State authentication is semantic only; no assumption of efficient minimum predecessor acquisition or arbitrary source access. The raw-stream counterexample refutes treating compact hardness as decision-essential after actual observation.

Proved: terminal mismatch compact coNP-hardness and canonical slice classification, compact resource exclusion in matched model, forced terminal semantic mismatch, terminal-dead prefix cover family and cheap raw partial filter. No proof of P!=NP or P=NP. The remaining exact target is a resource-preserving all-input lower bound for complete raw cap-n decision, or a source-scale acquisition of an all-input controller meeting already excluded CAS moments. To pursue the direct route, require a reduction whose hard compact computation cannot be bypassed by a small statistic collected from the actual raw prefix, with source generation and actual-state acquisition charged. U2249 cover mass and number of hard compact descriptors alone are not sufficient. No automatic acquisition, all-input coverage, or new CAS numerical forbidden region.
