# Incoming tape values and shared circuit evidence

[PDF](Incoming.pdf) · [LaTeX](Incoming.tex) · [Research ledger](Ledger.csv)

This is a conditional separation criterion. The missing premise is simultaneous compression on one particular sequence of ordinary executions. The fixed-depth alternative has a different wiring program and does not establish the premise.

## Reading guide

| Pages | Result | Scope |
|---|---|---|
| 2–4 | Definitions, learner and clock slack | Fixed prior evaluator and same payload |
| 5–9 | Theorem 3 and Proposition 4 | The previous sufficient condition implies the new one. No strict separation on the learner is claimed. |
| 10–13 | Theorem 5, Corollary 6 and Proposition 7 | Unconditional live-change bound and extension to polynomial prediction of differences |
| 14–17 | Theorem 8, Corollary 9 and Proposition 10 | Separate three-block test. Nondeterministic event prediction remains open. |
| 18 | Tests and references | Finite tests check local invariants only. |

## Reproduction

Run Tectonic or XeLaTeX twice on the standalone source. No project-specific packages or bibliography files are required. Use Python 3.9 or later, with no extra packages and optimization disabled, from this directory.

```sh
tectonic Incoming.tex
python3 -B check.py | diff - checks.txt
python3 -B pass_check.py | diff - pass_checks.txt
python3 -B event_check.py | diff - event_checks.txt
```

| Script | Expected results | What is checked |
|---|---|---|
| [check.py](check.py) | [checks.txt](checks.txt) | Nonnested coverage, copy gaps, ancestor lists and dead-cell exceptions |
| [pass_check.py](pass_check.py) | [pass_checks.txt](pass_checks.txt) | First appearance without a symbol, including nested gaps and optional explicit entries |
| [event_check.py](event_check.py) | [event_checks.txt](event_checks.txt) | Read clauses, distributed transition constraints and residual reconstruction |

The first and second scripts each use 15,552 six-step binary histories with two partitions and 768 seeded examples. The final move does not affect the six scanned positions. The scripts share the same small history and tree classes. Their counts are not independent samples. The third script enumerates small Boolean identities.

## Relationship to earlier results

The [shared evaluator](../shared_evidence_2026-12-21/Anchors.tex) and [local tape histories](../trace_cuts_2026-12-21/Trace.tex) supply the comparison model. The earlier [signed-mask construction](../signed_support_2026-12-21/Support.tex) supplies the dictionary method. The ledger identifies other original sources, the cost charged for each operation and the limits on the transfer.
