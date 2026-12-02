# Source and mathematical review record

Date: 2 December 2026, Pacific Time. Review completed against the revised manuscript prepared from repository base `fc65ed59d8e22209e3475ce1fabbdf1cfd13cb6d`.

This record describes primary-source inspection, internal mathematical reconstruction, and the finite checks accompanying this revision. It is not external mathematical peer review. The manuscript remains a conditional research framework. No proof of either P = NP or P != NP, and no actual unrestricted forbidden-region entry, is established.

## 1. Published foundations checked

### FLMV: simultaneous SAT time and space

Fortnow, Lipton, van Melkebeek, and Viglas, *Time-Space Lower Bounds for Satisfiability*, Journal of the ACM 52(6), 835-865 (2005).

- [Published DOI](https://doi.org/10.1145/1101821.1101822)
- [Accessible full author manuscript](https://lance.fortnow.com/papers/files/tst.pdf)
- Checked locations: Theorem 1.1; Section 2.1, machine model; Theorem 3.1 and its bit-local reduction proof.

Theorem 1.1 excludes a deterministic random-access Turing machine solving SAT in simultaneous time `N^c` and space `N^d` for every fixed `c < (1 + sqrt(5))/2` and some positive `d = d(c)`. It does not exclude an arbitrary polynomial time exponent or arbitrary polynomial workspace.

The original model excludes read-only input and write-only output from workspace and counts the largest indexed position on a non-index tape. The new manuscript's recoverable live-configuration volume is therefore accompanied by a separate serialization and replay contract. It is not attributed to FLMV as a published cumulative-memory theorem. A heap statistic, graph-pebbling cost, or unbounded-word RAM cost cannot be substituted without a faithful charged simulation.

### Diehl and van Melkebeek: fixed-level checkpoint simulation

Diehl and van Melkebeek, *Time-Space Lower Bounds for the Polynomial-Time Hierarchy on Randomized Machines*, SIAM Journal on Computing 36(3), 563-594 (2006).

- [Published DOI](https://doi.org/10.1137/050642228)
- [Accessible full preprint, Dagstuhl version](https://drops.dagstuhl.de/storage/16dagstuhl-seminar-proceedings/dsp-vol06111/DagSemProc.06111.20/DagSemProc.06111.20.pdf)
- [Dagstuhl metadata and persistent DOI](https://doi.org/10.4230/DagSemProc.06111.20)
- Checked locations in the 33-page preprint: Equations (3) and (4), Lemma 5, Theorem 7 and its proof.

Equation (4) supplies the deterministic checkpoint simulation

```text
DTISP[T,S] subset Pi_k TIME[(T S^(k-1))^(1/k)]
```

with the paper's model and constructibility conventions. Lemma 5 states the opposite-polarity alternating-time diagonalization. Theorem 7 supplies a near-linear reduction from alternating linear time to the appropriate existential-first QSAT problem, with each output bit computable in polylogarithmic time and logarithmic space.

Consequently, the manuscript's strict deterministic exclusion

```text
tau + (k-1) sigma < k
```

is a derived corollary of the published ingredients for fixed `k >= 2`. Strict exponent slack absorbs the reduction and simulation's polylogarithmic overhead. The bound concerns one compatible uniform all-input solver and simultaneous resource caps. This derived deterministic region must not be confused with the paper's main theorem for two-sided-error randomized machines.

The matrix syntax and quantifier polarity of the complete QSAT problem matter. Requiring a CNF matrix at every terminal polarity, or replacing the local near-linear reduction by an unspecified polynomial reduction, can invalidate the intended numerical transfer.

### Kannan and Cai-Watanabe: fixed-degree circuit hardness

- Kannan, *Circuit-Size Lower Bounds and Non-Reducibility to Sparse Sets*, [published DOI](https://doi.org/10.1016/S0019-9958(82)90382-5).
- Cai and Watanabe, *On Proving Circuit Lower Bounds against the Polynomial-Time Hierarchy*, [published DOI](https://doi.org/10.1137/S0097539703422716), [accessible author manuscript](https://pages.cs.wisc.edu/~jyc/papers/osamu-siam.pdf).
- Checked Cai-Watanabe locations: abstract, Theorem 1, and the end of its proof explaining the infinitely-often circuit lower bound.

The required quantifiers are: for each fixed positive integer `h`, there is a specified language `L_h` in the second PH level with no size-`N^h` circuit family. Failure of the size bound is infinitely often. The language and its alternating evaluator may depend on `h`.

The published abstract states the safe alternating evaluation bound `O(N^(h^2+h))`. The accessible author manuscript's Theorem 1 gives the sharper `O(N^(h^2) log^(h+1) N)`. The manuscript uses the safe bound and does not treat either as a deterministic exponent independent of `h`.

The cited result does not establish exact `b(h) = h`, one language hard against every polynomial degree, or a common evaluator exponent. This revision instead defines `b(h)` using a limsup of minimum ordinary circuit size and uses only the lower bound `b(h) >= h`.

## 2. Pinned internal sources

The following internal reports are provenance for scoped statements, not replacements for the primary literature or external peer review.

| Report | Pinned revision | Source |
| --- | --- | --- |
| RCA-1: rejection-certificate absorption | `afb4167204e55ff0ebedb83f9af550503e25d871` | [Exact report](https://github.com/j15marti/pnp/blob/afb4167204e55ff0ebedb83f9af550503e25d871/research/agents/nonrelativizing/2026-12-02_071015_FLMV_REJECTION_CERTIFICATE_ABSORPTION.md) |
| SPD-1: symbolic play decoder | `6da486736964b65b908e4ffa7332dd32d6ff7b68` | [Exact report](https://github.com/j15marti/pnp/blob/6da486736964b65b908e4ffa7332dd32d6ff7b68/research/agents/nonrelativizing/2026-12-02_061949_STRATEGY_DAG_SYMBOLIC_PLAY_DECODER.md) |
| CPG-1: checkpoint guards | `0fa2cebcbf7edab1ad0a9f459ee90cf560fbf4e6` | [Exact report](https://github.com/j15marti/pnp/blob/0fa2cebcbf7edab1ad0a9f459ee90cf560fbf4e6/research/agents/nonrelativizing/2026-12-02_072104_STRATEGY_DAG_CHECKPOINT_GUARDS.md) |

The revision reconstructs the symbolic first-difference compatibility argument and the always-true forced-label game directly in the manuscript. It uses the designated strategy and guard statements only within their causal representation scope. It does not import CPG-1's separate claimed canonical nondeterministic circuit-exponent equality as a premise.

The checkpoint-guard description now explicitly requires the root initialization condition `H_0(empty history) = 1`. Local closure and terminal soundness without initialization could be vacuous, for example if every guard were zero. With the root condition, backward induction establishes a winning continuation. The resulting guard/window tradeoff is measured against the original external hard-function input length; it is not a superpolynomial lower bound in an expanded quantified-game encoding.

## 3. Internally reconstructed cumulative-memory exclusion

The RCA argument was separately reconstructed during this revision. The reviewer found no substantive defect under the stated model contract. This is an internal reconstruction, not an external review or a priority claim.

Required conditions are retained in the manuscript:

- A fixed uniform deterministic partial verifier is sound for every proposed certificate and accepts only false well-formed QSAT instances.
- Every sufficiently large false instance has an accepting certificate realizing the stated bounds on the same run.
- A complete live configuration, including all state affecting later computation, has a faithful canonical serialization.
- Addresses and the capped clock have polynomial magnitude. Initialization is inexpensive in the stated model.
- Replaying a capped `q`-step segment from serialized endpoints takes `soft-O(q+s)` time and `soft-O(s)` writable space.
- The certificate is read bitwise and its full length is charged to the outer alternating verifier. Stored or copied state is charged. There is no free external storage or input-dependent advice.
- Selected segments are totalized by the clock, space, format, and endpoint checks.

The minimum-sized checkpoint in each complete `q`-window has total serialized volume at most `C/q`, and adjacent gaps are at most `2q`. For target alternating time `U`, the choice

```text
q = floor(U^(k-1) / s^(k-2)),  1 <= s <= U
```

gives `q >= U`; when `C s^(k-2) <= U^k`, integer rounding bounds the checkpoint bank by `2U` before polylogarithmic directory costs. The certificate and bank are guessed before the universal segment selector. For `k >= 3`, universal-first `(k-1)`-block deterministic replay merges its first universal block with that selector. For `k = 2`, the selected interval is directly replayed.

This produces an existential-first verifier for falsity, and hence an opposite-polarity verifier for truth, in sublinear alternating time if

```text
max{lambda, sigma, (mu + (k-2) sigma)/k} < 1.
```

The bit-local reduction then contradicts the published alternating diagonalization. The deterministic corollary uses a decider's rejecting run as a falsity verifier with an empty certificate. The opposite certificate polarity alone would not provide this contradiction.

No algorithm for cheaply discovering the checkpoint bank is inferred from its existence. The alternating lower-bound argument guesses it; any proposed deterministic implementation must charge its actual acquisition, failed paths, and decoding.

## 4. What the additional graph area assumes

The new graph fixes `k = 10`, certificate exponent `lambda = 0.8`, and the hypothetical tighter cumulative-memory cap `mu <= tau + 0.1`. The boundaries are

```text
Classical time-space: tau + 9 sigma = 10
Scoped cumulative memory: tau + 8 sigma = 9.9
```

The second also requires `sigma < 1` and the RCA model and coverage contract. Boundary lines are excluded. Unshaded points are not thereby shown realizable. At the hypothetical point `(tau,sigma,mu,lambda) = (5,0.6,5.1,0.8)`, the normalized scores are exactly `26/25` and `99/100`.

The generic bound `C <= (T+1)S` gives only `mu <= tau + sigma`. Substitution then recovers the classical weighted expression, so that bound alone creates no extra region. A strict enlargement requires an independently justified tighter same-run CM cap. No such all-input QSAT cap is derived from P = NP in this revision.

Different exclusions may be combined only after matching their input family, encoded scale, machine model, certificate polarity, and actual execution. Restricted strategy, guard, circuit, or graph-pebbling obstructions are not superimposed as unrestricted machine lower bounds.

## 5. Fixed-exponent and circuit checks

Every contradiction argument temporarily assumes P = NP in a marked argument and retains one arbitrary fixed ordinary SAT decider with exponent `p`. The proof does not select a favorable `p`, change it as `h` or `k` changes, or infer counting from SAT decision.

The circuit target needs no exact exponent equality. Under the marked assumption, every fixed `L_h` has finite `b(h)`. A common additive recurrence on all fixed dyadic hardness levels would imply

```text
2^r h_0 <= b(2^r h_0) <= b(h_0) + r C_p.
```

Choosing a sufficiently large fixed `r` contradicts this inequality. The hardness is fixed before the input-length limit. The recurrence is unproved. A single doubling inequality, without iteration or a separate upper bound, does not suffice.

The separate PH-depth recurrence changes `k` and also requires simultaneous sublinear-space control. Hardness `h` and PH depth `k` are not interchanged. The fully connected architecture, the clock, causal compatibility, and generic checkpoint selection do not establish a nonrelativizing bridge. No natural-proofs or algebrization bypass is claimed.

## 6. Reproducible finite controls

The committed `audit_results.json` records the following output of `audit_framework.py`:

| Check | Count |
| --- | ---: |
| Exact resource checks | 3,122 |
| Exhaustive checkpoint profiles and windows | 73,809 |
| Integer budget checks | 1,500 |
| Exact replay comparisons | 1,458 |
| Candidate checkpoint banks | 4,374 |
| Discrepancies | 0 |

The reported status is `PASS`. The two illustrative scores are checked using exact rational arithmetic. These controls exercise snapshot arithmetic, rounding, endpoints, and deterministic replay. They are not SAT/QSAT solver measurements, a proof of a universal compiler, or empirical evidence that any unrestricted forbidden region has been entered. The mathematical implications in the manuscript are established by their analytical proofs.

## 7. First open implication and publication scope

The first open implication is to derive from the actual fixed ordinary SAT program a common additive circuit-hardness contraction, a compatible QSAT compiler crossing the published-derived time-space region, or a sound complete rejection construction with common sublinear certificate/space bounds and sufficiently small actual cumulative memory. All discovery, failed routes, queries, routing, communication, decoding, and source expansion must be paid on the original encoding scale.

This package documents the approach, proves its conditional implications and stated scoped lemmas, and supplies reproducible figures and finite controls. It does not announce a resolution, substitute internal agent review for external mathematical peer review, or claim an actual unrestricted forbidden-region crossing.
