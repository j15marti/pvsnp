# SMA-1: Uniform spectral-majorant admission and a quadratic-phase counterexample

December 11, 2026, 02:09:35 UTC (December 10 Pacific). Synthesis track. **Status:** unconditional one-block compiler for a specified public-coin protocol promise, conditional fixed-clock and co-source diagonal implications, and an unconditional exponential spectral-majorant requirement on a simple quadratic example. P versus NP remains open. No claim of priority for small-bias spaces or Fourier duality, and no independent referee certification.

## 1. Intake and scope

Retrieved root README (observed blob 78a23a80353ec7dfedc3593adf39a04cd4075347), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, identical to the retrieved [pnp original](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), and the proof and resource sections of [STMA](2026-12-11_010848Z_SIMULTANEOUS_TRANSLATED_MERLIN_ADMISSION.md), blob 01efe4867a1f22175aefbd1e333682bceff7eb0e. STMA authenticates a single translated sample by two blocks. Here a deterministic uniform sample removes the sample guess, if the low-side good-seed sets have inexpensive spectral majorants. Unlike a promise of small full history, this requires only a semantic property of an upper envelope on low inputs. No supplied Fourier description is trusted, and none is needed to run the checker.

Targeted actual report retrieval from all tracks (not independent validation of every derivation):
- [CRF-7](../../time_indexing_agents/01_diagonal_reflection/2026-12-11_0114Z_quadratic_affine_cover_and_relational_correction.md): explicit affine covers may be large even on a relationally easy source.
- [ASQ](../../time_indexing_agents/02_epsilon_contraction/2026-12-11_0133Z_affine_slice_selector_quotient.md): quotient aggregation can encounter cubic counting; no all-input small common slices.
- [RRQ](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0133Z_reverse_rank_quotient_interpolation.md): exact reverse-rank game quotient, not free authentication of the payoff.
- [WCI](../../time_indexing_agents/04_resource_barriers/2026-12-11_0144Z_weighted_choice_index_checkpoint.md): joint guarantees for a compressed choice-index/checkpoint simulation, not arbitrary branches.
- [CNM](../../time_indexing_agents/05_magnification_witnesses/2026-12-11_0154Z_critical_neighbor_majority.md): independent virtual clause changes do not automatically transfer to compact ordinary inputs.
- [AIPI](../../time_indexing_agents/06_proof_integration/2026-12-11_adversary_indexed_protocol_interpolation.md): asymmetric strategy-table cost for honest nonlinear interpolation protocols; not a local admission cost.
- [RPI](../07_fixed_clock/2026-12-11_0118Z_RUN_POWER_INVARIANT_EQUIVALENCE.md): augmented full iteration coverage retains E-wide circuit easiness.
- [AMFA](../08_robust_algebraic/2026-12-11_0127Z_RIDC_AFFINE_MARGINAL_FLOW_ADMISSION.md): charged affine marginal checks and signed weights.
- [GDA](../09_dependency_fast_forward/2026-12-11_0137Z_GUARDED_DUAL_GRAMMAR_ADMISSION.md): guarded affine feedback and exact dual certificates, not arbitrary nonlinear switching.
- [AFC](../10_circuit_hardness/2026-12-11_0142Z_ADAPTIVE_FRESH_BIT_CALIBRATION.md): charged adaptive fresh-bit predictions, not independent information created by a deterministic trace.
- [SQS](../11_admission_shortcut/2026-12-11_015155Z_SIGNED_SQUARE_SUPPORT_ADMISSION.md): signed-square support differs from nonnegative rectangle representation.
- STMA and ADRA: simultaneous sampling and explicit affine admission, respectively.

Also retrieved actual [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex) (fd1d0645bbf2f8bd45abc1e0637dcd414e31d16c), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md) (e14759637cb21b97dbad63e8d835e5e6f9210311), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md) (d9f60ff186acf96a2d438987202ba5f1709db120), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI charges execution of a freely selected short witness program and needs a common input; the double-wrapper guard is source-specific; range avoidance charges configuration and padding costs. AXIOM-LOCAL is used in the actual IHD text as the source-bound local authentication method, not as an independent universal compression theorem. No schedule or other track changed.

## 2. SMA-1A: uniform one-block negative admission

Fix a uniform ordinary multitape public-coin protocol V(x,w,s,z), as in STMA. The source is actual x of length N, or an authenticated compact descriptor (prefix,binary N). Early commitment w has B bits; all r random bits s are revealed before the final response z of at most Q bits; the hard deterministic clock Q includes all source and message access. Define the Boolean good-set function F_w(s)=[exists z V(x,w,s,z)=1]. Independent responses to distinct revealed seeds are permitted, but the same w is retained. No additional secret coins or independent-prover consistency conditions are allowed.

Use normalized real Fourier coefficients on the Boolean group: hat f(t)=2^(-r) sum_s f(s)(-1)^(t dot s), and A(f)=sum_t |hat f(t)|. Let W>=1 be an actual public integer cap. The HIGH condition is max_w E F_w>=2/3. The COVERED LOW condition is: for every w there exists a real function g_w with g_w>=F_w pointwise, E g_w<=1/3 and A(g_w)<=W. These functions need not be represented, computed or found. In particular g_w>=0. The cap W is fixed by the verifier, not guessed or inferred from the promise. A plain low-gap input need not be covered.

**Theorem.** There is one deterministic uniformly generated multiset S of K=O((r+1)^2 W^2) seeds such that the following single universal block accepts every covered low input and rejects every high input, for every commitment/response syntax allowed by the original verifier:

    forall (w,y,z_1,...,z_K):
        2 sum_i V(x,w,y XOR s_i,z_i) < K.                 (1)

All lengths and the matrix time are bounded by

    soft-O(M+B+K(Q+r+1)),                              (2)

where M is one-time source handling, N on explicit input and polylog(N) for compact descriptors whose genuine access is included in Q. For polynomial scales the tilde hides only fixed polylog factors. The sample is independent of x,w and has no advice or witness cost.

Proof. A multiset with nontrivial parity biases at most epsilon has |E_S f - E_uniform f| <= epsilon A(f), by Fourier inversion and the triangle inequality. A translation changes Fourier signs but not absolute values. Set epsilon=1/(12W). Construct a power-of-two field size L>=12(r+1)W, less than twice this bound, and enumerate all pairs (a,b) in GF(L)^2. For each pair define the r-bit seed by s_j=ell(a b^j), j=0,...,r-1, where ell is any fixed nonzero GF(2)-linear functional (e.g. one coordinate in the polynomial basis). For nonempty parity t, the average over a is zero unless the nonzero polynomial sum_j t_j b^j vanishes. It has at most r-1 roots. Thus the bias is at most (r-1)/L<=epsilon. The trivial r=0 case has one empty seed. Enumerating all pairs counts multiplicities; no distinctness assumption. This is the elementary finite-field small-bias construction (cf. [1,2]).

For covered low inputs, every translation and commitment satisfies E_S F_w(y XOR s)<=E_S g_w(y XOR s)<=1/3+1/12=5/12<1/2. Every choice of responses satisfies (1). For high inputs, fix a genuinely high w. For any multiset S, averaging over y gives E_y E_S F_w(y XOR s)=E F_w>=2/3. Some y has at least that fraction of good occurrences; choose an actual accepting response separately at each such occurrence. This produces a valid challenge falsifying (1). In particular NO spectral assumption is needed on high inputs, and even a false claimed majorant could not defeat high-side soundness. No majorant is ever accepted as a certificate. Intermediate gap/uncertified low cases are not promised admission. QED.

**Uniform implementation.** Enumerate monic binary polynomials of degree log_2 L until an irreducible one is found; test by gcd with X^(2^j)-X for j=1,...,floor((log_2 L)/2). Modular repeated squaring and Euclidean division take polylog(L) bit time per candidate; every reducible degree-m polynomial has an irreducible factor of degree at most m/2. Thus setup O(L polylog L), including enumeration, not free field advice. All arithmetic on field elements uses polynomial bit cost in log L. A fixed multitape implementation can generate each r-bit seed in O((r+1)polylog L) by successive products, not an r-by-r matrix. Use a shared authentic source tape and w tape copied once. For each invocation reset only the head movement/scratch actually used in Q steps, and stream one padded response at a time; count successes by binary addition. All source copies and reset work are charged. The complementary predicate is an ordinary nondeterministic machine: guess w,y and a response per slot, accept iff at least K/2 invocations succeed. Invalid replies do not count. This proves coNTIME admission with the same charged time, independently of how hard it is to evaluate F_w. Do not replace ordinary V by a free RAM interpreter. A bounded-word RAM variant needs the charged trace sorting of STMA/RTA, with all trace bits and static reads included; we use only multitape V below.

## 3. Structured coverage consequences (unconditional)

An affine-flat indicator has Fourier norm 1 (empty flat 0): its Fourier support is the annihilator of its translation space, with equal coefficient magnitudes equal to its density. Thus a nonnegative weighted sum of affine indicators of total weight <=W and total mean <=1/3 is an admissible majorant of any good set it dominates. Signed sums are also allowed if the final function is a genuine pointwise upper envelope; the sum of absolute weights bounds A. If a nonnegative envelope is a sum of squares of signed affine sums, submultiplicativity A(fg)<=A(f)A(g) follows from Fourier convolution, so the sum of squared absolute-weight sums is sufficient. This connects to AMFA/SQS signed support without assuming their proof flow gives an envelope of the required mean.

If F_w depends on at most t arbitrary linear parities of the seed, its Fourier support has at most 2^t entries. Cauchy-Schwarz and Parseval give A(F_w)<=2^(t/2) sqrt(E F_w)<=2^(t/2). The linear map and labels may depend arbitrarily on w and x; neither must be generated by the sample algorithm. Use W=ceil(2^(t/2)) as an explicit cap if low gap holds. In particular the cap is independent of B and the number of distinct commitments, unlike STMA's general union bound. Exact affine good sets have W=1 regardless of codimension; not every small affine constraint system yields such a good set if the last reply participates nonlinearly. This is a sufficient low-side property only. STMA's guessed sample can be smaller than this deterministic sample; there is no uniform time dominance.

## 4. Diagonal and retained-epsilon transfer

For fixed d>=3 let C_d be PACD's complementary nondeterministic clock source (native cutoff N^(d-1)); U_d is its complement. On every U_d positive require high gap. On covered C_d positives require the stated majorant property. On malformed sources reject using the genuine format. Let B=N^(b+o(1)), Q=N^(q+o(1)), r+1=N^(tau+o(1)), W=N^(omega+o(1)), with fixed nonnegative exponents. On compact inputs the universal matrix has exponent

    a0=max(b, 2 tau + 2 omega + max(q,tau)).              (3)

Use positive rational caps with strict slack, chosen after the hypothetical uniform solver exponent is fixed; do not treat a vanishing exponent as a native clock. If r is zero, treat it separately or use this conservative bound. If t<=kappa log_2 N in the parity case, 2 omega<=kappa+o(1). Explicit sources put a=max(1,a0). On compact descriptors scan the original input once, then run the bounded predicate using that authenticated descriptor.

Under NP=coNP, fix one NP algorithm for the ordinary coNP language of unary-clock bounded nondeterministic rejection with a fixed polynomial exponent gamma (take a larger rational and include encoding and construction costs). Since (1) is a single universal block, coNTIME converts to NTIME with one slowdown, time N^(max(1,gamma*a0)+o(1)) for compact inputs, N^(gamma*a+o(1)) explicitly. For D_d the deterministic diagonal source, use a protocol for its complement instead; under P=NP with one fixed SAT exponent c and model-matched quasilinear Cook-Levin reduction of the bounded ordinary nondeterministic complement of (1), deterministic admission time is N^(max(1,c*a0)+o(1)) compactly, N^(c*a+o(1)) explicitly. Unlike STMA's two-block deterministic admission, this takes one slowdown. The exact reductions charge the unary clock, construction and full encoded input length. If the SAT conversion's quasilinear exponent is unavailable, use the uniform unary-clock collapse exponent instead of c.

**Factor pushing an algorithm into a forbidden region (conditional, specified model):** gamma*a0<d-1 for compact C_d (gamma*a<d-1 explicit), or c*a0<d-1 for compact D_d (c*a<d-1 explicit). The fixed converted sound machine's own prefix eventually accepts in the source but never in that admission, by PACD/IHD. Positive-density cylinders use the explicit bound. In particular d=3, first fix c, then choose fixed rational clocks making c*a0<2. If for every such sufficiently small budget the same uniformly specified source-bound scheme covers every eventually accepting prefix infinitely often, separation follows. More generally an effectively enumerable sound portfolio is allowed by EPD. At unbounded fixed d, sublinear a(d) or retained contraction a_J<=kappa*d*prod_j(1-epsilon_j)+K_J with divergent sum epsilon_j, 0<=epsilon_j<1, and K_J independent of d for each fixed J, gives the crossing by choosing finite J after gamma then large fixed d. Good lengths must coexist across all resources. No such contraction or coverage has been established.

For the asymmetric CRF-6 route let R be the complementary existential threshold test, not presumed sound on intermediate inputs. Its exponent is a (or a0 with one explicit scan). If an independent correction Z has charged exponent v, the same CRF-6 error identity and diagonal test give max(gamma*a,v)<d-1 explicitly; vanishing sum of the three error densities along a common infinite sequence would suffice. High inputs always pass R, covered low inputs never pass R, so residual raw false positives are confined to uncovered negative sources if high/low alignment is correct. An arbitrary low-gap verifier does not guarantee such coverage. No assertion of exact IHD history lookup from (1); exact local history authentication remains necessary for FCIC/IDC/RIDC.

## 5. SMA-1B: a simple quadratic good set requires exponentially large spectral majorants

This challenges an attractive proposal to combine arbitrary quadratic phase compression (ASQ/DQCA, AMFA) with the uniform sampler merely because a quadratic predicate has a short algebraic description.

Let r=2m+1, m>=3, seed (a,x,y) with a one bit and x,y in GF(2)^m. Let G={(0,x,y):x dot y=1}. A genuine ordinary verifier with no commitment or adaptive response can compute the indicator in O(m) bit time. Its uniform density is p=(1-2^(-m))/4<=1/3. Define h(a,x,y)=[a=0](-1)^(x dot y). Direct character summation over y and then x gives every normalized Fourier coefficient of h magnitude 2^(-m-1): the quadratic character on the two m-bit blocks has coefficients 2^(-m)(-1)^(u dot v), and the bit indicator contributes 1/2. Let g be ANY real majorant of 1_G of mean <=1/3. Then g>=0, and

    E gh <= E g - 2 E[g 1_G] <= 1/3-2p <= -5/48.

Parseval duality yields |E gh|<= A(g) max_t |hat h(t)|, so

    A(g) >= (5/24) 2^m.                               (4)

No restriction to affine lists, nonnegative weights, canonical extension or computable g is used. This also excludes a low total absolute-weight affine-sum or a low squared-weight envelope as in Section 3. If r=N^(tau) for fixed tau>0, the necessary W is exponential in r for this elementary low-gap protocol. Even r=Theta(d log N) can force a positive normalized spectral exponent. This is a proved lower bound on the envelope norm for this particular representation property, not a lower bound on the decision or on every fixed sampler. The example is easy to recognize by direct computation or STMA (B=0), and is not necessarily the diagonal machine's self-prefix. The lower bound concerns low-mean envelopes, not the Fourier complexity of the ordinary source's answer bit. It rules out a generic inference from algebraic degree two or a small exact arithmetic expression to low spectral mass. No unrestricted SAT lower bound follows.

## 6. Williams and joint-resource audit

- Buss-Williams [3], Theorem 1.1: for the specified random-access deterministic SAT model, subpolynomial space and time exponent c<2 cos(pi/7) are excluded; their R0-R2 rule system cannot prove a larger subpolynomial-space threshold. This is not a solver upper bound. In the regime 1<c<2, 0<s<1, c+s<2, Theorem 9.18 states a refutation exists iff an ABE triple (mu,nu,l) exists with c*mu*s<1 and rho=c(c+l*s)*nu/(c+s)<1. Seed (1,c+s-1,1) and prescribed composition/subsumption are in Lemmas 7.13 and 7.23. The present sampler is a promise protocol conversion, not a simultaneous time-space bound on a complete SAT solver or an additional justified ABE rule. Original SAT encoding n and source scale N are different. No new master-test crossing.
- Williams [4], Theorems 1.1-1.2: a superpolynomial saving over 2^v poly(v^k) for general Circuit-SAT on v inputs and v^k gates for every fixed k in the allowed co-nondeterministic or deterministic time implies NEXP not subset P/poly. Time O(2^((1-delta)v) poly(C)) for fixed delta>0 and C gates implies exponential general circuit lower bounds for a language in E^NP. P=NP would meet these premises after polynomial encoding and collapse E^NP to E, but it does not imply conflicting unrestricted circuit upper bounds. Do not confuse infinitely-often hardness with almost-everywhere hardness. ACC [5] is fixed depth and fixed modulus, and NEXP not subset ACC/poly does not exclude unrestricted circuits. Our Fourier envelope property is restricted and not a lower bound against arbitrary Boolean circuits. FCIC-SU/RPI full-value E-wide easiness remains a stronger target; no semantic-to-history implication follows.
- Williams STOC 2025 [6]: for deterministic multitape time t(n)>=n, DSPACE(O(sqrt(t log t))) simulation. It can apply to an actual deterministic matrix (with input size included in t); not to the nondeterministic threshold predicate as a deterministic time-preserving speedup. Shalunov CCC 2026 [7] directly evaluates explicit bounded-fan-in C-gate circuits in O(sqrt(C log C)) space. Ordinary time-t matrix circuitization incurs O(t log t) gates via oblivious simulation, plus complete encoding and input layout. These are space-only simulations, with no simultaneous time or CM bound. Do not insert their space into the original fast execution.
- Sibgatullin-Williams Dec 9 2026 preprint [8] gives QLIN-completeness for several problems in bounded random-access models; the stated subquadratic multitape and sublinear-space transfer consequences do not give a quasilinear deterministic RAM-to-multitape simulation. It also discusses a recent preprint's RAM sublinear-space simulation question. We do not assume a new simultaneous time guarantee. Our field generator is ordinary sequential arithmetic.
- Same-execution time T in (2), streaming workspace bounded conservatively by soft-O(M+B+Q+r+1+log W), including copies and one response. If an entire challenge is resident, charge its actual length instead. For local bit-write footprint, T<=CM<=T max(1,S); retaining B bits across K invocations would imply a resident lower bound only if actually retained and counted as work. No arbitrary solver must use that implementation. Circuit size upper bounds for this deterministic matrix are not gate lower bounds for a general SAT solver. No entropy multiplication by the virtual clock. WCI's independent joint choice-index/checkpoint hypotheses cannot be inferred from the existence of spectral envelopes.
- Relativization: finite Fourier averaging and seed construction work even for oracle-defined good sets. The diagonal and uniform collapse conversion also relativize in compatible oracle models. Neither signed arithmetic nor fixed ordinary code inspection certifies nonalgebrization. There is no large, efficiently recognizable natural property proved useful against general circuits here. The required ordinary-source coverage or mandatory transfer must independently do the work; no barrier bypass proved.

## 7. Reproducible finite sanity checks

Executed JavaScript (below) checks finite-field parity biases against the root bound for 2,554 nontrivial characters across fields of degrees 2,3,4,5 and seed lengths up to 9; zero discrepancies. Fast Walsh transforms of h for m=1,...,8 checked 174,760 coefficients with zero discrepancies, including density counts. These are finite checks, not proofs of the asymptotic statement or coverage.

```js
function parity(x){let p=0;while(x){p^=1;x&=x-1;}return p}
function mul(a,b,m,poly){let c=0;while(b){if(b&1)c^=a;b>>=1;a<<=1;if(a&(1<<m))a^=poly;}return c}
let chars=0,bad=0;
for(const [m,poly] of [[2,7],[3,11],[4,19],[5,37]]){
 let F=1<<m;
 for(let r=1;r<=Math.min(F,9);r++){
  let hist=new Int32Array(1<<r);
  for(let a=0;a<F;a++)for(let b=0;b<F;b++){
   let p=1,s=0;
   for(let j=0;j<r;j++){s|=(mul(a,p,m,poly)&1)<<j;p=mul(p,b,m,poly)}
   hist[s]++;
  }
  for(let t=1;t<(1<<r);t++){
   let sum=0;for(let s=0;s<hist.length;s++)sum+=(parity(s&t)?-1:1)*hist[s];
   chars++;if(Math.abs(sum)>(r-1)*F)bad++;
  }
 }
}
let fourier=0,badFourier=0;
for(let m=1;m<=8;m++){
 let size=1<<(2*m+1),mask=(1<<m)-1,f=new Int32Array(size),p=0;
 for(let s=0;s<size;s++){
  let a=s>>(2*m),q=parity((s&mask)&((s>>m)&mask));
  f[s]=a?0:(q?-1:1);p+=a===0&&q===1?1:0;
 }
 if(p!==(1<<(2*m-1))-(1<<(m-1)))badFourier++;
 for(let k=1;k<size;k*=2)for(let i=0;i<size;i+=2*k)for(let j=i;j<i+k;j++){
  let a=f[j],b=f[j+k];f[j]=a+b;f[j+k]=a-b;
 }
 for(let z of f){fourier++;if(Math.abs(z)!==(1<<m))badFourier++;}
}
console.log({chars,bad,fourier,badFourier});
```

## 8. Closing assessment and next experiment

**Challenge to completing the proof:** derive a uniform source-bound public-coin protocol for actual U_d positives and covered C_d positives with subcritical (3), or the asymmetric CRF-6 error guarantee. The quadratic example refutes degree-based spectral compression, even with arbitrary real majorants. Try a hybrid sampler using exact quadratic character moments (not Fourier L1 of their expansion), then test whether conservative RWB extensions produce a genuine low-mean envelope in that norm without needing to evaluate the whole nonlinear history. A family whose low-side majorants have small *known cap* but no efficiently discoverable expansion suffices; the checker remains sound on high cases without guessing it. A generic PCP or generic arithmetization does not prove this coverage. EPD permits heterogeneous sound formats, but not noneffective selection or a free source-membership oracle. No separation, independent certification, or general native implementation has been established. P versus NP remains open.

## References

1. Naor and Naor, [Small-bias probability spaces: efficient constructions and applications](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf), SIAM J. Comput. 22 (1993).
2. Alon, Goldreich, Håstad and Peralta, [Simple constructions of almost k-wise independent random variables](https://www.wisdom.weizmann.ac.il/~/oded/p_aghp.html), Random Structures & Algorithms 3 (1992); see field-construction addendum.
3. Buss and Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Comput. Complexity 24 (2015), Theorems 1.1 and 9.18.
4. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf), SIAM J. Comput. (2013), Theorems 1.1 and 1.2.
5. Williams, [Nonuniform ACC Circuit Lower Bounds](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf), JACM 61 (2014).
6. Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025.
7. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://doi.org/10.4230/LIPIcs.CCC.2026.3), CCC 2026.
8. Sibgatullin and Williams, [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/), ECCC, Dec 9 2026.
