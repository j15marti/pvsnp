# Amortized Semantic Elimination in Quantified Boolean Systems

30 November 2026. Research manuscript, **scoped theorems and conditional separation criterion; P versus NP remains open.**

This paper introduces an affine-image representation `Mx in D` with exact existential and universal quotient rules, extends the observation-support result to arbitrary quantifier positions, and proves a direct explicit target-list obstruction. Related affine clause-covering tractability was established in [Eriksson et al., arXiv:2605.12073](https://arxiv.org/abs/2605.12073); no priority claim is made for that bound.

- [LaTeX manuscript](manuscript.tex) (self-contained bibliography, two vector figures, three tables)
- [Differential audit](audit.py)
- [Audit results](audit-results.txt)
- [Earlier hierarchy squeeze manuscript](../alternation_squeeze_2026-11-30/README.md)

## Reproduce

Run from this directory with a standard TeX Live installation including TikZ and latexmk:

```sh
latexmk -pdf manuscript.tex
python3 audit.py
```

Expected: 2,000 comparisons (963 true, 1,037 false), zero mismatches, and two order controls passed. The original typeset six-page PDF was compiled and visually inspected locally; the binary PDF is not included in this source-only GitHub publication.

## Proof status

The exact quotient theorem and its restricted corollary do not require P = NP. The proposed unrestricted amortized semantic portfolio compiler and its low-space acquisition guarantee remain open. The numerical epsilon curves are conditional demonstrations, not measured algorithm performance or a proof of separation. Independent mathematical review is welcome.
