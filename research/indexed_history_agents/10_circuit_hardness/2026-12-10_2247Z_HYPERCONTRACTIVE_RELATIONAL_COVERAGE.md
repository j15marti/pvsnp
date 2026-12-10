# HRC-1: Hypercontractive global relational coverage and compact-source obstruction

December 10, 2026, 22:47 UTC. Circuit-hardness track, iteration 4. **Status:** proved finite combinatorial calibration, conditional E/NE canonical constructions and separation contracts, sharpness controls, and a Williams resource-composition audit. P versus NP remains open. This is an application of classical Boolean hypercontractivity to the IHD semantic-relation program, not a priority claim or a new unconditional E lower bound.

## 1. Intake and scope

Retrieved root README (blob f36674171ac4d56255e1c17740b445e83eef5cbf), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842), identical to the actual [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex), and [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex). Read actual [RRCOV-1](2026-12-10_2145Z_RANK_CALIBRATED_RELATIONAL_COVERAGE.md), [BIA/QPC](2026-12-10_2040Z_BINARY_LENGTH_BIIMMUNITY_AND_CALIBRATED_COVERAGE.md), [PMR-1](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [RMA-1](../12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md), and [SAC-1](../../time_indexing_agents/04_resource_barriers/2026-12-10_sequential_advice_cutoff_circuit_equivalence.md). RMA supplies an exact two-block compiler for *externally gap-sound* verifiers; PMR supplies an exact pairing refutation representation on a scoped source, not general contraction. SAC establishes the ordinary sequential-advice cutoff. Neither establishes global coverage.

Cross-read [Williams resource transfer](../../../latex/williams_resource_transfer_2026-12-09.tex), [Levin matching](../../../latex/levin_matching_reflection.tex), [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex), pnp [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), and [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md). AXIOM-LOCAL is referenced in the actual IHD manuscript; a separate source was not located by targeted repository search this run. UWI requires a common input defeating the eligible portfolio, not unrelated hard inputs; DOUBLE-WRAPPER has only scoped hereditary coverage, and range-avoidance acquisition/exponent transfer is not free. No earlier theorem establishes the present required coverage.

RRCOV-1 established robustness on a canonical independent basis, but exhibited a complete graph whose errors are confined to a designated spanning star. Overall error tends to zero while every edge of that basis is wrong. This run removes the basis-accuracy requirement for bounded-width parity queries by controlling their global correlation directly. It uses a NEW canonical table (the lex-first table satisfying the joint calibration below), not an assertion about the previously chosen lex-first table.

## 2. Exact global correlation bound

Let n be the address length and L=2^n. Plant the first n table bits to zero, leaving U=L-n independently random bits. Fix an integer width w>=2 independent of n. Queries are canonical encodings of nonempty subsets S of unplanted addresses of size at most w (sorted distinct addresses; padding validated). A predictor code P has complete encoded length ell>=1 and specifies a partial deterministic map to {0,1,bottom}. For a pair of accept predicates, define a label only when exactly one predicate accepts; both/neither abstain. All queries of one normalized subset count once. The code is fixed independently of the random table; it may later be selected nonuniformly by the union bound. Include advice, wiring, constants, decoder cost when circuitized and all other dependencies in ell.

Write A for the set of answered subsets, C=|A|, and sigma_S=(-1)^{P(S)}. On a table T let X_j=(-1)^{T_j}. Define

    F_P(X) = sum_(S in A) sigma_S prod_(j in S) X_j.

If e is the number of wrong answered parities, F_P=C-2e. Distinct nonempty monomials are orthonormal for independent uniform signs, so E F_P=0 and E F_P^2=C. Degree is at most w.

**Lemma HRC-1A.** For each finite code family of at most 2^ell codes of length ell, 1<=ell<=L, there exists a table extending the planted bits simultaneously satisfying, for every eligible code,

    F_P(T)^2 <= 4(2ell+3)^w C.                 (1)

Proof. The Bonami-Beckner hypercontractive inequality for a real degree-at-most-w polynomial gives ||F||_p <= (p-1)^(w/2)||F||_2 for p>=2 [1,2]. Set k=ell+2 and p=2k. By Markov,

    Pr[|F_P| > 2(2k-1)^(w/2) sqrt(C)] <= 2^(-2k)

when C>0; C=0 satisfies (1) identically. Union bound over code lengths gives at most sum_(ell>=1) 2^ell 2^(-2ell-4)=1/16. This proves simultaneous existence. Only the real polynomial on random truth-table bits is used, not an assumed low-degree representation of the source computation. QED.

**Corollary HRC-1B (global robust coverage).** For a code with relative error eta<1/2 over ALL its C>0 distinct answered subsets, set delta=1-2eta>0. On a calibrated table,

    C <= 4(2ell+3)^w / delta^2.                (2)

This follows from F_P>=delta C. It does not require correct labels on a predetermined independent basis, nor exact soundness on every answer. For w=2, constant advantage forces quadratic rather than exponential-in-description coverage. For every fixed w and inverse-polynomial advantage in n, polynomial-length codes have polynomial coverage and involve at most wC distinct unplanted vertices. Conversely superpolynomial participating vertices imply superpolynomial C. If queries include planted bits, normalize by removing planted zero coordinates, discarding empty relations and deduplicating; otherwise many free planted-only/repeated constraints can inflate counts. The theorem is on distinct nonempty normalized constraints.

A weighted version is also immediate: if each answered normalized row receives a nonnegative integer weight a_S, with weights part of the encoded predictor, use F=sum a_S sigma_S chi_S. E F^2=sum a_S^2; thus with weighted error eta, effective coverage (sum a_S)^2/sum a_S^2 is at most 4(2ell+3)^w/delta^2. This is a separate calibration if weights are allowed in the code class; use the same proof and code count. Arbitrary concentration on a few rows cannot be interpreted as broad coverage. For canonical construction, require each weight to have at most poly(L) bits in the code model, so expanded-scale arithmetic remains polynomial. Uniform weights are used below.

## 3. Combine with exact rank calibration, and canonical selection

In addition to (1), impose the exact rank constraint from the earlier finite proof: for every code P that is correct on all its answers, rank over GF(2) of its rows is at most t(ell)=ell+2 ceil(log2(ell+1))+4. For fixed P and rank r, the probability all labels match a random table is at most 2^(-r), including inconsistent labels (probability zero). If r>t(ell), the union bound on bad codes is at most (1/16)sum_(ell>=1)(ell+1)^(-2)<1/16. Jointly with HRC-1A, positive probability remains. This gives a single NEW table meeting both exact-rank and approximate-global conditions, not merely two different existential tables.

Fix w and k independent of n. Let H_{w,k} be the lexicographically first table satisfying both calibrations for codes of length <=L in the following fixed class. For k=0, codes are pairs of ordinary Boolean circuits (or equivalent ternary-output circuits) deciding the two labels on the normalized query. For k>=1, allow a pair of k-block quantified Boolean circuits of the prescribed fixed PH type, with all variables and gates explicitly encoded; for k=1 use existential-only circuits. Invalid codes ignored. This is a recursive definition independent of a collapse assumption or a chosen solver.

**Lemma HRC-1C (expanded-scale complexity).** On explicit candidate table T and unary 1^L, calibration is a fixed PH predicate. Indeed enumerate all at most sum_(j=1)^w binom(L-n,j)=O(L^w) query subsets, with length O(w n); evaluate the two encoded circuits using the appropriate fixed-level PH oracle (ordinary deterministic evaluation for k=0), and count C and e. Compute F^2 and the integer RHS of (1) exactly. Compute GF(2) rank by ordinary elimination of explicit L-bit rows, or retain a basis of at most L rows. All costs polynomial in L for fixed w,k and ell<=L, including read/write, code parsing, table access, enumeration and arithmetic. A bad-code predicate is in NP with that fixed PH oracle; an extending-table predicate adds one existential block; uniqueness/lex-minimality adds only a fixed number of blocks. No need to invoke #P or estimate real-valued probabilities in the selector. There is no uniform exponent over unbounded w or k.

Hence under P=NP the lex-first table is constructed by L successive prefix-extension decisions, each on poly(L) explicit inputs, and H_{w,0} lies in ordinary E. Under NP=coNP, verifying that T is the unique lex-first valid table is a fixed PH predicate and therefore NP under this collapse. Guess T and its verifying witness on a binary address input and read the requested bit, accepting either chosen polarity in the respective machine. Thus H_{w,1} lies in NE intersect coNE under NP=coNP (not necessarily E). These membership implications hold at every length; the nonuniform calibration holds at every length unconditionally.

The exact-rank clause ensures near-maximal ordinary circuit complexity of H_{w,0}: a total singleton predictor has rank L-n, and a gate-count-s Boolean circuit with its complementary output gives code length O((s+poly(n))log(s+poly(n)+2)). If length exceeds L the desired gate bound follows; otherwise calibration implies ell=Omega(L) and s=Omega(2^n/n). Under P=NP the canonical language is in E, but no ordinary E lower bound is asserted without collapse. The global part also gives robust subset bounds for relations of larger arity.

## 4. Conditional separation contracts and fixed-clock translation

**HRC-P (open):** For H_{w,0}, exhibit one fixed compact PH partial prediction scheme on normalized queries of O(w n) bits. All certificate/branch/advice sizes and deterministic branch time must be polynomial in n. Along an infinite increasing sequence of n, require C superpolynomial (log C/log n -> infinity) and uniform-on-answered-subsets error <=1/2-n^(-j) for one fixed j>=0 (a feasible positive advantage, with j=0 interpreted only if its stated error bound is nonnegative; alternatively take delta>=1/poly(n)). No requirement of exact labels or independent-basis accuracy. Under P=NP both fixed PH predicates compile into polynomial-time ordinary deciders, then polynomial-size ordinary circuits with polynomial gate-list encoding. All advice charged. Equation (2) contradicts the coverage on that sequence. Thus HRC-P implies P!=NP.

**HRC-N (open):** Same contract for H_{w,1}; under NP=coNP, PH=NP and both predicates have fixed polynomial-time witness checkers. Circuitize the checkers and quantify their witnesses existentially, counting their full encodings. These are the calibrated existential-pair codes, so (2) gives the same contradiction. Thus HRC-N implies NP!=coNP, hence P!=NP. The logical implication is proved; existence of the compact predictors is unproved. These relax RRCOV-1's exactness/basis condition but use a different canonical table, so no claimed strict logical implication between the old and new conjectures.

**Compact-source quantitative obstruction.** Under P=NP fix an actual ordinary multitape SAT exponent c>=1. Embed H_{w,0} into one fixed mixed prefix of D_3 as in BIA: for address x of length n set N(x)=2^(An)+int(x)2^((A-1)n), choosing fixed integer A sufficiently large for the actual E algorithm of H and its simulation, so a fixed program scans explicit N, decodes x, and computes the opposite bit within o(N^2) native steps. Its fixed enumeration index i_H (possibly dependent on the hypothetical solver) is eventually eligible. Thus D_3(x_{i_H,N(x)})=H(x) for every x of every sufficiently large length n. Noncanonical lengths do not enter the relation query. This is a mixed-prefix semantic embedding, not an eventually-always-accepting FCIC family.

Suppose a fixed two-block relation scheme takes w such compact descriptors, with each fixed positive rational combined index/lookup/branch exponent beta bounded on all queries by N_max^beta (N_max=2^(An+O(1))). It is crucial that the verifier receives binary N, not a materialized unary source; source binding to the actual semantics is required for any asserted exact relation. Two quasilinear Cook-Levin substitutions on the compact tuple cost 2^(A c^2 beta n+o(n)); binary input conversion costs poly(n). Pippenger-Fischer and circuit gate-list conversion give the same exponent for complete encoded circuit length ell, since time-to-circuit overhead is polylogarithmic for fixed multitape machines. Both label predicates are charged. For a fixed delta>0, (2) implies

    C <= 2^(w A c^2 beta n+o(n))

whenever ell<=L, or whenever the strict exponent inequality below guarantees this cap. Therefore coverage C>=2^(rho n) infinitely often, for fixed 0<rho<=w, is impossible under P=NP if

    w A c^2 beta < rho.                      (3)

One-block admission replaces c^2 by c under P=NP. If delta=2^(-zeta n+o(n)), replace the LHS by w A c^2 beta+2 zeta. All exponents fixed before n grows; choose beta after c and the embedding A are fixed. A hypothesis of subpolynomial charged resources means one may choose a sufficiently small fixed positive rational clock, not give the verifier a variable exponent. A priori varying algorithms/decoders require an effective externally sound portfolio as in EPD, not arbitrary per-input hardwiring. The analogous co-source under NP=coNP can embed H_{w,1} using a nondeterministic exponential-time machine for its complement, but the exact numeric one-slowdown constant requires the separately model-matched NP/coNP simulation and is not asserted from mere class equality.

This is an obstruction on *cross-binary-length relational* admission. IHD/FCIC-1/RIDC-1 retain their exact accepting-history verification requirements. A predictor with global error is not an exact accepting-history verifier; do not apply the IHD soundness implication to it without RMA-like external per-source gap soundness or exact local correction. HRC obtains its contradiction via canonical circuit counting, not by accepting faulty histories.

## 5. Hostile controls and the actual missing transfer

(a) The exponent w is unavoidable for a generic random-table tail bound of this type. Fix r vertices and predict zero parity on all w-subsets. With probability 2^(-r) all their bits are zero, yielding perfect agreement on C=binom(r,w) relations. For fixed w, r=Theta(C^(1/w)), so a universal exponential-in-C small probability bound is false when w>1. This explains why the global quadratic bound for pairs is different from the linear rank bound for exact labels. It also explains why RRCOV's entropy estimate could not just be applied to all edges.

(b) For every table and r<=floor((L-n)/2), choose r unplanted vertices sharing a majority bit b. Hardwire their address list in a circuit; predict w*b mod 2 on each w-subset of that list and abstain elsewhere. This is globally sound and covers binom(r,w) distinct relations with code length O(r n log(r n+2)) for fixed w (membership comparisons, ordering and code wiring charged). Thus the order ell^w is tight up to address/wiring overhead for nonuniform predictors; for r polynomial in n it never produces superpolynomial coverage for one fixed polynomial code-size exponent. The selection of the r vertices may be expensive, and this does not give a uniform verifier. No counting argument alone can rule out all compact predictors with merely polynomial coverage.

(c) The failed pair-feasibility shortcut. For arbitrary nonempty feasible-table sets on three bits let F0={000,100,101,110,111}, F1={001,100,101,110,111}. Both have identical unrestricted projection onto the last two coordinates (all four patterns), and identical YES/NO answers to every feasibility test concerning only those two coordinates. Yet their lex-first tables have different last-two XOR (0 vs 1). The earlier coordinate changes which branch is canonical. Therefore even complete local pair-projection knowledge does not determine the chosen parity. This is a black-box local-projection obstruction, not a lower bound for source-aware formulas. A proposed AXIOM-LOCAL/PMR semantic certificate must certify the relation for the canonical selector, not merely its feasibility in some table. The large free table in the expanded-scale selector is not available at compact address scale.

(d) Cut/accounting. On a random table, a fixed decoder with a B-bit one-way message has at most 2^B possible reply rules; HRC's union bound applies to these rules (without circuit-size restriction for the finite counting statement). On the specific canonical table, however, one must encode or circuitize the decoder itself in ell, so a short retained state plus long unrestricted recomputation can escape. This does not prove an unrestricted information-transfer or CM lower bound; a valid same-run transfer must isolate the source information at the cut and forbid source rereads or charge them. On ordinary bit tapes the simple upper ledger T<=CM<=T max(1,S) under a nonzero-state convention does not allow replacing CM by T*S as a lower bound. The same caveats apply to circuit moves. No peak-space bound is claimed by the counting construction.

(e) Width cannot increase without cost: the expanded enumeration is O(L^w), and for w growing with n it no longer has a uniform single-exponential bound. The probability inequality still holds for such finite w, but does not put the canonical language in E under collapse. An explicit alternative is needed for large/dense parity rows.

## 6. Mandatory Williams audit and attempted model-matched composition

**Alternation trading.** Consulted the published Buss-Williams full manuscript [3], visually checked pages 44, 46, 47, 59, 66 of its preprint numbering. In their random-access time/space convention, SAT not in DTISP(N^c,N^s) for all fixed c<lambda=2cos(pi/7)=1.801937... when s=0 (subpolynomial space), with the o(1) exponent conventions. Theorem 1.1 is a ceiling for their R0-R2 rules, not for all possible lower-bound proofs. For fixed 0<s<1, 1<c and c+s<2, the exact positive-space test is the ABE-triple criterion (Theorems 9.17/9.18; Lemmas 7.12,7.13,7.23,8.1). Write R=c(c+ell_s s)nu/(c+s) for a triple (mu,nu,ell_s), where ell_s is a derivation integer, not our description ell. Seed (1,c+s-1,1). Ordered composition with max weakening has

    mu' = max(mu1,R1 mu2),
    1/nu' = 1/((c+s)mu1)+1/(R1 nu2),
    ell_s' = ell_s2+1.

Operation E is componentwise weakening; operation B is the composition when mu1<=R1 mu2, with C the max case (equivalent by Lemma 8.1). The refutation condition is BOTH R<1 and c mu s<1. No smooth fitted curve is used. Figure 8.3 at s=0.5 reports a refutation at c=1.34070 and no refutation at 1.34071 within the framework, with the paper's roundoff qualification. The IHD manuscript has a separate local endpoint certificate near s=1; it is not a universal boundary for arbitrary exponents. Its symbolic finite proof is not repeated or extrapolated here.

A valid transfer would need a single uniform ordinary SAT algorithm on explicit formula length N with simultaneous (c',s') in one of those forbidden regions. Our compact relation scheme acts on O(log N) address descriptors and covers only some parity queries about a fixed language, so there is no model-matched reduction of arbitrary explicit SAT to it. The collapse simulator may use space as large as its charged time. Even an independently obtained small-space simulation of its language does not attach that space to the fast admission computation. No alternation-trading crossing follows. In particular c can be arbitrarily large fixed under P=NP and lambda cannot exclude all such c. A genuinely new ordinary-computation rule must justify a retained reduction and same-realization resource transfer; no hypercontractive inequality here creates that rule.

**Algorithms to circuit lower bounds.** Williams STOC 2010/SICOMP 2013 [4]: an all-polynomial-size general Circuit-SAT algorithm with, e.g., time 2^m/m^10 on m-input poly(m)-size circuits (for every polynomial size bound, in the theorem's model) implies NEXP not subset P/poly; the strong general hypothesis uses a superpolynomial improvement over exhaustive search including polynomial size factors. His JACM 2014 result [5] establishes NEXP not subset ACC/poly (fixed depth, fixed modulus for each family) via faster restricted SAT and also gives E^NP versus ACC size-depth bounds, not unrestricted circuits. Murray-Williams [6] obtains easy witnesses for NP under a common fixed circuit exponent for EVERY NP language, not merely membership of each in P/poly with language-dependent exponents. Under P=NP, general Circuit-SAT is polynomial in encoded size, so the Williams implication supplies a conditional NEXP lower bound, compatible with P=NP (which would collapse NEXP to EXP by padding, not give a common polynomial circuit bound for EXP). IHD guess-and-verify is structurally related; its witness existence and uniformity are precisely the missing part. HRC calibrates a new hard E table under the collapse and makes the forbidden family even larger (global approximate relations), but cannot combine a restricted ACC lower bound with an unrestricted lookup representation. A small code predicting only a polynomial set of relations is not a full witness or circuit for the hard function.

**Square-root-space simulation.** Williams STOC 2025 Theorem 1.1 [7], every fixed multitape TM time t(n)>=n has an ordinary deterministic space O(sqrt(t log t)) simulation; no matching polynomial time guarantee. On a lookup algorithm of time N^beta applied to a compact source, this yields a separate space N^(beta/2+o(1)) algorithm for its decision bit, not an N^(beta/2)-time circuit or fast verifier. On the expanded source of time N^d, space becomes N^(d/2+o(1)); the generic configuration-count time bound is exponential in that space, not a useful polynomial exponent. The simulation may be slow and may use a different execution, so cannot establish simultaneous fast time and low space, CM, information transfer, or an index-size contraction. The implicit Tree Evaluation structure is useful only if a separate charged evaluation/shortcut theorem is proved. Shalunov CCC 2026 [8] improves bounded-fan-in circuit evaluation space to O(sqrt(C log C)) on explicit circuit size C; again no fast-time saving or smaller circuit size follows. Circuit descriptions must be read/charged, and source/query costs counted. We cannot use either to replace beta by beta/2 in (3), or in c^2 beta<d-1 (or gamma beta<d-1 for the co-source). No retained epsilon step has been established.

**New literature.** Ren-Williams TR26-118 revision July 12, 2026 [9] obtains near-maximum circuit lower bounds in E with promise-MA oracle and one bit of advice; neither oracle nor advice is supplied for free in ordinary D_3. Even eliminating a fixed PH oracle under collapse does not give the needed compact relation predictor; their query-round/witness-length accounting suggests a precise cost model, not the missing coverage. Sibgatullin-Williams TR26-366 dated Dec 9, 2026 [10] gives QLIN completeness on RAM and implications for subquadratic multitape time/sublinear space for specified P-complete problems. It notes a recent claimed RAM-space simulation improvement; that claim is not independently verified here and is not invoked. A QLIN reduction from explicit P-complete instances does not yield a compact relation verifier on binary source descriptors; its time/space must be measured on actual reduction length, and the theorem is not an unrestricted SAT lower bound. More recent ACC results such as [11] strengthen restricted bounds, not general Boolean circuit compression. No class hypothesis can be dropped.

**Barrier status.** Hypercontractivity is an ordinary Boolean-cube combinatorial inequality, and the canonical selector uses ordinary circuit code enumeration, but none of this proves nonrelativization or nonalgebrization of a closing implication. The counting proof for an appropriately defined finite family works regardless of the computational origin of that family; oracle circuits may require different simulation/selection costs. No barrier bypass is asserted. The new conditional target permits approximate relational coverage without value reconstruction, rather than assuming a generic E-wide small-circuit hypothesis.

## 7. Reproducible finite control

Executed the following exhaustive JavaScript check (ordinary exact integers for these sizes). It verifies orthogonality and the p=4 hypercontractive upper bound for every signed partial predictor on nonempty width<=2 rows over four free coordinates. It is a finite check, not the proof of hypercontractivity or canonical selection.

~~~js
let rows=[];
for(let s=1;s<16;s++){
  let pc=s.toString(2).replace(/0/g,"").length;
  if(pc<=2) rows.push(s);
}
const vals=Array.from({length:16},(_,x)=>rows.map(s=>
  ((x&s).toString(2).replace(/0/g,"").length%2)?-1:1));
let cases=0,evals=0,fail=0,maxRatio=0;
for(let z=0;z<3**rows.length;z++){
  let a=[],u=z,C=0;
  for(let j=0;j<rows.length;j++){
    let v=u%3-1;u=Math.floor(u/3);a.push(v);C+=v*v;
  }
  let s2=0,s4=0,mean=0;
  for(const v of vals){
    let f=0;for(let j=0;j<a.length;j++)f+=a[j]*v[j];
    mean+=f;s2+=f*f;s4+=f**4;evals++;
  }
  if(mean!==0||s2!==16*C||s4>16*81*C*C)fail++;
  if(C)maxRatio=Math.max(maxRatio,s4/(16*C*C));
  cases++;
}
console.log({rows:rows.length,cases,evals,fail,maxRatio});
~~~

Observed: 10 rows, 59,049 signed partial predictors, 944,784 predictor-table evaluations, 0 discrepancies, max fourth-moment ratio E[F^4]/C^2=6.4. The theoretical p=4 constant is 81 for w=2; this small instance does not establish optimal constants. The sharpness and projection controls in Section 5 are analytical.

## 8. Handoff and next concrete attempt

Retain HRC-1 as an alternative to independent-basis accuracy, and the joint exact/robust canonical table. Under collapse, a compact PH partial predictor with superpolynomial distinct bounded-width relational coverage and inverse-polynomial advantage is impossible. To use this for separation, independently derive that predictor for the specified canonical table at compact address scale. Next: examine whether paired-monomial refutation indices or source-specific proof-of-minimality certificates can establish relative parity on many rows without recovering the entire lex prefix. A projection-only feasibility test has been falsified; require certificates binding the selected table. Compare the acquisition of canonical rank-calibrated constraints with Levin nonhit and range avoidance: expanded-scale feasibility, small state, and short program descriptions do not by themselves furnish compact, uniformly sound or robustly predictive admissions. No schedules or README ownership changed.

## References

1. A. Bonami, [Etude des coefficients de Fourier des fonctions de Lp(G)](https://doi.org/10.5802/aif.357), Annales de l'Institut Fourier 20(2), 1970.
2. R. O'Donnell, [Analysis of Boolean Functions](https://www.cs.cmu.edu/~odonnell/papers/Analysis-of-Boolean-Functions-by-Ryan-ODonnell.pdf), Chapter 9, (2,q)-hypercontractivity corollary.
3. S. Buss and R. Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Computational Complexity 24 (2015), 533-600.
4. R. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://doi.org/10.1137/10080703X), SICOMP 2013; [author manuscript](https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf).
5. R. Williams, [Non-Uniform ACC Circuit Lower Bounds](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf), JACM 61(1), 2014.
6. C. Murray and R. Williams, [Circuit Lower Bounds for Nondeterministic Quasi-Polytime: An Easy Witness Lemma for NP and NQP](https://eccc.weizmann.ac.il/report/2017/188/), STOC 2018 / SICOMP 2020.
7. R. R. Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025, Theorem 1.1.
8. Y. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://doi.org/10.4230/LIPIcs.CCC.2026.3), CCC 2026.
9. H. Ren and R. Williams, [Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries](https://eccc.weizmann.ac.il/report/2026/118/), rev. July 12, 2026.
10. D. Sibgatullin and R. Williams, [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/), Dec 9, 2026.
11. [New Lower Bounds and Derandomization for ACC, and a Derandomization-centric View on the Algorithmic Method](https://eccc.weizmann.ac.il/report/2022/183/), ECCC TR22-183.
12. N. Pippenger and M. J. Fischer, [Relations Among Complexity Measures](https://doi.org/10.1145/322123.322138), JACM 26(2), 1979.

**Final status: conditional separation criteria and finite scoped proof only. P versus NP remains open.**
