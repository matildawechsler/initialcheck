# Initial Check Outputs — Gilaie-Dotan (R2)

Generated 2026-11-20 for the initial editorial assessment of
*"To replicate or not to replicate? My nine failures to publish a successful replication"*
(Prof. Sharon Gilaie-Dotan, Bar-Ilan University, Israel; UCL Institute of Cognitive Neuroscience, London).

> **Version assessed.** The blinded submitted PDF
> (`Gilaie-Dotan+-+To+replicate+or+not+to+replicate+-+R2+manuscript.pdf`). This is a
> **Replication Methods and Perspectives** piece — a single-author reflection, **not** an
> empirical study. It reports no data, no analyses, no statistics and no preregistration.
> The underlying replication is published elsewhere (Kreichman et al., 2025).

## Contents

| File | What it is |
|---|---|
| `Initial Checks _ R2 (blank template).docx` | Unmodified copy of the editorial template (for reference). |
| `Initial Checks _ R2 (FILLED).docx` | The completed Initial Editorial Assessment Form (all tables filled, + summary for authors). |
| `Editorial_Assessment.md` | The narrative editorial assessment, including the desk-stage signal and an explicit list of what was **not** checked. |
| `Email_to_authors.txt` | Two ready-to-use author emails: **Option A** (send back, minor changes before peer review) and **Option B** (assign to an associate editor, findings + assessment). |
| `OUTCOMES.html` | **Single-page summary** of the whole check: links to the manuscript + every check report, a one-line result for each check, the desk-stage signal, the editorial summary sections, and the two author email templates. Open this first. |
| `summaries.json` | The one-line summaries used by `build_outcomes.py` to make `OUTCOMES.html`. |
| `metacheck_run\` | Remote metacheck report + ChetaMeck + plagiarism reports + GROBID XML / console log / pipeline JSON. Open the `.html` reports in a browser. |
| `ANNOTATED_manuscript.html` | The manuscript with the findings highlighted inline and a comment panel. |
| `findings.json` | The per-submission inputs for the form filler (status + comment for every row, plus the author summary and the `outcomes` summary sections). |

## How the checks were run

- **metacheck (remote server)** + **ChetaMeck:** the manuscript PDF converted to TEI XML
  via GROBID, and checked with the hosted metacheck server
  (`https://metacheckserve.metacheck.src.surf-hosted.nl`) and the Python ChetaMeck engine.
- **Plagiarism / text-overlap:** compared the manuscript against open full texts in
  Europe PMC / OpenAlex — **0.0% overlap** (green). No local PDF folder / API email was
  supplied, so this ran online-only.
- **ReproAI:** **not applicable.** This is a perspective/commentary with no data, no
  analysis code and no statistics, so there is nothing to reproduce. No ReproAI/ReproCrowd
  package exists or was produced.
- **References / URLs:** all 5 reference DOIs verified against CrossRef (correct
  authors/journal/volume/pages); the preprint DOI (10.31234/osf.io/yrdc2_v2) resolves
  (HTTP 200 → osf.io/yrdc2_v2). Publisher 403 responses are bot-blocking, not dead links.
- **Manuscript text:** the narrative is internally consistent (10 journals = 4 editorial
  rejections + 4 post-review rejections + 1 withdrawal + 1 acceptance = "nine failures";
  March 2023 → Dec 2025 = 2.75 years). Figure 1 and Box 1 are embedded as images
  (screenshots), so their content is not machine-readable.

## Explicitly NOT checked (see Editorial_Assessment.md §7)

- Editorial Board's own plagiarism screening (Grammarly); an automated
  text-overlap check WAS run instead (0.0% overlap, green).
- Problematic Paper Screener, PubPeer author screening.
- ReproCrowd certification bundle (not applicable — no data/code package exists; the
  ReproAI check is likewise not applicable).
- The actual data and code (there are none — perspective).
- Figure 1 and Box 1 image content (embedded as images, not text).
- The cited studies' own data/analyses (Masarwa et al., 2022; Kreichman et al., 2025) —
  previously published and outside this submission's scope.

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
- **`R2 Initial Check\_tools\annotate_manuscript.py`** — generate
  `ANNOTATED_manuscript.html`.
- **`R2 Initial Check\_tools\NOT_CHECKED.md`** — the standard "what I did not
  check" list.
