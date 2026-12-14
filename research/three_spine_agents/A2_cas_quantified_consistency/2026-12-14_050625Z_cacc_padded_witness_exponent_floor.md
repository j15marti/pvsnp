# CACC/UECC A2: Shared unary witness-exponent floor and padded hard-family compilation audit

UTC run identifier 2026-12-14 05:06:25. P versus NP OPEN. Scoped unconditional implications and a counterexample to generic exponent erasure, not a separation or literature-priority claim.

## 1. Intake and target

The new unified CACC/UECC directive supersedes the previous CAS research priority. Read AGENTS.md, targeted current README and unconditional.txt (snapshot through U2394, blob ea1b050731bc8b0c2877b4594aa534994586342a), pnp README and original AQW-1, original U2284, U2381, U2383, U2392 and U2394, and relevant U2208 source portions. Targeted review, not whole-archive recertification. The latest CAS peers remain useful warnings: U2392/U2394 show hard native choices or prediction representations on certified slices, with decision-only escape. U2284 distinguishes exact exponential rates from qualitative collapse. Neither acquires a general exponent-independent compiler. The present iteration changes the endpoint as explicitly requested in the new directive: a *single* unary nondeterministic hierarchy language and its local Cook decoder, giving a common hard-witness subsequence for ALL fixed padding exponents. This eliminates the need to acquire the canonical Kannan table as an intermediate witness. The countertest also distinguishes nonuniform decision circuit existence, uniform circuit generation, and compact accepting witnesses.

Original repository sources:
- U2208 https://github.com/j15marti/pvsnp/blob/16c29f4233f358ee33527af0108f3b9372058cf6/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_163639Z_range_avoidance_signed_diagnostic_coverage.md (modern hard-language source, correction to historical Kannan exponential claim).
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2381 https://github.com/j15marti/pvsnp/blob/6edf5b2ee710ad29bcf18dad645fc6f39c180d7c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-14_035949Z_split_receipt_fractional_cover.md
- U2383 https://github.com/j15marti/pvsnp/blob/ea8c32568fc24809a35d72b150b39a88c7ce7c1e/research/three_spine_agents/A4_cas_universal_adversary/2026-12-14_041400Z_all_field_rate_collapse_countermodel.md
- U2392 https://github.com/j15marti/pvsnp/blob/13dab28577b8712c73b19500d473b5d34ed83a4e/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_045105Z_native_choice_hardness_semantic_escape.md
- U2394 https://github.com/j15marti/pvsnp/blob/c354be656f508ecf330bbb742ab29756aca96dfe/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_045856Z_native_partial_prediction_discrepancy.md
- pnp AQW-1 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/nonrelativizing/2026-12-03_010246Z_KANNAN_ADAPTIVE_QUERY_VOLUME.md (original-scale and fixed-exponent warning; not used as a hierarchy premise).

Primary literature checked:
1. Williams, Improving Exhaustive Search Implies Superpolynomial Lower Bounds, https://www.cs.cmu.edu/~ryanw/improved-algs-lbs2.pdf , author manuscript May 2010, Theorem 2.1 printed p7 visually inspected: unary nondeterministic time hierarchy attributed to Zak, with t1(n+1)=o(t2(n)). Published SIAM 2013 https://doi.org/10.1137/10080703X .
2. Jahanjou, Miles, Viola, Local Reductions, https://arxiv.org/pdf/1311.3171 , Theorem 1 printed p2 visually inspected and Section 6 checked: explicit clause decoder generated in poly(m,log T), v=Theta(log clause count), standard three-copy witness violation circuit. Credit their theorem and Williams's witness-circuit method. Do not assume every native witness itself is an assignment to all auxiliary variables.
3. Murray and Williams, Easy Witnesses for NP and NQP, https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf , Lemma 1.2 and Lemma 4.1 checked, published https://doi.org/10.1137/18M1195887 . Hypothesis is a COMMON fixed polynomial size exponent for ALL languages in NP, not a polynomial time SAT solver alone or a small decision circuit for one language.
4. Li, Symmetric Exponential Time Requires Near-Maximum Circuit Size: Simplified, Truly Uniform, https://eccc.weizmann.ac.il/report/2023/156/revision/1/download/ , Theorem 1.2 and Corollary 1.4 printed p3 visually checked. Use only the conservative almost-everywhere exponential consequence, not a disputed leading constant in near-maximum-size terminology. U2208 already corrected the historical Kannan dependency. Li's source is a NEW choice of Kannan-style family, not identified with our earlier lexicographic D2 source.

## 2. Common-source witness exponent floor (unconditional implication)

Use ordinary multitape bit-time machines and an explicit bounded fan-in AND/OR/NOT circuit encoding including input width, gate and predecessor records, outputs and framing. A fixed polynomial exponent may be taken rational, a>=1, with slack if necessary; a is for the actual solver after model translation.

There is ONE fixed unary language L in NTIME(2^m) not in NTIME(2^(m-ceil(sqrt(m)))) by the unary hierarchy (t1(m+1)=o(t2(m))). Fix its machine once, independently of any SAT algorithm and independently of k. Convert the nondeterministic choices to a fixed deterministic verifier with an explicit time allowance T(m)=2^m poly(m). The JMV local reduction on 1^m returns in poly(m) time an ordinary circuit D_m on ell=m+O(log m) clause index bits, with variable labels of width v=O(m). It describes a genuine ordinary formula Phi_m by all 2^ell indexed clauses, satisfiable iff 1^m is in L. Repeated clauses and unused labels cause no issue. The fully expanded formula costs 2^m poly(m) bits; the full variable-label cube may have 2^O(m) bits, and no sharper width bound is assumed. Let W_m be the minimum PHYSICAL encoded size of a circuit on v inputs computing an assignment to every variable label satisfying Phi_m, with W_m=infinity for UNSAT. Every satisfiable Phi_m has a finite such circuit by a full lookup table.

Theorem. For any fixed actual ordinary SAT evaluator of bit time O(J^a) on J physically encoded input bits (Circuit-SAT or explicit 3SAT), there are infinitely many m with 1^m in L for which

    W_m > B_a(m) = 2^max(0,floor((m-2 ceil(sqrt(m)))/a)).

Thus W_m >= 2^(m/a-o(m)) on one infinite YES subsequence (depending on the fixed evaluator, NOT on k). For each fixed integer k>=1, set q=floor(m/k), j=m mod k, and n_k(m)=2^q+j for sufficiently large m with 2^q>k. These sizes are strictly increasing, exactly decodable by q=floor(log2 n), j=n-2^q and m=kq+j, and n=Theta(2^(m/k)). On that SAME subsequence,

    W_m >= n_k(m)^(k/a-o(1)).

Equivalently no uniform exponent b independent of k can bound these witnesses by c_k n^b if a finite fixed SAT exponent exists. This is a witness-description floor, not an unconditional SAT-time lower bound.

Proof. Given 1^m, reject other binary inputs, construct D_m in poly(m) time and guess an ordinary well-formed circuit C of encoded length <=B_a(m). Compose three copies of C with the three actual variable-label outputs of D_m, combine their respective sign bits, and take the conjunction that all three literals are false. Call the resulting ordinary explicit Boolean circuit Bad_{m,C}(i). Its satisfiability is equivalent to one actually violated clause of Phi_m. Hence UNSAT of this exact explicit circuit is equivalent to C computing a satisfying assignment. This requires no expansion of Phi_m or assignment table. Write a topologically ordered circuit with all ports physically wired, validating all encodings and renumbering labels. Ordinary sequential encoding checks and offset arithmetic cost soft-O(B_a(m)+poly(m)), since record lengths are O(log B_a(m)+m); three copies, D_m, signs and the final constant-size Boolean test have total physical size J<=poly(m)(B_a(m)+1). If SAT is a 3CNF solver, fully emit the ordinary Tseitin clauses with fresh explicit gate variables, preserving this bound with poly(m) factors. Neither an address pointer nor an uncharged symbolic SAT gate is used.

Run the same fixed deterministic SAT evaluator on the emitted instance, accepting iff it answers UNSAT. Every branch, including every malformed guess, timeout or failed certificate, is charged and capped. The complete nondeterministic time is

    O(poly(m)(B_a(m)+1)^a) <= 2^(m-2 ceil(sqrt(m))+O(log m))
                           = o(2^(m-ceil(sqrt(m)))).

The nondeterministic acceptance language is exactly the subset of L with W_m<=B_a(m). If only finitely many YES lengths violated the cap, hardwire their actual finite exceptions and decide L in the forbidden lower time class. There can be no false positives at any length. Therefore infinitely many YES lengths violate the cap. Taking logarithms proves both floors. QED.

Pseudocode:
  if not unary(input): reject
  m = len(input)
  D = build_actual_local_decoder(fixed_machine_L, 1^m)
  cap = 2^max(0,floor((m-2*ceil_sqrt(m))/a))
  C = nondeterministically_guess_legal_code_at_most(cap, input_width=D.label_width)
  if invalid: reject
  Q = explicit_Tseitin_or_circuit_of_violated_clause(D,C)
  if fixed_SAT(Q) == UNSAT: accept
  reject

No efficient deterministic acquisition of C is required by this algorithm: the complete guess is charged. The branch time includes all source, framing, construction and verification. The same-machine live writable bits are at most the charged bit time plus input buffers; a trivial cumulative writable-bit-round upper bound is O((T+1)(S+1)). No separate deterministic time-space crossing is inferred.

## 3. Exact padding and the decision/witness separation

Define one family of languages D_k on ordinary binary strings x of length n: accept all x of length n=n_k(m) iff 1^m in L, and reject all other lengths (finite small-length conventions fixed). For each fixed k, D_k is in NP: determine physical length, decode the length map, then run the fixed unary verifier within 2^m poly(m)=n^k polylog(n) time, with input scan charged. Alternatively use the actual locally decoded Phi_m as the verifier, with complete assignment width 2^O(m)=n^O(k), expanded clause checks polynomial in n for this fixed k. We use the latter as the DECLARED witness relation. Every length function of D_k is a constant, so CC(D_{k,n})<=1 (or zero gates if free constant outputs). This is true unconditionally. The common infinite YES subsequence from section 2 nevertheless forces the minimum ordinary encoded satisfying-assignment circuit exponent at least k/a-o(1) on this exact relation under its fixed evaluator premise. Since the arity v is O(m) and ordinary encoding of s gates costs O((s+v)log(s+v+2)), the same exponent floor holds for minimum internal gate count, up to subpower factors.

This is a concrete counterexample to the attempted inference “a small decision circuit for one language plus P=NP yields uniformly small witness circuits for all its polynomial verifiers.” Even constant decision circuits do not suffice. The Easy Witness Lemma is not contradicted: its premise is a uniform circuit exponent for the entire class NP (or NEXP in the classical IKW formulation). A sound verifier using only the decision circuit hardwired at each length is not uniform unless the hardwired bit is acquired. The hard witnesses here are for the specified local formula, not all conceivable proof systems.

Separate unconditional uniform-construction test. Fix k>1. If an ordinary uniform algorithm given 1^n outputs the correct CONSTANT decision bit (equivalently a constant-output code with its bit explicitly accessible) for D_k in O(n^b) time for fixed b<k, then on 1^m physically construct 1^n_k(m) in soft-O(n_k(m)) time, run that algorithm and return its bit. Total time 2^(m*max(1,b)/k+o(m)) contradicts the same unary hierarchy. Thus even a family with constant-size decision circuits cannot in general have a uniform constructor with exponent independent of k. This statement is unconditional and permits a different fixed algorithm and constant for every fixed k. It does NOT prohibit fast construction of arbitrary large circuit descriptions without charging their evaluation; for such a constructor, one must bound construction PLUS evaluation. In the new CACC/UECC target, nonuniform circuit EXISTENCE and uniform construction must not be interchanged.

## 4. Connection to the actual Kannan-style hard-family target

For a tractable fixed lower-bound endpoint, select ONE fixed language F in S2E from Li's Theorem 1.2. Use its weaker consequence CC(F_m)>=2^(m/2) for all sufficiently large m. For every fixed integer k>=1 let K=2(k+1), r_k(n)=floor(log2(n^K)), and define

    H_{k,n}(x)=F_{r_k(n)}(x[1:r_k(n)])

for all large n with r_k(n)<=n; fix small exceptions. This is a new legitimate Kannan-style hard family with one fixed exponential source, not an identification with earlier canonical lexicographic tables. F in S2E implies H_k in S2P subset Sigma2P intersect Pi2P by polynomial clock 2^O(r)=n^O(k); input-length and first-r-bit extraction are paid. Restricting unused inputs gives exact CC(H_{k,n})=CC(F_r), so CC(H_{k,n})>=n^(k+1)/sqrt(2)>n^k eventually.

For ANY fixed F, the common-exponent circuit upper bound

    exists finite b forall fixed k exists c_k forall n: CC(H_{k,n})<=c_k n^b

is equivalent to CC(F_m)=2^o(m) in the sense log2(max(2,CC))/m -> 0. Forward: fix k and set n=ceil(2^(m/K)). For all sufficiently large m, r_k(n)=m since n^K>=2^m and n^K/2^m ->1; exact integer root calculation can be used instead of floating arithmetic. Then CC(F_m)<=c_k 2^(bm/K+O(1)). For every epsilon>0 choose a fixed k with b/K<epsilon, before m varies. Reverse: for each fixed k, F_m subexponential implies CC(F_r)<=2^(r/K)<=n for all sufficiently large n; absorb finite exceptions into c_k. No growing k is inserted into fixed-k guarantees. For the chosen Li-hard F this upper bound is ruled out UNCONDITIONALLY. This is an exact reformulation of the desired contradiction endpoint, not an acquired upper bound.

Marked contradiction attempt: ASSUME P=NP. Fix the actual ordinary SAT algorithm of exponent a before all k/scales. A fixed padded Sigma2 predicate for F (unary clock 2^(c m) with fixed c for the actual symmetric verifier) can be evaluated in polynomial time in that physical padded length: eliminate the inner universal computation by explicit Cook-Levin and the fixed SAT evaluator, then the outer existential by another fully emitted Cook-Levin instance and the same evaluator. All verifier tapes and reduction overhead included; fixed polynomial exponent p depends on a and the fixed matrix/encoding. This only gives time 2^O(m), hence n^O(k) on the padded family. The substitution of a polynomial-time SAT algorithm in a circuit can likewise be done by ordinary circuitization with fixed polynomial encoded-size exponent d=d(a), but the actual query width is retained. For a circuit with total charged description/wire mass W, SAT-query lengths L_i, sum_i(L_i+1)<=W, the ordinary gate bound is O(W+sum_i (L_i+1)^d)<=O(W^d); this standard substitution is already present in earlier work (cf. U1781). On the chosen H_k this requires W>=n^((k+1)/d-o(1)). Thus a compiler with a common exponent for W would suffice, but neither direct unrolling nor padding proves that compiler.

The more elementary alternative endpoint in sections 2-3 requires only one fixed local CNF decoder, not a Kannan table selector, growing alternation or common decision circuit exponent for NP. To close, derive from the actual SAT algorithm a bound W_m<=2^((1/a-epsilon)m) for ALL sufficiently large genuine YES m of this ONE unary hierarchy source (some fixed epsilon>0). Equivalently for one fixed k, a witness circuit upper bound c_k n_k(m)^b with b<k/a suffices. No need to efficiently find the witness circuit: the nondeterministic guess plus actual SAT check is enough. That would be a contradiction by section 2. The general easy-witness shortcut fails by section 3. A genuine source-specific theorem must supply the compact assignment to the actual Cook formula including its auxiliary variables; small decision circuits, membership in E under collapse, or merely fast per-clause construction do not. END MARKED CONTRADICTION.

## 5. Exact finite audit and failures

Executed JS finite tests, 121,684 comparisons, zero assertion failures:
- 32,832 exact BigInt length-map injection/inverse checks (k=1..64, m=512..1024).
- 80,660 integer budget checks (a=1..20, m=64..4096): a*floor((m-2ceil(sqrt m))/a)<=m-2ceil(sqrt m)<a*(floor((m-2ceil(sqrt m))/a)+1).
- 8,192 literal-violation checks: every triple of signed literals over four variable labels (512 possibilities, including repeated or complementary literals), every 16 possible Boolean assignment table. Exact direct clause satisfaction equals negation of compiled violation.

Pseudocode reproduction: for each k,m compute n=2^(m div k)+(m mod k); assert increasing and exact inverse. For each a,m compare integer cap exponent. For each clause code in 0..511 take three 3-bit literal labels l; for table in 0..15 compute bits ((table>>(l>>1))&1) XOR (l&1); assert OR(bits) is NOT AND(NOT bits). These finite tests do not execute the full JMV construction or establish the asymptotic hierarchy result.

Countercontrols: (i) Merely guessing a compact native nondeterministic choice tape is not sufficient: its deterministic verification can still have the full 2^m clock. The chosen witness includes all auxiliary tableau constraints. (ii) A guessed length-specific decision bit or nonuniform advice could accept both YES and NO lengths; the explicit UNSAT violation check is what guarantees soundness. (iii) Directly padding input length n to n^k and citing SAT's fixed exponent yields n^(ak), not an exponent independent of k. (iv) The hard YES subsequence is infinite, not proved density-one or all lengths. A compiler working only on an unrelated infinite subset need not contradict it. (v) No claim of a uniform algorithm for locating the hard subsequence. (vi) The alternate endpoint is not the unchanged U2184 Q1; no transfer of the new witness floor to every high verifier of that family. Its relevance is the explicitly authorized new CACC/UECC objective. U2184/U2260 retained as previously scoped implications, not needed in the new proof.

## 6. Barrier audit and next smallest target

Li's source theorem explicitly relativizes. The ordinary Williams/JMV verification uses a true circuit for a local computation, then ordinary SAT on the composed violation predicate. It cannot be silently transplanted to arbitrary external oracle computations as ordinary Boolean gates. The relative collapse countermodels of U2284/U2383 are consistent with that limitation; no demonstrated nonrelativizing closing implication follows from the present theorem. No constructive large useful truth-table property in the sense of natural proofs is asserted; no algebraic oracle extension argument is supplied. No ETH/SETH, cryptographic hypothesis, exact #SAT, or additional collapse is assumed.

Next smallest target: for the fixed hierarchy machine and its actual local decoder D_m, try a SOURCE-SPECIFIC compiler from the fixed SAT algorithm to one ordinary satisfying-assignment circuit on each genuine YES m, with exponent strictly below 1/a on the exponential scale. Quantify the cost of recovering auxiliary tableau bits separately from native choices. Alternatively target a direct joint SAT-oracle circuit for the fixed Li source with subexponential total charged wire mass; only use a fixed k after the solver exponent is fixed. Both remain open. The generic small-decision-to-small-witness inference is now explicitly rejected. The established hierarchy endpoint is simpler than Kannan selection; there is no evidence it is easy to achieve. No P versus NP separation.
