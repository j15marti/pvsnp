# Symbolic guard separator receipts (SGSR-1)
2026-12-12 09:03:49 UTC | A2 authenticated history | scoped native source-binding theorem and native representation separation; P versus NP open.

## Intake
Read AGENTS.md, targeted README, registry through U1712, original [U0465 PACD](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md), [U0341–42 ABRM](../../closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md), [IHD/IDC](../../../latex/indexed_history_diagonalization_2026-12-10.tex), [U0593 AXIOM-LOCAL](../../indexed_history_agents/09_dependency_fast_forward/2026-12-11_0258Z_AXIOM_LOCAL_WEIGHTED_HISTORY_ADMISSION.md), [U1471–72 cold ledger](../../closure_expansion/12_source_coverage/2026-12-11_1933Z_cold_ledger_cone_coverage.md), [U1683 relational cover](2026-12-12_070303Z_persistent_relational_block_cover.md), [U1698 guard-factored repartition](2026-12-12_080326Z_guard_factored_repartition_cover.md), [U1696 separator tables](../A1_canonical_source/2026-12-12_075654Z_separator_factored_forbidden_mask.md), [U1699 sparse replay](../A3_residual_algebra/2026-12-12_080953Z_sparse_seed_quadratic_replay.md), [U1701 partial mask](../A5_diagonal_proof_audit/2026-12-12_081730Z_counterstrategy_partial_mask_selection.md), [U1708 demand anchor](../C3_index_CM_transfer/2026-12-12_084309Z_value_anchor_checkpoint.md), [U1712 OR closure](../A1_canonical_source/2026-12-12_085609Z_join_closed_forbidden_mask.md), and pnp [DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md). Targeted excerpts and original statements, not independent certification of entire registry. New scope: one-way symbolic separator receipts reused for all bag-local target obligations of a native action, without exact message tables, positive guard witnesses or Skolem extension maps, plus a native bounded-disjoint-block cover separation. Classical tree joins/semijoins and implication DAGs are credited.

## 1. Symbolic guard separator receipt theorem (unconditional)
Fix d>=3 before N grows, exact U0465 native ordinary fixed-tape finite-alphabet NTM on full external x of physical length N, H=N^(d-1), literal input and initialization, exact legal transitions, earliest-arrival labels as U1683/U1698. Replace one row's disjoint product by a conjunction of explicit ordinary Boolean relations on named native work cells, possibly overlapping. The row has the same explicit header and nonaccepting label t. Work symbols have fixed legal encodings; unlisted cells are independent legal top, not guessed constants.

For a genuine scanned-symbol tuple g and chosen action, assign the source factors, legality constraints for named cells, and all guard pins to bags of one supplied finite tree. Include all needed free cells, and require the pulled-back scope of each tested target factor to lie in a bag (additional bags allowed). Each factor is assigned once to a containing bag. Every cell's bag occurrences must induce a connected subtree. Let B_i be bag i, F_i the conjunction of its assigned factors (including guard pins), S_ij=B_i intersect B_j. Use a common explicit guessed Boolean circuit M_ij on S_ij for every directed edge i->j. An empty separator has a one-bit constant circuit. These circuits need not be exact projections, and no existential support map is required.

Check each ordinary residual
 E_ij(a)=F_i(a) AND (AND_{k adjacent i, k!=j} M_ki(a|S_ki)) AND NOT M_ij(a|S_ij)
as UNSAT. Every operand is an ordinary explicit circuit; actual copies, port names and wires are charged. Define the local belief
 K_i(a)=F_i(a) AND AND_{k adjacent i} M_ki(a|S_ki).

Claim 1: every globally feasible guarded source assignment satisfies every directed message and every K_i. Proof: for i->j induct on the number of tree nodes in the component on i's side after deleting the edge. All incoming messages except j->i are from smaller components; their restrictions are true by induction. E_ij UNSAT implies M_ij true. This proof does not need running intersection for soundness, only the tree and consistent actual IDs. It does not infer an exact projection from the implication.

Claim 2: for any finite relation family with the stated running intersection property, there is a choice of exact message functions such that K_i is the projection of the guarded global join onto B_i, simultaneously for all bags. Take M_ij to be the existential projection of the join of the i-side factors onto S_ij. The recurrence equals projection of F_i AND all other incoming messages: any local assignment extending each incoming component can glue these extensions, because running intersection places any shared cell of distinct components in B_i, where the values agree. Conversely any full assignment projects to each component. The same gluing with all neighbors proves the K_i identity. These finite functions can always be represented by truth tables or ordinary Boolean circuits, with no compactness bound. In particular every E_ij is UNSAT for this exact choice.

Claim 3: certify an impossible guard by K_r UNSAT at any one bag r. Otherwise route ALL actual actions under that guard (even if its true feasible set is empty) to rows with correct literal next headers and label <=t+1, or genuine nonaccepting terminal status. An accepting action is forbidden unless the guard emptiness is certified. For each routed action and each target factor T on D, its exact pullback P(a) substitutes the literal written constants into T, retains every unwritten original cell ID, and incorporates legal symbols. Choose a bag containing its remaining scope and check K_i AND NOT P as UNSAT. If every target residual verifies, all feasible guarded sources move into the chosen target conjunction. No requirement that the guard is actually feasible for this route; soundness follows from Claim 1. If the guarded image is contained in the chosen target and the scope containment holds, Claim 2 supplies complete finite certificates for all these checks. A guard is ruled out iff its exact K_r is empty. This replaces U1698's positive guard completion witnesses and disjoint-factor restrictions with shared symbolic messages. A single target row is still required per routed action. A union of target rows would require separately authenticated coverage; this theorem does not grant it.

For the complete native row graph, verify the literal initial row (all assigned factors on the actual initial symbols), all header/clock conventions, nonaccepting rows, and actual action enumeration independent of guesses, including final reachable accepting halts. For every t<H process all legal guard tuples and actions as above, no omitted edge; t=H needs no outgoing edge. U1683 earliest-label induction now proves no accepting branch: every genuine step-j state is contained in some row labeled <=j; the verified actual transition yields a row labeled <=j+1 or genuine rejecting terminal. A row's nonaccepting property excludes acceptance up to H. The row graph itself may be cyclic; message dependencies cannot be circular. One shared witness contains the entire row graph, trees, and messages.

## 2. Physical charge and one slowdown
Use U0341–42 exact sort/merge adaptive addressed-read log validation on ordinary fixed tapes. Include full x, all certificate bytes, parsing, guessed trees, every bag and edge incidence, endpoint copies, factor-to-bag assignment, literal guard and transition extraction, every copied message and gate, all source-binding, proof topology, routing, resets and failed guesses in Q. Rooted-tree validation can use strict parent ranks and exactly one root. Running intersection can be tested with sorted per-cell counts: occurrences minus tree edges carrying that cell is one for every nonempty occurrence set (the induced subgraph is a forest). Charge endpoint lists and all comparisons. No external immutable table or digest trust. AXIOM-LOCAL and U1471 cold ledger may reuse exact typed receipts only when guards, scopes, parent IDs and actual bytes are authenticated; their existence is not supplied by hashing. DOUBLE-WRAPPER may alias genuinely identical source data, not discard its construction or decoding cost.

Let L_v be the complete physical lengths of all E, emptiness and target residuals (including additional source checks); r_v free Boolean input counts; D_v any registered authenticated exact structural-check charge. Copying incident messages at high-degree bags or across many target checks counts each time. No hidden free DAG expansion. U0341–42 give one ordinary sound NTM with successful time soft-O(Q+sum_v min(D_v,2^r_v L_v)), using all-branch fixed rational clock and strict slack. Conservative simultaneous work space O(T), working CM O(T^2), input-inclusive CM O(T(T+N)), fixed-cut bit traffic O(T). These are NTM bounds, no deterministic Williams profile.

MARKED CONTRADICTION ONLY: assume NP=coNP. Fix actual ordinary explicit Circuit-UNSAT NTM exponent gamma>=1 before d. Add L_v^gamma to the minimum. If for some fixed delta>0 one fixed-d uniform scheme covers all but vanishing distinct accepted external x mass along infinitely many original lengths, with Q+sum L_v<=N^(alpha(d)+o(1)), max L_v<=N^(lambda(d)+o(1)), alpha<=(1-delta)d and lambda=o(d), then alpha+(gamma-1)lambda<d-1 at sufficiently large fixed d. U0465 rules out the resulting admission on its own eventual native prefix, a positive fraction of accepted x. No count of witness pairs. The scheme and clocks precede its own prefix. END CONTRADICTION. No proof of these compact covering certificates for the actual self-prefix. IHD's single ca slowdown is available for an already ordinary existential verification under the marked deterministic collapse; an existential-universal index generally incurs c^2 a in deterministic IHD. Here outer guessing remains nondeterministic and the charged local UNSAT moment is applied once. Turning the complete NTM into a deterministic decider may add a further slowdown. Do not conflate the two arguments.

## 3. Native exponential bounded-disjoint-block separation (unconditional)
Fix any integer b>=1. Construct one ordinary fixed-code NTM M_b, not depending on N, that reads the N input symbols (ignoring their values). For each symbol it nondeterministically chooses a bit and copies it to b+1 consecutive work cells. Finite control stores the bit and a counter up to b+1; a constant number of tapes and finite alphabet suffice. It resets the two heads to a common start checkpoint and enters a checking phase. In this phase it scans exactly N groups, using the read-only input solely as a length counter; it accepts if a group has nonbinary or unequal entries and otherwise rejects after the scan. No other work cell affects this phase. All native paths reach a fixed header at the checkpoint at one time j=O_b(N) independent of bit choices; the machine can use fixed-length transition sequences per symbol. All 2^N independent constant-bit group patterns are reachable there. The check phase is deterministic and takes O_b(N). Thus actual M_b rejects every input and has no accepting branch, yet every binary nonconstant group pattern at the checkpoint would cause an accepting continuation. Fix the eligible native prefix for this actual code. For d>=4 eventually j plus all check steps <H.

Take any sound U1698-style inductive row cover of this computation whose rows are products of disjoint work-cell factors of size at most b, with unlisted cells top. For each true checkpoint state some containing row has the exact checkpoint header and label <=j. Every such row must exclude all binary nonconstant group patterns: otherwise the actual deterministic accepting continuation of that state would be forced through verified edges, before H, contradicting nonaccepting headers. Restrict the row to binary group cells (project away unused cells, if needed, within each factor); this remains a disjoint product and is contained in the group equality relation. Every group crosses >=2 independent blocks. If a row contains two true patterns differing on a group, independently select the first tuple from one block and the second from another to obtain a nonconstant group, contradiction. Therefore each row contains at most one true group pattern. At least 2^N such rows are necessary, even if each row uses a different partition and arbitrary explicit relation circuits within the size cap. This is an actual native control, not merely an abstract product identity, but restricted to the stated inductive row interface. Blocks of size b+1 remove the lower bound; arbitrary invariant circuits are not excluded.

By contrast SGSR admits this source with O_b(N^2 polylog N) total certificate and exact deterministic local checking work (or ordinary NTM work with the charged extraction). At each O_b(N) native stage use O(1) possible headers, and a relation for each adjacent pair in a group plus unary constraints. Unwritten cells are literal blank; fully written groups are binary equal; a partly written group is pinned to the bit in the control for its written positions, blank otherwise. During checking the currently checked group is pinned to the bit already read when control holds one; all other groups remain equal. Reset moves do not change group relations. Every row describes exactly the possible values of the listed group cells conditional on its header; no relation between groups. Outside cells are unused. These scopes fit a chain of adjacent-pair bags per group, connected across groups by empty separators (single-cell cases can use unary bags). Each bag has <=2 native cells, bounded degree, so exact guard-conditioned messages have constant-size tables, including empty ones. Every pulled-back target factor fits a corresponding bag. All rows and their outgoing actual transitions are certified as in Section 1. Each row requires O_b(N) bags, factors and messages even without reuse; O_b(N) rows; IDs and physical input access via ABRM add only polylogarithmic overhead. Literal initialization and row stage/clock checks paid. Thus the same fixed source has a subcritical ordinary admission at d>=4 for this particular cylinder, without collapse. It cannot establish coverage of the final verifier's own cylinder, since U0465 already excludes that. No general P versus NP implication.

## 4. Red-team and finite exact tests
All-zero messages on a three-cycle with all factors true satisfy the naive cyclic same-form implications, while every local belief is false and the global join is nonempty. Thus circular receipt reuse is unsound. Dropping a guard pin is likewise unsafe if later claims depend on it; include all pins once with actual IDs. Overapproximate messages may be all true (always satisfy E) but target or emptiness proof can fail: this is a completeness cost, not unsound acceptance. Omitting running intersection does not invalidate implication soundness on a tree but destroys exact gluing completeness: A=B, B=C, A!=C has consistent pairwise projections but empty join. Exact separator truth tables may have exponential physical lengths; symbolic circuits may be much smaller, but not guaranteed. In particular a one-bag arbitrary predicate F and false proposed message to an empty-separator neighbor makes E=F, giving an explicit coNP-complete local test. It is therefore incorrect to treat all symbolic receipt checks as easy merely because a tree is used. Neither U1708's deterministic history authentication nor one rejecting branch proves universal rejection of a nondeterministic native source. No source contraction follows merely from choosing a short hash chain.

Executed Python finite audit: all 4096 triples of two-bit relations on path bags (0,1),(1,2),(2,3). All 12,288 exact belief projections matched brute-force join. All 1,048,576 possible directed unary-message table choices across these triples checked; 40,192 passed every one-way implication, and each passing choice contained every genuine projected tuple. Exhaustive 96,935 rectangular closure comparisons for group sizes b+1 with (b,k)=(1,4),(2,2),(3,2), all partitions of maximum size b and all subsets of >=2 true patterns: every rectangle contained a forbidden pattern. These validate the finite identities, not the native machine implementation or asymptotic self-prefix existence.

Reproduction (Python):
```python
from itertools import product
from functools import lru_cache
nbs=((1,),(0,2),(1,))
arcs=((0,1),(1,0),(1,2),(2,1))
sep={(i,j):max(i,j) for i,j in arcs}
def bit(v,i):return (v>>i)&1
valid=checks=exact=0
for fs in product(range(16),repeat=3):
    local=[[a for a in range(4) if bit(fs[i],a)] for i in range(3)]
    def sb(i,j,a):return bit(a,sep[i,j]-i)
    @lru_cache(None)
    def msg(i,j):
        out=0
        for a in local[i]:
            if all(bit(msg(k,i),sb(i,k,a)) for k in nbs[i] if k!=j):
                out|=1<<sb(i,j,a)
        return out
    act=[z for z in range(16) if all(bit(fs[i],(z>>i)&3) for i in range(3))]
    pr=[{(z>>i)&3 for z in act} for i in range(3)]
    for i in range(3):
        r={a for a in local[i] if all(bit(msg(k,i),sb(i,k,a)) for k in nbs[i])}
        assert r==pr[i];exact+=1
    for ms in product(range(4),repeat=4):
        d=dict(zip(arcs,ms));checks+=1
        if not all(all(not all(bit(d[k,i],sb(i,k,a)) for k in nbs[i] if k!=j)
                       or bit(d[i,j],sb(i,j,a)) for a in local[i]) for i,j in arcs):continue
        valid+=1
        for i in range(3):
            assert pr[i]<={a for a in local[i] if all(bit(d[k,i],sb(i,k,a)) for k in nbs[i])}
assert (checks,valid,exact)==(1048576,40192,12288)
def partitions(n,b):
    def rec(i,ps):
        if i==n:
            yield tuple(tuple(p) for p in ps);return
        for p in ps:
            if len(p)<b:
                p.append(i);yield from rec(i+1,ps);p.pop()
        ps.append([i]);yield from rec(i+1,ps);ps.pop()
    yield from rec(0,[])
count=0
for b,k in [(1,4),(2,2),(3,2)]:
    n=(b+1)*k
    eq=[sum(((1<<(b+1))-1)<<(i*(b+1)) for i in range(k) if a>>i&1) for a in range(1<<k)]
    def proj(z,p):return tuple((z>>i)&1 for i in p)
    for ps in partitions(n,b):
        for mask in range(1,1<<len(eq)):
            if mask.bit_count()<2:continue
            chosen=[z for i,z in enumerate(eq) if mask>>i&1]
            prs=[{proj(z,p) for z in chosen} for p in ps]
            assert any(z not in eq and all(proj(z,p) in r for p,r in zip(ps,prs)) for z in range(1<<n))
            count+=1
assert count==96935
```

## 5. Literature and open edge
Beeri, Fagin, Maier, Yannakakis, [On the Desirability of Acyclic Database Schemes](https://cse.unl.edu/~choueiry/Documents/jacm83a.pdf), JACM 1983, printed p.486, Conditions 3.7–3.9 and Theorem 3.4: join-tree conditions and consistency, visually checked p.486. Williams, [Inductive Time-Space Lower Bounds for SAT and Related Problems](https://people.csail.mit.edu/rrw/sat-journal-final.pdf), printed p.12, Theorems 2.4–2.5, visually checked. These support the classical structural and complementary hierarchy ingredients, not compact self-prefix existence. The receipt argument and hierarchy skeleton relativize with matching local oracle semantics; explicit ordinary residualization cannot simply simulate arbitrary oracle queries for free. No constructive large useful property of truth tables or demonstrated bypass of natural proofs, and no extension to algebraic oracles or demonstrated bypass of algebrization. No ETH/SETH, cryptographic assumption, or claimed deterministic Williams crossing.

Next smallest target: actual source-specific compact row-factor and separator receipt acquisition for native self-prefix, not a larger fixed easy cylinder. Seek a single fixed-d scheme with Q+sum L_v<=N^((1-delta)d+o(1)) and max L_v<=N^(o(d)+o_N(1)). Prefer a truly collapse-sensitive symbolic message (nontrivial ordinary residual) rather than unconditional constant-width tables. In U1712's mask variant, a common source-sound join-closed family still needs source binding and a nonempty positive assignment; SGSR does not prove either universal property. The precise remaining gap is acquisition of a common subcritical proof for distinct co-positive native inputs, including the actual final verifier's prefix. P versus NP open.
