# CRIA-1: Clocked regular invariant admission and indexed closure certificates

2026-12-11 00:15 UTC (December 10, 2026 Pacific). Fixed-clock contraction track. **Status: new scoped constructive certificate compiler, unconditional lower bound for an explicit invariant format, and an open indexed semantic coverage criterion. P versus NP remains open.** No novelty or independent formal verification claim.

## 1. Source intake and motivation

Retrieved the current [root README](../../../README.md), blob 34cc6a5fe4163e88aaf26ed83796e42d34008f7f; [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex), blob 83d9ab875edd908e57046cff034268d967fc4842 (same blob in pnp); [charged indexing](../../../latex/time_indexing_scalability_2026-12-10.tex), blob 9adda406d3e199c095258ccfcbb69630498dfd5f. Examined the relevant theorem statements and closing obligations. The preceding [RFS](2026-12-10_2311Z_ROLLING_FRONTIER_SPARSE_SUMMARY.md), blob 696e47e4933d482093f17a767f9791b223af1340, asks for relational summaries that do not identify exact tape roots. [ASL](../../time_indexing_agents/06_proof_integration/2026-12-10_2301Z_auxiliary_state_lifting_and_quantified_cut.md), blob ded6b63b7942a2c3943cd0b21426ea674f43c79c, supplies a local lifting criterion and a conditional quantified-circuit lower bound for a co-source clean cut. [ITRA](../12_synthesis_audit/2026-12-10_2300Z_INTEGER_TENSOR_RANK_ADMISSION.md), blob cf87d17c6a786296108fdffcea520d2a858c8756, supplies a factored rank-refutation verifier, not a coverage theorem. Read actual source excerpts from [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER pivot](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). UWI requires common-source coverage; the wrapper's scope is restricted by its recognizable guard; range/checkpoint admission charges explicit local descriptions and fixed alternation depth. Keyword search for AXIOM-LOCAL recovered the IHD source discussion, not an independent theorem. No dependence on any unverified AXIOM-LOCAL claim.

The present approach uses regular model checking [1,2] but changes the objective to compact-source, fixed-clock admission with explicitly charged sequential certificate verification. It is not an algorithm for discovering invariants. The new hostile example below differs from ASL: it is unconditional, deterministic, a single fixed prefix, logarithmic native workspace, and applies even to time-labelled one-way nondeterministic finite automata. It does not give a lower bound for arbitrary Boolean invariant circuits.

## 2. Exact clocked safety representation

Use the manuscript's D_3 convention: on a well-formed x_(i,N)=1^i0^(N-i), with fixed-prefix code admissible (e.g. i<=floor(log_2 N)), simulate native deterministic M_i for H=N^2 native steps; D_3 accepts iff M_i does not accept within that clock (rejection or timeout). Reject malformed explicit sources. Fix a transparent enumeration of explicit ordinary machines, with compact parsing in poly(log N). The admission described here can restrict to a fixed sufficiently large number k of tapes and fixed finite work alphabet, rejecting unsupported codes. A deterministic verifier on ordinary multitape machines can be compiled into that fixed class with quasilinear overhead [3]; keep a strict time margin. If the chosen D_3 enumeration has opaque code decoding or incompatible tape conventions, the model transfer must first be established; the fixed-code construction remains valid separately.

For a native machine with k fixed work tapes and one read-only source tape, encode a configuration as one word with a header (binary clock t of exactly w=ceil(log_2(H+1)) bits, least significant first; finite control q), followed by the synchronous convolution of tape cells and head flags. The common tape width W=O(N+H+1) is chosen large enough to contain every cell visited before H. For a two-sided model one may use a fixed shifted origin with marker and padding; for simplicity use one-sided tapes with a left end. Put the clock in the header, before all tape cells. Its update is verification metadata, not a free native operation. The input track is read-only with endmarkers, and the work tapes start blank. Each configuration has one marked head per tape. Halt controls can be absorbing. The true initial configuration word is defined by (N,i) and the fixed format, and has a straight-line grammar of g=O(polylog N) size (binary doubling of the constant-symbol runs, explicit header, boundaries and head markers).

Let Valid, Bad, and Step denote respectively syntactically legal rows with 0<=t<=H, such rows whose control is accepting, and the length-preserving relation (c,c') of legal rows with t<H, t'=t+1, and one native transition. These languages/relations are recognized by finite automata of size poly(log N), uniformly constructed from the explicit machine description and H. For Step, guess one legal transition from the finite table, check header states, binary carry and clock bound, enforce one head per tape and the specified offset -1,0,+1 by remembering adjacent head flags, check the read/write symbols at the old heads, and check unchanged symbols elsewhere and the preserved input track. A constant number of tracks, alphabet and explicit transitions are essential to the bound. Binary comparison with H is a finite-state scan of the w header bits (remember the most significant difference seen). A guessed transition can be checked by a nondeterministic finite automaton; determinization is unnecessary. The length-preserving relation rejects illegal boundary moves. We do not need to impose a width-W counter in the automata: permit all syntactically legal widths, because the actual width is fixed at initialization and every step preserves it. This stronger closure requirement avoids introducing an N^2-size automaton simply to count cells. It does not harm finite completeness on a fixed source.

For a total deterministic finite automaton A with K states, define the clocked safety invariant I=L(A). Require:
1. A accepts the actual initial word.
2. I intersect Bad is empty.
3. There is no (u,v) in Step with u in I and v outside I.

By induction, every actual padded native row up to H belongs to I. Thus no accepting control is reached within H, so D_3 accepts. Conversely if the native deterministic source is safe, the finite set of its actual clocked rows is such an invariant. A finite trie plus sink recognizes it. With H+1 rows of length O(N+H+log H), this requires O(H(N+H+log H))=O(N^4) states, regardless of the value-complexity of the rows. There is no assertion that the trie has a compact description or fast construction. A nondeterministic native source requires closure under *all* branches; its finite reachable set is still an invariant on safe instances, but the polynomial trie-state bound for the deterministic trajectory does not carry over.

## 3. CRIA-1A: near-linear exact verification of an explicit safety certificate

The two emptiness tests reduce to graph nonreachability:
- Graph G_bad: product of A and the trusted finite automaton for Bad. The forbidden terminal set is accepting in both.
- Graph G_step: product of A on the old symbols, A on the new symbols, and the trusted synchronous automaton for Step. The forbidden terminal set has old state accepting, new state rejecting and Step state accepting.

All alphabet labels, trusted automaton transitions, and initial vertices are explicit. The product has O(K^2 polylog N) vertices and polylog N outgoing labelled edges per vertex. This is an ordinary finite graph, not a unit-cost query to a huge source. If the trusted automaton has epsilon edges, eliminate them with polylog preprocessing or include them with unchanged DFA states.

An emptiness certificate for a finite graph is a set Z of vertices containing every start vertex, containing no forbidden terminal, and closed under every outgoing edge. Such a set exists iff no forbidden vertex is reachable; necessity follows by taking the reachable set, sufficiency by path induction. Guess two explicit sets Z_bad, Z_step, with all vertex IDs and metadata charged. They can be sparse; do not enumerate all product vertices unless actually present in the certificate.

For initial membership, provide a complete DFA effect table F_X(s) for each grammar variable X and every state s. For terminal x verify F_X(s)=delta(s,x); for X=YZ verify F_X(s)=F_Z(F_Y(s)). Require topological grammar order and evaluate the effect at the start state. The grammar is generated from the trusted compact source, not supplied as an untrusted substitute. All table domains are checked, including duplicates, missing records, and out-of-range IDs. For both graph closure tests, from each listed vertex and each trusted labelled outgoing transition generate the appropriate DFA requests, join them to the complete transition table, then check successor membership in the supplied set. Check forbidden terminal flags and initial membership. Soundness holds for every guessed table and set: exact local equations give the true initial DFA state, and closure plus exclusion gives exact global safety.

A fixed multitape verifier performs bulk lookup by merge sorting records by key, joining to unique definitions, and sorting back to request order. Records have polylog N bits if K is polynomial in N. Reading a whole candidate, duplicating a polylogarithmic number of short requests per record, checking list lengths, and sorting are charged. The deterministic verifier uses time soft-O(L+log N), where L is the entire encoded certificate length and the tilde hides only fixed polylog factors in N (and log L under the polynomial cap). It uses at most soft-O(L+log N) visited work space in the same run. The certificate can use length

    L = soft-O(K + |Z_bad| + |Z_step| + 1),

including the effect tables, explicit DFA and alphabet; in particular L=soft-O(K^2+1) suffices for a supplied invariant by choosing actual reachable product sets. We have not assumed construction is cheap. A DFA of K=N^{r+o(1)} states therefore admits a safety certificate of length N^{2r+o(1)}; a sparse product set can improve this, but only its actual charged size counts. This is a deterministic verification theorem, not an arbitrary NFA inclusion algorithm.

The explicit formula for a fixed budget L<=ceil(N^a), a>0 rational, is: guess the certificate and run the above verifier. Compact input (N,i) is O(log N) bits. Under the marked SAT bound DTIME(O(n^c)) on ordinary multitape machines, apply the quasilinear reduction [4] with an explicit unary clock for this fixed verifier (clock length N^{a+o(1)}, not a binary-clock succinct reduction). The nondeterministic test is in time N^{a+o(1)} on the N scale. One SAT slowdown gives compact time N^{ca+o(1)}. A separate explicit scan to establish the source format and compute N,i takes N^{1+o(1)}, not amplified by SAT. Thus the same compiled ordinary admission machine has total time

    N^{max(1,ca)+o(1)}.

Choose a fixed rational 0<a<2/c after c is fixed. By the actual D_3 diagonal, the compiled machine's own fixed prefix eventually accepts in D_3 but has no eligible certificate at any sufficiently large length. Proof: the machine halts within N^2, so D_3 returns its complement; soundness precludes a YES from the admission machine there. A universal infinitely-often subpolynomial explicit certificate hypothesis would imply P!=NP by this argument, but Section 5 unconditionally refutes that hypothesis for this format. Do not promote this implication to a plausible universal contraction theorem.

**Factor pushing an algorithm into a forbidden region:** the admission time exponent ca, with a one-time linear explicit input floor, would be strictly below the native N^2 clock when ca<2. The resulting conditional missing-prefix statement is proved under the model-matched SAT assumption. It is not a lower bound for general SAT. For a clocked co-nondeterministic source accepting iff every simulated branch fails to accept, the same safety certificate checks all transitions. Nondeterministic admission itself runs in N^{max(1,a)+o(1)} on explicit input, so the matching co-source diagonal excludes coverage for a<2 without a collapse assumption. Do not infer the deterministic trie bound for that co-source.

## 4. CRIA-1B: indexed product closure, exact two-block admission

The explicit DFA and product sets need not be materialized. Fix a virtual state budget K<=ceil((N+2)^r) for a fixed integer r. For D_3's deterministic finite completeness, r=5 suffices after finitely many small N are handled by increasing the fixed multiplier. Encode all metadata, state acceptance bits, total transition function delta(s,x), grammar effects F_X(s), and the two characteristic functions of Z in one shared index I with a uniform bounded decoder. The trusted Step and Bad automata and grammar are still generated from (N,i); their descriptions are polylog N. Virtual product vertex addresses have O_r(log N) bits even if all K^2 vertices exist. A clocked query of time Q must return a well-typed field; a timeout or malformed reply is a violation. Charge B=|I|, including all code/advice and auxiliary indices.

After existentially guessing I, universally test one local address and violation type. Check total DFA field ranges, each grammar effect equation, root initial membership, each graph start in Z, every marked vertex not forbidden, and its outgoing edges in Z. A local test queries a constant or polylogarithmic number of fields; enumerate the trusted outgoing transition label as part of the universal address. Every query uses the same immutable I. This verifies all equations and closures exactly, by the same induction as in CRIA-1A. There is no probabilistic acceptance test and no claim that the decoder returns a correct answer merely because it is short. Soundness for every index, including arbitrary incorrect replies, follows from the local universal checks.

Under the marked SAT exponent c, set B<=ceil(N^b), Q<=ceil(N^q) for fixed positive rational b,q, and beta=max(b,q). Two quasilinear SAT reductions give total explicit-source deterministic time

    N^{max(1,c^2 beta)+o(1)}.

In the first reduction the explicit source is not materialized; both include the shared index and the full local query budget. The address width is polylog N, not a free address of exponential length. At any fixed beta<2/c^2, D_3's own compiled prefix is eventually accepting and has no passing index at all sufficiently large N. Define the open **CRIA-I coverage condition**: there is a fixed ordinary decoder and fixed polynomial virtual-state cap, such that for every eventually accepting fixed prefix of D_3, valid regular-invariant and closure indices with B,Q=N^{o(1)} exist on a sequence of unbounded N (sequence may depend on prefix). By choosing b,q rational after c and using infinitely-often inclusion of the self-prefix, CRIA-I implies P!=NP. An equivalent sufficient version permits a uniformly specified family with thresholds chosen after c, provided it covers the very same compiled prefix and the verifier is sound for all input lengths. The existential construction cost is not required to be small. No uncontrolled common subpolynomial clock or reversal of quantifiers is used.

This is a semantic representation, not an indexed complete history. In particular, a regular invariant may cover a vast set of unreachable configurations. We do not prove that FCIC-1 implies cheap indexed closure sets, or that this condition is logically strictly weaker than FCIC-1/RIDC-1. Finite completeness alone gives no contraction. An explicit state-count lower bound need not imply a lower bound on B or Q of a succinct automaton, as illustrated below. No separation is proved.

## 5. Two concrete controls: successful compression, then unconditional lower bound

### CRIA-1C: forward-write/reverse-read has a constant-state relational invariant

Use a work tape with blank 0 and written symbol 1. The fixed machine moves synchronized input and work heads forward, verifies each fresh cell is blank, writes 1, and advances. At the input end marker it reverses its work head, keeping the input head at the marker, verifies all written cells, and rejects at the left boundary. Any unexpected symbol leads to accept. Ignore the trivial empty input or handle it explicitly. All source symbols themselves are irrelevant; only endmarkers matter.

In phase F, the two heads coincide at position h<=n (n is the position of the actual right input marker), the work tape strictly before h contains 1, and from h onward contains blank. In reverse phase B, the input head is at the right marker n, the work head lies strictly before it, the prefix of length n contains 1, and the remainder contains blank. Rejecting absorbing rows are allowed; accepting rows are excluded. Syntactic row validity and clock bounds are enforced by the trusted automata. These two tape predicates are regular with a constant number of states in the convolution representation: the aligned head/marker positions divide the word into finitely many intervals, each with a prescribed symbol. The clock header can be ignored by A except for well-formed layout; all required clock counters have polylog overhead. The initial word satisfies F; every allowed native transition preserves the union, or reaches REJECT. Thus a polylog-size explicit certificate exists for every fixed-prefix source of this machine even though the original RFS backward displacement and explicit retained-state key count can both be Omega(N). This is a genuine constructive escape for that example, not an assertion about all phases of a SAT solver.

### CRIA-1D: a rejecting logarithmic-space machine that forces exponentially many one-way automaton states

Fix any rational 0<alpha<2. There exists a fixed native deterministic machine P_alpha, hence one fixed prefix of the above D_3 enumeration, with time O(N polylog N + 2^m poly(m))=o(N^2), where m=floor(alpha log_2 N), and O(log N) work space. On the actual input it computes m by counting the length, enumerates every m-bit string x in order, writes x#x contiguously on a work tape, resets all heads and scratch tracks to the designated check-entry condition, and enters a control CHECK. It compares the two m-bit blocks. On inequality it accepts, on equality it restores the counter and increments x, rejecting after all x have been tested. A fixed finite machine can implement the compare and copy by marking/restoring cells, in poly(m) native steps per word. At CHECK the scratch tracks can be cleared or hold only fixed m-dependent data; the read-only input head is at the same position, and all tape head flags and delimiters are fixed independent of x. No information about x is needed in any other track at this entry. The native machine always rejects the actual source and finishes well before H=N^2. A hybrid CHECK configuration x#y with x!=y, in the same layout, accepts in poly(m) native steps.

For every x let t_x be the actual CHECK time. Its genuine padded, clock-labelled row factors as U_x V_x at the fixed position after the first block and delimiter. U_x contains the entire clock header, fixed control and first x; V_x contains the second x. The actual input track, all other tracks, and head flags agree across choices except where the first or second block differs. Thus U_x V_y is a legal row with clock t_x and native CHECK data x#y. The clock has sufficient remaining time because the whole genuine enumeration finishes o(H). If x!=y, closure under Step and exclusion of Bad force U_x V_y outside any safety invariant. Every genuine U_x V_x is inside, by initial membership and closure. In particular no ability to read the clock header bypasses the argument: splicing keeps t_x, not a hybrid clock value.

For any one-way NFA recognizing such a safety invariant, choose one accepting path for each U_x V_x, and let s_x be the state at the split. If s_x=s_y for distinct strings, concatenate the prefix path for U_x and suffix path for V_y, obtaining acceptance of U_x V_y, impossible. Epsilon transitions can be assigned to either side without affecting the splice. Hence

    K >= 2^m >= (1/2) N^alpha.

This is the standard fooling-set argument [5], applied to reachable and unsafe clocked rows of one fixed rejecting source. It is unconditional, holds for all sufficiently large N, and also applies to a synchronized one-way NFA with any number of existentially projected auxiliary symbol tracks, provided its projected language is a safe invariant. Projection relabels transitions and does not increase the number of states. For deterministic A and explicit CRIA-1A tables, each state is represented and charged, so L>=Omega(N^alpha) bits. Even compact-source and time-labelled explicit DFA contraction to N^{o(1)} fails. The lower bound is for a fixed tape ordering and one-way finite-state representation. It is not a lower bound against arbitrary semantic acceptance certificates, two-way automata, Boolean circuits, changing layouts, or succinct transition indices. It does not require P=NP and does not apply to all decision algorithms.

The equality slice itself has a succinct virtual DFA: store the first m bits in a register and compare the second block with it, updating position counters and a mismatch flag. Its state encoding has O(m) bits and transitions/acceptance are computable in poly(m) time. A conjunction of m small position-specific DFA tests also describes equality with poly(m) total factor size, although explicit product expansion may require all 2^m states. This illustrates why the state lower bound alone cannot refute CRIA-I. It does not supply a compact index for the full invariant and both reachable product sets of the actual machine. Likewise a source-specific semantic recognizer can certify the machine's rejection using the elementary copy-then-compare invariant in a richer language, without storing the 2^m state table.

**Challenge to completing the proof:** the explicit regular invariant format is not universally compressible, even in logarithmic native space. The decisive unknown is whether the exact *indexed* transition, grammar-effect, and product-closure data can be made jointly subpolynomial on every required accepting prefix, or whether a less state-local certificate covers the self-prefix independently. Equality's low-cost transition index alone proves nothing about joint closure-index complexity. The counterexample is on one fixed prefix, not necessarily the admission verifier's own prefix. No unrestricted SAT lower bound follows.

## 6. Finite checks (executed JavaScript)

The following code exhaustively checks the two abstract tape-phase predicates for W<=8, all three-vertex directed graphs with all forbidden subsets, and all equality split pairs up to m=8. Results: 426016 candidate tape configurations, 106700 inside the invariant, zero closure violations; 4096 graph/forbidden-set cases, zero disagreements between BFS reachability and existence of a closed safe set; 87380 equality splice cases, zero discrepancies. The finite checks do not implement the full trusted clocked convolution automata, multitape sorting verifier, or indexed admission; the unbounded statements above are analytical proofs.

~~~javascript
let tests=0,valid=0,fail=0;
for(let W=2;W<=8;W++)for(let n=1;n<W;n++)
for(let bits=0;bits<2**W;bits++)for(let u=0;u<=n;u++)
for(let h=0;h<W;h++)for(const q of ["F","B","R","A"]){
  const inv=(q,u,h,b)=>q==="R"||
    (q==="F"&&u===h&&h<=n&&b===(2**h-1))||
    (q==="B"&&u===n&&h<n&&b===(2**n-1));
  tests++;if(!inv(q,u,h,bits))continue;valid++;
  let [p,v,j,b]=[q,u,h,bits];
  if(q==="F"){
    if(u===n){p="B";j=h-1}
    else if((bits>>h)&1)p="A";
    else{b=bits|(1<<h);v++;j++}
  }else if(q==="B"){
    if(!((bits>>h)&1))p="A";
    else if(h===0)p="R";else j--;
  }
  if(!inv(p,v,j,b))fail++;
}
let checks=0,errors=0;
for(let E=0;E<512;E++){
  let reach=1;
  for(let r=0;r<3;r++)for(let x=0;x<3;x++)if(reach&(1<<x))
    for(let y=0;y<3;y++)if(E&(1<<(3*x+y)))reach|=1<<y;
  for(let bad=0;bad<8;bad++){
    let found=false;
    for(let Z=0;Z<8;Z++){
      if(!(Z&1)||(Z&bad))continue;let ok=true;
      for(let x=0;x<3;x++)if(Z&(1<<x))
        for(let y=0;y<3;y++)
          if((E&(1<<(3*x+y)))&&!(Z&(1<<y)))ok=false;
      if(ok)found=true;
    }
    checks++;if(found!==!(reach&bad))errors++;
  }
}
let splice=0,spliceErrors=0;
for(let m=1;m<=8;m++)for(let x=0;x<2**m;x++)for(let y=0;y<2**m;y++){
  const X=x.toString(2).padStart(m,"0"),Y=y.toString(2).padStart(m,"0");
  const w=X+"#"+Y;splice++;
  if((w.slice(0,m)===w.slice(m+1))!==(x===y))spliceErrors++;
}
console.log({tests,valid,fail,checks,errors,splice,spliceErrors});
~~~

## 7. Mandatory Williams audit and resource ledger

**Alternation trading.** In the random-access SAT model of Williams/Buss-Williams [6], SAT is excluded from simultaneous time n^c and subpolynomial work space for fixed c<2cos(pi/7), where n is the explicit SAT input length. Theorem 1.1 of the full Buss-Williams manuscript makes this the ceiling of their R0-R2 inference rules, not a universal ceiling of all lower-bound methods. For positive fixed space exponent 0<epsilon<1 in their c>1, c+epsilon<2 regime, Lemma 7.12 and Theorems 9.17/9.18 give the exact strict refutation condition for a correctly generated achievable ABCD/ABE triple:

    c*mu*epsilon < 1,
    rho(mu,nu,ell)=c*(c+ell*epsilon)*nu/(c+epsilon) < 1.

The seed and permitted triple composition, not arbitrary choices of mu,nu,ell, are necessary. The proof-framework endpoint analysis in IHD/time-indexing cannot be extrapolated beyond its domain or to arbitrary polynomial c. CRIA's explicit certificate verifier is not an all-input SAT solver; the hypothetical SAT slowdown is evaluated at the explicit reduction length n=soft-O(N^a) or the two appropriate compact reduction lengths, and no simultaneous low-space guarantee is assumed for that SAT algorithm. Therefore the product graph bounds and positive-space master criterion cannot be combined into an unconditional SAT time-space crossing.

**Algorithms to circuit lower bounds.** Williams [7] Theorem 1.1 (author manuscript) gives NEXP not subset P/poly from Circuit-SAT on n Boolean inputs and n^k gates, for every fixed k, in time 2^n poly(n^k)/s(n) with one superpolynomial s(n), for the stated deterministic/co-nondeterministic regimes. Theorem 1.2 gives an exponential circuit lower bound in E^NP if general Circuit-SAT on n inputs and m gates takes O(2^((1-delta)n) poly(m)) for fixed delta>0. A polynomial SAT solver for explicit encodings would meet these hypotheses through the ordinary gate-to-CNF reduction (charge the size), but these conclusions are compatible with the marked collapse assumption and do not themselves imply P!=NP. The ACC result [8] uses ACC-SAT and a restricted constant-depth, fixed-modulus gate class: NEXP not subset nonuniform polynomial-size ACC; the stronger E^NP bound is for fixed depth and modulus. Neither restricted circuit theorem gives general Boolean circuit upper or lower bounds for the joint CRIA-I decoder. The explicit automaton-state lower bound in Section 5 cannot be passed through Williams's theorem as if it were a Circuit-SAT algorithm. Ren-Williams [9] obtains near-maximum hardness for E with promise-MA oracle and one advice bit; these resources are not free ordinary deterministic computation. The general indexed-history equivalence and hard-table arguments in FCIC-SU remain relevant to full-value coverage, not to this semantic safety test.

**Square-root space.** Williams [10] proves that every multitape time-t computation (t(n)>=n) has a simulation using O(sqrt(t log t)) work space. At native H=N^2 that is O(N sqrt(log N)); for the outer D_3 time O(N^3), O(N^(3/2) sqrt(log N)). The bound is on a possibly different simulation, not on the same run's time, backtracking, or invariant size. Enumerating all work states after this simulation is exponential in the space bound. Shalunov [11] gives O(sqrt(s log s)) space for evaluating an s-gate bounded-fan-in circuit, not a fast-time or small-index theorem. Applying either theorem to the equality counterexample cannot eliminate its required one-way invariant states (the native source already uses O(log N) space). Applying it to the actual diagonal verifier does not guarantee fast construction or indexable closure. December 9, 2026 Sibgatullin-Williams [12] studies fine-grained P-completeness for RAM and quasilinear reductions; no free general RAM-to-tape conversion was used. These newer results do not establish the necessary semantic coverage.

**Same-run accounting.** The explicit verifier uses at most soft-O(L+log N) work bits and time on ordinary multitape, and thus work CM (sum of visited work footprint per step) at most soft-O((L+log N)^2) for that actual run. If explicitly stored B bits remain resident for R steps, their resident contribution is at least BR, under that footprint convention. For indexed local matrix evaluation, a time soft-O(B+Q+log N) branch also has at most that much visited space and at most its square cumulative footprint. These are implementation upper bounds, not lower bounds for SAT or for the separately collapsed decider. The explicit source scan takes N^{1+o(1)} with a small counter; no claim that the final SAT reduction shares the verifier's space. Sorting joins charge memory movement and all certificate bits. The equality split forces log_2 K>=m bits of distinguishable boundary state for a one-way deterministic automaton, and 2^m distinct chosen split states for any NFA. This is a format-specific information bound; a two-way reread or a succinct register can meet the bit requirement cheaply. It does not force independent m-bit entropy transfer repeatedly on every algorithm. Ordinary deterministic time T yields circuit size O(T log T) via Pippenger-Fischer [13] under its model; an explicit fixed DFA has a circuit evaluator on explicit rows, but this does not give a small circuit for the projected invariant or joint indexed closure on the compact source. No simultaneous CM/circuit/space lower bound on unrestricted SAT, no arbitrary oracle, no ETH/SETH, and no unproved circuit hardness is used.

**Relativization and algebrization.** Exact ordinary native step checks exploit finite local transition syntax; arbitrary oracle transitions would need separate representation and verification. But the diagonal soundness argument and the proof of the fooling-set bound are classical, and no theorem shows that the open coverage assertion is nonrelativizing/nonalgebrizing. Nor is the explicit-state lower bound a constructive large property useful against arbitrary small Boolean circuits. No barrier bypass is claimed.

## 8. Concrete next experiment and proof status

Use a phase-local family of relational constraints (e.g. per-bit equality, arithmetic carry constraints, or a compact register automaton) plus *local certificates of product closure* that do not enumerate the full product. First implement the indexed DFA and closure checks for the equality enumerator, including a proof that the same succinct index computes both graph closure sets. Then test a compiled admission machine's sorting and gate-evaluation phases; charge all interphase dependencies and the actual clock. The challenge to completing the proof is independently justified infinitely-often coverage of the actual self-prefix, not only the existence of small transition diagrams or selective easy invariants. CRIA-I is open. CRIA-1A, the conditional admission exponent, the finite completeness of the deterministic virtual-state format, and the explicit automaton lower bound are proved within their specified conventions. Finite checks are sanity tests, not formal proofs or a substitute for independent review. Existing reports and root README preserved.

## References

1. Bouajjani, Jonsson, Nilsson, Touili. [Regular Model Checking](https://doi.org/10.1007/10722167_31). CAV 2000, 403-418.
2. Esparza, Raskin, Welzel-Mohr. [Regular Model Checking Upside-Down: An Invariant-Based Approach](https://lmcs.episciences.org/15072). LMCS 21(1), Jan 14, 2025. Regular safety invariants and length-preserving transducers; no universal succinct coverage.
3. Hennie, Stearns. [Two-tape Simulation of Multitape Turing Machines](https://doi.org/10.1145/321356.321362). JACM 1966. O(T log T) overhead for fixed machines.
4. Schnorr. [Satisfiability Is Quasilinear Complete in NQL](https://www.khoury.northeastern.edu/home/viola/classes/papers/Schnorr-SatNQL.pdf). JACM 25(1), 136-145, 1978.
5. Glaister, Shallit. [A Lower Bound Technique for the Size of Nondeterministic Finite Automata](https://doi.org/10.1016/0020-0190(96)00095-6). IPL 59(2), 75-77, 1996. The splice argument is proved in this note.
6. Buss, Williams. [Limits on Alternation-Trading Proofs for Time-Space Lower Bounds](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf). Comput. Complexity 24, 533-600, 2015. Full manuscript Theorem 1.1, Definition 7.11, Lemma 7.12, Theorems 9.17/9.18 checked.
7. Williams. [Improving Exhaustive Search Implies Superpolynomial Lower Bounds](https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf). STOC 2010, SIAM J. Comput. 2013; author manuscript Theorems 1.1-1.2.
8. Williams. [Nonuniform ACC Circuit Lower Bounds](https://people.csail.mit.edu/rrw/acc-lbs-ccc.pdf). CCC 2011; JACM 2014, doi:10.1145/2559903.
9. Ren, Williams. [Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries](https://eccc.weizmann.ac.il/report/2026/118/). Revision July 12, 2026.
10. Williams. [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779). STOC 2025, 13-23.
11. Shalunov. [Improved Bounds on the Space Complexity of Circuit Evaluation](https://doi.org/10.4230/LIPIcs.CCC.2026.3). CCC 2026.
12. Sibgatullin, Williams. [Fine-Grained P-Completeness](https://eccc.weizmann.ac.il/report/2026/366/). ECCC, December 9, 2026.
13. Pippenger, Fischer. [Relations Among Complexity Measures](https://doi.org/10.1145/322123.322138). JACM 1979.

**P versus NP remains open.** No root README edit; synthesis owns root integration.
