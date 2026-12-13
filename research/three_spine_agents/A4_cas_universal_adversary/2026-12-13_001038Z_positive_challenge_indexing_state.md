# CAS-A4: Positive-only late-challenge indexing and exact retained-state capacity
2026-12-13 00:10:38 UTC iteration identifier. P versus NP OPEN. Scoped unconditional theorem; classical communication argument credited, no priority claim.

## 1. Intake and goal
Read AGENTS.md (256265fc), current README relevant sections (6a91afb4), unconditional.txt relevant entries and tail through U1913; opened U1885/86, U1888, U1893, U1911, U1912/13 and pnp U1063 original. Search for original CAS-8/9 labels returned the reconstructed sources rather than an independent original note; use the task's precise mask and U1885 audit. Targeted inspection, not whole-corpus recertification. The target is adversarial challenge AFTER initialization: can a static universal mask plus small gate-count state make history dispensable? This is a positive-only batch construction, with no invented negative observations.
- U1885/86 https://github.com/j15marti/pvsnp/blob/ec21be8bec4dd4ca3c4d085fee3ae181e00d3a77/research/three_spine_agents/C5_cas_lsc_integration/2026-12-12_225421Z_advice_and_microscopic_query_frontier.md
- U1888 https://github.com/j15marti/pvsnp/blob/210e608d7017537be7824f29885ea8053ab7a199/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-12_225903Z_batched_signed_equality_closure.md
- U1893 https://github.com/j15marti/pvsnp/blob/d1715abcf8515e82b8d10fbb0e0df15da17d331a/research/three_spine_agents/A4_cas_universal_adversary/2026-12-12_231410Z_negative_cube_scenario_ceiling.md
- U1911 https://github.com/j15marti/pvsnp/blob/a60663df33430398b808d97efa876f9b88aa2bba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_000621Z_dual_rail_policy_gate_gap.md
- U1912/13 https://github.com/j15marti/pvsnp/blob/6ce8633fd8d38bd549937fbe5de29d9518b7f336/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_000917Z_rank_one_profile_matching.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

## 2. Positive-only late-challenge indexing theorem (unconditional)
Let m=2^h, h>=1, M=4m+1, k=1, K=M+k, and a dummy universal bit (unused). Use U1885's ordinary AND/OR/NOT all-gate mask, free constants, and U1888's exact batched signed-equality closure formula. Its defining predicate is the following uniform fixed ordinary circuit U_M(d,a,y), independent of the witness and universal bit. Split d=(x,z',p,q,g) with four m-bit vectors and one guard bit g (z' is a description field, NOT the extra mask input z). Set
  U_M(d,a,y) = NOT [ g AND onehot(z') AND (OR_i x_i p_i) AND (OR_j z'_j q_j) ].
Here onehot means exactly one bit is one; a prefix OR and collision flag implement it in O(m) gates. The whole predicate has O(m) gates, encoded length O(M log M) in fixed-width gate layout, generated uniformly. It is a special fixed-mask family allowed by U1885, not an assumed re-encoding of every existing universal QBF interpreter. If a universal interpreter permits a fixed opcode for this family, hold all opcode coordinates fixed on all challenges; the closure preserves them. That embedding is not needed for this theorem.

Initialize with positive challenge descriptions D_f for an arbitrary function f:[m]->[m], indices 0..m-1. First row is all zero. Second row has x=z'=all ones and p=q=g=0. Next h rows, one per bit b of the labels, have x_i=bit_b(f(i)), z'_j=bit_b(j), and p=q=g=0. The actual stream is these descriptions (or full q_d addresses; constant-factor overhead) in this fixed order. All h bit rows are distinct because the right labels exhaust [m]. Across all f the prefix length, r, and all intermediate scalar optima are identical: first K, then K+2m at every subsequent prefix, since g is fixed zero and all data coordinates vary from the second row onward.

The normalized column signatures are literal columns because first row is zero. The varying data columns form exactly m classes, class j containing right coordinate j and all left i with f(i)=j. Every p,q,g coordinate is fixed zero. The signed-equality closure E(D_f) therefore has arbitrary bits v_j, with z'_j=v_j, x_i=v_{f(i)}, p=q=g=0.

After initialization, the adversary supplies a SINGLE positive challenge d_(i,b) with x=z'=0, p=e_i, q_j=bit_b(j), g=1. It depends only on i,b, not on f. The data column classes are unchanged since every new data bit is zero; the newly varying p,q,g columns constitute one independent class, distinct from every data column by the old second row. Thus in the new closure,
  z'_j=v_j, x_i=v_{f(i)}, p=t e_i, q_j=t bit_b(j), g=t
for independent v in {0,1}^m and t in {0,1}. With t=1, U_M is false at some closure point iff v has exactly one 1 at some j, x_i=1, q_j=1, equivalently bit_b(f(i))=1. With t=0, U_M is true. The witness a is unused, so the common-witness quantifier is genuine and does not affect this equivalence.

Since precisely 2m+m/2+2 description coordinates vary, U1888 gives the exact ordinary gate count
  OPT(D_f union {d_(i,b)}) = K+2m+m/2+2 + bit_b(f(i)).
Both possible counts use the actual static mask, the same old baseline, and positive q_d additions only. The fallback circuit always exists; no stop contradiction is inferred. This proof uses the exact batched theorem, not a generic circuit-size estimate. End theorem.

## 3. Retained-state and advice exclusion (unconditional, restricted interface)
Consider a one-pass deterministic algorithm which sees the prefix D_f, then the late challenge; no access to old descriptions after the cut except through its complete charged retained state. All readable logs, output, query banks, mutable external storage, addresses, clock/control information conveying input-dependent information are in the state; write-only outputs cannot be used for recovery. The static mask, arbitrary length-only preprocessing/advice, fixed oracles (even uncomputable), and future input are independent of f. Fixed length and prefix count are public. The algorithm must output the exact final OPT, or its bit relative to the known baseline. Arbitrary preprocessing depending on f is allowed only if its retained output is counted.

If two distinct f have the same state, choose i,b where their bits differ. Both receive the same final challenge, same immutable advice and fixed oracle, so their future behavior is identical and one is wrong. There are m^m=2^(mh) possible functions. Hence the complete state must distinguish that many possibilities: a fixed S-bit state requires S>=mh (variable-length encodings of worst-case length S change at most one bit). This is Theta(M log M), and also Theta(L), where L=(h+3)M is the physical description-stream length including the final query. Previous scalar outputs do not encode f because every one is identical on the prefix. Gate counts have only two adjacent values at the end, yet the exact state is linear in the full stream. A fixed arbitrary oracle does not help: the same state and same suffix induce the same query/reply sequence, regardless of query lengths or time. A persistent oracle with input-dependent private history is a different model and must charge that history.

Bounded-error extension: for uniform f, concatenate its independent h-bit labels as X in {0,1}^(mh). Grant public randomness R independent of X, including fresh suffix coins as needed; let Z be the complete retained S-bit state. Each bit X_(i,b) can be recovered from Z,R and (i,b) with error <=epsilon<1/2 by running the suffix and interpreting the output. Binary Fano/entropy (or its elementary binary-error proof) gives H(X_j|Z,R)<=H_2(epsilon), and subadditivity gives H(X|Z,R)<=mh H_2(epsilon). Thus S>=I(X;Z|R)>=(1-H_2(epsilon))mh. Any input-dependent random-tape pointer is part of state. This bound concerns randomized one-way retained information, not an unrestricted randomized SAT bound.

Tight upper bound on this promised family: reconstruct the h-bit labels of the left coordinates while scanning the bit rows into m h bits, then read the final masks and decode the selected left index and right subset; return the formula. Paid ordinary bounded-word RAM O(L polylog L) time and O(L) writable bits, with no oracle. There is no superlinear time lower bound. If prior input remains read-only random-access, the suffix supplies i,b, and the corresponding left bit of the earlier b-th label row is precisely the final answer bit. To identify b from q, scan its mask and compare with the h known bit masks, or find its first one (at 2^b); charge O(M polylog M) time including suffix scanning and O(log M) scratch. If a full input scan is required, pay O(L polylog L). No materialization of the exponential static mask, no free reference to the old input: the earlier bit is physically read. This all-input-correct-on-promise countercontrol shows exactly why the state floor does not transfer to the ordinary read-only QBF solver. The promised family is taken as such; checking arbitrary malformed prefixes is a separate task.

Same-run cumulative work-memory charge is bounded by T max(1,S) in the bit-state model (polylog overhead for bounded words). A single cut does not imply a lower bound of T*S. If repeated no-op positives are inserted as sequentially consumed records and the suffix position fixed, the injectivity argument holds at each intervening record boundary, but a time-integrated physical CM claim needs actual charged boundary events; no unconditional CM separation claimed. Resets after initialization must either reread the input with costs or preserve the required state; a reset cannot erase both.

## 4. Tests and failed approaches
Executed exact Python audit: all 4 functions for m=2, all 256 for m=4, 96 pseudorandom functions for m=8 (seed 1912), 356 sources, 4360 suffixes, 1,245,248 explicit final signed-closure points and 28,688 prefix closure points. Zero discrepancies; distinct response rows 4/4, 256/256 and 96/96 sampled. The test explicitly derives normalized column classes from the supplied descriptions, enumerates their Boolean assignments, computes U, and checks the varying count; it does not enumerate unrestricted gate circuits. Gate equality is supplied by U1888 proof.

Reproduction:
```python
from itertools import product
from random import Random
def rows_for(f):
    m=len(f); h=m.bit_length()-1
    return [tuple([0]*(4*m+1)),tuple([1]*(2*m)+[0]*(2*m+1))]+[tuple([(j>>b)&1 for j in (*f,*range(m))]+[0]*(2*m+1)) for b in range(h)]
def challenge(m,i,b):
    return tuple([0]*(2*m)+[int(j==i) for j in range(m)]+[(j>>b)&1 for j in range(m)]+[1])
def classes(rows):
    cols=list(zip(*rows)); return sorted(set(cols)-{(0,)*len(rows)}),cols
def bad(d,m):
    x,y,p,q,g=d[:m],d[m:2*m],d[2*m:3*m],d[3*m:4*m],d[-1]
    return bool(g and sum(y)==1 and any(a&b for a,b in zip(x,p)) and any(a&b for a,b in zip(y,q)))
rng=Random(1912); sources=queries=points=prefix_points=0; distinct={}
for m in (2,4,8):
    fs=product(range(m),repeat=m) if m<=4 else [tuple(rng.randrange(m) for _ in range(m)) for _ in range(96)]
    for f in fs:
        sources+=1; rows=rows_for(f); h=m.bit_length()-1
        groups,cols=classes(rows); assert len(groups)==m and sum(any(c) for c in cols)==2*m
        for val in product((0,1),repeat=len(groups)):
            dct=dict(zip(groups,val)); assert not bad(tuple(dct.get(c,0) for c in cols),m); prefix_points+=1
        response=[]
        for i in range(m):
            for b in range(h):
                groups,cols=classes(rows+[challenge(m,i,b)]); assert len(groups)==m+1 and sum(any(c) for c in cols)==2*m+m//2+2
                exists=False
                for val in product((0,1),repeat=len(groups)):
                    dct=dict(zip(groups,val)); exists |= bad(tuple(dct.get(c,0) for c in cols),m); points+=1
                assert exists==bool((f[i]>>b)&1); response.append(int(exists)); queries+=1
        distinct.setdefault(m,set()).add(tuple(response))
assert len(distinct[2])==4 and len(distinct[4])==256
print(sources,queries,points,prefix_points,{m:len(s) for m,s in distinct.items()})
```

Failed designs: (1) using just equality of a query pair gives exact partition indexing but not an independent-bit randomized lower bound; replace by right onehot and bit-subset mask; (2) requiring x also onehot rejects noninjective f, removing the full independent bit family; remove that requirement; (3) checking only added positives rather than the entire E(D) misses the witness point with marker one and nonzero data; the actual closure is necessary. (4) Exact retained state does not force absolute gate growth: U1888 cap K+M+1, plus this family's explicit fallback, permits legitimate stopping. (5) Storing the old mask as length-only advice cannot supply f, but storing the actual input or a paid source-dependent index does.

## 5. Marked contradiction, resource exclusions, and next target
Assume FP=FNP in the standard polynomially balanced verifiable-search sense. Fix a deterministic implementation and finite exponent of each fixed-level PH query BEFORE selecting asymptotic resource parameters. As in U1886 and FLMV Corollary 7.12, an all-input ordinary robust QBF2 compiler with T=M^(1.4+o(1)), S=M^(.5+o(1)) and fully explicit M^o(1)-length fixed-PH queries would give the excluded t+s=1.9 profile after actual query substitution, with all materialization, routing, output, failed work and buffers paid on one machine. This iteration rules out one particular proposed way to obtain sublinear retained advice: discarding the source-dependent positive history while requiring exact adaptive batch optimum under every late challenge. It DOES NOT rule out the read-only source compiler (the explicit reread control is fast), nor derive a low-resource compiler from the collapse assumption. No contradiction obtained. End marked contradiction.

Next smallest target: retain paid bit-local source access and derive a source-authenticated on-demand signed-class index/functional policy that yields smaller explicit QBF2 children on ALL source inputs, with a simultaneous subcritical moment and no global current-scale acquisition call. U1063 multichannel exponents require actual fractional scales; this state result does not supply them. Latest U1911 cheap mode-cone extraction starts after a supplied valid policy; U1912/13 solve checked rank-one matching and show rank-two explicit hardness, not acquisition. U1910 two-sided strategy banks constrain distinct query volume, not source-dependent input history. Spine B remains separately open; no complete MCSP transfer from this partial mask, whose expanded address space is exponential.

Barriers: finite mask structure uses explicit ordinary AND/OR/NOT gate semantics; information cut argument is independent of available fixed oracle computation and relativizes in its stated interface. Adding arbitrary oracle gates changes U1888's gate characterization. No natural-proof useful/large/constructive property for general circuits has been exhibited; no algebrization bypass follows. No cryptographic assumption, ETH/SETH, exact counting collapse, free query or independent minima used.

Primary literature checked: Yao, Some Complexity Questions Related to Distributive Computing, STOC 1979, https://doi.org/10.1145/800135.804414 (classical communication setup); Nayak, Optimal lower bounds for quantum automata and random access codes, FOCS 1999, https://arxiv.org/abs/quant-ph/9904093 (entropy method; classical derivation above is self-contained); Fortnow–Lipton–van Melkebeek–Viglas, Time-Space Lower Bounds for Satisfiability, https://lance.fortnow.com/papers/files/tst.pdf Corollary 7.12, p.27 inspected; Aaronson–Wigderson, https://eccc.weizmann.ac.il/report/2008/005/; Baker–Gill–Solovay https://doi.org/10.1137/0204037; Razborov–Rudich https://eccc.weizmann.ac.il/report/1994/010/. No claim of bibliographic novelty for INDEX or binary entropy.
