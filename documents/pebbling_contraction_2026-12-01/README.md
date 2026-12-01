# Polynomial-Hierarchy Collapse and Cumulative-Cost Pebbling

1 December 2026. **Formal conditional theorems and proof audit. P versus NP remains open.**

[Compiled PDF](manuscript.pdf) · [LaTeX source](manuscript.tex) · [Bibliography](references.bib)

This manuscript formalizes the proposed contradiction from P = NP, polynomial-hierarchy collapse, a semantic encoder, a projection compiler, and minimum cumulative-cost parallel black pebbling. The LaTeX and PDF contain the same complete manuscript.

## Proved statements

- P = NP implies polynomial-time computation of the exact minimum cumulative pebbling cost and an explicit optimal schedule.
- A single polynomial-time procedure that always finds a one-unit improvement on a nonoptimal bounded schedule, and correctly recognizes optimality, exists if and only if P = NP.
- Bounded circuit-equivalence search is in the second level of the polynomial hierarchy; bounded existential-projection compilation is in the third level. Under P = NP these searches become polynomial-time, without a guaranteed smaller time or output-size exponent.
- A fixed polynomial-hierarchy language covering every polynomial-time language through a constant tag would imply P ≠ NP by the deterministic time hierarchy.
- A uniform third-level certificate for the variable unary-clock acceptance problem would imply EXP = PSPACE = PH = Sigma_3^P, and therefore P ≠ NP.
- The stated iterable time-space contraction would enter the FLMV excluded region after finitely many steps. Its limiting exponents are 6/5 and 1/2; the exact sufficient-curve margin is 1/90.

The conditional implications have complete mathematical proofs. **The universal certification and fully charged contraction hypotheses are not proved.** These results do not establish P ≠ NP.

## Why the earlier argument does not close

Finding a minimum-cost schedule is distinct from executing that schedule. The resource cost of the input graph is also distinct from the optimizer's runtime or memory. Hierarchy collapse supplies algorithms for specified bounded searches; it does not prove that an encoding satisfying a desired smaller resource threshold exists.

The manuscript identifies the fixed-point obstruction to indefinite strict improvement, the cost of solve-then-compress constructions, the need for global consistency in local certificates, the output-writing constraint, and the missing transfer from restricted proof systems to unrestricted algorithms.

## Build

Use a TeX distribution with latexmk, pdflatex, and BibTeX. From this directory:

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
~~~

Alternatively:

~~~sh
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
bibtex manuscript
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
~~~

## Review scope

The draft was checked against the supplied project notes and the primary pebbling and time-space papers. The conditional logic, polynomial witness bound, quantifier order, time-hierarchy application, and exact resource margin were audited. The PDF was compiled from the accompanying source and checked for layout and unresolved references.

This mathematical manuscript was prepared with AI assistance. It is not a proof-assistant formalization, a peer-reviewed separation, or a computational verification of an unproved universal hypothesis.
