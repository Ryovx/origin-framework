# ORIGIN paper: LaTeX source

Build:
  pdflatex origin-framework.tex
  pdflatex origin-framework.tex

Run it twice: the first pass writes the citation labels, the second resolves them.
No BibTeX run is needed. The bibliography is a manual thebibliography block at the
end of the .tex file, and natbib reads the labels from it.

Tested with pdfTeX 3.141592653-2.6-1.40.22 (TeX Live 2022/Debian).
Packages used: fontenc, inputenc, mathptmx, geometry, natbib (authoryear), url.
All of these ship with a standard TeX Live installation.

The date on the title page is set in the \date command. The version is a macro
(\ver), so it can be changed in one place.
