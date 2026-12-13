# B3: Dyadic negative-prefix cover for genuine complete-stream controllers
UTC run identifier 2026-12-13 19:23:19. P versus NP OPEN. Unconditional implication under a specified controller contract, not an acquired controller or unrestricted lower bound.

## 1. Intake and load-bearing target
Read AGENTS.md, retrieved README and unconditional.txt (targeted entries and tail through U2248), reviewed U2007/08, U2010, U2129, U2221, U2235, U2236 and latest relevant B4 U2237. Checked pnp README and CURRENT_HANDOFF (M49-RCC raw cache, not an ordinary MCSP lower bound). U2237 already eliminates repeated identical tables across caps. Its remaining distinct-hard-table population can still consist of many different completions of the SAME infeasible prefix. Attack that precise coverage condition; unlike an arbitrary partial-mask reduction, all actual input streams remain complete.
- U2007/08: https://github.com/j15marti/pvsnp/blob/f573fca3e9f72764b3cb44a2e2ee45872121d978/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_042759Z_mergeable_mask_state_and_parity.md
- U2010: https://github.com/j15marti/pvsnp/blob/6f0b03f81c68c934a578c076a2d814753c08e50f/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-13_042947Z_certificate_defect_aggregate_quotient.md
- U2129: https://github.com/j15marti/pvsnp/blob/d277a75cf1138bb985515e5178d8c1a2dd71fd5a/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_111826Z_signed_dead_prefix_recursive_bootstrap.md
- U2221: https://github.com/j15marti/pvsnp/blob/70db606db0497130e27c0e1893282ba78534861c/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_172421Z_no_only_volume_density.md
- U2235: https://github.com/j15marti/pvsnp/blob/28c5f931f55dce68bc9768466d87da83b2a03eb8/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_183111Z_semantic_cap_density_normalization.md
- U2236: https://github.com/j15marti/pvsnp/blob/535a448e48b92011d1498a027ee8b772ff81edef/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_182919Z_witnessed_interval_seed_acquisition.md
- U2237: https://github.com/j15marti/pvsnp/blob/daa54b80dbc742300f3723331d1e1b0c0c36c833/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-13_183456Z_distinct_semantic_density_dictionary.md
- pnp: https://github.com/j15marti/pnp/blob/main/research/coordination/CURRENT_HANDOFF.md

Primary literature visually checked: MMW STOC 2019 https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf PDF index 7 (Stream-Merge, Theorems 1.2/4.1), FLMV https://lance.fortnow.com/papers/files/tst.pdf index 4 (proof of opposite-polarity Thm 2.1), Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf index 20 (Thm 5.2 robust local completeness); Chen et al https://doi.org/10.4230/LIPIcs.ITCS.2020.70 publisher abstract. No priority claim for elementary cap monotonicity, prefix inconsistency, polynomial root bounds or checkpointing. Targeted review rather than whole archive recertification.

## 2. Dyadic signed-cover theorem (unconditional implication)
Retain exactly U2237's one fixed uniform deterministic exact all-input robust existential-first QBF2 controller G with only genuine ordinary complete MCSP DECISION services, arbitrary addressed order, nonrestartability, adaptive concurrency, every label emitted once, complete protocol; AND/OR binary, NOT unary, constants and input wires free, all gates counted. On physical node size m all-input native time m^(p+o(1)), fixed p>=1, all-input physical padded compiler envelope m^(delta+o(1)), fixed delta<1. On genuine FALSE inputs only native time m^(t+o(1)), native writable bits m^(s+o(1)), simultaneous handles m^(kappa+o(1)), t>=1. Same robust bit-local encoding and logarithmic-word RAM model with polylog overhead. All work and physical input, source, wire, response and output lengths charged. All resource premises apply also to genuine smaller compiled children.

Fix A>p/(1-delta), beta>0, theta>t-1. For actual occurrence i, h_i=min(g_i,CC(f_i)), W_i=1+n_i+h_i, N_i=2^n_i, B=floor(m^beta), heavy iff h_i>B. For heavy YES occurrences group by full (n,f), choose W_f=1+n+CC(f). For EACH heavy NO occurrence choose any dyadic length K in {1,2,4,...,N_i} for which its actual initial K labels in lexicographic address order admit no cap-g_i ordinary circuit. At least K=N_i works. Group these NO occurrences by (n,K,prefix_K(f)). Each group has weight W=1+n+max assigned g_i and N=2^n. A group is dense iff N<W*m^theta. Define D_cover(m,x) as the MINIMUM over all eligible NO assignments of the sum of dense group weights, counting YES and NO groups separately. This is a mathematical trajectory measure, not a computable oracle or an assumed acquired assignment.

If all sufficiently large genuine FALSE sources have D_cover<=m^(q0+o(1)), q0<1, then the specified controller is unconditionally excluded whenever
 E=max((t+A*beta+max(s,kappa+beta))/2, q0, t-theta)<1.
More precisely the construction gives a uniform ordinary Sigma2 FALSE verifier of branch exponent arbitrarily close above E. Taking every NO K=N gives U2237's dense distinct mass up to a factor of two (YES and NO weights each at most its original group max; if newly sparse, only cheaper). Thus this is a genuine weakening. The minimum over assignments is essential: choosing the shortest dyadic prefix may split a single full function across different caps.

### Proof: signed prefix reuse
For a negative group choose an occurrence attaining its maximum g_-. Its actual K-bit prefix is infeasible at g_-. By U2129 let i<K be first infeasible address, and let P be a legal cap-g_- circuit fitting all previous actual labels; b is the genuine label at i. The explicit physical child HIT(P,i,b;g_-) is exists legal D of cap g_- forall x [(x<i => D(x)=P(x)) AND (x=i => D(x)=b)]. It is FALSE. Every occurrence assigned to the group shares the required initial labels, and has cap <=g_-. Thus the SAME immutable record proves each negative answer; the tail beyond i need not be equal. Soundness for any purported occurrence follows directly from its actual labels up to i and cap applicability; the key itself proves nothing. The physical record and compiled child are soft-O(W) by U2129. For positive groups a genuine minimum ordinary circuit and actual gate count verify all emitted labels and certify caps >=its count. No minimality check is needed. These are ordinary complete-query answers; the only partial predicate is the explicit internally compiled HIT child.

### Proof: routing without a per-occurrence map
At each node guess a bounded modulus and base (O(log m) bits). Maintain for each live stream the n+1 modular accumulators H_K=sum_{x<K} f(x)*a^x mod P for dyadic K, including K=N. Each actual addressed emission updates at most O(log m) accumulators in polylog time with modular exponentiation. Extra live memory O(log^2 m) bits per handle. Dictionary keys contain sign, n, K, fingerprint, and sorted record offsets with cap applicability. Positive keys use full-table fingerprint. At close test the n+1 negative keys and the positive full key with binary search, choose an applicable record by fixed priority if any; no hidden map of all occurrences or per-stream future information. Invalid record format, i>=K, or cap mismatch rejects or is not applicable. Selected bodies are evaluated only on separately challenged checks, not every close.

For completeness a single prime in [m^C,2m^C] and base with no collision among unequal occurring same-(n,K) prefixes exist for any fixed sufficiently large C after p is fixed (e.g. C>3p+10): there are at most m^(p+o(1)) streams, O(log m) prefix lengths, at most m^(2p+o(1)) pairs, each difference is a nonzero polynomial of degree <m^(p+o(1)). The root union bound and Bertrand's postulate suffice. Guess the seed; no efficient search for it assumed. Every genuine heavy occurrence routes to at least its assigned record, and any applicable record on a collision-free path has correct sign. For soundness no collision-freeness test is assumed or needed: U2237's paired emission/close challenges verify the actual selected record against every required actual label, same opening ordinal and header. A malicious collision merely routes to a possibly wrong record which cannot survive all checks. All protocol, field, address and dictionary work charged. Use a valid bounded positive modulus for soundness; primality only needed for the completeness existence argument.

### Proof: light fallback, checkpoints, recursion
Keep U2221's fixed ordinary polynomial evaluator R obtained by exact buffered block merge and strict fractional physical child shrink, exponent A0 in (p/(1-delta),A); ordinary time and buffers fully paid, no strict coarse space requirement. U2235/U2237 guarded truncation at min(g,B) returns YES if reduced cap feasible, NO only when g<=B and infeasible, otherwise FAIL. Its nonfailure signs are exact and every actual light occurrence succeeds. Only nonrouted streams reserve this evaluation work in the augmented clock (independent of later chosen crossing bank); any actual nonrouted occurrence on a good trajectory is light. Reserve soft-O(N*(B+n+2)^A) ticks, pending handle live. Buffers, sort, construction, queries, cleanup, failures charged. An omitted nonrouted occurrence must be wholly contained within the selected interval, including reserved ticks, and evaluated exactly using its actual complete buffered table; crossing occurrences have short immutable records. For selected replay, buffer actual observations of contained candidate streams as needed, at most the paid selected interval volume. No full buffers replicated in native checkpoints.

Let a=t+A beta, sigma=max(s,kappa), b=max(s,kappa+beta), z=(a+b)/2 with arbitrarily small rational slack. Augmented FALSE time m^(a+o(1)), native state m^(sigma+o(1)) including all accumulators. U2206/U2237 common-phase averaging gives light crossing bank <=m^(a+kappa+beta-z+o(1)); checkpoints cost m^(a-z+sigma+o(1)). Sparse signed groups can be charged to one distinct actual representative occurrence per group (choose max cap for NO), since these occurrences form a partition; sum sparse W<=m^(t-theta+o(1)). Dense weight bounded by D_cover. Physical code, key, metadata, offsets and children are paid with polylog overhead. Thus total immediate record/child mass exponent <=max(q0,t-theta,a+kappa+beta-z,0)<=E. Individual child length shrinks strictly. For fixed e in (E,1), recursive tree mass H(m)<=m^(E+o(1))+sum_j H(m_j), with sum m_j<=m^(E+o(1)); sum m_j^e<=sum m_j for integer positive lengths. Strong induction yields H(m)=O(m^e), finite exact bases absorbed.

As U2237, one existential block supplies the entire immutable tree, checkpoints, records, seed, physical child sources. Universal block selects a node, structural/child construction check, native interval or paired actual emission/close from one or two intervals. Check full endpoints and exact opening ordinal/header; recompute lookup at actual close; compare every actual required label with the same selected code. All these checks cost m^(e+o(1)) including writing the tape, local buffers and replay, actual compilation and bounded malformed attempts. No replacement record after challenge; no arbitrary-source pointer. Every semantic child is FALSE, so only genuine FALSE nodes require strict resource completeness. Soundness by strong length induction and the first incorrect delivered reply on the concatenated checked path: previous replies genuine, thus actual emitted labels genuine; exact fallback or cap applicability and all selected label checks imply the next reply is correct. Contradiction. G's final claimed FALSE therefore sound. Complement gives ordinary Pi2 TRUE, robust existential-first local quasilinear reduction (Williams 5.2 / FLMV) implies Sigma2TIME[n] subset Pi2TIME[o(n)], excluded by FLMV Thm 2.1. QED. No deterministic time-space theorem applied to an alternating verifier.

## 3. Strict improvement and explicit schedule counterexamples
Let N=2^n, m=N^2, g=floor(N/(100 n)). For large n, topological ordinary circuit count (g+1)(n+g+2)[3(n+g+2)^2]^g has log2 less than N/4, so an arbitrary physically supplied (n-1)-variable N/2-bit table H with CC(H)>g exists. Use one raw source containing H. Emit floor(m^.6) different full n-variable tables, all share H on first N/2 addresses; on the second half encode the occurrence ordinal in 2n fixed bits and put zero elsewhere. All NO at cap g by restriction of first variable to 0 (free constants); all distinct. Emission work soft-O(m^1.1), O(log m) bits, one handle. U2237 distinct dense mass m^(1.1-o(1)); dyadic cover using K=N/2 has one record, weight m^(.5+o(1)). For p=2,delta=.8,A=10.1,t=1.4,s=kappa=.5,beta=.005,theta=.45,q0=.9, E=.97775. The new sufficient exclusion is strict for this calibration, unlike U2237's mass premise. This schedule is NOT an actual correct all-input QBF2 controller.

Automatic dyadic coverage is false too. Supply a hard (n-2)-variable N/4-bit H with CC(H)>g, which exists by the same counting bound for large n. Put it on addresses N/4 through N/2-1. On first N/4 addresses encode the ordinal in the first 2n bits and zero elsewhere, remaining half zero. Each first-quarter table is feasible at cap g: a sum of <=2n equality minterms uses O(n^2) gates, much less than g. Every negative dyadic prefix must therefore be >=N/2; it includes all ordinal tags, hence no two different occurrences can share any (n,K,prefix) key. Full tables are NO by restriction to the hard quarter. Thus every eligible assignment still has mass m^(1.1-o(1)) at the same native budget. This refutes automatic coverage from volume/concurrency and distinctness alone, not the controller itself. A hard common nonprefix block can be addressed by other methods; it is not covered by this fixed prefix theorem.

For a hypothetical controller with strict t+max(s,kappa)<2, choose A first, beta small and theta>t-1. Necessarily arbitrarily large genuine FALSE paths have minimum dense cover m^(1-o(1)). At a scale bin of weight m^(gamma+o(1)), either many distinct YES functions or many distinct infeasible negative prefixes survive even optimal dyadic assignment: >=m^(1-gamma-o(1)) keys with gamma in [beta,delta]. Every such negative prefix has no cap m^(gamma-o(1)) completion (choose its max-cap representative). Its dyadic length K>=m^(gamma-o(1)) since a DNF for K labels uses O(nK) gates. This is conditional diversity of hard prefix requirements, not a lower bound for unrestricted computation or proof of distinct decision-essential sources.

## 4. Executed finite audit
Python exact reachable-wire-set enumeration up to 3 gates, n=1,2,3, yielded 4,14,84 feasible functions respectively. Exhaustively checked every negative table, cap 0..3, eligible dyadic K and possible replacement full table: 340676 record/table comparisons, zero discrepancies. 34958 comparisons with feasible replacement tables rejected by actual prefix checking (hostile collision controls). Random seed 2250, 1000 families of 5..80 occurrences with mixed caps and arities 1..3: 18726 genuine negative occurrences, all correctly authenticated via their shared max-cap shortest-prefix record. Total full-function weight 71780 versus shortest-prefix weight 60947 across sampled families. The shortest-prefix choice need not dominate for each family; theorem uses min over assignments. No controller implemented.

Reproduction:
```python
from collections import defaultdict
import random
def cc(n,kmax):
    N=1<<n; mask=(1<<N)-1
    inp=[sum(((x>>(n-1-j))&1)<<x for x in range(N)) for j in range(n)]
    base=frozenset([0,mask,*inp]); states={base}; dist={x:0 for x in base}
    for k in range(1,kmax+1):
        nxt=set()
        for s in states:
            vals={mask^a for a in s}|{a&b for a in s for b in s}|{a|b for a in s for b in s}
            for a in vals-s:
                dist.setdefault(a,k); nxt.add(s|{a})
        states=nxt
    return dist
def pre(f,k): return f&((1<<k)-1)
def fit(C,k,f): return any(pre(c,k)==pre(f,k) for c in C)
def record(C,f,K):
    i=next(i for i in range(K) if not fit(C,i+1,f))
    return next(c for c in C if pre(c,i)==pre(f,i)),i,(f>>i)&1
def auth(f,P,i,b): return pre(f,i)==pre(P,i) and ((f>>i)&1)==b
counts={n:cc(n,3) for n in (1,2,3)}
checks=wrong=0
for n,dist in counts.items():
    N=1<<n
    for g in range(4):
        C=[f for f,k in dist.items() if k<=g]
        for f in range(1<<N):
            if f in C: continue
            for K in (1<<j for j in range(n+1)):
                if fit(C,K,f): continue
                P,i,b=record(C,f,K)
                assert auth(f,P,i,b) and not any(auth(c,P,i,b) for c in C)
                for h in range(1<<N):
                    if pre(f,K)==pre(h,K): assert auth(h,P,i,b)
                    if auth(h,P,i,b):
                        assert all(dist.get(h,4)>g2 for g2 in range(g+1))
                    elif h in C: wrong+=1
                    checks+=1
assert (checks,wrong)==(340676,34958)
rng=random.Random(2250); occ=full=short=0
for _ in range(1000):
    n=rng.choice([1,2,3]); N=1<<n; dist=counts[n]
    pop=[(rng.randrange(1<<N),rng.randrange(4)) for _ in range(rng.randint(5,80))]
    dd={}; pd={}; assignments=[]
    for f,g in pop:
        if dist.get(f,4)<=g: continue
        C=[h for h,k in dist.items() if k<=g]
        K=next(1<<j for j in range(n+1) if not fit(C,1<<j,f))
        key=K,pre(f,K); dd[f]=max(g,dd.get(f,-1))
        if key not in pd or pd[key][0]<g: pd[key]=g,f
        assignments.append((f,g,key))
    for f,g,key in assignments:
        gg,ff=pd[key]; C=[h for h,k in dist.items() if k<=gg]
        assert gg>=g and auth(f,*record(C,ff,key[0]))
    occ+=len(assignments)
    full+=sum(1+n+g for g in dd.values())
    short+=sum(1+n+g for g,f in pd.values())
assert (occ,full,short)==(18726,71780,60947)
```

## 5. Closure and barrier audit
MARKED CONTRADICTION: Assume P=NP, fix all ordinary implementations before scale selection. A collapse-derived exact controller with the stated all-input fractional cap, FALSE-only strict native exponents and sublinear optimal dense cover would contradict the hierarchy. Collapse by itself supplies neither such controller nor cover of raw input labels; no derivation obtained. END MARKED CONTRADICTION. The signed prefix theorem is elementary and can generalize to suitably defined oracle circuits if oracle wires and evaluation are explicitly charged; it does not establish a nonrelativizing acquisition argument. No natural-proofs or algebrization bypass established, and locality of small oracle calls remains relevant to any direct LSC lower bound. U2236's ordinary cap-n linear-time collapse upper bound remains a separate sufficient lower-bound target. No transfer from arbitrary-mask lower bounds U2007/08 or U2010 to complete-table RAM time is claimed. No ETH/SETH, cryptographic hardness, exact counting oracle or free source accesses used.

Next smallest load-bearing target: obtain a source-correct FALSE-efficient all-input controller whose decision-essential queries have a sublinear signed cover, or prove a resource-preserving transfer from a known lower bound to the U2236 cap-n complete-table model. The two explicit schedules show that native time, concurrency, intrinsic complexity and distinctness alone cannot imply the cover. Do not mistake further dictionary formats for an acquisition proof. The chosen dyadic prefix family gives polylog per-label cost; arbitrary all-prefix fingerprints would require additional resources. No unrestricted separation.
