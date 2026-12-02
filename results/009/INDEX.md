# Initial Check Outputs — submission (Kaicher, Markman & Gwilliams)

Generated 2026-10-30 for the initial editorial assessment of
*"Are Redundant Labels Helpful during Category Learning? Replication of Lupyan, Rakison, & McClelland (2007)"*.

## Contents

| File | What it is |
|---|---|
| `Initial Checks _ R2 (blank template).docx` | Unmodified copy of the editorial template (for reference). |
| `Initial Checks _ R2 (FILLED).docx` | The completed Initial Editorial Assessment Form (all tables filled, + summary for authors). |
| `Editorial_Assessment.md` | The narrative editorial assessment, including the desk-stage signal, a detailed **preregistration-vs-reported-study comparison**, and an explicit list of what was **not** checked. |
| `Email_to_authors.txt` | Two ready-to-use author emails: **Option A** (send back, numbered changes before peer review) and **Option B** (assign to an associate editor, findings + assessment). |
| `OUTCOMES.html` | **Single-page summary**: links to the manuscript + every check report, a one-line result for each, the desk-stage signal, and the two author email templates. Open this first. |
| `summaries.json` | The one-line summaries used by `build_outcomes.py` to make `OUTCOMES.html`. |
| `metacheck_run\` | The metacheck (remote server, v0.4.1.11), ChetaMeck (v0.6.3) and plagiarism (v0.2.0) reports + GROBID XML / console log / pipeline JSON. |
| `ReproAI check\` | ReproAI reproducibility report (`REPROAI_REPORT.html`) + `out\` JSON artifacts (`risk_register.json`, `architecture_report.json`, `advisory_plan.json`) + `_R_run_console.log`. **Live R 4.6.1 run** of the author's pipeline from the 76 raw CSVs; every statistic reproduces exactly. |
| `findings.json` | The per-submission inputs for the form filler (status + comment for every row, plus the author summary). |
| `manuscript_text.txt` | Extracted text of the submitted DOCX (for reference). |

## How the checks were run

- **metacheck / ChetaMeck:** the DOCX was converted to PDF via Word (LibreOffice
  not installed), converted to TEI XML via GROBID (HF full-text server), and
  checked with the hosted metacheck server
  (`https://metacheckserve.metacheck.src.surf-hosted.nl`, v0.4.1.11) and the
  Python ChetaMeck engine.
- **Plagiarism / text-overlap:** plagcheck v0.2.0 compared the manuscript against
  734 local library PDFs plus open full texts in Europe PMC / OpenAlex (API email
  for the OpenAlex polite pool provided).
- **Reproducibility:** the author's R pipeline was run **live on R 4.6.1** (from the
  76 raw CSVs) in `ReproAI\R2 Kaicher\exec_check\`; every statistic in the
  manuscript reproduces exactly at printed precision, and the raw-to-clean
  pipeline regenerates the shipped `all_participants.csv` byte-for-byte on the
  join key. (The earlier Python reimplementation - which reported main-effect
  F-values of ~8.66/8.05 - is superseded by the live R run; that was a
  standard-ANOVA vs `emmeans::joint_tests()` nuance.)
- **Preregistration:** OSF registration at https://osf.io/rktc6/overview
  (registered 2025-12-02, public) was compared against the manuscript and the
  shipped analysis scripts.
- Key URLs (OSF prereg, OSF data, DOI, repo, stimuli) verified live (HTTP 200).

## Explicitly NOT checked (see Editorial_Assessment.md §7)

- Editorial Board's own plagiarism screening (Grammarly); an automated
  text-overlap check WAS run instead (1.8% overlap, green).
- Problematic Paper Screener, PubPeer author screening.
- ReproCrowd certification bundle (not produced; ReproAI reproducibility report
  provided instead).
- Original-study (Lupyan et al., 2007) background numbers - taken as given.
- Pixel-level figure content.
- Data-collection-vs-preregistration timing (flagged, not confirmed).

## Reusable tooling & runbook

- **`R2 Initial Check\CHECK_RUNBOOK.md`** - the step-by-step instructions for
  running this whole check on any submission, plus a "where to find what" table
  and a list of streamlining suggestions.
- **`R2 Initial Check\_tools\run_checks.py`** - one command to run metacheck
  (local or remote server) + ChetaMeck + plagiarism.
- **`R2 Initial Check\_tools\check_links.py`** - verify the manuscript's URLs and
  fetch the preregistration date.
- **`R2 Initial Check\_tools\build_outcomes.py`** - generate `OUTCOMES.html`.
- **`R2 Initial Check\_tools\fill_form.py`** + **`findings.json`** - fills the
  editorial form from a config file.
- **`R2 Initial Check\_tools\NOT_CHECKED.md`** - the standard "what I did not
  check" list.
