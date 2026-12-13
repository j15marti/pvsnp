# CAS-A4: Authenticated affine boundary parity challenges without state catalogues
UTC identifier 2026-12-13 21:15:58. Status: P versus NP OPEN. Scoped unconditional verifier implication, not a priority claim for affine duality.

## 1. Intake and target
Read AGENTS.md, current README opening, current unconditional registry targeted entries and tail through U2276, original U2001, U2013, U2003, U2184, U2260, U2268, U2270, U2271, U2273, U2274, U2276 and targeted U2275. Read pnp README and historical U1063. Repository review targeted, not archive-wide certification. U2274 replaces sparse edge enumeration with universal full cut masks, but a boundary of b physical bits can have 2^b indices. U2275 and U2276 diagnose response and refutation budgets on separately fixed progressions; do not combine their progressions. Seek an exact decision-only replacement for the U2274 mask on the actual U2260 frozen tail, without enumerating states or acquiring bases.

Sources:
- U2001 https://github.com/j15marti/pvsnp/blob/e3420ea34faa10ca8d38b9e3e0e79376d08a0764/research/three_spine_agents/A4_cas_universal_adversary/2026-12-13_041047Z_capacity_allowed_edge_contraction.md
- U2013 https://github.com/j15marti/pvsnp/blob/c66a874195b80435c7bd8cda3753d86dd1e11624/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_043709Z_representative_cube_decision_separator.md
- U2003 https://github.com/j15marti/pvsnp/blob/c9383b627f34e2b112f7415454c23f89ac3b1fd7/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_041537Z_hybrid_semantic_challenge_tail_trading.md
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2270 https://github.com/j15marti/pvsnp/blob/abdf85caffde20c08a73de6609f9e01a75b70774/research/three_spine_agents/C3_cas_speedup_space/2026-12-13_204606Z_sparse_window_frontier_frozen_tail.md
- U2273 https://github.com/j15marti/pvsnp/blob/5629dbf7c4d410f43bc834ee085de6b2f4cb9a1a/research/three_spine_agents/C5_cas_lsc_integration/2026-12-13_205244Z_fiberwise_conflict_core.md
- U2274 https://github.com/j15marti/pvsnp/blob/a349b566736f4b5b5bfdcf372583e53fa463fd72/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_205725Z_dense_window_cut_masks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (charged channels only; old unrestricted positive-space boundary not reused).
Classical affine CSP and finite-field linear inconsistency are credited to elementary linear algebra and Schaefer, STOC 1978 https://doi.org/10.1145/800133.804350 (primary paper search extract and metadata; full PDF retrieval failed). FLMV https://lance.fortnow.com/papers/files/tst.pdf pp4,5,27 and Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf p A:21 visually inspected; Corollary 7.12 supports t+(k-1)s<k with strict slack in same compatible deterministic model; printed Theorem 7.11 antecedent appears reversed, proof and corollary govern. The result below is alternating, not such a deterministic bound.

## 2. One-parity-per-boundary theorem (unconditional)
For D>=1 finite windows, let actual complete padded boundary words be x_i in GF(2)^{b_i}, 1<=i<D; use b_0=b_D=0 and formal start/sink vertices. A relation R_i on (x_{i-1},x_i), i=1..D, may be implicitly represented by a local NP predicate; start/end edges enforce actual initial and accepting final native states. Empty relations are allowed. A path means one common x_i at every adjacent pair and R_i holds for all i.

A parity certificate consists of a_i in GF(2)^{b_i}, with a_0=a_D empty, and constants d_i in GF(2). It is valid if XOR_i d_i=1 and for every i every (x,y) in R_i satisfies
   a_{i-1} dot x + a_i dot y = d_i.
For arbitrary R_i a valid certificate implies no path: evaluate on any proposed common path and sum; each interior contribution cancels twice, leaving 0=1.

If each R_i is affine or empty, the converse holds. For an empty R_i choose all a=0 and d_i=1 only there; equality is vacuous. Otherwise write each affine relation as a consistent linear system. Stack them on one vector of all boundary coordinates, with exact shared IDs. If no path, the combined system is inconsistent. Gaussian elimination supplies a linear combination of rows with all coefficients zero and RHS one. Group chosen rows by window; each group has left/right coefficient vectors and one constant d_i. At an interior boundary the only two groups touching that vector must cancel, hence have identical coefficients a_i. The grouped consequences are exactly a valid parity certificate. No algorithm needs to construct the row systems or the combined elimination: mathematical existence is enough for a universal challenge. Certificate mass is sum_{i=1}^{D-1} b_i + D, apart from framing/indices. In particular one linear functional per physical boundary, not one per reachable state.

The affine-or-empty condition itself is exact: R is closed under ternary XOR iff R is empty or affine. For nonempty R translate by any r in R; translated set contains zero and closure under pairwise addition follows from ternary XOR with r. The converse is immediate. Thus check closure without computing a basis or materializing R: universally challenge three endpoints in one selected window, decide each membership and the membership of their XOR, and reject if all three belong but XOR does not.

Both tests can be applied to a source-authenticated INNER relation, not necessarily the complete native window relation. A guard generated from fixed common certificate and actual u restricts native paths by a paid deterministic predicate on local paths/endpoint words. It cannot add edges; SAT includes the actual native simulation AND the guard. Closure is tested on the resulting projection. This is U2268-style underapproximation integrated with U2274, not a claim that arbitrary native transition projections are affine.

## 3. Ordinary Sigma2 verifier on actual U2260 frozen tail
Fix exact U2184 Q0/Q1, M=m^(A+o(1)), 0<delta<beta<1<A, one ordinary family-sound H=exists v forall u exists z R_H(m,v,u,z), f,kappa,alpha its branch/first/universal choice exponents, Af<beta, A*kappa<delta, alpha<=f. Fix exact complement B and original padded first tape. All codes and caps fixed before varying m. Fix one actual ordinary deterministic exact SAT evaluator with time exponent p>=1, workspace <= time up to polylogs; if using collapse, fix p before choosing fractional parameters.

Common c of <=M^(r+o(1)) physical bits chosen BEFORE u. For actual (m,v,c,u), deterministic capped setup G specifies U2270's actual consecutive windows, authentic context pin lists, allowed z-address lists and their first/last lifetimes. The complete boundary labels contain all native restart information and retained z values across gaps. Canonical formats and legality checked; every read beyond list rejects. Optional guard restrictions can be computed with paid setup and local evaluation, and must be fixed independently of subsequent universal parity and closure challenges. Use U2270's exact common-state and immutable-choice gluing: all edges represent restricted ACTUAL native execution; any chain gives one genuine global z. A guard can only delete such paths. No untrusted source completion, no free source reads inside SAT.

A fixed local NP interpreter decides existential path feasibility in one window using only actual physically copied pins, allowed addresses, endpoint words or free endpoint variables, exact state and lifetime formats, guard code, and unary full local work cap. Use ordinary local SAT reduction with physical query J_i^(1+o(1)), where J_i bounds all inputs, output label widths, coefficient vectors, guard, full local interpreter time (including initialization, copies, equality, arithmetic and failed paths). For membership, pin both endpoints. For parity violation, add a_{i-1} dot x+a_i dot y != d_i, leaving x,y existential. No pointer to a large external table inside SAT. A fixed ordinary evaluator runs at J_i^(p+o(1)); all generation and failures charged. Query layout does not require any complete relation basis.

Low predicate: exists c forall (u,tag,challenge), deterministic matrix.
- All branches perform mandatory setup/validation and reject overflow.
- Closure tag: choose a real window and three arbitrary full endpoint pairs; use at most four actual membership SAT queries. Reject exactly on a ternary-XOR closure failure.
- Parity tag: choose all physical coefficient vectors a_i and constants d_i (fixed padded cap); if XOR d_i=0 pass. Otherwise serially evaluate the local parity-violation SAT queries, accept iff at least one is SAT. On all-negative branch pay every window. All genuine challenges selectable. Invalid optional indices only harmless after mandatory validity.
For every (m,v,c,u) all challenges pass iff all restricted R_i affine-or-empty AND a path exists. Indeed the closure tag enforces the precise algebraic premise; the parity tag rules out every valid certificate, and section 2 is exact under that premise. Thus sound on every c, even malicious guards. A winning v is covered if ONE c has, for every u, a guarded affine window chain with at least one genuine accepting path. No need to cover losing roots, all native states or all native paths. No basis acquisition, mask enumeration, or common explicit response strategy needed. The optional mode can be a member of a fixed paid c,u-dependent portfolio with U2270/U2274/U2268; mode chosen before universal internal challenge and independently sound.

Physical total coefficient mass B_tot=D+sum b_i, not 2^{b_i}. Branch time <= soft-O(M^r+M^alpha+G+B_tot+sum_i (1+J_i)^p); closure has only constant selected local queries and is dominated by this bound. Same serial execution peak writable bits <= soft-O(S_setup+B_tot+M^r+M^alpha+max_i (1+J_i)^max(1,p_S)) with all tapes conservatively resident (or omit retained read-only choice tapes only in declared convention); actual v may be accessed read-only and any full copy charged G. S_setup includes every retained list/buffer; p_S<=p. CM_work <= (T+1)(S+1) cumulative mutable bit footprint for THIS implementation; no separate CM circuit-move lower bound. All code, query and witness bits, actual source decoding, failed branches, allocation and routing included.

With D<=M^(h+o(1)), b_i<=M^(w+o(1)), G<=M^(g+o(1)), J_i<=M^(j+o(1)), j>=w, the uniform exponent is
   q=max(r,alpha,g,h+w,h+p*j)=max(r,alpha,g,h+p*j).
More precise use the actual sum of local query powers. Low original exponent e=max(delta,A*q). If q<1, U2260's exact fixed code-pair progression applies: define L rejecting off second code B and finitely many small lengths, otherwise run this capped game. It is sound on every low descriptor because its admitted paths are native. It need not inspect the selected first code. On progression of (L,B), D'=exists v L<=H<=1-D', hence D'=0, Q1 FALSE, and either H misses or EVERY winning v and EVERY c has some u with a cap failure, nonaffine restricted projection, or no represented path. This is the SAME fixed family, not an independently chosen hard formula. No acquisition of H or covered paths is asserted. QED.

## 4. Strict representation gain, failed shortcuts and complementary fallback
Illustrative profile A=1.21,beta=.98,delta=.61,f=.8,kappa=.5,alpha=.8, h=.75,w=j=.05,g=.8,r=.85, fixed p=4 gives q=.95, e=1.1495, Af=.968<.98, A*kappa=.605<.61, e<A. For a physical state width b=ceil(M^.05), the full automatic catalogue of U2274 has 2^b words per interior boundary, and U2270 full reachable enumeration may likewise be exponential. The parity tape has only M^.8+o(1) bits. This separates the full-state ledgers, not every indexed catalogue or reachability algorithm: U2274 only requires one represented path, and special source-aware catalogues can escape.

Canonical calibration: first window chooses an arbitrary b-bit register from z, middle windows translate that register by genuine fixed-context XOR vectors (e.g., a selected actual u bit toggles a predetermined register coordinate), final window accepts register zero. Fixed control/clock/scratch fields are constant at boundaries, full register retained, no z rereads after initialization. Each translation is invertible, so every intermediate reachable set contains all 2^b register values, and for every u there exists an accepting path. Each complete endpoint relation is affine, including start and terminal. Paid native work soft-O(D*b), local read lists contain actual u addresses, full labels and transitions take soft-O(b) local work with a fixed ordinary sequential register implementation. This is an ordinary native calibration, not a claim it is the eventual H of the self-diagonal. For any fixed p>1, choose j=w>0 after p with j<min(f,(1-f)/(p-1)), h=f-j; then h+p*j=f+(p-1)j<1, if all actual caps achieved. This removes unknown evaluator exponent from the required *number of states* but not from local query size.

Counterexample to omitting closure: one interior 2-bit word, R_1={00,01,10}, R_2={11}; no path, but affine hull(R_1) is the whole cube. Any linear equality holding on R_1 is constant, so no parity certificate exists. All parity challenges pass spuriously. Closure challenge (00,01,10) detects it. Full cut mask mode U2274 is an exact complementary fallback if catalogue fits; direct fixed endpoint checking also repairs this instance. More generally, guard restriction gives a sound positive fallback when one common c produces an affine path-support family. It need not certify complete native relation equivalence. Merely asserting the restriction is affine or choosing a different guard per parity challenge is unsound. All native repeated-z and shared outer dependencies preserved via U2270, not independent local assignments. Exact same low c must cover all u of one winning root.

Local affine recognition can itself encode difficult ordinary instances: relation on two endpoint bits containing {00,01}, plus 10 iff an explicit circuit F has a satisfying input, is an NP projection with ordinary local SAT query. It is affine iff F is UNSAT. Thus even constant boundary width does not give a free affine-recognition procedure from succinct relation descriptions. Our closure tests pay the actual query evaluator. No lower bound against alternative exact decision methods.

## 5. Marked contradiction attempt and open edge
Assume P=NP. Fix actual ordinary polynomial SAT implementation p and any required search implementations first. Choose j small enough after p as above. If one ordinary family-sound and complete H at U2184 caps exists, and its actual frozen tail admits one common source-pinned guarded affine window compiler with q<1 on one winning root for each genuine FALSE high source, section 3 contradicts those premises on the fixed progression. Collapse itself gives neither H with f,kappa nor such guard/path coverage. In particular singleton guards from a searched witness z may require actual per-u witness search at parent scale, paying M^(fp) or more, or a common strategy exceeding r. Cannot replace this by existence of a short certificate for each u. END marked contradiction.

Next smallest target: on the ACTUAL H, prove the existence of one guarded affine chain or an independently sound subcritical mode for each actual u of one winning v, with a single common c and true source pins. If native window semantics are nonlinear, try an affine inner envelope generated without recovering z and authenticate its projected closure by the selected membership tests. No general bound on this coverage is established. High mode acquisition remains an independent open requirement. U2001 capacity deletion and U2013 representatives preserve decision not full profiles on their checked scopes; neither implies affine native window coverage. U2275 and U2276 show different fixed code-dependent diagnostic failures, not a common progression or contradiction.

## 6. Exact computational audit
Executed Python exhaustive enumeration of all 16,384 layered graphs with boundary widths 2 and 1, i.e. 1->4->2->1; 524,288 parity-certificate comparisons. Affine-or-empty graphs 2,496, including 1,565 without a path. Zero soundness discrepancies on any graph, zero completeness discrepancies on affine graphs. 1,084 nonaffine losing graphs have no parity certificate, proving the closure control is substantive. Also 5,329 inner-relation pairs checked for path-soundness under affine restrictions, zero discrepancies. Reproduce:
```python
from itertools import product
par=lambda a,x:(a&x).bit_count()%2
sets=lambda n:[[x for x in range(n) if mask>>x&1] for mask in range(1<<n)]
aff=lambda L: all(x^y^z in L for x,y,z in product(L,repeat=3))
S4,S8,S2=sets(4),sets(8),sets(2)
A4,A8,A2=map(lambda S:list(map(aff,S)),(S4,S8,S2))
count=certs=affine_count=affine_losing=nonaffine_false=0
for i,j,k in product(range(16),range(256),range(4)):
    A,B,C=S4[i],S8[j],S2[k]
    path=any(x*2+y in B for x in A for y in C)
    ac=A4[i] and A8[j] and A2[k]
    found=False
    for a,b,d0,d1 in product(range(4),range(2),range(2),range(2)):
        d2=1^d0^d1
        valid=all(par(a,x)==d0 for x in A) and all(par(a,t//2)^par(b,t%2)==d1 for t in B) and all(par(b,y)==d2 for y in C)
        certs+=1
        found|=valid
    assert not(path and found)
    if ac:
        assert found==(not path)
        affine_count+=1; affine_losing+=not path
    if not ac and not path and not found: nonaffine_false+=1
    count+=1
assert (count,certs,affine_count,affine_losing,nonaffine_false)==(16384,524288,2496,1565,1084)
checks=0
for A,C in product(S4,repeat=2):
    for A0,C0 in product(S4,repeat=2):
        if not(set(A0)<=set(A) and set(C0)<=set(C) and aff(A0) and aff(C0)):continue
        assert not(set(A0)&set(C0)) or (set(A)&set(C))
        checks+=1
assert checks==5329
```
Finite relation checks only, not implementation of full native compiler or asymptotic performance.

## 7. Barriers and conclusion
Finite affine duality and ternary closure relativize under matched exact membership/edge predicates; ordinary explicit SAT compilation requires ordinary native computation and actual source pins, cannot encode arbitrary oracle gates for free. No derived nonrelativizing acquisition, no large constructive useful circuit property (natural proofs), no low-degree oracle-extension argument (algebrization). No ETH/SETH, cryptographic hardness or exact counting assumption. No unrestricted time/space/CM lower bound and no proof of P=NP or P!=NP.
