# Audited proof directions for P versus NP

**Status: conditional research directions. P versus NP remains open.**

This manuscript audits selected work from December 4–9, 2026, Pacific Time. It preserves the existing manuscripts and develops explicit sufficient conditions, with proved implications separated from unproved coverage and lower-bound hypotheses.

## Read and edit

- [Compiled PDF](proof_directions_2026-12-09.pdf)
- [Complete LaTeX source bundle](proof_directions_2026-12-09_source.zip)
- [Main LaTeX source](../../latex/proof_directions_2026-12-09.tex)
- [Modular proof sections and vector diagrams](../../latex/proof_directions_2026-12-09/)
- [Bibliography](../../latex/proof_directions_2026-12-09.bib)
- [Source audit and validation record](source_audit.md)

The main refinement replaces a materialized candidate list by an indexed family and separates index-description length from the polynomial overhead of oracle simulation. The sufficient crossing is:

    b > g(b) + kappa + q r(b).

Coverage by an actual family remains open. The manuscript also includes arbitrary-subspace residual rank, feature rank census, sound outer-span precision, chain-rule clock requirements, a streaming search-MCSP target with an established transfer, physical finite-state bounds, uniform cutoff equivalences, and finite ZFC proof-length obstructions.

## Build

Requires a TeX distribution containing latexmk, BibTeX, TikZ, PGFPlots, AMS packages, and natbib.

From the repository root:

    cd latex
    latexmk -pdf -interaction=nonstopmode -halt-on-error \
      -outdir=../documents/proof_directions_2026-12-09 \
      proof_directions_2026-12-09.tex

The source contains all diagram definitions. No generated raster illustration or external diagram service is required.

## Limits of validation

Compilation, reference checks, and rendered-page inspection validate the document's construction. Independent AI-assisted mathematical reviews examined the principal lemmas and resource scopes. These checks are not a proof-assistant certification, human peer review, or a completed P versus NP proof.
