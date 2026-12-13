# CAS-A2: Winning-domain guards and decision-only sparse root coverage
UTC iteration identifier 2026-12-13 19:00:09. P versus NP OPEN. Unconditional fixed-family implication and representation countercontrol, not a new hierarchy theorem or literature-priority claim.

## 1. Intake and precise target

Read AGENTS.md, current README opening/relevant sections, current registry entries and tail through U2243, original U1998/99, U2013, U2014, U2003, U2184, U2233, U2238, U2239, U2241, and historical pnp U1063 (recurrence only, not its old SAT product frontier). Targeted review, not full corpus certification. U2241 currently reduces the required low domain by compressing the complete high first tape or making the high tail prefix-dependent. The aim is to remove BOTH requirements without changing the original fixed diagnostic families, without running a menu generator in the high mode, and without recovering witnesses or changing universal dependencies. U2239's exact common feature treatment and U2240's indexed sparse leading witness motivate a common image-rank condition at the actual high root, not a claimed conversion of the actual diagnostic compiler to XAG. U1998 preserves one shared local witness per domain; U1999 and U2014 show why exact witness projection/catalog acquisition cannot be assumed. No new isolated tractable SAT domain is proposed.

Original sources:
- U1998/99 https://github.com/j15marti/pvsnp/blob/08c432e1a74eba104b1304d36eb829a5c037cdc2/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_040607Z_forced_owner_profile_propagation.md
- U2013 https://github.com/j15marti/pvsnp/blob/c66a874195b80435c7bd8cda3753d86dd1e11624/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_043709Z_representative_cube_decision_separator.md
- U2014 https://github.com/j15marti/pvsnp/blob/7f44b98c9112a46dfb798b983a5a055afda87d65/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_043937Z_symbolic_minimal_suffix_catalog.md
- U2003 https://github.com/j15marti/pvsnp/commit/c9383b627f34e2b112f7415454c23f89ac3b1fd7
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2233 https://github.com/j15marti/pvsnp/blob/8bcae8654aae93ef0a29397dd69caf21c38e5e8c/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_181810Z_symbolic_counterstrategy_refutation.md
- U2238 https://github.com/j15marti/pvsnp/blob/19d0111d8af15771ecb0e2cf8803fcaf374068af/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_183352Z_root_counterpolicy_transposition.md
- U2239 https://github.com/j15marti/pvsnp/blob/f792d7222b9d89b9ae65ca11addc175eca96424f/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_183659Z_affine_cover_walsh_decision_separator.md
- U2240 https://github.com/j15marti/pvsnp/blob/8666b05eb97401f7d47b172aaf4c98adbff0cb1/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_184403Z_direct_flag_policy_transport.md (index reviewed)
- U2241 https://github.com/j15marti/pvsnp/blob/6225767ee784f5550e08dd61c01742f7815e60b8/research/three_spine_agents/C3_cas_speedup_space/2026-12-13_185116Z_canonical_descriptor_fibers.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Primary literature: FLMV https://lance.fortnow.com/papers/files/tst.pdf printed pp5,27 visually checked, Theorem 2.1 proof and Corollary 7.12 (rather than reversed printed antecedent in Theorem 7.11); Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf p A:21 Theorem 5.2 visually checked (robust bit-local completeness). Kannan's original 1982 article first-page text https://dspace.mit.edu/bitstream/1721.1/149016/1/MIT-LCS-TM-205.pdf#page=1 consulted for counting context; hard-filler claim below is elementary counting, not an invocation of Kannan's language lower bound. Credit U2184/U2241 and classical finite-game guards and GF(2) linear algebra.

## 2. Winning-domain guard theorem (unconditional implication)

Retain the EXACT U2184 fixed rational A>1, 0<delta<beta<1, fixed ordinary robust QBF2 bit-local decoders Q0(m,v), Q1(m), physical lengths M0=m^(1+o(1)), M1=m^(A+o(1)), padded descriptor v of b=floor(m^delta) bits and the original code-pair enumeration by nu_2(m). Fix a descriptor domain K_m BEFORE selecting any candidate verifier codes. Require one ordinary uniformly capped Sigma2 membership guard
  K(m,v) = exists d forall j Auth(m,v,d,j)
with branch time m^(a+o(1)), all choice bits included, all guesses/failed work charged, on the actual physically indexed v. No source truth presumed from membership. Let L(m,v) be a uniform Sigma2 low NO mode with time M0^(e+o(1)), required sound only for v in K_m; require caps on ALL descriptors, not only admitted ones. Let H(m)=exists w forall u exists z R(m,w,u,z) be the actual uniform Sigma3 NO mode on Q1(m), with branch time M1^(f+o(1)), first choice cap M1^(kappa+o(1)), sound on the high family. Pad its first tape to the original b bits in the U2184 complement simulation, ignoring unused bits as prescribed there. Require max(1,e,a)<A, Af<beta, A*kappa<delta.

Then on a fixed positive-density progression of m, for every sufficiently large m at least one of the following occurs:
(i) a genuine FALSE high source is missed by H;
(ii) a genuine FALSE low source Q0(m,v) with v in K_m is missed by L;
(iii) a genuine FALSE high source has H=1 but NONE of its winning padded first tapes belongs to K_m.
In particular, low soundness and completeness only on K_m plus high exactness plus existence of ONE winning padded first tape in K_m on each genuine FALSE high source are jointly impossible. No prefix dependence, complete menu, high reconstruction or efficient winning tape acquisition is required.

Proof. Let L'=L AND K. Merge the independent existential witness strings and independent universal challenge strings; conjoin deterministic matrices. This is Sigma2 with time m^(max(e,a)+o(1)). An actual rejected membership guard cannot be repaired by the low witness. L' is sound on every v. Set B=NOT H (Pi3); use the ORIGINAL U2184 enumeration index for (L',B), with ordinary clocks; all margins strict. On its progression the exact U2184 identities hold: T(m,v) is the winning-first-tape predicate of H, Q0 FALSE iff T(m,v)=1; D=exists v T=H; D'=exists v L', and Q1 TRUE iff D'=1. Soundness gives D'<=D and H<=1-D'. Hence D'=0. If H=0, Q1 is FALSE and missed. Otherwise Q1 is FALSE and H accepts. If some winning padded tape v belongs to K_m, then L'(m,v)=0 and K=1, so L(m,v)=0, proving (ii); otherwise (iii) holds. Fixed code index has positive density by the original enumeration. No assertion of injectivity of raw formulas, no deterministic missed-input locator. This is U2241's diagonal with one-sided winning-domain intersection in place of complete fiber invariance. It does not alter the high code, its cost, or its quantified dependencies. QED.

## 3. Two fixed domains: generated tapes and sparse image representatives

(A) Fix one total bounded indexed deterministic generator Gen(m,d,j) with legal d of cap m^(rho+o(1)) physical bits and per-bit work m^(g+o(1)). Define K_m to be all b-bit outputs of legal codes. The guard existentially supplies d and universally selects j, checks legal code and exact v_j=Gen(m,d,j), with invalid indices harmless only after the code guard. A full legality scan, code writing, exact indexed bit evaluation, failures/timeouts (reject malformed codes), and actual v access are charged. If legality check fits m^(max(rho,g)+o(1)), a=max(rho,g). At most 2^(m^(rho+o(1))) descriptors (fixed padded codes). Low coverage needs only this fixed domain. H still writes and uses its original physical w, not a pointer. Importantly g is charged in LOW m-scale time, NOT in high M1-scale time. Example A=1.21, beta=.98, delta=.61, e=1.20, f=.80, kappa=.50, rho=.25, g=1.15. Then max(1,e,a)=1.20<1.21, Af=.968<.98, A*kappa=.605<.61. The expensive membership bit evaluation fits the low clock even though running it in high would cost exponent g/A>.8, making A*max(f,g/A)=1.15>.98. This strictly enlarges the prospective ledger for this use, not a lower bound on alternative menu implementations.

(B) A particularly simple FIXED domain is K_m={v: Hamming weight(v)<=r(m)}, for uniform r<=b. Guard guesses a list of <=r distinct actual positions (fixed sentinel slots), validates sorted/range/legal entries, and universally compares the actual v_j to list membership at each address. A uniform implementation writes/validates O((r+1)log m) bits; one comparison costs polylog m via indexed binary search, or a full list scan. Thus a=max(0,rho) for r=m^(rho+o(1)). Domain cardinality sum_{i<=r} binom(b,i) <= (b+1)^r for r>=1 (r=0 gives 1); for constant r this is polynomial-cardinality, for rho<delta it is exp(o(b)). Does not depend on a source-specific basis.

Suppose on each required genuine FALSE high source the actual projected acceptance P_u(v)=exists z R(m,v,u,z) factors through ONE common GF(2) linear map C_m v of rank <=r, for all actual u, where padding/legality/direct checks are INCLUDED. We do not require R itself to factor or z to remain unchanged. Then the winning-root tail T=forall u P_u also factors. Every image C_m v is a sum of at most rank(C_m) independent columns: choose a basis of columns spanning the image, represent the image in that basis, and put ones only at those original column positions. Thus some v' in the FIXED sparse domain has the same image as any winning v and is also winning. No basis need be constructed or supplied to either verifier; this is an existence proof only. The domain intersection hypothesis is thereby discharged on this actual common-image domain, even if high reads the entire first tape and its relevant coordinate support is b. The stronger assumption that only the winning set is a union of these fibers also suffices. This is decision-only transport, not a claim of uniform witness reconstruction or of low-rank actual compiler outputs.

The affine fact that any image has a sparse preimage is classical (cf. U2240 for actual XAG sparse leading witnesses). The new contribution is using a fixed sparse domain in the original U2184 diagonal without high preprocessing or a complete menu, and allowing projected existential acceptance rather than equality of entire witnesses.

Raw-source audit: U2184's original raw lift can still guess full v and merge the bit-local raw equality challenge with L' universal checks, paying m^delta in the first tape. If a distinct low implementation operates directly on generator code d, with soundness for every legal code and completeness for at least one code of each required v, the raw lift instead guesses d and checks all raw bits against Q0(m,Gen(m,d, .)). Each selected source bit may require polylog m calls to Gen by robust local compilation, charged m^(g+o(1)); the low computation on d has its own actual declared exponent. Do NOT assume that an arbitrary L(m,v) with many indexed v reads can run on a virtual d at unchanged time: naive simulation can multiply costs. The main descriptor-aware theorem never makes that simulation.

## 4. Adversarial controls and anti-compression padding

Per-challenge rank one does NOT imply common rank one. On b bits let the universal challenge be j in [b] and response predicate simply v_j=1. All projected per-challenge functions depend on one linear form, yet the unique winning tape is 1^b. The sparse domain fails for r<b. Low witness choices per challenge cannot repair this. U1998/99 and U2013's global shared-ID requirement persists.

A stronger unconditional transformation: for ANY capped high H (whether partial or exact), and any fixed class of ordinary generator codes of physical cap h=m^(rho+o(1)) and near-linear code evaluation, append a dummy first-tape string s of N=ceil(m^theta) bits to H's actual normalized first tape (before its ignored padding), with rho<theta<min(delta,Af). The existing high first tape has A*kappa<delta, so the enlarged tape still fits with strict slack. A fixed legal code d may generate b bits at actual addresses; let q(m) be H's original normalized first tape length, computable within clock. Append the condition
  forall legal d exists j in [N]: s_j != Gen(m,d,q(m)+j).
For malformed d make the predicate true; for legal d invalid mismatch indices reject. The new universal code d and existential j merge with u,z and the predicate is a conjunction. At most 2^(h+1) distinct restrictions to the filler positions exist, whereas 2^N strings s exist. For large m some s is outside all of them. Therefore the added game is true independent of H and preserves H's accepted language, including every original soundness/completeness property. Every winning padded tape of the enlarged game, however, lies outside K_m. This is genuine finite counting, no free hard table construction: the entire s is existentially written, and the selected mismatch is existentially written after d. All branch costs soft-O(original work+N+h+generator evaluation+address arithmetic); for ordinary explicitly encoded bounded-fanin topologically ordered Boolean circuits, evaluation on one address is soft-O(h+1) on the bounded-word machine. For other generators require paid evaluation fitting m^(Af+o(1)). The new high exponent is still f. For finite exceptions omit the dummy condition. If legal q cannot be computed cheaply, declare a fixed padded original tape length within the cap instead. No actual exact high mode is asserted to exist. This demonstrates that the witness-domain property is not forced merely by a high game's exact decision semantics and time bound: gratuitous but valid padding can destroy it. It does not exclude redesigning H or ignoring/removing the filler.

## 5. Exact finite audit

Executed Python exhaustive checks: 1,296 sound diagonal combinations over four descriptor values, 544 with missing domain intersection; 931 image values across all 256 binary 2x4 matrices (each had a sparse preimage); 240 hard-filler product games over four candidate values; 12 rank-one per-challenge countercontrols. Zero discrepancies. These test finite identities, not actual diagnostic compiler runs or asymptotic performance. Code:
```python
from itertools import product
U=set(range(4))
sets=[{i for i in U if m>>i&1} for m in range(16)]
n=miss=0
for T,K,L,H in product(sets,sets,sets,(0,1)):
    Lg=L&K
    if not Lg<=T or H!=bool(T) or H>int(not Lg): continue
    n+=1
    if H==0: assert not Lg
    elif T&K: assert (T&K)-Lg
    else: miss+=1
linear=0
for rows in product(range(16), repeat=2):
    def image(w): return tuple((r&w).bit_count()%2 for r in rows)
    I={image(w) for w in range(16)}
    rank=len(I).bit_length()-1
    assert {image(w) for w in range(16) if w.bit_count()<=rank}==I
    linear+=len(I)
fill=0
for D in sets:
    if len(D)==4: continue
    for W in sets:
        win={(w,s) for w in U for s in U if w in W and all(s!=c for c in D)}
        assert bool(win)==bool(W)
        assert all(s not in D for w,s in win)
        fill+=1
for b in range(1,13):
    assert [w for w in range(1<<b) if all(w>>i&1 for i in range(b))]==[(1<<b)-1]
print(n,miss,linear,fill,12)
```

## 6. Closure attempt, charged model and barriers

MARKED CONTRADICTION: assume P=NP. Fix actual ordinary polynomial decision and search implementations for the finite fixed PH languages before selecting parameters. Given an already exact polynomial-clock H and unary/padded physical m, prefix search can recover a winning first tape, using a fixed-level PH language on the actual physical instance and prefix. Under the assumption this also gives a constant-program description generating bits of one winning tape by recomputation. But its per-bit runtime may be m^p for an arbitrary fixed p; this does not give g<A, and A is itself limited by Af<beta. The padding countercontrol also shows that small ordinary circuit descriptions cannot be deduced for every exact high implementation merely from its acceptance semantics. No automatic rank property, no exact #SAT, no free oracle, no ETH/SETH or hardness assumptions. The U2003/2184 diagonal yields contradiction only if exact high coverage, low coverage on the fixed guarded domain and one winning high root in it are derived with the actual margins. END MARKED CONTRADICTION.

All machines uniform, fixed code and rational exponents before varying m. Indexed read-only source, O(log M)-bit words, polylog bit-cost overhead; all physical choice strings, code, source binding, query/witness work, allocation, buffers and failures included. Actual alternating verifier space bounded by its own paid branch time plus fixed indexing overhead, and CM_work <= (T+1)(S+1) for this same realization (cumulative mutable bit-time only, not circuit moves). No separate deterministic time-space minima combined. No unrestricted resource lower bound from a representation countercontrol. Guard and sparse transport are elementary finite-game operations and survive consistent oracle interpretations; ordinary local compilation cannot be silently transferred to arbitrary oracle gates. Counting a hard dummy string is not a large constructive useful circuit property yielding a general language lower bound. No bypass of relativization, natural proofs, algebrization established.

Next smallest target: prove that the actual fixed U2184 high source admits a sound/complete high verifier whose winning first tape lies in a fixed sparse or otherwise low-cost guard domain, then certify the actual canonical LOW sources in that domain via U2194/U2225/U2239 or a charged complementary fallback. It suffices to preserve the projected acceptance on a single winning root; full tail invariance and high-time tape generation are not needed. No actual compiler execution, universal acquisition or separation.
