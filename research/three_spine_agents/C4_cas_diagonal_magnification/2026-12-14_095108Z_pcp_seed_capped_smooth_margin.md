# CAS-C4: Seed-capped smooth minimax for literal PCP high
UTC identifier 2026-12-14 09:51:08. P versus NP OPEN. Unconditional finite compiler implication, not acquisition from collapse or literature priority.

## 1. Intake
Read AGENTS.md, shared coordination directive, relevant current unconditional registry and tail through U2466, load-bearing original U2184/U2260/U2268/U2271, U2275/U2276, literal U2412, U2453, U2463, pnp U1063, and PIAC library note sections 1–4 plus supplied operative statements. Targeted rather than full archive certification. U2418 already establishes static-interval receipt reuse; do not duplicate it. Instead weaken U2453's every-address margin using a seed-level capped adversary, which can lose a small fraction of actual accepting runs without paying an error factor proportional to total query count on those lost seeds.

Sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2453 https://github.com/j15marti/pvsnp/blob/2b9d7a1ec8c668792af3326a43ff1d20637c0685/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-14_084752Z_pcp_retained_trace_signed_margin.md
- U2463 https://github.com/j15marti/pvsnp/blob/eb5a90bec65771fefb8c1d660a46c240bde7aee4/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-14_093356Z_robust_hard_receipt_pcp_wrapper.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (physical channels only).
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Servedio, Smooth Boosting and Learning with Malicious Noise, JMLR 4 (2003), 633–648, https://jmlr.org/papers/volume4/servedio03a/servedio03a.pdf p634 visually verified; Klivans–Servedio, Boosting and Hard-Core Sets https://www.cs.columbia.edu/~rocco/papers/focs99.html author abstract; Williams, Towards NEXP versus BPP? https://people.csail.mit.edu/rrw/nexp-v-bpp.pdf p4 visually verified. Classical smooth boosting, finite minimax, Hoeffding and first-discrepancy replay credited. This proof is an existence argument, not an implementation of an efficient learner.

## 2. Seed-capped margin theorem (unconditional finite statement)
Retain literal U2412 V,H and unchanged U2184 Q1. Fix actual binary m, M=m^(A+o(1)), static proof P and any retained collection of its genuinely accepting seeds of mass lambda. Let lambda0 be its mass of zero-query seeds, lambda1=lambda-lambda0. If lambda1=0 any proof preserves these seeds. Otherwise let nu be the conditional seed distribution on retained nonempty traces; J_s is the nonempty set of distinct addresses actually reached by replay of seed s on P, size <=Q=polylog M. Write Y(j)=(-1)^P(j). Let F be a nonempty finite family of sign-valued ordinary deterministic feature circuits on all L-bit legal addresses, including negations, full encoded size <=C, L=polylog M.

For 0<epsilon<=1 define the compact convex adversary domain D_e of nonnegative probability distributions mu(s,j) supported on j in J_s with sum_j mu(s,j)<=nu(s)/epsilon for each s. Its row-sum cap is on SEEDS, not on addresses or individual occurrences. Define
  Gamma_e = min_(mu in D_e) max_(phi in F) sum_(s,j) mu(s,j) Y(j) phi(j).
If Gamma_e>=gamma>0, then for any 0<eta<1 there is one odd list of K>=2 gamma^(-2) ln(Q/eta) (round upward to odd, Q>=1) features whose static majority B' has actual V acceptance >=lambda0+lambda1(1-epsilon-eta).
Proof: finite convex minimax gives one mixture pi on F with payoff >=gamma against all mu in D_e. Write h(j)=Y(j) E_pi phi(j), t_s=min_(j in J_s) h(j). For fixed pi the inner infimum is exactly the average of the bottom epsilon mass of t_s under nu, splitting a boundary atom as needed: take marginal mu_s<=nu(s)/epsilon and select an address attaining the minimum per seed. Thus if the nu-mass of seeds with t_s<gamma were >=epsilon, a mu concentrated on epsilon mass of those seeds would have payoff <gamma, contradiction (finite support). All but <epsilon mass of retained nonempty seeds therefore have h(j)>=gamma at EVERY reached address. Sample K features iid from pi. On each such seed, probability of any wrong majority bit on its actual reference trace is <=Q exp(-K gamma^2/2)<=eta by Hoeffding and a union bound; no independence across addresses is needed. If all bits on that trace agree, actual adaptive replay is identical, by first differing query induction. Zero-query seeds remain accepted. Expected V score over lists is >=lambda0+lambda1(1-epsilon-eta), hence one fixed list attains this. The list is chosen once before all verifier challenges. No real coefficients in the physical certificate.
Converse calibration: if one mixture has t_s>=b on at least 1-zeta seed mass and arbitrary t_s>=-1 elsewhere, its worst capped payoff is at least b-(b+1)min(1,zeta/epsilon). The full pointwise U2453 margin implies this capped margin, not conversely. No need to construct mu, pi, P or the trace set for the existential admission.

Physical majority circuit size soft-O(K(C+L+1)), ordinary majority via binary addition and compare. For constant epsilon,eta, gamma>=M^(-s-o(1)), C<=M^(c+o(1)), exponent c+2s. Q polylog only enters a logarithm. Same ordinary indexed bit/word model; all physical inputs and ports, circuit parsing and evaluation charged. The cap on seed marginal avoids multiplying the lost epsilon mass by Q. It is not merely uniform correlation over proof addresses.

## 3. Exact connection to original high/low and code progression
Fix literal U2412 V,H and rational cap rho already satisfying A*rho<delta<beta<1, strict slack. If c+2s<rho and lambda0+lambda1(1-epsilon-eta)>=2/3, place this deterministic B' in actual one-sign root B(j,w) (ignore legal w), together with one actual tuple of shifts from U2412's amplified translate cover. The literal high matrix validates syntax, receives all shifted actual hypothetical transcripts and claimed-one witnesses in u, replays actual V, accepts an immediate accepting replay or invalid claimed-one receipt, else checks one legal actual reached claimed-zero B witness in z. This is unchanged, not a new PCP or surrogate matrix. f=kappa=alpha=rho with strict slack; complete first tape includes B and generators; all u and failed checks paid.
Low L selects only the literal complement B_code of H under U2184 decoder, rejects other codes and fixed finite small sizes, and for every padded v guesses empty common c, universally receives actual u, performs identical mandatory checks and immediate cases, and otherwise scans all polylog actual reached claimed-zero addresses with a canonical legal zero witness. Any successful test gives a genuine z for actual R_H even for malicious root circuits; for deterministic roots all genuine positive bits admit the zero witness. Thus sound for ALL roots and complete for the acquired deterministic root. q=rho, e=max(delta,A*rho) and max(1,e)<A. No SAT solver in low. The original Q0/Q1 decoder and nu_2 enumeration are unmodified. Low checks the second code only, not its own code, so no circular definition. On actual pair index j*, all sufficiently large m with nu_2(m)=j* have D'=exists padded v L, D'<=H<=1-D', hence D'=0 and Q1 FALSE. If the seed-capped premise holds there with strict caps it yields D'=1. In particular for perfect reference lambda=1, epsilon=1/8, eta=1/24 gives at least 5/6 score; for every fixed c,s with c+2s<rho, such a margin >=M^(-s) is excluded on the actual progression for any family with full feature encoding <=M^(c+o(1)). This is a scoped adversarial smooth-margin floor, not a deterministic SAT lower bound. Raw lift, if desired, uses U2184's universal exact indexed source-bit equality merged with actual u, not semantic alias equality or a hash. Same machine T,S<=M^(rho+o(1)) for high branch; low includes m^delta padded tape; CM_work<=(T+1)(S+1) under the specified occupancy metric only.

## 4. Adversarial tests and failed collapse implication
Strict weakening: 128 uniform accepting seeds, each tests one prescribed proof bit; 127 require +1 at one address, one requires -1 at another. Perfect reference. F={constant +1, constant -1}. Full-address margin is zero; epsilon=1/8 capped margin=1-2*(1/128)/(1/8)=7/8, since the adversary can place at most 1/16 mass on the rare negative seed. Constant +1 achieves 127/128. This is a finite calibration, not a theorem about the literal original V. An independent tagged auxiliary test of this form preserves a source PCP's perfect completeness and soundness; does not imply full-source margin.
Uniform-address false inference: N seeds each query one private easy +1 address and the same shared difficult -1 address, accepting only if both correct. Under uniform distinct addresses constant +1 has correlation (N-1)/(N+1) near 1, but both constant features fail every seed. Even per-seed independent feature choice can fail globally: two equal seed classes each requiring opposite constant output at distinct addresses have perfect local features but no global constant reaches 2/3. Seed-capped adversary detects the shared difficult address and can balance signs, giving zero edge. These distinguish actual trace risk, uniform address accuracy, and seed-local existential choices.
MARKED CONTRADICTION: assume P=NP. First fix ordinary explicit QBF2 and Circuit-SAT algorithms and finite exponents. U2412 obtains a genuine microscopic source PCP by explicit Q1 construction and fixed QBF2 algorithm on complete input followed by efficient PCP for the descriptor E language. This does not give Gamma_e lower bounds for actual V. On an explicit small sample of labelled addresses, an explicit circuit-feature fitting decision can be made by SAT, but that only finds a feature if it exists; the capped adversary can have exponentially many support pairs, and no admissible bounded encoding/edge guarantee follows. U2463 supplies a decisive generic countertest: under the same marked assumption its deliberately different source-preserving hard-table PCP wrapper has NO capped one-sign root on large sources. The new theorem would produce a deterministic capped root if its smooth premise held for that wrapper, so no generic implication from perfect completeness, local verification and collapse to the smooth margin is valid for arbitrary source-preserving V. This does not refute the literal original V's acquisition. END marked contradiction. Next smallest target: show actual source-specific weak edge against every seed-capped adversary for some fixed cheap feature family, or prove a source-correct alternative V with that property without adding an independent hard table. No claim that the nonuniform feature mixture is computed uniformly. No established nonrelativizing or nonalgebrizing hinge.

## 5. PIAC
For the ORIGINAL canonical PIAC bit family (not U2458's replacement), if a source-correct PCP with polylog branch, address and seed widths at fixed k has the capped margin >=n^(-s(k)-o(1)) on each YES for features of full size n^(c(k)+o(1)), with fixed score margin as above, the paid one-round protocol commits the complete deterministic feature list before random seed and evaluates proof reads from it. Both message and full leaf exponents <=c(k)+2s(k), with all physical transcript and circuit costs. Audited compilation yields E(k)<=2c(k)+4s(k); fixed a times this must be <k for contradiction. Nonuniform sample lists used only in PIAC endpoint, not CAS. No such source property or crossing acquired.

## 6. Executed finite numerical audit
Python/SciPy: enumerate all 15 nonempty symmetric feature subfamilies on three addresses (four negation pairs), all 35 sets of three different nonempty seed scopes (seven possible), and epsilon=t/3 for t=1,2,3. Absorb label signs into feature outputs. The adversary extreme rows select t distinct seeds and one address per selected seed. Solve primal and dual separately. Observed 1575 instances, 1071 positive margins, 504 zero margins, no primal-dual discrepancy >1e-7 and no case with at least t seed minima below gamma/2 (tolerance 1e-8). The exact theorem uses gamma; numeric test uses gamma/2 for robustness. Finite LP test, not an asymptotic benchmark or native high verifier execution.

```python
import itertools, numpy as np
from scipy.optimize import linprog
pairs=[(1,)+x for x in itertools.product([-1,1], repeat=2)]
scopes=[s for r in range(1,4) for s in itertools.combinations(range(3),r)]
cases=positive=zero=bad=duality=0
for mask in range(1,16):
    f=np.array([v for i,p in enumerate(pairs) if mask>>i&1 for v in (p,tuple(-x for x in p))],float)
    nf=len(f)
    for ss in itertools.combinations(scopes,3):
        for t in (1,2,3):
            a=np.array([f[:,js].mean(axis=1) for ix in itertools.combinations(range(3),t) for js in itertools.product(*(ss[i] for i in ix))])
            pr=linprog(np.r_[np.zeros(nf),-1], A_ub=np.c_[-a,np.ones(len(a))],b_ub=np.zeros(len(a)),A_eq=[np.r_[np.ones(nf),0]],b_eq=[1],bounds=[(0,1)]*nf+[(-1,1)],method='highs')
            du=linprog(np.r_[np.zeros(len(a)),1], A_ub=np.c_[a.T,-np.ones(nf)],b_ub=np.zeros(nf),A_eq=[np.r_[np.ones(len(a)),0]],b_eq=[1],bounds=[(0,1)]*len(a)+[(-1,1)],method='highs')
            assert pr.success and du.success
            cases+=1
            gamma=pr.x[-1]
            if abs(gamma-du.x[-1])>1e-7:duality+=1
            if gamma>1e-7:
                positive+=1
                margins=pr.x[:-1]@f
                lows=sum(min(margins[list(s)])<gamma/2-1e-8 for s in ss)
                if lows>=t:bad+=1
            else:zero+=1
print(cases,positive,zero,bad,duality)
# 1575 1071 504 0 0
```

Status: finite seed-capped margin compiler proved, conditional source-specific high and same-high low transfer proved; collapse-derived margin and high acquisition open; P versus NP OPEN.
