# Local guard-induction negative moment
2026-12-12 18:10:04 UTC iteration identifier | A4 | scoped unconditional compiler and explicit strict-clock example; P versus NP OPEN.

## 1. Intake and dependency
Read AGENTS.md, relevant registry entries and tail through U1851, selected current README, original [U0341–42 ABRM](../../closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md), [U0465 PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [U1838 guarded Skolem](2026-12-12_171323Z_guarded_skolem_negative_moment.md), [U1850 integer transport](../A1_canonical_source/2026-12-12_175625Z_indexed_integer_transport_negative_moment.md), [U1851 guarded transcript normalization](../A2_authenticated_history/2026-12-12_180405Z_guarded_transcript_normalization.md), [U1839 countermask cover](../A5_diagonal_proof_audit/2026-12-12_171510Z_countermask_cover_priority.md), and pnp [GD11](https://github.com/j15marti/pnp/blob/main/research/hcl201/guarded-dag/2026-11-24_1100_GD11.md). Reviewed relevant summaries of U1843/U1846/U1847/U1848/U1849. Targeted reading, not full index or interpreter recertification. U1851 provides a global preparation-sized mismatch; the next step is to avoid raising that full length to gamma, without discarding source binding. No priority claim for propositional reasoning, induction, or Tseitin gate constraints. This is an interface-specific composition, not a new general proof system.

Primary literature: Cook–Reckhow, https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf (printed p.37, propositions 1.1 and 1.4 visually inspected), relates polynomial proof bounds to class collapse but gives no source-clock exponent. Buss–Williams, https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/ (author abstract verified), is about joint deterministic time-space restrictions, not this NTM. Baker–Gill–Solovay https://doi.org/10.1137/0204037 (publisher abstract); Razborov–Rudich https://eccc.weizmann.ac.il/report/1994/010/ (original abstract); Aaronson–Wigderson https://www.scottaaronson.com/papers/alg.pdf (first page visually inspected).

## 2. Local guard-induction theorem (unconditional)
Fix d>=3, complete N-bit x, H=N^(d-1). Retain U1851's actual normalized fixed ordinary source, including its conservative preflight guard G and shared outer witness w. Define E_G(x)=exists w [G(x,w) AND all genuine emitted F_i(x,w) UNSAT]. The exact eligibility contract of U1851 is needed for identification with native acceptance. No identification with a different timeout-only program is made.

For the following scoped compiler require fixed physical output slots with known capacities l_i (active flags and variable lengths allowed, authenticated), total capacity P=sum_i(l_i+1); a variable-layout source is allowed only if its actual demultiplexing and capacity costs are also paid. Let A be the fully charged preparation cap including x,w, output and adaptive log. Guess a common explicit circuit bank Y_i(w,trace) selecting one legal assignment for each active emitted residual; widths, padding and index validation are mandatory. There is no requirement to select a globally failing task. Y_i cannot depend on its own evaluation wires. It may depend on the whole authenticated preparation trace; charge all copies and ports.

Construct a common Boolean variable set v containing w, preparation trace and its validator's internal gates, the Y_i output wires, and each active slot's evaluation trace and validator wires. Build an explicit bank C of bounded-fanin local predicates:
 (a) gate equations and success output=1 of the exact U1851 preparation validator, binding the actual x and actual eligible output;
 (b) gate equations of each Y_i and legal input-width/padding conditions on active slots;
 (c) gate equations and active-implies-valid conditions for each actual slot's evaluation validator at Y_i's assignment, and active-implies-output=0.
The slot evaluator uses the actual emitted gate records; canonical valid gate IDs, predecessor order and exact read routing are checked, as in U1851. It has length soft-O(l_i+1) with the corresponding assignment/input ports charged. Circuits for gate equations are expressed as local constraints on named wires, not expanded functions of the outer witness. Sorting networks can implement dynamic local read consistency; padding/format and actual slot matching are charged. Include any additional source equivalence or preflight obligations needed by the actual fixed code. If not implemented, they cannot be silently assumed.

For every eligible w with all F_i UNSAT, there exists one COMMON v satisfying every C_j: take the true successful preparation transcript, evaluate all supplied Y_i on it, and use the actual gate/evaluation values. Valid widths must be guaranteed by the chosen interface or proved separately. In particular, reject a candidate Y_i that can produce an illegal active assignment, unless its outputs are total by construction (e.g. canonical truncation to the actual width). To simplify, use fixed input widths per slot and ignore authenticated padding bits, so legal assignments are automatic. This necessary-extension property, not completeness of arbitrary invalid trace checks, is the soundness invariant.

Let I_1,...,I_k be supplied ordinary Boolean predicates on the same named v, ending I_k=0. For each t supply an earlier-parent list P_t subset {1,...,t-1} and a list J_t of genuine atom IDs. Verify the ordinary residual
 E_t = (AND_{u in P_t} I_u) AND (AND_{j in J_t} C_j) AND NOT I_t
 is UNSAT. Empty conjunction=1. Predicate IDs and topological ordering must be authenticated; every shared wire uses its exact global ID, then a consistent local renumbering. I_k must literally be zero. All copied atoms and predicate circuit descriptions are charged.
THEOREM: these local checks imply E_G(x)=0. Proof: if an eligible all-UNSAT w exists, choose its common extension v satisfying C. Induction on t makes each I_t true on that SAME v; I_k is false. Contradiction. Dropping guard atoms is safe for soundness but can prevent the induction; inserting a guessed stronger guard without authenticating necessity is unsound. No independent witness per atom and no universal-then-existential certificate guess.

Uncapped completeness: if E_G=0, for every genuine eligible w at least one actual slot is SAT. Choose Y_i to output a satisfying assignment whenever its actual F_i is SAT, and an arbitrary legal assignment otherwise. Finite truth-table circuits on w and genuine preparation traces exist; off-domain behavior arbitrary with legal output widths. The resulting C has no satisfying assignment, since an eligible w would have a SAT slot with evaluation output 1. If there are no eligible w, the preparation guard already excludes all v. One relay node I_1=0 with every atom suffices. This proves only finite completeness, not compact Y_i, small guards or short induction existence.

## 3. Full resource ledger and direct moment
Let B_Y be the actual physically encoded assignment bank and all its port wiring. The global atom bank (not a global UNSAT query) has size soft-O(A+P+B_Y) by U1851's explicit trace and sorting construction and per-slot evaluation routing. All gate names and input/output ports count. The compiler builds this bank once, not once per local verification residual. For each local residual let L_t count the full copies of its atom descriptions, parent and child predicates, wire IDs and conjunction gates. Use ABRM's paid adaptive read log and sorting to authenticate bank lookups, variable renumbering and exact copies. This gives ordinary nondeterministic bit-time soft-O(Q+sum_t L_t) for compilation, where Q includes N, all input/witness/bank acquisition, actual preparation/source binding, all proof descriptions, copying, routing, metadata and failed work on the clocked implementation. No cost of evaluating arbitrary indexed circuits is hidden; use physical copies or charge actual decoder time. If an implementation of a more general layout exceeds the bank bound, replace A,P,Q by actual costs.

The unconditional local verification bound is soft-O(Q+sum_t min(D_t,2^r_t L_t)), with r_t the free bits actually used in E_t, not all v, and D_t only a registered exact structural solver. Additional source-authentication residuals count in the same sum. An actual ordinary branch cap T0 bounds failures as well as successes. Work space O(T0) and CM_work=O(T0^2) follow on that SAME local-write machine, including resets, not from independent simulations; including input footprint adds N. No claimed stronger Williams region crossing.

MARKED CONTRADICTION ONLY: assume NP=coNP. Choose actual fixed ordinary Circuit-UNSAT recognizer and all-branch exponent gamma BEFORE d. The local moment becomes
 T=soft-O(Q+sum_t min(D_t,2^r_t L_t,L_t^gamma)).
For alpha bounding Q and exponent bins (nu_j,ell_j,rho_j,delta_j) for counts, length, log challenge width, structural time, beta_gamma<=max_j[nu_j+min(delta_j,rho_j+ell_j,gamma ell_j)] with all bins and overhead charged. This avoids a single global (A+P+B_Y)^gamma term if the actual local relay is cheap. A negative receipt may certify one absent raw mode in U1839; all other positive and absence costs must be added, including deduplication setup. If one fixed sound uniform complete admission scheme has max(alpha,beta_gamma)<d-1 and vanishing missed DISTINCT accepted external-input mass infinitely often, U0341–42 plus U0465 give a fixed positive-density self-prefix contradiction. U1839 has its separate receipt-selector coverage target and costs, not automatically implied by this compiler. END MARKED CONTRADICTION.
No claim that the local relay exists affordably on that prefix. Indeed any fully unconditional subcritical sound complete admission would contradict U0465 already. IHD does not acquire a deterministic one-block verifier from this universal check; retain its appropriate one- versus two-slowdown hypotheses.

## 4. Explicit genuine adaptive program: strict slack, no fixed failing slot
For each fixed d>=3 let K=N^(d-2), B=N, witness w in {0,1}^B. The fixed preparation program starts a=0, s_0=0. At i=0,...,K-1 read actual b_i=w[a], set s_(i+1)=b_i XOR (i mod 2), update a=(2a+b_i+1) mod B. Emit ordinary one-input residual F_i(z)=[s_i=0 AND s_(i+1)=1] AND [z=b_i]. Finally set s_(K+1)=1 and emit F_K(z)=[s_K=0 AND s_(K+1)=1] AND [z=0]. The actual loop emits constant-size gate templates with these hardwired bits; the source is its fixed code, not a guessed replacement. Full x scan and exact prefix match are charged. The normalized native program guesses w, runs this preparation with ABRM authenticated adaptive read records and deterministic conservative preflight, and verifies all residuals UNSAT by constant-arity exhaustive checking. Every branch has a hard cap with exponent strictly between d-2 and d-1 (with d=3, between 1 and 2); all genuine preparations and checks fit eventually, including common-tape normalization. This is one specified ordinary nondeterministic machine for each d. The abstract addressed read is implemented by U0341 exact sorting, not free oracle access.

The source-specific necessary atoms are s_0=0, s_(K+1)=1, and for every actual emitted slot its evaluation at z=b_i (final z=0) has o_i=(NOT s_i) AND s_(i+1), with o_i=0 required under eligibility. These are direct consequences of the actual hardwired emitter and actual gate evaluation, not assumptions of arbitrary local trace equivalence. The record fields, loop endpoints, state reuse and template layout are all fixed by the code; all other read/address constraints may be retained in the bank but need not be copied into the relay, since this consequence holds for arbitrary reply sequences. The certificate is explicitly emitted by a uniform scan of the loop indices. Set I_i=[s_i=0] for 0<=i<=K+1, first prove I_0 from the initial atom, then for i=0..K use I_i, o_i=0, and the genuine gate equation to imply I_(i+1). Final atom s_(K+1)=1 and I_(K+1) imply false. Each residual is constant-arity with O(log K) encoded IDs; each has an exact constant truth-table check (plus physical read/format overhead). No global choice of first failing slot. There is no fixed slot that is SAT on all w: the all-zero and all-one witnesses give complementary intermediate s_i and at each internal adjacent pair at least one has no rise; the first and last slots likewise fail on one of those witnesses. This is a genuinely adaptive example but easy globally.

On the actual source-bound negative receipt implementation Q=soft-O(N+K), sum local exact costs=soft-O(K). The all-branch verifier can be clocked at N^(d-2+epsilon) for any fixed 0<epsilon<1 (for large N). Thus negative certificate verification T=N^(d-2+o(1)) and strict slack below H for the specified source; same-run S_work<=T0, CM<=T0^2. The physically materialized global trace guard of U1851 has length at least Omega(K) in this implementation, so its generic collapse-mode upper estimate is N^(gamma(d-2)+o(1)); the local estimate is N^(d-2+o(1)) even if the local checks use L_t^gamma for any fixed gamma. This is a comparison of declared upper bounds, NOT a lower bound for U1851 or a claim that a global structural verifier cannot also recognize this easy family. The self-prefix coverage of the actual final admission machine is not obtained.

## 5. Hostile controls and executed finite tests
Omitting any propagation step from the example allows a sequence with its unique rise there. Independent per-step witness assignments also admit local zero-output constraints without a common valid trace. Inserting a false atom (e.g. s_0=1 alongside the genuine s_0=0) proves arbitrary absence, so necessity must be established. An arbitrary circuit may need one large guard or a large predicate; local gate arity alone does not imply a small refutation. A single constant-zero genuine residual is an eligible all-UNSAT example (assuming successful preflight), so no authenticated relay can refute it. Exact checks cannot create compact Skolem functions or interpolants.

Executed Python:
```python
from itertools import product
traces=checks=0
for n in range(1,7):
 for k in range(1,7):
  for w in product(range(2),repeat=n):
   a=0;s=[0];replies=[]
   for i in range(k):
    b=w[a];replies.append(b);s.append(b^(i%2));a=(2*a+b+1)%n
   s.append(1);replies.append(0)
   outs=[int(s[i]==0 and s[i+1]==1) for i in range(k+1)]
   assert any(outs);traces+=1
   for i,o in enumerate(outs):
    assert not (s[i]==0 and o==0 and s[i+1]==1);checks+=1
seqs=0
for k in range(13):
 for s in product(range(2),repeat=k):
  ss=(0,)+s+(1,)
  assert any(not a and b for a,b in zip(ss,ss[1:]));seqs+=1
local=0
for a,b,o in product(range(2),repeat=3):
 guard=(o==((1-a)&b))
 assert not (guard and o==0 and a==0 and b==1);local+=1
missing=0
for k in range(1,33):
 for j in range(k):
  ss=[0]*(j+1)+[1]*(k-j)
  assert len(ss)==k+1
  assert all(not(ss[i]==0 and ss[i+1]==1) for i in range(k) if i!=j)
  missing+=1
print(traces,checks,seqs,local,missing)
```
Output 756 3402 8191 8 528. Finite tests, not an executable multitape benchmark, formal certification of the native interpreter, or evidence of general compactness.

## 6. Next smallest target and barrier audit
Extract from the actual normalized final self-selector's adaptive preflight and output semantics one source-bound necessary atom bank and a small predicate relay for an absent incoming mode, with total paid Q and direct moment below H. A possible first target is a selected-mode rejection certified by local monotone budget bounds plus local counterassignment outputs, not replay of every collapse-verifier branch. A raw mode with a feasible preflight and all genuine residuals UNSAT cannot be refuted; an expensive semantically eligible mode cannot be declared absent without using the exact guarded eligibility definition. Then independently prove availability of a surviving affordable positive receipt on the actual selector. This iteration has not proved either canonical compact relay acquisition or distinct-input coverage.

The relay logic relativizes given authentic local atoms; the explicit ordinary transition compiler does not certify arbitrary oracle answers. This is no demonstrated nonrelativizing separation. No large constructive circuit-hardness property in the Razborov–Rudich sense is proved and their cryptographic premise is not assumed. No nonalgebrization result. No ETH/SETH, oracle or cryptographic shortcut. The remaining proof challenge is existence and coverage, not a newly proved unrestricted resource exclusion. P versus NP remains OPEN.
