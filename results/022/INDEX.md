# Initial Check Outputs — Brohmer (2026) re-analysis of Wabnegger et al. (2024)

Generated 2026-11-13 for the initial editorial assessment of
*"No reliable evidence for conspiracy beliefs being associated with emotion granularity – A re-analysis of Wabnegger et al. (2024) in line with the preregistration"*.

## Contents

| File | What it is |
|---|---|
| `Initial Checks _ R2 (blank template).docx` | Unmodified copy of the editorial template (for reference). |
| `Initial Checks _ R2 (FILLED).docx` | The completed Initial Editorial Assessment Form (all tables filled, + summary for authors). |
| `Editorial_Assessment.md` | The narrative editorial assessment, including the desk-stage signal and an explicit list of what was **not** checked. |
| `Email_to_authors.txt` | Two ready-to-use author emails: **Option A** (send back, numbered changes before peer review) and **Option B** (assign to an associate editor, findings + assessment). |
| `OUTCOMES.html` | **Single-page summary** of the whole check: links to the manuscript + every check report, a one-line result for each check, the desk-stage signal, and the two author email templates. Open this first. |
| `summaries.json` | The one-line summaries used by `build_outcomes.py` to make `OUTCOMES.html`. |
| `metacheck_run\` | The metacheck (remote server), ChetaMeck (v0.6.3) and plagiarism reports + GROBID XML / console log / pipeline JSON. Open the `.html` reports in a browser. |
| `ReproAI check\` | The ReproAI reproducibility check report (`REPROAI_REPORT.html`) and its machine-readable artifacts (risk_register / architecture_report / advisory_plan.json). |
| `findings.json` | The per-submission inputs for the form filler (status + comment for every row, plus the author summary). |
| `ANNOTATED_manuscript.html` | Read-only annotated manuscript with the findings highlighted/listed. |

## How the checks were run

- **metacheck / ChetaMeck:** `manuscript.pdf` converted to TEI XML via GROBID
  (HF full-text server) and checked with the hosted metacheck server
  (`https://metacheckserve.metacheck.src.surf-hosted.nl`) and the Python
  ChetaMeck engine.
- **Plagiarism / text overlap:** compared the manuscript against local library
  PDFs plus open full texts in Europe PMC / OpenAlex — 0.3% overlap (green).
- **ReproAI:** the author's OSF package (`ReproAI\R2 Brohmer`) was audited by
  decoding the shipped jamovi (`.omv`) files and re-implementing every model
  independently in R 4.6.1; all reported statistics reproduce exactly
  (0 P0 / 0 P1 / 1 P2 / 3 P3).
- Key URLs (osf.io/wsnuf, osf.io/ekzfp, osf.io/kxrds, doi 10.5281/zenodo.24164064,
  ejournals.uni-muenster.de, gamlj.github.io, jamovi.org) were verified live
  (HTTP 200). Preregistration (osf.io/kxrds) confirmed via the OSF API.

## Explicitly NOT checked (see Editorial_Assessment.md §7)

- Editorial Board's own plagiarism screening (Grammarly); an automated
  text-overlap check WAS run instead (0.3% overlap, green).
- Problematic Paper Screener, PubPeer author screening.
- ReproCrowd certification bundle (not produced; ReproAI report provided instead).
- Original-study (Wabnegger et al., 2024) background numbers beyond those
  recomputed in the ReproAI check — taken as given.
- The "24 analyses / 8%" summary claim — not exhaustively enumerated.
- Pixel-level figure content (correlation heatmaps, Figure 2 forest plot).
- Demographics / data provenance of the original Wabnegger study.
- The jamovi workflow itself was not executed; the analysis was re-implemented in R.

## Reusable tooling & runbook

- **`R2 Initial Check\CHECK_RUNBOOK.md`** — step-by-step instructions for running
  this whole check on any submission.
- **`R2 Initial Check\_tools\run_checks.py`** — one command to run metacheck +
  ChetaMeck + plagiarism.
- **`R2 Initial Check\_tools\check_links.py`** — verify the manuscript's URLs and
  fetch the preregistration date.
- **`R2 Initial Check\_tools\build_outcomes.py`** — generate `OUTCOMES.html`.
- **`R2 Initial Check\_tools\fill_form.py`** + **`findings.json`** — fills the
  editorial form from a config file.
- **`R2 Initial Check\_tools\NOT_CHECKED.md`** — the standard "what I did not
  check" list.
