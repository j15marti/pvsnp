# B5 red team: adaptive semantic self-query coverage floor via range avoidance
UTC identifier 2026-12-13 17:40:11. P versus NP OPEN. Unconditional scoped theorem about a fixed ordinary diagnostic subfamily, even granting free same-subcube semantic replies for the negative result. No unrestricted QBF lower bound or literature-priority claim.

## 1. Intake and target
Read AGENTS.md; fetched current README and unconditional.txt, targeted relevant entries and tail through U2222. Read original U2003, U2186, U2208, U1895, U2212, U2214, U2218, U2221, U2222 and U1527 relevant sections. Checked pnp README and recent head 775b6f3760968e72a0b756ecaac5f32da16d3470 (EB4 residual transport, still open and its free services do not supply charged acquisition). Targeted review rather than complete archive recertification. U2208 excludes a small shared deterministic classifier but does not permit it to obtain actual labels of OTHER members of its diagnostic subcube. Test this particular fallback loophole, including adaptive calls and common nonuniform data. U2214/2218 factor/hitting-bank routes may be genuinely different and are not asserted to factor through this interface.
Sources:
- U2003 https://github.com/j15marti/pvsnp/blob/c9383b627f34e2b112f7415454c23f89ac3b1fd7/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_041537Z_hybrid_semantic_challenge_tail_trading.md
- U2186 https://github.com/j15marti/pvsnp/blob/c44b103214da6d8ce7c01c5d961a49720df97403/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_151349Z_fixed_descriptor_advice_audit.md
- U2208 https://github.com/j15marti/pvsnp/blob/16c29f4233f358ee33527af0108f3b9372058cf6/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_163639Z_range_avoidance_signed_diagnostic_coverage.md
- U2214 https://github.com/j15marti/pvsnp/blob/bd7917af835400eef080fc552701df41c3a38da6/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_165848Z_factorwise_response_bank_dual_table.md
- U2218 https://github.com/j15marti/pvsnp/blob/99ce38f4184cf7850ee6af72a6a51ebe25490f5e/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_171456Z_dual_counterchallenge_seed_banks.md
- U2221 https://github.com/j15marti/pvsnp/blob/70db606db0497130e27c0e1893282ba78534861c/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_172421Z_no_only_volume_density.md
- U2222 https://github.com/j15marti/pvsnp/blob/e4e360255622d2e4f15f8e9d3c118407b8c9339c/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-13_173332Z_self_extension_delayed_collapse.md
- U1895 https://github.com/j15marti/pvsnp/blob/fa38b9be907c8bbef654ac950b7aff0b001c9f68/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-12_232426Z_certified_smallness_stratified_median.md
- U2212 https://github.com/j15marti/pvsnp/blob/675615d6fe70f0086dd3e0d96e39d10dd80ffd82/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-13_165152Z_compressed_choice_checkpoint_diagonal.md
- U1527 https://github.com/j15marti/pvsnp/blob/main/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_canonical_source_hash_bridge.md
- pnp https://github.com/j15marti/pnp/commit/775b6f3760968e72a0b756ecaac5f32da16d3470

## 2. Adaptive semantic self-query theorem (unconditional)
Fix any constant integer c>=1 and a fixed deterministic program model with a universal polynomial-overhead simulator on finite inputs. For example ordinary bounded alphabet multitape programs with read-only common data, n-bit lookup addresses, and total code plus common data h bits. Set N=2^n, B(n)=n^2+3n+4. There exists ONE fixed H' in S2E, independent of eventual predictors, such that at every sufficiently large n the following holds simultaneously for every common program/advice code of length h and every integer 1<=q<=N/2. Give the predictor input i in {0,1}^n and allow adaptive exact replies t[j]=H'(j) for j!=i from this SAME length, same active subcube. Enforce N^c native clock and q lookup cap; any malformed query, target query i, timeout, excess cap, or explicit abstention gives no prediction. The code may depend arbitrarily on n and on the whole t (nonuniform common data counted); no individual free advice. The predictor outputs 0,1 or abstains. Sound means every nonabstaining output on this actual t is correct, not necessarily on other tables. If s is its number of nonabstaining addresses then
  s < 8 q (h+B(n)+1).
When the RHS exceeds N this is trivial (equality with N is excluded by proof below). Thus total exact self-prediction requires q(h+B+1)>N/8. Both signs are covered, including one-sided admission. q=0 may be modeled by the weaker q=1 cap. All ordinary work and all query addresses are charged in any application; free reply values are granted ONLY to strengthen this negative theorem. No other oracle or cross-length access is allowed. The same H' can also satisfy both U2208 signed deterministic circuit bounds with h0=2^floor(n/4), epsilon=2^-floor(n/8), K=16(h0+4)/epsilon^2 (on this new table, not claimed for U2208's already fixed table). In particular each sign has (1/2+o(1))N entries.

Proof. For any candidate table t and such a sound capped predictor P, let S be its actual successful address set. On each i in S let Q_i be the set of distinct other addresses queried on that actual execution, |Q_i|<=q. Fix d=ceil(log2(2q))<=n and choose a uniform binary d-by-n matrix A and d-bit vector b. Define masked set R={i: Ai+b=0^d}. Membership indicators of any two distinct addresses are pairwise independent Bernoulli p=2^-d: for each row the two affine outputs are independent fair bits, and rows are independent. Hence
  Pr(i in R, Q_i intersect R empty) >= p - |Q_i|p^2 >= p/2 >= 1/(8q).
The query sets are fixed on actual t before this mathematical mask is chosen; adaptivity does not change the union bound. Averaging, one mask hides at least s/(8q) successful addresses whose computations never read the mask. No need to find the mask efficiently for encoding existence.

Construct uniformly in poly(N) an ordinary total circuit G_n:{0,1}^{N-1}->{0,1}^N, with a two-bit mode selector. The first two modes cover U2208's monochromatic and biased bad tables as in its original section 3: h0+1 bits code ordinal, two mode bits, N-h0-4 payload bits. For monochromatic support size >=h0+5, one sign plus N-s outside bits fits exactly; for bias, the original Hoeffding/binomial-unranking margin is much larger than the extra mode bit. Invalid codes or ranks output zero. The third mode encodes adaptive self-query bad tables as follows. A fixed-width header has the two mode bits, two (n+1)-bit integer fields for h,q, and n^2+n bits for a padded binary matrix and vector (use first d rows/entries). Thus header apart from the h code bits costs B(n)=n^2+3n+4. Compute R from these data. The payload begins with all actual outside-R bits in lex order, then bits for those masked positions not reconstructed below, in lex order; ignore trailing padding.

Decoder: read outside-R bits first. Simulate P separately on every i in R, with exactly these known outside bits as oracle; abort whenever the simulated program asks for ANY address in R (including reconstructed ones), or when it would violate the original clock/query/format rules. Record each valid output at i, leaving the others blank. Then fill blanks from the remaining payload. If any required input bits exceed capacity, output zero. Reconstructed outputs never become oracle replies for any simulation. For genuine t and the chosen mask, induction on the deterministic execution shows every nonaborted output equals the actual P^t(i); soundness on t suffices. Thus no need to encode indices or success flags; the decoder computes them from the already-known outside bits and common code. If k addresses are reconstructed, the number of raw payload bits is exactly N-k. If s>=8q(h+B+1), the averaging mask guarantees k>=h+B+1; then header+payload <=N-1. The header itself fits since k<=N. Such t is therefore in Im(G_n). This also handles an arbitrary adaptive stopping rule and cap failures, because all clocked simulations are paid and deterministic.

For the actual circuit construction all inputs of length N-1 must yield a defined output; invalid header/length/mode cases output zero. Directly computing all masks, simulating at most N runs with N^c native steps and explicit n-bit indexed reads of a stored outside table, and parsing and filling all N output bits takes poly(N) bit work. Even a sequential scan per lookup costs O(N) and is paid in this construction. A fixed deterministic poly(N)-time decoder has a uniformly constructible ordinary poly(N)-size Boolean circuit. No semantic oracle calls are made by G_n; it uses only its supplied payload. This polynomial exponent is fixed in advance, not a runtime claim for the desired CAS controller.

Apply Li 2024 Theorem 1.1 / Corollary 4.7 (ECCC TR23-156 rev1 https://eccc.weizmann.ac.il/report/2023/156/revision/1/download/) to the complete ordinary circuit G_n. Its canonical non-image t_n is generated by a single-valued symmetric two-witness polynomial-time function. Build G_n in 2^O(n) time; its witness lengths and output computation are poly(|G_n|)=2^O(n). The two opposing winning witness conditions guarantee the SAME t_n, so indexed bit evaluation defines one fixed H' in S2E with no advice. Because t_n is outside every mode's image, all three bad properties are excluded. Finite initial n use fixed tables. QED.

## 3. Actual source scale and implications
Use the U2186 direct fixed diagnostic compiler, section 3, and U2193's length-regular projection as repaired by U2208. Select fixed machine j for complement of H', and fixed padding factor kappa large enough for its actual exponential time and descriptor layout. Physical descriptor length ell=kappa*n+j+2 and actual QBF length M=2^(ell+o(ell)); N=M^(1/kappa+o(1)). The projection is copy/constants with fixed empty advice and preserves raw source authenticity. This is a NEW selected subcube in the SAME existing grammar (not the identical U2208 subcube); its two labels are both balanced. Alternatively use the U2208 hybrid low-site projection with fixed low-tail machine for H' and empty advice/tag, on the appropriate progression. The two projections may have different fixed kappa. All bit-local routing and raw-source decode must be paid. For common capped ordinary programs with charged descriptor/source access and code h=M^(a+o(1)), lookup count q=M^(b+o(1)) (take q<=N/2, include O(log M)-bit physical addresses), the admitted fraction of either sign is at most
  O(q(h+log^2 M)/N) = M^(a+b-1/kappa+o(1)).
Consequently a+b<1/kappa forces vanishing coverage. For subpower code and subpower count, almost every source still needs another fallback, EVEN IF exact same-subcube peer decisions are furnished at no computational cost. For a finite common portfolio, sum the individual q_j(h_j+B+1) bounds; for complete coverage the sum must be Omega(N). A clocked common predictor with actual source decoder fits the fixed N^c interpreter for subpower local work, because kappa is fixed and all ordinary decode costs are paid. For larger polynomial local work the theorem has the explicit fixed clock limit; changing c changes H' and its projection. No circular choice of c after construction.

The bound does NOT cover genuine queries to smaller QBF children or unrelated sources, or alternating games using independent input-specific witnesses. Their labels need not be entries of t_n. It does not cover an arbitrary joint query that returns the parity of many table entries. This is important given U2222's extension interface. A verifier with a true distinct-index semantic cache cannot invoke a queried value on the target under an alias; the interface tests canonical index, not syntactic string inequality. This is not an assumption about all logically equivalent QBF representations. The theorem supplies a negative result for one attempted complementary fallback, not a new general decomposition.

Matching-order upper construction for arbitrary t: partition addresses into consecutive groups of size q+1 (last may be smaller), store one actual parity bit for each group as common advice. Query all OTHER group entries and XOR with stored parity. Exact on every target, h=ceil(N/(q+1))+O(polylog N) including code and group parameters, q probes. Ordinary local computation poly(N), e.g. for c sufficiently large in chosen model, with all address handling paid. Advice generation requires the actual table and is NOT free in a CAS implementation. This shows why simply requiring non-self queries is insufficient; the shared-information/query product is the necessary quantitative premise. A trivial query of t[i] defeats any such lower bound if target reads allowed. If per-input guessed bits are admitted unverified, one bit guesses the answer and invalidates soundness. If a decoder uses reconstructed values as fresh oracle responses, circular dependencies can create false reconstructions: for t=(0,1), two copy predictions t[0]=t[1] and t[1]=t[0] neither correct, and for t=(1,1) the same dependency graph cannot determine the common bit without a known value. The mask proof never uses such data.

## 4. Executed exact audit
Python (seed 20261213): enumerate every affine A,b for n=1..3 and d=1..n. Check marginal/pair joint probabilities exactly via integer counts (131 assertions); for every tested i and set of q other indices with q<=2^(d-1), count mask events and compare to p-qp^2 (1,136 assertions). Then 400 random tables for each n=1..6 (2,400 total), random q and random abstention subset, store group parity, choose next probe adaptively from front/back of remaining group according to current parity. For a random affine mask, independently simulate all masked targets with only outside bits; abstain on a missing bit; concatenate outside bits and residual blank bits, reconstruct, compare entire table exactly. All 2,400 round trips and 50,400 actual per-target prediction checks passed. Largest saved count 31. The audit tests the combinatorial masking/decoding steps, not Li's algorithm, the full QBF compiler, or a lower bound by measurement.

Reproduction core (stdlib Python; fixed seed):
    from itertools import product, combinations
    from random import Random
    r=Random(20261213)
    for n in range(1,4):
        N=1<<n
        for d in range(1,n+1):
            masks=[{x for x in range(N) if all(((a&x).bit_count()&1)==((b>>j)&1) for j,a in enumerate(rows))}
                   for rows in product(range(N),repeat=d) for b in range(1<<d)]
            P=len(masks)
            for i in range(N):
                assert sum(i in R for R in masks)*(1<<d)==P
                for j in range(i):
                    assert sum(i in R and j in R for R in masks)*(1<<(2*d))==P
                for q in range(min(N//2,1<<(d-1))+1):
                    for Q in combinations([j for j in range(N) if j!=i],q):
                        assert sum(i in R and not R.intersection(Q) for R in masks)*(1<<(2*d))>=P*((1<<d)-q)
    for n in range(1,7):
        N=1<<n
        for trial in range(400):
            q=r.randint(1,N//2)
            groups=[list(range(i,min(i+q+1,N))) for i in range(0,N,q+1)]
            t=[r.randrange(2) for _ in range(N)]
            par=[sum(t[i] for i in G)%2 for G in groups]
            reject=set(r.sample(range(N),r.randrange(N+1)))
            def pred(i,lookup):
                if i in reject: return None
                rem=[j for j in groups[i//(q+1)] if j!=i]; v=par[i//(q+1)]
                while rem: v^=lookup(rem.pop(0 if v==0 else -1))
                return v
            d=(2*q-1).bit_length()
            rows=[r.randrange(N) for _ in range(d)]; b=r.randrange(1<<d)
            R={x for x in range(N) if all(((a&x).bit_count()&1)==((b>>j)&1) for j,a in enumerate(rows))}
            outside={i:t[i] for i in range(N) if i not in R}; decoded=dict(outside); missing=[]
            for i in sorted(R):
                try: v=pred(i,lambda j: outside[j])
                except KeyError: v=None
                if v is None: missing.append(i)
                else: assert v==t[i]; decoded[i]=v
            payload=[t[i] for i in sorted(outside)]+[t[i] for i in missing]
            assert len(payload)==N-(len(R)-len(missing))
            for i,v in zip(missing,payload[len(outside):]): decoded[i]=v
            assert [decoded[i] for i in range(N)]==t
            for i in range(N):
                v=pred(i,lambda j:t[j]); assert v is None or v==t[i]

## 5. Closure edge and ranked audit
MARKED CONTRADICTION: assume P=NP. Fix actual ordinary polynomial implementations of the required fixed-PH languages before choosing a contraction scale. U1895's genuinely short explicit PH requests can then be eliminated for the lexicographic streaming problem because there are poly(n) calls of poly(n) size and the native O(N) word work is retained, not by assuming exact #SAT. U2003's h=3, k=2 contract E,F with max(1,E)F<1 remains sufficient, e.g. E=1.6,F=.5; low and high modes independently sound and all-NO complete. FLMV Theorem 2.1 and Corollary 7.12 confirm opposite-polarity hierarchy and t+(k-1)s<k in the matched ordinary model (7.11 printed antecedent has a typo, use proof and corollary). The new negative result prohibits deriving such coverage by merely replacing an exact tiny shared semantic dictionary with adaptive tiny same-subcube lookups. It does not establish that all actual controllers must have that form, nor that collapse supplies a genuinely shrinking source-specific rule. A full parent-scale solver has an arbitrary fixed exponent and does not satisfy the desired acquisition budget. END MARKED CONTRADICTION.

Ranking 1 CAS: prioritize actual U2186 missed-source fallback with paid smaller children or source-local alternating witness, not another shared semantic predictor. U2214 and U2218 reduce response volume once authenticated gluing and TRUE-side defeating-seed coverage are proved; those remain the load-bearing premises. U2221's NO-only dense forced-stream mass is a necessary condition for its complete-stream controller, not a theorem that the actual controller exists. Next smallest target: show a single sound local factor construction or fallback on the actual diagnostic sources, with independent exact E and F inside max(1,E)F<1; it must not assume same-subcube label access. In particular authenticate actual conditioned core and selected factor, then prove one defeating a and bounded common seed bank per TRUE root/tape (U2218) and complementary all-FALSE coverage.

Ranking 2 LSC: U1895's linear ordinary streaming synthesis remains conditional; MMW Theorems 1.2,4.1 distinguish the short decision oracle from linear work with function oracle. Seek an unrestricted ordinary-machine lower bound with matching model and final output; hard tables or rank floors alone do not imply it. U2222 gives an algebraically stronger but still restricted relativized countermodel; no ordinary separation follows.

Ranking 3 ABRM/PACD: original U1527 report retains actual source x, code and clock H=N^(d-1). Under its separately marked collapse assumption, gamma fixed first, the needed cold-cost inequality alpha(d)+(gamma-1)lambda(d)<d-1 and canonical coverage on the actual self-prefix are independent. U2212 forces a same-branch joint floor for one bank when compact choice circuits exist, not canonical source coverage. No transfer of our same-length table bound to arbitrary source clocks.

Barrier audit: Li's range-avoidance theorem explicitly relativizes; this application is an ordinary deterministic compression and finite pairwise-independence argument. No nonrelativizing mechanism is demonstrated. No useful large constructive property against all P/poly is established at the ordinary NP input scale; natural proofs are not bypassed by a small predictor property. No algebraic oracle simulation is claimed; multi-bit or aggregated queries fall outside the proof. U2222 illustrates the extra counting costs of genuine canonical multilinear evaluations. No ETH/SETH, hardness assumption, free oracle in a proposed solver, or exact counting from collapse.

Primary sources checked: Li STOC 2024 revised ECCC paper printed pp2,11 (screenshots); FLMV https://lance.fortnow.com/papers/files/tst.pdf printed pp5,27; MMW https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf PDF index 7; Chen et al ITCS 2020 https://doi.org/10.4230/LIPIcs.ITCS.2020.70 publisher and local circuit definition. No priority claim for affine hashing, compression or range avoidance. Full archive and complete compiler not independently recertified.
