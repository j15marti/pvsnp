# Join-closed forbidden-mask admission (JCFM-1)
2026-12-12 08:56:09 UTC | A1 canonical source | scoped exact diagonal and charged compiler; separation open.

## Intake
Read AGENTS.md (256265fc), targeted README (6a91afb4) and registry (9effe784, through U1709), original [U0465 PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [U0341–42 ABRM](../../closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md), [U1582 suffix promise](2026-12-12_015705Z_suffix_selected_universal_promise.md), [U1666 disjunctive](2026-12-12_060149Z_selector_confined_disjunctive_admission.md), [U1681 ordered mixed polarity](2026-12-12_065750Z_ordered_mixed_polarity_admission.md), [U1696 separator selection](2026-12-12_075654Z_separator_factored_forbidden_mask.md), [U1701 partial counterstrategy](../A5_diagonal_proof_audit/2026-12-12_081730Z_counterstrategy_partial_mask_selection.md), [U1700 negative cover](../A4_charged_admission/2026-12-12_081701Z_separator_negative_cover_moment.md), and relevant pnp [GD11](https://github.com/j15marti/pnp/blob/main/research/hcl201/guarded-dag/2026-11-24_1100_GD11.md). Checked recent commit list through 3b71204. Targeted inspection, not exhaustive certification. New move: dispense with global earlier-mask exclusion, canonical minimum and all table joins when the *semantic* forbidden-mask family is join-closed. Classical dual-Horn closure and semilattice identities are not claimed new.

## 1. Join-closed native mask diagonal (unconditional)
Retain exactly U1582's zero-padded full-N-bit promise F_N, b(N)=floor(log2 log2(N+4)) eventually, fixed ordinary outer suffix interpreter U, common finite-alphabet fixed-tape NTM normalization, fixed integer d>=3, and native simulated clock H=N^(d-1). For fixed selector p the slice has q=2^(b(N)-|p|) distinct members eventually; its actual native acceptance mask B has B_j=1 iff the native clocked machine accepts member j. Full external input x, not a compressed surrogate, goes to U and its decoded machine.

Let D be one fixed deterministic generator on canonical (N,p), independent of the tested member and all nondeterministic proof choices. Define one exact semantic family M subset {0,1}^q, common to the whole selector. Require eventual per-fixed-selector source soundness B notin M. This is an actual source-binding premise, not a property inferred from mask syntax. Let V be any uniform clocked ordinary NTM verifying masks with one common selector header; every verified mask belongs to M. On every selector where any verification succeeds require M closed under coordinatewise OR of two of its elements. The proof of closure may itself be certified as below. The verification need not cover all of M, and the family of masks verified under the time cap need not be closed.

Construct A(x): scan/parse the full input, reject off-promise, determine selector p and position j, guess z and run V on canonical (N,p,z) with a common member-independent allowance, accept iff V succeeds and z_j=1. Reserve worst-case scan overhead and clock all branches strictly below N^(d-1) with fixed exponent slack. The same successful verification may be replayed by each member whose bit is one. Let p*=code(A) in U1582's actual native coding. For all large N, B equals A's acceptance mask on its own slice, since all successful branches fit the native clock after paid normalization, and no native acceptance is fabricated.

If E is the finite set of all masks verified within cap on that slice, then B=OR_{z in E} z (empty OR is zero). If E nonempty, B belongs to M by iterated semantic OR closure, even if no affordable proof exists for B itself. This contradicts B notin M. Thus E is empty, B=0, the whole self-selector is co-positive, and no mask verifies at all (including the zero mask). It occupies fraction 2^(-|p*|) of distinct F_N inputs. This strengthens the *implementation interface* relative to U1696/U1701 for this restricted structural class: no least-mask or full semantic-family computation is needed. It does not establish an inclusion between unrestricted existential coverage conjectures. The ordinary algorithm never computes the union; union is used only in the proof of its actual language membership. No witness-counting or free global proof merge.

## 2. Local merge residual theorem (unconditional)
Use U1696/U1701's fixed explicit factor generator, with full source binding:
  a=(z,w,u_1,...,u_k),  M={z: exists remaining a, forall i,y F_i(a|S_i,y)=0}.
All shared IDs are checked, private existential bits are retained in the same full assignment, and every factor and source port is actually emitted. Require B notin M. This premise must hold even for masks that have no affordable verifier.

Fix one per-coordinate merge rule, OR on mask bits and OR or AND on each witness bit, using a single common polarity vector fixed by D (OR on all bits is a special case). For each factor i, let a_i,b_i be two local projections and m_i the restriction of their common coordinatewise merge. Optionally supply ordinary challenge maps J_i^L,J_i^R from (a_i,b_i,y) to legal challenge strings of F_i, with exact ports and widths. Require ordinary UNSAT of
  C_i(a_i,b_i,y)=F_i(m_i,y) AND NOT F_i(a_i,J_i^L(a_i,b_i,y)) AND NOT F_i(b_i,J_i^R(a_i,b_i,y)).
Identity maps are permitted. Full map descriptions, copies, gate IDs, routing and all map evaluation semantics are charged. Maps may be guessed with each successful verification; soundness of C_i implies closure of the same fixed M, independently of which valid map is guessed. No extra global universal-existential checker is used.

Proof: if a,b are both feasible, their local factors vanish at EVERY legal challenge, including both mapped challenges. If their merged a* violates any factor at y, C_i would be SAT. Hence a* is feasible and its mask is z OR z'. Shared coordinates merge consistently by the common polarity rule. This proves M is OR-closed. It is not necessary that all feasible witnesses have short verification proofs or that the merged witness be computed by A. Verify a proposed mask using one common explicit a plus each ordinary positive residual P_i(y)=F_i(a|S_i,y) UNSAT and all C_i UNSAT. These are separate ABRM obligations with genuine ordinary Boolean gates. Neither the complete M nor the earlier-mask residual G of U1701 is required. The proof still applies if some M elements lack affordable proof or if distinct valid maps are used on different branches. If generator or semantic source relation changes with guessed witness, the proof fails unless a common source-sound join-closed ambient family is independently established.

## 3. Full charge and collapse-sensitive crossing
Let Q include full input scan, header, D construction, emitted factors, common polarity metadata, common a, all guessed maps, local circuit copies and constants, actual source authentication, all descriptors, adaptive extraction, sorted routing, and other setup. Let p_i,c_i be complete encoded lengths of P_i,C_i, r_v free input counts and D_v registered exact structural-check costs. U0341–42 authenticate immutable adaptive reads with exact sorted transcripts and use one ordinary sequential fixed-tape NTM, whose successful time is soft-O(Q+sum_v min(D_v,2^r_v L_v)); all failed branches are cut off at a fixed rational clock with strict exponent slack. L_v ranges over the multiset of actual positive and merge residuals, including additional required source checks. Conservative simultaneous workspace S_work=O(T) and CM_work<=O(T^2), input-inclusive CM<=O(T(T+N)); fixed-cut bit movement O(T). No separate deterministic time-space crossing, no oracle.

MARKED CONTRADICTION ONLY: assume NP=coNP. Fix one actual ordinary Circuit-UNSAT NTM with exponent gamma>=1 before choosing d. Add L_v^gamma to the minimum. In particular if Q and total actual residual length <=N^(alpha(d)+o(1)) and max actual residual length <=N^(lambda(d)+o(1)), the full time exponent is <=alpha+(gamma-1)lambda. With fixed delta>0, alpha<=(1-delta)d and lambda=o(d), sufficiently large fixed d give strict slack below d-1. It is enough to derive, for every fixed eventually wholly co-positive selector, recurring nonempty M with ONE affordable positive assignment and authenticated local merge maps/residuals; soundness must hold on every fixed selector eventually. Scheme and clock precede the final self-selector; subsequences may depend on p. No global G or classification required. Section 1 forces the actual self-selector to lack all verified masks, contradicting the independent recurring-coverage premise. END CONTRADICTION. The premise remains open; no inference from the collapse alone is known.

## 4. Hostile controls and repairs
* Sound individual masks do not suffice: M={01,10}, actual B=11. Both individual masks differ from B, but their OR equals B. In particular separate sound proofs that both masks are forbidden are not enough. This is why dropping U1701's global selector without checking closure is invalid.
* Pairwise semantic closure of M suffices even if only an arbitrary nonempty subfamily E is cheaply verified. The union can lack an affordable proof; its semantic membership already contradicts source soundness. This removes an otherwise tempting extra merge-budget assumption.
* Shared-witness OR may fail even when masks are closed: F(z,w)=1 iff w=z (feasible iff w=NOT z), one mask and one witness bit. OR on both witness bits fails for (0,1),(1,0); AND on witness and OR on mask repairs it. This is a finite relation control only.
* Same-challenge closure is strictly stronger than mapped closure: F(z,y)=[low bit of z is 0 AND y=z] on 3-bit masks/challenges. M={z:low bit=1}. For a=100,b=010,y=110 the same-y residual is true. Maps J_L=a,J_R=b make the residual identically false, since any merged low bit zero implies both original low bits zero. Thus valid local challenge maps can avoid rejecting an OR-closed semantic relation.
* Exact coNP-completeness of a single same-challenge merge test: given arbitrary ordinary circuit phi(y), set F(z,y)=[z=00] OR ([z=11] AND phi(y)) on two mask bits. The actual M contains 01 and 10, excludes 00, includes 11 iff phi UNSAT. The identity-map merge residual is UNSAT iff phi UNSAT (if phi SAT use a=01,b=10 and satisfying y; if phi UNSAT F=[z=00], trivially closure). This is a linear-size up to encoding reduction; membership follows from ordinary residual UNSAT. The example is source-sound on a known all-rejecting B=00 control, not a derivation for arbitrary native code. No deterministic shortcut to generic merge testing is claimed. This is a genuinely nontrivial residual type suitable for the marked collapse lane.
* Nonempty M is not automatic. Source soundness and closure admit M empty on every selector; closure checks alone prove no coverage. Conversely raw complement of B is not generally OR-closed (B with at least two one bits). A generic arbitrary-mask source-sound compiler cannot merely omit canonical selection.
* GD11 signed DAG can supply ordinary local source-check residuals on authenticated acyclic guarded graphs; signed cancellation of counts does not imply semantic merge closure or B exclusion for arbitrary native computation. No use of signed count as a Boolean witness.
* U1700 can discharge a merge or positive residual with exact guard coverage only when the full costs including the collective guard check are paid. No free source unroll; materializing H native steps already violates strict slack.

## 5. Executed exact finite audit
Python checked all 256 families of 3-bit masks, all 6305 nonempty subfamilies across them; 122 families (including empty) are OR-closed, zero failures of the union-in-M identity for closed families. There were 1059 nonempty subfamilies whose union left their ambient family across all controls. In 512 triples for the mapped-challenge example, the identity residual was true twice and mapped residual never true. Checked all 256 truth tables of phi on 3 inputs and 128 triples each for the coNP reduction, with zero discrepancies (some generator any() checks short-circuit; 32768 is the potential full grid, not the actual number evaluated). Reproducible code:
```python
from itertools import product
from functools import reduce
from operator import or_
closed=subsets=failures=bad=0
for f in range(256):
    M=[z for z in range(8) if f>>z&1]
    ok=all((x|y) in M for x in M for y in M)
    closed+=ok
    for s in range(1,1<<len(M)):
        A=[z for i,z in enumerate(M) if s>>i&1]
        u=reduce(or_,A,0)
        subsets+=1
        failures+=bool(ok and u not in M)
        bad+=u not in M
assert (closed,subsets,failures,bad)==(122,6305,0,1059)
def F(z,y): return int((z&1)==0 and y==z)
same=mapped=0
for a,b,y in product(range(8),repeat=3):
    same+=F(a|b,y) and not F(a,y) and not F(b,y)
    mapped+=F(a|b,y) and not F(a,a) and not F(b,b)
assert (same,mapped)==(2,0)
for table in range(256):
    def G(z,y): return z==0 or (z==3 and bool(table>>y&1))
    is_unsat=not any(G(a|b,y) and not G(a,y) and not G(b,y)
                     for a,b,y in product(range(4),range(4),range(8)))
    assert is_unsat==(table==0)
```
Finite tests validate logical identities only.

## 6. Literature, scope and next smallest target
Schaefer, The Complexity of Satisfiability Problems (STOC 1978), p.216 and case (c), [primary PDF](https://www.khoury.northeastern.edu/home/lieber/courses/csg260/f06/materials/papers/max-sat/p216-schaefer.pdf) (text inspected, screenshot unavailable): weakly positive/dual-Horn explicit formulas have tractable satisfiability; this does not yield compact universal representations of actual source obligations. Cook and Reckhow, [The Relative Efficiency of Propositional Proof Systems](https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf), 1979, p.37 Props 1.1 and 1.4 (PDF page image checked): polynomial proof length under the marked collapse is in the explicit statement length, not compressed native source length. [Baker–Gill–Solovay](https://doi.org/10.1137/0204037), [Razborov–Rudich](https://eccc.weizmann.ac.il/report/1994/010/), [Aaronson–Wigderson](https://eccc.weizmann.ac.il/report/2008/005/) primary abstracts checked. Diagonal and OR identities relativize in appropriately matching native models; ordinary explicit residualization would need to account for oracle semantics, which are not assumed. No constructive large useful truth-table property is supplied; no claim of escaping natural proofs or algebrization. No cryptographic assumption, ETH or SETH.

Next smallest target: start with U1698 guard-factored actual native transitions and derive one common mask/witness polarity vector and local challenge maps for an independently source-sound, nonempty forbidden-mask network on every eventual wholly co-positive selector, including the final verifier's own code. Retain Q<=N^((1-delta)d+o(1)) and local complete lengths N^(o(d)+o_N(1)). This is a structural alternative to the expensive earlier-mask residual, not its generic solution. A proof may instead establish the semantic union closure directly; no affordable join witness needed. Failed attempt: derive coverage from explicit dual-Horn tractability or local merge completeness; neither yields the necessary original-scale source binding/nonempty network. No closure of P versus NP.
