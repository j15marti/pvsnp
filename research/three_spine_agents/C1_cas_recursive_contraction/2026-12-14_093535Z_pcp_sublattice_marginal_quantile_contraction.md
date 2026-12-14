# CAS-C1: Sublattice marginal quantile contraction of the actual PCP proof
UTC identifier 2026-12-14 09:35:35. P versus NP OPEN. Unconditional finite rounding theorem and scoped ordinary compiler implications, not acquired high coverage or a literature-priority claim.

## 1. Intake and decision
Read current AGENTS.md, targeted unconditional index and tail through U2462, coordination directive, original U2184/U2260/U2268/U2271/U2275/U2276/U2412/U2442/U2450/U2456/U2462 and historical pnp U1063 (targeted sections, not archive-wide recertification), and PIAC library note sections 1–10 plus supplied operative statements. U2450's exact symbolic meet/join update can take arbitrarily many rounds; investigate a different sufficient contract, using coordinate marginals and BOTH meet and join closure, rather than a convergence hypothesis. The entire output will be a deterministic static proof for the literal U2412 high matrix. Neither the actual compact marginal representation nor sufficiently good source-authenticated local relations is acquired.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2442 https://github.com/j15marti/pvsnp/blob/431ae232228745826dcbb387ec2be78c2ab0f9bf/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_081125Z_lattice_height_threshold_pcp_high.md
- U2450 https://github.com/j15marti/pvsnp/blob/6f72c171212801fce690303f4ed3cf2272829978/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-14_084210Z_symbolic_lattice_bound_round_compiler.md
- U2456 https://github.com/j15marti/pvsnp/blob/53b390d3d04c0d119caa7da6d47404949f5645a6/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_090450Z_canonical_treedepth_pcp_high.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex
Primary literature: Kun, O'Donnell, Tamaki, Yoshida, Zhou, Linear programming, width-1 CSPs, and robust satisfaction, ITCS 2012, https://www.ias.edu/sites/default/files/math/csdm/10-11/gkun_linear_programming_robustly_decides_width_1_csps.pdf , PDF pp5–6 visually checked (Theorem 5, Theorem 6 and lattice operation). The classical LP rounding and lattice robust-decision results are credited; their explicit-instance algorithm does not imply a compact succinct marginal sampler. The specific Boolean sublattice quantile identity below follows directly from finite lattice closure and is not a claim of a new general CSP approximation result. U2412's efficient PCP source theorem and Hoeffding union bound credited.

## 2. Exact sublattice quantile theorem (unconditional)
Let J be a finite set of Boolean coordinates. Retained seed s of weight mu_s has a finite ordered scope U_s of distinct coordinates, at most h, and a nonempty relation R_s subset {0,1}^{U_s} closed under coordinatewise AND and OR. Total seed weight (including declined seeds) is one, lambda=sum retained weights. Every assignment satisfying R_s must cause the ACTUAL verifier to accept s. Choose arbitrary common numbers p_j in [0,1], independent of s. Write
 d_s=dist_1(p restricted to U_s, conv(R_s)), Delta=sum retained mu_s*d_s.
For a single common t in (0,1], set x_t(j)=1 iff p_j>=t. Then
 E_t[actual acceptance of x_t] >= lambda-sum_s mu_s min(1,d_s) >= lambda-Delta.
For perturbed marginals p'_j with |p'_j-p_j|<=xi, the same formula holds with d_s+|U_s|*xi, so some single static proof has score >=lambda-Delta-lambda*h*xi. No iterative closure, lattice height, constraint degree, ball size or global joint distribution is required.

Proof: if q is in conv(R_s), choose a probability distribution on its finite tuple set with marginal q. For each t>0, consider all nonempty subsets A of tuples of total probability >=t. The coordinatewise OR of the coordinatewise ANDs of all tuples in A is in R_s by both closures. Its jth bit is 1 exactly when the total probability of tuples having j=1 is at least t: that set itself witnesses the forward construction, and any A contributing a 1 has total weight <=q_j. Thus Q_t(q) is in R_s for EVERY t in (0,1]. Choose q minimizing L1 distance (compact convex hull). Under common uniform t, the two threshold bits disagree with probability |p_j-q_j|. Union bound gives local failure probability <=min(1,d_s), independent of how q was chosen separately for each s. Sum weights. The perturbed bound uses the triangle inequality. Empty scope with nonempty relation contributes zero loss. No independence between coordinates or constraints is used.
Exact converse for this universal quantile property: if for every q in conv(R), every common threshold yields a tuple in R, take equal distribution on any two tuples x,y. Threshold 1/4 gives x OR y; threshold 3/4 gives x AND y. Hence both closure laws are necessary as well as sufficient for this statement. This does not exclude other rounding rules.
If local distributions nu_s are easier to specify, and each has probability >=1-epsilon_s of lying in R_s, then conditioning on acceptance changes each marginal by <=epsilon_s (if epsilon_s<1), so d_s <=sum_j |p_j-E_nu_s x_j| + |U_s|epsilon_s. The direct distance contract is sharper; only scalar marginals of local distributions matter. No global LP solution or explicit distribution table required.

## 3. Actual U2412 source and physically compact marginal acquisition
Fix the literal U2412 source-correct proof-oracle V on binary m, Q1 unchanged, M=m^(A+o(1)), n=bitlength(m). V has soundness <=1/3 for actual TRUE Q1 against every static proof and required accepting proof threshold 2/3. A retained seed's R_s can be the exact acceptance relation on its distinct all-path scope when that scope fits h=poly(n) (constant-query specialization gives constant scope); alternatively one sufficient nonempty relation on h explicit coordinates with source sufficiency proved. No claim every seed admits this. Optional common signed polarity map is allowed by changing coordinates before rounding and undoing the same fixed sign at every read. More generally a physical layout/decoder may map each actual proof address to a deterministic Boolean function of poly(n) latent bits; scope then lists the relevant latent bits and source sufficiency means every total latent assignment whose restriction lies in R_s accepts the actual replay. Charge complete K and decoder, scope, all hypothetical addressed aliases. To authenticate one sufficient relation on complete explicit input (m,K,s), counterexamples to closure are two accepted tuples and a failing AND or OR. Counterexamples to sufficiency are one local tuple and a consistent rejecting adaptive replay, with decoder evaluated on the supplied values, repeated coordinates identified and all actual accessed latent bits assigned consistently. These are polynomial witnesses if all explicit template generation and decoder work are polynomial in that complete input and n. Use a fixed coNP filter under these premises; for literal small scopes exact replay/table checks suffice. Soundness of final H does not rely on this filter or trusting K; it runs literal actual V.

Common physical data K includes an ordinary circuit S(j,r,w), all ports including random r of width poly(n) and witness w, signed/layout decoder if used, and any template-generation data. Define
 p_j=Pr_{uniform r}[exists legal w S(j,r,w)=1].
There is no global joint distribution promise for the local tuples. The sampler's implicit bits on each r are static functions of j. They need not satisfy most constraints; only their scalar means must satisfy the stated local distance contract. Number of latent coordinates <=2^{poly(n)}. Choose xi=1/[max(1,n)*max(1,h)] (or a smaller inverse polynomial). For N=ceil((ln(2|J|)+1)/(2 xi^2))+1, independent r_i and Hoeffding give some ONE list r_1,...,r_N approximating every p_j simultaneously within xi. N=poly(n); full list is poly(n) physical bits. The empirical p'_j has denominator N. Quantile thresholds reduce exactly to k/N for 1<=k<=N because p'_j are multiples of 1/N. Hence there exist one fixed list and one fixed k giving actual score >=lambda-Delta-lambda*h*xi. No algorithm to find the list or k asserted. Hardwire both before all future actual high challenges; no new prover choice after a challenge. This is a static circuit existence statement on a fixed source, not a uniform protocol derived from a nonuniform argument.

Optional local distance test on explicit rational marginals: by Caratheodory, a point in conv(R_s) has a mixture supported on <=h+1 actual tuples. If rational p and rational tolerance d permit a point of L1 distance <=d, a rational feasible solution with polynomial bitlength follows by taking a basic feasible point of the small rational polytope in the mixture weights and L1 slack variables, using bounded determinant bitlength. Thus one fixed NP predicate guesses <=h+1 tuples and rational weights and checks the true template and distance. This does not acquire the common sampler or the mass of successful seeds. Do not conflate independently selected local distributions with a common set of marginals.

## 4. Marked contradiction attempt and full finite evaluation recurrence
ASSUME P=NP. As in U2412, first fix actual ordinary explicit QBF2 and Circuit-SAT solvers and their finite exponents; fix the actual PCP V via the efficient PCP theorem on the complete descriptor-language computation. Fix actual ordinary algorithms for the pinned S satisfiability and optional template/distance languages. Define p as an actual time exponent for pinned SAT on full physical K with j,r and all w ports; let a_* be a sufficient fixed ordinary encoded circuit exponent for the deterministic pinned-S decision on that full input, including ordinary circuitization, encoding and access conversion. Then choose common-data exponent d and root cap rho with a_*d<rho and A*rho<delta. No assumed convenient value of a_*.

Pseudocode for ordinary proof bit:
  B(j):
    count=0
    for i=1..N:
       materialize actual pinned query S(j,r_i,w)
       count += fixed ordinary exact SAT(pinned query)
    return count>=k
  (For latent layout, call the same rule for each poly(n) needed bit and apply actual decoder; for signed bits undo the sign.)

This is an ordinary deterministic computation, not a SAT gate in final B. At each selected bit, U=soft-O(|K|+poly(n)) fully explicit query length. For i=0..N-1, T_(i+1)<=T_i+U^{p+o(1)}+soft-O(U), with T_0=soft-O(U+N*|r|). Depth-first one-query live space <=soft-O(U+N*|r|)+U^{p+o(1)}. Thus per bit T,S<=M^{pd+o(1)} (up to fixed encoding slack). The fixed ordinary circuit realization can alternatively use N copies of the actual pinned-S decision circuit on padded physical query length, with K and r_i hardwired, and binary count/comparison. All copies, wires, ports, layout operations, full sample and threshold bits are paid; encoded size <=M^{a_*d+o(1)} with a_* chosen also to dominate decoder cost. Uniform circuit construction when requested may be paid at its actual polynomial compiler exponent; here only existence of B is used as an existential high root. No algorithmic acquisition of K, sample list or k claimed. For deterministic S without witness w, direct circuit copies give exponent d (up to subpower overhead) unconditionally, without SAT solver. This replaces U2450's unacquired repeated current-scale lattice updates by a fixed one-stage contraction conditional on marginals. There is no universal hereditary splitter; U1063's serial fractional recurrence is not used to pretend a same-scale SAT call shrinks. Collapse does real work only in ordinary exact evaluation of the small explicit one-sign sampler and in U2412's source PCP acquisition.

The required high root is v=(deterministic B with ignored witness ports, original shift generators). Its actual R_H is unchanged from U2412: validate all root formats and clocks; replay actual amplified V for each shifted seed with universal claimed answers; accept on actual hypothetical accepting replay or a failed claimed-one receipt; otherwise select a claimed-zero actual address with B=1. Every B evaluation is now deterministic. The same-H low performs exactly these steps and tests all polynomial(n) possible claimed-zero occurrences with canonical ignored witness, then ORs the answers. This is exact exists z R_H for every legal deterministic root; reject nondeterministic or malformed roots rather than change the high code. Common c empty (or a constant mode bit), before all u. Thus low sound even on malicious roots and exact coverage for constructed B. With slack and caps f=kappa=alpha=q=rho; whole first tape includes B, original shifts and padding as U2260 prescribes. q<1, Af<beta, A*kappa<delta. Low physical exponent e=max(delta,Aq). On the actual fixed (L,complement H) progression, D'<=H<=1-D', hence D'=0 and Q1 genuinely FALSE; joint coverage would force D'=1. This cannot be concluded from collapse because neither common K nor lambda-Delta>2/3 is proved on required FALSEs. END marked contradiction.

## 5. Adversarial controls and actual missing edge
(1) Exactly-one relation {100,010,001} has a distribution supported entirely on satisfying tuples with all marginals 1/3. Every common threshold gives 111 or 000, both rejected; score zero. Appending a fresh always-satisfiable exactly-one check to an actual source-gap verifier preserves perfect completeness and cannot increase soundness, but its accepting relation lacks the closure needed here. This is a source-preserving wrapper countercontrol, NOT a statement about the unchanged literal V's actual relations. Other static proofs solve the module trivially.
(2) Even when BOTH closures hold and a global satisfying assignment exists, independently solving local constraints and averaging their marginals fails. With equal seed weights, require x=y in one seed and x=1 (read both x,y) in the other. The common satisfying assignment 11 exists. Lexicographically first local satisfying tuples are 00 and 10. Their occurrence-averaged marginals are (1/2,0). Every common threshold satisfies exactly one of the two tests, so score 1/2. The sum of the weighted L1 distances is 1/2. Both seed tests can be appended with an independent mode bit to an actual source-correct PCP; perfect completeness is preserved by dummy 11 and soundness cannot increase. Thus even exact local SAT search from P=NP does not produce the required common marginals by this proposed averaging rule. This is a precise failure of an actual candidate acquisition, not a general lower bound.
(3) Exact threshold converse shows why meet-only U2450 cannot be substituted for BOTH closure here. The new method avoids slow convergence only within its own stronger structural premise. It does not show that arbitrary partial-bijection, affine, or Horn constraints satisfy it.
Next smallest edge: for literal V on the required actual U2260 progression, acquire one common physically capped S/layout and sufficient both-closed relations whose weighted L1 defect satisfies lambda-Delta>=2/3+epsilon for some fixed epsilon>0. A weaker sufficient contract is a bound on the actual rounded score exceeding 2/3 after polylog sampling; no such acquisition known. Fixed explicit local PH checks and perfect PCP completeness alone do not yield the compact common sampler. Soundness is unconditional on every admitted root, but coverage is not.

## 6. PIAC transfer
For the separate original PIAC canonical f_(k,n), after fixing the actual Circuit-SAT circuit exponent a and the pinned sampler evaluator exponent a_* on complete encodings, an analogous actual source-correct PCP verifier and common sampler of exponent d(k) for every YES input would yield deterministic static proof circuit B of encoded exponent b(k)<=a_*d(k), for fixed k and a fixed positive score margin. One-round protocol commits B before verifier randomness; full branch and first message exponent b(k), so audited shared-list PIAC compilation gives E(k)<=2b(k). A sufficient strict crossing is 2a*a_*d(k)<k. For deterministic samplers replace a_* by 1 with slack. No transfer of the hard-family lower bound to a different family, no nonuniform-to-uniform inference and no acquired score/cost bound.

## 7. Executed finite audit
Python 3, seed 20261214. Exhaustively enumerated 255 nonempty relations on three Boolean bits; 73 are closed under AND/OR. 9216 equal-weight two-point threshold checks verified the exact converse. For each closed relation, 100 random positive integer-weight distributions and rational perturbed marginals were checked by exact interval integration (7300 tests). No discrepancy. Exactly-one control yields zero score. These tests are finite, not evidence of asymptotic coverage.

Reproduction:
```python
import random
from fractions import Fraction as F
r=random.Random(20261214)
closed=pairs=tests=0
for mask in range(1,256):
    R={a for a in range(8) if mask>>a&1}
    c=all(a&b in R and a|b in R for a in R for b in R)
    ok=True
    for a in R:
        for b in R:
            for t in (1,2):
                z=sum((sum((x>>j)&1 for x in (a,b))>=t)<<j for j in range(3))
                ok &= z in R
                pairs+=1
    assert c==ok
    if not c: continue
    closed+=1
    for _ in range(100):
        counts={a:r.randrange(1,20) for a in R}
        total=sum(counts.values())
        p=[F(sum(w for a,w in counts.items() if a>>j&1),total) for j in range(3)]
        q=[max(F(0),min(F(1),v+F(r.randrange(-10,11),40))) for v in p]
        cut=sorted(set([F(0),F(1)]+p+q))
        bad=orig=F(0)
        for lo,hi in zip(cut,cut[1:]):
            t=(lo+hi)/2
            x=sum((v>=t)<<j for j,v in enumerate(q))
            y=sum((v>=t)<<j for j,v in enumerate(p))
            bad+=(hi-lo)*(x not in R)
            orig+=(hi-lo)*(y not in R)
        assert orig==0 and bad<=sum(abs(x-y) for x,y in zip(p,q))
        tests+=1
print(closed,pairs,tests)
R={1,2,4}; q=[F(1,3)]*3
assert all(sum((p>=t)<<j for j,p in enumerate(q)) not in R for t in [F(1,6),F(2,3)])
```

## 8. Scope and resource-model audit
Unconditional: finite quantile identity, exact converse, weighted defect bound, common sample existence, conditional compilation with fixed explicit ordinary decider/circuit bounds, wrapper countercontrols. Collapse-dependent: actual local PCP acquisition per U2412, ordinary small explicit pinned-S and optional fixed-PH template/distance evaluation. Open: compact sampler/layout and sufficient actual retained mass/defect; no strict high acquisition, no universal splitter, no separation. The finite rounding and sampled compiler arguments relativize under matched paid access semantics; no algebrization/natural-proofs bypass claimed. Alternating diagonal exclusion is not a deterministic FLMV/Williams lower bound. All source input and code identities are unchanged in the actual high/low implication; modified wrapper examples test attempted general inference only.
