# One exact source-bound proof can cover every cut without reconstructing the history

December 11, 2026. Assigned diagonal-reflection lane. Status: proved source-specific counterexample to the proposed mandatory extraction inference, with finite tests. This is an all-cut consequence of prior relational-invariant constructions, not a new general lower bound or a P versus NP proof.

## 1. Exact issue tested and prior results reused

The proposed strengthening was to commit one shared proof index before an adversary selects a cut and a fresh independent challenge stream. The hoped-for implication was that the proof must then retain the original history, reacquire enough of it, or pay equivalent verification work on each challenge.

That implication is false if the proof only verifies a relational rejection property. The same exact proof can establish an invariant for every history and every cut while encoding none of the individual response values. A source-specific theorem is a different object from a concrete per-run receipt.

This note reuses the following original results. U0164 proves the soundness of source-authenticated vanishing-feature identities with state-dependent multipliers; its local verification costs remain charged. U0376 supplies uniformly indexed local relational proofs for synchronized circuit copies and explicitly extends to bounded local product relations. U0375 and the U0376 discussion distinguish these mixed proofs from interfaces that reconstruct a boundary function. U1545 already shows that a single private witness across all universal challenges does not turn the sum of counterfactual transcript lengths into one branch's actual work. U0473 in the prior causal sparse reread note proves the stronger state/probe parity tradeoff; the same original note gives a cheap local proof for a full reread implementation. None is presented here as a new theorem.

Original proof links:

1. U0164: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/bitmap_closure_agents/06_williams_transfers/2026-12-11_1528Z_backward_sparse_signed_observables.md
2. U0376: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/time_indexing_agents/02_epsilon_contraction/2026-12-10_2215Z_synchronized_relational_index_and_interpolation_gap.md
3. U0375: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/time_indexing_agents/02_epsilon_contraction/2026-12-10_2130Z_virtual_separator_interpolation.md
4. U1544/U1545: https://github.com/j15marti/pvsnp/blob/e11a85ad09510db67f469607d155533b427e31f3/research/closure_expansion/19_proof_complexity/2026-12-11_2052Z_dynamic_team_challenge_receipts.md
5. U0473, causal sparse reread proof: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/time_indexing_agents/06_proof_integration/2026-12-11_0310Z_causal_sparse_reread_covering_radius.md

The new point tested here is the quantifier strengthening itself: one fixed source-bound invariant remains valid after universal selection of every cut, with fresh challenges and a nonlinear source representation. The additional quantifiers do not establish a value-reconstruction interface.

## 2. Nonlinear source and exact all-cut certificate

All algebra in this section is over GF(2). Let the source make independent binary choices

\[
X=(x_0,\ldots,x_{m-1}).
\]

The source writes X to one tape and, using its previous two choices, writes a second tape

\[
z_i=x_i+x_{i-1}x_{i-2},\qquad x_{-1}=x_{-2}=0.
\tag{1}
\]

This is nonlinear for m at least 3. It is a bijection: recover the bits in increasing order by

\[
\widehat x_i=z_i+\widehat x_{i-1}\widehat x_{i-2},
\qquad \widehat x_{-1}=\widehat x_{-2}=0.
\tag{2}
\]

After generation, the source rewinds both tapes. At each prefix it may stop, or draw a new independent challenge bit y_i. It uses this same authentic choice in both updates

\[
a_{i+1}=a_i+y_ix_i,\qquad
b_{i+1}=b_i+y_i\widehat x_i,\qquad a_0=b_0=0.
\tag{3}
\]

At the selected stopping cut j, including j=0 and j=m, the source accepts exactly if a_j differs from b_j. Nondeterministic acceptance has its ordinary existential meaning: one accepting concrete branch would invalidate rejection. No arithmetic cancellation between different branches is used.

Define source residuals and relational errors

\[
\ell_i=z_i+x_i+x_{i-1}x_{i-2},\quad
e_i=x_i+\widehat x_i,\quad d_i=a_i+b_i.
\]

There are exact local identities on every Boolean assignment, including assignments that violate the proposed invariant:

\[
e_i=\ell_i+e_{i-1}\widehat x_{i-2}+x_{i-1}e_{i-2},
\tag{4}
\]

\[
d_{i+1}=d_i+y_ie_i.
\tag{5}
\]

For (4), expand its right side. The two copies of x_(i-1)x_(i-2) and the two copies of x_(i-1) times decoded_(i-2) cancel in the polynomial identity, leaving x_i+z_i+decoded_(i-1)decoded_(i-2), exactly its left side. This cancellation verifies an identity on one actual state; it does not cancel acceptance across different source choices.

The exact source equations (1) give every ell_i=0 after that cell has been generated. Starting from zero errors, (4) gives e_i=0, and then (5) gives d_i=0. Thus every possible stopping test rejects, for every X and every challenge prefix Y.

**All-cut claim.** One fixed certificate consisting of the exact source identity, the zero base cases, (4), (5), and the terminal test proves

\[
\forall m\ \forall X\ \forall j\le m\ \forall Y\in\{0,1\}^{j}:
\operatorname{Accept}(X,j,Y)=0.
\tag{6}
\]

The certificate is fixed before m, X, j, or Y are chosen, except for public size metadata when a concrete indexed representation requires it. Its soundness is finite induction. The same proof covers arbitrary physical cuts of the native execution: a reachable prefix during generation is extended by the remaining arbitrary X choices; a reachable prefix during scanning is extended by the remaining arbitrary Y and stopping choices. All such completions are instances of the same induction. At a partial native microstep, use the fixed instruction's exact transition semantics to complete that step. No concrete history needs to be recovered by the proof checker.

The construction can also be viewed as a source-authenticated relational invariant for a nonlinear reversible encoding. Its novelty here is the explicit refutation of the proposed all-cut quantifier repair, not a claim of priority for relational program verification.

## 3. What an actual response interface would force

Now require a different interface: after reading X, retain a k-bit state s(X), discard all access to X and Z, and later output the actual value

\[
F_X(Y)=\sum_i x_i y_i
\]

for every Y. Then k is at least m. If X and X' share a state but differ at coordinate h, the unit-vector challenge Y=e_h demands different answers from the same state and same challenge. This is impossible. There are 2^m pairwise distinguishable histories.

This counting argument is a special case of the stronger prior causal sparse reread theorem. It is included to make the exact interface difference explicit, not as a newly discovered parity lower bound. If rereading is allowed, the prior theorem gives

\[
2^k\sum_{i=0}^{\min(q,m)}\binom mi\ge2^m
\]

for q adaptive raw coordinate probes. It does not charge all such reads to a local indexed proof checker.

The relational proof (6) has a constant truth value across every history. Its observation is d_j=0, not a_j. Therefore a purported transformation from that proof alone to an exact no-reread response state cannot have sub-m retained information. The transformation must obtain the missing history through a separately charged interface, or it is impossible. Reusing a valid universal theorem does not authorize reusing a concrete-X response receipt under a different X.

A precise general formulation is useful. For a set of histories H and an authorized continuation interface C, define h equivalent to h' if every c in C gives the same required observation on both. Any exact retained summary with no additional history access must distinguish the equivalence classes, and therefore needs at least the ceiling of the base-2 logarithm of their number. Conversely a class identifier suffices information-theoretically, with its construction and decoding costs still unpaid. The rejection observation in (6) has one class. The response-value interface has 2^m classes. Universal selection of cuts does not itself change which observation the task requires.

The proposed mandatory extraction theorem therefore needs a new premise: the required response interface must follow from correctness of the actual source problem. It cannot be imposed merely because a designated execution happens to manipulate the corresponding values. Static satisfiability algorithms also have access to the complete encoded input; a causal no-replay restriction cannot be imported without a charged reduction proving it.

## 4. Ordinary source embedding and projected coverage

Fix an integer r at least 1. There is a fixed ordinary finite-alphabet multitape nondeterministic program p_r with the following behavior on the entire external input w of length N. It scans the complete input, parses the repository's fixed prefix framing, and reads the following external flag beta. It need not know or contain its own code to parse that framing. If beta=1, it accepts. If beta=0, it sets m=N^r and runs the tape procedure above. Fixed nested counters generate m cells, and all heads move sequentially during writing, rewinding, and scanning. Counter arithmetic contributes only polylogarithmic overhead. The binary choices X and Y are ordinary nondeterministic source choices at designated steps, not free random access or advice.

The code is fixed once r and the native machine model are fixed. Its source time is soft-O(N+m), workspace O(m+log N), and it is below the native clock N^(d-1) for every fixed d at least r+3 and all sufficiently large N. The constant-size code is eventually eligible under the prefix-length bound floor(log_2 N). The beta=1 accepting branch also completes within that clock.

Consequently, on the actual valid prefix p_r, the canonical co-source C_d has

\[
C_d(p_r\,\beta\,u)=1\quad\Longleftrightarrow\quad\beta=0
\tag{7}
\]

for all sufficiently large N. Precisely half of the distinct external payloads in this fixed prefix are yes inputs. The 2^m histories and the challenge choices do not multiply the number of external inputs.

A uniform source-specific admission scans the complete input, matches the complete finite program code exactly, validates the framing and flag, and accepts just this beta=0 family after the fixed induction proof applies. It has near-linear time in N; it does not simulate the long source. This is a sound special-prefix admission. It does not cover the final admission's own diagonal prefix and does not establish PACD canonical coverage. For malformed or other prefixes it declines admission.

The executable audit uses an exact serialized finite transition specification, rather than the repository's unavailable concrete native encoder/interpreter. Its specification explicitly fixes m=N; the N^r family above is the separately proved fixed-r generalization. Exhaustive kernel tests instantiate m independently to keep the state space finite, including the projected-input control, so they are not tests of the full native prefix encoding and input-length relation. The forced-collision ledger verifies the full bytes of that test specification. The ordinary-machine existence argument above is a mathematical construction. No claim is made that the Python test executed the repository's exact source bytecode or its universal clock implementation.

## 5. Signed DAG and charged-resource audit

Equations (4) and (5) are instances of U0164's state-dependent multiplier rule. A signed shared DAG can refer repeatedly to the same authentic x_i, z_i, decoded predecessor, and y_i labels. A read of an occurrence is never a fresh independent choice. Its backward features are the current difference d, the recent decode errors, and the indexed stored source residuals ell_i. Pulling d backward produces d+y_i e_i; pulling e backward produces (4). These are vanishing-feature identities, not scalar-span claims. The source guards permit stopping only at genuine scan boundaries; a guarded terminal feature is stop*d and vanishes on every actual branch.

Each displayed local identity has degree at most two in its explicit underlying Boolean variables. The decode identity uses six variables; the degree-two test bound 1+k+binom(k,2) is therefore 22 here. The accumulator identity uses five variables and the corresponding bound is 16. The executable conservatively checks all 64 and 32 assignments. This does not claim that the globally composed nonlinear decoder remains quadratic. A source compiler must authenticate the local degree and shared labels before invoking those smaller test sets.

No minimum switching rank is computed or supplied. Local support is constant, so even a full truth-table check costs a constant per template; no free global 2^rho branch expansion or free rank discovery is assumed. The virtual index for the repeated local templates has O(log m) address bits. With the actual source-access and emitter implementation, U0164's K=soft-O(N+A_k+(ell+1)G+(ell+1)k) remains the applicable accounting rule; it is not a theorem that arbitrary sources have these fixed templates. One can instead use the direct program matcher and the proved finite induction above, which requires no generic source translator.

For the actual source execution, use the ledger R=(T,W,S,M,Q,I,A,Rrand,O). Word width is one; binary counter/address fields have O(log m+log N) bits. Input access is sequential and fully scanned. Complete states include tape contents, heads, control and counters. The fixed program and fixed proof kernel are uniform, so A=O(1) for each fixed r,d. Nondeterministic choices are not random bits, so Rrand=0. Output is one decision bit. T,W,Q are soft-O(N+m); S=O(N+m) under the conservative convention counting the input; M is at most soft-O((N+m)^2). During generation the two stored tapes already give a quadratic-in-m cumulative occupancy cost in the usual growing-footprint model. Thus the source has no free history storage. Any actual cut-specific traffic I is counted from that execution, not from all counterfactual branches.

The source-specific admission has T,W,Q=soft-O(N), S=O(N), M=soft-O(N^2) under the same conservative convention. If the read-only input is excluded, a streaming matcher can use much smaller workspace, but no SAT theorem is invoked from that optional convention. A fixed source-code theorem is neither per-N advice nor a table of histories. Hash candidate lookup comparisons and stored exact records are charged separately below. A materialized proof or history would incur its full writing, storage-residency and output costs. A conservative ordinary circuit simulation has polynomially many gates in the actual execution time; gate count is not identified with CM.

The memory-spectrum identity M=sum_u H(u), H(u)=number of steps with occupancy at least u, applies to each chosen implementation. Neither separate time and space optimizers nor distinct executions are multiplied. No new Williams/Buss-Williams forbidden-region consequence follows from this example. The parent research note supplies the current primary-literature audit and the numerical positive-space certificate independently. This source-specific construction supplies no unrestricted SAT transfer, no general Circuit-SAT saving, and no ACC membership for arbitrary source decoders.

## 6. Exact hashing and executable results

The audit's append-only proof DAG deliberately places every candidate into one identical digest bucket. Reuse requires the entire immutable serialized source, scope, inference payload, and checked parent identities to match. Only a fixed finite set of previously justified local inference templates is admitted. Every successful reuse also appends a distinct immutable event containing its prior event identity, exact node identity, and full scope. Exact event comparisons reject altered prior links, node references, and scopes. Thus repeated use accumulates retained event bytes; it is not constant-memory reuse. The source scope is universal rejection over all authentic histories, not a concrete response record. The program is a new narrow audit of the user's stated rule, not a claim to reproduce the unavailable original implementation.

Executed `all_cut_nonlinear_source_audit.py` with maximum width 8. Results are recorded in `all_cut_nonlinear_source_results.json`:

| Check | Result |
|---|---:|
| Concrete X, stopping-cut, challenge-prefix branches, widths 0 through 8 | 174,251 |
| Reachable accepting branches for the correct source | 0 |
| Full assignments checked for the two local identities | 96 |
| Pairs of distinct histories separated by a response query | 43,435 |
| Mutated source controls detected | 5 |
| Exact DAG nodes in one forced-collision bucket | 4 |
| Successful exact theorem reuses | 100 |
| Source, scope, inference and parent mutation controls rejected | 5 |
| Stored exact serialized proof-record bytes | 8,862 |
| Retained append-only events, including 100 reuse events | 104 |
| Stored exact serialized event bytes | 83,725 |
| Prior-event, referenced-node, and event-scope mutations rejected | 3 |
| Exact record comparisons performed | 426 |
| Conservative bytes examined across these candidate comparisons | 1,914,500 |
| Distinct external inputs in the projected finite test | 128 |
| Co-source yes inputs in that fixed prefix | 64 |

Mutation controls removed the encoder's nonlinear term, allowed two independent copies of the supposedly shared challenge bit, or reversed the terminal comparison. Each produced actual accepting branches. For the first mutation at width 3, X=(1,1,0), j=3, Y=(0,0,1) is an explicit accepting branch. These controls check that source identity and shared-choice provenance are substantive requirements.

The ledger separately retains 256 distinct concrete width-8 receipt values when such receipts are requested. It does not merge those different histories merely because the universal induction proof is reusable. All exact record sizes and collision-chain comparisons above are actual measured counts, not asymptotic hashing assumptions.

## 7. Consequence for the selected proof spine and next repair

The strongest selected route remains the collapse-dependent ABRM/PACD route with independently established projected source coverage and strict original-input resource inequalities. This test rules out the suggested shortcut from a shared all-cut proof commitment to mandatory causal response reconstruction. It helps the assigned lane by locating the missing implication at the observation interface, even after nonlinear encoding, source authentication, all-cut quantifiers and exact hash checks are added.

The remaining transfer is to prove that every successful compact certificate on the final canonical diagonal prefix must expose a specific value-sensitive continuation interface within charged resources, or else to obtain independent source coverage without that extraction. The property must follow from the actual source semantics. Imposing it as a chosen proof format and then assuming universal coverage would repeat the same gap.

A concrete next experiment is to fix the final hybrid admission's code and enumerate authenticated continuation contexts on that actual self-prefix, asking whether two source-reachable states that differ in an independent history bit can nevertheless have identical required acceptance observations under every legal context. The triangular construction predicts that relation-preserving contexts remain blind to those bits. A positive result would have to produce authentic distinguishing contexts and pay for their construction, access and any shared-load overlap; an abstract parity challenge alone is insufficient.

Primary background searched this iteration: Barthe, D'Argenio and Rezk, *Secure Information Flow by Self-Composition*, Mathematical Structures in Computer Science 21 (2011), 1207-1252, DOI 10.1017/S0960129511000193, author manuscript https://www-sop.inria.fr/everest/Tamara.Rezk/publication/Barthe-DArgenio-Rezk.pdf . This supplies precedent for proving relational execution properties by ordinary safety invariants; no theorem from it is transferred into an unrestricted complexity lower bound.
