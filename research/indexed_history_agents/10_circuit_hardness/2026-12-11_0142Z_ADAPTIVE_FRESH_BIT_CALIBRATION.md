# AFC-1: Adaptive fresh-bit calibration with arbitrary side messages and outside-block access

December 11, 2026 UTC (December 10 Pacific), circuit-hardness track.

**Status:** proved finite counting theorem for adaptive read/forecast protocols, conditional expanded-scale canonical-language membership and conditional compact-source resource inequalities. Unlike CPL-1, this theorem permits arbitrary adaptive target order, unscored inspections, and access to the entire authentic complement of the target block, as well as arbitrary block-dependent nonlinear side messages. No general source coverage or P versus NP separation proved. No independent referee review or priority claim.

## 1. Intake and motivation

Retrieved actual root README, blob a28239c867d432a8e974206fc2e2c8dd3e55bdff; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842, identical to [pnp IHD](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex); [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), 9adda406d3e199c095258ccfcbb69630498dfd5f; and previous [CPL-1](2026-12-11_0045Z_CAUSAL_PREFIX_LIST_CALIBRATION.md), bdb5647b6712f8cfb01778896e8d24fc27ac1a6d. Reviewed relevant exact sections, including source binding, fixed-prefix diagonalization, output-preserving circuit characterization, input parity and cut accounting.

New actual reports: [SPR-1](../../time_indexing_agents/05_magnification_witnesses/2026-12-11_0053Z_seeded_prefix_refutation.md) (first-dead-prefix indexed labels and separately charged authentic binding), [RRQ-1](../../time_indexing_agents/03_algebraic_certificates/2026-12-11_0133Z_reverse_rank_quotient_interpolation.md), b04cc07c717b06fbfdc3dec7c4def6785747de8b (reverse-rank semantic game quotient), [RIDC-8](../08_robust_algebraic/2026-12-11_0127Z_RIDC_AFFINE_MARGINAL_FLOW_ADMISSION.md), 9bdb4af7d32c9c30737dab1cd4f3e900ad82c378 (affine marginals and exact square-flow checking). A compact refutation, separator or first-dead tuple must still bind its actual source; none implies that the needed semantic information is available on the compact address scale.

Cross-read actual [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). Targeted AXIOM-LOCAL search returned IHD itself, not a separate manuscript. No claim of independent verification of all prior results.

CPL fixes chronological positions and excludes access to later blocks. A canonical-prefix feasibility algorithm might instead choose an easy coordinate, query other authentic values, and use compressed affine or algebraic summaries. We therefore calibrate against a stronger protocol model and explicitly separate *fresh predictions* from *information already received*. This is not a claim that every acceptance verifier has to forecast bits.

## 2. Protocol model

Fix rational 0<alpha<1 and integers a,p>=1 before n tends to infinity. L=2^n, k=2^floor(alpha*n), B=L/k disjoint blocks. A binary protocol code P of complete length ell>=1 contains parameters h,r,s with 1<=h<=k, 0<=r<=h, 0<=s<=L; the parameters are charged in ell. There are at most D=2^(a*n) selectors, fixed during each individual run. We calibrate codes of length <=L. Each run names one block I, one selector and an arbitrary s-bit side message z. z may be chosen retrospectively as a function of the entire table. It is not assumed efficiently discoverable; its full length is charged.

The referee grants access to any authentic bit OUTSIDE I (even later blocks), and any already exposed bit inside I. For an unexposed coordinate of I the protocol must first choose its address and either:

* INSPECT: expose it without making a scored prediction; or
* FORECAST: irrevocably commit to a bit, then expose its authentic value and score the prediction.

The next action can depend arbitrarily on all permitted information. No unexposed target bit, nor any function of them, is available except through these actions or the charged side message. A repeat read does not score another forecast. Abort, malformed code, or timeout is failure. A hit means the protocol reaches h fresh forecasts with at most r errors among those first h. It need not forecast all k bits, and h can vary across codes. State, address choices and all auxiliary code are charged. One can also use variable target-dependent nonlinear messages by fixing their bit-length cap and padding; addresses of adaptive side queries need not be encoded if the decoder generates them from the previous transcript. Any target-dependent external choices, timing or witness selection beyond the announced interface must be encoded, not granted for free.

For canonical selection use a fixed circuit-interpreter syntax: a bounded-fan-in deterministic transition circuit with an explicitly declared state register (width and all wiring charged), ordinary computation plus calls to the referee, and, in the existential version, deterministic Boolean labels given by the truth value of existential circuits on the current explicit state. Existential labels do not choose state updates or obtain unrecorded referee reads. Multiple such labels may be evaluated in sequence. Code header specifies output fields and protocol parameters. At most L^p transitions/referee operations (including microsteps) per run, with at most polynomial(L) time per operation when evaluated on the explicit table in P^NP. The referee keeps an exposure mask as part of this deliberately generous restricted model. These clock and syntax choices are fixed independently of the table. Actual ordinary algorithms must charge their state, source acquisition and physical interface costs separately. We do not assume PH collapse relative to a truth-table oracle.

## 3. AFC-1A: fresh-forecast law

Fix P,I,selector,z and the entire outside table. Sample the k block bits independently and uniformly. Conditional on every history before a fresh exposure, all remaining unexposed bits are still independent unbiased coins. This is proved inductively: the choice of action, address and prediction uses only already revealed bits and the fixed data. Revealing the selected coordinate leaves the product distribution on the rest. In particular every fresh forecast error is an independent fair bit relative to the previously exposed history, including inspection outcomes. The event of reaching a further forecast is determined before its error is revealed.

If the protocol always reaches exactly h fresh forecasts, its error count has the Binomial(h,1/2) law. More generally, on abort or exhaustion before h, augment the forecast stream with independent fictitious fair errors to reach h. The augmented errors are jointly independent fair bits by the same conditional argument (the fictitious bits are not used to turn a failed run into a hit). Thus

    Pr[hit | fixed outside, selector, z] <= V(h,r)/2^h,
    V(h,r) = sum_{j=0}^r binom(h,j).

There is no conditioning on the event that the selector or message is correct; each is fixed before applying the inequality. A union bound over all retrospective selectors and messages, then over blocks, gives

    Pr[exists hit for code P] <= min(1, B D 2^s V(h,r)/2^h).      (1)

The bound is independent of the number and ordering of unscored inspections. They reduce the possible h; they cannot be counted as forecasts. It remains true for target selection after inspecting any number of bits outside the block. If a protocol forecasts a variable number H of distinct fresh coordinates with error fraction <=eta, calibrate separately at each fixed H by putting the desired h=H in the code header, at O(log k) overhead; alternatively union bound over H>=h. Retrospective choice of target order without encoding it is not allowed: the order must be determined by the protocol's observed transcript. Eq. (1) holds for randomized predictors as fixed random seeds or charged seed bits; it is not a randomized proof of sound admission.

## 4. AFC-1B: canonical calibration for ALL leakage and prediction budgets

Let U be uniformly random in {0,1}^L. Call U good if every valid code P of length 1<=ell<=L that achieves a hit (with some block, selector, side message) obeys the exact integer inequality

    2^(ell+s) * 16*(ell+1)^2 * B*D * V(h,r) >= 2^h.             (2)

For a fixed code violating the numerical threshold, (1) bounds the probability of a hit by 2^(-ell)/(16*(ell+1)^2). At most 2^ell binary codes have that length. Summing over all ell gives probability of some bad code strictly less than 1/16. Hence a good table exists for every n, simultaneously for all code-declared h,r,s. This is an unconditional finite theorem. Longer codes already exceed the relevant lower bound h<=L.

For any good table and any hit,

    ell+s+2 log2(ell+1)+4 >= h-log2 V(h,r)-log2(BD).            (3)

If eta=r/h<1/2, V(h,r)<=2^(h H_2(eta)), so

    ell+s+O(n) >= h (1-H_2(eta)).                              (4)

Here ell<=L, log2(BD)<= (a+1)n, and the O(n) constant is fixed. If eta is constant, the right side is Omega(h). For delta=1-2eta>0, 1-H_2((1-delta)/2)>=delta^2/(2 ln 2), by the second derivative of binary entropy or Pinsker's inequality. Hence even inverse-polynomial advantage imposes ell+s+O(n)=Omega(h/poly(n)). This is a lower bound on complete code PLUS side-message bits, not a general running-time lower bound.

In particular, a protocol required to process all k coordinates with q unscored fresh inspections and at most e total errors among fresh forecasts has h=k-q. If e<=eta*(k-q), for fixed eta<1/2,

    ell+s+O(n) >= (k-q)(1-H_2(eta)).
    q >= k-(ell+s+O(n))/(1-H_2(eta)).                          (5)

The last bound means a compact protocol cannot replace many fresh raw disclosures by accurate forecasts even if it may freely select the next coordinate or inspect every other block. For e<=eta*k instead use V(k-q,e); the entropy form is valid only when e/(k-q)<1/2.

**Hostile controls.** If the predictor can read the current bit before committing, the one-line copy rule hits every table with no errors and (1) fails. If a third party chooses the next target after seeing the whole block, even the address itself can leak information; a target-dependent schedule must be charged. If every candidate gets a separate uncharged target-dependent message, the union bound is invalid. If two equal-size blocks predict each other, their exact-hit events are identical (probability 2^-k), not independent (2^-2k). Thus the original CPL binomial multi-block bound cannot be reused with arbitrary outside access; AFC deliberately proves one-block bounds only. With no feedback at all, AFC remains applicable to any protocol that can ignore the feedback. All comparisons concern a newly calibrated table, not a claim about earlier CPL or MPRC tables.

## 5. Exact reconstruction and Levin connection

For a deterministic clocked successful protocol, given the entire outside table as explicit conditional input, the block can be reconstructed from P, selector, side message, the k-h bits not forecast (unscored and still unseen in a reproducible order), and the rank of the length-h error vector in the Hamming ball of radius r. Simulate: for each fresh inspection consume the next unscored bit; for each forecast XOR its committed value with the next decoded error; when h forecasts have occurred, fill remaining coordinates in increasing address order. The total unscored and remaining bits are exactly k-h, regardless of adaptive order. Enumerative decoding of the error vector by binomial coefficients is polynomial in k. Self-delimiting headers and rank rounding cost O(n) bits for ell,s<=L.

Thus for ordinary deterministic protocols with the fixed polynomial(L) clock, on an ordinary multitape universal machine with explicitly supplied outside table (linear scans permitted),

    Kt(block | outside,n,block-ID)
       <= ell+s+a*n+(k-h)+ceil(log2 V(h,r))+O(n).

The log runtime is O(n), since simulation and address access on the explicit table are polynomial(L). Under P=NP the same deterministic reconstruction applies to the fixed existential protocol interpreter on expanded inputs. Under NP=coNP alone no deterministic reconstruction bound for existential labels is asserted. This is a constructive resource-aware link to Levin cost, not a claim that the canonical table has high unrestricted Kt against all arbitrarily slow programs. Calibration is against fixed clocked protocols only. Computing the outside table from a compact source could itself cost exponential time in n; the conditional input is genuine side information, not a free algorithm for acquiring it.

## 6. Canonical selection and compact-source implication

Select the lexicographically first good table U^O_n for ordinary protocols, and separately U^X_n for existential-label protocols. Goodness is fixed PH in expanded scale L. Given explicit U and 1^L, guess ell<=L code P, block, selector and s<=L message z. Check the numeric violation using exact binomial integers of O(L+poly(n)) bits, then simulate the clocked protocol. The simulation is polynomial(L) for ordinary labels and P^NP for existential labels: each existential circuit input is now explicit, and only ordinary existential gate satisfiability is queried. A hit is a fixed PH predicate; excluding bad codes adds a universal layer. Lexicographic minimality adds only fixed PH blocks over explicit L-bit tables. All guessed messages are existentially quantified, not exhaustively enumerated by the local interpreter.

Under P=NP, U^O belongs to E by L ordinary polynomial(L) prefix-extension tests. Under NP=coNP, the unique lex-minimal U^X can be guessed and verified in NP on the expanded padded scale; a requested bit of either polarity is therefore in NE intersect coNE. No deterministic E membership is asserted under NP=coNP alone.

One may embed U^O or its invertible adjacent-difference transform T_j=U_j XOR U_(j-1) (with T_0=U_0) into a fixed mixed D_3 prefix under P=NP; use a fixed PACD C_3 co-source prefix for U^X or T under NP=coNP, following CPL's binary-length encoding N(w)=2^(A*n)+int(w)*2^((A-1)*n). Choose A fixed with simulation slack after choosing the canonical language and collapse solver, on the explicit-input scale. The transform preserves membership by computing or certifying two bits. A forecast of U_j is then a dense prefix parity of the embedded acceptance vector T. It does not require reconstructing all T_i. The full unary input scan is O(N polylog N) when actually needed; a compact protocol gets only the binary source description. This does not convert ordinary oracle queries into free operations.

### Charged threshold (conditional)

Take base N_0=2^(A*n) for all addresses at this compact length. Suppose an actual forecasting system has a deterministic, charged source-access prepass, state and ordinary two-block Boolean label predicates of size, transcript length, witness width and branch time <=N_0^(beta+o(1)). Fix a positive rational beta after the collapse solver exponent. All label calls must be on explicit state/transcript, not oracle gates inside witness-dependent evaluations; the source referee interface is outside the PH predicate. A bitwise label interface and reusable circuit for a fixed predicate avoid multiplying code size by the number of calls. Ordinary state control and bit assembly must fit the fixed protocol-operation clock L^p (choose p before the canonical language, retain slack for microsteps). This is a hypothesis on one particular implementation, not a general RAM-to-tape transfer. Arbitrary multi-output implementations require charging their output assembly or using the bitwise interface; no free circuit-size conversion.

If SAT is in deterministic multitape time M^(c+o(1)), fixed c>=1, ordinary quasilinear nondeterministic computation encoding followed by two slowdowns compiles each fixed label into time N_0^(c^2 beta+o(1)). Pippenger-Fischer simulation and wiring encoding give a reusable circuit of this same exponent. One existential block costs c beta. Under NP=coNP, choose gamma>=1 a uniform nondeterministic UNSAT exponent; eliminate the inner universal block once and keep the outer existential guess, giving an existential-label circuit of encoded size N_0^(gamma beta+o(1)). The combined code ell includes deterministic control, prepass, state width and all constants. These are per-label description bounds, NOT total protocol time bounds; repeated labels may take polynomially many steps in L, and authentic source costs are not eliminated.

Suppose infinitely often h>=2^(rho*n), s<=2^(sigma*n+o(n)), delta>=2^(-tau*n), with rho-2tau>0. If s=0 use the convention its term is absent. From (4), for two-block deterministic collapse,

    max(A*c^2*beta, sigma) >= rho-2*tau.                        (6)

For one block replace c^2 by c; for the co-source existential-label compilation replace c^2 by gamma. Strict inequalities in the reverse direction conditionally exclude the stated hit on every sufficiently large length. If the code exceeds L the same conclusion is trivial when rho<=alpha<1; otherwise (2) applies directly. All constants fixed for the infinite subsequence. There is no common exponent assumed across all PH predicates.

**AFC-N sufficient contract.** For the specified existential-protocol-calibrated U^X, prove existence of one fixed ordinary finite-PH label/transition scheme in the above interface, with polynomial(n) per-call charged resources and side message, fixed protocol operation cap L^p, and an infinite sequence of lengths at which a block has h>=2^(rho*n) fresh forecasts for some fixed rho>0 and inverse-polynomial predictive advantage. Select the calibration and p first. Under NP=coNP each fixed ordinary PH label has a polynomial-size existential circuit, with polynomial overhead for explicitly charged control. Thus ell+s=poly(n), contradicting (4). Hence AFC-N implies NP!=coNP and P!=NP. This is a conditional implication only. No need to know a winning selector, block or message efficiently for the counting implication. It permits arbitrary nonlinear/adaptive side information of charged size; it is not logically compared to FCIC-1 or CPL-N on their different canonical targets.

**Factor pushing an algorithm into a forbidden region:** Eq. (4) forces encoded predictor size or received side-information width to grow on a specific calibrated table. Eq. (6) identifies a conditional crossing of the compact-source description exponent (not the time-space pair of an unrestricted SAT solver). Eq. (5) forces raw disclosures in the restricted protocol. If the s-bit channel crosses a stipulated no-other-access cut, its length is included; this does not imply an s-bit live working set or quadratic cumulative memory without retention and local-write hypotheses. Outside access and feedback can be streamed. The canonical table is deterministic; the counting distribution used to select it is not Shannon entropy newly created by its computation.

**Challenge to completing the proof:** No ordinary unrestricted SAT algorithm is proved to supply AFC-N, even with the enlarged interface. Canonical prefix-extension feasibility with an explicit L-bit candidate is in fixed PH at scale L, not compact scale n. RRQ rank contraction, PMR paired identities, RIDC affine marginals, and SPR first-dead prefixes may shrink particular proof representations, but their source binding can still require the very fresh facts being predicted. Treating a succinct algebraic certificate or a solver's witness-dependent reads as a free side message breaks the budget; if its actual reply transcript has s bits, charge all s. The prospective nonrelativizing hinge is a source-aware ordinary certificate mechanism producing a genuinely small message plus many fresh semantic predictions, or an independent mandatory transfer; not established. The finite counting and adaptive-reveal law themselves work relative to fixed auxiliary oracles independent of the random block and do not bypass relativization or algebrization.

## 7. Mandatory Williams audit and attempted composition

1. **Alternation trading.** Williams excludes SAT in simultaneous random-access DTS(M^c), with M^o(1) space, for every fixed c<2 cos(pi/7). Buss-Williams full manuscript [1], Lemma 7.23 and Theorem 9.18 (visually checked PDF pages 44 and 66, printed numbering), gives for positive fixed s and the applicable domain 1<c<2, 0<s<1, c+s<2:

       R_i = c(c+ell_i*s)*nu_i/(c+s),
       mu' = max(mu_1,R_1*mu_2),
       1/nu' = 1/((c+s)*mu_1)+1/(R_1*nu_2),
       ell' = ell_2+1.

   Here ell_i are triple indices, not our code length. An achievable triple certifies a refutation when R<1 and c*mu*s<1; Theorem 9.18 characterizes refutations by ABE triples. The subpolynomial-space ceiling is a limitation of these proof rules, not an unrestricted algorithmic upper bound. IHD's local fixed-h endpoint certificate near s=1 gives the method-limited interval [29/50,7/12] for lower/upper slope limits; no new endpoint computation was performed. AFC does not provide a simultaneous SAT solver at the same M scale. In particular label time exponent u=c^2 beta and possible circuit space saving do not bound total repeated-query time or the live side message. No new alternation-trading crossing established.

2. **Algorithm-to-lower-bound method.** Williams [2], author version Theorems 1.1 and 1.2, requires a uniform algorithm for unrestricted Circuit-SAT (search formulation in that version) on m variables and m^j gates, for all fixed j, with superpolynomial saving over 2^m times a polynomial factor (deterministic or the stated co-nondeterministic model), to obtain NEXP not subset P/poly. A fixed exponential saving gives exponential circuit hardness for a language in E^NP. Under P=NP the deterministic algorithm hypothesis is met through ordinary Circuit-SAT reduction, and E^NP=E, but hardness is consistent with P=NP, not a contradiction by itself. A universal small AFC predictor would contradict a *different*, calibrated hard language; the Williams result does not supply that predictor. ACC theorem [3] unconditionally excludes polynomial-size nonuniform ACC circuits for NEXP (fixed depth/modulus in each family) using ACC-specific SAT; no conversion of arbitrary indexed decoders to ACC is proved. Murray-Williams [4] uses one common fixed polynomial circuit degree for all NP languages for its NP easy-witness statement; P=NP alone does not provide that degree or our predictive coverage. Ren-Williams July 12, 2026 revision [5] proves near-maximal hardness for E with promise-MA oracle and one advice bit; removing these resources or extracting AFC side messages is not licensed.

3. **Space simulation.** Williams STOC 2025 [6]: for every t(n)>=n, a multitape deterministic time-t computation admits a simulation in O(sqrt(t log t)) space. On compact predicate inputs, label time N_0^u could yield a separate space simulation of N_0^(u/2+o(1)), but with no corresponding time bound and no automatic preservation of the prepass, input or side-message storage. Shalunov CCC 2026 [7] evaluates explicit bounded-fanin size-C circuits in O(sqrt(C log C)) space; circuit descriptions and authentic external input remain necessary, and no square-root circuit-size or time guarantee follows. A gate-by-gate circuitization of the original fast labels uses O(t log t) gates [8]. Repeated low-space simulation cannot replace beta by beta/2 in (6). No same-realization CM upper bound or lower-bound transfer follows merely from these simulations.

4. **Newer model matching.** Sibgatullin-Williams ECCC TR26-366, Dec 9, 2026 [9], establishes fine-grained QLIN completeness for named problems under reductions with polylogarithmic overhead, including reductions computable in quasilinear multitape time. It makes RAM-to-tape overhead an explicit research issue, not a general free simulation or a theorem about compact canonical table feasibility. The AFC construction deliberately uses ordinary multitape predicates and the ordinary quasilinear nondeterministic encoding [10]. Actual referee access must be implemented and charged; no assumption of unit-cost general RAM simulation. Retained-epsilon/SACL contractions would have to lower state, label and side-message exponents while preserving fresh forecast coverage; no such step or simultaneous resource crossing established.

## 8. Finite reproducibility check

The following dependency-free JavaScript was executed in this run. It constructs adaptive policies whose state depends on observed values, selects fresh coordinates in nonfixed order, varies whether to inspect or forecast, checks exact binomial counts, abort bounds and the four-message union bound. This is finite evidence for the model, not a substitute for the proof.


```javascript

function pop(x){let s=0;while(x){s+=x&1;x>>>=1}return s}
function choose(n,r){let a=1;for(let i=1;i<=r;i++)a=a*(n-i+1)/i;return a}
function mix(x){x=Math.imul(x^(x>>>16),0x45d9f3b);x=Math.imul(x^(x>>>16),0x45d9f3b);return (x^(x>>>16))>>>0}
function run(k,h,U,outside,seed,z,abort){
 let unseen=(1<<k)-1, state=mix(seed+257*outside+4099*z), f=0, e=0, p=0;
 while(unseen){
   state=mix(state+31+p*131);
   if(abort && p>0 && (state&15)===0) break;
   const idxs=[];for(let j=0;j<k;j++)if(unseen&(1<<j))idxs.push(j);
   const j=idxs[state%idxs.length], bit=(U>>j)&1;
   const forecast=f<h && (idxs.length===h-f || ((state>>>8)&1)===1);
   if(forecast){e+=bit^((state>>>9)&1);f++}
   unseen^=1<<j; state=mix(state+bit+19*j+73*Number(forecast));p++;
 }
 return [f,e]
}
let policies=0,tables=0,distributionTests=0,abortTests=0,adviceTests=0;
for(let k=2;k<=7;k++)for(let h=1;h<=k;h++)for(let seed=0;seed<64;seed++)for(let outside=0;outside<4;outside++){
 let union=Array.from({length:h+1},()=>new Set());
 for(let z=0;z<4;z++){
  const dist=Array(h+1).fill(0),ab=Array(h+1).fill(0);policies++;
  for(let U=0;U<(1<<k);U++){
   const [f,e]=run(k,h,U,outside,seed,z,false);
   if(f!==h)throw Error("forecast count");
   dist[e]++;tables++;
   const [fa,ea]=run(k,h,U,outside,seed,z,true);
   if(fa===h)ab[ea]++;
   for(let r=e;r<=h;r++)union[r].add(U);
  }
  for(let r=0;r<=h;r++){
   if(dist[r]!==2**(k-h)*choose(h,r))throw Error("distribution");
   distributionTests++;
   const aa=ab.slice(0,r+1).reduce((a,b)=>a+b,0),dd=dist.slice(0,r+1).reduce((a,b)=>a+b,0);
   if(aa>dd)throw Error("abort bound");abortTests++;
  }
 }
 for(let r=0;r<=h;r++){let V=0;for(let j=0;j<=r;j++)V+=choose(h,j);if(union[r].size>Math.min(2**k,4*2**(k-h)*V))throw Error("advice bound");adviceTests++}
}
console.log({policies,tables,distributionTests,abortTests,adviceTests});

```

Observed: 27,648 policy/parameter configurations, 1,572,864 table evaluations (plus matching abort runs), 112,640 distribution checks, 112,640 abort-tail checks, 28,160 advice-union checks, no discrepancies. All block bits are enumerated for each tested configuration, not all possible policies.

## 9. Next target and handoff

Investigate whether the actual PMR/RRQ/SPR source-binding process can be represented as a bounded communication transcript whose response bits plus compact proof are small, yet force exponentially many genuinely fresh semantic forecasts. In particular test whether a fixed-rank quotient or affine marginal certificate predicts a fresh prefix parity without already receiving that parity or reading a current target through a witness-dependent gate. Compare to the direct one-output nonhit contract: failure to forecast does not automatically decide the source. Retain separately the unconditional finite calibration, conditional membership, and conditional crossing (6). No proof of general contraction, no independent nonrelativizing closure, P versus NP remains open. Root README intentionally unchanged for synthesis-agent ownership.

## References

[1] Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity 24 (2015), 533–600. [Full manuscript](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf).

[2] Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, SIAM J. Comput. (2013). [Author manuscript](https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf), [DOI](https://doi.org/10.1137/10080703X).

[3] Williams, Nonuniform ACC Circuit Lower Bounds, J. ACM (2014). [Author manuscript](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf).

[4] Murray and Williams, Circuit Lower Bounds for Nondeterministic Quasi-Polytime from a New Easy Witness Lemma, SIAM J. Comput. (2020). [DOI](https://doi.org/10.1137/18M1195887).

[5] Ren and Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, [ECCC TR26-118, rev. 1, July 12, 2026](https://eccc.weizmann.ac.il/report/2026/118/).

[6] Williams, Simulating Time With Square-Root Space, STOC 2025, [DOI](https://doi.org/10.1145/3717823.3718225).

[7] Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, [article](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html).

[8] Pippenger and Fischer, Relations Among Complexity Measures, J. ACM 26 (1979), 361–381, [DOI](https://doi.org/10.1145/322123.322138).

[9] Sibgatullin and Williams, Fine-Grained P-Completeness, [ECCC TR26-366, December 9, 2026](https://eccc.weizmann.ac.il/report/2026/366/).

[10] Schnorr, Satisfiability Is Quasilinear Complete in NQL, J. ACM (1978), [DOI](https://doi.org/10.1145/322047.322060).
