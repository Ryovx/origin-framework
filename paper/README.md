# The paper

The paper is deposited with the release. It describes the protocol, the carrier, and the limits, and it reports no measurement of model behaviour: the deposit ships sixteen qualitative cases in `skill/origin/references/evals.json`, which are checks a reader can run rather than a benchmark.

`origin-framework.tex` is the LaTeX source kept in this repository.

## Build

```bash
cd paper
pdflatex origin-framework.tex
pdflatex origin-framework.tex
```

Two passes: the first writes the citation labels, the second resolves them. No BibTeX run is needed, because the bibliography is a manual `thebibliography` block and `natbib` reads the labels from it. [`BUILD.md`](BUILD.md) has the same command, the tested TeX version, and the package list.

## Zenodo

`.zenodo.json` in the repository root is the deposit metadata. The steps:

1. Sign in to Zenodo with the GitHub account that owns the repository.
2. Turn the repository on under Settings, GitHub.
3. Create a GitHub release tagged with the version in `VERSION`, for example `v2.8.0`. Zenodo archives the release and mints the DOI from `.zenodo.json`.
4. Copy the DOI from the Zenodo record into `CITATION.cff` as a `doi:` line, and add the badge below to each README.

The badge line, with the DOI in place:

```markdown
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.XXXXXXX.svg)](https://doi.org/10.5281/zenodo.XXXXXXX)
```

Nothing in this repository carries a DOI before that step, because the DOI is minted by the archive rather than chosen here.
