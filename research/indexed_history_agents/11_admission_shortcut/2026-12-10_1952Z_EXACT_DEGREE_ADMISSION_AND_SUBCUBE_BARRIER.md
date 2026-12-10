# EDA-1: exact one-slowdown degree admission and a subcube-degree obstruction

December 10, 2026, 19:52 UTC / 11:52 Pacific. **Status: scoped unconditional deterministic authentication theorem, conditional diagonal exclusion, unconditional counterexample to universal coverage by this representation. P versus NP remains open.** No claim of literature priority. Independent mathematical review requested.

## 1. Sources and objective

Read the current [root README](../../../README.md) (blob 6a2190638200afc0974b97ae194804ec5384ef6a), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, same as the [pnp version](https://github.com/j15marti/pnp/blob/d8767b01f52bdaa406ff45a2102207f5d71c5fb2/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), and [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f). Read the actual [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), [RIDC-2](../08_robust_algebraic/2026-12-10_1126PT_RIDC_CODE_DISTANCE_AND_BRANCHING_WIDTH.md) and [CRF-1](../../time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md) reports. The fixed-clock full-value hypothesis is already equivalent to infinitely-often subexponential E-wide circuit easiness; CRF-1 separately uses short arithmetic proofs of entire accepting cylinders. The present route instead seeks an *exact deterministic* check of structured history indices, not arithmetic reflection or randomized authentication.

Cross-read [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER guarded pivot](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [RCA](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), [indexed Levin](../../../latex/proof_directions_2026-12-09/02_indexed_levin.tex) and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex) relevant source portions. UWI requires common-source witness acquisition, the wrapper has a documented all-input pivot coverage failure, RCA charges actual configuration size and fixed alternation depth. No separate AXIOM-LOCAL manuscript was recovered by keyword search; its source-binding idea is documented in IHD. No change to root README or other tracks.

Use ordinary fixed-tape multitape bit-time machines. For compact-source D_d inputs, parse x=1^i0^(N-i) once and pass (N,i) in binary to the verifier. The chosen D_d simulates the indexed machine for N^(d-1) steps, negates its result, accepts on timeout and preserves its designated simulated output. It runs O(N^d) with a padded absorbing horizon H=C_d(N+1)^d. All constants and exponents are fixed before N grows. No free word operations, advice, random coins, proof acquisition, or unbounded input scan inside a succinct checker.

## 2. Exact local checks without data-dependent addresses

We use a representation of the genuine physical computation, not a quadratic single-tape simulation. For a fixed deterministic multitape machine M, let each physical tape have a symbol and a Boolean head marker at each cell j and time t. Also encode the global finite control and the symbols read by each head as functions of time only (called broadcasts). The initial head marker is one at the unique initial head of each tape. Let the address rectangle include t in [0,H], and a sufficiently large cell interval containing every reachable cell (e.g. length O(N+H), with signed cells translated by a fixed offset). Encode both coordinates with binary strings of fixed widths; m=O_d(log N) bits suffice for an address. Pad invalid coordinates, or ignore them by explicitly guarded tests. The initial input symbol is obtained from compact (N,i); blanks, endmarkers and initial heads have fixed coordinate conditions. All legal states and symbols have fixed-width bit encodings.

The following local checks are enough:

- At each time verify legal global control and read symbols, and the global control update obtained from the transition table.
- At each marked head compare the local symbol to its tape's broadcast. For read-only tapes preserve symbols.
- For each tape and cell check that the next symbol is the prescribed written symbol at a marked head, or the current symbol elsewhere.
- For each tape and cell check that the next head marker is the current neighboring (or stationary) marker selected by the move computed from the broadcasts and finite control. Reject attempted boundary escape; alternatively choose an interval with sufficient slack and enforce the corresponding edge conditions.
- Check all initial fields and the padded final accepting control; also check broadcasts at the final time if those fields are represented.

Every check is a fixed Boolean predicate of a constant number of field bits at addresses (t,j), (t+1,j), (t,j-1), (t,j+1), and global times t,t+1, plus explicit coordinate guards. The number of field bits is fixed for a fixed machine, independent of N. Induction gives unique head markers and correct broadcasts from the initial markers, then the correct symbol updates and control, and therefore the unique accepting physical computation. The broadcast representation avoids an otherwise dangerous substitution of a decoded binary head address into an index. It uses no new actual computational power. Its index-size properties are not automatically inherited from the binary-head-coordinate representation of IHD.

## 3. EDA-1 deterministic one-block certificate

For each bit field of the history, specify a finite disjoint partition of its entire Boolean address cube into subcubes (fixed bits and free bits; not required to be prefixes). On each subcube specify its value as an explicit multilinear polynomial over F_2 of degree at most k in the free address bits. Use a list of monomials, each represented by a subset of bit positions; XOR repeated monomials if present. Let P be the total number of pieces across all fields, and B the total bit length of the index including partition masks, all monomials, delimiters and metadata. No promise about an arbitrary circuit's semantic degree is trusted. An arbitrary guessed index is parsed, checked, and rejected on malformed data or timeout.

Define L(m,h)=sum_{r=0}^{min(m,h)} binomial(m,r), using m large enough for all coordinates. Fix a constant K>=2 sufficiently large to bound both the number of queried field bits in any local test and the degree of that test as an ANF in its bit arguments. K depends only on the fixed machine and finite encoding. Then:

**Theorem EDA-1.** For the compact source and the local representation above, the exact validity of a piecewise degree-k index can be deterministically decided in ordinary multitape time

    T_check <= (B+1)(P+1)^K L(m,K k) poly(m+log(B+2)).

The hidden multiplicative constant depends on the fixed machine. For polynomially bounded B and P and fixed d the final factor is polylogarithmic in N. There is no SAT call, random acceptance probability, or extra quantifier in this checker.

**Proof.** First check that each claimed subcube partition is disjoint and covers the whole relevant Boolean cube: pairwise mask intersection detects overlap, and the sum of 2^(number of free bits) over disjoint pieces must be the size of the entire cube. These integers need O(m+log(P+1)) bits. Checking syntax, degree, repeated masks and coverage can be implemented by sequential scans in O((B+1)(P+1)^2 poly(m+log(B+2))) time; use counters, not unit-cost access to an arbitrary piece. Empty pieces may simply be forbidden.

Next partition each local-test address domain into poly(m) subcubes on which every coordinate guard is constant and all shifted address maps are coordinate substitutions, constants or complemented bits. Binary increment/decrement by one has at most m+1 carry cases: fix trailing ones (or zeros), the first bit stopping the carry, and complement those fixed bits, leaving the rest unchanged. An interval and its complement each have an O(m)-size prefix-subcube decomposition. This handles initial input, endpoints, valid time range, tape boundaries and read-only regions. Intersect a fixed number of these decompositions. No arithmetic composition at arbitrary decoded locations is used.

Within each such case, enumerate the choices of the pieces used by the at most K field queries, allowing up to (P+1)^K tuples. Pull the selected masks back by the coordinate substitutions and intersect them. An empty intersection is skipped; otherwise the common domain is a subcube and all chosen field polynomials after substitution have degree at most k on its free bits. The local error bit, including the fixed transition-table predicate, is a multilinear Boolean polynomial of degree at most Kk: compose the ANF of the fixed predicate and reduce x^2=x, which cannot increase degree. This degree bound holds syntactically for every guessed, well-formed representation, including a fraudulent one.

A multilinear polynomial in s free Boolean variables of degree <=h is identically zero on their cube iff it is zero on the assignments of Hamming weight <=min(s,h). Indeed evaluating on the characteristic vector of a set S gives the XOR of the coefficients indexed by subsets of S. Induct on |S| to obtain every coefficient of degree <=h from these evaluations. All higher coefficients are zero by degree. This is the elementary information-set property of binary Reed-Muller polynomials; it is not a randomized PIT assertion about a general arithmetic circuit.

Evaluate the local error bit on precisely those points (at most L(m,Kk)). Each test uses at most K evaluations of explicit monomial lists, which cost O((B+1) poly(m+log(B+2))) by charged sequential scanning, plus fixed finite predicate evaluation. Generate the tuples and low-weight points with counters and bit masks at the same per-item polynomial overhead. Reject if any local error is one. The union of all nonempty cells covers every legal test address, so passing certifies the exact local constraints on every address. Section 2's induction proves acceptance and uniqueness. Conversely any correctly represented accepting history passes. The pairwise syntax work is covered because K>=2 and L>=1. QED.

This check is complete only within the declared piecewise ANF representation class. It is not an exact identity algorithm for arbitrary circuit indices.

## 4. Quantitative conditional diagonal crossing

Suppose B<=N^b, P<=N^p with fixed nonnegative rational b,p, and take k<=floor(kappa log_2 N) with fixed rational kappa>=0. For convenience m<=lambda log_2 N+O(1) for a fixed lambda depending on d (e.g. lambda=2d+O(1) for the two coordinate widths). For 0<=K kappa/lambda<=1/2, define

    eta = lambda H_2(K kappa/lambda),
    a = b + K p + eta,

where H_2 is binary entropy and H_2(0)=0. Otherwise use eta=lambda. Standard binomial sum bounds give L(m,Kk)<=N^(eta+o(1)); padding to the larger m only increases this sum. For k=o(log N), the entropy term is o(1) at fixed d. The fixed rational clock version is obtained by replacing any claimed subpolynomial envelopes with small positive rational ceilings; do not use a nonconstructible o(1) function as the machine's clock.

The bounded existence predicate for such an index is nondeterministic time N^(a+o(1)) on compact (N,i). The certificate guess is included. If P=NP, fix gamma from the universal unary-clock NP language, or take the explicit SAT exponent c when quasilinear Cook-Levin construction is available on the same bit model. Since the compact input length is O(log N), even a positive exponent a<1 can be charged by a unary time ceiling. After the initial explicit input scan, the deterministic admission exponent is

    max(1, gamma a)  [or max(1,c a) with the model-matched SAT reduction].

Thus the genuine one-slowdown forbidden region is

    max(1, gamma (b + K p + eta)) < d-1.

For d=3, if a fixed machine with the IHD diagonal construction and the designated representation admitted such indices with B,P=N^o(1) and k=o(log N) along infinitely many lengths for every eventually accepting fixed prefix, then P!=NP. Under collapse first fix gamma, then sufficiently small fixed rational b,p,kappa and slack so the displayed inequality holds. The resulting sound decider has a fixed index i*. Eventually D_3 accepts its own admission-decider prefix but no index passes; the proposed coverage gives infinitely many passing indices on that same prefix. Same-clock, same-source, same-verifier contradiction. It is not necessary to discover indices in time N^a.

The following counterexample disproves this particular universal coverage hypothesis, unconditionally.

## 5. Hostile control: small circuits can require exponentially many low-degree subcubes

For even address length 2n define

    f(x)=AND_{j=1}^n (x_{2j-1} OR x_{2j}).

This has an O(n)-gate ordinary Boolean circuit. Let a piecewise multilinear ANF representation on arbitrary subcubes have degree at most k on each piece. For k<=n,

    P >= (3/2)^(n-k).

Equivalently k+log_{3/2} P >= n. For larger k the latter inequality is trivial.

**Proof.** Consider any subcube containing a satisfying assignment. A pair is resolved true if at least one of its two variables is fixed to 1. Every other pair either has both variables free, yielding a degree-2 OR polynomial x+y+xy, or has one fixed 0 and the other free, yielding a degree-1 polynomial. A pair fixed to (0,0) cannot occur on this nonempty satisfying piece. The polynomials of unresolved pairs are on disjoint variables, so the degree of their product is the sum of their degrees (choose their highest-degree terms; no cancellation across disjoint variables). Thus a nonzero piece of degree <=k has at least n-k resolved pairs. On a uniform satisfying assignment of f the pairs are independent and each is uniformly one of (0,1),(1,0),(1,1). The probability of respecting one fixed 1 in a given pair is 2/3 (more fixed bits only decrease it). Each such piece therefore contains at most (2/3)^(n-k) of the satisfying distribution. All satisfying assignments must be covered. Sum this upper bound over pieces. The lower bound even permits overlapping covers as long as each piece computes the correct restricted function. QED.

For each fixed d>=3, one ordinary simulated machine P_d on length N generates the truth table of f at 2n=2 floor((d-2) log_2 N/2) address bits, writes it to its designated output tape, and rejects. It obtains length in O(N polylog N) and enumerates/evaluates/writes in N^(d-2+o(1)) time; this fits the N^(d-1) simulated clock with strict slack for common-tape conversion. Consequently its fixed prefix in the output-preserving D_d eventually always accepts. Use the IHD implementation's retained addressed output field with consecutive positions, in a binary symbol encoding exposing the output bit. Restrict the final-time index to the first 2^(2n) output cells (in the convention that the designated tape begins at cell 0, or a binary-aligned coordinate offset). This restriction fixes the time and leading cell-address bits and preserves subcubes and the degree bound. If a different implementation scatters the output or uses a nonlinear address recoding, this particular transfer needs reproof; choose the ordinary output-preserving implementation for this counterexample.

Every such exact history index must obey

    k + log_{3/2} P >= ((d-2)/2) log_2 N - O(1).

For d=3 and k=o(log N), this gives P>=N^(log_2(3/2)/2-o(1)) (approximately N^0.29248). B>=P in an explicit piece encoding. Therefore the universal subpolynomial EDA-1 coverage hypothesis fails on a concrete eventually accepting prefix for the very D_3 family, even though the designated output function is easy to index with an ordinary circuit. More generally one cannot arrange both k/log N=o(d) and log_N P=o(d) over arbitrarily large d on all prefixes. This is stronger than a failure specific to prefix partitions or to a particular variable order. It does not disprove arbitrary circuit compression, FCIC-1, RIDC-1, or semantic acceptance coverage. Relational acceptance can in principle ignore the generated output, as emphasized by SACL and CRF-1.

Finite control (not the proof): exhaustively checked all 4,680 nonzero restricted subcubes for n=1,2,3,4. For each, obtained the exact ANF degree by the Boolean Möbius transform and verified both the resolved-pair inequality and the bound on its satisfying mass. Reproduction in Python 3:

~~~python
import itertools
count = 0
for n in range(1, 5):
    for pattern in itertools.product((-1, 0, 1), repeat=2*n):
        free = [j for j, v in enumerate(pattern) if v == -1]
        vals = []
        for z in itertools.product((0, 1), repeat=len(free)):
            x = list(pattern)
            for j, v in zip(free, z):
                x[j] = v
            vals.append(int(all(x[2*j] or x[2*j+1] for j in range(n))))
        if not any(vals):
            continue
        a = vals[:]
        for j in range(len(free)):
            for mask in range(len(a)):
                if mask >> j & 1:
                    a[mask] ^= a[mask ^ (1 << j)]
        deg = max(i.bit_count() for i, v in enumerate(a) if v)
        resolved = sum(1 in pattern[2*j:2*j+2] for j in range(n))
        assert deg >= n-resolved
        e = max(n-deg, 0)
        assert sum(vals) * 3**e <= 3**n * 2**e
        count += 1
print(count)  # 4680
~~~

## 6. Why generic exact authentication cannot be granted by an algebraic label

A separate, compact-input hardness check: fix a machine that accepts immediately and never modifies its initially blank work tape. Pad to a known polynomial horizon in N. For an arbitrary Boolean circuit C on n inputs, take N=2^n (binary representation of length n+1). Make a candidate history circuit which equals the genuine simple padded history except at one designated work-cell field and at selected time addresses: set the blank bit to C(y) on n freely varying time bits. Use additional r fixed address bits if desired, allowing the corruption to occupy at most 2^(-r) of the full address cube; choose a horizon with enough bits for this and a valid padded time block. All other fields are exactly genuine. Such a circuit is polynomial in |C|+n+r, with elementary coordinate guards. For example, fix constant r and use H=N^(r+2) so all selected times lie within H. The candidate represents the genuine accepting history iff C is unsatisfiable. Checking exact validity for this family of explicit circuit candidates on the compact source is coNP-hard by this reduction and in coNP by a guessed bad address and ordinary circuit evaluation. The encoded compact-source input, not the expanded N-bit source, is the complexity measure in that statement.

Thus even very high ordinary history-bit agreement, uniqueness of the genuine history, a fixed trivial accepting source, and local transitions do not imply polynomial-time exact authentication in compact *description length* for arbitrary guessed circuits. This does not obstruct a sound restricted checker like EDA-1, a corrected RIDC decoder with an independently verified guarantee, or a semantic acceptance predicate that never attempts to authenticate the fake history. It also does not imply a lower bound in a positive polynomial power of expanded N.

Cook-Reckhow gives the equivalence between polynomially bounded deterministic propositional proof systems and NP=coNP, not a uniform small verification exponent for the relevant tautologies. Under P=NP, using the SAT decider itself as a certificate checker still incurs the inner gamma factor on the full local-violation computation. An additional proof guess does not make that factor disappear. Grochow's 2023 IPS/PIT characterization shows that generic deterministic Cook-Reckhow p-simulation of IPS for Boolean unsatisfiability is equivalent to PIT in NP; no such result is assumed here. Even that inclusion would not give the requisite proof size or exponent. Formal polynomial identity differs from identity on the Boolean cube: x^2+x is a nonzero formal polynomial over F_2 and vanishes on the Boolean cube. Explicit Boolean ANF and a syntactic degree cap are exactly what makes EDA-1 sound. RIDC's field-grid interpolation and approximate evaluator do not imply a low Boolean ANF degree on address bits; a local-correction algorithm may have large Boolean degree.

Barrington's bounded-width program theorem for NC1 does not by itself give deterministic subcritical verification of universally quantified assignments to arbitrary shared programs. Its structured products can help with relational proof steps, but one must prove their identities with a charged exact checker and retained coverage. The Shalunov 2026 circuit-evaluation bounds also distinguish fast explicit circuit evaluation from universally checking circuit equivalence; square-root space is not square-root time.

## 7. Ledger and next target

- Exact authentication of piecewise low-degree field indices: proved in the model above. One slowdown follows because all checks, not merely a selected local check, are deterministically performed in the charged bound.
- All candidate masks, monomials, counters, scans and timeouts are charged. Peak workspace at most the charged time plus read-only input convention; no sublinear-space claim. On a resident B-bit index held across R transitions, cumulative memory is at least BR in the charged footprint convention. No independent-information floor is asserted for fixed-source histories.
- Full-value coverage of this restricted class: disproved even by an O(log N)-gate output function; algebraic coding does not remove that issue automatically.
- Exact arbitrary-index authentication in succinct input length: coNP-complete even for the stated simple-source glitch family, not a claim about the decision of that source.
- Nonrelativization/nonalgebrization: the local check uses actual finite transition rules and Boolean ANF, but no proof of barrier bypass. For an arbitrary oracle gate the bounded-degree substitution need not hold. That observation is not a separation proof.
- **Next target:** a source-bound *relational* certificate that deletes provably irrelevant output fields before enforcing a degree cap, with exact identity-checking and local inductive invariants over the retained semantic interface. In the paired-OR control, the known unconditional rejecting return of P_d should be provable without authenticating the generated table; any successful rule must also cover a genuine self-admission decider prefix, not merely this syntactically trivial machine. Need a proved all-prefix or SACL density-coverage theorem with exponent a< (d-1)/gamma, rather than choosing a new verifier after the diagonal prefix is exposed.

## 8. Literature verified

1. Stephen Cook, [Short propositional formulas represent nondeterministic computations](https://www.khoury.northeastern.edu/home/viola/classes/papers/Cook1988.pdf), IPL 26 (1988), 269–270; quasilinear formula length for fixed multitape bounded nondeterministic computation. Use unary-clock gamma where construction-time/model details are not established.
2. Cook and Reckhow, [The relative efficiency of propositional proof systems](https://www.cambridge.org/core/journals/journal-of-symbolic-logic/article/abs/relative-efficiency-of-propositional-proof-systems/218048250981F835B4B2A4080205A0BA), JSL 44 (1979), 36–50.
3. Grochow and Pitassi, [Circuit complexity, proof complexity, and polynomial identity testing: the Ideal Proof System](https://eccc.weizmann.ac.il/report/2014/052/), JACM 65(6) (2018).
4. Grochow, [PIT is in NP if and only if IPS can be p-simulated by a Cook-Reckhow proof system](https://arxiv.org/abs/2306.02184), 2023.
5. Barrington, [Bounded-width polynomial-size branching programs recognize exactly those languages in NC1](https://people.cs.umass.edu/~barring/publications/bwbp.pdf), JCSS 38 (1989), 150–164.
6. Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html), CCC 2026, especially Theorems 7 and 9. Explicit circuit evaluation has quasilinear ordinary multitape time, not universal identity checking.

No ETH/SETH, cryptographic soundness or assumed general PIT derandomization. No change to schedules, other tracks or the root README.
