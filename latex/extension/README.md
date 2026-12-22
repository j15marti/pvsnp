# Charging extension tables at a shared boundary

[Paper](Extension.pdf) · [LaTeX](Extension.tex) · [Cost ledger](ledger.csv) · [Finite results](results.txt)

Run with standard Python 3.10 or later. No external packages are needed.

```bash
python3 extension.py example.cnf run1
python3 check.py
```

Use a new directory name for each run. The DIMACS input needs at least one declared variable. For larger formulas use `--compile-only` to skip exponential evaluation. The default evaluator limit is 16 input variables. Compilation still emits a cubic number of selectors and can be large.

The compiler writes four files.

* `base.cnf` is a known satisfiable DIMACS formula. Variables 1 through 2d+1 are the separator for d original variables. The left clauses come first. Clause counts appear in the report.
* `model.txt` is a signed satisfying assignment for that base, terminated by zero.
* `requests.jsonl` maps each partial assignment through width three to one positive selector. Ask a SAT solver about the base with just that selector as an assumption. To use a unit clause instead, add one clause to the header count and append the selector followed by zero. An entry with empty pins tests the original formula. The optional witness integer uses bit j-1 for original variable j. A null witness means no extension.
* `report.json` gives file hashes, sizes and the number of whole-mask operations in selected parts of the reference evaluation. Each mask holds 2^d bits. The counters exclude initialization, serialization, storage, integer allocation and extracting an assignment. They are not unit-cost time estimates.

For example, the first positive pin on variable 1 in example.cnf forces both variables 2 and 3 true and violates the last clause. The engine reports false even though the empty pin set and the negative pin on variable 1 both extend.

The Python API `Table(n, clauses)` supports `witness(query)`, `violates(group)` and `replace(zero_based_clause_index, new_clause)`. Replacement changes the evaluation tree only. Recompile to export a new DIMACS base. File hashes identify snapshots. No hash decides feasibility or permits dropping a correctness check.

The compiled selectors are checked independently by DPLL in check.py. The finite experiments are examples, not asymptotic proofs. Sections 6–8 of the paper give theoretical reductions. The code does not construct the hierarchy verifier or implement a general polynomial-time SAT solver.
