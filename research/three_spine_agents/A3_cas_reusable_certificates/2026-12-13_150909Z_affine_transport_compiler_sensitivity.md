# CAS-A3: Compiler sensitivity of affine-menu acquisition
UTC iteration identifier 2026-12-13 15:09:09. P versus NP OPEN. Conditional diagnostic counterexample, not an unconditional separation or a literature-priority claim. No new unconditional registry entry: the counting ingredient is U2173 and the new compiler construction uses the marked collapse hypothesis.

## 1. Intake and exact target
Read AGENTS.md, targeted current README and registry tail through U2185; opened originals U2002, U2003, U2155/56, U2171, U2173, U2179, U2184; pnp README and original U1063. Targeted inspection, not archive-wide recertification. U2185 registry notes the sparse-core countercontrol; no independent recertification of its full proof. U2184 fixes diagnostic descriptor families before the eventual verifier code. The previous U2171 run proposed constructing the affine coefficient generator on those actual sources. Test first the stronger tempting acquisition inference: a polynomial-time residual verifier with short witnesses and a regular locally indexable tableau under collapse automatically admits a small shared affine menu with cheap coefficient access. This is false even if the residual relation and its witness lengths are unchanged by the compiler. The counterexample concerns the mandatory whole-tableau format, not a lower bound for an optimal compiler or for general decision.

Original sources:
- U2003 https://github.com/j15marti/pvsnp/blob/c9383b627f34e2b112f7415454c23f89ac3b1fd7/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_041537Z_hybrid_semantic_challenge_tail_trading.md
- U2002 https://github.com/j15marti/pvsnp/blob/56521086a6e6a8ac4bb3e7896f25d1cca2de0ff9/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_040756Z_owner_deleted_inverse_minor_relay.md (checked matching-domain minor relay, no transfer to arbitrary tableau).
- U2155/56 https://github.com/j15marti/pvsnp/blob/ff03aa336ee7d008dcb2ddcfa44f39c80c862423/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_130748Z_virtual_dual_transport_source_read_floor.md
- U2171 https://github.com/j15marti/pvsnp/blob/5b58cfdc9e441f34eab05d5676927a2af30f8e58/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_140644Z_affine_menu_span_dual_transport.md
- U2173 https://github.com/j15marti/pvsnp/blob/6988eddd7c15d435e62f9bb120716789faf3e922/research/three_spine_agents/A5_cas_forbidden_region/2026-12-13_141544Z_clocked_witness_decoder_floor.md
- U2179 https://github.com/j15marti/pvsnp/blob/789617ca8c6599f627f04e2f58335b1555678918/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_144431Z_sound_prefix_proposal_local_descent.md
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2185 https://github.com/j15marti/pvsnp/commit/9a27e3b2097ce5a579a29a1f2dbdfeb0abba6bfe (registry only).
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (fractional cost accounting, not outdated SAT frontier).

Primary literature: Cook 1971 tableau proof, printed pp2–3 https://www.cs.cmu.edu/~15455/resources/Cook1971-complx-thm-proof.pdf; FLMV Theorem 2.1 and Corollary 7.12, printed pp4–5,27 https://lance.fortnow.com/papers/files/tst.pdf; Williams Theorem 5.2 printed A:21 https://people.csail.mit.edu/rrw/automated-lbs.pdf. Relevant pages visually checked. Classical Hamming volume and lexicographic prefix search credited, cf Krentel https://hdl.handle.net/1813/6674. No exact counting solver assumed.

## 2. Unconditional seed/advice flattening observation (reuse of U2173 counting)
Fix a universal deterministic ordinary bounded-word interpreter I, with paid polylogarithmic simulation overhead for any fixed bounded-word indexed algorithm, charged code and read-only advice record, fresh workspace and default 0 on malformed/timeout. Let N be a positive physical table length and V a clock; r=floor(N/16). For each record c of exactly r bits define f_c(i)=I(N,V,c,i) at clock V. Its fixed code may also recover M or other physical parameters from the record. The Hamming volume bound gives
  |union_c Ball(f_c,floor(N/4))| <= 2^r sum_{j<=floor(N/4)} binom(N,j)
  <= 2^((1/16+H_2(1/4))N) < 2^N.
Thus some N-bit table t is farther than floor(N/4) from every decoded table. This is the counting ingredient already credited to U2173. No efficient construction asserted here.

Suppose a particular authentic virtual residual forces t in designated tableau variables whose addresses are computable in polylog M from M and a table index i. On a fixed physical challenge Q, a successful U2171 menu would provide A,K and a single seed a. Serialize x,A,K,Q,a and fixed generator/interpreter metadata into a read-only record c. It is legitimate to include the ENTIRE original x, not just its descriptor, for this extraction. If the serialized record length is <=r (use a self-delimiting layout with polylog overhead), and one table bit can be computed from its tableau address in <=V charged interpreter steps, t equals f_c. Contradiction. The extraction evaluates the returned affine coefficients on the fixed successful seed; it never finds that seed, checks SAT, compiles F, or acquires a witness. It is enough that a seed exists. Any nonlinear menu with equally cheap indexed evaluation also fails this test. Independent seeds per clause are not allowed. This flattening concerns one actual challenge and imposes no uniformity of chosen seeds across distinct challenges.

## 3. Marked contradiction attempt: collapse does not eliminate this compiler sensitivity
ASSUME P=NP solely for the following attempted closure and countercontrol. Fix one actual ordinary polynomial algorithm for the fixed Sigma2 language
  EXT(1^N,1^V,prefix) = exists t in {0,1}^N extending prefix
    forall c in {0,1}^floor(N/16): distance(t,f_c)>floor(N/4).
For each c the exact comparison uses N clocked executions and ordinary counting in time polynomial in the explicitly unary N,V. Fixed word/address convention, record parsing, timeout and every bit comparison paid. The language is Sigma2^P by definition; under the marked assumption the actual decision implementation has some fixed finite polynomial exponent p. Fix it before selecting scales. Lexicographic prefix fixing with N ordinary calls constructs the lex least hard table h(N,V); each call has physical length O(N+V), so total work is polynomial with the ACTUAL p, not presumed small. This is qualitative PH collapse only, no free oracle and no #SAT.

Take original length M, N=M^2, V=M^2. Define h_M=h(N,V). Use an arbitrary fixed ordinary U2171 residual witness verifier B(x,A,Q,w), with polynomial clocks and physical w length, and construct B^dagger:
  1. Run B exactly. Reject if B rejects.
  2. On acceptance, run the above ordinary hard-table constructor, using M from the actual input format.
  3. Write h_M to a reserved tape region with known addresses, return head to the accept marker, preserve this region, and accept; pad with absorbing steps to one fixed sufficient polynomial clock T=M^b.
The actual b depends on p and B and includes unary construction, N calls, output, tape clearing/copying and the ordinary TM simulation. No claim of b<=1.7 or subcritical peak workspace. All these costs reside in the VIRTUAL residual computation, whose fixed finite polynomial clock U2171 allows. They are not attributed to a native controller or deterministic low verifier. Its own mutable peak <=poly(T) (or <=T for the fixed single tape), cumulative space-time <=O(T^2) on that same tape realization. Use a designated one-bit symbol at each reserved position, one simple computable tape address per i. Source/authentication, actual original M, original witness bounds and acceptance relation are unchanged: for all x,A,Q,w, B^dagger accepts iff B accepts.

Use U2171's regular local Cook tableau for this fixed B^dagger, final row after all accepting runs have stored the table. It is still fixed bounded-width, exact, polynomial in M and bit-locally indexable with O(log M)-bit indices. The hard table is NOT included as constants in its generator; all entries are determined by authentic transitions. Legal initial row binds actual x,A,Q,w. The final row has the preserved designated region and accepting marker, hence every satisfying assignment exposes h_M. Its designated bits are available with constant-many local variables at addresses computable in polylog M. It has a satisfying assignment whenever the original residual does.

Suppose a uniform U2171 coefficient generator has shared bank size <=M^(.8+o(1)), physical A,Q and antecedent resources <=M^(.8+o(1)), local seed m<=M^(.05+o(1)), per selected clause coefficient acquisition <=M^(.8+o(1)) (in particular per-variable <=that cap on actual occurrences). Every designated variable occurs in the actual regular tableau; can locate a canonical clause occurrence by its address in polylog M if needed. Grant the decoder the entire original x (M bits), all those bank/challenge/seed bits, and fixed code. The total record is M^(1+o(1)) < floor(M^2/16) eventually, even with self-delimiting overhead. Per table bit cost is M^(.8+o(1)) after evaluating the at most m+1 coefficients, far below V=M^2, including universal simulation. A successful seed gives exactly h_M, contradicting section 2. In fact no decoded table within quarter Hamming distance is possible. Arbitrary finite caps on bank size and decoding time can similarly be defeated by choosing fixed powers N=M^a and V=M^d strictly larger than those exponents (and a>1). The decision implementation for EXT was fixed with unary scale parameters BEFORE selecting a,d. This is one fixed uniform padded residual machine for each chosen cap, not a varying exponent or source-dependent program.

This refutes the generic proposed acquisition inference within the marked assumption: polynomial residual decidability, short original witness, authenticated regular virtual indexing and even a compact high-inductive bank do NOT guarantee the U2171 menu for an arbitrary exact residual implementation. No contradiction to the marked assumption itself: the extra computation is deliberately irrelevant to the decision and can be removed by choosing B rather than B^dagger. No claim that the original B or an optimal proof format lacks a fast decoder. END MARKED CONTRADICTION.

## 4. Direct implication for actual diagnostic coverage and next target
U2184's direct variant fixes a length-only family Q(m) that defeats each fixed family-sound sublinear Sigma2 NO admission. U2171's e=max(b0,3 delta+chi,4 delta p) under its actual coverage premises would yield e<=.95 for b0,chi<=.8 and delta<=min(.05,.2/p) after fixing the actual SAT exponent. The fixed-family transfer needs only soundness and completeness on the actual family and genuine YES receipt coverage there; no arbitrary raw-source normalization. A missing genuine NO is therefore guaranteed for any actual sound partial admission at those caps. This merely localizes a coverage failure; it is not an independent contradiction or proof of the needed admission.

The padded compiler countercontrol applies even if x is an actual member of that family, and even if the original residual admits an easy witness: the hard final register is independent of x. The high mode and receipt-chain semantics need not change when only the low-mode tableau implementation is padded. It does NOT establish that the intended original minimal/source-local compiler fails on Q(m), nor that U2002's checked-domain inverse-minor relay applies. Do not make arbitrary regular Cook encoding the acquisition target.

Proposed repair / next smallest target: fix an acceptance-relevant residual checker BEFORE compiling its proof format, and prove an original-scale bound on each authenticated record actually needed for accepting witness validation, not the arbitrary computation history of any polynomially equivalent checker. For the padded example, removing the known semantically irrelevant suffix exactly restores B and its previous certificate interface. No generic efficient semantic slicing claimed. A sufficient actual-family lemma remains: for every genuine NO of U2184's fixed direct family there exists one compact A,K, initiation and terminal condition, such that for every actual admissible physical Q a successful small seed (possibly a singleton) generates the actual unpadded authenticated residual record with chi<=.8; every genuine YES has the required sound receipt chain. This is still an unproved source-specific theorem. U2179's canonical descendant localization and U2185's indexed sparse-core mode suggest alternatives that avoid forcing full arbitrary tableaux; their actual-family coverage is not established. The earlier direct .95 and hybrid .88/.968 numerical sufficient exclusions remain valid under their original hypotheses, not achieved here.

## 5. Exact finite audit
Finite toy model only, not the universal interpreter or full compiler. Four 2-bit banks, four 2-bit affine seeds, 16-bit output tables. base=[0x0000,0xffff,0x3333,0xcccc], g1=[0xaaaa,0x5555,0x0f0f,0xf0f0], g2=[0xff00,0x00ff,0x9696,0x6969]. Candidate for k,a is base[k] XOR (g1[k] if a&1 else 0) XOR (g2[k] if a&2 else 0). Enumerate masks of Hamming weight <=4 and take union over all candidates. Results: 16 records, 11 distinct tables, 2517 masks, 24240 covered strings, 41296 uncovered, least uncovered 0000000000011111, minimum distance 5. Exhaustively evaluate toy residual w and padded unit constraints fixing the target table for w=0,1 and all 2^16 tables: 131072 checks, exactly one accepting padded assignment, zero relation discrepancies, zero successful menu entries. Code:
```python
from itertools import combinations
N=16
base=[0x0000,0xffff,0x3333,0xcccc]
g1=[0xaaaa,0x5555,0x0f0f,0xf0f0]
g2=[0xff00,0x00ff,0x9696,0x6969]
tables=[base[k]^(g1[k] if a&1 else 0)^(g2[k] if a&2 else 0)
        for k in range(4) for a in range(4)]
masks=[sum(1<<i for i in ix) for j in range(5) for ix in combinations(range(N),j)]
covered={t^m for t in tables for m in masks}
target=next(i for i in range(1<<N) if i not in covered)
assert min((target^t).bit_count() for t in tables)==5
checks=sat=errors=0
for w in range(2):
    for t in range(1<<N):
        val=bool(w) and all(((t>>i)&1)==((target>>i)&1) for i in range(N))
        errors+=val!=bool(w and t==target)
        sat+=val
        checks+=1
assert (checks,sat,errors)==(131072,1,0)
assert target not in tables
```
No empirical resource extrapolation or end-to-end implementation of the PH-dependent constructor.

## 6. Barrier and scope audit
Relativization: the counting/clock argument can be repeated with a fixed oracle if the interpreter and EXT are consistently relativized; ordinary Cook tableaux for arbitrary oracle answers do not automatically follow. U2058 and U2183 already supply separate collapsing-oracle countermodels. This run supplies no nonrelativizing acquisition lemma. Natural proofs: hard table counting is not an efficiently constructive large useful truth-table property against unrestricted P/poly; its test is coNP at the declared physical clock and construction is collapse-dependent, with no strong pseudorandomness assumption. Algebrization: Boolean affine span and counting do not establish a separation under low-degree oracle extensions; no bypass claimed. Exact source authentication is retained through actual initial bindings and the fixed machine's transitions; no hash or assumed collision resistance. All original native U,S,CM caps remain unproved for general QBF2. No new unconditional index entry is warranted for this conditional diagnostic; earlier results and peers' registry entries are unchanged.
