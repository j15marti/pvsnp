# RIDC-6: Weak binary prediction, soft-decision interpolation and paired-anchor curves

December 10, 2026, 23:22 UTC. **Status:** unconditional exact correction from a weak predictor of a concatenated algebraic/Hadamard encoding; conditional fixed-clock and semantic-refutation separation criteria; no proof of P versus NP. Coding ingredients are classical; this is a charged application and explicit parameter derivation, not a priority claim or independently refereed theorem.

## 1. Intake

Retrieved the current [README](../../../README.md), blob 62b37582af16b10b83dd38540a8797029419c663, the actual [IHD manuscript](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842, and its identical [pnp counterpart](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex), and [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f. Read relevant actual sections of [RIDC-4/LAL](2026-12-10_2133Z_RIDC_LOW_AGREEMENT_ANCHOR_LIST_DECODING.md), [RIDC-5/RPT](2026-12-10_2225Z_RIDC_REVERSIBLE_PEBBLE_TOKEN_INDEX.md), [IPR-1](../../time_indexing_agents/06_proof_integration/2026-12-10_2156Z_incidence_paired_refutation_address_barrier.md), [RMA](../12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md), [ITRA](../12_synthesis_audit/2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md), and [ASL](../../time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md). IPR removes degree-dependent recovery but not the virtual-record-address cost; ASL shows why local lifting can force hard cut predicates; ITRA requires a joint rather than independently optimized width. RPT supplies a special exact raw-token representation, not universal semantic coverage. RMA's statistical gap is not granted by weak agreement with a guessed history.

Cross-read actual [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex) passages. UWI's common-source portfolio quantifier and wrapper's all-input coverage are still missing; RCA requires fixed depth and charged state access. AXIOM-LOCAL is used only as IHD's exact source-binding interface, not as a separate established universal theorem. Intake is targeted, not full independent certification of every historical result.

## 2. Main result HSC-1: prediction just above chance

Let P:F_p^k -> F_p be any total-degree-at-most-D polynomial, p prime, n=p-1, ell=ceil(log2 p), and v(s) the ell-bit binary encoding of s in {0,...,p-1}. Define the concatenated binary word

    H_P(y,r) = <v(P(y)),r> mod 2,   r in {0,1}^ell.

Assume a fixed clocked ordinary sequential predictor G(I,y,r) with B description bits and worst-case time Q returns one bit, and

    Pr_(y,r)[G(I,y,r)=H_P(y,r)] >= 1/2+eta,
    0<eta<=1/2.

Here y and r are independent and uniform on their full domains. eta is a positive rational, encoded and charged, not an unverified promise used for soundness. Let Delta=max(1,2D). Choose p satisfying

    n >= 1024(Delta+1)/eta^2.

Then there exists ONE deterministic advice table of R=ceil(64(k ln p+1)/eta) independent paired anchors (each contains two field points, their true P values, and two distinct nonzero parameters), allowing a fixed deterministic decoder to evaluate P(a) exactly at EVERY a in F_p^k. Description overhead is O(R(k+1)log p) bits, plus polynomially small metadata; charged lookup time is (B+Q+1) poly(p,k,D,1/eta,bitlength(eta)). There is no free access to the original table or the correct anchor values during lookup; these are existential advice. A prime of size O((D+1)/eta^2) suffices by Bertrand and a deterministic search polynomial in p. The decoder checks parameter syntax and a fixed clock for arbitrary guesses.

The classical ingredients are Goldreich-Levin/Hadamard correlation, Koetter-Vardy multiplicity interpolation and multivariate local list correction [1-3]. We give a self-contained small-field proof, including the paired-anchor dependence calculation. No one-way function, hardness, cryptographic assumption, or randomized factorization is needed.

### 2.1. Soft scores and exact list recovery on a curve

For each y and s define the signed Fourier coefficient

    C_y(s) = 2^(-ell) sum_r (-1)^(G(I,y,r)+<v(s),r>).

Parseval gives sum_{s in F_p} C_y(s)^2 <= 1, as the full binary character set contains all p symbols. The overall hypothesis gives E_y C_y(P(y)) >= 2 eta. All coefficients may be computed by enumerating the 2^ell<2p masks, using O(p^2) elementary operations per y and explicitly charging all G queries, copies and arithmetic.

Fix a quadratic curve L(t)=a+A*t+B0*t^2 in F_p^k; B0 denotes a vector, not the advice length. The true univariate restriction f(t)=P(L(t)) has degree <=Delta. Write c_t(s)=C_{L(t)}(s) for t in F_p^*. We deterministically list ALL degree <=Delta polynomials f' having score n^(-1) sum_t c_t(f'(t)) >= eta.

Let M=ceil(8/eta), m_(t,s)=floor(M max(c_t(s),0)). These are nonnegative integers and sum_s m_(t,s)^2 <= M^2 by Parseval. Set

    A0=floor(M eta n/8), J0=floor(M eta n/(8 Delta)).

Seek a nonzero bivariate polynomial W(X,Y) of X-degree <=A0 and Y-degree <=J0 satisfying multiplicity >=m_(t,s) at every (t,s). Use the homogeneous linear conditions that every coefficient of U^i V^j of W(t+U,s+V) with i+j<m_(t,s) vanishes. The number of constraints is

    sum_(t,s) m_(t,s)(m_(t,s)+1)/2 <= n M^2.

The rectangular coefficient count (A0+1)(J0+1) > M^2 eta^2 n^2/(64 Delta) > n M^2. Hence ordinary Gaussian elimination over F_p finds a nonzero W. This is multiplicity interpolation with signed Fourier-derived reliabilities, truncated below at zero.

For any qualifying f', the sum of its multiplicities is at least M eta n-n >= (7/8) M eta n. The polynomial W(X,f'(X)) has degree <= A0+Delta J0 <= M eta n/4. At each t, it has a root of multiplicity at least m_(t,f'(t)): substitute X=t+U and Y=f'(t+U), noting f'(t+U)-f'(t) is divisible by U. The sum of root multiplicities exceeds its degree, so W(X,f'(X)) is identically zero. Thus Y-f'(X) divides W.

Enumerate polynomial roots deterministically by the RIDC-4 coefficient recursion: divide W by its maximal common X power, enumerate roots c of the nonzero specialization W(0,Y), substitute Y=c+XZ, divide by the maximal common X power and repeat through Delta+1 coefficients. At a root of multiplicity m of W(0,Y), the normalized child's specialization degree is at most m: the X^m Z^m coefficient of the substituted polynomial is nonzero, and X-degree is at least Z-degree in the substitution. Sum of specialization degrees of children is at most the parent's. Thus at most J0 live branches at any level. Degrees and arithmetic sizes are polynomial in p,Delta,J0,A0; all field values may be enumerated. Filter terminal candidates by actual identity and exact score. No random factoring or exponentially large search in Delta is required. This proves the deterministic list algorithm and its polynomial bit complexity on sequential tapes.

### 2.2. Sharper list-size bound via code geometry

For each candidate f' let u_f'(t,r)=(-1)^<v(f'(t)),r> as a unit vector in the real function space on uniform (t,r). Distinct degree <=Delta polynomials agree at at most Delta of the n positions; their normalized inner product is precisely that agreement fraction because distinct binary characters are orthogonal. Hence it is at most Delta/n.

Let g be the sign vector of the actual predictor along the fixed curve. For K candidates scoring at least eta,

    eta^2 K^2 <= <g,sum_i u_i>^2
                <= ||sum_i u_i||^2
                <= K + K(K-1)Delta/n.

Therefore K <= (1-Delta/n)/(eta^2-Delta/n) <= 2/eta^2. This bound is independent of the polynomial-root enumeration order and the number of multiplicity constraints. It holds even on a bad curve where the true polynomial is absent.

A naive hard-decision approach thresholding the Fourier scores into O(eta^-2) symbols per point and then applying LAL needs a field on the order of D/eta^4 (or D/eta^6 if one selects one symbol by an arbitrary global list position). Soft interpolation obtains the list already at D/eta^2. It still needs reliable disambiguation: one uniformly located anchor would give only an O(1) bound on the chance of a spurious match via the list-size estimate, while good curves may occur with probability merely eta. This is the reason for the next step.

### 2.3. Paired anchors and random quadratic curves

For a target a, draw distinct ordered nonzero t1,t2 uniformly, and independently uniform z1,z2 in F_p^k. Solve for A,B0 so that L(0)=a, L(t1)=z1, L(t2)=z2. For fixed t1,t2 the coefficient transformation is invertible since its determinant is t1*t2*(t2-t1) !=0. Consequently the pair (A,B0) is uniform and independent of (t1,t2). This remains true for repeated anchor POINTS or degenerate curves; parameters alone must be distinct. For each nonzero t, L(t) is uniform in F_p^k. No independence across evaluation positions is needed.

The mean over curves of n^(-1) sum_t C_{L(t)}(P(L(t))) is >=2 eta. Each score is at most 1, so the probability of a good curve (true score >=eta) is at least eta/(1-eta) >=eta.

Compute the list from the entire curve, WITHOUT using the true anchor symbols in list construction. Conditional on the curve, the anchor parameters remain uniformly random distinct nonzero positions. A false polynomial differs from the true restriction at all but at most Delta positions. Therefore the chance that any false list member matches BOTH anchor symbols is at most

    (2/eta^2) * Delta(Delta-1)/(n(n-1))
      <= (2/eta^2)*(Delta/n)^2
      <= eta^2/524288 < eta/32.

The inequality also holds if Delta=1. Use only a unique list member matching the two stored correct symbols; abstain if zero or more than one. On a good curve with no false match the vote at zero is correct. Hence p_goodvote>=31 eta/32, p_wrongvote<=eta/32. A one-anchor version with this same field-size choice does not yield the needed bound by this argument.

### 2.4. One fixed paired-anchor table for all queries

Independently sample R tuples (t1,t2,z1,z2,P(z1),P(z2)). For each fixed a the votes are independent across tuples. Let X and Y be the counts of correct and incorrect votes. For X, the lower-tail Chernoff bound at half its mean shows Pr[X<=R eta/8] <= exp(-R eta/32). For Y use E[2^Y]<=(1+eta/32)^R<=exp(R eta/32), so Pr[Y>=R eta/8]<=exp(-(ln(2)/8-1/32)R eta)<=exp(-R eta/32). Thus failure probability <=2 exp(-R eta/32). The union bound over p^k addresses is below one for the chosen R. One deterministic table therefore works for every a; choose the plurality symbol, using a fixed fallback on ties.

The table contains actual field points, parameters and values, not curve coefficients depending on the target. For every query compute curves afresh, evaluate the predictor, interpolate, extract and vote; explicit field arithmetic, copying, scans and output are included. All loops have polynomial bounds in p,k,D,1/eta and metadata size. This is a fixed ordinary machine. The proof uses existence of advice, not a polynomial-time method to find honest anchors. Under the field choice near the displayed threshold and polylogarithmic k,D, subpolynomial eta^(-1) makes every overhead subpolynomial in original N, including prime search. For a fixed inverse-polylog eta, all these costs are polylogarithmic. For general positive power loss eta=N^(-tau), there is a fixed universal K0 such that the extra lookup exponent is <=2 K0 tau+o(1) under the near-minimal prime choice; K0 is an implementation-dependent polynomial degree, not claimed optimal. Advice overhead is N^(tau+o(1)) when k,D=polylog N. This completes HSC-1.

## 3. Exact source-bound transfer and conditional forbidden-region crossing

For the fixed D_d history, use the tensor grid construction of IHD/RIDC-4 with m=O_d(log N), k=O(m), D=poly(m), padded coordinates fixed. Let a positive rational eta be encoded in the guessed index, with a hard fixed clock and bit-length cap for all metadata. HSC-1 converts a predictor of the BINARY concatenated word into an exact history index. On malicious guesses, do NOT assume correlation, honest anchors or even that the corrected table is low-degree. Check exact initial cells against the authentic compact (N,i) source, legal control/head/symbol fields, all local transitions, no timeouts and final acceptance, over one universal challenge. By induction on time only the genuine accepting padded run can pass. The correction stage is a deterministic subroutine, not an additional quantifier block. Check decoded symbols are bits and all ranges and timeouts. Honest predictors supply completeness only.

**HSC-FCIC, conditional:** If for every eventually accepting fixed prefix of the actual D_3, infinitely many increasing N admit predictors of the above encoded word with B,Q,eta^(-1)=N^o(1), then P != NP. Choose p as above (it is part of the hypothesis that the predictor works on the chosen field). Assume P=NP, fix the model-matched nondeterministic-elimination exponent c, then fix rational a>0 with c^2 a<2. All corrected resources fit N^a infinitely often on each stipulated family. The sound two-block admission clock after compact input scan is N^(max(1,c^2 a)+o(1))=o(N^2); quasilinear Cook-Levin and SAT on the ordinary sequential model are charged twice. The existing diagonal chooses one eventually accepting fixed prefix missed by this verifier at all sufficiently large lengths. On that same prefix completeness gives an infinite subsequence, contradiction. No uniform subpolynomial bound across all prefixes or lengths is used.

For fixed d, under P=NP and the same compact-source model, there is a fixed eventually accepting prefix and eventual exclusion of predictors of resources B,Q<=N^beta, advantage at least N^(-tau), whenever with strict slack

    max(1,c^2 max(beta+2 K0 tau,tau)) < d-1.

Use a fixed rational tau>=0 (constant positive advantage at tau=0 must be <=1/2; use a separate fixed eta in that case), a prescribed field for the threshold, and fixed caps. A predictor better than the threshold is also a predictor at the threshold; no need to select changing fields from unknown accuracy. This is a conditional factor pushing **the exact admission simulation** into the diagonal excluded time region, not an unconditional time lower bound on SAT itself. For inverse-polylog advantage use tau=0 in exponent accounting with strict slack.

The same compiler applies to a valid semantic proof table rather than a unique history: e.g., PMR/IPR incidence/metadata/mate bits, RPT raw tokens, or another exact two-block source-bound table with polynomial virtual address length O_d(log N) and local verification time N^a. Guess one predictor and one anchor table for that proof; authenticate the corrected bits against the actual source. For the PACD complementary source, NP=coNP eliminates the universal violation block by one model-matched exponent gamma, retaining the existential guess. If compact local source access is within N^a, the crossing is max(1,gamma*a)<d-1; for explicit sources use a=max(1,b,q,source-access exponent) and gamma*a<d-1. If an exact proof has exponentially many records in original variables, its address length may no longer be polylogarithmic and HSC overhead is NOT automatically subpolynomial. IPR's record lower bound survives, as does ASL's conditional clean-cut result. The one-slowdown statement is only for the complementary nondeterministic hierarchy and its aligned polarity, not an arbitrary deterministic history. SACL's retained epsilon contraction can use HSC as a terminal decoding layer if the final predictor and field/advantage overhead have the claimed retained exponent; no repeated contraction follows from correction.

## 4. Hostile controls and what is actually gained

(a) Raw history-bit prediction is insufficient even at 75% accuracy on exactly balanced tables. For any g:{0,1}^m->{0,1} define h(s,x) for two selector bits s by h(00,x)=0, h(01,x)=1, h(10,x)=g(x), h(11,x)=1-g(x). The trivial predictor outputs one iff s=01; it has exactly 3/4 accuracy for EVERY g, and h has exactly half ones. Restricting s=10 recovers g. Counting gives g requiring Omega(2^m/m) bounded-fan-in gates, so a general compiler from weak RAW-bit prediction to small exact circuits is false. This is a representation counterexample, not a uniform lower bound on a P language.

(b) Trivial mask advantage must be excluded. For any P, one of two predictors that outputs zero for r=0 and a fixed bit for every other r has advantage >=1/(2*2^ell). This follows by averaging the two accuracies. The HSC field condition makes the requested eta much greater than this guaranteed baseline; choosing a fixed tiny field while allowing arbitrarily tiny advantage could be vacuous.

(c) Counting for the actual concatenated code: on the full field domain, two distinct degree<=D polynomials have code-sign inner product equal to their symbol agreement, <=D/p by Schwartz-Zippel (assume D<p). For any fixed G with advantage eta, the same Cauchy calculation with threshold 2eta bounds its possible P list by 1/(4eta^2-D/p), or <=1/eta^2 under our field condition. If every arbitrary L-bit grid table is to be predicted with B-bit instance advice, fixed G and no table access, count the at most 2^(B+1) advice strings and distinct tensor extensions. Then 2^L <=2^(B+1)/eta^2, implying B>=L-1-2 log2(1/eta). This unconditional counting bound is about arbitrary independent sources in the specified no-table-access model, not fixed-prefix generated histories. Allowing direct source probes changes the model (RIDC-2's systematic code-probe result). No source entropy may be inferred merely from the length of a generated deterministic history.

(d) An exact evaluator of the same extension trivially computes the encoded bit. Thus in the subpolynomial resource regime the HSC weak advantage target and small exact algebraic extension evaluator are equivalent up to subpolynomial overhead; the former may offer construction ideas, but not a logically independent easier consequence of P=NP. Conversely a small Boolean grid circuit does not necessarily supply an efficient weighted algebraic extension evaluator (RIDC-2's #SAT transfer). RPT's simple raw-token encoding is one positive case, not a general transformation.

**Challenge to completing the proof:** establish existence of a subcritical predictor for the actual eventual diagonal accepting families, or independently construct a compact source-bound refutation predictor for PACD. Weak encoded prediction is not implied by the mere ability to decide SAT or by efficient local verification of a guessed witness. The missing lemma must provide coverage with the same source and field, along the required lengths, and with paid lookup. No nonrelativizing or nonalgebrizing transfer is established: the new coding argument is a generic local reconstruction, and the diagonal implication alone does not bypass relativization. No ETH/SETH or unproved hardness is assumed.

## 5. Mandatory Williams audit

- Alternation trading: Williams's exclusion of SAT in DTS(N^c) for every fixed c<2cos(pi/7) (~1.80194), with N^o(1) work space in the paper's random-access time-space model, is a simultaneous resource bound on one uniform all-input algorithm. Buss-Williams Theorem 1.1 proves the ceiling of rules R0-R2. For 1<c<2, 0<s<1, the positive-space achievable-triple characterization (in its specified domain) uses the strict tests c*mu*s<1 and rho=c(c+ell*s)nu/(c+s)<1 (Lemma 7.12, converse Theorems 9.17-9.18). These are tests on actual achievable triples, not numerical guesses. The paper's seed (1,c+s-1,1) is useful in the domain c+s<2. HSC is not an achievable-triple construction and produces no all-input SAT time-space implementation. Even if the decoded history query has small space, the two SAT reductions are not guaranteed to use it. Neither test has newly crossed. No extrapolation to arbitrary c.
- Algorithms to circuit lower bounds: Williams (2010/2013) general Circuit-SAT theorem: a uniform algorithm beating 2^n by every polynomial factor for circuits of every fixed polynomial size in the n Boolean inputs (appropriate encoding and model) yields NEXP not subset P/poly. Under P=NP this algorithmic premise holds, but NEXP not subset P/poly is not itself P != NP. ACC (2011/2014) uses nontrivial SAT algorithms for fixed constant depth and moduli, with appropriate circuit-class closure, to prove NEXP not subset ACC; fixed-depth/modulus exponential E^NP bounds are also restricted to ACC. A weak predictor for one specific encoded history is neither a general Circuit-SAT algorithm nor a general circuit upper bound. The 2024 circuit-analysis self-improvement results do not provide that missing premise; ETH-based consequences are not used. Ren-Williams July 2026 near-maximum lower bound concerns E with promise-MA queries and one bit of advice; no free oracle/advice elimination.
- Williams STOC 2025: for t(n)>=n, deterministic multitape TIME(t) subset SPACE(O(sqrt(t log t))). At t=N^d this yields N^(d/2+o(1)) space for a possibly much slower simulator; it gives neither a subcritical lookup nor simultaneous time/space of that simulator. Shalunov CCC 2026 directly gives O(sqrt(C log C)) space for size-C circuit evaluation, not a new fast-time evaluation. The HSC decoder has ordinary sequential time bound U=(B+Q+1)poly(parameters), hence trivial S<=O(U) and CM<=O(U^2) for a run, and the index if resident for R' steps contributes >=B R' to bit-CM. The separate square-root-space simulator is not combined with U to assert a better CM upper bound. A bounded-fan-in circuit may implement a fixed decoder with quasilinear overhead in its ordinary time by standard oblivious simulation, with description hardwired and source compact, but this does not bound the algebraic extension of a general small grid circuit. The compact-source admission includes an initial O(N) scan; the actual SAT slowdown work and any CM remain charged. Information-transfer is a model-dependent cut statement, not an independent resource floor for a one-bit semantic decider.
- New primary December 9, 2026 Sibgatullin-Williams ECCC TR26-366 establishes QLIN-complete RAM problems (HornSAT, AGAP etc.) via fine-grained reductions; a subquadratic ordinary multitape algorithm for one would advance RAM simulation. This expressly does not allow quasilinear simulation of arbitrary RAM computation on ordinary tapes. It reinforces our choice of a conservative sequential polynomial decoder and no free lookup. Sheffield-Williams-Xi TR26-365 studies prover incentive alignment with hidden input under specific assumptions, not the universal statistically sound compact semantic proof required here. GKR's circuit delegation has depth-dependent verifier/communication and no automatic succinct strategy; a general D_d computation may have depth N^d, and conversion to exact admission must charge strategy or transcript cost (RMA/TCR). No new unrestricted SAT resource crossing from these sources.

## 6. Reproducible finite controls

Executed the following JavaScript in a fresh isolate. It checks integer Walsh Parseval for all 256 binary predictor words on 3-bit masks, all 58,653 unordered pairs of distinct degree<=2 polynomials over F7 for the exact character inner product and paired-anchor root count, 60 quadratic curve coefficient-to-anchor bijections over F5, and all 256 three-input truth tables for the balanced raw-bit counterexample. Output: walsh=256, pairs=58653, curve=60, raw=256, errors=0. These are finite controls of proof ingredients, NOT a full implementation of multiplicity interpolation or an asymptotic experiment.

```javascript
const parity=x=>{let b=0;while(x){b^=x&1;x>>=1}return b};
let walsh=0,pairs=0,curve=0,raw=0,errors=0;
for(let g=0;g<256;g++){
 const c=Array.from({length:8},(_,s)=>Array.from({length:8},(_,r)=>1-2*((g>>r&1)^parity(s&r))).reduce((a,b)=>a+b,0));
 if(c.reduce((a,b)=>a+b*b,0)!==64)errors++;walsh++;
}
const p=7,n=p-1;
const fs=Array.from({length:p**3},(_,i)=>Array.from({length:n},(_,j)=>{
 let t=j+1;return ((i%p)+Math.floor(i/p)%p*t+Math.floor(i/(p*p))*t*t)%p;
}));
for(let i=0;i<fs.length;i++)for(let j=i+1;j<fs.length;j++){
 let roots=fs[i].reduce((a,x,t)=>a+(x===fs[j][t]),0),hits=0,inner=0;
 for(let t=0;t<n;t++){
  for(let u=0;u<n;u++)if(t!==u&&fs[i][t]===fs[j][t]&&fs[i][u]===fs[j][u])hits++;
  for(let r=0;r<8;r++)inner+=1-2*parity((fs[i][t]^fs[j][t])&r);
 }
 if(roots>2||hits!==roots*(roots-1)||inner!==8*roots)errors++;pairs++;
}
for(let a=0;a<5;a++)for(let t=1;t<5;t++)for(let u=1;u<5;u++)if(t!==u){
 let s=new Set();for(let A=0;A<5;A++)for(let B=0;B<5;B++)s.add(((a+t*A+t*t*B)%5)+5*((a+u*A+u*u*B)%5));
 if(s.size!==25)errors++;curve++;
}
for(let g=0;g<256;g++){
 let ones=0,hits=0;
 for(let s=0;s<4;s++)for(let x=0;x<8;x++){
  let b=s===0?0:s===1?1:s===2?(g>>x&1):1-(g>>x&1);ones+=b;hits+=b===(s===1?1:0);
 }
 if(ones!==16||hits!==24)errors++;raw++;
}
console.log({walsh,pairs,curve,raw,errors});

```


## 7. Next concrete experiment

Implement multiplicity interpolation and coefficient recursion over a moderate prime field, first with small Delta and nonuniform corrupted binary masks, then compare exact raw-token extension evaluators against cheap Fourier-score predictors on RPT and locally accessible Horn derivations. The meaningful next proof target is a source-preserving predictor construction for nonlinear semantic cancellation/extension proofs with a shared compact support description; test against the IPR address bound and ASL clean-cut lower bound before claiming general coverage. This iteration does not establish that construction. Independent mathematical review and a full decoder implementation are pending. The root README is preserved for synthesis.

## References

1. Goldreich and Levin, A hard-core predicate for all one-way functions, STOC 1989, [author's summary](https://www.wisdom.weizmann.ac.il/~oded/annot/node43.html). The Hadamard coding ingredient alone needs no cryptographic assumption.
2. Koetter and Vardy, Algebraic soft-decision decoding of Reed-Solomon codes, IEEE TIT 49 (2003), [DOI](https://doi.org/10.1109/TIT.2003.819332).
3. Sudan, Trevisan, Vadhan, Pseudorandom generators without the XOR lemma, JCSS 2001, [ECCC](https://eccc.weizmann.ac.il/eccc-reports/1998/TR98-074/index.html).
4. Chatterjee, Harsha, Kumar, Deterministic list decoding of Reed-Solomon codes, [ECCC TR25-170, revision March 25, 2026](https://eccc.weizmann.ac.il/report/2025/170/). Deterministic Johnson-threshold decoding polynomial in block length and log field size; we use a simpler small-field explicit method.
5. Brakensiek et al., Algorithmic list decoding of Reed-Solomon codes up to capacity, [ECCC TR26-164, revision September 5, 2026](https://eccc.weizmann.ac.il/report/2026/164/). Constant-rate prime-field result, not silently extended to our vanishing-rate regime.
6. Buss, Williams, Limits on alternation-trading proofs for time-space lower bounds, Computational Complexity 24 (2015), [full text](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Theorem 1.1 and Lemma 7.12.
7. Williams, Improving exhaustive search implies superpolynomial lower bounds, [SIAM J. Comput.](https://doi.org/10.1137/10080703X); Nonuniform ACC circuit lower bounds, [JACM](https://doi.org/10.1145/2559903); Self-improvement for circuit-analysis problems, [STOC 2024](https://doi.org/10.1145/3618260.3649723).
8. Williams, Simulating time with square-root space, [STOC 2025](https://arxiv.org/abs/2502.17779); Shalunov, Improved bounds on the space complexity of circuit evaluation, [CCC 2026](https://doi.org/10.4230/LIPIcs.CCC.2026.3).
9. Ren, Williams, Near-maximum circuit lower bounds for exponential time with Merlin-Arthur queries, [ECCC TR26-118](https://eccc.weizmann.ac.il/report/2026/118/), revision July 12, 2026.
10. Sibgatullin, Williams, Fine-grained P-completeness, [ECCC TR26-366](https://eccc.weizmann.ac.il/report/2026/366/), December 9, 2026; Sheffield, Williams, Xi, Aligning prover incentives by hiding the problem statement, [TR26-365](https://eccc.weizmann.ac.il/report/2026/365/), December 9, 2026.
11. Goldwasser, Kalai, Rothblum, Delegating computation: interactive proofs for muggles, STOC 2008, [authors' publication record](https://www.microsoft.com/en-us/research/publication/delegating-computation-interactive-proofs-muggles/).
