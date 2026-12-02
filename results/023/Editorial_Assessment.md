# Initial Editorial Assessment — Phua (2026)

**Submission:** *AI background and advice uptake after low practice performance: A reproduction and exploratory extension of Horowitz and Kahn*
**Author:** Dennis Phua (Independent researcher, Singapore)
**Journal:** *Replication Research* (R2) — Reproductions section
**Submission ID:** — (to be confirmed in OJS)
**Assessment date:** 2026-11-16
**Assessor:** AI-assisted editorial screen (metacheck remote server + ChetaMeck v0.6.3 + plagiarism/text-overlap check + ReproAI reproducibility check)

---

## 1. What the manuscript does (desk-stage classification)

- **Proposed article type:** Reproduction and exploratory extension (a selected-result reproduction of a previously published study, plus a post-hoc exploratory extension using the same data).
- **One-sentence summary:** The author reproduces the AI-background coefficients from Horowitz & Kahn's (2024a) Table 2 model 7 to published precision, then extends the analysis by separating opportunities to adopt correct vs incorrect AI advice in a low-practice subgroup.
- **Original study targeted:** Horowitz, M. C., & Kahn, L. (2024a), *Bending the Automation Bias Curve: A Study of Human and AI-Based Decision Making in National Security Contexts*, International Studies Quarterly 68(2), sqae020.
- **Fit with R2 scope:** CLEARLY_WITHIN_SCOPE_FOR_REVIEW. It is a transparent reproduction plus a bounded exploratory extension of a published study, fully reproducible, with open data and code.

---

## 2. Administrative completeness (OJS)

| Item | Status | Notes |
|---|---|---|
| Ethical approval | ✅ Met (by design) | Secondary analysis of a public dataset (Harvard Dataverse 10.7910/DVN/K60W5D); no new participants. "No institutional review board approval, exemption or research-not-under-review determination for this reanalysis has been obtained or is claimed." Metacheck ethics check: green. |
| Author contributions (CRediT) | ✅ Met | "Dennis Phua is the sole qualifying human author. He confirms the following CRediT roles: Conceptualization, Methodology, Investigation, Formal analysis, Validation, Writing – review and editing, and Project administration." |
| Conflicts of interest | ✅ Met | "declares no relevant financial or nonfinancial competing interests"; no relationships with Horowitz, Kahn or the editors. |
| Funding transparency | ✅ Met | "The sole author reports no funding, sponsorship, grants or paid research support." (ChetaMeck "no funding statement" is a false negative.) |
| AI use statement | ✅ Met | "OpenAI ChatGPT substantially assisted Python code development and troubleshooting. The exact model names or versions used could not be verified." |

## 3. Study registration & reproducibility

| Item | Status | Notes |
|---|---|---|
| Study registration | ✅ Met (transparent) | Extension is explicitly NOT preregistered and post-hoc (disclosed at length). Original study's preregistration referenced as a separate object but not linked (minor). |
| Study protocol | ✅ Met | Source experiment design + reanalysis methods fully described in main text and supplement S1–S3. |
| Analysis plan | ✅ Met (not separately preregistered) | Analysis clearly enumerated; all extension analyses labelled exploratory/post-hoc; analytical history documented. |
| Materials transparency | ✅ Met | Original data/source at Harvard Dataverse (10.7910/DVN/K60W5D, v1.0); new Python code + aggregates at Zenodo (10.5281/zenodo.24252002). |
| Data transparency | ✅ Met | Original data public (verified; 90,160 rows / 9,016 caseids). Respondent data not redistributed. |
| Analytic code transparency | ✅ Met (independently verified) | Original Stata/R code at Dataverse; 12 new Python scripts at Zenodo (MIT). ReproAI independently re-implemented model 7 and the extension exactly. Minor: Zenodo archive behind Cloudflare (contents not auto-enumerable). |
| Data repository standards | ✅ Met | Harvard Dataverse (CC0 1.0) + Zenodo (public, open). |

## 4. Manuscript contents & technical checks (metacheck / ChetaMeck)

| Item | Status | Notes |
|---|---|---|
| References | ✅ Met | 8 references, all correct. ChetaMeck "1 not cited / 4 orphan citations" and "may contain inaccuracies" flags are fuzzy-match/parsing artifacts (DOIs verified against CrossRef; non-CrossRef DOIs are Dataverse/OSF/arXiv). |
| Statistical reporting | ✅ Met | No APA t/F statistics to check (coefficients/contrasts/CIs). StatCheck: no errors. Reporting is careful — pointwise clustered intervals, no multiplicity/monotonicity overclaims. |
| Effect size reporting | ✅ Met | Percentage-point contrasts with 95% CIs throughout; appropriate for the survey-weighted logistic/WLS design. |
| URL integrity | ✅ Met (minor note) | Dataverse, Zenodo, OSF, arXiv resolve; ISQ DOI 403 (Cloudflare bot-block); Zenodo records behind Cloudflare challenge but DOIs registered. |
| Retractions | ✅ Met | None found (RetractionWatch). |
| OSF / repository links | ✅ Met | Primary repos are Harvard Dataverse + Zenodo (not OSF); OSF referenced only for the FORRT StaRT template (resolves). |

## 5. Supplementary materials & publication transparency

| Item | Status | Notes |
|---|---|---|
| Supplementary materials | ✅ Met | 10-page technical supplement (S1–S9), thorough and auditable. |
| Open access (preprint) | ✅ Met | Preprint + technical supplement at Zenodo (10.5281/zenodo.24251490). |
| Peer review transparency | ➖ N/A | Review-report publication decided at outcome. |
| Plagiarism check | ✅ Met (0.0%) | Automated text-overlap check: 0.0% overlap, 0 candidate sources; no plagiarised passages. Editorial Board's own Grammarly screening not run. |
| Social impact & responsibility | ✅ Met | Dedicated, thoughtful "Social Impact & Responsibility" section. |
| Problematic Paper Screener | ➖ NOT CHECKED | Not run (no tool access). |
| PubPeer author screening | ➖ NOT CHECKED | Not performed. No PubPeer comments on cited refs. |

## 6. AI-led reproducibility check (ReproAI / ReproCrowd)

The **ReproAI** reproducibility check was performed against the pinned Harvard Dataverse deposit (`ReproAI\R2 Phua`, engine opencode/DeepSeek-V4-Flash, rules REPRO_STANDARDS.md, audit 2026-11-16). Full report: `ReproAI check/REPROAI_REPORT.html` in this folder.

**Bottom line:** 0 P0 / 0 P1 / 0 P2 / 2 P3. **Fully reproducible.** The four pinned source files match their SHA-256 hashes byte-for-byte. The reproduction of Table 2 model 7 reproduces **exactly** to published precision (AI background b = 1.288577, SE 0.483002; background-squared b = -1.547172, SE 0.653225). The extension's sample construction, Table S3 outcome partition (all 8 cells), opportunity sets, net-accuracy change, Table 4 within-group gains, spline knots, and both primary adoption contrasts (beneficial -8.75, harmful -10.93 pp) all reproduce exactly in an independent R re-implementation.

Findings:
- **P3** ADV-001: the reproduction is a **selected-result** reproduction (only Table 2 model 7, not the full original study). This is explicit and disclosed; a reviewer note, not an error.
- **P3** ADV-002: the historical Stata log reports **5,913** clusters vs **5,923** exact caseids in the reconstruction. Transparently disclosed and unexplained; does not affect the published-precision reproduction.

> Note: the ReproCrowd certification bundle (myst.yml / pixi / Snakefile / notebooks / certificate) was **NOT** produced. The ReproAI reproducibility report above is provided instead of a ReproCrowd certificate.

---

## 7. What I did NOT check (please treat accordingly)

- The Editorial Board's **plagiarism** screening (e.g. Grammarly). An automated text-overlap check WAS run (0.0% overlap) — see section 5.
- **Problematic Paper Screener** run.
- **PubPeer author screening**.
- **Original-study (Horowitz & Kahn, 2024a) background numbers** beyond the recomputed reproduction (the full Table 2, the Appendix Figure A.2 smoothing, etc.) — taken as given, **not** independently recomputed.
- **The full multiverse** of the extension (all 120 reported contrasts, the spline form at both comparison points, the WLS net-accuracy models, the bootstrap intervals) was **not** exhaustively re-derived; the foundational sample construction, accounting identity and both primary adoption contrasts were verified.
- **Zenodo code archive contents** were not enumerated (Cloudflare browser check).
- **The author's Python implementation** was not re-executed; the verification was an independent R re-implementation.

---

## 8. Desk-stage signal

**CLEARLY_WITHIN_SCOPE_FOR_REVIEW.** No desk-reject-level issues. The submission is a transparent, openly available, fully reproducible selected-result reproduction with a bounded and honest exploratory extension, clearly within R2's remit. There are no mandatory pre-review changes; the only points are minor and advisory (scope note on the selected-result reproduction, the unresolved cluster-count discrepancy, and a suggestion to link the original study's preregistration). Recommend either (a) sending to an associate editor for peer review with these as reviewer notes, or (b) sending back to the author for the optional minor additions if the editorial office prefers a fully self-contained record. Either is defensible; the reproduction is solid.
