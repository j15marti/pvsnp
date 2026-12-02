LATEX ?= pdflatex
BIBTEX ?= bibtex
PYTHON ?= python3

.PHONY: all figure figures audit clean

all: manuscript.pdf

manuscript.pdf: manuscript.tex references.bib figures/charged_network.png figures/forbidden_regions.png figures/contradiction_targets.png
	$(LATEX) -interaction=nonstopmode -halt-on-error manuscript.tex
	$(BIBTEX) manuscript
	$(LATEX) -interaction=nonstopmode -halt-on-error manuscript.tex
	$(LATEX) -interaction=nonstopmode -halt-on-error manuscript.tex

figure: figures

figures:
	$(PYTHON) figures/render_research_figures.py
	$(PYTHON) figures/render_forbidden_regions.py

audit:
	$(PYTHON) audit_framework.py

clean:
	rm -f manuscript.aux manuscript.bbl manuscript.blg manuscript.log manuscript.out manuscript.toc manuscript.fls manuscript.fdb_latexmk
