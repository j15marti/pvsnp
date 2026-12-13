# CAS-A3: Dual-rail minimum nonlinear counterexample policy gap
2026-12-13 00:06:21 UTC iteration identifier. Scoped unconditional theorem, no priority claim. P versus NP OPEN.

## 1. Intake and objective
Read AGENTS.md, current README relevant sections, registry relevant entries and tail through U1909, original U1885/86, U1889/90, U1891/92, U1905, U1908/09 and relevant pnp U1063. Targeted review, not whole-corpus recertification. Extend U1891 from constant banks to actual ordinary multi-output circuits (not affine charts, restricted selectors, or single-output complete MCSP).
Sources:
- U1891/92 https://github.com/j15marti/pvsnp/blob/e25d77dca48640f2ff939d345f1afb5f8bf418ce/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-12_231209Z_reusable_counterexample_bank_gap.md
- U1885/86 https://github.com/j15marti/pvsnp/blob/ec21be8bec4dd4ca3c4d085fee3ae181e00d3a77/research/three_spine_agents/C5_cas_lsc_integration/2026-12-12_225421Z_advice_and_microscopic_query_frontier.md
- U1889/90 https://github.com/j15marti/pvsnp/blob/45a4f603b3935d54f61ca0ee9057ec088f85c49f/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-12_230504Z_consistency_tags_chart_moment.md
- U1905 https://github.com/j15marti/pvsnp/blob/30fd9b4fb46cecbbf2c34af762f7512a91998d19/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-12_234749Z_microscopic_oracle_checkpoint_depth.md
- U1908/09 https://github.com/j15marti/pvsnp/blob/85d04cd7110564d2cf57a2ac745ecfea7ebc2326/research/three_spine_agents/C5_cas_lsc_integration/2026-12-12_235936Z_distinct_microscopic_reply_banks.md
- U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

## 2. Exact nonlinear policy gate gap (unconditional)
Input Q = exists u forall v F(u,v), ordinary explicit Boolean matrix of encoded length M, u and v finite binary strings (pad unused variables when necessary). Fix an integer h>=1; B=2h+2. Define adversarial input a=(v_1,...,v_B,t_0,s_0,...,t_h,s_h), with independent v copies and independent bit pairs. Let V= XOR_{j=1}^B v_j coordinatewise. Output y=(e,c,d,z_0,...,z_h), with c,d each of length |u|, e a bit. Relation
 R(a,y) := [z_0=t_0 AND s_0] AND (
    [e=0 AND d=NOT c bitwise AND z_1=...=z_h=0 AND F(c,V)]
 OR [e=1 AND c=0 AND d=1 AND (forall i=1..h) z_i=t_i AND s_i]).
The notation z_i=t_i AND s_i means equality with the AND of the two bits, not an unparenthesized Boolean equality. The ordinary source is exists a forall y NOT R(a,y), always false. Supply its explicit valid fallback e=1,c=0,d=1,z_i=t_i AND s_i for all i. This uses h+1 binary gates, free direct wires, free constants, no source search.

Theorem: among arbitrary ordinary deterministic acyclic multi-output AND/OR/NOT circuits with shared gates, direct noncomplemented input/output wires, free constants, all gates counted, the minimum valid total policy gate count is EXACTLY 1 if Q true, h+1 if Q false. Validity is forall a R(a,P(a)). All outputs must be written in the specified order; an implicit decoder or complemented free output edges is a different contract.

YES: a winning u* gives e=0,c=u*,d=NOT u*,z_0=t_0 AND s_0, other z zero. One gate. Every valid policy must compute the mandatory AND output, which is neither input projection nor constant, so zero gates impossible.

NO: suppose P has g<=h gates and e=0 at some a0. Let S contain every raw input used directly as an operand of any gate, plus the raw input supplying e if e is a direct input wire. Then |S|<=2g+1<=2h+1. Freeze S to a0. Every gate output and e are constant on this whole subcube. Any output pair (c_i,d_i) must be complementary on the entire subcube. An unfrozen raw input appearing in such a pair cannot be complemented by a frozen constant/gate, itself, or any different unfrozen raw input. Thus both rails must be constant there. In particular c=u* is fixed. Since B>|S|, some entire v_j block is unpinned; varying it while keeping all others fixed makes V range over its entire cube. Hence F(u*,V) holds for every V, contradicting Q false. Therefore e is identically one for every valid g<=h circuit on a NO source. But then all h+1 outputs z_i must compute distinct nonconstant nonprojection two-input AND functions. Each needs its own output gate: one physical gate cannot compute two distinct functions. Thus g>=h+1, contradiction. The supplied fallback achieves equality. No assumptions about formulas, fan-out, topology, rank, or permitted nonlinear computation beyond stated basis and gate budget.

This is a finite exact reduction, not a lower bound for unconstrained acquisition. In particular a nonminimal policy can always be constructed without any oracle.

## 3. Resource transfer and extraction
For fixed h, or h(M)=ceil(log2(M+2))^c for any fixed positive integer c (equivalently choose an integer power of the ceiling), ordinary XOR uses constant AND/OR/NOT gates per binary XOR. R requires one copy of F, O(B|v|+|u|+h) extra gates/wires and declarations. Under U1886's length-regular fixed-width robust encoding, pad source blocks and gates to M slots; output layout uses fixed slots of O(log(Mh+2)) bits. F receives c and V wires instead of old inputs. Each output bit generated by indexing fixed layouts and reading the corresponding source record, with polylog(M) work/scratch for fixed c. If converting a formula to a gate list, use a fixed clause/term-slot layout in the robust source encoding rather than an assumed arbitrary variable-width parser. Full materialization costs soft-O(Mh), plus physical output storage; use charged bit-local virtual reads instead. Output length M'=M^(1+o(1)) independent of source content at fixed M. Supplied fallback includes every output wire, hence may have soft-O(M+h) encoded length even with tiny gate count. The gate-count objective is not description length.

Decision whether a valid <=h-gate policy exists has a Sigma2 extension: existentially guess explicit polynomially balanced circuit including every output wire, universally quantify a, evaluate R(a,P(a)). Thus Sigma2-hard even on total relations with supplied (h+1)-gate policy, and in Sigma2 for fixed or unary/polylog caps. Exact minimization, or approximation within factor h returning a VALID policy, distinguishes the gap. A solver for this promise problem in simultaneous FLMV-compatible ordinary random-access T=M'^(t+o(1)), S=M'^(s+o(1)), t+s<2 contradicts U1886 and FLMV Corollary 7.12 plus robust QBF2 completeness (Williams Thm 5.2). Strict slack absorbs polylogs. Advice extension only under U1886 fixed-length sublinear read-only advice assumptions. Output for search explicitly charged; a streaming gate count suffices to distinguish if valid output guaranteed. Work CM bounded by T*S on the same implementation in that work-memory model; no separate minima combined. This excludes the specified acquisition/approximation contract, not arbitrary nonminimal policies or unrestricted polynomial time.

Positive extraction: any valid <=h-gate policy on this construction must have e=0 at some input (otherwise h+1 mandatory distinct AND outputs). The mode cone involves at most 2h+1 distinct raw inputs. After reindexing these actual inputs, a SAT instance for e=0 has O((h+1)log(h+2)) bits (ordinary gate records, no F). Retrieve a satisfying assignment by ordinary SAT self-reduction, with O(h+1) microscopic queries, each of that length; for constant h exhaustive search is constant. Extend by zeros, evaluate the actual circuit and read c. The frozen-support proof of Section 2 implies c is a winning original u, independent of the other input choices on the frozen subcube. Extracting the complete witness needs paid source/circuit scans, original input IDs O(log M), and explicit output of |u| bits; with polylog h it is soft-O(M') ordinary local work plus polylog scratch (small indexed gate bank and streaming output; read-only supplied circuit). This proves cheap conditional microscopic extraction AFTER policy acquisition. No assertion that such a circuit can be acquired cheaply. If acquisition uses original-scale F, then its actual query is not the tiny mode-cone query.

## 4. Countercontrols and exact tests
- Without the complementary output rail, take |v|=1 and u of length B, F(u,v)=[XOR_i u_i=v]. Q false, but wire c_i=v_i and choose e=0, mandatory z_0 AND, others zero. One gate defeats the proposed gap. Dual rails are essential to account for free output wires.
- Without redundant universal encoding, F(u,v)=[u=v] on a single bit is false, but two gates compute NOT v and the mandatory AND with e=0. For h>=2 this defeats the gap. Need free universal challenge after freezing all actual gate inputs.
- Without z_0 mandatory AND the YES optimum is zero; multiplicative approximation becomes degenerate. With it, gap is positive and arbitrarily large fixed or polylog.
- Fallback always succeeds; cannot infer hardness of ANY counterexample policy. Gate count small does not imply microscopic explicit code because output wires alone can cost linear size.

Executed Python exact audit (not benchmark): h=1, |u|=|v|=1, B=4, eight input bits, all 16 F tables. A valid <=1-gate policy must spend its only gate on mandatory z_0, so all other outputs e,c,d,z_1 are among 11 distinct constant/input/mandatory-gate truth tables. Enumerated 16*11^4=234256 output selections, seven YES matrices, eight valid selections; exact equivalence for all. Independently checked 459922 freeze subsets for h=1..4, |v|=2 and |S|<=2h+1 (restricted to v coordinates), each leaving an untouched entire block. No discrepancies. The exact fallback and lower bound for h>1 follow from proof, not test extrapolation.
Reproduction:
```python
from itertools import product, combinations
h=1; B=2*h+2; n=B+2*(h+1); N=1<<n; mask=(1<<N)-1
X=[sum(1<<a for a in range(N) if (a>>j)&1) for j in range(n)]
v=0
for x in X[:B]: v^=x
mandatory=X[B]&X[B+1]; fallback=X[B+2]&X[B+3]
signals=list(dict.fromkeys([0,mask]+X+[mandatory]))
count=yes=nout=0
for F in range(16):
    Q=any(all((F>>(2*u+w))&1 for w in range(2)) for u in range(2))
    exist=False
    for e,u,ubar,z in product(signals,repeat=4):
        f=0
        for a,b in product(range(2),repeat=2):
            if (F>>(2*a+b))&1:
                f|=(u if a else mask^u)&(v if b else mask^v)
        R=((mask^e)&(u^ubar)&(mask^z)&f)|(e&(mask^u)&ubar&(mask^(z^fallback)))
        if R==mask: exist=True; nout+=1
        count+=1
    assert exist==Q
    yes+=Q
checks=0
for h in range(1,5):
    B=2*h+2; k=2
    for q in range(2*h+2):
        for S in combinations(range(B*k),q):
            assert any(all(j*k+i not in S for i in range(k)) for j in range(B))
            checks+=1
print(count,yes,nout,checks)
```

## 5. Marked contradiction and next target
Assume FP=FNP in standard polynomially balanced verifiable-search sense, hence P=NP. Fix one ordinary deterministic implementation of each required fixed-level PH query, exponent p finite and fixed before M. The gate-gap existence query with explicit F has current-scale length M'=M^(1+o(1)); collapse does not make its cost subpower. Once a valid cheap policy is supplied, Section 3 uses only microscopic mode queries, and these can be implemented in M^o(1) per call under the fixed exponent. If an all-input source-correct local acquisition/classification algorithm achieves T=M^(1.4+o(1)), S=M^(.5+o(1)) with explicit subpower fixed-PH calls including failed work, replacing calls by actual ordinary algorithms contradicts U1886. End marked contradiction. No such compiler derived. U1908/09 independently rule out several low-diversity microscopic query regimes; not needed for our ordinary reduction.

Spine C: one copy of F plus new gates is not a contraction. U1063/U1884 require every recursive child and construction channel to have fractional explicit source scale; our acquisition is still current-scale. Spine B: ordinary multi-output relational synthesis is not complete-table single-output MCSP. MMW Theorem 1.3 and U1895 do not provide a cheap source binding at this scale.

Next smallest target: instead of minimizing the total policy, find source-local nonminimal policies or short verified mode restrictions whose acquisition cost is provably subcritical and whose combination decides arbitrary QBF2, not only always-false sources. Specifically seek a source-authenticated decomposition of the ORIGINAL F into subpower query records with a true-path global consistency proof and same-machine resource ledger. The exact gap shows that assuming cheap near-minimum circuit acquisition as the missing primitive already imports QBF2 difficulty, even with trivial fallback. No new unconditional P vs NP proof.

Barrier audit: combinatorial circuit support argument is ordinary bounded-fan-in; arbitrary oracle gates can read many raw inputs or compute a packed output with different cost and require separate treatment. No nonrelativizing hinge from naming ordinary gates. No constructive large useful truth-table property, no algebrization bypass. No ETH/SETH, crypto hardness, exact #SAT inference, hidden input-dependent advice, or free source access.

Primary sources checked: FLMV https://lance.fortnow.com/papers/files/tst.pdf p27 visual Cor.7.12 and proof (printed antecedent sign typo in Theorem 7.11; use proof and corollary); Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf pA:21 visual Thm5.1/5.2 (5.1 subpower space, not .5 space); McKay-Murray-Williams https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf p9 visual Thm1.3 consequence; Akshay et al. Boolean functional synthesis: hardness and practical algorithms https://cs.stanford.edu/~sumith/docs/bfss-fmsd20.pdf Section 3 Theorem 1 (conditional general synthesis limits, no ETH premise imported); Beyersdorff et al. SynQBF https://drops.dagstuhl.de/storage/00lipics/lipics-vol377-sat2026/html/LIPIcs.SAT.2026.3/LIPIcs.SAT.2026.3.html Theorem 4.14 (strategy extraction from proofs, not cheap proof acquisition). No novelty priority asserted.
