# MPRC-1: Matroid-packed relational coverage for arbitrary-width compact linear queries

December 10, 2026, 23:45 UTC. Circuit-hardness track, iteration 5. **Status:** proved finite calibration and conditional canonical-language and resource-exponent theorems; new sufficient separation contract, not its coverage premise. No priority claim, no independent referee certification, and no resolution of P versus NP.

## 1. Source intake and change of target

Retrieved full sources and inspected the relevant definitions and proof sections: [root README](../../../README.md) (observed blob 62b37582af16b10b83dd38540a8797029419c663), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, identical to the actual [pnp source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), [semantic frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex), [RRCOV](2026-12-10_2145Z_RANK_CALIBRATED_RELATIONAL_COVERAGE.md), [HRC](2026-12-10_2247Z_HYPERCONTRACTIVE_RELATIONAL_COVERAGE.md), [PMR](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [ASL](../../time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md), [RMA](../12_synthesis_audit/2026-12-10_2111Z_ROBUST_SEMANTIC_RANDOMNESS_ADMISSION.md). ASL's existential projection recovers a hard cut predicate even with ghost-state lifting; PMR exactly authenticates a supplied pairing identity; RMA compiles an already gap-sound verifier. None supplies independent compact coverage.

Cross-checked the actual pnp [UWI directive](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [double-wrapper construction](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint note](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI requires a common input defeating the eligible portfolio; double-wrapper's contracting special cases do not establish hereditary general coverage; range avoidance and Levin selection cannot supply free acquisition. AXIOM-LOCAL appears in the actual IHD source; targeted search did not recover a separate standalone document this run. No other track or README changed.

The earlier HRC calibration required bounded width w. We replace width by a linear-matroid packing parameter. This permits dense parities on entire computational blocks while improving the exponent for independent or sparsely dependent query systems. We also test whether a collection of many true dense relations can be mistaken for independent information.

## 2. Charged compact-query model

Fix an integer a>=2 and a fixed PH level k0, independent of address length n. Put L=2^n. Plant the first n truth-table coordinates to zero, and let U=L-n remaining bits vary independently (take n>=2). A code P of total encoded length ell>=1 includes a bounded-fan-in ordinary Boolean coefficient circuit R(q,j), q in {0,1}^{a n}, j in {0,1}^n, and a pair of label predicates on q. In the ordinary class the labels are Boolean circuits; in the existential class they are explicitly encoded existential quantified Boolean circuits; more generally use a fixed k0-block class. All gates, inputs, witness bits, quantified variables, constants and wiring are charged. Any advice is part of the code; none is free. The coefficient circuit may describe dense rows involving all L coordinates. It does not have oracle access to T.

If exactly one label predicate accepts, q answers with that label; otherwise it abstains. Delete planted coordinates from each row. Drop zero rows; for duplicate normalized nonzero rows retain the label of the lex-first answered query giving that row. Thus the addressed set A_P is a set of distinct nonzero vectors in GF(2)^U, with one fixed label per vector, determined by P before T is sampled. The score is defined over these normalized answers, not over arbitrary repeated queries. The compact row description is not an explicit L-bit row; explicit expansion is charged only in the canonical construction below.

Write C=|A_P|. For C>0 define

    K(A_P) = min { k : A_P partitions into k linearly independent sets over GF(2) }
           = max_(empty != S subset A_P) ceil(|S| / rank(S)).

Equality is Edmonds's matroid partition theorem [1]. We use the partition definition in the proof, so the equality is not essential to the probability argument. For C=0 the score is zero and no ratio is needed. K may be large, but is one for every independent family, however large the support of its rows. For simple graph pair parities, independent sets are forests and K is arboricity [2]. A star, matching, path or any forest has K=1.

## 3. MPRC-1A: matroid-packed concentration (unconditional finite lemma)

For a uniform random T extending the planted prefix and a fixed eligible code P, put

    X_v=(-1)^(<v,T> + label_P(v)),    F_P = sum_(v in A_P) X_v.

Each nonzero row has unbiased sign. For any independent row set I the linear map T -> (<v,T>)_(v in I) is surjective, with each fiber of cardinality 2^(U-|I|). Thus these signs are mutually independent uniform signs, even after multiplying by the fixed label signs.

Take a minimum partition A_P=I_1 disjoint-union ... disjoint-union I_K and F_j the partial sum in I_j. Independence between groups is NOT assumed. For real t, generalized Holder and cosh(u)<=exp(u^2/2) imply

    E exp(t F_P)
      <= product_j (E exp(K t F_j))^(1/K)
      <= product_j exp(K t^2 |I_j|/2)
       = exp(K t^2 C/2).

Optimizing the Chernoff bound with t=z/(KC) and applying it to both signs gives

    Pr[|F_P| >= z] <= 2 exp(-z^2/(2 K C)).                 (1)

This applies regardless of row width, linear dependencies between groups, or encoded circuit class. Crucially the exponent is controlled by the size of the independent partition, not the raw total rank alone.

Choose z^2=4 K C (ell+3). For a code of length ell the probability of violating this bound is at most 2 exp(-2(ell+3)) <= 2^(-2ell-5). There are at most 2^ell codes of exactly ell bits. Sum over 1<=ell<=L, or even all positive lengths, to bound the union probability by 1/32. A calibrated table therefore exists simultaneously for every eligible code of length <=L:

    F_P^2 <= 4 K C (ell+3).                               (2)

For relative error eta<1/2 on normalized answered rows, let delta=1-2 eta. Since F_P=delta C, we conclude

    delta^2 C/K <= 4(ell+3).                              (3)

No restriction on the width of a row beyond the addressable U-dimensional ambient space. This is the new finite calibration inequality. It is a description-length lower bound for this selected table and code model, not an unrestricted time bound.

We can jointly calibrate (2), the exact-rank inequality rank(A_P)<=ell+2 ceil(log2(ell+1))+4 for fully correct codes (earlier RRCOV counting), and HRC's global bounded-width inequality for each of any fixed finite number of selected widths if their respective failure probabilities are rescaled sufficiently. No claim that the previously selected HRC table already obeys the new condition; define a new canonical table.

## 4. Canonical selection and conditional circuit complexity

Define H_{a,k0}^{pack} to be the lex-first table satisfying (2), for all eligible complete codes with ell<=L. The explicit candidate table is a string of length L, with unary length padding 1^L. There is no oracle in the definition. For fixed a and k0, the calibration is a fixed PH predicate on this expanded scale:

- Guess a code of length <=L and an alleged partition of its normalized answered rows into K' independent classes, with 1<=K'<=C. For all 2^(a n)=L^a queries, evaluate the label predicates with the corresponding fixed-level PH oracle and the ordinary coefficient circuit at each of L coordinates; charge the resulting polynomial in L time, wire parsing, row generation, sorting and deduplication. The lex-first normalized representative is chosen before looking at its truth value.
- Verify the proposed partition covers exactly these rows, and check linear independence of each part by explicit GF(2) elimination. Compute F_P and C as integers, and check F_P^2>4 K' C (ell+3). The partition encoding and arithmetic take polynomial(L) space and time. A violating partition exists iff the minimal K violates (2); no exponential subset search or minimum-partition oracle is needed.
- Absence of a bad code/partition, feasibility of a table extending a prefix, and lex minimality add only fixed blocks. Quantifier count is independent of n and of the source clock. No approximate real-number tests are used.

Under P=NP for k0=0, all expanded-scale predicates above are polynomial in L with fixed (possibly large) exponents, so L sequential prefix-selection calls construct the canonical table in 2^{O(n)} ordinary deterministic time. Its address language H_{a,0}^{pack} is in E.

Under NP=coNP for k0=1, PH=NP. Guess the whole table T and the witness that it is the unique lex-first valid table, then inspect the requested bit. Each polarity gives an ordinary nondeterministic 2^{O(n)} verifier, so H_{a,1}^{pack} is in NE intersect coNE. Do not claim deterministic E under this weaker assumption.

Take singleton queries v=e_j, rank C, K=1. A total exact predictor requires ell >= (L-n)/4-3 unless it is already longer than L. Such a predictor can be formed from a circuit computing the table and its Boolean complement, with the simple singleton coefficient map; standard gate-list encoding costs O((s+poly(n)) log(s+poly(n)+2)). Consequently H_{a,0}^{pack} has ordinary gate complexity Omega(2^n/n) at every sufficiently large n, conditional membership in E as above. The canonical existential-class language likewise excludes small existential label-pair encodings. For one-sided existential circuits, use the label 1 only on accepted addresses; constant all-singleton predictions and (2) force the table to have (1/2+o(1)) fraction ones and zeros, so an exact one-sided circuit computing either polarity also requires Omega(2^n/n) gates counting its total quantified inputs. All these bounds are nonuniform; no across-length uniform circuit construction is assumed.

## 5. New sufficient separation contracts and compact-source exponent transfer

MPRC-P (open): for H_{a,0}^{pack}, one fixed PH compact prediction scheme with a uniform polynomial-time coefficient circuit generator (or polynomial-size circuits and explicitly charged advice) has, along an infinite increasing sequence of n,

    delta_n^2 C_n / K_n = n^{omega(1)}.                    (4)

Label predicates use fixed blocks, all guessed data and branch time polynomial in compact address length n. Under P=NP they become ordinary deterministic polynomial-time predicates and hence polynomial-size circuits. Their complete encoding, the row generator and all advice have length n^{O(1)}. Equation (3) contradicts (4). Thus MPRC-P implies P!=NP.

MPRC-N (open): the same contract for H_{a,1}^{pack}. Under NP=coNP each fixed PH label predicate has an existential circuit presentation via its ordinary NP witness checker, with complete length n^{O(1)}. Using the pair-of-labels normalization preserves abstention exactly. The same contradiction gives NP!=coNP and therefore P!=NP. The coefficient circuit is ordinary and its description is charged; no free oracle or nonuniform advice. The condition is on one specified table, not existence of some table with easy correlations.

In particular it suffices to certify superpolynomially many independent dense parities with inverse-polynomial advantage. Unlike fixed-width HRC, the rows may each have width Theta(L). Unlike exact RRCOV, they need not all be correct, and the condition also works on a union of overlapping independent families. These are different canonical targets, not a claim of strict logical weakening of FCIC or RIDC.

For the IHD original-length scale, put N0=2^{A n}, with fixed sufficiently large integer A; embed an n-bit address w at a compact source length N(w)=2^(A n)+int(w)2^((A-1)n). All encoded lengths are within factor 2 of N0. Under P=NP, the fixed E canonical language is embedded in a fixed mixed D_3 prefix by simulating a machine computing its complement, after parsing the explicit unary input and decoding w. The scan takes O(N polylog N), the E computation takes 2^{r n} for a fixed r, and A is chosen so r<2A, including fixed-machine simulation overhead. Under NP=coNP only the co-source C_3 embedding is warranted: its encoded nondeterministic machine recognizes the complement in NE, hence C_3 accepts iff that machine has no accepting branch. The same padding makes all native paths fit the N^2 clock. A deterministic D_3 embedding is not inferred from NE intersect coNE membership. A relational query may concern different lengths within the common scale, not a single source input; its semantics must actually be proved.

Suppose a fixed two-block label admission has charged branch time, certificate and compact descriptor sizes bounded by N0^{beta+o(1)}, including source access (no scan of an explicitly supplied N-bit source allowed in this compact predicate). Choose fixed positive rational caps after fixing c or gamma. Under P=NP, a model-matched quasilinear Cook-Levin reduction twice yields deterministic time N0^{c^2 beta+o(1)}. Under NP=coNP, collapse of the co-nondeterministic inner test using a fixed unary-clock verifier retains the outer guess, taking N0^{gamma beta+o(1)}. Circuitize ordinary multitape deterministic checkers using Pippenger-Fischer O(t log t), encode all witnesses and gate lists, and include a coefficient generator encoding of size at most N0^{beta_R+o(1)}. The complete description exponent on the N0 scale is u=max(c^2 beta,beta_R) in the deterministic case or u=max(gamma beta,beta_R) in the existential case. For one-block deterministic-verifier labels under P=NP use u=max(c beta,beta_R). These bounds concern fixed exponents; a family of different verifiers with growing PH level or exponent is not one uniform scheme.

If C>=2^{rho n}, K<=2^{lambda n}, delta>=2^{-tau n} along an infinite sequence, (3) forces

    rho <= lambda + 2 tau + A u.                          (5)

Thus a strict violation is excluded conditionally. For independent rows, fixed positive advantage and negligible coefficient encoding exponent, this gives the sharper threshold A c^2 beta < rho (or A gamma beta < rho for the co-source), compared with 2 A c^2 beta < rho for HRC's unrestricted pair graphs. More generally K=2^{lambda n} consumes lambda of the available exponent. Width alone does not consume a factor here. If coefficients require time to compute, their circuitization and bit lengths are included in beta_R. On explicit-source inputs a scan contributes the floor 1 before the appropriate slowdown. At fixed d=3 choose a fixed rational beta>0 with the strict margin; never treat beta=o(1) as an executable clock. The IHD/FCIC exact history soundness test remains unchanged and is not supplied by approximate relational prediction.

**Factor pushing an algorithm into a forbidden region:** (5) is a conditional lower bound on the encoded size of compact label/row circuits for the stated canonical source and predictor class. Under a fixed collapse and the stated compilation it excludes the corresponding charged admission exponent. This is not a resource crossing for arbitrary SAT algorithms. The independent relation density C/K contributes a quantifiable factor; without (4) or a source-matched mandatory recovery theorem no crossing for unrestricted decision follows.

## 6. Hostile controls and attempted semantic contraction

(a) Dense rows can be free of independent information. Fix r<=n unplanted coordinates, store their r actual bits in a code, and answer every nonzero linear form on them exactly. There are C=2^r-1 distinct rows (compact r-bit masks padded to a n bits), total rank r and K>=ceil(C/r). In fact K=ceil(C/r) by the matroid density criterion since a rank-s subspace contains at most 2^s-1 nonzero vectors and (2^s-1)/s increases with s. Both coefficient and label circuits are polynomial in n with r hardwired bits. Hence superpolynomial C alone for arbitrary-width queries is compatible with an arbitrarily hard table; C/K<=r. Also a uniformly random table satisfies all of a fixed all-zero labeling of these forms with probability 2^-r. This explains why a tail exponential in C without a dependency correction cannot hold.

(b) Total rank alone cannot replace K in global accuracy. Combine all nonzero vectors in a small r-dimensional subspace with m distinct independent vectors outside it, m much smaller than 2^r. Correctly predicting the low-dimensional part creates high global accuracy while the m extra independent predictions may be entirely wrong. The global score is governed by the dense subgroup. The independent partition parameter measures the maximum subset density, not C/rank(A_P).

(c) Full exact matching relations do not imply broad unary recovery. For a separate table indexed by (x,b), x in {0,1}^{n-1}, set T(x,0)=T(x,1)=Z_x for independent uniform Z_x. The uniform exact predictor labels all pair relations {(x,0),(x,1)} zero, giving C=2^{n-1}, K=1. For each fixed unary predictor with C' answered bits, its signed score is sum_x a_x (-1)^Z_x with a_x in {-2,-1,0,1,2} and sum a_x^2<=2 C'. Hoeffding gives Pr(|F|>=z)<=2 exp(-z^2/(4C')). Union bound using z^2=8 C'(ell+3) calibrates unary scores for every code length ell<=L with probability at least 31/32. Thus some tables with a uniformly simple perfect matching of true parities have only polynomial unary coverage for polynomial-description predictors with inverse-polynomial advantage. The lex-first such paired table can be selected on the expanded scale under the respective collapse, but is NOT H_{a,k0}^{pack}. This proves a model distinction, not separation. It explains why a relational certificate may reveal no individual value and still carry exponentially many independent constraints.

(d) An invertible linear transform of the entire table, such as all prefix parities, is an independent row family and is covered by K=1. If one proposes a compact prefix-parity decoder for the calibrated table, (3) applies even though the rows are dense. This is a specific factor pushing compact decoding size up; it does not strengthen the earlier systematic input-probe lower bound (B+1)(q+1)>=N/4, which pertains to arbitrary explicit source bits in a different model.

(e) Attempted PMR/ITRA/ASL composition: the integer pairing identity can authenticate cancellation of specified occurrences without materializing values; it does not certify a parity of a lex-first hard table merely from existence of some feasible table. ASL's existential projection can force a hard native-cut bit predicate, so adding ghost state is not a universal index contraction. One would need a source-bound proof that a set of parity rows is correct for the actual lex-minimal table, together with (4); an arbitrary table's own circuit for the rows, or a supplied dense row map whose coefficients secretly depend on the unknown T, is circular. The example (a) also falsifies using the sheer count of generated monomials as the number of independent semantic facts. No proof of retained epsilon on the co-source has emerged. **Challenge to completing the proof:** construct independent source-bound parity admissions on the actual canonical selector, or an independent subcritical exact semantic certificate scheme on every relevant eventual accepting prefix. Existence of a low-rank or sparse algebraic format is not sufficient.

## 7. Mandatory Williams audit and resource ledger

1. Alternation trading: in the ordinary model covered by Williams/Buss-Williams, explicit bit-length M SAT cannot have simultaneous deterministic time M^{c+o(1)} and space M^{o(1)} for fixed c<2cos(pi/7), about 1.80194 [3]. Buss-Williams Theorem 1.1/5.5 is a ceiling of the specified R0-R2 rules, not a general impossibility of proving stronger bounds. For 1<c<2, fixed 0<s<1 with c+s<2 use the exact achievable-triple master test (journal manuscript Sections 7-9, Lemmas 7.12-7.14, 7.23, Theorem 9.18): seed (1,c+s-1,1), R_i=c(c+l_i s)nu_i/(c+s), max-composition mu'=max(mu1,R1 mu2), 1/nu'=1/((c+s)mu1)+1/(R1 nu2), l'=l2+1, with the specified subsumption/weakening closure. Direct B-composition requires R1 mu2>=mu1; the max variant handles the other regime through weakening the second triple's mu. ABE closure has a refutation iff there is an achievable triple with R<1 and c mu s<1 in its stated regime. These are exact positive-space criteria, not a guessed differentiable curve. The IHD endpoint result 29/50<7/12 concerns a local rule-framework bracket, not the global derivative or a general computational lower bound. No same-run SAT time/space pair is implied by (3). Plugging space from a distinct simulation into a hypothetical fast SAT algorithm is invalid. For example c=2 and s=0.1 do not enter the known R0-R2 subpolynomial-space region even if the indexing theorem is correct.

2. Algorithm-to-circuit lower bounds [4,5]: general Circuit-SAT, v input variables, v^k gates for every fixed k, an ordinary (co-)nondeterministic saving by a superpolynomial factor over 2^v poly(v^k) implies NEXP not subset P/poly (Williams Thm 1.1 in author manuscript). The stronger time O(2^{(1-delta)v} poly(m)) on all m-gate circuits, fixed delta>0, implies some E^NP language lacks 2^{epsilon v} circuits for some epsilon>0 (Thm 1.2; not an unconditional E bound or a claim at every length). Under P=NP the generic Tseitin encoding is O(m log m) bits and solving it costs (m log m)^{O(1)}, satisfying these algorithm hypotheses, but P=NP does not imply NEXP subset P/poly. For ACC of fixed depth and fixed modulus, faster SAT algorithms plus the easy-witness framework yield NEXP not subset ACC (indeed stronger nonuniform sizes in [5]); they do not provide the needed fast algorithm for unrestricted coefficient or label circuits here. Murray-Williams [6] assumes ONE fixed k bounding circuits for all NP languages to get n^{O(k^3)} witness circuits. P=NP gives per-language exponents, not that premise. No mandatory compact index or high independent relation coverage follows. Newer ACC results do not give unrestricted circuit bounds. Ren-Williams [7], rev July 12, 2026, obtains near-maximal 2^n/n hardness in E with promise-MA queries and one bit of advice; these extra resources and the length quantifiers cannot be discarded. The latest December 9, 2026 fine-grained P-completeness preprint [10] concerns quasilinear RAM reductions and explicit model distinctions, not uniform subcritical acquisition for this source.

3. Williams STOC 2025 [8]: for t(M)>=M, deterministic multitape TIME(t) is contained in SPACE(O(sqrt(t log t))), using implicit Tree Evaluation. Shalunov CCC 2026 [9], Thm 2, evaluates a size s circuit in space O(sqrt(s log s)); Thms 7 and 9 record ordinary multitape circuit evaluation O(s log^2 s) time and time-t machine circuit size O(t log t), respectively. These are useful structural simulations, not a simultaneous square-root time or circuit-size upper bound. For compact input scale n with label clock t=N0^{u+o(1)}, space-only simulation gives N0^{u/2+o(1)} work space, but may take exponential in that space; it cannot replace u by u/2 in (5). For an index of description B and lookup Q on compact sources, circuitization hardwires all B bits and simulates time O(B+Q+poly(n)) with polylog overhead; conversely evaluating a supplied s-gate circuit uses the quasilinear-time evaluator and gate encoding. Exponent equivalence persists, and separate space savings do not reduce code size.

4. Charged accounting: expanded selection enumerates polynomial(L) queries and row bits for fixed a; under collapse its total time is L^{O(1)}, with no bound independent of a,k0 or collapse exponent. This construction cannot be assigned a free compact certificate. Candidate circuits may be found nonuniformly by hindsight for counting, but actual admission is a fixed predicate on a compact address plus all quantified bits. Information transfer: each independent parity supplies one independent binary condition only on the finite random-table experiment; the actual source has compact description and need not transmit that many independent raw bits. A systematic prefix-parity query lower bound or cut-rank CM inequality needs its own input access and recovery hypotheses. Circuit moves, peak space and cumulative memory of actual sequential compilation are charged (a conservative same-run peak S<=T and bit-CM<=O(T^2), not lower bounds); no physical or energy premise. No time-space lower bound on unrestricted SAT follows from (5). Combining (5) with BW requires a separate same-input-length simultaneous SAT implementation transfer, absent here. A fixed number of retained contraction stages could cross (5) if it provided (4), all constants uniform in the source clock and all decoding charged; the missing stage theorem is not implied by independent partitioning, which is an expanded-scale computation.

5. Relativization/algebrization: finite counting and Holder concentration are combinatorial and do not furnish a nonrelativizing proof. Canonical selection uses actual ordinary Boolean circuit syntax, but this alone does not establish any barrier bypass. Explicit oracle-gate or algebraic-query costs would require a new model-matched compilation. No ETH/SETH, random-oracle assumptions, cryptographic hardness or unsupported fixed-level collapse are used.

## 8. Finite reproducible checks

The following checker was executed using all subsets of the seven nonzero vectors in GF(2)^3, every signed partial predictor, and four moment-generating parameters. It compares the minimum independent partition found by exhaustive backtracking with the maximum subset-density formula, checks orthogonality, and checks the numerical mgf inequality. Numerical tests are sanity checks; (1)-(3) are exact analytical proofs.

```javascript
function parity(x){let p=0;while(x){p^=1;x&=x-1;}return p;}
function rank(rows){let b=[0,0,0],r=0;for(let x of rows){for(let i=2;i>=0&&x;i--){if((x>>i)&1){if(b[i])x^=b[i];else{b[i]=x;r++;break;}}}}return r;}
function partition(rows,k){let groups=Array.from({length:k},()=>[]);function rec(i){if(i===rows.length)return true;for(let j=0;j<k;j++){let g=groups[j],empty=g.length===0;g.push(rows[i]);if(rank(g)===g.length&&rec(i+1))return true;g.pop();if(empty)break;}return false;}return rec(0);}
let densityChecks=0,signedChecks=0,mgfChecks=0,discrepancies=0,maxRatio=0;
const kval=[];
for(let mask=0;mask<128;mask++){
 let a=Array.from({length:7},(_,i)=>i+1).filter((_,i)=>(mask>>i)&1);let k=0;
 for(let sub=mask;sub;sub=(sub-1)&mask){let b=Array.from({length:7},(_,i)=>i+1).filter((_,i)=>(sub>>i)&1);k=Math.max(k,Math.ceil(b.length/rank(b)));}
 kval[mask]=k;let found=0;if(a.length){for(found=1;found<=a.length;found++)if(partition(a,found))break;}
 if(k!==found)discrepancies++;densityChecks++;
}
for(let code=0;code<3**7;code++){
 let v=code,rows=[],mask=0;for(let i=0;i<7;i++){let z=v%3;v=Math.floor(v/3);if(z){rows.push([i+1,z===1?1:-1]);mask|=1<<i;}}
 const C=rows.length,k=kval[mask];let scores=Array.from({length:8},(_,x)=>rows.reduce((s,[a,b])=>s+b*(parity(a&x)?-1:1),0));signedChecks++;
 if(scores.reduce((s,z)=>s+z,0)!==0||scores.reduce((s,z)=>s+z*z,0)!==8*C)discrepancies++;
 for(let t of [0.125,0.25,0.5,1]){let mgf=scores.reduce((s,z)=>s+Math.exp(t*z),0)/8,upper=Math.exp(k*t*t*C/2);maxRatio=Math.max(maxRatio,mgf/upper);if(mgf>upper+1e-10)discrepancies++;mgfChecks++;}
}
console.log({densityChecks,signedChecks,mgfChecks,discrepancies,maxRatio});
```

Executed result: 128 density/partition comparisons, 2,187 signed predictor orthogonality cases, 8,748 mgf inequalities, zero discrepancies, maximum mgf/upper ratio 1 (empty case included). This is not an implementation of the canonical PH selector or proof of coverage.

## 9. Handoff and next experiment

MPRC-1 generalizes HRC from fixed-width monomials to arbitrary-width linear rows with polynomially addressable query domains and controlled matroid density. It sharpens the description exponent for forests and other independent row families and shows a precise distinction between unary and relational coverage. The new canonical source is selected with all dependencies charged; ordinary E membership is conditional on P=NP, co-source NE/intersect/coNE membership on NP=coNP. The concrete next experiment is to use PMR's incidence-level pairing or ITRA's factor network to authenticate dense prefix or block-difference rows of the **actual canonical selector**, without constructing its entire truth table; independently prove that the admitted rows have delta^2 C/K superpolynomial and that their coefficient map and labels have a fixed compact PH verifier. Test the all-forms-on-r-coordinates counterexample before claiming progress. If the required row membership or label certification instead incurs expanded-scale cost, record it as the missing transfer. The existing exact IHD/FCIC/RIDC and SACL contracts remain open. Root README is reserved for synthesis.

## References

1. J. Edmonds, [Minimum partition of a matroid into independent subsets](https://doi.org/10.6028/jres.069B.004), 1965, Theorem 1.
2. C. St. J. A. Nash-Williams, [Decomposition of finite graphs into forests](https://doi.org/10.1112/jlms/s1-39.1.12), 1964.
3. S. R. Buss and R. Williams, [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf), Computational Complexity 24 (2015), 533-600.
4. R. Williams, [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf), author manuscript, SICOMP 2013, DOI 10.1137/10080703X.
5. R. Williams, [Non-Uniform ACC Circuit Lower Bounds](https://people.csail.mit.edu/rrw/acc-lbs-journal-final.pdf), JACM 61(1), 2014.
6. C. Murray and R. Williams, [Circuit Lower Bounds for Nondeterministic Quasi-Polytime: An Easy Witness Lemma for NP and NQP](https://eccc.weizmann.ac.il/report/2017/188/), STOC 2018 / SICOMP 2020.
7. H. Ren and R. Williams, [Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries](https://eccc.weizmann.ac.il/report/2026/118/), rev July 12, 2026.
8. R. R. Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025.
9. Y. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html), CCC 2026.
10. D. Sibgatullin and R. Williams, [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/), December 9, 2026.
11. N. Pippenger and M. J. Fischer, [Relations Among Complexity Measures](https://doi.org/10.1145/322123.322138), JACM 26(2), 1979.

**Final status:** conditional separation criteria and scoped combinatorial and circuit-size bounds. P versus NP remains open. No general source-matched contraction or mandatory recovery proved.
