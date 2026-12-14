# A1: Dense late-response elimination and polynomial batch-consistency audit
UTC iteration identifier 2026-12-13 23:56:03. P versus NP OPEN. Scoped unconditional exclusions and actual-source counterexample, not acquired high H or a new general lower bound.

## 1. Intake and target
Read AGENTS.md, current README relevant sections, unified directive, registry corrections/entries and recent tail through U2319. Opened original U2184, U2260, U2268, U2271, U2275, U2276, U2284, U2285, U2304, U2305, U2306, U2310, U2315, U2317, U2319 and pnp U1063 (targeted portions, not full archive recertification). U2305 converts a genuine public-coin gap into an exact ordinary high H; the needed gap has not been derived. Test the natural acquisition idea that late witnesses can be sampled, or that a PCP-type fixed-proof gap survives allowing different consistent responses per sampled batch. The first gives an unconditional strict-budget exclusion even for large common roots and response tapes. The second is explicitly false on the original Q1, even with constant global constraint gap and large batches. No further optimization of a hypothetical low compiler is claimed.

Sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2285 https://github.com/j15marti/pvsnp/blob/458d65acdb86ed9e9bf6d3152a5c59f4599e414d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_213925Z_direct_high_family_root_absorption.md
- U2304 https://github.com/j15marti/pvsnp/blob/d8b2e0d26ef7b929feb0df1ae50d0e9d18556159/research/three_spine_agents/C5_cas_lsc_integration/2026-12-13_230002Z_affine_shift_high_acquisition.md
- U2305 https://github.com/j15marti/pvsnp/blob/6788b1f3bb62e33f57b41ea154e84d9b7baab8eb/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_230257Z_gap_amplified_high_acquisition.md
- U2315 https://github.com/j15marti/pvsnp/blob/d1c648a59f55e8656de0d5249d43e34eddb99b80/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_233940Z_fixed_ph_high_portfolio_coverage_floor.md
- U2317 https://github.com/j15marti/pvsnp/blob/cbd246fd37c6da62c0b44b99cd40852d1e7d6436/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-13_234942Z_indexed_signed_native_trace_floor.md
- U2319 https://github.com/j15marti/pvsnp/blob/09203543c3f71a05e82df4069ff453ffe45a2067/research/three_spine_agents/C5_cas_lsc_integration/2026-12-13_235620Z_boundary_coin_recycling_same_high.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged scale accounting only).

Primary literature verified: I. Dinur, The PCP Theorem by Gap Amplification, https://www.cs.toronto.edu/~toni/Courses/PCP/handouts/pcp-dinur.pdf , pp1–2 page images inspected, fixed proof quantification in definition and Theorem 1.1. I. S. Reed and G. Solomon, Polynomial Codes Over Certain Finite Fields (1960), https://sites.math.rutgers.edu/~zeilberg/akherim/reed.pdf , printed p301 image inspected, Vandermonde independence. C. Lautemann, BPP and the Polynomial Hierarchy, https://doi.org/10.1016/0020-0190(83)90044-3 , publication metadata/abstract verified; covering argument independently proved below. Classical sampling, Chernoff, covering and interpolation credited; no literature priority claim.

## 2. Dense-response gap exclusion (unconditional)
Keep unchanged U2184 Q1(m), A,beta,delta, actual code enumeration and physical M=m^(A+o(1)); let P0=ceil(m^A), computable in polylog work for fixed rational A. Fix one ordinary deterministic V(m,w,s,z) with padded, fully physical common root w of width M^(k0+o(1)), public uniform seed width R<=M^(rho+o(1)), late response width Z<=M^(lambda+o(1)), branch work <=M^(nu+o(1)), nu>=max(k0,rho,lambda). All bounds on all paths, actual source reads through fixed decoder, no oracle, O(log M)-bit words, fixed rational slack and fixed caps. Define d_w(s)=Pr_z[V(m,w,s,z)=1] on the entire legal padded bit cube (invalid response encodings reject), G_w={s:d_w(s)>0}. Assume on EVERY genuine TRUE m and every legal root w, Pr_s[G_w]<=1/3. Do not assume any FALSE coverage. Fix rational h>=0 and T_w=Pr_s[d_w(s)>=P0^(-h)].

THEOREM: if q=nu+h+rho<1, there is a fixed positive-density arithmetic progression of genuine FALSE Q1 on which, for every sufficiently large m and every root w, T_w<1/2. Consequently if V also supplies an ordinary U2305 constant-gap high protocol covering all FALSEs at Pr_s[G_w]>=2/3 for some root, then on that actual progression every such root has >1/6 of public seeds with 0<d_w(s)<P0^(-h). No all-FALSE protocol can satisfy both that soundness and T_w>=1/2 for some root on each FALSE under the strict budget.

Proof: guess one common bank B of K=ceil(C P0^h) literal Z-bit response strings before any public coin, C>=ln 24 (take integer 4). For fixed w and any s with density >=P0^(-h), independent uniform bank entries miss with probability <=exp(-K P0^(-h))<=1/24. Therefore expected fraction of all seeds which are dense but missed is <=1/24. One bank achieves this bound, even if there are exponentially many seeds. Unlike U2199's all-challenge hitting requirement, there is NO union-bound cost proportional to the public seed length in K. With T_w>=1/2 the deterministic controller D(m,w,B;s) testing ALL bank entries has acceptance >=11/24 for some B. On a TRUE, every w,B has acceptance <=1/3 because each accepted s is in G_w. Work M^(nu+h+o(1)), including failed V attempts and resets. Bank physical size <=M^(lambda+h+o(1)), no efficient search for B required. Each attempt is evaluated on the exact actual V and same w, actual s; no arbitrary proof receipt.

Amplify this fixed-root, fixed-bank deterministic coin controller with O(log P0) independent repetitions and threshold 5/12 (10/24), chosen halfway between the two bounds; Hoeffding/Chernoff gives error <=P0^(-C1) for any fixed C1>rho+3. Its entire coin string has R'=O(R log M) bits, exponent rho (pad to at least one); controller time exponent tau=nu+h. Let S be amplified good seeds. Guess K'=R'+1 literal R'-bit shifts, common before y. If density(S)>=1-eps, independent uniform shifts cover each fixed y except with probability eps^K'; union over 2^R' y gives <1. If density(S)<=eps, every bank covers <=K' eps<1 of the domain. Thus one exact ordinary Sigma2 NO admission J:
  exists w, B, shifts:
    forall y in {0,1}^R':
       validate mandatory formats/caps
       for each actual shift t:
           run amplified D(m,w,B;y XOR t)
           if accepted: return 1
       return 0
Every check is ordinary deterministic. All shifts physically stored: O(R'^2) bits, exponent 2rho<=tau+rho; original root, response bank and complete input tapes fit q=tau+rho. All failed shifts and bank tests, index arithmetic, buffer reset, decoding and output charged. Same indexed bounded-word realization; conservative peak retained bits <= M^(q+o(1)), CM_work<=M^(2q+o(1)) for cumulative mutable-bit footprint, not circuit moves. No new existential block. Hence J is family-sound on all TRUEs and admits any FALSE with some T_w>=1/2.

Now use exact original Q1 definition (U2284 §3, U2285). Fix Lstar(m,v) ignoring v and evaluating J(m), with fixed dummy second code B0. On the pair's selected progression its branch cost incl padded v is m^(max(delta,Aq)+o(1))<m^A, so actual Q1 TRUE iff J=1. Soundness implies J=0; Q1 is genuinely FALSE there. Therefore T_w<1/2 for EVERY root. Subtracting dense fraction from Pr_s[G_w]>=2/3 proves the thin-seed bound. No low-family soundness or high complement clock is used in this high-only exclusion; do not substitute this progression for the final U2260 pair. QED.

Corollary: for any three-message gap candidate with logarithmic public seed (rho=0), logarithmic late response <=b log2 P0+o(log M), and verification nu with nu+b<1, choose h>b with nu+h<1. Every nonempty response set is dense at that threshold for large m; hence genuine FALSE gap coverage fails. Applies to literal constant-query late-proof bits and no hidden receipts; larger late response tapes may also be excluded by density. A genuinely committed proof oracle represented by a physical circuit in w and a deterministic paid proof-bit decoder is the special case of dummy response h=0. For perfect completeness, that simpler interface is directly Sigma2 without any amplification. These are exclusions on the original Q1, not arbitrary PCP or IP lower bounds.

## 3. Actual-source polynomial batch counterexample (unconditional)
A PCP/gap argument must keep one proof fixed before the random choices. Show the failure of a generic inference even if a late prover supplies ONE internally consistent entire proof for a large batch and the verifier has an arbitrarily strong fixed-proof global gap.

Fix rational c>0 with 2c<min(A,beta) and c<delta; keep original A,beta,delta. Set s=floor(c floor(log2 m)), N=2^s, k=N/2 for large m. Work over GF(2^s), using the first monic irreducible binary polynomial of degree s (enumerate candidates; repeated squaring x^(2^i) mod candidate and gcd with x for the standard test: gcd(candidate,x^(2^i)-x)=1 for all 1<=i<=floor(s/2), with degree one handled separately). A reducible monic polynomial has an irreducible factor of degree at most s/2; it divides x^(2^i)-x for its degree i. Thus the test is exact and construction costs O(N poly(s)) bit work, ordinary field operations poly(s); no random field setup or oracle.

The native residual relation asks for a polynomial P(X) of degree <k, i.e. exactly k field coefficients, satisfying
   P(a)=a^k for ALL a in GF(2^s).
Every fixed P agrees at <=k positions since a nonzero monic polynomial X^k-P(X) has at most k roots. Hence maximum fixed-proof acceptance for one uniform a is <=1/2 (exactly 1/2: for any k distinct a, choose P=X^k-product(X-a)). Independent B queries checked against a globally fixed P have pass probability <=2^(-B).

Now fix ANY values of the r highest-degree coefficient slots of P in advance, for 0<=r<=k. Write P=H+L with H the fixed high part, deg L<k-r. For EVERY batch of <=k-r distinct points, Lagrange interpolate the target a^k-H(a) on those points, extending with zero coefficients as necessary. One P obeys all pins and all selected equations simultaneously. Repetitions impose no extra restriction. Thus every sampled batch of <=k-r points has a fully consistent response after its points are revealed, even for every allowed common prefix pin string. Acceptance becomes 1. No cross-batch binding follows from within-batch consistency. This is a high-arity evaluation relation, not a constant-query PCP counterexample; does not refute PCP theorem or any valid binding protocol.

Actual U2184 source embedding: fix one ordinary Sigma2 L_RS(m,v) ignoring v, first choice dummy, universal choice k*s physical coefficient bits; construct the field, test ALL N equations by Horner evaluation, return NOT(all equations hold). All setup and choices fit m^(2c+o(1))<m^A; full field cost m^(c+o(1)), all verification m^(2c+o(1)). Choose fixed pair (L_RS, dummy Pi3). On its actual positive-density progression D'=exists v L_RS=1, Q1 genuinely TRUE, and the exact native complement has existential polynomial response and requires ALL equations. No new source family or alteration to original generator. On that slice consider a proposed H_batch:
  exists v: r leading coefficients
  forall u: list of B field elements (duplicates allowed)
  exists z: k-r remaining coefficients
  R_batch: validate all, construct actual field, check P(a)=a^k
           for every selected a, using combined fixed and late coefficients.
Reject off the exact selected code pair. Let B<=k-r (e.g. r=k/4, B=k/4 for large s). Physical first/universal/last tapes and complete field and verification work have kappa<=c/A, alpha<=c/A, f<=2c/A up to subpower, so Af<beta and A*kappa<delta. Same machine peak space O(N polylog m), cumulative mutable footprint bounded by T*S. This game ACCEPTS every sufficiently large source on its selected slice, all of which are TRUE. Therefore it is not family-sound even though the proposed high clocks hold. For illustration c=.30, A=1.21, beta=.98,delta=.61 give f<=.496, kappa<=.248. This is a failed actual candidate, not acquisition. A semantic algorithm recognizing the impossible degree equation rejects cheaply; no lower bound against such algorithms. The slice is not the final jointly fixed U2260 progression. The counterexample refutes only generic replacement of globally consistent proofs by local-batch existential responses, including the idea that fixed-proof gap alone supplies the U2305 quantifier order.

## 4. Collapse-dependent acquisition attempt and exact remaining edge
MARKED CONTRADICTION: assume P=NP. Fix actual ordinary polynomial SAT and QBF2 implementations, their time/space exponents, and finitely many fixed PH evaluators BEFORE fractional scales. The explicit Q1 NO language has an NP proof system and PCPs by Dinur (fixed proof). This does not give subunit physical verification time, short complete first tape, or inexpensive deterministic proof-bit decoder. If a compact proof representation could supply those and the requisite fixed-proof gap with nu+rho<1, section 2 shows such a family-wide construction is impossible: it would already produce a subunit ordinary Sigma2 NO verifier. If instead the proof is delayed and supplied as short literal replies, the logarithmic-reply corollary excludes the desired sound gap whenever nu+b+rho<1. Allowing a long response with arbitrary consistency within a sample does not repair the gap, by section 3. A valid protocol with long sparse semantic responses and provably source-correct gap is not excluded. No generic exponent for computing those responses or preserving global binding follows from collapse. A fully paid exact SAT evaluation of the actual high residual still costs its fixed polynomial exponent on the actual explicit residual. END MARKED CONTRADICTION.

Exact baseline (unconditional): H_native chooses dummy first existential; universally chooses actual full D' first tape; existentially chooses actual full D' second tape; returns NOT R_D' with the original totalized interpreter. It is sound and complete, kappa=0, alpha<=1, f=1 upper bound, failing Af<beta. The deterministic explicit QBF2 evaluator under collapse has upper bound M^max(1,P2) up to subpower, dummy tapes. No successful subcritical H acquired. In particular no new same-H tail optimization asserted. Current peer U2319 coin recycling can reduce rho for its declared boundary-state controller, but no corresponding acquired state or controller here; U2317/U2318 provide scoped native replay exclusions, not high coverage. Next smallest target: derive a source-correct gap protocol for unchanged Q1 with late semantic responses whose actual feasibility cannot be replaced by the cheap dense bank above; prove actual fixed R_H, simultaneous high clocks and genuine-FALSE coverage, before any low coverage claim.

Barriers: direct Q1 diagonal uses ordinary totalized codes and finite counting; it does not imply unrestricted SAT lower bounds or deterministic FLMV exclusions. It may be formulated in matched oracle models with appropriate code access, but no relativizing proof of P!=NP, no natural-proofs largeness/usefulness property and no algebrization bypass established. Interpolation is algebraic, not evidence of a nonalgebrizing step. No cryptographic assumptions, ETH/SETH, free oracle, exact counting from collapse, or hidden proof length.

## 5. Exact finite audit
Executed Python tests (not full native asymptotic compiler). Exhausted all 65,536 binary 4-by-4 response relations, all 20 size-three multiset banks, verifying max covered seeds >= exact expected coverage; 59,411 dense-fraction cases, 61 <=1 nonempty-row soundness controls. Exhausted all 4,114 coefficient vectors over GF(2), GF(4), GF(8) with k=N/2 (2+16+4096), all leading-pin values and subsets of size <=k-r: 12,031 successful pin/batch checks and 44,971 failing just-above-threshold controls (5+47+11979; 3+70+44898). Exact counts, zero discrepancies. Reproduction:

```python
from itertools import product, combinations_with_replacement
from collections import Counter, defaultdict
banks=[sum(1<<i for i in set(t)) for t in combinations_with_replacement(range(4),3)]
cnt=dc=tc=0
for rows in product(range(16),repeat=4):
    best=max(sum(bool(row&b) for row in rows) for b in banks)
    expected_num=sum(4**3-(4-row.bit_count())**3 for row in rows)
    assert best*4**3>=expected_num
    cnt+=1
    if sum(row.bit_count()>=2 for row in rows)>=2:
        assert best>=2
        dc+=1
    if sum(bool(row) for row in rows)<=1:
        assert best<=1
        tc+=1
print(cnt,dc,tc,len(banks))
def mult(a,b,s,mod):
    out=0
    while b:
        if b&1: out^=a
        b>>=1; a<<=1
        if a&(1<<s): a^=mod
    return out
def powgf(a,n,s,mod):
    out=1
    while n:
        if n&1: out=mult(out,a,s,mod)
        a=mult(a,a,s,mod); n>>=1
    return out
def ev(co,a,s,mod):
    out=0
    for b in reversed(co): out=mult(out,a,s,mod)^b
    return out
def subsets_mask(mask):
    x=mask
    while True:
        yield x
        if not x: break
        x=(x-1)&mask
def audit(s,mod):
    N=1<<s; k=N//2; target=[powgf(x,k,s,mod) for x in range(N)]
    cov=[defaultdict(set) for _ in range(k+1)]; hist=Counter()
    for co in product(range(N), repeat=k):
        mask=sum(1<<x for x in range(N) if ev(co,x,s,mod)==target[x])
        hist[mask.bit_count()]+=1
        assert mask.bit_count()<=k
        ss=set(subsets_mask(mask))
        for r in range(k+1):
            cov[r][co[k-r:]].update(ss)
    checks=0; above=0
    for r in range(k+1):
        for pin in product(range(N),repeat=r):
            masks=cov[r][pin]
            for mask in range(1<<N):
                if mask.bit_count()<=k-r:
                    assert mask in masks
                    checks+=1
                elif mask.bit_count()==k-r+1 and mask not in masks:
                    above+=1
    return N,k,hist,checks,above
for s,mod in [(1,3),(2,7),(3,11)]:
    print(audit(s,mod))
```

Status: unconditional scoped exclusion and actual source counterexample; no high acquisition, no low acquisition, no separation.
