# CAS-B4: Robust hard-receipt PCP wrapper, an acquisition countertest
UTC run identifier 2026-12-14 09:33:56. P versus NP OPEN. Unconditional finite counting/PH classification and wrapper implication; ordinary source wrapper instantiated inside marked P=NP attempt only. No literature-priority claim.

## 1. Intake and target
Read current AGENTS.md, shared directive, relevant registry and tail through U2461, targeted original U2184/U2260/U2268/U2271/U2275/U2276/U2412/U2449/U2458/U2459 and pnp U1063; full shared PIAC library note (467 lines). This is not archive-wide recertification. The current actual U2412 V is a source-correct local PCP, but its compact one-sign proof acquisition remains missing. Test the proposed inference that perfect completeness, efficient local reads and P=NP together suffice for generic compact proof acquisition. Do not substitute this deliberately harder verifier for the literal U2412 V in a claimed closure.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2458 https://github.com/j15marti/pvsnp/blob/f27c4a56e9a9d6ff98c5d1726bdd88e7dd0c26ee/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-14_091249Z_piac_protocol_description_hard_family.md
- U2459 https://github.com/j15marti/pvsnp/blob/701538448db5cb5119e213279471fe5024d6b707/research/three_spine_agents/A5_cas_forbidden_region/2026-12-14_092043Z_piac_bounded_policy_protocol_hardness.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (explicit physical channels and strict fractional recursion only).
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Ben-Sasson, Goldreich, Harsha, Sudan, Vadhan, Short PCPs Verifiable in Polylogarithmic Time, https://www.wisdom.weizmann.ac.il/~oded/p_bghsv2.html ; Williams, Towards NEXP versus BPP?, https://people.csail.mit.edu/rrw/nexp-v-bpp.pdf Theorem 3, PDF pp.3–4 visually inspected. Use actual ordinary language with small explicit input, perfect completeness, constant soundness, and polylog verification for exponential clocks. Classical Kannan counting, Hamming volume, existential witness semantics and independent amplification credited.

## 2. Robust one-sign table with fixed-PH explicit prefix extension (unconditional)
Fix one ordinary bounded-fanin circuit encoding counting every input and witness port, gate, index and fixed data bit. Each legal description D of length <=S on L public bits and at most S private witness bits denotes F_D(x)=exists w D(x,w). Let N=2^L. The number of possible distinct one-sign tables is at most 2^(S+1) (includes shorter codes, invalid codes ignored). A Hamming ball of radius floor(N/4) has size <=2^(H_2(1/4) N), with binary entropy H_2(1/4)=.811278... . Consequently if S+1 < (1-H_2(1/4))N, there exists a table Y at distance strictly greater than N/4 (integer radius) from EVERY legal F_D. Fix lexicographically first such Y, or all-zero fallback when no such Y exists.

One fixed ordinary Sigma3^P language EXT(1^N,1^S,L,prefix) asks whether a robust table extends the given physical prefix; malformed parameters reject. Proof: for given Y, existence of a description within radius floor(N/4) is Sigma2. Existentially guess complete D, a physical N-bit selected-coordinate mask J with at least N-floor(N/4) selected positions, and padded witnesses w_j for all selected Y_j=1 coordinates. Universally choose an index j and one legal padded candidate witness w; for selected Y_j=1 verify D(j,w_j)=1; for selected Y_j=0 verify D(j,w)=0. Mandatory syntax and mask cardinality checked, illegal optional indices may pass only after validation. On selected bits this is exact agreement, and the unselected bits are immaterial. Full witness list costs O(NS) bits, and the matrix uses ordinary polynomial time in the complete explicit unary parameters and table. Thus robustness is Pi2; existential full table extension gives Sigma3. No exact #SAT, and no claim of short-descriptor PH membership. The language is fixed for all L,N,S, even when a later parameter changes their ratio.

## 3. Independent hard-bit wrapper lemma (unconditional finite implication)
Let V(m) be any proof-oracle verifier with static proof P0, perfect completeness for genuine FALSE Q1 and soundness <=1/8 for TRUE. Suppose G(m,x,b) has a fixed local proof verifier U with perfect completeness iff b=Y_m[x], and soundness <=1/8 for an incorrect bit. Use disjoint proof-address tags for P0, an auxiliary table A(x), and independent U-proof slices indexed by (x,b). Define W(m) as follows:
  Run actual V on its tagged original region with original uniform coins.
  Twice independently:
      Choose uniform x from {0,1}^L.
      Read b=A(x) from the fixed static proof.
      Run U on explicit (m,x,b), using independently uniform coins,
      redirecting each reached U-proof address to the slice (x,b).
  Accept iff all three calls accept.
Every lookup is a real proof read, with static global proof; no free reads in subsequent ordinary high matrix. On FALSE Q1, choose P0 perfect and A=Y_m, and for every x the correct slice perfect; all regions independent, so W perfect. On TRUE, W score <=V score <=1/8 for every static proof. For any fixed static proof, let e=dist(A,Y_m)/N. One auxiliary call succeeds with probability <=1-(7/8)e. Since proof fixed and its two complete coin tapes independent, W score <=(1-7e/8)^2. If e>=1/4, this is <=625/1024=.6103515625 <2/3. Hence any static W proof scoring >=2/3 must be within Hamming fraction <1/4 of Y_m. More exactly e <= (8/7)(1-sqrt(2/3))=.209718... . No claim of efficient computation of the score.

The lemma covers arbitrary adaptive U,V, malicious proof slices, correlated contents, and arbitrary static proof representation; only random tapes independent. If all proof bits are represented by one-sign circuit B(j,w) of physical encoded length R, restriction to A addresses by hardwiring tag and copying/padding x ports gives legal D with length O((R+L+address_width+1)polylog(R+address_width+2)), including every witness port. This is a circuit syntax transformation, not a SAT call or extraction of the full table. Thus if S dominates that bound and Y_m is robust, EVERY such B induces W score <2/3 (indeed <=625/1024). This excludes all one-sign compact proofs, not only deterministic proof circuits, affine layouts, entropy rounding, or honest policy families, for this deliberately strengthened V. It does not exclude other verifiers of the same source language.

## 4. Marked collapse-dependent realization on unchanged U2184
ASSUME P=NP solely for this instantiation. Fix actual ordinary polynomial evaluators for explicit QBF2, EXT (Sigma3) and Circuit-SAT, including all physical conversion costs, before selecting any scales. Let p_EXT be the fixed ordinary exponent on explicit EXT inputs and p the ordinary SAT exponent. Fix U2184's rational A>1, delta<beta<1. Choose integers b>A and c>b (or b exceeds any desired fixed polynomial physical root exponent in m). Put S=m^b, L=c ceil(log2 m), N=2^L. Then S=o(N), so robust table exists for every sufficiently large m. The single fixed ordinary machine builds its lex first table via at most N+1 EXT queries, each length O(N+S+polylog m), asking if the current prefix plus 0 has robust extension. The all-zero fallback is explicit for the finite exceptions. Total time O(N (N+S+polylog m)^p_EXT + poly(N+S)) = m^O(c) with actual fixed exponents; live query buffers and stored table charged, no current-scale SAT recursion assumed. Given explicit binary tuple (m,x,bbit), decide whether bbit=Y_m[x] by that full construction. Input length Theta(log m) at fixed c, so this is an ordinary E language with some fixed exponential clock 2^(C n). Williams Theorem 3 gives one actual ordinary U with poly(log m) branch work (excluding proof reads), seed widths O(log m) and query/address widths poly(log m), perfect completeness and soundness <=1/8. The original U2412 V likewise acquired by actually materializing Q1 and evaluating explicit QBF2 on the large scale; the PCP theorem is not an ordinary cheap source solver.

W is therefore one fixed ordinary source-correct local PCP for the SAME unchanged Q1, with full address, input and seed widths poly(log m), and the same local cost bound. Address tags and slice IDs charged; total proof length may be m^C' (fixed C'), not a claimed subunit size. No proof data is hardwired into W.

Instantiate U2412's exact one-sign shift verifier H_W for THIS W (not the literal H_V): root physical B and shift generators, universal shifted hypothetical answer transcripts and each claimed-one witness, last existential actual claimed-zero receipt. Mandatory validation as U2412. Its exact matrix accepts immediate actual accepting hypothetical replay or invalid positive receipt, else demands a real B witness at one actual reached zero. All actual shifted replays physically generated, polylog count and local cost. Fixed rho with A*rho<delta gives f=kappa=alpha=rho with strict slack. Direct same-H low tests the identical immediate checks, then ORs explicit SAT(B(address,w)) for each reached zero; all circuit copies, pinned ports, witness widths, failed attempts, source IDs and buffers charged; q=p*rho, choose rho sufficiently small after p for q<1. This low is exact even on malicious roots, but H_W has NO winning roots at any sufficiently large m: the hard-table wrapper gives a strict constant gap below 2/3. Important gap audit: U2412's original amplification threshold is majority 1/2, so .61035 would not suffice to exclude a high win. Repair by using FOUR independent auxiliary calls in W from the outset. At e>=1/4 its score <=(25/32)^4=390625/1048576=.372529... <1/2, with fixed gap. Amplify majority using J=C0 log m with C0 fixed large enough that success density <=m^-3A, and the polylog number of shifts cannot cover. This changes only constant local work; original TRUE soundness remains <=1/8. Every correct bit still has perfect completeness and arbitrary uncompressed proof still exists on FALSE. Thus the four-call version excludes the ACTUAL H_W, not merely its advertised >=2/3 sufficient certificate criterion. H_W misses all sufficiently large genuine FALSEs, including its actual final U2260 code-pair progression, where exact sound low and high imply D'=0 and Q1 FALSE. The source and decoder are unchanged, only V's proof requirements strengthened. No contradiction: compact completeness is false for this deliberately chosen verifier even within the marked assumption.
END MARKED CONTRADICTION ATTEMPT.

## 5. PIAC and acquisition implications
For original canonical PIAC bit language on (1^k,binary n,x) with |x|=ceil((k+2)log2 n), under P=NP first fix the actual explicit ordinary PH algorithms. An analogous independent auxiliary table with cap S=n^k and L=(k+2)ceil(log2 n) is robust for each fixed k and large n; its full construction is n^O(k), with fixed exponent relative to L-table length. Input encoding for auxiliary bit language includes 1^k, binary n, L-bit auxiliary index and bit, so full construction is 2^O(input length) with one fixed clock. Same PCP theorem and four-call wrapper preserve the canonical bit language and exclude all one-sign proof encodings n^(b(k)+o(1)) when b(k)<k. Thus choosing a different local verifier of the same language can destroy the desired small witness exponent while preserving all generic PCP features. This is not an unrestricted lower bound on PIAC protocols: a different verifier can omit the auxiliary region entirely, and the endpoint counts circuits deciding the source, not compulsory certificates of an artificially strengthened verifier. No transfer of the new robust auxiliary table to the original canonical table's hardness asserted.

Next smallest target: exploit a specific property of the literal U2412 construction (or explicitly choose and prove a different good V) which guarantees compact accepting proofs without arbitrary extra computational obligations. In particular neither perfect completeness, local query complexity, fixed-PH explicit solvability, nor an arbitrary PCP theorem application suffices as a generic guarantee. The same-H U2268/U2271 interfaces remain relevant only after an actual winning root has been acquired. The separate PIAC semantic cover and source protocol acquisition remain open.

## 6. Finite adversarial tests
Executed Python, not an asymptotic experiment: 4096 exact four-coordinate/two-witness fiber and target cases, comparing direct agreement >=3 to existential selected-coordinate/positive-witness and universal negative-witness predicate; no discrepancies. For each of 8080 profiles of four coordinates with at least one wrong bit, correct-bit local acceptance counts range 0..8 and wrong-bit counts 0..1, tested exact rational one-call upper bound and two-call threshold. 120 profiles met >=2/3 in one call, none in two; maximum two-call score 625/1024, attained with exactly one wrong coordinate and all other calls accepting perfectly. Four calls square that maximum, below 1/2. These are tight finite tests of the specified arithmetic and quantifier logic only.
Reproducible:
```python
from itertools import product
from fractions import Fraction
N=4
for fibers in product(range(4),repeat=N):
 for Y in product(range(2),repeat=N):
  direct=sum(bool(f)==y for f,y in zip(fibers,Y))>=3
  found=False
  for J in product(range(2),repeat=N):
   if sum(J)<3: continue
   pos=[i for i in range(N) if J[i] and Y[i]]
   neg=[i for i in range(N) if J[i] and not Y[i]]
   for ws in product(range(2),repeat=len(pos)):
    if all((fibers[i]>>w)&1 for i,w in zip(pos,ws)) and all(not ((fibers[i]>>w)&1) for i in neg for w in range(2)):
     found=True; break
   if found: break
  assert direct==found
for e in product(range(2),repeat=N):
 if sum(e)<1: continue
 for acc in product(*(range(2) if wrong else range(9) for wrong in e)):
  p=Fraction(sum(acc),8*N)
  assert p<=1-Fraction(7,8)*Fraction(sum(e),N)
  assert p*p<Fraction(2,3)
  assert p**4<Fraction(1,2)
```

## 7. Barrier and disclosure
Counting and finite wrapper are unconditional; ordinary E generation and source PCP realization are collapse-dependent. No claim of a new unconditional exponential circuit lower bound, and no claim that the literal original U2412 V lacks compact roots. No uniform verifier acquisition from PIAC nonuniform advice, no free queries, exact #SAT, ETH/SETH, cryptography, or deterministic FLMV/Williams collision. A generic PCP compiler for ordinary computations is not an oracle PCP compiler; no relativization or algebrization bypass demonstrated. No natural-proofs bypass. P versus NP OPEN.
