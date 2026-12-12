# Affine transcript sparse-competitor theorem for canonical source authentication
2026-12-12 18:22:08 UTC. B1. Scoped unconditional result; no separation or literature priority claim.

## 1. Intake and original source
Read AGENTS.md, current README opening, relevant entries and tail of unconditional.txt through U1853, defining excerpts of all four Library manuscripts requested (Complete logstar compact verification, indexed access construction, logstar circuit lower bound, shortest circuit attempt, all dated Dec 11), and the explicit-scale transfer sections of latex/williams_resource_transfer_2026-12-09.tex (U0539–40). Targeted, not exhaustive recertification.
Original and peer sources:
- U1603/U1604 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_023719Z_hardness_response_floor_and_weighted_patch.md
- U1826 https://github.com/j15marti/pvsnp/blob/6539694d529e17a80f47eabc90d6bd2c6616d7ad/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_162854Z_coded_anchor_partial_receipts.md
- U1841 https://github.com/j15marti/pvsnp/blob/2a901c49600a7af69bdaf1be0e30cae731ae5f95/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_172624Z_binary_line_rank_receipts.md
- U1844 https://github.com/j15marti/pvsnp/blob/36ff08fa43ee2082ff2b99320b098f1fe7ea5a95/research/three_spine_agents/B4_compact_circuit_algebra/2026-12-12_173442Z_one_sided_trace_rank_receipts.md
- U1845 https://github.com/j15marti/pvsnp/blob/d10d79212866c16280d00567435adfc42d3f51f9/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_173521Z_sparse_binary_anchor_rank.md
- U1840 https://github.com/j15marti/pvsnp/blob/fb3a2d8a9a46428aa16d81abd720de5775614d07/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_172507Z_correlated_subgroup_block_receipts.md
- pnp U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md
Retain the shortest-then-lex eligible ordinary AND/OR/NOT fan-in-two circuit with free constants/projections. s=m^log*_2 m, r=2 ceil(log2(s+2)), M=2^r=Theta(s^2), s<CC(f_m)<=s+2r+3 by counting and first crossing. Distinguish this source from a lex-first hard truth table. No change to the original input scale.

## 2. Affine transcript sparse-competitor theorem (unconditional)
Let Y be any binary truth table on r variables (M coordinates), let A be ANY binary matrix with M columns and rank k, and let b=AY. Rows may depend on previous observations; fix the actual transcript. For any baseline table Z, there is a correction E of Hamming weight <=k with A(Z+E)=b. In particular each nonempty affine fiber contains a table of weight <=k. Proof: select k independent columns forming a basis of im A, express b+AZ in this basis, put the coefficients in those k coordinates and set every other coordinate zero. No randomness or assumption on row sparsity. If a target unit row e_x is not in row(A), append e_x and an arbitrary desired bit at x: the extended system is consistent for either bit, rank k+1, and has a correction of weight <=k+1. If e_x is in row(A), its value is uniquely determined. This is exact.

For circuit costs, reproduce U1603: split r coordinates into three nearly equal blocks; build shared equality indicators for each block with at most r+6*2^ceil(r/3) NOT/AND gates altogether. Each selected minterm takes at most two AND gates, with one OR per point for union. For a table of weight j, CC<=3j+H_r, H_r=r+6*2^ceil(r/3). XOR with a baseline costs four further AND/OR/NOT gates (e.g. (a OR b) AND NOT(a AND b)). Thus every consistent system admits a competitor with CC<=3k+H_r, and more generally within distance k of any baseline Z at CC<=CC(Z)+3k+H_r+4. For the original canonical scale H_r=O(s^(2/3)+log s)=o(s). If 3k+H_r<=s, the fiber containing f_m also contains an easy competitor. If 3(k+1)+H_r<=s, each target outside row(A) has an easy competitor with either prescribed target bit.

The converse mixing fact: for a consistent fiber with 3k+H_r<=s and M-k>log2 C(r,s), where C(r,s) is the number of legal <=s-gate encodings, the fiber contains both an easy function and a hard function of complexity <=s+3(k+1)+H_r+4. Indeed the size of the fiber is 2^(M-k)>C(r,s), hence some member is hard. Starting from the sparse member, choose k pivot columns and express each nonpivot column by them. The kernel has a basis consisting of one nonpivot unit vector plus <=k pivot bits (weight <=k+1); their independent free coordinates and dimension M-k establish completeness. Walk to the hard member by flipping these kernel basis vectors as needed. At the first threshold crossing the preceding function has complexity <=s, and the stated sparse XOR bound applies. This does NOT guarantee an alternative hard member within the exact s+2r+3 canonical gate cap, nor identify the canonical member. No claim of unique minimum source.

## 3. Alternating verification and coded-anchor counterexample
Define a restricted table-observation verifier: all dependence on the candidate truth table enters through scalar GF(2) linear queries (including affine offsets); arbitrary ordinary computation, adaptive choice of rows, and bounded alternating quantifiers are allowed, but all other input, advice and proof semantics are held fixed and table-independent. Suppose acceptance certifies CC(Y)>s for every Y. Fix a successful existential strategy on the actual Y, including responses to universal challenges. Consider the union A of all queried rows on every branch under that strategy and actual replies. If 3 rank(A)+H_r<=s, the sparse competitor above reproduces every queried response on the entire strategy tree. Induct on the transcript to preserve all adaptive selections, existential choices and universal branch outcomes. The same strategy accepts the easy competitor, contradiction. Consequently any such acceptance requires rank(A)>(s-H_r)/3. For at most q scalar queries per branch and B distinct complete branches, Bq>=(rank A)>(s-H_r)/3. This is a global strategy-rank floor, NOT a per-branch time bound; a logarithmic-length universal challenge can cover exponentially many independent rows. The same proof for one deterministic accepting transcript (or a fixed existential witness in a nonalternating verifier) gives the per-transcript bound. A zero-error randomized soundness guarantee likewise forbids a positive-probability accepting transcript of low rank; no analogous bounded-error claim is made.

U1841/U1844/U1845 use linear projections of the evaluation-basis multilinear extension P_Y(z)=sum_x Y_x prod_i (z_i if x_i=1 else 1+z_i). Every binary code receipt is a GF(2) row in Y; every full field symbol over GF(2^b) is at most b binary rows. U1826's coefficient-basis code is also linear. Thus an anchor bank of k independent binary equations, even if its values are authentic, cannot certify hardness against ALL ordinary circuits when 3k+H_r<=s. More concretely if a candidate descriptor pool includes sorted supports of <=k+1 points (encoded O((k+1)r+log M) bits plus fixed format) with a fixed clock polynomial in the physical length, then the sparse competitor has ordinary polynomial-time full code evaluation: sum only its nonzero minterms/monomials, including field arithmetic, not the complete M entries. A verifier accepting any candidate on the basis of matching those anchors and having dense sound receipts RELATIVE TO THAT CANDIDATE cannot exclude it merely by density, even at density one. It gives the opposite target bit whenever e_x is outside the anchor row span and the cap admits the prescribed sparse competitor. For one-sided zero anchors, even the all-zero table fits. This does not refute U1826/U1841: their separating bank is selected against a FIXED capped descriptor class, and the sparse competitor's description may exceed that cap; or the descriptor is authentically hardwired. Their common genuine advice and soundness hypotheses are necessary. Nor does this apply to U1840's exact native word/source checks, which are not a linear-only observation interface.

Acquisition: explicit A of t rows costs t*M bits. Elimination on explicit A and b constructs pivot columns and correction in fixed polynomial bit time in the actual representation (ordinary elimination O(t*M*min(t,M)) field operations, sequential scans add polynomial overhead); output support costs O(k*r) bits. An implicit A can require much more to expand; no free oracle or uniform subpower construction is asserted. In a branch of a fixed verifier with physical input length L and fixed polynomial branch clock T, account for all row access, physical witness/query lengths, copies, routing and failed attempts; S<=O(L+T) and CM<=O((T+1)(S+1)) as conservative same-run bounds. The strategy's total rank is mathematical, not a free rank computation. Circuit patch construction explicitly pays gates/wires/encoding; sparse competitor may be chosen nonuniformly, not a uniform cheap solver.

## 4. Marked contradiction and next smallest target
MARKED CONTRADICTION ONLY: Assume P=NP. Fix one actual PH language A* (e.g. the fixed U1845 receipt judge with a genuine shared source descriptor and one genuine anchor), and its actual ordinary polynomial simulation exponent c, BEFORE selecting lengths. If genuine canonical receipts satisfying the U1845 distinct-position density condition exist at full physical cap L=s^o(1) for infinitely many m, that judge recovers f_m exactly; one charged query plus its polynomial substitution and advice give CC(f_m)=s^o(1)<s. END MARKED CONTRADICTION.
The new theorem explains why authenticating the source by a low-rank bank alone, against unrestricted competitors, cannot supply that premise. It does not exclude a compact implicit high-rank bank or independent receipts under an already authentic descriptor. Next smallest target: one genuine source-bound code-bit receipt for the unchanged canonical evaluator (with independent witnesses, not a common ordinary predictor), then extend to U1845's required distinct receipt density, or establish compact source-bound correlated group blocks under U1840. Do not treat a successful low-rank affine observation transcript as proof of source hardness. No unbounded hardness-to-translation exponent ratio established.

Kannan's 1982 result permits distinct L_k for each k; Li's explicit expanding circuit range avoidance (Theorems 1.1–1.2) yields a hard S2E language, not subpower PH bit verification of this source. pnp U1150 changes the hard family and pays explicit expansion; the present result applies to every table, retaining canonical identity. No ETH/SETH or cryptographic hardness. Relativization: sparse ordinary competitors and linear-query argument use no oracle, and remain valid at that observation interface; no mechanism established that defeats Baker–Gill–Solovay. Natural proofs: the rank bound is necessary for a restricted sound verifier, not a constructive large useful property of hard tables. No hardness assumption used. Algebrization: algebraic evaluations are actual linear functions of source bits, not free low-degree extension oracles; the argument gives no bypass. Kannan full PDF open failed; primary indexed first-page text/abstract checked. Li revision PDF Theorem 1.1 page visually checked and Theorem 1.2 text checked. Primary links: https://hdl.handle.net/1721.1/149016 ; https://eccc.weizmann.ac.il/report/2023/156/revision/1/download/ ; https://doi.org/10.1137/0204037 ; https://eccc.weizmann.ac.il/report/1994/010/ ; https://eccc.weizmann.ac.il/report/2008/005/ .

## 5. Executed finite exact controls
Enumerated all 4,096 binary 3x4 matrices, all 16 inputs per matrix grouped by syndrome, all 26,251 nonempty fibers, and 105,004 target-coordinate tests including 62,612 ambiguous cases. Zero discrepancies. Verified minimum support <=rank, kernel generation by weight<=rank+1 vectors, exact row-span criterion, and both opposite-bit sparse witnesses. Reproducible Python:
```python
from itertools import product
n=4
systems=consistent=target_checks=ambiguous=0
for rows in product(range(1<<n),repeat=3):
    fibers={}
    for t in range(1<<n):
        rhs=sum(((t&a).bit_count()%2)<<j for j,a in enumerate(rows))
        fibers.setdefault(rhs,[]).append(t)
    k=len(fibers).bit_length()-1
    assert len(fibers)==1<<k
    span={0}
    for a in rows: span|={x^a for x in span}
    assert len(span)==1<<k
    systems+=1
    for rhs,ts in fibers.items():
        consistent+=1
        assert min(t.bit_count() for t in ts)<=k
        base=min(ts,key=int.bit_count)
        small=[t^base for t in ts if (t^base).bit_count()<=k+1]
        ker={0}
        for v in small:ker|={x^v for x in ker}
        assert ker=={t^base for t in ts}
        for j in range(n):
            target_checks+=1
            bitvals={t>>j&1 for t in ts}
            assert (len(bitvals)==1)==((1<<j) in span)
            if len(bitvals)==2:
                ambiguous+=1
                assert all(min(t.bit_count() for t in ts if t>>j&1==b)<=k+1 for b in (0,1))
print(systems,consistent,target_checks,ambiguous)
```
These verify finite linear identities, not asymptotic canonical acquisition or circuit-size minima. P versus NP remains open.
