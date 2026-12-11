# Exact hashes and indexed proof authentication

Research iteration dated December 11, 2026, Pacific Time.

## Result and status

This work combines exact step fingerprints with authenticated indexes. It proves deterministic all-step verification for explicit polynomial templates, a refinement preserving affine variable names, a complementary factor-based fingerprint for bounded-degree polynomials over very large name universes, and a grammar-compressed polynomial-calculus verifier. It also audits the source-clock and cumulative-memory implications.

The P versus NP proof is not closed. The remaining requirement is a uniform source-bound index construction or certificate-existence theorem with near-complete coverage and the strict original-input exponent inequality in the report. Neither the finite experiments nor the structured exponential examples establish that requirement.

## Main files

- `exact_hashes_and_indexed_proof_authentication_2026-12-11.pdf`: complete report.
- `exact_hashes_and_indexed_proof_authentication_2026-12-11.tex`: report entry point.
- `references.bib`: primary literature and original project proof references.
- `run_audits.py`: complete standard-library audit runner.
- `manifest.json`: SHA-256 digests of the included artifacts.

The `hash`, `index`, `affine_labels`, and `resource` directories contain the corresponding complete proof sections, scripts, and exact JSON results. The polynomial-step theorem and its audit are in the top-level `polynomial_index_section.tex` and `poly_index_audit.py` files. `closure_section.tex` contains the precise conditional closing theorem and its remaining hypotheses.

## Reproduce the exact checks

Python 3.10 or later is sufficient. No third-party Python package is required.

```bash
python3 run_audits.py
```

The runner executes the six standalone scripts, checks their error counts, and writes `audit_manifest.json`. Scripts use exact integers and rational numbers. They can also be executed separately. No script downloads data or requires credentials.

## Build the report

With Tectonic installed, run this command from the bundle directory:

```bash
tectonic --keep-logs --keep-intermediates exact_hashes_and_indexed_proof_authentication_2026-12-11.tex
```

Tectonic may need its standard TeX bundle on the first run. The report can also be built with a normal LaTeX/BibTeX installation by running LaTeX, BibTeX, and then LaTeX twice on the entry-point file.

## Mathematical distinctions retained

The exact tests concern formal commutative polynomials. Boolean-quotient identities need the appropriate Boolean-ideal proof semantics. Noncommutative identities need a different verifier. Source clauses, variable names, predecessor relations, and terminal conclusions must be authenticated. A hash of an arbitrary claimed deduction does not prove its correctness.

The Taylor map pays for active variable count and the logarithm of its degree box. The factor-based map pays for numerical total degree and the bit length of each variable name. Support caps apply to the difference being tested. Intermediate coefficient lengths and memory access are charged.

To interpret a parameterized checker as an ordinary polynomial-time proof verifier, numerical work and precision caps must be unary or bounded by a fixed polynomial in actual source-and-certificate length. An exponentially large binary cap does not become cheap to check.

Explicit step journals preserve the polynomiality of a hypothetical polynomial-time SAT solver. Simultaneous storage must be proved before a retained-memory bound is charged. The source-clock conclusion still requires all-branch time bounds, distinct-input coverage, and the strict inequality alpha(d) + (gamma-1) lambda(d) < d-1.

## Large structured controls

One source-bound example derives a contradiction from the unit clauses `(x)` and `(not x)` through a family of `3*(2**100-1)` transitions. The polynomial-index theorem verifies the family using twelve sampled transition records, plus authentic bases and the endpoint. The formula is deliberately easy; this demonstrates a verification mechanism.

A separate 111-rule register grammar represents `3*2**100+3` legal instructions without expanding the word. The affine-label control has horizon `2**180`, 769-bit global identifiers, nine ordinary sample addresses and two alias addresses. The factor-based fingerprint control uses a 1,025-bit identifier. These examples do not constitute hard SAT benchmarks.

## Provenance

The sparse-interpolation and sparse-root ingredients are established literature and are cited accordingly. Prior project results retain their original hypotheses, including U0465 (nondeterministic self-cylinder), U0499 (cumulative memory), U0536-U0538 (indexing), U0590 (guarded grammar composition), U0985-U0987 (exact hashes and verified caches), and U1266 (scoped Boolean-quotient fingerprints). The current charged-model, signed-decision/reflection, and signed-DAG source-interface notes were also reviewed. The research report preserves the scope and provenance of the original iteration. Repository publication adds links to its scoped results in unconditional.txt; the root README identifies the publication and remaining closure condition.
