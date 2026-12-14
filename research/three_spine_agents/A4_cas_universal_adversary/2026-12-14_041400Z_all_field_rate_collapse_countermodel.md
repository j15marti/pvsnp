# CAS-A4: All-field algebraic rate-collapse countermodel with positive-density diagnostic misses
UTC report identifier 2026-12-14 04:14:00. P versus NP OPEN. Unconditional **oracle countermodel**, not an ordinary QBF lower bound, a construction of high H, or a literature-priority claim.

## 1. Intake and target

Read AGENTS.md, targeted opening of README, unified 2130Z directive, current unconditional.txt relevant entries and corrections and tail through U2381 (snapshot blob 7d0361c537b840d1df190ce20850888b404be88b). Opened original U2184, U2260, U2268, U2271, U2275, U2276, U2284, U2222, U2354, U2369, U2373, U2379, U2380 and U2381 (targeted sections). Read pnp README and historical U1063 on charged channels, NOT its superseded general SAT product inequality. Recent peer U2374–U2378 checked in registry; not archive-wide recertification. The first milestone remains high acquisition on the actual ordinary Q1. U2284 identifies the exact fixed-rate inclusion that would acquire it; its Boolean collapsing countermodel shows why a qualitative padding argument does not suffice. U2222 gives a stronger same-width characteristic-two oracle countertest for a DIFFERENT native QBF2 interface. This run tests the proposed use of arithmetization/global algebraic identities to escape U2284. New scope: full canonical multilinear extensions over ALL finite fields, collapse even for algorithms accessing these extensions, and simultaneous errors on entire selected length cylinders giving positive lower density of misses on one original-selector analogue. No new ordinary restricted-source family is proposed.

Original links:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268 https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271 https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275 https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276 https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2284 https://github.com/j15marti/pvsnp/blob/6728f81e99017f7f8da51f92d9d8df0ff97c5403/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_214132Z_high_acquisition_rate_equivalence.md
- U2222 https://github.com/j15marti/pvsnp/blob/e4e360255622d2e4f15f8e9d3c118407b8c9339c/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-13_173332Z_self_extension_delayed_collapse.md
- U2373 https://github.com/j15marti/pvsnp/blob/e040e632393813df44f19936f956ba1d591d5baf/research/three_spine_agents/B5_circuit_proof_audit/2026-12-14_033348Z_certified_graph_selection_common_progression.md
- U2379 https://github.com/j15marti/pvsnp/blob/32c278da4518717e7294406a9a78a097a1169358/research/three_spine_agents/C5_cas_lsc_integration/2026-12-14_035248Z_symbolic_degree_hierarchy_countertest.md
- U2380 https://github.com/j15marti/pvsnp/blob/b0ea2fb1280ebf0a1af76dd0e5f433a41ac98794/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-14_035723Z_translated_gap_vc_high_acquisition.md
- U2381 https://github.com/j15marti/pvsnp/blob/6edf5b2ee710ad29bcf18dad645fc6f39c180d7c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-14_035949Z_split_receipt_fractional_cover.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex

Primary literature verified: Baker–Gill–Solovay, https://doi.org/10.1137/0204037 (original scan p434, Theorem 1 visually inspected, length-decreasing bounded-acceptance completion); Aaronson–Wigderson, https://www.scottaaronson.com/papers/alg.pdf (Definitions 2.1–2.3, printed pp8–9 visually inspected; Theorem 5.1 text inspected, already establishes NP^extension subset P^Boolean for a PSPACE-complete oracle). Classical BGS completion, multilinear interpolation and length diagonal credited. AW explicitly distinguishes polynomial query length from unrestricted length; the following uses the latter with physical bit charges. It is not a claim to improve AW's query-count separations at equal arity.

## 2. All-field fixed-rate countermodel (unconditional)

Fix the original rational A>1, 0<delta<beta<1, and any fixed rational rho with 1<rho<A. Use a bit-charged uniform oracle machine model (bounded-word implementation with O(log physical scale) bits per word and explicit query serialization; no implicit repeated-zero vector or pointers). A Boolean query of arity k physically supplies k bits. An algebraic query specifies a finite field F in an effective explicit encoding, and all k coordinates; each costs at least one bit. All result bits are accounted. Invalid encodings have fixed rejection semantics. For asymptotic comparison polynomial-time simulation across ordinary bit-level machines is adequate for polynomial classes; all rate claims below are in this one declared bit-charged model. No internal oracle evaluation charge is claimed for this countermodel, and NO oracle is used in the ordinary U2184/U2260 construction.

**Theorem.** There are a single recursive Boolean oracle O and its canonical multilinear extension E over every finite field such that:

1. NP^E subset P^O, in fact P^O=NP^O=P^E=NP^E=PH^E. The Boolean oracle also supplies exact component-bit queries to its OWN extensions over all fields via explicit length-increasing encodings. An exact bounded alternating computation with physical branch clock t can be evaluated deterministically by ONE Boolean query of physical length O(t+|x|+|code|+log(t+2)) under the stipulated oracle semantics. This stronger completion is a model allowance, not an ordinary algorithm.
2. There is a language K in deterministic oracle time 2^(rho*n+o(n)), hence in the relativized Pi2 class at every rate r>A, that is outside every fixed uniform alternating oracle machine of branch rate b<rho even with access to both O and E and even without any first-tape cap. More strongly each such fixed machine is wrong on EVERY n-bit input at every sufficiently large n in one arithmetic progression of descriptor lengths.
3. In the machine-level oracle analogue of the U2184 code-pair interpreter (not an ordinary QBF compiler with oracle gates), a single fixed original-style selector j and a fixed low code on it give genuine FALSE misses for EVERY family-sound high satisfying Af<beta, on a subset of that selector progression with positive lower natural density among positive integer m. The entire first tape may be unrestricted. No candidate-dependent change of the oracle or selected low code is necessary.

### Length-stratified completion

Reserve prefix 0 for freely assigned raw bits. Tag 10 codes a component bit of an extension of the COMPLETE oracle at a specified arity k (including tagged strings in that slice), with explicit field representation and coordinate list and a framing ensuring total length > k. Tag 11 codes bounded accepting alternating computation (fixed effective enumeration, physical input x, unary clock 1^t, framing length >t). Reject malformed codes, totalize bounded branches by rejection at overflow, and require every query's arity and physical length <=t. For field output coordinates use the selected public finite-field representation; any finite field can be described by prime, irreducible polynomial and basis. Offline validation and finite field arithmetic are decidable. Define for each k and field
```
E_(k,F)(z) = sum over a in {0,1}^k of
    O(a) * product_i (z_i if a_i=1 else 1-z_i).
```
This is multidegree at most one and agrees with the Boolean row in every characteristic. Tag 10 returns the appropriate bit; tag 11 returns the exact finite game answer with both Boolean and algebraic accesses, including any alternations, and explicit choices charged by the clock. No output is a pointer to a longer query.

By induction on physical Boolean string length l, the complete row O_l is well-defined from raw bits of lengths <=l and earlier complete rows. A tag-10 dependency is only a smaller row k<l. A tag-11 bounded computation cannot ask a Boolean query of length >=l or an algebraic query of arity >=l, since its clock t<l. Every branch and every possible reply used to evaluate the complete finite game therefore depends only on shorter rows. This remains true for extensions of rows containing earlier extension tags or bounded-game tags. At construction time finite exhaustive recursion can be arbitrarily expensive; no claim of a computationally efficient ordinary implementation. Consequently if two raw assignments agree on all lengths <L, their completed Boolean rows and every algebraic extension answer of arity <L agree exactly.

For any fixed polynomial-time alternating machine with access to E (and O), its explicit input and a unary polynomial clock form a legal tag-11 query. Its deterministic Boolean simulation physically writes this query and reads its single bit answer, with O(t+|x|+|code|+log(t+2)) bit work using a fixed self-delimiting encoding and a standard unary loop (polylog slack also suffices). A Boolean oracle query is an E query over F2 at its Boolean coordinates, or a direct Boolean query if both are supplied. Hence the claimed class equalities hold. This proof also covers NP machines only, but accepting alternating machines gives an exact fully charged bounded-game completion at the SAME declared work scale, not sublinear acceleration. This is a strengthening of the U2284 completion access, and a different tradeoff from the narrow-char-2 same-arity argument of U2222.

### Entire length-cylinder diagonal

For canonical binary length n, set L(n)=2^floor(rho*n). For sufficiently large n, L(n)>n+1, is strictly increasing, and B(n)=floor(L(n)/n^3) is positive and <L(n). Define injective raw addresses at that length by
```
a_n(x) = 0 || x || 0^(L(n)-1-n),  x in {0,1}^n.
K(x) = 1 - O(a_n(x)).
```
Set K arbitrarily on the finite exceptional lengths. This is ONE ordinary uniform oracle program; write every bit of a_n(x) at cost L(n) times at most poly(n), then complement the Boolean answer.

Enumerate all fixed finite descriptions of alternating machines with both oracle accesses, including default codes for malformed entries. At stage n select machine e=nu_2(n). Freeze any unassigned RAW rows of lengths less than L(n) to zero. Complete all required rows by length recursion. Compute the exact B(n)-clocked acceptance bit h_e(x) of the selected machine on EVERY n-bit x. The clock includes all physically selected quantifier bits, actual queries, failed operations and output; the bounded computation cannot see any row of arity >=L(n). Set O(a_n(x))=h_e(x) simultaneously for all x, and set remaining raw bits of length L(n) to zero. All these addresses are distinct. No h_e(x) changes, even though an entire row was fixed simultaneously, by the length-independence lemma. Future stages also cannot change any tested answer. Then h_e(x)=1-K(x) for every x at that n.

All stages are finite and effectively enumerable. A raw string of any fixed length is permanently assigned by a finite stage; its value is computable by that stage. Thus O and E are recursive, not an assumed advice sequence. For any fixed code e with actual branch work <=2^(b*n+o(n)), b<rho, the clock B(n) eventually dominates every branch. Every sufficiently large n with nu_2(n)=e is a stage testing this very code. The machine is wrong on the entire n-bit cylinder. The conclusion holds regardless of alternation count or root width, but only in the declared physically explicit oracle model.

### Exact selector transfer and lower density

Use U2184's code-pair selector nu_2(m), same padded physical clocks, and a machine-level oracle interpreter that additionally permits the declared oracle operations. Do NOT claim an ordinary QBF with oracle gates reduces to the actual U2184 ordinary Q1. Choose the fixed low code
```
L_raw(m,v):
    ignore v and use dummy quantifier blocks
    compute n=bitlength(m)
    write 0 || bin(m) || 0^(L(n)-1-n)
    return O(this explicit raw string)
```
with an arbitrary fixed companion. Let j be the fixed pair enumeration index. The low code does not need to know j. Its cost m^(rho+o(1))<m^A; the original clock has strict slack. Hence on the exact selected machine-level progression nu_2(m)=j the simulated high-source truth is O(a_n(bin(m))), and the required NO bit is K(bin(m)). Every fixed prospective high code e with rate Af<beta<rho is wrong on every such m of sufficiently large lengths with nu_2(n)=e. If it is family-sound, wrong answers there can only be missed genuine FALSE sources. If it is not family-sound, this argument asserts errors, not all FALSE misses.

For n>=j+2, exactly 2^(n-j-2) length-n positive integers m have nu_2(m)=j. Selected lengths n form an arithmetic progression of period P=2^(e+1). For any sufficiently large X of bitlength N, a selected n'<N exists with N-n'<=P. All misses in its length-n' block lie below X. Thus the miss fraction among 1,...,X is at least 2^(-P-j-2) for all sufficiently large X (conservative bound). This is POSITIVE LOWER natural density, not a claim of common density bound across all codes, nor that the missed set itself has a natural density limit. Same oracle, same raw low code, same selector j for all e; the selected length progression depends on e. No high root cap or witness dependence is needed for the negative result. QED.

## 3. What this changes for U2284 and the actual ordinary acquisition

U2284's ordinary rate equivalence remains the exact operational target:
  for fixed r>A, b<beta, k<delta, Pi2-time(2^(rn)poly(n)) subset Sigma3-time(2^(bn+o(n))) with first tape <=2^(kn+o(n)).
The theorem above refutes the corresponding rate inclusion with Boolean oracle on the left and even its all-field canonical extension on the right, despite NP^E subset P^O. This is an explicitly scoped algebraic-relativization countermodel to the attempted implication, under the *unrestricted-length, physically charged* oracle convention. It does not prove that the actual ordinary inclusion is false, or that all arithmetization techniques fail. AW's ordinary separation theorem has a different logical statement; this construction audits the particular conditional acceleration with both stronger premise and stronger simulator access.

Adversarial checks:
- Odd characteristic / arbitrarily large finite field: a short-arity extension may reveal its entire row through sophisticated arithmetic, but no bit of a not-yet-fixed LONGER row. The proof uses row dependence, not GF(2) rank; no characteristic restriction.
- Adaptive queries, negatively signed answers, shared certificates, arbitrary quantified choices: all branches in the capped tree see exactly the same earlier rows before and after the assignment, so the root answer is unchanged.
- Self-extension tags: complete oracle, not raw-only extension, needed for the recursive argument. Extension arity strictly below the tag's physical width prevents circular dependence.
- Succinct query counterexample: if the model allowed a descriptor (x,L) to ask for the entire long padded string by pointer, the same K could be evaluated with O(poly(n)) descriptor work. This invalidates the argument in that stronger model. Such a free succinct oracle is precisely not the directive's ordinary query model.
- Polynomial-query-only version: K uses exponential length queries in n, so this proof says nothing about AW's [poly] restriction on exponential-time classes. No same-arity oracle lower bound in all fields is claimed. U2222 addresses a different same-arity target.

## 4. Marked contradiction attempt and exact failed inference

BEGIN MARKED CONTRADICTION: assume P=NP in the ORDINARY (non-oracle) model. Fix actual ordinary SAT, QBF2 and finitely many fixed PH evaluators, with finite charged exponents, before fractional scales.

The exact native high verifier is:
  existentially choose empty first tape;
  universally choose the complete actual first tape of the U2184 D' game;
  existentially choose the complete actual second tape;
  execute its fixed ordinary totalized matrix on the actual m and choices;
  return its complement.
This is exact and family-sound; known upper bound f=1, kappa=0, alpha<=1, not Af<beta. No improved H has been constructed.

A candidate inference was: the collapse plus exact arithmetization of bounded computations and an inexpensive evaluation of all fixed-PH subqueries yields the U2284 strict rate speedup. The algebraic oracle countermodel rejects ANY proof of this inference that remains valid under the stated oracle extension and explicit bit-length access convention, even if bounded alternating games can be evaluated by ONE physical padded query. In the oracle model this query costs its full clock: there is no guarantee of a shorter explicit input preserving the answer. In the ordinary case, actual gate/transition syntax is accessible and may be exploited non-algebraically-black-box; a theorem exploiting it could escape. Simply treating arbitrary long oracle queries as ordinary small gates would change the machine model.

U2373 permits proof-certified selection of a favorable native graph; U2379 attacks a particular symbolic certificate family on one graph; U2380 attacks gap acquisition, and U2381 is low-side cost. None proves the required uniform source-sensitive speedup or rules it out for ordinary sources. The proposed repair is NOT a new representation lemma: insist that the next claimed acceleration exhibit a specific ordinary source operation that would fail on an opaque long-query gate and a uniform proof of its actual coverage on Q1. No such operation with sufficient margins is currently proved.

If a legitimate high satisfying Af<beta and A*kappa<delta were obtained, then exact SAT residual materialization at exponent zeta>max(f,delta/A) and its fixed p evaluator supplies a sufficient empty-c U2268 envelope only when p*zeta<1 (or use ignored-padding convention to keep actual prefix scale f and charge pad separately). Otherwise same-H envelope/directional coverage remains independent. U2260, with e=max(delta,Aq), still gives the exact original final-pair contradiction ONLY when both acquisition premises hold. Do not transfer oracle misses to the actual ordinary final pair.

END MARKED CONTRADICTION.

## 5. Charged costs and status

Ordinary native baseline branch work M^(1+o(1)), physical choice tapes charged, no free oracle. Countermodel native K query work 2^(rho*n+o(n)), including output, counters and source reads; relative to nominal M=2^(A*n+o(n)), exponent rho/A. Stage cap B(n) counts all branch work, so any fixed exponent f with A*f<rho eventually fits. Same-machine writable space at most branch work in the bit model; cumulative mutable-bit footprint at most (T+1)(S+1) for the declared same realization. No independent circuit-moves theorem and no deterministic FLMV/Williams exclusion inferred. Oracle construction is recursive only, not efficiently acquired, and internal oracle answers are an allowance ONLY in the countermodel. No ETH/SETH, cryptography, exact #SAT or uncharged ordinary SAT evaluator.

Natural proofs: no constructive large useful circuit property or unrestricted circuit lower bound. Relativization and algebraic access: exact negative transfer stated above, not a demonstrated positive bypass. Original proof remains open; this strengthens U2284's audit rather than creating another closure framework.

## 6. Executed finite audit

Independent direct interpolation vs successive coordinate interpolation over F2,F3,F5,F7 for every Boolean table of arity 1..3, all field points: 130,228 exact comparisons, including Boolean-point equality, zero discrepancies. Toy recursive rows of lengths 1..4: each row's leading-zero half is raw; other half computed by a field evaluation of a previous complete row and an ordinary nonlinear Boolean operation. Exhausted all 16 raw length-3 halves and all 256 independent fresh length-4 halves: 4,096 fresh-row completion checks; checked 36,864 short field evaluations by both algorithms, zero discrepancies. This toy is NOT full bounded-game completion. Checked injective fixed-length raw address padding at rho=5/4, n=4..12 for all 8,176 payloads, and 63 exact selector-block counts, zero discrepancies. Reproducibility: for table values in lexicographic Boolean order and coordinates z, repeatedly replace adjacent pair (a,b) by (1-z_last)*a+z_last*b modulo the prime, processing coordinates backwards; compare with the displayed interpolation formula. For density count, exhaust m in [2^(n-1),2^n), verify number with m & (-m)==2^j equals 2^(n-j-2) for 0<=j<=n-2. Finite tests are consistency checks, not a performance benchmark or proof of asymptotic bounds.

**Next smallest target:** on unchanged ORDINARY U2184 Q1, find a particular source-authenticated operation in the U2373 graph selection or a direct ordinary rate simulation that exploits the actual explicit local Boolean transition/gate structure and provably does not extend to an opaque long-query gate under the countermodel. It must give genuine FALSE coverage with actual f,kappa, not just an exact small verifier for a supplied witness. Then prove same-H low q<1. No high or low acquisition; no P versus NP resolution.
