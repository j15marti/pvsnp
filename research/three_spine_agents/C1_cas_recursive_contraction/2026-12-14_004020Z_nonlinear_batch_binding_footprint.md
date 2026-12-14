# CAS-C1: Sharp nonlinear batch-binding capacity and observation footprint on unchanged Q1

UTC iteration identifier 2026-12-14 00:40:20. **P versus NP OPEN.** Scoped unconditional theorem and counterexample to one proposed hereditary high acquisition. Not a lower bound against ordinary unrestricted high verifiers.

## 1. Intake and reason for this iteration

Read current AGENTS.md, targeted README opening, registry relevant U-numbers and recent tail through U2328, the shared coordination directive, original U2184, U2260, U2268, U2271, U2275, U2276, U2284, U2323, U2328 and historical pnp U1063 (relevant portions; no archive-wide recertification). U2323 characterizes affine commitments; U2328 shows that constant-arity fixed-proof gaps do not survive late batches, even with exact SAT. The tempting next high-acquisition inference is that arbitrary nonlinear short commitments evaluated via a recursively contracted collection of exact local queries will bind the late response. The theorem below separates semantic commitment length from the observation cost of that particular acquisition route, and gives an actual original-scale counterexample with only logarithmically many late response bits. No new low interface is substituted for the actual high acquisition.

Original sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2320 https://github.com/j15marti/pvsnp/blob/5179164ea4eba68dcc624697dd0f735e0dff8a79/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_235603Z_dense_response_gap_and_polynomial_batch_audit.md
- U2323 https://github.com/j15marti/pvsnp/blob/e84546946e2914baf870aad57716ee00e30b50ae/research/three_spine_agents/A4_cas_universal_adversary/2026-12-14_001023Z_affine_batch_binding_rank.md
- U2328 https://github.com/j15marti/pvsnp/blob/4fa893cf5f8cf047916802668dfd14a47c7cf8a4/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_003531Z_constant_query_gap_late_batch_counterexample.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged channels only; no obsolete SAT time-space boundary).

Primary literature independently inspected visually: Dinur, The PCP Theorem by Gap Amplification, https://www.cs.toronto.edu/~toni/Courses/PCP/handouts/pcp-dinur.pdf p.2 Theorem 1.1, fixed-proof soundness; Golowich, New Explicit Constant-Degree Lossless Expanders, https://arxiv.org/pdf/2306.07551 p.2 Theorem 2; Williams, Self-Improvement for Circuit-Analysis Problems, https://people.csail.mit.edu/rrw/stoc-self-improvement.pdf p.1375 Theorem 1.1 (requires its own explicit exponential-size circuit speedup premise and model); Buhrman–de Wolf, Complexity Measures and Decision Tree Complexity: A Survey, https://homepages.cwi.nl/~rdewolf/publ/other/tcs.pdf p.1 adaptive query model. Classical covering and all-positive decision-tree adversaries credited. No literature-priority claim.

## 2. Sharp nonlinear binding theorem (unconditional)

Let X be a nonempty finite domain of actual complete responses, let S_1,...,S_N be arbitrary subsets of X, with empty full intersection. Let g be the minimum cardinality of a subcollection with empty intersection. Fix integer B>=1, with every genuine batch of at most B distinct indices selectable. For a fixed total map C:X -> W, consider the candidate late-response game

    exists w in W forall J subset [N], |J|<=B exists x in X:
        C(x)=w and x belongs to every S_i, i in J.

The map may be nonlinear, nonuniform and source-specific in this mathematical theorem. It is fixed before w and J, and must be a function of the SAME x, not of a different late completion or J. All legal w are allowed; empty cells cannot win because even an empty batch needs a response. This game is a proposed admission for global feasibility. A binding map rejects this inconsistent source iff no w wins.

Theorem:
(a) The exact minimum number of nonempty map cells needed to reject is ceil(g/B); hence the minimum number of fixed-length root bits is ceil(log2(ceil(g/B))).
(b) Impose an observation restriction on the map evaluator: its only dependence on x is through adaptive inspection of the actual truth bits 1[x in S_i]. It may know the complete source independently of x, perform arbitrary deterministic computations and use prior observed bits, but no raw x reads, x-dependent address hints, semantic aggregates with uncharged support, or other x-dependent information. Count distinct block indices inspected along an evaluation. The exact minimum worst-case observation footprint of a rejecting map is max(0,g-B).
(c) Both optima are simultaneously attainable (as mathematical constructions, not efficient source acquisition). The lower bound in (b) extends to adaptive queries which return any deterministic function of the truth bits on their selected supports, if the entire union of those supports is counted. Arbitrary computation on already observed bits does not decrease that union.

Proof (a). For each nonempty cell X_w, rejection implies some genuine batch J_w with X_w intersect (intersection_{i in J_w} S_i) empty. The union of all J_w is inconsistent: a response satisfying that union would belong to some cell and satisfy its own killing batch. Thus g <= sum_w |J_w| <= B*|im C|. Conversely partition a minimum inconsistent subcollection into ceil(g/B) nonempty groups of size <=B. Define C(x) as the first group in which some constraint fails. At least one exists for every x. The chosen group kills its cell, so all roots lose.

Proof (b). If B>=g the constant map rejects with no observations. Otherwise suppose every actual evaluation inspects <=Q<g-B indices. Feed the map evaluator the all-positive observation vector (every inspected truth bit is 1). At every prefix using <=Q indices there is a real response satisfying all these blocks, since Q<g. Hence the transcript cannot go outside the claimed bound on actual inputs or fail to halt within its actual uniform worst-case clock: each next operation is determined by an actual extension. In the support-query version record each query's complete selected support, and return its value on the all-one support vector. If the next support would exceed Q, the preceding real extension triggers the same support request, contradicting the bound. Obtain a fixed label w_* and a set P of <=Q indices. For EVERY genuine batch J, |P union J|<=Q+B<g, so there exists x_J satisfying P union J. Its evaluator follows the exact same all-positive transcript and produces w_*. Therefore w_* wins every batch. Contradiction.

Proof (c). For g>B, partition a fixed minimum inconsistent collection into groups with the last group of exactly B and the earlier groups totaling g-B, each of size <=B. Inspect earlier constraints in order, return the group of the first failure, and if none fails return the last group. This map is rejecting, uses at most g-B observations, and has at most ceil(g/B) nonempty cells (part (a) forces equality). If g<=B the single full killing batch suffices. All results are exact for arbitrary finite constraint sets, without affine assumptions. QED.

The upper construction does NOT cheaply acquire a minimum inconsistent collection in general. The map's root bits do not measure its evaluation cost. If X has a globally satisfying response then every fixed map has a winning root; this is independent of the observation restriction.

## 3. Consequences for actual sources, not an unrestricted solver lower bound

On the actual fixed U2320/U2323 TRUE polynomial-evaluation slice g=k+1, so nonlinear commitment capacity drops from U2323's affine rank ceil((k+1)/B)-1 to ceil(log2(ceil((k+1)/B))) bits, BUT an observation-only rejecting map still needs max(0,k+1-B) native constraint observations in the worst case. This uses U2323's exact source, not a reencoding that changes truth. On the U2328 far RHS, g>=floor(mu*N)+1 for the ternary constraints, so the analogous frozen-RHS observation floor is linear if B=o(N), despite constant fixed-proof gap. The latter statement is only for the frozen RHS: a full high game with a universal RHS requires one shared root across RHS values; a separate w_* for each RHS does not establish global false admission.

A new strict original-scale counterexample avoids that quantifier problem and avoids a long final tape. Keep the exact U2184 A>1, 0<delta<beta<1 and original code-pair enumeration and decoders. Choose a fixed rational a with beta<a<A. Set d(m)=floor(log2(floor(m^a))) and N(m)=2^d=m^(a+o(1)). These integers can be computed by fixed rational integer arithmetic in polylog(m) bit operations. Fix the actual low Sigma2 code L_forbid(m,v):

    ignore v and the first existential tape (dummy);
    universally choose exactly d(m) bits x;
    flag = 0;
    for i=0,...,N(m)-1:
        flag = flag OR [x=i];
    return flag.

The code executes the ordinary bounded-word loop; no semantic shortcut is used to define its native blocks. Its branch time is O(N polylog m)=o(m^A) and all universal bits are paid. If the interpreter must read the ignored v, charge m^delta too, still below m^A. Fix dummy B0; select actual enumeration index j of (L_forbid,B0). On every sufficiently large m with nu_2(m)=j, original U2184 gives Q1(m) TRUE iff exists v L_forbid(m,v), which is TRUE. This is one positive-density fixed code progression, not a change to either decoder. The actual native complement predicate is exists x AND_{i=0}^{N-1}[x!=i] (with ignored choices as prescribed). S_i={x:x!=i} and g=N exactly. These are the actual native conjunction checks of this chosen low-code matrix, not claimed literal physical clauses of the robust compiled Q1.

Attempted high:
    on this selected code, choose common label w;
    universally select a genuine batch J of at most B indices;
    existentially choose d(m)-bit x;
    return [C(m,x)=w] AND all selected actual [x!=i].

Enforce exact physical padding; optional malformed batch codes may pass after mandatory guards; every genuine J must be selectable. Off-slice reject. The map C is fixed before all batches, total on the legal responses, evaluated only via the observation interface in section 2. If its whole native observation footprint Q plus B is less than N, there is a common winning label although the actual Q1 is TRUE. Therefore this candidate is unsound. For example under the proposed high strict f with Af<beta, any explicitly charged implementation in this observation interface has Q,B<=M^(f+o(1)) (polylog word packing harmless), hence Q+B=o(N) because a>beta. The late full response itself has only O(log M) bits, so the failure is not caused by an oversized existential response tape. Even arbitrarily many possible labels do not save the cheap observation-only evaluator. The actual lower bound here is Q+B>=N, a restricted observation-footprint bound; an ordinary machine could directly use the raw x bits.

Sharp countercontrol on exactly this source: use the direct map C(m,x)=x, B=1. For every w the genuine singleton J={w} defeats its cell; every root loses. This has O(polylog M) branch time including actual source/code guard, d-bit root, universal index, d-bit response, direct comparisons, and counter computation; space O(polylog M) bits and cumulative writable bit-time polylog M on the same realization. It does NOT inspect N predicate bits and is outside the observation-only hypothesis. It rejects only this TRUE slice, rejects off-slice, and acquires no FALSE coverage. More generally group the actual indices into batches and compute their label directly from x. Thus the proved floor cannot be promoted to a lower bound for unrestricted nonlinear maps, ordinary circuits, arbitrary H, or all possible hereditary methods.

## 4. Marked collapse attempt and finite hereditary cost audit

MARKED CONTRADICTION: assume P=NP. Fix actual ordinary deterministic algorithms for SAT, QBF2 and any finitely many fixed PH services being used, with their actual finite exponents p_j and space exponents s_j, before choosing fractional residual scales. The attempted acquisition is a deterministic hereditary evaluator of a common nonlinear commitment, whose dependence on the late response is solely via actual block truth bits or exact computed functions of explicitly selected supports. One would shrink each residual to children and solve the resulting explicit small queries by the fixed evaluators, not by free oracle access.

For a fixed finite set of channels, if local new support observations on an n-block residual are <=n^(a0+o(1)), child counts <=n^(c_j+o(1)), child physical block counts <=n^(theta_j+o(1)), theta_j<1, and each child accesses only its declared actual blocks, then a serial depth-L computation on the SAME response has total support (even counting duplicates as work) bounded by the recurrence

    t_{i+1}=max(a0,max_j(c_j+theta_j*t_i)),
    t_0 = p0 (any fixed finite upper exponent of the charged base work);
    t_* = max(a0,max_j c_j/(1-theta_j));
    t_L <= t_*+theta_max^L*(p0-t_*)_+.

Proof by induction: c_j+theta_j*t_*<=t_*; use fixed depth, so all subpower factors remain subpower. This is the charged U1063 finite recurrence, not a new recurrence claim. All deterministic local calculations, query formation, input reading, failed attempts, parsing, route work, output, witness acquisition if algorithmic and actual evaluator calls must additionally fit the time cap (the observation bound alone is not a time upper bound). If local work exponent is a_T and the above child multiplicities and physical sizes are also bounds on actual complete encoded work, substitute a_T and actual leaf time exponent in the same recurrence. On a serial depth-first realization with retained local buffers exponent sigma, one live child, and child physical length exponent <=theta_max, the space recurrence is s_{i+1}=max(sigma,theta_max,max_j theta_j*s_i); use the actual leaf s0. Cumulative mutable bit-time <= (T+1)(S+1) in that same realization; no claim about a distinct circuit-move model. No total work/space cap follows merely from counting block supports.

For the actual section 3 slice, ANY map evaluated this way with sublinear total footprint in N, and batches B=o(N), is unsound by section 2. In particular t_*<1 and sufficiently deep fixed cutoff, chosen after p0, cannot achieve a rejecting observation-only map. If a purported derivation uses different late responses for the recursive children, the common C(x) semantics is no longer implemented (U2328 also shows the loss of global consistency). If a purported small exact PH query uses the raw x or computes a new global aggregate without enumerating its support, it is not subject to the theorem; it must be independently proved source-correct and fully charged. This is the meaningful escape on the concrete slice, but not provided on arbitrary actual diagnostic codes by collapse.

Hypothetical polynomial algorithms can decide explicit local SAT and evaluate functions of already acquired local values. They do not invalidate the all-positive indistinguishability argument on this interface. Nor does their existence give a cheap general raw-response-dependent binding map, a sound alternative H on the complete family, or the same-H low coverage. U2284's actual all-FALSE high acquisition is still a fixed exponential-rate acceleration on the descriptor, not a polynomial-time claim on a short descriptor. Williams Theorem 1.1 has a separate explicit large-circuit premise and matching model; it does not supply this acceleration by itself. END MARKED CONTRADICTION.

## 5. Finite exact audit (executed)

Enumerated all 2^(3*4)=4096 truth matrices of 3 response words and 4 constraints, all 2^(4*3)=4096 matrices of 4 responses and 3 constraints, and 500 seeded random matrices of 6 responses and 6 constraints. For each inconsistent system:
- independently compute g by enumerating subsets;
- enumerate ALL set partitions of X, testing each cell for a genuine killing batch, obtain minimum cell count;
- dynamic program over possible-response subsets, allowing a leaf precisely when one genuine batch kills that subset, otherwise minimize 1+maximum child depth over all nontrivial predicate queries;
- compare for every integer B from 1 to N with the exact two formulas.

Results: 3375 inconsistent (3,4) systems / 13500 cases; 2401 inconsistent (4,3) systems / 7203 cases; 471 inconsistent random (6,6) systems / 2826 cases. Total 6247 inconsistent systems, 23529 exact (system,B) comparisons of BOTH optima, zero discrepancies. This is finite logic testing, not a benchmark or independent proof of the asymptotic resource statement.

Reproduction (Python 3):
```python
from functools import lru_cache
from itertools import combinations, product
import random

def partitions(mask):
    if not mask:
        yield (); return
    low=mask & -mask
    rest=mask ^ low
    sub=rest
    while True:
        for tail in partitions(rest ^ sub):
            yield (low | sub,) + tail
        if not sub: break
        sub=(sub-1)&rest

def audit(n,k,systems):
    full=(1<<n)-1; parts=list(partitions(full)); ins=cases=0
    batches={b:[J for size in range(1,b+1)
                for J in combinations(range(k),size)] for b in range(1,k+1)}
    def meet(s,J):
        out=full
        for j in J: out &= s[j]
        return out
    for s in systems:
        if meet(s,range(k)): continue
        ins+=1
        g=next(b for b in batches if any(meet(s,J)==0 for J in batches[b]))
        for b,js in batches.items():
            meets=[meet(s,J) for J in js]
            good=lambda cell:any(not(cell&v) for v in meets)
            cells=min(len(p) for p in parts if all(good(cell) for cell in p))
            @lru_cache(None)
            def depth(cell):
                if good(cell): return 0
                return 1+min(max(depth(cell&v),depth(cell&~v))
                             for v in s if (cell&v) and (cell&~v))
            assert cells==(g+b-1)//b
            assert depth(full)==max(0,g-b)
            cases+=1
    return ins,cases
for n,k in [(3,4),(4,3)]:
    print(n,k,audit(n,k,product(range(1<<n),repeat=k)))
rng=random.Random(416)
print(6,6,audit(6,6,([rng.randrange(64) for i in range(6)] for _ in range(500))))
```

## 6. Open edge, scope and next smallest target

The proof rules out the specific inference "short nonlinear commitment + recursively inexpensive exact local observation-only evaluator implies a sound late-batch high game". It also gives exact joint capacity/observation optima rather than extending the affine rank bound to arbitrary nonlinear maps. The direct-map countercontrol shows why no unrestricted high lower bound follows. The observation theorem is combinatorial and persists with matched auxiliary services that depend only on observed truth values; it neither bypasses relativization nor establishes a nonalgebrizing hinge. No constructive large circuit property separating arbitrary polynomial-size circuits is claimed; natural-proofs barrier not bypassed. No deterministic FLMV time-space exclusion invoked for an alternating diagnostic. No ETH/SETH, cryptographic premise, counting oracle or free access.

Next target: derive, from the actual fixed collapse-dependent algorithms, a raw-response-dependent global binding predicate or another independently sound high admission on the unchanged diagnostic grammar with complete actual cost f,kappa,alpha and Af<beta, A*kappa<delta. A sufficient binding design must avoid the all-positive transcript phenomenon on the actual long native code matrices without evaluating the full parent-scale predicate. It must also admit a genuinely satisfying native response for EVERY required universal choice, with one physical common root before them. This is open. Only once a genuine family-sound complete H is acquired can U2260/U2268/U2271 or the U2316/U2324 same-H low compilers be invoked; no low coverage is established here. Both acquisition premises remain open. No separation.
