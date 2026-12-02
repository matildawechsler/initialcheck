# Initial Editorial Assessment — Lee et al. (R2)

**Submission:** *Replication Study: Predictors of Loneliness in U.S. Adults Over Age Sixty-Five*
**Authors:** Daniel S. Lee, Patrick C. Arp, Chuxuan Sun, Sheel Trivedi, Emily Yam & Shana D. Stites
**Journal:** *Replication Research* (R2)
**Submission ID:** 027 (to be confirmed in OJS)
**Proposed article type:** Close replication (empirical, secondary analysis of HRS data)
**Assessment date:** 2026-11-30
**Assessor:** AI-assisted editorial screen (metacheck remote server + ChetaMeck + plagiarism/text-overlap check) and a live ReproAI reproducibility run (R 4.6.1 re-implementation; Stata not installed).

> **Version assessed.** The submitted manuscript `Replication-Loneliness-Paper_final.docx` (converted to PDF), plus the cover letter (`Coverletter_Loneliness+Replication+Study_+Replication+Research.docx`). The original article under test is Theeke (2009), *Predictors of loneliness in U.S. adults over age sixty-five*, *Archives of Psychiatric Nursing* 23(1):25–34.

---

## 1. What the manuscript does (desk-stage classification)

- **Proposed article type:** Close replication of an already-published empirical study, using HRS data.
- **One-sentence summary:** The authors re-run Theeke (2009)'s forward stepwise logistic-regression analysis of loneliness in U.S. adults aged 65+ on new HRS data, and report that the same predictors are retained (marital status, self-reported health, number of chronic illnesses, gross and fine motor impairment), that age/gender/home-care use/doctor visits are not, and that the replication odds ratios are "relatively similar" to the original.
- **Is it an empirical study?** **Yes — an empirical, secondary-analysis replication.** It collects **no new data**, but it analyses real participant-level survey data (HRS) and reports inferential statistics, a model and robustness comparisons. The standard reproducibility / data / code / transparency checks **do apply** (and were run).
- **Fit with R2 scope:** **BORDERLINE_SCOPE_OR_TRANSPARENCY.** The submission is transparently reported and within a replication journal's remit, and the reported statistics are internally reproducible from the shipped data. **But the central finding of this check is a data-integrity problem:** the shipped dataset is HRS **Wave 6 = 2002** — the **same wave as the original Theeke (2009) study** — while the manuscript claims it uses the **2020** wave. Because the reported results reproduce **exactly** from the 2002 data, the study is either (a) not actually a replication on a later wave, or (b) shipping the wrong dataset. This must be resolved before the submission can be considered.

---

## 2. Administrative completeness (OJS)

| Item | Status | Notes |
|---|---|---|
| Ethical approval | ✅ Met | "This study is a secondary analysis of de-identified existing data and thus did not require IRB approval." |
| Author contributions (CRediT) | ✅ Met | Formal CRediT statement listing each author's role(s) (Lee & Arp: Writing – Original Draft, Review & Editing, Formal analysis; Sun: Data curation, Formal analysis; Trivedi & Yam: Writing – Original Draft, Formal analysis; Stites: Writing – Original Draft, Review & Editing, Supervision). |
| Conflicts of interest | ✅ Met | "The authors declare that they have no conflicts of interest." |
| Funding transparency | ✅ Met | "This project was supported by a grant from the National Institute on Aging (R25AG069719) awarded to Shana Stites." |
| AI use statement | ✅ Met | "No artificial intelligence-assisted technologies were used in the research or the creation of this article." |

## 3. Study registration & reproducibility

The study is **not preregistered** — the authors state this explicitly (Study Disclosures: "No aspects of the study were preregistered, and no analysis plan was registered"). This is transparent and appropriate for a secondary analysis of observational data; no preregistration-vs-report comparison is applicable.

**Data and code availability (open, but with a data-integrity problem):** the dataset, analysis script and materials are at `https://doi.org/10.5281/zenodo.24459556` (record 24459556, resolves HTTP 200); the HRS source data are public. ChetaMeck's open_practices green flag ("Data are openly available") is correct here. **However, the shipped dataset is HRS Wave 6 = 2002** (only `r6*` variables), **not the 2020 wave the manuscript describes** — see §7 and the key finding below.

---

## 4. Manuscript contents & technical checks (metacheck / ChetaMeck)

| Item | Status | Notes |
|---|---|---|
| References | ✅ Met | 24 references. ChetaMeck ref_consistency "red" (24 refs / 23 cited / 1 not cited / 18 orphan citations) and ref_accuracy "yellow" are **GROBID parsing artifacts** (the 18 "orphan" citations and the uncited reference come from GROBID mangling in-text citations). Key references (Theeke 2009; Bugliari et al. 2024 RAND; RAND codebook) resolve. |
| Statistical reporting | ⚠️ BEFORE | The model statistics reproduce exactly from the shipped data (n = 9,055; Table 5 coefficients; Table 4 t-tests; classification 68.51%). **Issues:** (1) Table 3 marital n inconsistency — the "Lonely" column sums to 1,746, not 1,766, and the marital chi-square (1,030.72) is computed on n = 9,035; (2) Table 3 chi-squares differ under standard corrections (gender 91.07 vs Yates 90.55; home care 62.32 vs 61.54 from the data; marital 1,030.72 vs 1,055.46 from the data); (3) 8–10 p-values reported imprecisely (e.g. "<.005", "p < .001") rather than exactly (metacheck Exact P-Values); (4) Table 5 fine motor B = 0.158 vs Table 6 0.157. |
| Effect size reporting | ⚠️ BEFORE | The final model reports B/SE/OR and 95% CIs and the McFadden/Nagelkerke pseudo-R² (good). But the bivariate tests report no effect sizes: Table 3 (chi-squares) has no Cramér's V / phi, and Table 4 (t-tests) has no Cohen's d. |
| URL integrity | ⚠️ BEFORE | Most key URLs resolve (Zenodo 24459556 HTTP 200; preprint 20.500.14332/62226.2 HTTP 200 via UPenn DSpace; RAND TLA2097-1-v3 HTTP 200; Theeke DOI HTTP 200). **Two problems:** the GILC position-statement URL returns **404** (broken — fix or replace), and the SCIRP DOI (10.4236/ojn.2015.52016) is **unreachable** (timeout). The HRS codebook and RAND data-product links return **403** (publisher bot-block, not dead). |
| Retractions | ✅ Met | None found (no retraction warnings). |
| OSF / repository links | ✅ Met | Zenodo record 24459556 and the preprint resolve (HTTP 200). |
| Supplementary materials | ✅ Met | Dataset (`replication_loneliness_dataset.dta`), analysis script (`Replication Paper Code.do`) and RAND documentation at the Zenodo record; HRS source data public. |
| Manuscript text quality | ⚠️ BEFORE | Well-structured and transparent. **Data/consistency issues:** the wave mismatch (shipped data 2002 vs claimed 2020 — see §7); the RAND file-version inconsistency (p24 "2020, version 2" vs p46 "2022, version 2" vs reference "2020 (V2)"); p46 says the file "includes data from the inception of the survey through 2020" and reports "18,165 participants" (the full RAND file has ~40k; the shipped dataset has 42,405 rows); Table 3 marital n inconsistency (1,746 vs 1,766); and Table 5 vs Table 6 fine-motor B (0.158 vs 0.157). **Guideline gap:** the 21-word transparency statement is only partial ("We report all data exclusions (Fig. 1), all measures, and all analyses conducted for this study" — does not state how the sample size was determined). |

---

## 5. Supplementary materials & publication transparency

| Item | Status | Notes |
|---|---|---|
| Open access (preprint) | ✅ Met | Preprint at `https://doi.org/20.500.14332/62226.2` (UPenn institutional repository, resolves HTTP 200). Submitted to the open-access R2 journal (CC BY on acceptance). |
| Peer review transparency | ➖ N/A | Review-report publication decided at the editorial outcome. |
| Plagiarism check | ✅ Met (0.7%) | Automated text-overlap check: **0.7% overlap** across 4 source(s); 0.7% from sources not in the reference list; 120 phrases searched. Effectively no plagiarised passages (green). Editorial Board's own Grammarly screening not run. |
| Social impact & responsibility | ✅ Met | "Social Impact and Responsibility" section present, discussing the public-health relevance of loneliness in older adults, the limits of the cross-sectional design, and future directions. |
| Problematic Paper Screener | ➖ NOT CHECKED | Not run (no tool access). |
| PubPeer author screening | ➖ NOT CHECKED | Not performed. No PubPeer comments on cited refs. |

---

## 6. Submission-guideline compliance

The submission was checked against the R2 Submission Preparation Checklist and Author Guidelines. Most items are met; the points below are the ones to raise with the authors (see also the numbered "Before peer review" list in `findings.json`, mirrored in the author e-mail Option A).

| Guideline item | Status | Notes |
|---|---|---|
| Preprint on a non-commercial repository with DOI | ✅ Met | Preprint DOI `20.500.14332/62226.2` (UPenn DSpace). |
| Cover letter: preprint DOI | ✅ Met | Cited in the cover letter; resolves. |
| Cover letter: ≥2 reviewer suggestions | ✅ Met | Ashwin Kotwal (UCSF); Luana Colloca (University of Maryland). |
| Cover letter: list of applied-for badges | ✅ Met | Open Data, Open Materials, Open Code, Code Works (Preregistered marked N/A). |
| Cover letter: reference to reporting guideline(s) | ⚠️ BEFORE | The cover letter lists APA/JARS, PRISMA, ARRIVE, ACRE, STROBE, SQuIRE but **does not mark which guideline was used** (no checkbox selected). |
| Cover letter: optional results-blind review request | ➖ Optional | Not requested (this is a replication study; offer it). |
| Preregistration link / non-preregistration statement | ✅ Met | Not preregistered; stated explicitly. |
| Deviations from preregistration disclosed & discussed | ➖ N/A | Not preregistered. |
| Data, materials, code openly available & linked | ✅ Met (with a caveat) | Available at `10.5281/zenodo.24459556`, but the shipped data are the 2002 wave and the code does not run as-shipped (see §7). |
| Reproducibility instructions + link | ✅ Met | Data + analysis script are linked in the manuscript. |
| Not under review elsewhere / CC BY 4.0 / MIT code / CC-BY or CC-0 data / copyright retained | ➖ OJS | Standard submission declaration. |
| Authors agree with content, author order, CRediT, R2 policies | ➖ OJS | Standard submission declaration. |
| 'Social Impact & Responsibility' subsection | ✅ Met | Present. |
| COI and funding statements | ✅ Met | Both present. |
| Ethics statement (if applicable) | ✅ Met | Secondary analysis of de-identified data; IRB not required. |
| Legal right to publish figures/images/data; sources cited; no plagiarism | ✅ Met | Original analyses; 0.7% text overlap; references verified (key ones). |
| 21-word transparency statement | ⚠️ BEFORE | Partial — "We report all data exclusions (Fig. 1), all measures, and all analyses conducted for this study" does not state how the sample size was determined. Add the full statement or a derivative. |
| File-drawer statement (empirical) | ⚠️ BEFORE | Not present. This is a secondary analysis of an existing dataset; add a short statement that all analyses conducted on the data are reported. |
| AI-use disclosure (model/version) | ✅ Met | "No artificial intelligence-assisted technologies were used in the research or the creation of this article." |
| Reproductions (same data) / replication of a prior study | ✅ Met | Close replication of Theeke (2009); no overlapping authorship with the original author. |

---

## 7. AI-led reproducibility assessment (ReproAI)

**Verdict: REPRODUCIBLE (statistics) — DATA-INCONSISTENT (wave).** The reported statistics reproduce **exactly** from the shipped data, but the shipped data do not match the described study. Stata is not installed on this machine, so the reported analysis was re-implemented end-to-end in R 4.6.1 (`haven`/`MASS`) from the shipped `replication_loneliness_dataset.dta`. The `r6*` (wave-6) variables were re-mapped to the non-prefixed names the `.do` code expects, the sample derived exactly as described (age 65+, no proxy respondent, complete cases), and the models/tests refit.

- **Analytic sample (Table 2):** n = 9,055; 1,766 lonely (19.5%); 7,289 not lonely (80.5%).
- **Table 5 final model:** all B/SE/OR/95% CI reproduce exactly; initial -2LL = 8936.11, final -2LL = 7534.38, LR chi²(12) = 1401.74, McFadden pseudo-R² = .157, Nagelkerke = .229, Hosmer-Lemeshow chi²(8, N = 9055) = 18.13, p = .020.
- **Table 4 t-tests:** age 11.50; chronic 13.09; gross motor 20.55; fine motor 14.96; doctor visits 6.84 (means/SDs reproduce).
- **Classification at cutoff .19:** overall 68.51%; "no" sensitivity 66.37%; "yes" specificity 77.35% (confusion: TN 4838, FN 400, FP 2451, TP 1366).
- **Table 3 chi-squares:** gender 91.07 (no-Yates; 90.55 with Yates); marital 1,030.72 (reported cells, n = 9,035; 1,055.46 from the data); SRH 421.60; home care 62.32 (reported cells; 61.54 from the data).

**Findings (P1–P3):**
- **LEE-001 (P1):** The shipped dataset is **HRS Wave 6 = 2002** (only `r6*` variables; RAND docs p34 "2002 (Wave 6)"), the **same wave as the original Theeke (2009)** study, not the **2020** wave the manuscript claims. Because the results reproduce **exactly** from the 2002 data, either the analyses were run on 2002 data (so the "close replication on a later wave" framing is not supported) or the wrong dataset was shipped. This is the dominant issue.
- **LEE-002 (P2):** The `.do` code does not run as-shipped on the shipped data (non-prefixed vs `r6*` variable names); a manual mapping was required. It also contains a NOTE flagging a manuscript error: "Manuscript currently states p < .19, which appears to confuse variable entry with the classification cutoff of .19."
- **LEE-003 (P2):** Table 3 marital-status inconsistency — the "Lonely" column sums to 1,746, not 1,766; the marital chi-square (1,030.72) is computed on n = 9,035.
- **LEE-004 (P3):** Table 3 chi-squares differ under standard corrections (gender 91.07 vs Yates 90.55; home care 62.32 vs 61.54; marital 1,030.72 vs 1,055.46).
- **LEE-005 (P3):** Table 5 fine motor B = 0.158 vs Table 6 0.157.

**What the package does right:** the study is transparently reported (clear abstract, thorough Methods, transparency statement, explicit ethics statement, formal CRediT, Social Impact & Responsibility section); data, materials and code are openly available and linked; and the reported statistics are internally reproducible from the shipped data.

**Scope limits of this audit:** a focused screen of the primary claims (Table 5 model, Table 4 t-tests, Table 3 chi-squares, classification) rather than a full claim-by-claim audit. Stata is not installed, so this is an R re-implementation rather than a Stata run. Each individual reference was not re-verified against CrossRef (key references checked).

---

## 8. What I did NOT check (please treat accordingly)

- The Editorial Board's **plagiarism** screening (e.g. Grammarly). An automated text-overlap check WAS run (0.7% overlap) — see §5.
- **Problematic Paper Screener** run.
- **PubPeer author screening**.
- **A live Stata run** of the `.do` code — Stata is not installed on this machine; the analysis was re-implemented in R 4.6.1 (see §7).
- **Each individual reference against CrossRef** — only the key references (Theeke 2009, Bugliari et al. 2024 RAND, RAND codebook) were checked.
- **The original Theeke (2009) data/analysis in detail** — only the reported Table 6 "original" estimates were used for comparison.
- **Whether the authors actually used 2020 data elsewhere** — the shipped file cannot be reconciled with the 2020 claim, because the results reproduce exactly from the 2002 file.

---

## 9. Desk-stage signal

**BORDERLINE_SCOPE_OR_TRANSPARENCY.**

This is a transparently-reported, well-written close replication of a classic loneliness study (Theeke 2009), with openly available data and code, and the reported statistics are internally reproducible from the shipped data. It is squarely within a replication-focused journal's remit.

**However, the central finding of this check is a data-integrity problem that must be resolved before the submission can be considered.** The shipped dataset (`replication_loneliness_dataset.dta`) contains only `r6*` variables — HRS **Wave 6 = 2002**, the **same wave as the original Theeke (2009)** study — while the manuscript (abstract, Methods, Discussion) claims it uses the **2020** wave. Because the reported results reproduce **exactly** from the 2002 data, the study is either (a) not actually a replication on a later wave (it is an essentially identical re-analysis of the original wave, so the "close replication on a later wave" framing is not supported), or (b) shipping the wrong dataset (so the data/code availability is broken). This must be clarified with the authors: confirm which wave the analyses actually used, and ship the matching data and code.

Recommended path: **resolve the wave mismatch and the listed corrections, then proceed to review** (Option A, with the Option B email as the alternative). The points to raise are the wave mismatch (P1), the code-not-running-as-shipped (P2), the Table 3 marital n inconsistency (P2), the Table 3 chi-square corrections, the imprecisely-reported p-values, the missing effect sizes for the bivariate tests, the Table 5 vs Table 6 fine-motor B discrepancy, the broken GILC link and unreachable SCIRP DOI, the RAND file-version/participant-count inconsistency, and the partial 21-word transparency statement.

The main substantive issue for reviewers is whether the replication on a (claimed) different wave adds beyond the original — and, given the shipped data, whether it is a replication on new data at all. Reviewers should also assess the model's modest predictive performance (overall 68.51% vs the 80% majority-class baseline; Hosmer-Lemeshow p = .02, which the manuscript acknowledges). The authors suggest Ashwin Kotwal (UCSF) and Luana Colloca (University of Maryland) as reviewers.
