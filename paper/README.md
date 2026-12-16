# The paper

`origin-framework.tex` is the source. `origin-framework.pdf` is the build, eight pages, A4.

## Build

```bash
cd paper
pdflatex -interaction=nonstopmode origin-framework.tex
pdflatex -interaction=nonstopmode origin-framework.tex
```

Two passes, because the first writes the table and section references. The build uses `article`, `geometry`, `lmodern`, `array`, `tabularx`, `fancyhdr`, and `url`; `booktabs`, `enumitem`, and `hyperref` are not required, because the copy of TeX Live that produced the committed PDF does not carry them.

## What the paper claims, and what it does not

It describes the protocol, the carrier, and the installer, and it reports no measurement of model behaviour. The deposit ships sixteen qualitative cases in `skill/origin/references/evals.json`; they are checks a reader can run, not a benchmark.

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
