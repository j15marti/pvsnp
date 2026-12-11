# QMA-1: Asymmetric two-source quadratic-majorant admission

December 11, 2026, 03:01:51 UTC (December 10 Pacific). Synthesis track. Status: unconditional scoped compiler, a quadratic sample-support lower bound, and conditional diagonal implications. P versus NP remains open. The low-degree PRG principle is established literature; contribution here is the asymmetric error accounting, charged application and matching-order necessary sample support. Independent review and priority check pending.

## 1. Actual intake

Read current root README blob c0b6aded66e95af422ba651ae320c786c733c28d; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) 83d9ab875edd908e57046cff034268d967fc4842; [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) 9adda406d3e199c095258ccfcbb69630498dfd5f; [SMA](2026-12-11_020935Z_SPECTRAL_MAJORANT_ADMISSION.md) 9f019bbaa5e4cc77cee4515cabac3031c20bfea9; STMA and PACD as integrated in the README. The current quadratic direction is motivated by SMA's gated inner-product lower bound for linear Fourier majorants.

Actual specialist reports consulted:
- [CRF-7](../../time_indexing_agents/01_diagonal_reflection/2026-12-11_0114Z_quadratic_affine_cover_and_relational_correction.md): separate-copy affine slices lose nonlinear equality.
- [SEC](../../time_indexing_agents/02_epsilon_contraction/2026-12-11_0223Z_sparse_event_coset_contraction.md) 290c85ac1cea516d6efd07fa02ce7123c54ee92f: count-preserving sparse trace encoding, selector aggregation still costs exact acceptance-gap evaluation. Also actual [DQCA](../../time_indexing_agents/02_epsilon_contraction/2026-12-11_0119Z_dyadic_quadratic_character_admission.md), which authenticates a dyadic carry forest, not a low-complexity envelope.
- [CSG](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0229Z_causal_signed_gauge_admission.md): semantic periods are not authenticated by syntactic gatewise periods in general.
- [MCR](../../time_indexing_agents/04_resource_barriers/2026-12-11_0250Z_memoized_choice_replay_retained_floor.md): retained decoder witness vs ephemeral replay time, scoped to joint promises.
- [PMS](../../time_indexing_agents/05_magnification_witnesses/2026-12-11_0246Z_partial_mask_streaming_capacity.md): partial mask streaming lower bounds, not unrestricted local reductions.
- [AIPI](../../time_indexing_agents/06_proof_integration/2026-12-11_adversary_indexed_protocol_interpolation.md): asymmetric strategy table costs apply to extraction; not local admission.
- [FCA](../07_fixed_clock/2026-12-11_021253Z_FUNCTIONAL_CONTRACT_ADMISSION.md): exact repeated-call consistency; uniform semantic skeleton remains unproved.
- [PASA](../08_robust_algebraic/2026-12-11_0221Z_RIDC_POSITIVE_AFFINE_SUPPORT_ADMISSION.md): quadratic explicit verification exponent, positive affine graph representation lower bound.
- [WNA](../09_dependency_fast_forward/2026-12-11_0238Z_WEIGHTED_ADDRESS_NILPOTENT_ADMISSION.md): nilpotent prefix products, not arbitrary feedback compression.
- [AARC](../10_circuit_hardness/2026-12-11_0242Z_ADAPTIVE_AFFINE_RANK_CALIBRATION.md): adaptive rank and charged leakage, no forced forecasts.
- [SQS](../11_admission_shortcut/2026-12-11_015155Z_SIGNED_SQUARE_SUPPORT_ADMISSION.md): signed squares escape certain nonnegative support bounds.
- SMA, STMA, EPD and ADRA for synthesis.

Retrieved actual pnp [IHD](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex) (same blob), [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). Their common-input, guarded shrinking, actual query/acquisition and finite-window obligations are not interchangeable. AXIOM-LOCAL is used only as the explicit source-bound authentication method in the IHD text, not a standalone contraction theorem. This intake is focused, not a referee audit of the entire corpus.

## 2. QMA-1A: asymmetric quadratic fooling (unconditional)

Let X,Y be independent distributions on GF(2)^r, alpha- and beta-biased respectively (every nontrivial linear character has absolute expectation at most alpha or beta). U denotes uniform. For every polynomial p of degree at most two over GF(2), put f(z)=(-1)^p(z), mu=E_U f, and delta=E f(X+Y)-mu. Then

    delta^2 <= alpha + beta^2 + 2 alpha beta.                 (1)

Proof: define H(x)=E_Y f(x+Y). By Cauchy-Schwarz, delta^2 <= E_X (H(X)-mu)^2. For fixed y,y', f(x+y) f(x+y') is the sign of an affine polynomial in x, since the degree-two terms cancel. Thus |E_X H^2 - E_U H^2| <= alpha. By normalized Fourier convolution and Parseval, E_U (H-mu)^2 = sum_{t != 0} hat f(t)^2 hat Y(t)^2 <= beta^2. Consequently delta^2 <= beta^2 + alpha - 2 mu delta. To bound the last term, use the exact identity mu f(z)=E_t f(z) f(z+t), with uniform independent t. The same derivative is affine and X+Y is alpha*beta-biased by independence. Comparing its expectations at X+Y and U gives |mu delta| <= alpha beta, even if mu=0. This establishes (1) for arbitrary quadratic forms, including rank zero and translations; no rank or bias promise. The proof is a degree-two asymmetric variant of the derivative/second-moment arguments of Bogdanov–Viola and Viola [1,2]. It is not a claim to improve all known low-degree PRGs.

For desired error eta in (0,1], choose alpha=eta^2/4, beta=eta/2. The RHS is eta^2/2+eta^3/4 <= 3 eta^2/4. Use SMA's explicit elementary field sample: for L a power of two >= (r+1)/bias and < twice this bound, list s(a,b)_j=ell(a b^j), j=0..r-1, over all pairs in GF(L), with ell a fixed nonzero linear functional. A nonzero parity corresponds to a nonzero polynomial of degree <=r-1 in b; averaging a gives zero except at roots, so absolute bias <=(r-1)/L. Thus the multiset of sums of the two independent lists has size

    K = O((r+1)^4 eta^(-6)).                              (2)

Choosing both lists at bias O(eta^2) gives the weaker W^8 factor; the unequal biases remove two powers. All multiplicities count. This bound is deliberately conservative: Ta-Shma's almost-optimal small-bias codes [3] may reduce support, but a near-linear total sequential generation and delivery bound for the chosen implementation must be proved before substituting a better exponent.

Uniform ordinary bit-time: construct both fields by enumerating monic binary polynomials and testing irreducibility by modular repeated squaring and gcd with X^(2^j)-X for 1<=j<=floor(m/2), m=log2 L. Cost O(L polylog L) for each field, included in K. Enumerate the four field-element counters; compute each r-bit sum by successive products in its two fields and XOR, O((r+1) polylog L) per slot. No precomputed list or free finite-field advice. r=0 is handled by the single empty seed. All caps are actual computable integers.

## 3. QMA-1B: exact one-block negative semantic admission

Use STMA/SMA's genuine ordinary public-coin verifier V(x,w,s,z): fixed B-bit early commitment w, all r seed bits revealed, one independent late reply z of length at most Q; the hard deterministic Q-step clock includes every source and message access. Define F_w(s)=[exists z V(x,w,s,z)=1]. HIGH means some w has mean F_w>=2/3. COVERED LOW means every w has a pointwise real majorant g_w>=F_w with mean <=1/3 and a finite expansion

    g_w(s)=sum_j c_j (-1)^p_j(s),    degree(p_j)<=2,
    sum_j |c_j|<=W,

for a public integer W>=1. No expansion, coefficients, rank or envelope need be discovered or supplied; these are coverage premises only. The dictionary includes affine phases and constants. The number of terms is irrelevant once the absolute weight cap is proved. Set eta=1/(12W) in (2). For every translation t and every commitment, the sample mean of g_w(s+t) is at most 1/3+1/12=5/12 by (1), since translation preserves degree and the uniform mean. Every late reply has V<=F_w. Thus the single universal predicate

    forall w,t,z_1,...,z_K : 2 sum_i V(x,w,t+s_i,z_i) < K       (3)

holds on covered low inputs. On HIGH, for ANY multiset of shifts the mean over t of its shifted F_w average equals the uniform mean >=2/3 for the high commitment. Some t gives at least this fraction, and actual successful independent replies supply a violating challenge. Hence high-side soundness holds for every challenged input without any spectral condition or trusted guessed data. There is no compact strategy requirement; private coins, immutability across independently answered PCP queries and multiple adaptive rounds are not modeled by this theorem. If those constraints exist they must be authenticated separately.

Charged sequential matrix time and complement's witness length are at most soft-O(M+B+K(Q+r+1)), where M is one-time explicit source handling or compact descriptor handling. Copy w once, stream replies, reset only heads and work cells actually used within Q, charge each reset and seed generation. Ordinary nondeterministic recognition of the violation guesses w,t and replies one at a time. There is no scan of all prior reply bits per invocation. Matrix time is polynomial in this actual encoded length for polynomial original-scale caps. Same matrix implementation has visited space O(M+B+Q+r+polylog K) if responses are streamed (count and fixed source copies included); cumulative memory is at most its time times that peak. A universal certificate tape may be considered read-only; explicit copies are charged as above. No lower bound on unrestricted space or circuit moves follows.

**Escape from the previous SMA example:** G={(a,x,y): a=0 and x dot y=1} has the exact expansion (1+(-1)^a)(1-(-1)^(x dot y))/4 of absolute weight 1 in quadratic characters, although SMA proved every qualifying ordinary Fourier majorant has exponentially large linear spectral norm. Its mean is (1-2^-m)/4. QMA covers it with W=1. More generally a conjunction of arbitrarily many quadratic equations has phase expansion with absolute weight <=1, by expanding its product of (1+/- phase)/2, since sums of quadratic polynomials stay quadratic. This is a genuine enlargement of coverage, not an efficient evaluation of the expanded sum. It DOES NOT turn arbitrary existential projections of quadratic systems into bounded quadratic norm; those are general nonlinear predicates.

## 4. QMA-1C: necessary quadratic sample support (unconditional)

Let D=1+r+binom(r,2) be the dimension of the Boolean degree<=2 polynomial space. For any sample with K distinct points, its vanishing subspace has dimension >=D-K, by K linear evaluation conditions. The number of degree<=2 polynomials whose alternating polar matrix has rank <=6 is at most 2^(13r+1): any rank<=6 binary matrix is a product of r-by-6 and 6-by-r binary matrices (padding allowed), yielding <=2^(12r) matrices; the quadratic coefficients are fixed by the polar matrix, and there are 2^(r+1) affine parts. This overcounts, which is harmless.

If D-K>13r+2, the vanishing subspace contains q1 outside this low-rank set, then contains q2 outside the union of that set and its translate by q1, because its size exceeds twice the bound. Thus q1,q2,q1+q2 all have polar rank >=8 (alternating rank is even). Each sign has uniform absolute mean <=1/16: the square of its mean equals the average derivative expectation over shifts; only radical shifts may contribute, so the square is <=2^(-rank). Define

    F(s) = [q1(s)=0 and q2(s)=0].

Its mean is <= (1+3/16)/4=19/64<1/3, and it has a quadratic-character expansion of absolute weight <=1. Nevertheless it equals one at EVERY sample point. Equation (3) fails even at translation zero if this F is a good-set indicator. Thus a sample (even nonuniform or with arbitrary multiplicities) covering all such low predicates must have

    K >= D - 13r - 2 = Omega(r^2).                         (4)

Strictly, if the right side is nonpositive it gives no information; the asymptotic claim holds for sufficiently large r. This can be one fixed ordinary uniform low-side verifier family: let w encode two full coefficient lists, check the three ranks >=8 by explicit Gaussian elimination, reject an invalid commitment, and accept iff both polynomials vanish; no final response needed. Time polynomial in r, B=2D, all costs charged. Every legal commitment is LOW with W=1, and the adversarial commitment can depend on the proposed sample. Therefore the lower bound applies even to source-independent universal sample selection within this single protocol family. It is not a SAT time bound, and a source-aware verifier can simply decide that this particular family is always low. It also does not exclude STMA's existential sample; STMA has B=Theta(r^2) here, consistent with the lower bound.

For comparison, a nonuniform sample of O((D+1) eta^-2) independent uniform points simultaneously approximates all 2^D quadratic characters by Hoeffding and the union bound; translations need no extra union factor. This is existence, not a uniform deterministic generation theorem. Charging an exhaustive search for such a sample would destroy the claimed runtime. Hence for constant W the support lower bound matches the nonuniform existence order, while the elementary uniformly generated construction in (2) is not optimal.

## 5. Fixed-clock, density and retained-epsilon transfer

Let D_d be the deterministic IHD source and C_d the PACD complementary co-source on original N-bit inputs with native diagonal deadline N^(d-1), d>=3 fixed. For C_d require HIGH on every U_d-positive input and covered LOW on the requisite C_d-positive inputs. For D_d require HIGH on every D_d-negative input and covered LOW on the requisite D_d-positive inputs. This is a source-specific protocol premise, not proved by the sampler. Alternatively an approximate use must include high-side gap failures in CRF's total error, not quietly assert exact soundness. Use one shared ordinary verifier code on all lengths and all prefixes. Fix a compact descriptor (binary N,prefix) only for the canonical zero-tail source and authenticate it with one explicit near-linear scan before collapse. For arbitrary explicit cylinder inputs the full source length stays inside the matrix bound, unless a genuine compact source access proof is supplied.

Take fixed positive rational clock caps for B<=N^b, Q<=N^q, r+1<=N^tau, W<=N^omega (fixed slack, ceilings and exact polynomial arithmetic). W may be constant, then use arbitrarily small fixed positive slack. The compact exponent is

    a0=max(b,4tau+6omega+max(q,tau)).                      (5)

The complement of (3) is an ordinary unary-clock bounded nondeterministic computation. If P=NP, first fix a uniform SAT exponent c on the ordinary multitape encoded-CNF model, use quasilinear Cook-Levin/oblivious simulation on the full padded computation input, and convert ONE block. Equivalently use a fixed polynomial universal unary-clock decider with a perhaps larger exponent. Resulting deterministic sound admission of D_d has total compact exponent max(1,c*a0); under NP=coNP, fixed uniform unary-clock slowdown gamma gives sound nondeterministic C_d admission exponent max(1,gamma*a0). For explicit sources replace a0 by max(1,a0) inside slowdown. Strict c*a0<d-1 or gamma*a0<d-1 excludes eventual self-prefix admission; d=3 needs ca0<2. No need to determine a uniform o(1) rate. For fixed d, after c or gamma is fixed choose fixed rational caps meeting strict slack. The subcritical machine is ordinary, its own fixed prefix is eligible eventually, and all its relevant branches fit the native deadline. If coverage is infinitely often on every eventually accepting compact prefix, it contradicts this one. For the explicit cylinder, missed coverage has fixed positive density; vanishing missed accepting density along a common infinite sequence suffices. EPD extends to effective externally sound heterogeneous portfolios, not arbitrary noneffective per-length choice. Ordinary high-side soundness here concerns protocol semantics; exact local native transition authentication still must hold for every guessed index when IHD/RIDC is used as the underlying verifier, not merely for sampled transitions.

A retained contraction of b,q,tau,omega sufficient to make a0=o(d) on an unbounded set of fixed d would close the respective conditional route. In particular a bound a0<=kappa*d*prod(1-epsilon_j)+K_J with K_J independent of d and divergent sum epsilon_j (0<=epsilon_j<1), retained on the same source and same good-length sequence, permits choosing finite J after slowdown then large fixed d. No such contraction is established. Full-value FCIC/IDC still entails the E-wide infinitely-often subexponential circuit easiness in the output-preserving model; the semantic protocol does not reconstruct those outputs. RIDC approximate local correction only supplies a real transition-authenticated history if its own decoder is exact for every challenged address. A low-rank selector or quadratic source encoding does not prove that the projected good-seed sets have small quadratic-character norm. SEC's final-character formula asks for exact cancellation, which remains distinct from this majorant condition. FCA requires authenticated skeleton generation; PASA and SQS require actual support witnesses. None transfers their coverage for free.

**Challenge to completing the proof:** prove an actual ordinary source-bound gap protocol with jointly subcritical commitment, native checking, randomness and quadratic envelope budgets, or a source-matched independent correction achieving CRF-6's total vanishing error. The new sampler only verifies the consequence of such a promise. Generic PCP/interactive proof construction may spend the source horizon or more, and a one-bit semantic verifier need not recover a hard clean-cut predicate. Merely recognizing the computation's Boolean transition syntax does not supply these budgets.

**Factor pushing an algorithm into a forbidden region:** (5) and the single-slowdown inequalities give proved conditional coverage exclusion for the specified ordinary admission algorithm, on original input scale N. Equation (4) forces at least Omega(r^2) slots for the universal translated-sample format even W=1; materialized visits cost at least that much, and direct enumeration of distinct r-bit seeds costs Omega(Kr) bit output if it writes them all. This is a proved representation-specific resource floor, not a general SAT crossing. In particular the sampler upper bound is not itself a lower bound on all implementations. For a streamed implementation CM is bounded above by the actual run's work-space times time; rank or sample count alone forces no resident memory beyond storage assumptions, no circuit move lower bound, and no independent cut information-transfer lower bound. Any circuitization of this fixed multitape matrix costs O(T log T) gates with ordinary Pippenger–Fischer simulation, no per-length free advice. A proof of a low-degree character decomposition is not required for running the checker, but deriving its existence from the actual source is the mathematical coverage requirement. Acquisition costs would need to be added if using it as a constructive proof generator.

## 6. Mandatory Williams and barrier audit

- Buss–Williams [4] proves the subpolynomial-workspace random-access SAT exclusion for fixed 1<c<2cos(pi/7), on explicit encoded input scale n (strict lower-bound range; their specified alternation-trading rules have that ceiling). For positive space s in the specified domain 1<c<2, 0<s<1, c+s<2, Thm 9.18 characterizes refutation by an ABE-achievable triple (mu,nu,l) with c*mu*s<1 and rho=c(c+l*s)*nu/(c+s)<1. Lemma 7.13 gives (1,c+s-1,1); Lemma 7.23 composition has mu'=max(mu1,rho1*mu2), 1/nu'=1/((c+s)*mu1)+1/(rho1*nu2), l'=l2+1, with the paper's subsumption rules. Checked primary theorem and composition. QMA is a scoped protocol admission, not a complete simultaneous SAT time-space guarantee at scale n. No new achievable-triple rule or unrestricted crossing follows. PURC and MCR joint resource promises are not inferred from a space-only theorem.
- Williams [5] Thm 1.1: a superpolynomial savings over 2^v poly(v^k) for all fixed k for general v-input v^k-gate Circuit-SAT, in allowed (co-non)deterministic time, yields NEXP not subset P/poly. Thm 1.2: fixed eta>0 time 2^((1-eta)v) poly(m) for v-input m-gate general circuits in allowed (co-non)deterministic time yields a language in E^NP without 2^(epsilon v)-size circuits for some epsilon>0. P=NP gives those premises via polynomial encoded-size decision and E^NP=E by ordinary exponential padding; it does not contradict them without an upper bound. In particular infinitely-often hardness need not contradict infinitely-often easiness; use the separately proved canonical all-large-length hard table for the FCIC comparison. QMA does not produce the needed general circuit upper bound or solve general CAPP.
- Williams [6] unconditional NEXP not subset ACC (polynomial size, constant depth and fixed modulus, unbounded AND/OR/NOT/MOD gates); for fixed depth and modulus E^NP has corresponding 2^(n^delta) size hardness for some delta>0. No conversion of arbitrary Boolean verifier circuits to ACC at a useful size is known here. Quadratic majorants of a semantic predicate do not supply ACC implementation of the predicate or its native source.
- Williams STOC 2025 [7]: every ordinary multitape deterministic time-t(n) >= n computation has a deterministic simulation in O(sqrt(t log t)) space. Applies to the fully encoded deterministic matrix or, under marked P=NP, the actual deterministic compiled admission time, but not with an asserted simultaneous time bound. Shalunov CCC 2026 [8] obtains O(sqrt(m log m)) space for explicit m-gate circuit evaluation, including an appropriate ordinary input model. Applying it to a materialized O(T log T)-gate circuit gives a space bound, not free construction, access, or preserved time. None forces small CM in the same execution. In the compact source matrix use its actual explicit input length and charge certificate bits; do not feed a virtual table at unit cost.
- Sibgatullin–Williams December 9, 2026 [9] establish fine-grained RAM quasilinear completeness for several explicit problems and consequences for faster multitape simulations; the paper's abstract identifies truly subquadratic multitape algorithms for those problems as a simulation breakthrough. It does not give a deterministic quasilinear RAM-to-tape conversion or remove source-generation costs. We use ordinary multitape verifier throughout. Ta-Shma [3] addresses support size, not an automatic same-execution sequential time guarantee.

The combinatorial sampling theorem relativizes as a black-box implication about a genuine public-coin verifier. The source transition syntax and low-degree algebra do not certify a nonrelativizing or nonalgebrizing closing step. No natural-property usefulness/largeness/constructivity claim is made; no cryptographic hardness or ETH/SETH premise is used. An independent ordinary-computation coverage proof remains necessary. No separation claimed.

## 7. Executed finite checks

The following dependency-free JS checks the asymmetric estimate on all degree<=2 Boolean polynomials for r=1..4 and 30 deterministic pseudorandom pairs of distributions per dimension (128 draws each); also checks the rank-eight pair example on r=8. Results: 65,880 comparisons, zero violations, maximum observed ratio delta^2/RHS about 0.006987 (not evidence of tightness); 76/256 accepted in the explicit example, all 16 sample points x=0 accepted. The asymptotic proofs above, not these finite tests, establish the theorems.

```js
let seed=1957;
const rng=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;};
const parity=x=>{let z=0;while(x){z^=1;x&=x-1;}return z};
let checks=0,viol=0,maxRatio=0;
for(let r=1;r<=4;r++){
  const n=1<<r;
  let mono=Array.from({length:n},(_,x)=>{
    let a=1,j=1;
    for(let i=0;i<r;i++,j++)if(x>>i&1)a|=1<<j;
    for(let i=0;i<r;i++)for(let k=i+1;k<r;k++,j++)
      if((x>>i&1)&&(x>>k&1))a|=1<<j;
    return a;
  });
  let d=1+r+r*(r-1)/2;
  for(let rep=0;rep<30;rep++){
    const X=Array(n).fill(0),Y=Array(n).fill(0);
    for(let i=0;i<128;i++){X[(rng()>>>16)%n]++;Y[(rng()>>>16)%n]++;}
    const bias=A=>Math.max(...Array.from({length:n-1},(_,j)=>
      Math.abs(A.reduce((s,v,x)=>s+v*(1-2*parity(x&(j+1))),0))/128));
    const alpha=bias(X),beta=bias(Y),bound=alpha+beta*beta+2*alpha*beta;
    const Z=Array(n).fill(0);
    for(let x=0;x<n;x++)for(let y=0;y<n;y++)Z[x^y]+=X[x]*Y[y];
    for(let p=0;p<(1<<d);p++){
      let mu=0,m=0;
      for(let x=0;x<n;x++){
        let s=1-2*parity(p&mono[x]);mu+=s/n;m+=s*Z[x]/16384;
      }
      let ds=(m-mu)**2;checks++;
      if(ds>bound+1e-12)viol++;
      if(bound>0)maxRatio=Math.max(maxRatio,ds/bound);
    }
  }
}
let cnt=0,miss=0;
for(let x=0;x<16;x++)for(let y=0;y<16;y++){
  let a=0;
  for(let i=0;i<4;i+=2){
    let p=y>>i&1,q=y>>(i+1)&1;a|=q<<i;a|=(p^q)<<(i+1);
  }
  let ok=!parity(x&y)&&!parity(x&a);cnt+=+ok;if(x===0&&!ok)miss++;
}
console.log({checks,viol,maxRatio,quadraticExampleGood:cnt,universe:256,missOnSample:miss});
```

## 8. Next experiment

Seek a source-bound MAM verifier whose low-side good-seed sets are intersections of a few quadratic equations *without existential projection of unchecked gate assignments*, or an exact low-degree upper envelope for those projected sets. SEC's count-preserving sparse trace compiler is a concrete source to test. A useful hostile comparison is a quadratic system with an existential projection encoding an arbitrary circuit truth table: each gate can be conservatively quadratized, but the projected good-set function need not be quadratic. Investigate whether source-specific paired constraints from RWB/CSG avoid this blowup. Also test uniform explicit near-quadratic-size sampler generation at the charged sequential model, not just seed-length existence. No other track or schedule modified.

## References

1. Bogdanov and Viola, [Pseudorandom bits for polynomials](https://eccc.weizmann.ac.il/eccc-reports/2007/TR07-081/index.html), FOCS 2007.
2. Viola, [The sum of d small-bias generators fools polynomials of degree d](https://eccc.weizmann.ac.il/eccc-reports/2007/TR07-132/index.html), CCC 2008 / Computational Complexity 2009.
3. Ta-Shma, [Explicit, almost optimal, epsilon-balanced codes](https://eccc.weizmann.ac.il/report/2017/041/), STOC 2017.
4. Buss and Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Computational Complexity 2015.
5. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf), SIAM J. Comput. 2013.
6. Williams, [Non-Uniform ACC Circuit Lower Bounds](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf), JACM 2014.
7. Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025.
8. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://doi.org/10.4230/LIPIcs.CCC.2026.3), CCC 2026.
9. Sibgatullin and Williams, [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/), December 9, 2026.
