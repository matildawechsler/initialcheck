# Initial Check Outputs — submission 10441 (de Leeuw et al.)

Generated 2026-10-29 for the initial editorial assessment of
*"Visual search with many targets in mind: A successful replication of Drew, Boettcher, and Wolfe (2017)"*.

## Contents

| File | What it is |
|---|---|
| `Initial Checks _ R2 (blank template).docx` | Unmodified copy of the editorial template (for reference). |
| `Initial Checks _ R2 (FILLED).docx` | The completed Initial Editorial Assessment Form (all tables filled, + summary for authors). |
| `Editorial_Assessment.md` | The narrative editorial assessment, including the desk-stage signal and an explicit list of what was **not** checked. |
| `Email_to_authors.txt` | Two ready-to-use author emails: **Option A** (send back, numbered changes before peer review) and **Option B** (assign to an associate editor, findings + assessment). |
| `OUTCOMES.html` | **Single-page summary** of the whole check: links to the manuscript + every check report, a one-line result for each check, the desk-stage signal, and the two author email templates. Open this first. |
| `summaries.json` | The one-line summaries used by `build_outcomes.py` to make `OUTCOMES.html`. Edit here to tweak the summary wording. |
| `metacheck_run\` | The metacheck (local R, v0.4.1.8), metacheck (remote server, v0.4.1.11), ChetaMeck (v0.6.3) and plagiarism (v0.2.0) reports + GROBID XML / console log / pipeline JSON. Open the `.html` reports in a browser. |
| `ReproAI check\` | The ReproAI reproducibility check report (`REPROAI_REPORT.html`) and its machine-readable artifacts (risk_register / architecture_report / advisory_plan.json). |
| `findings.json` | The per-submission inputs for the form filler (status + comment for every row, plus the author summary). |

## How the checks were run

- **metacheck / ChetaMeck:** manuscript.pdf converted to TEI XML via GROBID
  (HF full-text server) and checked with the R metacheck package (local), the
  hosted metacheck server
  (`https://metacheckserve.metacheck.src.surf-hosted.nl`, v0.4.1.11), and the
  Python ChetaMeck engine.
- **Plagiarism / text overlap:** plagcheck v0.2.0 compared the manuscript
  against 734 local library PDFs (`Literatur_temp`) plus open full texts in
  Europe PMC / OpenAlex (API email for the OpenAlex polite pool provided).
- **ReproAI:** performed against the author's OSF package (see the `ReproAI check\`
  report in this folder).
- Key URLs (Zenodo data, OSF prereg, experiment demo, preprint DOI) were
  verified live (HTTP 200). Preregistration date confirmed via the OSF API
  (2026-02-09).

## Explicitly NOT checked (see Editorial_Assessment.md §7)

- Editorial Board's own plagiarism screening (Grammarly); an automated
  text-overlap check WAS run instead (1.0% overlap, green).
- Problematic Paper Screener, PubPeer author screening.
- ReproCrowd certification bundle (not produced; ReproAI report provided instead).
- Original-study (Drew et al., 2017) background numbers — taken as given.
- Pixel-level figure content (Figure 4 heatmap not regenerated).
- Page-by-page diff between the 13-page ReproAI manuscript.pdf and the 14-page submitted PDF.
- Demographics (age/sex) and the "3 participants failed the N=100 memory test" claim.

## Reusable tooling & runbook

- **`CHECK_RUNBOOK.md`** (repo root) — the step-by-step instructions for
  running this whole check on any submission, plus a "where to find what" table
  and a list of streamlining suggestions.
- **`_tools\run_checks.py`** — one command to run metacheck
  (local or remote server) + ChetaMeck + plagiarism (auto-picks a working GROBID
  server; accepts `--metacheck-server`, `--plag-mailto`, `--plag-library`).
- **`_tools\check_links.py`** — verify the manuscript's URLs and
  fetch the preregistration date.
- **`_tools\build_outcomes.py`** — generate `OUTCOMES.html`
  (links + summary + email templates) from the result folder.
- **`_tools\fill_form.py`** + **`findings.json`** — fills the
  editorial form from a config file instead of by hand.
- **`_tools\NOT_CHECKED.md`** — the standard "what I did not
  check" list.
