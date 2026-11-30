# Quantitative Polynomial-Hierarchy Collapse, Cumulative Memory, and Alternation Trading

30 November 2026. **Conditional research framework; P versus NP remains open.**

[LaTeX manuscript](manuscript.tex) · [Bibliography](references.bib) · [Optimizer](optimize.py) · [Epsilon calculations](epsilon.py)

The revised manuscript develops a scoped cumulative-memory checkpoint simulation, optimized exponent trading, restricted effective-width elimination, and a conditional separation criterion. The illustrative margin at ten quantifier blocks is 0.0541 (p=6.75, delta=0.25, v=0.51). These are hypothetical upper bounds, not a proof of the compiler or a resolution of P versus NP.

## Build

Install Python 3, NumPy, SciPy, Matplotlib and LaTeX, then run from this directory:

```sh
python3 optimize.py
MPLBACKEND=Agg python3 epsilon.py
latexmk -pdf manuscript.tex
```

The original PDF and ZIP are not yet stored in GitHub; the scripts regenerate the figures and numerical tables. Independent mathematical review and verification of the full compiler remain necessary.
