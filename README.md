# From Inversion Effects to Objectification — methodological reappraisal (revised preprint)

**Repository:** https://github.com/ShannonLWalsh/bernard-2019-n170-reappraisal/

**Author:** Shannon L. Walsh · ORCID [0009-0009-7755-0223](https://orcid.org/0009-0009-7755-0223)

A self-contained methodological commentary on Bernard et al. (2019), *Personality and Social Psychology Bulletin* 45(1), 16–36. [Original paper DOI](https://doi.org/10.1177/0146167218775690).

## Latest v1.3 submission PDF: repository-linked

The title page of the manuscript now includes the clickable public repository URL in an **Open materials and reproducibility** statement. Scientific findings, source citations, ORCID, and the end-of-paper AI assistance disclosure are unchanged.

## What's new in this pre-submission revision (v1.3)

- **Experiment 2 cell means:** new Table 2 reproduces the four reported posture × orientation N170 amplitude means and explicitly distinguishes the large upright contrast (−0.66 µV) from the nearly absent inverted contrast (−0.01 µV). These are descriptive reconstructions, not new statistical tests.
- **Stimulus identities:** differentiates the four documented Experiment 1 identities from the apparently much narrower Experiment 2/3 posture stimulus set; qualifications reflect the limits of the published description.
- **Clothing pooling:** explicitly distinguishes the Experiment 2 simple contrast from the pooled across-experiment estimate, and explains that experiments were not included as a moderation factor; no claim of equivalence or demonstrated cancellation.
- **Bayesian sensitivity:** reproduces the published pooled BF near 0.19; a prior of SD 0.75 µV is motivated by the approximately 0.74 µV nonsuggestive contrast, and the resulting BF 0.42 does not pass the source authors' 1/3 substantial-evidence threshold.
- **Further cautions:** missing condition-level orientation accuracy/RT, amplitude-based exclusions, shoe benchmark uncertainty, unverified preregistration status for H2, observer characteristics, and eye tracking.
- **Presentation:** retained and updated conceptual Figure 1, clickable ORCID, source notes and bibliography with visibly printed source DOIs/URLs; AI-assistance disclosure remains near the end, before References. No older-version DOI for the commentary is included.

## Files

- `manuscript/Walsh_Bernard_v1_3.pdf` — submission-ready paper
- `manuscript/Walsh_Bernard_v1_3.tex` — editable LaTeX source
- `figures/Figure1_Clean.pdf` — vector Figure 1 used by the paper
- `scripts/generate_figure1.py` — ReportLab and PyMuPDF script that regenerates the vector figure
- `data/experiment2_cell_means.csv` — original Experiment 2 four means and arithmetic orientation contrasts
- `scripts/bayes_sensitivity.py` / `data/bayes_prior_sensitivity.csv` — illustrative integration and outputs
- `scripts/build_pdf.sh` — rebuild the manuscript with XeLaTeX
- `SHA256SUMS.txt` — checksums for release files

## Rebuild

Run `bash scripts/build_pdf.sh` from the extracted directory. Requires XeLaTeX, TeX packages (`unicode-math`, `pdfpages`, `hyperref`, etc.), system fonts Liberation Serif and Asana Math, and the included vector figure. To reproduce the supplementary illustrative calculation, run `python scripts/bayes_sensitivity.py` with NumPy/SciPy available. To regenerate Figure 1, run `python scripts/generate_figure1.py` with ReportLab and PyMuPDF installed.

## Scientific limits

This package contains **no raw participant-level EEG data**, no model-level variance/covariance matrix and no condition-wise response-time or accuracy records. The additional calculations depend on published, rounded summary statistics and simplifying assumptions and must not be interpreted as a full reanalysis. The original published article and its proprietary supplements are **not redistributed** in this repository.

The LaTeX manuscript was re-typeset from the author's earlier PDF, with source-level content preserved and the specified revisions integrated, followed by visual layout and hyperlink checks. It is not a verbatim PDF edit or an independent replication.

## Final referee-response updates

- Clarifies that the pooled clothing F is a conditional, potentially heterogeneous aggregate and that the isolated Experiment 2 F=10.05 is a simple contrast in nonsuggestive poses, not an experiment-wide clothing interaction.
- Notes explicitly that the posture pooled F reuses suggestive photographs across participant samples, and distinguishes four Experiment 1 model identities from the apparently two posture-study identities.
- Adds appropriately qualified pooled cell-mean reconstruction and baseline caveat, plus absolute waveform versus inversion-score distinctions.
- Prints actual citation DOIs and full supplementary URLs; no DOI purporting to identify this commentary is present.
