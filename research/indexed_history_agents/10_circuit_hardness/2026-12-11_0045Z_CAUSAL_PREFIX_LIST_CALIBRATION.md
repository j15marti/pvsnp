# CPL-1: Causal prefix-list calibration and one-block semantic forecasting

**2026-12-11, 00:45 UTC (December 10 Pacific). Circuit-hardness track.** Status: unconditional finite calibration against adaptive past-access list predictors; conditional canonical-language membership and a charged one-block separation criterion. The new criterion needs neither full history reconstruction nor an identified correct candidate, but its compact forecasting premise is unproved. P versus NP remains open. No priority claim or independent referee certification.

## 1. Source intake and reason for the new target

Read the current [root README](../../../README.md), blob 34cc6a5fe4163e88aaf26ed83796e42d34008f7f, and retrieved actual [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842 (identical to [pnp source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f, [DLU-1](2026-12-10_1945Z_DENSE_LENGTH_UNIVERSALITY_SEMANTIC_INDEX.md), [MPRC-1](2026-12-10_2345Z_MATROID_PACKED_RELATIONAL_COVERAGE.md), blob ac8e09e65e10dea34f65481734a027c603e556ef, [PMR-1](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [ASL-1](../../time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md), [PACD-1](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [RIDC-4](../08_robust_algebraic/2026-12-10_2133Z_RIDC_LOW_AGREEMENT_ANCHOR_LIST_DECODING.md), and [PLE-1](../../time_indexing_agents/05_magnification_witnesses/2026-12-10_prefix_learnable_family_escape.md). Relevant portions inspected, not independent certification of every theorem. RIDC-4 gives anchored list correction given an already compact approximate evaluator; PLE-1 shows that an explicit prefix-learnable candidate list can give an exact fast streaming path with a slow fallback. PMR and ASL give exact local formats but not compact canonical-prefix feasibility.

Cross-read actual pnp [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI's common-input quantifiers, wrapper's restricted success and universal-coverage failure, and range avoidance's charged bounded simulations remain essential. A separate AXIOM-LOCAL document was not recovered by targeted search; the source-bound authentication discussion in IHD was available. No schedules, README, or other tracks changed.

MPRC treats a fixed set of predicted linear relations, determined independently of the actual truth table. This leaves a legitimate question: can a code exploit authentic earlier prefix values, including values inside the block it is trying to forecast? The new result allows that access and a short list of candidates, with one candidate chosen retrospectively per block, and permits errors. It uses a newly calibrated canonical table rather than assuming the old MPRC table satisfies the new condition.

## 2. Model: causal access, complete encoded cost, and retrospective selectors

Fix rational constants 0<alpha<1, 0<=eta<1/2 and integer a>=1. Take an n-bit address space, L=2^n, block width k=2^floor(alpha*n), B=L/k disjoint contiguous blocks. Put D=2^(a*n). All constants are fixed before n grows. A binary code P of complete length ell>=1 describes a bounded-fan-in circuit with inputs (address j, candidate selector s of a*n bits), and optionally existential quantified input bits. Its output is a single predicted bit; in the existential version it outputs 1 iff some witness satisfies the circuit. Fixed quantifier-free and existential classes are calibrated separately.

In addition to Boolean gates allow read-only past gates returning U_i at address i<j; a query at i>=j is answered by the public constant 0, independent of the actual table. Each gate, n-bit address wiring, witness input, constant, program fragment and any auxiliary advice is charged in ell. Gates may depend on previous gate outputs. Thus for each fixed s the prediction at j is a deterministic function of U_{<j}, even if it is defined by an existential circuit. The predictor cannot see U_j, later bits, or a target-dependent advice string that is not charged. Its candidate selector stays fixed throughout one block; different blocks can use different selectors, even chosen after seeing the full table. No correctness certificate, efficient selector discovery, or uniform list construction is assumed. The number of candidates is D, including duplicates.

A block is a hit if at least one of these D causal predictors makes at most floor(eta*k) mistakes on that block, when each predicted bit is evaluated with authentic earlier bits as feedback. Let C_P(U) be the number of hit blocks. This is forecasting, not an ordinary nonadaptive history index: the list need not reconstruct a block without the feedback. Past access is deliberately granted as a strong, restricted source-access model; for an actual ordinary computation its acquisition and reading must be charged. We do not infer collapse of PH relative to that access.

## 3. CPL-1A: triangular error bijection (unconditional)

For fixed P,s and any fixed authentic prefix preceding a block, write the k block bits as x_1,...,x_k and its prediction at position t as g_t(x_1,...,x_{t-1}), suppressing the fixed prefix. Define e_t=x_t XOR g_t(x_{<t}). The map x -> e is a bijection of {0,1}^k: recover x_1 from e_1 and the known g_1, then x_2 from e_2 and the recovered x_1, and continue. Therefore uniform fresh block bits yield an exactly uniform error vector, even with arbitrarily nonlinear adaptive past reads and the existential evaluation convention.

Let V(k,r)=sum_{j=0}^r binom(k,j), r=floor(eta*k). For every fixed preceding prefix the probability that the block is a hit is at most

    p = min(1, D * V(k,r) / 2^k).

This union bound needs no independence across candidates. In particular, the predictor may see ALL previous authentic bits, including earlier bits in the current block, without increasing this worst-case hit probability. The total code length, not the amount of public past, controls the count of eligible predictors.

If a selector can change freely at each bit, two constant predictors cover every bit of every table and the result is false. Similarly, allowing a direct read of the current bit invalidates the bijection. These are explicit boundaries of the theorem.

## 4. CPL-1B: exact binomial-tail calibration (unconditional finite theorem)

Sample U uniformly from {0,1}^L. Let X_i indicate a hit in block i, with the filtration of all authentic bits through block i. The preceding lemma gives Pr[X_i=1 | past]<=p for every possible preceding prefix. Thus C_P=sum_i X_i is stochastically dominated by Binomial(B,p), even though the hit events need not be independent.

Proof of domination: write q_m(t)=Pr[Binomial(m,p)>=t], with q_0(t)=1 for t<=0 and 0 otherwise. Conditional on any prefix, induction on the number m of remaining blocks gives an upper bound q_m(t) on the probability of at least t future hits. For the next hit probability u<=p, the inductive bound is (1-u)q_(m-1)(t)+u*q_(m-1)(t-1), which is increasing in u because q_(m-1)(t-1)>=q_(m-1)(t). At u=p it equals q_m(t). This proof does not assume a common state or same prediction functions after different prefixes.

Put q(t)=q_B(t). Since q(t) is nonincreasing, Pr[q(C_P)<=epsilon]<=epsilon: if the event is nonempty, take its least threshold t and apply domination. Calibrate each binary code of length ell<=L by requiring

    q(C_P(U)) >= 2^(-ell)/(16*(ell+1)^2).               (1)

There are at most 2^ell such codes. The union of strict violations over all eligible codes has probability at most sum_(ell>=1) 1/[16*(ell+1)^2]<1/16. Hence a table exists simultaneously satisfying (1). This proof is valid for every n and either fixed circuit class. It avoids an extra union bound over the possible coverage thresholds.

For C=C_P>0 and p<1, q(C)<=binom(B,C)*p^C by a union bound over C selected successes, or directly by the binomial tail. Consequently

    C*(k-log2 V(k,r)-a*n)
       <= ell+2 log2(ell+1)+4+log2 binom(B,C).          (2)

This is exact up to the displayed logs; the definition (1) uses only rational arithmetic. Since V(k,floor(eta*k))<=2^(H_2(eta)*k), and binom(B,C)<=B^C, every nonzero C obeys

    C*[(1-H_2(eta))*k-a*n-log2 B]
       <= ell+2 log2(ell+1)+4.                         (3)

For fixed alpha, eta and a, the bracket is Theta(k) at large n. As ell<=L, the logarithmic term is O(n). Thus C=O((ell+n)/k), and even ONE hit requires ell=Omega(k). Codes longer than L already satisfy the latter lower bound. For the finite tables this is a proved encoded-description lower bound on causal list forecasting, not a general algorithmic lower bound for SAT.

A slightly more general useful formulation replaces D by an explicit per-block upper cap and eta by a fixed per-block cap; if the corresponding conditional hit probabilities are bounded by p_i, a Poisson-binomial tail gives the same stochastic-domination proof. We retain uniform parameters for the canonical construction.

## 5. Canonical table and dense prefix-parity transform

Define U^O_n and U^X_n as the lexicographically first tables satisfying (1), calibrated against respectively the ordinary and existential circuit classes above. These are distinct well-defined ordinary mathematical objects, defined without any complexity-collapse assumption.

All checks can be written in fixed PH on the EXPANDED scale L. Given an explicit U and unary length padding 1^L, guess a violating code of length <=L. There are B*D*k = L^(a+1) candidate-bit evaluations. For an ordinary circuit, evaluate every gate with explicit U and enforce past-only reads; for an existential circuit, each output is an NP query on the explicit U and code. Evaluate all candidates, count hits, and compare rational q(C) with the rational right side of (1). The numerator and denominator of the binomial tail have O(B*k+poly(n)B)=O(L+poly(n)B) bits using exact integers, because the denominator can be 2^(kB); computing the binomial sums, powers and rational comparison takes polynomial(L) time. Invalid codes are ignored. No enumeration of 2^ell codes is required inside one predicate branch. Universally excluding bad codes, adding an explicit candidate table and prefix feasibility, or checking that no lexicographically smaller good table exists adds only fixed PH blocks. The number of blocks and the expanded-scale polynomial exponent do not depend on n.

Under P=NP, the ordinary table's bit language is in E: perform L polynomial(L)-time prefix-extension tests. Under NP=coNP, the existential table's bit language is in NE intersect coNE: guess the whole table, verify its unique lex-first property in PH=NP at expanded scale, and inspect the requested bit of either polarity. We do NOT infer deterministic E from NP=coNP.

For each table U define a derived table T by T_0=U_0 and T_j=U_j XOR U_(j-1) for j>0, using zero-based indexing. Then

    U_j = XOR_{i=0}^j T_i.

This invertible triangular transform preserves the above conditional computational memberships: under P=NP evaluate two bits of U; under NP=coNP guess and verify the two bits and their respective polarities in NE intersect coNE. It is not necessary to sum an exponentially long prefix in the compact verifier. Thus CPL provides canonical hard *dense prefix-parity relations* on a semantic acceptance truth table, not merely hard individual output bits of an arbitrary history. The construction is deliberately calibrated on U; global hardness of an earlier T alone is insufficient to guarantee every block is hard (a hard function with one selector bit controlling a hard half and an all-zero half is an elementary counterexample).

## 6. Compact-source crossing and new open contract

Under the respective collapse assumption, embed T into a fixed mixed deterministic D_3 prefix (P=NP) or a fixed PACD co-source C_3 prefix (NP=coNP). For w of n bits encode the explicit source length by

    N(w)=2^(A*n)+int(w)*2^((A-1)*n),

where A is a sufficiently large fixed integer for the selected language's exponential time exponent and native clock N(w)^2. All lengths in the block are within factor 2 of N_0=2^(A*n); the explicit-input scan costs O(N(w) polylog N(w)), and native simulation has strict slack below N(w)^2. Under the deterministic diagonal, the encoded machine computes the complement of T before negation. Under the co-source, the encoded nondeterministic machine recognizes the complement of T, so C_3=1 iff it has no accepting branch. These are different source models and no accepting-branch certificate is substituted for co-source acceptance.

Let a prospective predictor take compact binary address j, candidate selector s, and an explicitly charged causal prepass circuit whose past gates have the semantics of section 2. The prepass has encoded size and explicit output transcript length <=N_0^(beta+o(1)). After this prepass, the label is an ordinary fixed two-block existential-universal computation on the explicit transcript and compact inputs, with witness widths and deterministic branch time <=N_0^(beta+o(1)); beta is fixed positive rational. No past gates inside the PH computation need to be collapsed as oracle computation. Allow advice only if charged. The prepass may be omitted.

Under P=NP with model-matched explicit SAT time M^c, c>=1, the usual quasilinear nondeterministic computation encoding [1] eliminates each block in turn. Since the compact input is O(n) and the transcript and all branch resources are <=N_0^(beta+o(1)), the resulting ordinary deterministic evaluator takes N_0^(c^2*beta+o(1)) time. Ordinary multitape time-to-circuit simulation [2], gate-list encoding and attaching the prepass yield

    ell <= N_0^(c^2*beta+o(1)).

We do not put the N-bit unary source inside this compact computation. The source scan is separate when it is actually needed; a diagonal decider on explicit input would additionally pay N^(1+o(1)). The circuit here forecasts relations at binary-address scale, not that full-input decider. For one existential block replace c^2 by c.

Under NP=coNP, let gamma be a fixed exponent for ordinary UNSAT in nondeterministic time M^gamma. A two-block label computation can retain its outer existential guess while eliminating the co-nondeterministic inner predicate once. A deterministic witness checker, converted into an existential circuit, yields ell<=N_0^(gamma*beta+o(1)), including the prepass and all witness inputs. This uses quasilinear ordinary reductions, not collapse relative to an oracle. All constants are fixed after the collapse solver is chosen.

For a one-block hit at arbitrarily large n, (3) requires ell=Omega(2^(alpha*n)). Therefore the respective necessary inequalities are

    A*c^2*beta >= alpha          (two blocks, deterministic collapse)
    A*c*beta   >= alpha          (one block, deterministic collapse)
    A*gamma*beta >= alpha         (two blocks, co-source collapse).

Strict reversed inequalities give a conditional forbidden-region crossing in the encoded predictor-size resource, on this specific canonical source and fixed past-access model. They do not exclude an unrestricted SAT algorithm. For multiple hits C>=2^(rho*n) infinitely often, (3) gives the stronger necessary exponent >=alpha+rho, with 0<=rho<=1-alpha. For the strict crossing all converted codes have length below L, unless the inequality is already impossible for elementary size reasons.

**Open CPL-N contract:** for the specified existential-calibrated U^X, for infinitely many n a fixed compact PH predictor (or a fixed two-block predictor as quantified above) with polynomial(n) complete resources and causal prepass forecasts some block to error <=eta with one common candidate selector of a*n bits. All source reads are causal and charged. Under NP=coNP the ordinary PH label compiles to an existential circuit, so ell=poly(n), whereas one hit requires ell=Omega(2^(alpha*n)). Thus CPL-N implies NP!=coNP and hence P!=NP. A deterministic-collapse analogue CPL-P uses U^O. Neither conjecture asserts universal E-wide circuit compression, correct candidate acquisition, high global coverage, or an identified independent basis. They concern a different calibrated target, so no claim of strict logical weakening of IDC/FCIC/RIDC/MPRC is made.

The predictor is NOT an exact source-admission verifier merely because a hit exists. The counting contradiction requires no such verifier; if it were to be used to admit IHD histories or PACD refutations, exact final source authentication is still mandatory. Fixed positive beta thresholds may be selected after c or gamma is fixed if subpolynomial resources are hypothesized; no uniform exponent over all PH languages is claimed.

## 7. Actual attempted closure: greedy canonical prefix feasibility

The canonical selection procedure is greedy: given the authentic earlier bits U_<j, the next bit is 0 iff some calibrated full table extends U_<j followed by 0. This gives a concrete candidate bit rule, and (3) shows why a genuine compact implementation would be sufficient. It is far narrower than generating the entire canonical truth table.

Tested proof approach: express the absence of a violating code as a collection of local algebraic or paired-monomial identities, and seek an incidence-indexed verification of the existence of a calibrated completion. PMR authenticates a supplied refutation of a specified explicit formula. It does not provide such a refutation for every failed extension with compact indexed size; conversely, a feasible completion needs a source-bound representation of the full table or some equally informative semantic relation. A supplied true preceding prefix is not a succinct proof of feasibility of its next extension. The present canonical predicate quantifies over L-bit tables, and its explicit input contains up to L prefix bits; applying collapse at this scale gives L^O(1), not poly(n). Trying to move the past-read gates into the quantified predicate and invoke ordinary NP=coNP would be an invalid relative collapse step.

Challenge to completing the proof: construct a fixed causal-prepass + ordinary compact PH extension-feasibility procedure, at least on one long block of the actual lex-first table, or another candidate generator achieving one hit. This must be established independently of a hypothesized compact output table. A single unknown block candidate is permitted; a different free candidate per bit is not. This attempt has not supplied the procedure. Range avoidance and Levin enumeration can construct a canonical value at expanded cost, not establish compact forecasting. UWI's portfolio reasoning likewise does not provide a successful common candidate at the required cost. RIDC's local correction is useful after a compact evaluator with adequate agreement has been obtained; CPL does not establish such an evaluator or transfer a causal predictor to a nonadaptive algebraic index. Retained-epsilon contraction would suffice if it actually reduces the globally charged beta below the indicated threshold while preserving one-block coverage; none of the prior local recurrence rules implies that coverage.

## 8. Time, information transfer and cumulative-memory audit

The finite result counts complete circuit descriptions. For an ordinary sequential deterministic machine with time T>=n, advice length h and no past oracle, the standard simulation gives a circuit of size soft-O(T+h+n) including hardwired advice and wiring. One hit therefore forces T+h+n>=2^(alpha*n-o(n)) in this model, on a calibrated table (conditional E membership, unconditional finite property). A bounded sequential decoder cannot claim fast access to unread advice; any externally supplied advice length is counted even if not fully read.

For a machine with an actual past-bit oracle and a branch clock T, a conservative direct configuration-unrolling circuit uses O((T+h+n)^2 poly(n,log(T+h+n+2))) encoded bits, assuming a fixed finite alphabet/tape count, bounded charged advice, and each oracle call supplies an n-bit address and gets one bit. Each step's visited tape interval is O(T+h+n); multiplex the scanned symbols and query address and update the configuration by Boolean gates, with one past gate per possible query step. This is not an assertion of quasilinear oracle-machine simulation. Thus one hit yields the weaker bound (T+h+n)^2 poly(n,log(T+h+n+2))=Omega(k) or an exponential exponent >=alpha/2 for the larger of T,h; for existential nondeterministic branch semantics include witness bits and use the existential-calibrated table. A uniform ordinary computation which obtains earlier bits must pay their actual evaluation time; granting this restricted read access only strengthens the finite predictor model.

Each genuine past probe transfers at most one bit and its address is charged. Uniform random fresh bits are unpredictable from all preceding bits, by the triangular bijection; however, this distributional fact is not an unrestricted information-transfer lower bound for every SAT algorithm. No CM or simultaneous space lower bound follows from encoded description alone. For a particular run with actual time T and actual peak visited work footprint S, CM<=T*max(1,S) by definition, but the converse does not hold. Do not combine two separately optimized implementations. Circuit gate count, description bits, probe costs, ordinary time, and CM are tracked separately. There is no mandatory transfer from arbitrary SAT decisions to forecasting the calibrated table; that remains the key missing step.

## 9. Mandatory Williams audit

* Alternation trading [3]: for SAT on its random-access model and explicit formula length M, no single simultaneous algorithm attains M^(c+o(1)) time and M^o(1) space for fixed c<2cos(pi/7). The Buss-Williams Theorem 1.1 establishes a ceiling for its R0-R2 proof rules, not a ceiling on possible future lower bounds. For 1<c, 0<s<1 and c+s<2, their positive-space exact framework uses the seed (mu,nu,l)=(1,c+s-1,1), and for two achievable triples Lemma 7.23 gives
     
      R1=c(c+l1*s)*nu1/(c+s)
      mu'=max(mu1,R1*mu2)
      nu'=c*(c+s)*(c+l1*s)*mu1*nu1*nu2 /
          ((c+s)^2*mu1+c*(c+l1*s)*nu1*nu2)
      l'=l2+1.
      
  Refutation requires R=c(c+l*s)*nu/(c+s)<1 AND c*mu*s<1; Theorem 9.18 characterizes refutations with ABE triples, Theorem 9.17 with ABCD triples. Inspected actual manuscript pp. 5,44,66 and exact formulas. No same-algorithm SAT time/space pair follows from CPL. The endpoint slope in IHD is a scoped analysis of the proof framework, not an unrestricted frontier. New contraction would need a valid rule beyond the known ceiling; cannot infer such a rule from a circuit list or from conditional forecasting.

* Algorithms to circuit lower bounds [4,5]: Williams's general Circuit-SAT implication requires a uniform subexhaustive algorithm with superpolynomial saving over 2^m times poly(m^k) for every fixed polynomial gate bound m^k (m is number of circuit input variables, not our expanded truth-table length). It concludes NEXP is not contained in P/poly. P=NP would supply such a general Circuit-SAT algorithm, but the conclusion is consistent with P=NP and with the conditional E hard table. The unconditional ACC result excludes polynomial-size nonuniform ACC for NEXP (and stronger restricted size/depth results for E^NP); its class restrictions and the circuit-SAT analysis are essential. No conversion to unrestricted SAT lower bounds or to compact canonical feasibility is derived. A candidate evaluator in our theorem is an unrestricted Boolean circuit (or existential circuit), not assumed ACC. The Murray-Williams easy witness result [6] assumes a common fixed circuit exponent for every NP language; P=NP alone gives language-dependent polynomial exponents, not that uniform exponent across compact witness systems.

* Square-root-space simulation [7]: for all constructible relevant t>=m, ordinary multitape Turing time t can be simulated in O(sqrt(t log t)) space, with no corresponding preservation of time or reduction of Boolean circuit description to its square root. Shalunov's CCC 2026 result [8] evaluates circuits of s gates in O(sqrt(s log s)) space; again not sqrt(s) time or circuit encoding. Applying either to the expanded canonical selection computation of time L^r yields space L^(r/2+o(1)), not a compact polynomial(n) label procedure. Applying to a separate small circuit evaluator does not improve the same encoded size floor in (3). No valid replacement beta->beta/2 in the conditional inequality is established.

* Recent literature: Ren-Williams TR26-118 rev. July 12, 2026 [9] obtains near-maximal circuit lower bounds for E with promise-MA queries and one advice bit, using range avoidance and adaptive NP-query-round analysis; ordinary E with no advice is not the unconditional conclusion. Under P=NP ordinary PH simulations give our separate conditional canonical E membership, but not short candidate coverage. Sibgatullin-Williams TR26-366 (December 9, 2026) [10] develops quasilinear RAM reductions and multitape-computable reductions for P-complete problems; no free conversion of arbitrary adaptive oracle or RAM computation to an ordinary fast Turing computation is assumed. None of these results supplies the missing source-specific feasibility procedure.

Nonrelativization/nonalgebrization: this construction explicitly counts ordinary encodings and uses a finite, causally constrained past gate. It does not establish a proof that can survive the known barriers in the required way. One cannot extend an ordinary collapse assumption to arbitrary oracles or their algebraic extensions. The new inequality is rigorous in its declared model, but a genuinely nonrelativizing and nonalgebrizing bridge to unrestricted SAT remains unproved.

## 10. Executed reproducible finite controls

The first code enumerates every deterministic causal prediction policy on a block of length 1 through 4 and verifies that all error vectors occur exactly once. It also enumerates all two-block strategies with block width two, at most two exact candidate strings per block, and second list depending on the first actual block. These are all possible exact-success sets of that capacity, since a fixed causal candidate has exactly one zero-error string for any fixed past. Tail bounds for B=2,p=1/2 are 12/16 for >=1 hit and 4/16 for >=2 hits. Finally test the prefix XOR transform.

~~~javascript
let policies=0, checks=0;
for(let k=1;k<=4;k++){
  const L=1<<k, nodes=L-1;
  for(let p=0;p<2**nodes;p++){
    let seen=0;
    for(let x=0;x<L;x++){
      let j=0,e=0;
      for(let t=0;t<k;t++){
        const bit=(x>>(k-1-t))&1, pred=(p>>j)&1;
        e=(e<<1)|(bit^pred); j=2*j+1+bit;
      }
      if(seen&(1<<e))throw Error("collision");
      seen|=1<<e; checks++;
    }
    if(seen!==(1<<L)-1)throw Error("missing");
    policies++;
  }
}
let masks=Array.from({length:16},(_,i)=>i)
  .filter(i=>i.toString(2).replace(/0/g,"").length<=2);
let cases=0,tails=0,tight=0;
for(const root of masks)for(const a of masks)for(const b of masks)
for(const c of masks)for(const d of masks){
  const sub=[a,b,c,d]; let t1=0,t2=0;
  for(let x=0;x<4;x++)for(let y=0;y<4;y++){
    const hits=((root>>x)&1)+((sub[x]>>y)&1);
    t1+=hits>=1; t2+=hits>=2;
  }
  if(t1>12||t2>4)throw Error("tail failure");
  cases++; tails+=2; tight+=(t1===12&&t2===4);
}
let invert=0;
for(let k=1;k<=12;k++)for(let t=0;t<2**k;t++){
  let u=0,v=0;
  for(let j=0;j<k;j++){v^=(t>>j)&1;u|=v<<j;}
  let r=u^((u<<1)&((1<<k)-1));
  if(r!==t)throw Error("inverse");
  invert++;
}
console.log({policies,checks,cases,tails,tight,invert});
~~~

Executed results: 32,906 causal policies, 525,348 error-vector evaluations, 161,051 adaptive list strategies, 322,102 tail assertions, 7,776 simultaneous tight strategies, 8,190 prefix-transform inversions, zero failures. Finite verification supports but does not replace the analytical proofs.

## 11. References and handoff

1. C. P. Schnorr, Satisfiability Is Quasilinear Complete in NQL, JACM 1978, https://doi.org/10.1145/322047.322060.
2. N. Pippenger and M. J. Fischer, Relations Among Complexity Measures, JACM 1979, https://doi.org/10.1145/322123.322138.
3. S. R. Buss and R. Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, 2015, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf.
4. R. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, 2013, https://doi.org/10.1137/10080703X.
5. R. Williams, Nonuniform ACC Circuit Lower Bounds, JACM 2014, https://doi.org/10.1145/2559903.
6. C. Murray and R. Williams, Circuit Lower Bounds for Nondeterministic Quasi-polytime from a New Easy Witness Lemma, 2020, https://doi.org/10.1137/18M1195887.
7. R. Williams, Simulating Time With Square-Root Space, STOC 2025, https://arxiv.org/abs/2502.17779.
8. Y. Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026, https://doi.org/10.4230/LIPIcs.CCC.2026.3.
9. H. Ren and R. Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, July 2026, https://eccc.weizmann.ac.il/report/2026/118/.
10. D. Sibgatullin and R. Williams, Fine-Grained P-Completeness, December 9, 2026, https://eccc.weizmann.ac.il/report/2026/366/.

Handoff: CPL offers a one-block, list-valued, causal-feedback criterion. Investigate whether compact prefix-extension feasibility can be encoded without a full candidate table, or whether the PMR incidence format can authenticate a genuinely source-bound shared block candidate. The explicit expanded-prefix algorithm does not satisfy this contract. Preserve the distinction between finite calibrated lower bounds, conditional membership, and the unproved compact forecasting premise. No unrestricted separation has been established.
