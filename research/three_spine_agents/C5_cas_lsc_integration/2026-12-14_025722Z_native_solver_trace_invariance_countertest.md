# C5: Exact native-solver trace invariance countertest on U2362
UTC iteration identifier 2026-12-14 02:57:22. P versus NP OPEN. Proved scoped implication; no universal high acquisition or separation. The underlying hard-table counting and fixed-PH construction are classical.

## 1. Intake and target
Read current AGENTS.md, README opening, unified 2130Z directive, registry (targeted relevant entries and tail through U2362), original U2184, U2260, U2268, U2271, U2275, U2276, U2284, U2285, U2352, U2355 and U2362. U2356–U2361 reviewed through registry. Historical pnp U1063 checked for charged channels only. The most useful new shared high interface is U2362: unlike U2352 it permits an arbitrary fixed polynomial native clock, and the entire accepting native trace is authenticated by a one-sign nondeterministic circuit B. Test the proposed implication from qualitative collapse to compact B for an arbitrary actual exact native decider. Do not change H after fixing G, or conflate a new G with the earlier U2352 macro source.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2285 https://github.com/j15marti/pvsnp/blob/458d65acdb86ed9e9bf6d3152a5c59f4599e414d/research/three_spine_agents/C2_cas_high_ph_amplification/2026-12-13_213925Z_direct_high_family_root_absorption.md
- U2352 https://github.com/j15marti/pvsnp/blob/8a2c031cee08cef4149f954b34049b658750fabd/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_020603Z_dyadic_relational_high_acquisition.md
- U2355 https://github.com/j15marti/pvsnp/blob/ab34c7c521b40b064fe67c1ea1efcfe0a878d6dd/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-14_021859Z_domain_projection_dyadic_same_high.md
- U2362 https://github.com/j15marti/pvsnp/blob/a87edca843faa234875a38029a081fb9e12acf15/research/three_spine_agents/C3_cas_speedup_space/2026-12-14_025102Z_one_sided_local_trace_high.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Primary literature: Murray and Williams, On the (Non) NP-Hardness of Computing Circuit Complexity, ECCC TR14-164 (2014), https://eccc.weizmann.ac.il/report/2014/164/download/ Section 4.3, printed p.11 image checked: NMCSP membership in Sigma2P for explicit tables; unrestricted version and size definition distinguished. No use of NMCSP hardness. Kannan 1982, https://doi.org/10.1016/S0019-9958(82)90382-5, abstract verified; full MIT-hosted PDF retrieval failed. Counting here is elementary and independent of Kannan's nonuniform lower-bound theorem.

## 2. Exact hard-table prefix language and native-trace theorem (unconditional implication)
Use a fixed ordinary self-delimiting bounded-fanin Boolean circuit encoding covering the U2362 circuit grammar, with physical length including all primary/witness ports, gate IDs, wires and output. Given integer n>=2 and N=2^n, let s=floor(N/2). A description of length <=s defines at most one Boolean n-input function by existential witness acceptance. Thus fewer than 2^(s+1) functions can be represented, strictly less than 2^N, regardless of how many witnesses a given description has. Malformed descriptions contribute none. Hard tables exist for every n>=2.

Define the ONE fixed ordinary language HARDPREFIX on physical (1^N,1^s,prefix), N a power of two, 0<=s<=N, prefix at most N bits, with valid framing, accepting iff there is an N-bit truth table extending prefix with no nondeterministic circuit of physical encoded length <=s. N, s, all prefix bits are explicit. For given table, existence of a small circuit is Sigma2P: guess circuit and one witness for each of its at most N positive positions; check positives deterministically; universally choose a negative position and witness and verify rejection. Bundle mass <=O(Ns) plus indexing, polynomial in explicit input; malformed circuits fail. Negate to obtain Pi2P hardness, then existentially guess the whole table, giving HARDPREFIX in Sigma3P. This is membership, not completeness. The language and encoding are fixed before any exponents or native clocks.

Theorem. Suppose there exist fixed ordinary deterministic polynomial-time exact deciders for HARDPREFIX and explicit QBF2. For unchanged U2184 Q1, there exists one fixed ordinary exact polynomial-clock native NO controller G+ such that for EVERY sufficiently large genuine FALSE Q1(m), its authentic U2362 deterministic local tableau admits no one-sign nondeterministic trace recognizer of encoded size M^(r+o(1)) for ANY fixed r<1. This is a scoped failure of full-trace acquisition, even though native soundness and coverage hold. No requirement that p*r<1, no reliance on selecting the eventual low-code progression. The claim holds for this chosen solver, not every solver.

Proof. On a physical Q1 input of length M, execute the fixed exact QBF2 decider, retaining the true answer. If TRUE, halt with rejection of the NO predicate. Otherwise take n=ceil(log2 M), N=2^n, s=floor(N/2), all computed ordinarily, so M<=N<2M (for M>=2). Starting with empty prefix, extend it N times. At step i run the fixed exact HARDPREFIX decider on (1^N,1^s,prefix||0). If YES append 0; else append 1. The invariant that some hard extension exists follows initially from counting and thereafter from the exact partition of possible extensions. The resulting table T is the lexicographically first table not represented by any eligible circuit. No #SAT or free oracle. This uses N explicit O(N)-bit queries, writing every bit and paying all evaluation and failed branches.

Implement G+ as a fixed ordinary deterministic finite-alphabet tape machine in U2362's model. Reserve a data track at fixed positions 1,...,N for T in the final halted row; a distinct NO marker is at cell zero. A fixed cell encoding includes the stored data bit as a designated coordinate. Preserve data through charged cleanup and use U2362 stationary halting convention through the fixed declared polynomial clock. Initial row is the actual source, blank data track, actual control; all constraints and address decoding remain actual U2362. No alteration of Q1 or use of a supplied hard table.

Resource detail: choose actual finite polynomial exponents P2 and h for fixed ordinary QBF2 and HARDPREFIX deciders first; they can be taken as ordinary tape implementations, charging any translation. On a fixed multitape implementation, conservative time O(M^(max(P2,h+1,3)+o(1))) pays materialization, N full queries, copying, resetting and all cleanup. A fixed single-tape simulation and output-track relocation have finite polynomial overhead, e.g. take a sufficiently large fixed integer D exceeding 2*max(P2,h+1,3)+10 and enlarge for the actual compiler if needed. Direct quadratic simulation plus polynomial cleanup is sufficient; D fixed independent of r and m. Use fixed total clock and W>=T+M+O(1), padded legal layout. Same ordinary native implementation T=O(M^D), S=O(M^D), cumulative writable-bit occupancy CM_work=O(M^(2D)); this is not circuit moves. The U2362 alternating implementation and native controller are NOT identified as one deterministic time-space solver. Every local clause remains computable in polylog M from its actual address and constant many real source-bit reads; no full tableau materialization in H.

For every genuine FALSE and all large m, the accepting run is unique (U2362 initial pins and deterministic local rules). Every winning root B(j,w) therefore induces the exact full tableau assignment X_j=exists w B(j,w). The designated halted row and cell x+1 data coordinate have authentic address j_m(x) computable by an ordinary circuit of poly(log M) encoded bits (fixed final time, width, offset, bit selector and arithmetic on O(log M) bits; hardwire m/length if needed). Compose B with this address map, retain all its witness ports and actual circuit encoding. The resulting nondeterministic circuit computes T(x) exactly for all x in {0,1}^n. Its physical serialized length is soft-O(|B|+poly(log M)), including gate rewiring and port indices. If |B|<=M^(r+o(1)) with fixed r<1, the composed length is o(M)<=s for all large m. This contradicts the exact constructed hardness of T. Thus no such B wins. The same fixed G+ works for all constant r<1, with sufficiently large threshold depending on r. No uniformity of the rejected B family assumed. More quantitatively any B must have size Omega(M/polylog M) under the conservative serialization overhead. The result does not say the underlying Q1 requires such circuits, only its full chosen trace. QED.

## 3. Actual H and exact same-H low dependency map
The maintained candidate is U2362's exact matrix for the fixed G+ just specified. Guess one physical B before all challenges. Universally select a genuine local clause C and one witness for each negative literal. Mandatory root validation and legal caps occur before optional challenges. If any negative witness fails B, accept. Otherwise existentially choose one actual positive literal and accepting B witness; no positive literal means reject. A winning root is exactly a true accepting tableau. For this same H, low evaluates the same antecedent, then a constant number of explicit B(j,w) SAT queries for actual positive literals. No common extra c, and pointwise equivalence even for malicious B when caps are respected. Fix actual SAT exponent p, so f=kappa=alpha=r and q=p*r (up to strict slack). U2260 applies if Af<beta,A*kappa<delta,q<1; U2285 uses max(kappa,q)<1. Here high already misses every sufficiently large FALSE for each r<1, including the region 1/p<=r<1 where U2362's generic direct SAT route does not prove a joint strict crossing. This is a negative acquisition test on the actual family, not an inferred low failure on a different H. Exact G+ acquisition does not acquire compact B.

MARKED CONTRADICTION (attempted universal acquisition inference): Assume P=NP. First fix ordinary actual deterministic polynomial algorithms for QBF2, HARDPREFIX and SAT and their finite exponents. Section 2 constructs G+ before r or any prospective fractional verification caps. If collapse-derived compact full-trace recognition were asserted for EVERY fixed exact polynomial native QBF2 solver, apply it to this G+ with any r<1. Section 2 contradicts that assertion. Hence the proposed universal solver-independent acquisition premise cannot follow merely by treating every polynomial-time native computation as compact. This is not a contradiction from P=NP alone. The native solver is deliberately inefficient; a different fixed solver or a direct semantic rejection proof may ignore the inserted hard table. The existential task of selecting one favorable G with cheap high and low remains open. END MARKED CONTRADICTION.

An attempted shortcut to use the HARDPREFIX algorithm on the binary descriptor is invalid: its physical input is Theta(M) bits, not O(log M); its actual calls and their number are paid. Another incorrect shortcut is to use a hard-table existence proof as a proof of lower bounds for all solvers: the table is an extra part of the chosen machine's trace and may be discarded by a different computation. Nor does the bound contradict P/poly for polynomial-time languages measured on their own explicit inputs: T has only n=Theta(log M) input bits, and its construction is polynomial in M, exponential in n.

## 4. Executed finite countertest
Executed Python enumeration of a toy grammar: three main input bits, two auxiliary witness bits, constants, two NAND gates, all ordered input wire choices and all possible output wire selections. Exactly 28,224 descriptions, 23 distinct existentially represented tables, 233 remaining hard tables. Exhaustively checked all 511 binary prefixes of length 0 through 8; greedy search used 8 calls and returned 00000001 (lex order of positions). Verified projection from a separately encoded data track (offset 13) to all eight table bits. No assertion failure. This is a finite grammar and prefix/projection audit, not an execution of a collapse-dependent algorithm or general asymptotic lower bound.

Reproduction:
```python
from itertools import product
n,w=3,2
N=1<<n; Q=1<<(n+w); mask=(1<<Q)-1
inputs=[sum(((a>>i)&1)<<a for a in range(Q)) for i in range(n+w)]+[0,mask]
seen=set(); circuits=0
for i,j in product(range(len(inputs)),repeat=2):
    a=inputs+[mask^(inputs[i]&inputs[j])]
    for k,l in product(range(len(a)),repeat=2):
        b=a+[mask^(a[k]&a[l])]
        for out in b:
            t=0
            for x in range(N):
                t |= int(any((out>>(x+(r<<n)))&1 for r in range(1<<w)))<<x
            seen.add(t); circuits+=1
hard=set(range(1<<N))-seen
lex=lambda t: tuple((t>>i)&1 for i in range(N))
p=()
for i in range(N):
    p0=p+(0,)
    p=p0 if any(lex(t)[:len(p0)]==p0 for t in hard) else p+(1,)
assert p==lex(min(hard,key=lex))
cells=[0]*13+[4+v for v in p]+[0]*5
assert tuple(cells[13+x]&1 for x in range(N))==p
for k in range(N+1):
    for pre in product((0,1),repeat=k):
        assert any(lex(t)[:k]==pre for t in hard)==any(lex(t)[:k]==pre and t not in seen for t in range(1<<N))
```

## 5. Remaining edge and next smallest target
Do not assume generic deterministic trace compression from polynomial native time. For a particular fixed ordinary G selected after actual algorithms are fixed, derive compact one-sign full-trace recognition with strict r from independently proved structural properties of its actual computation; alternatively authenticate just an output-directed sufficient semantic proof, not all unused work, but prove same-source acquisition and malicious-c soundness. For the U2362 direct same-H SAT route the necessary target remains an actual r with p*r<1, Af<beta, A*kappa<delta. U2285 weaker direct route does not repair the high miss for G+. U2352/U2355 may still be useful for a differently chosen native controller, but do not follow from this negative test. No general high/low acquisition.

Barrier audit: counting and finite fixed-PH membership use no algebraic extension, cryptography, ETH/SETH, or free oracle. A relativized statement would need a separately charged encoding and verification of oracle gates and actual oracle computations; no general relativization bypass. The hard-table property is large at the explicit truth-table scale and can be made constructive under the marked premise, but no pseudorandom function premise or natural-proofs separation is invoked. No algebrization bypass. This is targeted repository review, not independent full-chain certification. P versus NP remains OPEN.
