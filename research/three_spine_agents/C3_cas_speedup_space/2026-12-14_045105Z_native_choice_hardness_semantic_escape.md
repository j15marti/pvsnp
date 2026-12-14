# C3: Hard native second choices on unchanged Q1, with a semantic escape
UTC iteration 2026-12-14 04:51:05. P versus NP OPEN. Scoped implication of one ordinary-decider premise, not an unrestricted lower bound or a proof of high acquisition.

## 1. Intake and load-bearing target
Read AGENTS.md, targeted README and coordination directive, relevant unconditional entries and registry tail through U2390; original U2184/U2260/U2268/U2271/U2275/U2276/U2284/U2364/U2373/U2377/U2379/U2383/U2390 (targeted sections), pnp U1063. Earlier U2364/U2377/U2379 put expensive data into a separately chosen native solver or its symbolic graph. Here ask the stronger and directly source-specific question: can the ORIGINAL complementary game of the unchanged Q1 itself always be witnessed by arbitrarily small indexed nondeterministic circuits under qualitative collapse? Countertest its actual native second-choice tape, without adding dead work to any post hoc solver. Also exhibit a sound decision-only high for the countertest slice. This shows where exact witness reconstruction is stronger than high acquisition.

Sources:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2364 https://github.com/j15marti/pvsnp/blob/08bb6c6df81c6ce8c9ee348123e0674db790ea94/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_025722Z_native_solver_trace_invariance_countertest.md
- U2373 https://github.com/j15marti/pvsnp/blob/e040e632393813df44f19936f956ba1d591d5baf/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_033348Z_certified_graph_selection_common_progression.md
- U2377 https://github.com/j15marti/pvsnp/blob/f9d573064816422efaa28e4f4c0194f9e7921268/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_034341Z_indexed_symbolic_affine_support.md
- U2379 https://github.com/j15marti/pvsnp/blob/32c278da4518717e7294406a9a78a097a1169358/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_035248Z_symbolic_degree_hierarchy_countertest.md
- U2383 https://github.com/j15marti/pvsnp/blob/ea8c32568fc24809a35d72b150b39a88c7ce7c1e/research/three_spine_agents/A4_cas_universal_adversary/2026-12-14_041400Z_all_field_rate_collapse_countermodel.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Primary literature verified: Murray-Williams, On the (Non) NP-Hardness of Computing Circuit Complexity, https://theoryofcomputing.org/articles/v013a004/v013a004.pdf, section 4.3 printed p17 visually inspected (explicit NMCSP membership, not hardness); FLMV https://lance.fortnow.com/papers/files/tst.pdf printed p5 visually inspected (complementary diagonal proof); Impagliazzo-Kabanets-Wigderson, In Search of an Easy Witness, https://publications.ias.edu/node/140, primary abstract checked. Their easy-witness hypotheses are not assumed. Williams 2024 self-improvement https://eccc.weizmann.ac.il/report/2023/082/ revision abstract checked: does not give a fixed-rate speedup from a qualitative polynomial algorithm. No literature-priority claim.

## 2. Native second-choice hardness theorem (unconditional implication)
Fix EXACT U2184 Q1(m), original selector j=nu_2(m), A>1, 0<delta<beta<1, physical M=m^(A+o(1)) and low simulation clock floor(m^A). Its truth equals D'(m)=exists v L_j(m,v) in the normalized bounded Sigma2 interpreter. Consider one fixed ordinary self-delimiting nondeterministic Boolean circuit encoding including every gate, wire, input, witness port and output. A description of length <=s specifies at most one N-bit table T by T_i=exists w C(i,w), where N is a power of two. Invalid descriptions specify none.

Define HARD(1^N,1^s,T) to mean a valid N-bit table with no such encoding of <=s bits. This is a fixed Pi2P language on physical explicit inputs: its complement on valid inputs guesses C and one legal witness per positive row, checks those rows, and universally challenges a negative row and witness. All ports, witnesses, checks and indices have polynomial size in the explicit input; invalid framing handled separately. No circuit-hardness assumption. For N>=4 and s=floor(N/2), fewer than 2^(s+1)<2^N descriptions imply HARD has a witness T at each such N.

Theorem. Suppose ONE fixed ordinary deterministic exact decider A_H for HARD has time O(l^h) for a fixed integer h>=1 in the original bit-charged model (enlarge h for actual model translation and setup). Then there exists one fixed positive-density arithmetic progression of m, on which for all sufficiently large m: (i) Q1(m) is genuinely FALSE; (ii) in its original native complement game, EVERY winning complete second choice at the all-zero first choice has a designated N-bit prefix of nondeterministic circuit description complexity >floor(N/2), with N=M^(1/h+o(1)); (iii) one fixed ordinary family-sound high admission, complete on this slice, has f=kappa=alpha=0 up to subpower factors and an exact empty-common-c same-H low tail with q=0. In particular every fixed r<1/h fails for the native witness representation even if input-specific advice is chosen nondeterministically and the receipt circuit has arbitrary local existential witness inputs. This does NOT exclude the unrestricted high, other source semantics, or any native witness size >=the threshold.

Proof. Fix A_H, h and constants first. Write n=bitlength(m). Set
  k(m)=max(2,floor(A*(n-1)/h)-ceil(sqrt(n))), N=2^k, s=floor(N/2).
These are ordinary fixed-rational binary arithmetic and N=M^(1/h+o(1)); for sufficiently large m, N^h <= m^A / 2^(h*ceil(sqrt(n))). Fix one ordinary Sigma2 low code L_h:
  ignore external descriptor v and dummy own existential choice;
  universal tape T of N physical bits (ignore only declared inert padding);
  write complete explicit (1^N,1^s,T);
  evaluate the fixed A_H;
  return NOT A_H.
The mandatory actual input framing always uses the genuine fixed widths. No free oracle or query to a succinctly specified table. Work of actual branch including witness tape, copying, actual query generation, code and decoder, arithmetic, reset and fixed-code simulation <=O((N^h + m^delta + n)*polylog(m))=o(m^A). Here m^delta generously charges the supplied external descriptor although unused. Native space on this same realization <=soft-O(N^h+m^delta) bits; cumulative writable-bit rounds <=(T_bit+1)(S_bit+1). Original nominal simulation clock is not replaced by a faster one.

Choose any fixed legal dummy Pi3 B0 and its original index j for (L_h,B0). On nu_2(m)=j, fixed-code overhead fits for all sufficiently large m. Thus D'=exists v exists dummy forall T NOT HARD(T)=0, by counting, so Q1 FALSE. The literal complementary native game is forall (v,dummy) exists T HARD(T) with the same ignored padding. Every winning T is hard, including on the legal all-zero universal choice. No new graph or appended computation is involved. A physically encoded ordinary one-sign circuit computing the N prefix bits (possibly with hardwired m and the all-zero choice) of size M^(r+o(1)) would give an eligible circuit after constant pinning and polylog address framing; for r<1/h its encoding is eventually <s. Contradiction. This is true for per-m nonuniform encodings, with any allowed witnesses. If the circuit uses explicit gates for actual Q1 bit generation, their fixed polylog ordinary implementations can be substituted at subpower overhead; a free semantic oracle is not allowed. If a decoder has general time-bounded programs rather than circuit encodings, this circuit-size statement does not bound uncharged runtime. Padding, deleting irrelevant suffix and fixing the challenge are exact projections of the actual witness, not a changed game.

For the decision-only escape, let m0 be a fixed sufficiently large cutoff for the preceding exact simulation. Fix H_slice(m)=exists empty forall empty exists empty R_slice(m), with
  R_slice(m) = (m>=m0 AND nu_2(m)=j).
Sound on the whole unchanged Q1 because it accepts only the proved FALSE slice; complete on that slice. It reads canonical binary m and pays its O(polylog m) arithmetic. No new Q1 source; no generation of T or guessed soundness. Its exact same-H low Boolean factor is R_slice itself, no extra c or SAT. U2260's general compiler can test the exact complement code and decline other codes. This proves q=0 on all winning roots of H_slice. Its coverage is only the selected L_h,B0 progression; the final U2260 (L,complement H_slice) progression need not be this progression and no full high coverage follows. Cutoff existence uses fixed polynomial bound constants; not a uniform algorithm for discovering them from arbitrary code. QED.

The construction works with any ONE fixed finite-block quantified-circuit encoding and its corresponding explicit fixed-PH nonrepresentation predicate instead of NMCSP, provided h is the actual exponent of its ordinary decider. To see membership, universally select a truth-table row, verify the fixed-block circuit value or its complement according to the row sign, pad and merge into a fixed PH prefix with a leading circuit-existence choice; complement gives HARD. This does not give a single uniform unbounded-block predicate in PH. Main theorem only needs the one-sign encoding.

## 3. Marked contradiction attempt and limits
ASSUME P=NP. Fix actual ordinary polynomial explicit HARD, SAT and QBF2 algorithms and their finite exponents h,p,P2, including translations, before choosing k(m) or any representation exponent r. HARD is in fixed PH, so the premise in section 2 is available. The result then rules out generic native-witness acquisition with arbitrarily small fixed exponent: choose any r<1/h. In particular, the frequently proposed step “choose r arbitrarily small after p and then invoke collapse for compact native response recognition” is not valid. The failure of this particular inference occurs in the literal native game on a genuine FALSE slice, not in an artificially padded controller.

It does not follow that every r<1/p fails: h can exceed p. It does not follow that native witness recognition is necessary for an arbitrary high H, as the explicit H_slice demonstrates. Nor does the theorem provide all-FALSE H; H_slice rejects all other codes. The exact native complement on whole Q1 remains the U2284 baseline f=1 up to subpower, kappa=0, alpha<=1. The collapse-dependent full physical QBF2 algorithm has time M^P2 including generation, not the strict high clock. For a proof-certified graph H_C of U2373, a favorable graph may simply implement the semantic slice, and its signed support need not determine T. This is why we cannot use the result as an arbitrary H_C root lower bound. END MARKED CONTRADICTION.

Next smallest target: find an ordinary sound semantic acceleration of the actual U2184 bounded interpreter, not a theorem about compact reconstruction of all of its native witnesses. U2284's fixed-rate inclusion remains the precise all-FALSE milestone. A finite portfolio including the slice above can cover it with negligible cost; no coverage of the final code progression has been proved. On any proposed complete H, preserve exact R_H before invoking U2260/U2268/U2271. No new unrestricted lower bound, deterministic FLMV crossing or separation.

## 4. Adversarial exact audit (executed)
Enumerated all one- and two-gate AND/OR/NOT programs using 3 index bits, one witness bit, constants, and earlier gates. Existentially projected the witness bit for each resulting truth table. 8,268 generated gate records, 40 distinct representable 8-bit tables, 216 unrepresented tables. Independently verified native complement wins for every tested dummy choice while low universal test of representability fails. Exhaustively enumerated every subset of the sixteen 4-bit tables of cardinality <=7 (26,333 families), confirming each has an unrepresented table. These finite controls use gate count in the first experiment, abstract description-count cap in the second, not the asymptotic physical encoding. No actual compiled Q1 large-length benchmark or HARD runtime measurement claimed.

Reproducible Python:
```python
from itertools import product
n=3; N=1<<n; M=1<<(n+1); mask=(1<<M)-1
base=(0,mask)+tuple(sum(((i>>j)&1)<<i for i in range(M)) for j in range(n+1))
def ops(p):
    for a in p: yield mask^a
    for a,b in product(p,repeat=2):
        yield a&b
        yield a|b
def proj(v):
    return (v & ((1<<N)-1)) | (v>>N)
represented=set(map(proj,base)); descriptions=0
for g1 in ops(base):
    descriptions+=1; represented.add(proj(g1))
    for g2 in ops(base+(g1,)):
        descriptions+=1; represented.add(proj(g2))
hard=set(range(1<<N))-represented
assert hard and all(t not in represented for t in hard)
assert not all(t in represented for t in range(1<<N))
assert all(any(t in hard for t in range(1<<N)) for _ in range(4))
print(descriptions,len(represented),len(hard))
checked=0
for family in range(1<<16):
    if family.bit_count()>7: continue
    assert any(not (family>>t)&1 for t in range(16))
    checked+=1
print(checked)
```

## 5. Audit
Model: original uniform bit-charged bounded-word indexed U2184 interpreter, all encodings and choice tapes physically bounded; no free external query access. Same-machine time/space/cumulative-bit-round bounds above are conservative, not separate circuit-move claims. Counting and local simulation are classical and do not supply a nonrelativizing step; oracle circuit grammars need separately matched encodings and costs. U2383 gives a separate all-field length-charged countermodel to generic rate collapse; no transfer to ordinary oracle-free QBF. No new algebrization bypass. No natural-proofs claim: explicit table property is large and in Pi2P, but the scoped implication neither constructs a hard ordinary NP language nor assumes cryptographic hardness. No ETH/SETH, #SAT, or unrestricted solver restriction. Repository review targeted, not archive-wide. P versus NP remains OPEN.