# RIDC-8 / AMFA-1: affine-marginal flow admission with fully charged arbitrary integer weights

December 11, 2026 UTC (December 10 Pacific). **Status:** proved scoped exact semantic refutation checker, improved arbitrary-weight bit-cost upper bound, and an all-order representation separation. Conditional deterministic-source separation only; the analogous co-source coverage exclusion is unconditional. P versus NP remains open. No claim of priority or independent formal certification.

## 1. Intake and target

Retrieved root README (observed blob a28239c867d432a8e974206fc2e2c8dd3e55bdff), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) 83d9ab875edd908e57046cff034268d967fc4842, identical to actual [pnp IHD](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex); [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) 9adda406d3e199c095258ccfcbb69630498dfd5f; and [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) 5ca88c6ea5ae1b86ac5105be2a741a54d194249f. Relevant exact sections of the manuscripts were reviewed, not independently certified in full. In particular the local source-binding proof, fixed-prefix enumeration and systematic parity model were checked.

Read actual [SAGA](2026-12-11_0028Z_RIDC_SIGNED_AFFINE_GRAM_ADMISSION.md) cd3f7105971afd0600590bce418f5285e8156b88, [NFA](../11_admission_shortcut/2026-12-11_005631Z_NONNEGATIVE_FLOW_ADMISSION.md), [ITRA](../12_synthesis_audit/2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md) cf87d17c6a786296108fdffcea520d2a858c8756, [PRMA](../11_admission_shortcut/2026-12-10_2252Z_PARITY_RANKED_MODULAR_ADMISSION.md) 9d6149a233bac52c445d1eaf184b4f6799d16119, [PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [PMR](../../time_indexing_agents/06_proof_integration/2026-12-10_2110Z_paired_monomial_refutation.md), [ADRA](../12_synthesis_audit/2026-12-11_0002Z_AFFINE_DUAL_RANK_ADMISSION.md), [SASI](../../time_indexing_agents/06_proof_integration/2026-12-11_0058Z_simultaneous_affine_signature_interpolation.md), and [STMA](../12_synthesis_audit/2026-12-11_010848Z_SIMULTANEOUS_TRANSLATED_MERLIN_ADMISSION.md) relevant source passages. NFA supplies a nonnegative-flow soundness argument in a common-order matrix-chain format; ITRA supplies signed rank admission with joint treewidth; SAGA supplies exact integer affine Gram authentication for full deterministic histories. The new format combines affine marginalization and certified squares with NFA, not a free conversion between their formats. SASI's witness signatures and STMA's statistical gap require their own coverage premises.

Cross-read actual pnp [UWI](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). None supplies the required common-source or hereditary semantic coverage. AXIOM-LOCAL is used in its IHD source-binding role only, not as a separately verified general contraction theorem.

## 2. Affine marginal identity

Work over binary addresses; equations over GF(2), all weights and sums over integers. A signed affine sum is f(x)=sum_j w_j [M_j x=b_j] with explicit signed binary w_j. If variables are split into retained x and eliminated y, then for a single affine system

    sum_y [A x+B y=b] = 2^(dim(y)-rank B) [C x=e].

Here the rows defining Cx=e are obtained by eliminating the y-columns: apply invertible row operations to [B|A|b] until its zero-B rows are separated. Those rows are precisely the consistency constraints on x. Whenever consistent, the solutions for y form a coset of ker B, with the stated cardinality; otherwise there are none. Inconsistent projected systems are allowed. This proves closure under marginalization with no increase in term count, only a polylogarithmic shift in weight length when address length is O_d(log N). Intersections and affine substitutions are also closed without term growth for each individual term. Products expand distributively.

Unlike ordered matrix chains, arbitrary dense affine constraints can couple all variable fields. No common address ordering or joint tree decomposition is needed. This is an exact identity, not randomized polynomial identity testing or a canonical field extension.

## 3. Exact source-bound square-flow refutations

Fix constant clause-width cap k, polynomial rank cap R, and polynomially many virtual source clauses, with all binary addresses of length m=O_{d,k}(log N). Adopt PRMA's canonical rank-clause label v and support address e: either an original clause ID or two parent labels p(e),q(e) with pivot. K0(v,e), K1(v,e) are disjoint authentic Boolean predicates for a legal axiom or legal resolution support with both parent ranks strictly lower. Invalid labels and support codes have zero kernels. The designated g is (R,empty clause).

**Kernel hypothesis:** the trusted verifier produces disjoint affine-flat partitions for the true sets of K0,K1 using polylog(N) terms and bit-time. This holds for PRMA's local-coordinate gate-CNF construction for D_d with fixed k: each finite template enumerates a constant number of wire/sign/slot choices. Equality/copy constraints are affine; strict unsigned comparison splits into O(m) cases by the most significant unequal bit (equal higher bits, specified unequal pair); +/-1 splits into O(m) cases by trailing carry. Known numeric interval and prefix-input comparisons have the same decomposition. A constant number of these tests can be jointly refined by intersecting the corresponding flats. For resolution enumerate actual lengths, pivot positions and the monotone merge pattern of the remaining sorted literals; k is fixed so the number of patterns is constant. Use disjoint canonical cases (unique pivot position, order, merge pattern, first differing bit and carry). Each accepted case is an affine flat. Constant gate types and initial/terminal exceptions are handled by the finite tags. Do not assume a similar compiler for an arbitrary program computing source clause IDs. For a co-source with fixed-width local templates the same kernel property holds, but the bounded proof-width coverage does not follow.

Guess signed affine sums j(v,e) and h_1(v),...,h_4(v). Define J=j^2 and L=sum_{a=1}^4 h_a^2, nonnegative pointwise even for malicious coefficients. Define

    T=sum_(v,e) J(v,e), C=2T+1,
    S(v)=sum_e J(v,e),
    D(v)=sum_(z,e) J(z,e) K1(z,e) ([p(e)=v]+[q(e)=v]).

Check exactly
    T-sum_(v,e) J(v,e)(K0+K1)(v,e)=0,                       (A)
    C S(v)-D(v)-[v=g]-L(v)=0 for all v.                     (B)

For (A), the left side is a sum of nonnegative J on invalid supports, hence all positive support weights are legal. For (B), S(g)>0. If a support with positive J uses a parent w, D(w)>0, so S(w)>0 by nonnegative L. For any node v with S(v)>0, some legal support has positive J. By induction on its nonnegative rank, either it is an actual source axiom or both lower-rank parents are entailed by the actual source. Thus every positive-supply clause is entailed, including g. This is exact soundness for every guessed packet, not merely for an honest approximate representation.

**Finite completeness within the rank/width caps:** take any ranked resolution proof, choose one legal support per used node, set j=1 on these pairs and zero elsewhere. Then S is the used-node indicator and D is the count of parent uses, so D(v)+[v=g]<=2T+1 for a used node and is zero on unused nodes. Choose L=C S-D-[v=g]>=0. Lagrange's four-square theorem gives four integer functions h_a pointwise, represented by finite affine point indicators. This uses the theorem only for existence; no efficient construction or factoring algorithm is assumed. The required bit length of each h_a value is O(log(T+1)) in this explicit unit-weight proof, but the number of terms may be large. No small packet follows. For the Horn chain of NFA, every used node other than the root is a parent once; use C as defined above, L=(C-1)S. Write the nonnegative constant C-1 as four squares and take h_a to be those constants times the affine-union node indicator. The selected support and node sets are polylogarithmic disjoint affine partitions (equality, tags, interval and +/-1), so this gives an unconditional polylogarithmic packet for that structured source. This is not a proof of general coverage.

PRMA's functional circuit for the actual D_d uses O(H(N+H)) gates and a width-three Tseitin encoding with an additional negative output unit; it is UNSAT iff D_d accepts. The standard forward gate-value derivation yields a finite width-three resolution refutation of O(H(N+H)) lines on each accepting source. We authenticate the actual clauses via the above local compiler, without materializing this virtual circuit. Finite proof existence does not imply a short AMFA packet. On the complementary C_d, the source is instead the accepting-branch tableau, UNSAT iff all branches fail. One rejecting branch proves nothing; width-three resolution completeness is not transferred from the functional case.

## 4. Improved arbitrary-weight time accounting (AMFA-2)

Let B be total explicit packet bits, including delimiters, matrices, integer coefficients, and any supplied data. Write \tilde O for factors polynomial in log(N+2), with fixed d,k and fixed rational clock exponents. The compact source generator and metadata cost polylog N. Let K<=B be the total number of affine terms in all five lists, and let l_i be the encoded bit length of weight i, so sum_i l_i<=B. We prove a uniform deterministic checker in

    T_check = \tilde O((B+1)^4), peak work space = \tilde O(B+1)

even with arbitrary signed binary coefficient lengths. This also improves the previous conservative sixth-power SAGA bound for degree-two residuals with a fixed number of fields.

For (A), expand j^2 as ordered pairs of independent term indices, intersect with each trusted kernel flat and count by Gaussian elimination. For S,D,L use the same pair expansions followed by the affine marginal identity of Section 2; to form the demand use the appropriate parent label as retained coordinates (two distinct projections, counting both parent slots). Each produces at most K^2 polylog(N) affine terms with weights that are products of two input weights times powers of two. Do not materialize these lists. Define E=D+[v=g]+L. Check (B) by the nonnegative integer norm

    Z=C^2 <S,S>-2C<S,E>+<E,E>,
    <f,g>=sum_v f(v)g(v).

Each inner product is a four-way term enumeration with polylogarithmically many kernel cases. An individual term is an integer product of at most four original weights (allowing repeated indices), shifted by a number of bits O(m) and multiplied by a sign. Count projections and intersections via Gaussian elimination. Crucially compute C, C^2 and the three scalar contractions separately, and multiply by C only after summation: do not multiply each enumerated term by a potentially long common coefficient.

**Bit-cost accounting:** schoolbook multiplication of at most four independent weights takes O(sum_{u<v}(l_{i_u}+1)(l_{i_v}+1)) bit operations, plus linear copying; multiplying successive partial products has bit length bounded by the sum of the constituent lengths. Summing this cost across K^4 tuples is O(K^2(B+K)^2) <= O((B+1)^4), including diagonal tuples because the loops are independent. The total encoded bit length of all summands is O(K^3(B+K)+K^4 m) times polylog factors, hence \tilde O((B+1)^4). Use a binary-counter stack of partial sums: merge two adjacent equal-count blocks when they become available, each with bit length at most the maximum input term length in the block plus log(block size)+O(1). At each level the total addition work is at most linear in total original summand bit lengths plus the number of summands times O(log K); there are O(log(K+2)+log log N) levels. This avoids charging a large global accumulator per tiny summand. A sequential stack on a fixed number of tapes supports push/pop of delimited partial sums with bit cost linear in the affected block lengths; arithmetic uses ordinary work tapes. The stack depth is logarithmic and each integer is O(B+log N) bits. Four nested sequential list scans with current records retained and deep scans reset cost O(K^3 B) plus logarithmic factors. There is no random-access oracle. Finally C and the scalar contractions have O(B+log N) bits and can be multiplied in O((B+log N)^2) time. These arguments also cover B=0 or fixed tiny B by adding one and charging metadata. All loops are hard-clockable with fixed rational slack. For SAGA's fixed-degree-at-most-two local residuals, the same four independent-index expansion and stack remove the earlier weight-size penalty, provided all fixed constants are polylog-bit or factored out as above. No lower bound or optimality claim for the fourth power.

The same implementation has occupied-work-bit cumulative memory at most \tilde O((B+1)^5) (if the original input is resident instead of read-only, charge that separately); source parsing takes \tilde O(N) time with polylog scratch. A supplied read-only certificate or a copied packet is charged to B, and the bound also allows resident B bits. If a B-bit copy remains resident for R steps, its cumulative contribution is BR in the footprint convention. Standard oblivious multitape simulation yields bounded-fan-in verifier circuits of size O(t log t) for actual time t, not a circuit lower bound. Certificate construction is not included in deterministic checking: it is an existential guess for admission.

## 5. Diagonal consequence and robust indexing review

Assume P=NP with fixed ordinary multitape SAT exponent c. For a fixed integer d>=3 choose a positive rational b after fixing c, with 4cb<d-1. Guess a packet of length <=N^b on the binary descriptor (N,i), run the exact checker under a clock N^(4b+slack), and apply the quasilinear bounded nondeterministic computation-to-SAT reduction (Schnorr/Cook, as in IHD). For each fixed d,b and sufficiently small fixed slack, the compact query length is N^(4b+o(1)); explicit prefix parsing is done once outside. The sound admission time is

    N^(max(1,4cb)+o(1)).

If the compiler uses arbitrary fixed larger k or nonlocal source generation, include its true cost; this bound is for the stated polylog kernel case. On the own fixed prefix i* of this uniform admission machine, D_d negates its decision below N^(d-1), so at every sufficiently large N D_d accepts and the admission machine rejects. Thus these packets are absent on that very prefix under P=NP.

**AMFA-FCIC:** if for D_3 every eventually accepting fixed prefix admits such packets of N^o(1) bits infinitely often, with one fixed uniform format (k=3 and fixed rank exponent sufficient for the forward proof), then P!=NP. Choose fixed rational b<1/(2c), not a varying subpolynomial clock. General IDC-type retained coverage with b=g(d)=o(d) on an unbounded set of fixed d also suffices if format generation is uniform and no hidden exponent grows with d; choose d after c. A finite retained-epsilon contraction must bound the actual total B and source costs, not only the number of terms. Compared to generic two-block IHD's c^2 max(b,q), the fourth-power single-slowdown threshold is better for c>4 at equal exponent b=q; it concerns a different certificate class, not a faster checker for all general indices. Previous arbitrary-weight SAGA sufficient threshold 6cb<d-1 becomes 4cb<d-1 for the specified quadratic affine checks.

For PACD C_d the guess and deterministic check is already a nondeterministic admission with exponent max(1,4b), so 4b<d-1 yields an unconditional missed accepting prefix. Thus universal subpolynomial coverage of this one-block co-source scheme is already false; the remaining NP=coNP route must derive a subcritical scheme from collapse or use genuine two-block semantic admission, not postulate an unconditionally impossible coverage theorem.

**Recheck RIDC-1:** partition the address bits into chunks of length ceil(log2(m+1)); r is the corresponding power of two, k0=ceil(m/chunk), total individual-degree extension degree D<=k0(r-1). Choose a prime p>=8(D+1) and <=16(D+1) up to rounding (Bertrand). A received field evaluator with agreement >=31/32 has expected errors <=(p-1)/32 on the nonzero positions of a uniformly random line a+tv, since each such point is uniform. By Markov the probability of > (p-1)/4 errors is <=1/8. Reed-Solomon unique correction is valid since D<= (p-1)/8 and 2e+D<p-1. Deterministic Berlekamp-Welch solving linear equations and polynomial division over the explicit prime field gives a polynomial(p,k0,log p) decoder; invalid or ambiguous outcomes can return a fixed default. Independent directions and majority/plurality with R=O(k0 log p) make failure <p^(-k0) at each address, with sufficiently large constant. Union bound yields one list of directions of O((k0 log p)^2) bits correct at every address simultaneously. Charge it to the guessed index, and charge all B copies, decoder time Q, field and address work: Q' <= (B+Q+1)polylog N for fixed d, B'<=B+polylog N. Authentication then checks the exact reconstructed history against the initial, transition and final acceptance conditions, even for a forged correction table. This re-proves the transfer, not existence of G. For smaller agreement or weak binary advantage use the prior LAL/HSC results only with their own larger field and decoding hypotheses; no claim they imply affine sums. In particular decoding an arbitrary small circuit does not produce a small affine packet. AMFA bypasses canonical arithmetization for a particular semantic representation and leaves that coverage independent.

## 6. All-order representation separation

There are affine indicators on 2r bits described by O(r^2) bits that require 2^(r-O(sqrt r)) width in every read-once matrix-chain order over any field. This is a representation theorem, not a lower bound for arbitrary SAT or for every proof representation.

Take an r by 2r uniformly random binary matrix H. For a fixed subset S of r columns, the chance rank(H_S)<=r-t is at most 4*2^(-t^2): a t-dimensional left kernel must annihilate all r independent columns, with probability 2^(-tr) for each subspace. The number of t-dimensional subspaces of GF(2)^r is at most 4*2^(t(r-t)), by the Gaussian binomial product. Union bound over <=2^(2r) subsets, with t=ceil(sqrt(3r))+1 and large r, shows some H has rank at least r-t on every such S (and complement). Let h(x)=[Hx=0]. For a balanced split, flatten the matrix h(x_S,x_T). Rows and columns group by syndromes H_S x_S and H_T x_T. There is one nonzero disjoint all-ones block per shared syndrome, so rank over any field is exactly 2^(rank(H_S)+rank(H_T)-rank H)>=2^(r-2t). Every read-once order has a balanced cut, and matrix-chain bond dimension at that cut upper bounds flattening rank. Hence the lower bound holds for every order. A single explicit affine system represents h, with polynomial-bit-time Gaussian elimination/evaluation. This is a counting existence proof, not an explicit uniform family construction or lower bound for AMFA coverage. When 2r=Theta(log N), it gives polynomial width vs polylog description on that representation scale.

## 7. Challenge to completing the proof and hostile controls

The challenge is an actual compact semantic proof coverage theorem for the fixed deterministic source, not checking a proposed packet. AMFA's affine marginals can eliminate many dependencies at once; arbitrary nonlinear support relations need not have short signed affine sums. The all-order separation just proved establishes that replacing a matrix-chain assumption by an affine assumption is a genuine format expansion in some cases, not a general conversion of proofs. A negative weight is not a nonnegative support; without squares, two illegal support weights +1 and -1 can make the scalar legality check falsely zero. Without nonnegative slack, C S=D+[v=g]+L can hold with S(g)=0 (choose L(g)=-1). These controls are reasons for the square representation, not unrestricted lower bounds. Exact cancellation over integers, not over a small finite field, is necessary for the sum-of-squares zero test. No theorem gives cheap nonnegative affine-square decomposition of arbitrary nonnegative functions.

Factor pushing an algorithm into a forbidden region: conditional on P=NP and a sound AMFA certificate family, the deterministic original-scale admission time above crosses the D_d clock when 4cb<d-1 and adequate same-prefix coverage is asserted. This is a proved conditional crossing for admission, not one for an arbitrary SAT algorithm. For the complementary source the analogous 4b<d-1 exclusion is unconditional in the specified format. The finite source proof, representation separation, parity tradeoff and Gram calculation alone do not establish coverage or nonrelativizing closure.

## 8. Mandatory Williams audit

* Buss-Williams, full 2015 manuscript, Theorems 5.5 and 9.18 [1]: on the specified random-access deterministic SAT model, for every fixed c<2cos(pi/7), time n^(c+o(1)) and space n^o(1) cannot coexist on all explicit SAT inputs of bit length n. The constant is the ceiling of the formalized zero-space-exponent rules, not a general time lower bound. For the paper's positive-space regime (1<c<2, 0<s<1, in its admissible parameter domain), a refutation exists in the specified rules iff an ABE-achievable triple meets c mu s<1 and rho(mu,nu,ell)=c(c+ell s)nu/(c+s)<1. The seed is (1,c+s-1,1), and the paper's exact composition/subsumption operations must be used; no new achievable triple is supplied here. The earlier time-indexing manuscript's local slopes are not extrapolated. AMFA checks a special certificate on a virtual source of size O(H(N+H)); its own time-space pair cannot be substituted for a completed explicit SAT solver. Under P=NP the assumed solver on actual query length n=N^(4b+o(1)) may use up to its full time in space. No new explicit SAT crossing, no mixing separately optimized bounds.
* Williams, Improving Exhaustive Search, Theorems 1.1/1.2 [2]: a uniform (co-non)deterministic general Circuit-SAT algorithm on m variables and m^k gates for all fixed k with time 2^m poly(m^k)/s(m), s superpolynomial, implies NEXP not subset P/poly; a saving 2^((1-delta)m)poly(gates) for fixed delta>0 implies exponential circuit lower bounds in E^NP in the stated sense. Under P=NP these algorithmic assumptions would hold, but their conclusions concern larger classes and are not contradictory. ACC lower bounds [3] use fixed depth, fixed modulus and the appropriate ACC-SAT algorithms, and establish NEXP not subset polynomial-size ACC, not general circuit lower bounds for NP. Later counting extensions [4] have sparse symmetric composition and circuit-class hypotheses; AMFA's counting of affine intersections does not supply #SAT on arbitrary circuits. No all-input SAT speedup from checking a guessed special refutation.
* Williams STOC 2025 [5]: every fixed deterministic multitape computation of time t(n)>=n can be simulated in O(sqrt(t log t)) work space. On the explicit N source and original time N^d this is N^(d/2+o(1)), not time N^(d/2), and not a simultaneous bound on the original execution. Applying it to the actual checker with compact input length O(log N+B) gives a space bound at most N^(2b+o(1)) for a possibly different, slower simulation; the native checker already has a better simultaneous N^(b+o(1)) work-space upper bound. Applying it to the post-SAT admission with exponent max(1,4cb) gives a separate space simulation only. It neither yields subcritical fast indexing nor retained epsilon. Shalunov [6] gives a direct O(sqrt(s log s)) space algorithm for size-s bounded-fan-in circuit evaluation; no corresponding fast-time guarantee. The Sep 25, 2026 one-writable-tape preprint [7] gives T^(2/5) polylog space with supplied binary cap, polylog-space initial-symbol access and unrestricted runtime; not a same-time multitape transfer.
* Ren-Williams revision July 12, 2026 [8] has near-maximum circuit lower bounds in E with promise-MA oracle and one advice bit. Neither can be discarded. Sibgatullin-Williams Dec 9, 2026 [9] studies fine-grained quasilinear reductions in specified RAM and multitape models, not a free deterministic quasilinear RAM-to-tape simulator. Ordinary Gaussian elimination, exact integer bit arithmetic, sequential scans and the quasilinear nondeterministic SAT reduction have been charged instead.
* Information transfer: the earlier systematic parity theorem (B+1)(q+1)>=N/4 assumes independent original source bits and adaptive raw bit probes. An affine support certificate on a compact prefix has no such raw source entropy; cannot transfer that inequality. Cumulative memory and circuit moves require actual same-run tape/circuit model; Section 4 supplies upper bounds for the checker, not lower bounds for all algorithms. Retained epsilon or finite portfolios require actual coverage in the fixed format, not the mere existence of finitely many different representation schemes. General diagonalization, local coding and exact integer arithmetic alone do not demonstrate a nonrelativizing or nonalgebrizing separation.

## 9. Executed finite checks

Executed the following deterministic JS core in the research session: 1,000 small affine systems, 12,218 retained-address marginal comparisons against exhaustive enumeration; 972 signed-support flow cases over a three-node two-unit resolution example, 8 accepted (all on UNSAT), no discrepancies. The finite flow check tests the nonnegative slack existence inequality, not a full affine-packet compiler or four-square implementation. No mathematical theorem rests on these finite checks.

~~~js
let state=0x8b1d2c3d;
function rng(n){state=(Math.imul(state,1664525)+1013904223)>>>0;return state%n}
function parity(x){let p=0;while(x){p^=x&1;x>>>=1}return p}
function proj(rows,a,b){
 const z=rows.map(([x,y,c])=>[x,y,c]);let r=0;
 for(let j=0;j<b;j++){
  let k=z.findIndex((v,i)=>i>=r&&((v[1]>>j)&1));if(k<0)continue;
  [z[r],z[k]]=[z[k],z[r]];
  for(let i=0;i<z.length;i++)if(i!==r&&((z[i][1]>>j)&1))z[i]=z[i].map((v,l)=>v^z[r][l]);
  r++;
 }
 return {rows:z.slice(r),mult:2**(b-r)};
}
let projections=0;
for(let t=0;t<1000;t++){
 let a=1+rng(5),b=1+rng(5),rows=Array.from({length:rng(10)},()=>[rng(2**a),rng(2**b),rng(2)]);
 let p=proj(rows,a,b);
 for(let x=0;x<2**a;x++){
  let brute=0;for(let y=0;y<2**b;y++)if(rows.every(([u,v,c])=>(parity(u&x)^parity(v&y))===c))brute++;
  let got=p.rows.every(([u,v,c])=>v===0&&parity(u&x)===c)?p.mult:0;
  if(got!==brute)throw Error("projection");projections++;
 }
}
let flowCases=0,accepted=0;
for(let mask=0;mask<4;mask++){
 const legal=[!!(mask&1),!!(mask&2),true,false,false],target=[0,1,2,2,0];
 for(let t=0;t<3**5;t++){
  let z=t,J=[];for(let j=0;j<5;j++){J.push((z%3-1)**2);z=Math.floor(z/3)}
  let S=[0,0,0],D=[0,0,0],invalid=0;
  for(let j=0;j<5;j++){S[target[j]]+=J[j];if(!legal[j])invalid+=J[j]}
  D[0]=D[1]=J[2];const C=2*J.reduce((a,b)=>a+b,0)+1;
  let ok=invalid===0&&S.every((s,i)=>C*s>=D[i]+(i===2?1:0));
  if(ok){accepted++;if(mask!==3)throw Error("unsound")}flowCases++;
 }
}
console.log({projections,flowCases,accepted,discrepancies:0})
~~~

## 10. Next target

Try a mixed affine/sparse nonlinear support compiler for actual gate-value-independent resolution cuts, measuring the *encoded* description B and authenticating all nonlinear composition costs. Look for a source-specific certificate that avoids recovering irrelevant output bits without forcing a small projected separator predicate of the ASL/SASI type. A useful weaker objective is compact coverage only on the eventual self-prefix of a specified effective sound admission scheme, not all CNFs. Neither current theorem proves that. Root README and other tracks were left unchanged.

## References

[1] Buss and Williams, Limits on Alternation-Trading Proofs for Time-Space Lower Bounds, Computational Complexity 2015. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf (checked Theorems 5.5, 9.18).
[2] Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, STOC 2010 / SIAM J Comput 2013. https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf (checked Theorems 1.1, 1.2).
[3] Williams, Nonuniform ACC Circuit Lower Bounds, JACM 2014. https://doi.org/10.1145/2559903
[4] Vyas and Williams, Lower Bounds Against Sparse Symmetric Functions of ACC Circuits, Theory Comput Syst 2022. https://arxiv.org/abs/2001.07788
[5] Williams, Simulating Time With Square-Root Space, STOC 2025. https://arxiv.org/abs/2502.17779
[6] Shalunov, Improved Bounds on the Space Complexity of Circuit Evaluation, CCC 2026. https://arxiv.org/abs/2504.20950
[7] Simulating One-Tape Time in Two-Fifths-Power Space, preprint Sep 25 2026. https://github.com/openai/math/tree/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026
[8] Ren and Williams, Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries, ECCC TR26-118 rev. 1. https://eccc.weizmann.ac.il/report/2026/118/
[9] Sibgatullin and Williams, Fine-Grained P-Completeness, ECCC TR26-366, Dec 9 2026. https://eccc.weizmann.ac.il/report/2026/366/
[10] Sudan, Trevisan and Vadhan, Pseudorandom generators without the XOR Lemma, 2000. https://people.csail.mit.edu/madhu/papers/1999/stv-journ.pdf
[11] Schnorr, Satisfiability is quasilinear complete in NQL, J ACM 1978; see IHD bibliography for model accounting.
