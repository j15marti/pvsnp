# B3: Signed ascending owner-lift certificates on the actual frozen receipt tail

UTC report identifier 2026-12-14 12:32:22. P versus NP OPEN. Unconditional finite gluing theorem and conditional same-H admission, not a general SAT speedup or an acquired high root.

## 1. Intake and chosen missing edge

Read current AGENTS.md, targeted registry entries and newest tail through U2508, original U2184/U2260/U2268/U2271, U2275/U2276 diagnostic statements, actual U2412 high matrix, U2489 directional projection, prior U2495, recent U2500/U2501/U2503 and other indexed peer diagnostics, relevant pnp U1063, shared directive, and accessible PIAC note through its sampling argument. Review is targeted, not archive-wide recertification. The edge attempted is removal of the full receipt SAT exponent p*rho on the unchanged U2412 high tail. U2271 uses safe single-coordinate overwrites; U2489 eliminates variables with no opposite cross-factor bad directions; U2495 deletes conflicting seed mass; U2503 uses globally neutral XOR translations. Instead, permit cyclic owners whose outputs can be repaired monotonically after their inputs increase. No global monotone selector, global update order, witness execution trace, or bound on the cost of finding a witness is needed in the admission. This is a separate sound gluing mode for U2260, NOT a claim that U2271's literal no-opposite condition is satisfied.

Sources:
- U2184: https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260: https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2268: https://github.com/j15marti/pvsnp/blob/a45028e338330f343c71024f991490550969664c/research/three_spine_agents/B5_circuit_proof_audit/2026-12-13_203746Z_positive_envelope_frozen_tail.md
- U2271: https://github.com/j15marti/pvsnp/blob/e611977e7d66d6b00850c40f9a75e8abcbef26fd/research/three_spine_agents/C1_cas_recursive_contraction/2026-12-13_204138Z_directional_owner_residual_blocks.md
- U2275: https://github.com/j15marti/pvsnp/blob/7e8ae96ac9f79290c7bb3240f65a8fe3de53f08c/research/three_spine_agents/A2_cas_quantified_consistency/2026-12-13_210207Z_levin_budget_frozen_tail.md
- U2276: https://github.com/j15marti/pvsnp/blob/5c80ea62c860c05519a40e77ffe22990749ed7ba/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-13_211314Z_dual_refutation_budget_frozen_tail.md
- U2412: https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2489: https://github.com/j15marti/pvsnp/blob/4931c4f8e269769c39ae858e2ae39118f6bda477/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_111200Z_directional_owner_exact_pcp_projection.md
- U2495: https://github.com/j15marti/pvsnp/blob/1e366c235b847cd07ceb0bae3b275eb9fc97e7a1/research/three_spine_agents/B3_lsc_compact_mask/2026-12-14_112945Z_weighted_directional_deletion_pcp.md
- U2503: https://github.com/j15marti/pvsnp/blob/58a0c5388bd781509794bad27a78866d4ce01ef5/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_121217Z_translation_owner_patch_overlap_pcp.md
- Historical pnp U1063, charged multichannel accounting: https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (not its separate lower-bound frontier).

Primary literature: A. Tarski, A lattice-theoretical fixpoint theorem and its applications, Pacific J. Math. 5 (1955), 285–309, Theorem 1 (printed p286 visually checked): https://msp.org/pjm/1955/5-2/pjm-v5-n2-p.pdf#page=128. K. R. Apt, The essence of constraint propagation, TCS 221 (1999), 179–210, Theorem 7 (printed p184 visually checked): https://ir.cwi.nl/pub/17342/17342A.pdf#page=6. Both concern single-valued monotone maps; the finite relational argument below uses a weaker chain-lifting condition and does not assert priority for multivalued fixed-point theory. BGHSV efficient PCP original author abstract https://www.wisdom.weizmann.ac.il/~oded/p_bghsv2.html; exact descriptor-language specialization retained from U2412, not a PCP of proximity claim for arbitrary raw inputs.

## 2. Signed ascending owner-lift theorem (unconditional finite statement)

Let an actual finite conjunction of Boolean relations F_i be partitioned into blocks, after applying one consistent partial pin assignment. Keep identical original variable IDs, including across blocks. Every remaining shared variable has exactly one owner block containing that variable. Each block i has inputs I_i (shared variables owned elsewhere), outputs O_i (shared variables it owns), and private variables P_i occurring only in that block. Empty sets are allowed. Any unshared variable can be private. Fix ONE bit orientation s_x per shared variable; interpret its normalized bit as actual bit XOR s_x, consistently in every occurrence. Write F_i(a,b,t) for the actual pinned relation expressed in normalized input/output coordinates and original private coordinates. Optional ordinary local restriction A_i can be conjoined with F_i, with any additional auxiliaries genuinely private; this is an underapproximation and not a substitute for actual source clauses. Denote the resulting relation by G_i, with G_i=F_i in the basic mode.

Require:
(BOTTOM) for each i, exists b,t G_i(0,b,t).
(LIFT) for every i, every full satisfying tuple (a,b,t) of G_i, and every input coordinate j with a_j=0, there exist b',t' such that b' >= b componentwise and G_i(a+e_j,b',t').

Then the original conjunction is SAT. No acyclic overlap graph or pairwise opposite-direction exclusion is required. No global monotone Skolem selector is assumed.

Proof. Initialize all normalized shared bits at zero. Visit all blocks in repeated full sweeps. On its first visit, a block can start with its bottom witness and lift along the chain of individual input increases to its current input tuple. The selected output tuple is >= its initially zero outputs. Store the satisfying tuple with its input at the time of the visit. On later visits the actual inputs have only increased, and no other block can have modified its outputs. Repeated LIFT steps from its stored tuple give a new satisfying tuple with output >= its existing output; if inputs are unchanged keep the old tuple. Update only owned outputs and local private witness. Thus all shared bits ascend throughout. Every nonstationary sweep strictly increases at least one shared bit, so at most the number of shared bits such sweeps occur. During a sweep with no output change, all blocks see one common input/output assignment and each ends with a valid private witness. Combining these witnesses gives one assignment satisfying all G_i and hence all actual F_i and the original pins. This is a finite existence argument, not a claim that iteration or witness search takes subunit time.

Strict distinction from deterministic monotone selection: for two input bits and two output bits, use fibers G(00)={00}, G(01)={10}, G(10)={01}, G(11)={10,01}. Every adjacent increasing step has the required output extension, but any monotone function selecting one output per input would need its value at 11 to dominate both 10 and 01, impossible. Thus the proof is not merely checking a supplied monotone function and applying Tarski.

## 3. Fixed compiler on the literal U2412 high matrix

Keep original U2184 descriptor, physical M=m^(A+o(1)), and U2412's exact fixed H (one-sign circuit B, amplification, shift cover, all mandatory checks and actual universal transcripts/witnesses). Do not change H or its root encoding. For actual (m,v,u), replay all mandatory high checks, including every claimed-one witness. A mandatory rejection is a rejection, not a successful row. An actual immediate high acceptance gives a direct good row. Otherwise the exact remaining existential response is a selected reached zero address j and genuine w with B(j,w)=1.

For each such actual zero occurrence, the ordinary compiler constructs an exact explicit Tseitin CNF for the actual address-pinned B(j,w) with output one, or another fixed source-authenticated exact encoding with physical overhead paid. A single common c, chosen before u, may encode a generator of pins, block assignments of the actual clauses, owner labels and orientations, and optional restrictions. The generator is deterministic on the actual context and c. Generate and authenticate the full receipt residual and layout; no actual clause may be omitted, every actual variable occurrence retains its identity, owners are unique, extra private variables cannot alias other blocks, pins and orientations agree across occurrences, all indices and all clocks are checked. If any row fails this validation, every test in that row fails. An ordinary explicit layout can be checked by sorting actual variable and clause IDs; if using an indexed layout, full authentication must be paid, not assumed from a pointer. Any auxiliary restriction is in conjunction with the original block, not a relaxation.

The row's universal tests are:
- BOTTOM(i): create explicit local SAT query fixing normalized inputs to zero.
- LIFT(i,old,j): if old is a full physical satisfying assignment of the actual local G_i, and j is a valid normalized zero input coordinate, construct explicit query G_i with inputs fixed to the old input plus that bit, and with every normalized old-one owned output fixed to one. SAT is exactly the required lift. Other old output bits are free, and all private bits may be replaced. Antecedent-false tests pass only after mandatory row validation.
Each test uses the fixed ordinary exact SAT algorithm. Universal test choices include every block, every old full assignment and every valid coordinate; invalid padded choices cannot hide a real test. No extra existential tape is used for a SAT response. Invalid mandatory objects, query-generation overruns and timeouts reject. All source query bits and full local variables are included.

For polylogarithmically many actual zero rows use U2260's finite transposition:
  exists row i forall t P_i(t) iff forall (t_1,...,t_K) OR_i P_i(t_i).
Evaluate all selected row tests, including failed work, within the aggregate cap. If all tests of one row pass, section 2 gives a genuine satisfying witness of the actual B at that zero address, hence a genuine z of the unchanged R_H. This proves soundness for every admitted c, not only correct certificates. The high matrix has not acquired any new assumptions. One can include the original U2271 row mode in a fixed finite portfolio; the lift mode allows cross-block opposite unsafe directions and is justified by a separate proof.

Coverage requires that for one winning padded v there is ONE common c such that for EVERY actual u, an immediate branch accepts or at least one actual zero occurrence admits the authenticated signed owner-lift layout and all its tests. The theorem does not obtain this c merely from winning-root semantics.

## 4. Resource ledger and actual progression

Fix the ordinary SAT exponent p>=1 on COMPLETE explicit bit encodings before selecting fractional scales. Let r cap the full common certificate, g cap complete source generation, setup, layout generation and authentication, and d cap the full selected local SAT encoding, including all port and assignment bits, source IDs, restrictions and unit constraints. The same d bounds a selected test's full old assignment width and local replay cost (up to polylogs, or charge a larger exponent in g). Use U2412's actual root/branch/universal exponent rho with any fixed necessary slack; f=kappa=alpha=rho in its declared clock. There are only polylogarithmically many zero occurrences, but possibly polynomially many blocks; only the selected block's tests run per row after the full layout is authenticated. Aggregate test-index width is O(polylog M) times (M^d + 1). Ordinary same-machine branch work, including writing all queries, buffers, source accesses, repeated IDs, mandatory checking and failures, is bounded by
  q = max(rho, r, g, p*d).
If a proposed generator or parser takes more time, enlarge g; do not count a compressed reference as its expanded query. The physical padded v of m^delta bits is separately charged by U2260. No cost of the mathematical sweep process is used in the verifier.

Assume a fixed strict profile A*rho<delta<beta<1<A and q<1. On the actual fixed (L,complement H) progression, the ordinary low verifier with the exact common-c and transposed test convention has e=max(delta,Aq), max(1,e)<A. U2260 yields D'<=H<=1-D', so D'=0 and Q1 is genuinely FALSE for all sufficiently large members. Hence a winning root covered by the above common layout is excluded there. This is a conditional structural exclusion on that progression, not proof that H is complete or that the actual roots satisfy the lift condition.

For example p=5, rho=.48, r=.65, g=.8, d=.12 gives q=.8 and e=.968 if A=1.21, delta=.61, beta=.98. Direct SAT on the entire receipt would have declared exponent 2.4. These are illustrative sufficient budgets, not attained resource measurements. One same H with the usual exact low q=p*rho would already suffice if rho<1/p and high completeness were obtained; this new mode only addresses the regime where that full query budget is too large.

## 5. Countertests and precise limits

(a) Cycle separation from U2271. For n>=3 use n distinct blocks x_i=x_(i+1 mod n), each owning one x_i. Unpinned equalities have both unsafe directions at each variable; U2271 fails for zero pins. In fact under the specified singleton equality blocks with only consistent zero pins and local restriction (no additional global propagation/merging), U2271 requires that the unpinned vertices be an independent set in the cycle. If two neighbors are unpinned, their equality block is unsafe in both directions at each end; an adjacent block at either end is either another equality or a unit requiring zero, causing an opposite cross-block bad direction. Conversely independent unpinned vertices have two unit-zero incident restrictions, hence no opposite direction. Minimum pin count is ceil(n/2), also necessary for any consistent satisfiable pins since equality forces all pins equal. The ascending lift mode uses no pins and constant-width local tests: b=a, so when an input rises choose output one. At physical n polylog n receipt size, the local test encoding is polylog n. A fixed padded B can conjoin the equality cycle as auxiliary witness constraints without changing its induced proof, whenever an existing winning B has sufficient encoding slack. Unit propagation through the actual top AND and output-one constraint yields exactly these equality restrictions (or equivalent authenticated explicit encoding). This embeds the block separation into an actual allowed same-H receipt family conditional on such a root; it does NOT acquire a winning root on the actual final progression. Global unit propagation, quotienting equalities or regrouping blocks can also solve the control, so no unrestricted pin lower bound is claimed.

(b) Total local feasibility alone fails: x=not y and y=x are individually total as output relations but their conjunction is UNSAT. Hence replacing the upward lift by merely testing every input has some output is unsound.

(c) Satisfiability and compact syntax do not imply the lifting premise for a prescribed fine layout. A parity relation b=a1 XOR a2 is satisfiable and total, but no independent bit orientations make it nondecreasing in both inputs. For any orientation, its output toggles in opposite directions as the other input changes. The single-valued fibers therefore fail LIFT on some adjacent input step. Repeat an even-parity condition on each of three separate blocks over x,y,z with one owned variable per block; all zero satisfies them, every shared variable is genuinely used, and any unique ownership assigning an output to all three blocks forces one output per block. The prescribed no-pin layout fails for every orientation. If a block owns no output, total feasibility already fails for some inputs. These parity tests may be conjoined as independently satisfiable auxiliary witness constraints in an allowed same-H B with physical slack, preserving its positive address fibers' nonemptiness. Choosing all-zero pins, merging, deduplication, or an affine decoder escapes this particular control. This is not a lower bound on all common layouts or all proofs.

(d) Every satisfiable explicit residual admits a degenerate lift layout by pinning a complete satisfying assignment, but choosing that assignment separately AFTER u is not the required common c. Nor does compact recognizer existence give a compact uniform pin generator.

## 6. Marked collapse attempt and PIAC

ASSUME P=NP only in this paragraph. First fix actual ordinary Circuit-SAT/QBF2 and necessary fixed PH evaluator algorithms and finite time/circuitization exponents, including witness-search if used, before choosing any fractional profile. As in U2412, materialize exact Q1 on the short binary descriptor and run the fixed ordinary QBF2 algorithm at full physical size, yielding a fixed exponential-time descriptor language with PCP V. U2412's literal high H is sound; actual winning coverage still requires a compact B with sufficient PCP score. Its entire first tape and branch work must meet rho. The lifting property of a particular explicit layout is a fixed PH test (universal old assignments followed by local existential extensions), so qualitative collapse permits a polynomial evaluator on its COMPLETE encoding. It supplies neither the existence of a sufficiently small common layout nor a sublinear exponent on that encoding. Even if a compact winning B is granted, pointwise SAT witness search of exponent p_s can cost M^(p_s*rho+o(1)) per target; the collapse does not imply p_s*rho<1. The parity countertest refutes any automatic transfer to a fixed fine unpinned layout. No high completeness or all-u common c has been derived. END MARKED ATTEMPT.

The PIAC note concerns a distinct canonical hard source and adversarial continuation covers. A mathematical ascending sweep that proves existence of local witnesses supplies neither a paid causal strategy circuit nor a bound on the true optimized continuation class. The single local lift query is not a compiled protocol for f_(k,n). No PIAC crossing or FPT assertion follows. The combinatorial gluing proof does not bypass relativization; no nonalgebrizing or natural-proofs bypass shown. U2275/2276 remain separate diagnostics, not used as coverage. Alternating U2260 kept distinct from deterministic FLMV/Williams. No exact #SAT or cryptographic assumptions.

## 7. Executed finite audit

Exhaustively enumerated all 256 pairs of binary relations on one input and one owned output with cyclic dependencies. 49 passed BOTTOM/LIFT, none were UNSAT. Two UNSAT pairs had total local input fibers. Exhausted the four-fiber diamond example: lift true, zero monotone selectors. For equality cycles n=3..12 enumerated all 8,184 zero-pin masks, compared the exact U2271 unsafe-direction predicate with the vertex-cover condition, zero discrepancies; 836 masks passed, minimum pins ceil(n/2) at each size. These are finite tests of the lemmas, not asymptotic PCP acquisition or empirical runtime evidence.

Reproducible core (Python):
```python
from itertools import product
rels=[[(a,b) for a,b in product(range(2),repeat=2)
       if (mask>>(2*a+b))&1] for mask in range(16)]
def lift(R):
    return any(a==0 for a,b in R) and all(
        any(c==1 and d>=b for c,d in R)
        for a,b in R if a==0)
covered=bad=total_only_bad=0
for R,S in product(rels,repeat=2):
    sat=any((y,x) in R and (x,y) in S
            for x,y in product(range(2),repeat=2))
    good=lift(R) and lift(S)
    covered+=good; bad+=good and not sat
    total_only_bad+=all(any(a==i for a,b in T)
                        for T in (R,S) for i in range(2)) and not sat
assert (covered,bad,total_only_bad)==(49,0,2)
R=[{0},{2},{1},{1,2}]
assert all(any((b&c)==b for c in R[y]) for x in range(4)
           for y in range(4) if x!=y and x&y==x for b in R[x])
assert not any(all((b[x]&b[y])==b[x] for x in range(4)
                   for y in range(4) if x&y==x) for b in product(*R))
for n in range(3,13):
    allowed=[]
    for mask in range(1<<n):
        bads={i:[] for i in range(n)}
        for i in range(n):
            j=(i+1)%n
            loc=[(a,b) for a,b in [(0,0),(1,1)]
                 if (not(mask>>i&1) or a==0) and
                    (not(mask>>j&1) or b==0)]
            for ix,k in enumerate((i,j)):
                if mask>>k&1: continue
                dirs={v for a in loc for v in (0,1)
                      if tuple(v if l==ix else a[l] for l in (0,1)) not in loc}
                bads[k].append(dirs)
        ok=all(not any((0 in a and 1 in b) or (1 in a and 0 in b)
                       for i,a in enumerate(ds) for b in ds[i+1:])
               for ds in bads.values())
        assert ok==all((mask>>i&1) or (mask>>((i+1)%n)&1)
                       for i in range(n))
        if ok: allowed.append(mask.bit_count())
    assert min(allowed)==(n+1)//2
```

## 8. Remaining edge

Proved: finite relational cyclic gluing, selected exact SAT test implementation and malicious-certificate soundness for actual U2412 rows, fixed-layout cycle separation. Open: actual compact high root from collapse; one source-authenticated common generator of pins, owners and signs with all-u coverage and q<1. Next smallest target: test whether unit-propagated genuine receipt constraints admit an inexpensive indexed partition into monotone-lift blocks plus a small parity/nonmonotone conflict core with actual common pins; charge complete residual generation and every test. If the core is not subcritical, report the exact failed implication rather than inferring a lower bound against unrestricted SAT. Implementation choices were signed Boolean orientation, cyclic unique ownership, optional local underapproximations and explicit selected SAT lift queries. No claim of closure, and no claim that all final sources admit this layout.
