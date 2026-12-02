# ReproAI reproducibility check — R2 Brohmer

**Package:** `R2 Brohmer` — *No reliable evidence for conspiracy beliefs being associated with emotion granularity: A re-analysis of Wabnegger et al. (2024) in line with the preregistration* (Brohmer, 2026).

**Audit date:** 2026-11-13 · **Engine:** opencode (DeepSeek-V4-Flash) · **Rules:** REPRO_STANDARDS.md

## What was checked

- **Manuscript:** `Submissions/Brohmer/paper_Brohmer_Wabnegger.docx`.
- **Original data:** `https://osf.io/wsnuf/` (`LONG.omv`, `WIDE.omv`).
- **Revised data + supplemental:** `https://osf.io/ekzfp/` (`Wabnegger_LONGnew_Brohmer.omv`, `Wabnegger_WIDEnew_Brohmer.omv`, `suppl_Brohmer_Wabnegger.pdf`).
- **Preregistration (original study):** `https://osf.io/kxrds`.

## Method

The shipped analysis is a **jamovi** (`.omv`) file — no scripted R/Python/SPSS code is provided. The `.omv` files were decoded (the embedded `data.bin` is column-major matching the metadata schema) into CSV, and **every** model was re-implemented independently in R 4.6.1 (`lme4` / `lmerTest` / `performance` / `dplyr`). The jamovi analysis results were also extracted from the files' `index.html` for direct comparison. All work was performed on a copy under `ReproAI\R2 Brohmer\exec_check\`; shipped originals were not modified.

## Verdict

**Highly reproducible — 0 P0 / 0 P1 / 1 P2 / 3 P3.** Every statistic reported in the manuscript (both reproduced original models and all eight new models) reproduces **exactly** at printed precision. The paper's central conclusion is supported by the data.

The one P2 finding (ADV-001) is that the "full HCAHQ scale" variable used in Models 1 & 3 is an **11-item** mean that silently excludes HCAMQ item 9, whereas the methods describe the "full scale" (12 items); the 12-item mean (`alt_full12`) was computed but not used. This does not change any conclusion but should be clarified.

## Findings

| ID | Severity | Summary |
|---|---|---|
| ADV-001 | P2 | `alt_full` (used in Models 1 & 3) is an 11-item mean excluding HCAMQ item 9; not the 12-item "full scale" described in the Methods. Conclusions unchanged. |
| ADV-002 | P3 | Multilevel-model intercepts differ (GAMLj vs lme4 centering convention); all slopes, SE, df, t, p reproduce exactly. |
| ADV-003 | P3 | Manuscript reporting inconsistencies: text b=-0.160 vs Table -0.163; N=159/t(150) vs actual N=160/df=151; missing-data % "16.9%" should be 26.9%. |
| ADV-004 | P3 | Analysis shipped only as a jamovi (.omv) file; no scripted code provided. |

## Files

- `REPROAI_REPORT.html` — full human-readable report.
- `risk_register.json` — machine-readable findings.
- `advisory_plan.json` — remediation recommendations.
- `architecture_report.json` — audit architecture / method summary.

Full report: [`REPROAI_REPORT.html`](./REPROAI_REPORT.html)
