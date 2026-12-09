# Williams methods and sharpened resource transfers

Date: December 9, 2026, Pacific Time.

Status: conditional results and proved transfer obstructions. This document does not resolve P versus NP.

## Files

[PDF](williams_resource_transfer_2026-12-09.pdf), [LaTeX](../../latex/williams_resource_transfer_2026-12-09.tex), [BibTeX](../../latex/williams_resource_transfer_2026-12-09.bib), and [source package](williams_resource_transfer_2026-12-09_source.zip). Three diagrams are vector TikZ/PGFPlots figures embedded in the LaTeX source.

## Mathematical scope

The canonical language H is defined without P=NP and has circuit complexity Omega(2^n/n) by counting at every sufficiently large length. The assumption P=NP is used to compute its lexicographically first hard truth table in time polynomial in the complete table length N=2^n, placing H in E. It does not place H in NP.

The strongest new refinements within this research record are the near-linear ordinary-time transfer, the quantitative coverage deficit, its finite-coalition extension, and the fallback repair bound. These are elementary deductions presented with proofs and no claim of priority. The complete ordinary machine model, common advice convention, fixed PH levels, and polynomial witness caps are part of the statements.

## Build

Run from the repository's `latex` directory in a TeX Live environment with latexmk, BibTeX, TikZ, PGFPlots, and the packages listed in the preamble:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error \
  -outdir=../documents/williams_resource_transfer_2026-12-09 \
  williams_resource_transfer_2026-12-09.tex
```

The build does not require external images or shell escape. Only the final PDF, source, bibliography, and this guide are intended repository artifacts; intermediate TeX build files are not needed.

## Source audit

Williams's author manuscript was checked for Theorem 1.2 and its proof. The Pippenger-Fischer time-to-circuit simulation was checked against the authors' institutional and IBM publication pages. Murray-Williams was checked for Theorem 1.1 and the fixed-exponent hypothesis in its NP easy-witness lemma. The revised Vyas-Williams ECCC TR24-113 was checked for its correction to conference Theorem 1.10; that incorrect conference claim is not used.

The preceding resource-model snapshot was commit `405d04a7ca8d9402cf4a81cbff58a9a521948192`. The companion model now has its missing resource-vector macros defined and a link to the sharper transfer note. Earlier manuscripts are preserved.

Three analysis tracks reviewed the mathematical statements: Williams and canonical counting; time/advice/history transfer; and coverage, fallback, and closure quantifiers. This was AI-assisted review, not proof-assistant checking or independent scholarly review.

## Document validation

The final PDF has 11 pages. LaTeX and BibTeX complete successfully with no unresolved references, overfull boxes, or compiler warnings. Every page was visually reviewed, with separate enlarged inspection of the diagrams and final references. The PDF SHA-256 is `32d17bfb529708b4420b85a3a3029c94b1c25167645a1984227c45a3529cf13a`.
