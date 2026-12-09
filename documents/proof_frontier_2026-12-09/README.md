# Strengthened Proof Chains for P versus NP

December 9, 2026, Pacific Time.

## Scope and status

This manuscript improves the recent proof program while retaining every unresolved premise. It does not prove P != NP or P = NP. The intermediate arguments are mathematical derivations with explicit models, not proof-assistant certification or external peer review.

The three main improvements are:

1. Direct FWLD admission tests complete program length and complete execution time separately. The prior fixed fractional saving in the index-description coefficient is unnecessary. Semantic coverage by a short-description producer with sufficiently small acquisition exponent remains open.
2. A new canonical language H-star combines exact and average-case circuit hardness. Under P=NP, every fixed compact PH certificate scheme eventually covers at most 2r(n)=2^{n/2+O((log n)^2)} of its 2^n inputs. An explicit polynomial-time certifier covers r(n) inputs. The theorem's starting length depends on the fixed scheme. No maximum over separately hardcoded schemes at each length is claimed.
3. A low-threshold streaming MCSP lower bound of O(N^1.01) in the stated one-work-tape, one-way-input, length-informed model would imply separation. The conditional upper bound, compact slow representation, communication upper bound, space-only obstruction, and sufficient time-sensitive hitting property are proved. The low-threshold lower bound or hitting property itself is unproved.

The manuscript also proves that under P=NP its canonical hard truth tables become FWLD-admitted for sufficiently generous fixed history exponents. Thus combining the two constructions does not automatically close the acquisition gap.

## Files

- `proof_frontier_2026-12-09.pdf`: compiled manuscript with three vector diagrams, comparison tables, full proofs, and references.
- `proof_frontier_2026-12-09_source.zip`: main source, four included proof sections, bibliography, build instructions, and the finite-parameter check.
- `source_audit.md`: selected prior repository files, hashes, primary literature versions, and validation record.
- `check_parameters.py`: exact-integer verification of the explicit coverage-construction constants for 64 <= n <= 4096. It checks constants and does not replace the proof for all n.

Repository source files are in `latex/proof_frontier_2026-12-09.tex`, `latex/proof_frontier_2026-12-09.bib`, and `latex/proof_frontier_2026-12-09/`.

## Rebuild

Use a TeX distribution with pdfLaTeX, latexmk, BibTeX, Latin Modern, TikZ/PGFPlots, natbib, hyperref, and the standard packages listed in the preamble.

From the repository root:

```sh
cd latex
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  -outdir=../documents/proof_frontier_2026-12-09 \
  proof_frontier_2026-12-09.tex
```

From the extracted source package:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  proof_frontier_2026-12-09.tex
python3 check_parameters.py
```

All figures are embedded TikZ drawings. No external diagram files or network requests are needed to compile. Build products other than the PDF are omitted from the repository.

## Validation

The new chapters were cross-reviewed for finite constants, PH input encoding, fixed-machine quantifiers, complete production cost, and the exact tape model. The event-history lemma explicitly requires its run to fit the W clock. The literature comparison distinguishes raw-table input from this manuscript's supplied length header. The tests of all four parameter/counting inequalities passed at 4,033 finite lengths. The final build and PDF details are recorded in `source_audit.md`.
