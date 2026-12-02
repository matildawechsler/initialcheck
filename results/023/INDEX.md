# Initial Check Outputs — Phua (2026) reproduction & exploratory extension of Horowitz and Kahn (2024a)

Generated 2026-11-16 for the initial editorial assessment of
*"AI background and advice uptake after low practice performance: A reproduction and exploratory extension of Horowitz and Kahn"*.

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

## How the checks were run

- **metacheck / ChetaMeck:** `manuscript.pdf` converted to TEI XML via GROBID
  (HF full-text server) and checked with the hosted metacheck server
  (`https://metacheckserve.metacheck.src.surf-hosted.nl`) and the Python
  ChetaMeck engine.
- **Plagiarism / text overlap:** compared the manuscript against open full texts
  in Europe PMC / OpenAlex — 0.0% overlap (green).
- **ReproAI:** the pinned Harvard Dataverse deposit (`ReproAI\R2 Phua`) was
  audited by verifying the four SHA-256 hashes, then re-implementing the
  reproduction (Table 2 model 7) and the extension's accounting + primary
  adoption contrasts independently in R 4.6.1; all reproduce exactly
  (0 P0 / 0 P1 / 0 P2 / 2 P3).
- Key URLs (doi 10.7910/DVN/K60W5D, doi 10.5281/zenodo.24252002,
  doi 10.5281/zenodo.24251490, doi 10.17605/OSF.IO/BRXTD,
  arxiv 2604.04333v2) were verified to resolve (Dataverse/OSF/arXiv HTTP 200;
  Zenodo DOIs registered but behind a Cloudflare browser check; the ISQ DOI
  returns HTTP 403 due to a Cloudflare/OUP bot-block, not a broken link).

## Explicitly NOT checked (see Editorial_Assessment.md §7)

- Editorial Board's own plagiarism screening (Grammarly); an automated
  text-overlap check WAS run instead (0.0% overlap, green).
- Problematic Paper Screener, PubPeer author screening.
- ReproCrowd certification bundle (not produced; ReproAI report provided instead).
- Original-study (Horowitz & Kahn, 2024a) background numbers beyond the
  recomputed reproduction — taken as given.
- The full multiverse of the extension (all 120 contrasts, spline form at both
  comparison points, WLS net-accuracy models, bootstrap intervals) — not
  exhaustively re-derived.
- Zenodo code archive contents (behind a Cloudflare browser check).
- The author's Python implementation was not re-executed; verification was an
  independent R re-implementation.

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
