LATEX ?= pdflatex
BIBTEX ?= bibtex
PYTHON ?= python3

.PHONY: all figure figures clean

all: manuscript.pdf

manuscript.pdf: manuscript.tex references.bib figures/four_kernels_clock.png figures/additional_forbidden_region.png
	$(LATEX) -interaction=nonstopmode -halt-on-error manuscript.tex
	$(BIBTEX) manuscript
	$(LATEX) -interaction=nonstopmode -halt-on-error manuscript.tex
	$(LATEX) -interaction=nonstopmode -halt-on-error manuscript.tex

figure:
	$(PYTHON) figures/render_four_kernels_clock.py

figures: figure
	$(PYTHON) figures/render_additional_forbidden_region.py

clean:
	rm -f manuscript.aux manuscript.bbl manuscript.blg manuscript.log manuscript.out manuscript.toc manuscript.fls manuscript.fdb_latexmk
