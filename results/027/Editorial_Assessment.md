# Initial Editorial Assessment — Lee et al. (R2)

**Submission:** *Replication Study: Predictors of Loneliness in U.S. Adults Over Age Sixty-Five*
**Authors:** Daniel S. Lee, Patrick C. Arp, Chuxuan Sun, Sheel Trivedi, Emily Yam & Shana D. Stites
**Journal:** *Replication Research* (R2)
**Submission ID:** 027 (to be confirmed in OJS)
**Proposed article type:** Close replication (empirical, secondary analysis of HRS data)
**Assessment date:** 2026-12-04 (independent re-check; supersedes the 2026-11-30 assessment)
**Assessor:** AI-assisted editorial screen (Claude Code / Claude Opus 5.5). It draws on the public tool outputs (remote metacheck server, ChetaMeck, plagiarism/text-overlap check, the earlier ReproAI report) plus an independent re-read of the manuscript and cover letter, live URL checks, and an independent R 4.6.1 analysis of the **public** Zenodo dataset.

> **Version assessed.** `manuscript.pdf` (PDF of `Replication-Loneliness-Paper_final.docx`, created 2026-11-30, 25 pp.) and the cover letter (`Coverletter_Loneliness+Replication+Study_+Replication+Research.docx`). The original study is Theeke, L. A. (2009), *Predictors of loneliness in U.S. adults over age sixty-five*, *Archives of Psychiatric Nursing*, 23(5), 387–396, https://doi.org/10.1016/j.apnu.2008.11.002.

> **Data constraint (applies throughout).** The **reproducibility check on the 2020 HRS wave, the wave the manuscript describes, was NOT performed.** The source data (the RAND HRS Longitudinal File) are **not publicly available** (HRS registration required) and **are not used with AI**. Only the public Zenodo package was analysed: `replication_loneliness_dataset.dta`, `Replication Paper Code.do` and the RAND documentation PDF. The wave-mismatch finding below rests on that public dataset and the public RAND documentation.

---

## 1. What the manuscript does (desk-stage classification)

- **Proposed article type:** A close replication of an already-published empirical study using HRS data.
- **One-sentence summary:** The authors re-run Theeke's (2009) forward stepwise logistic regression of loneliness in U.S. adults aged 65+ and report that the same predictors are retained (marital status, self-reported health, number of chronic illnesses, gross and fine motor impairment), that age, gender, home-care use and doctor visits are not, and that the replication odds ratios are "relatively similar" to the original (all z-test p ≥ .095).
- **Claimed data:** the **2020** HRS wave. Abstract: "*we replicate Theeke (2009)'s study using 2020 data from the Health and Retirement Study*". Methods, p. 7: "*The original study analyzed the 2002 wave of the HRS, while the present study used the same data source but in a subsequent wave (2020)*".
- **Is it an empirical study?** **Yes.** It is a secondary-analysis replication. No new data were collected, but participant-level survey data are analysed with inferential statistics. The data, code and transparency checks apply. The 2020-wave reproduction is out of scope (see the box above).
- **Fit with R2 scope:** **BORDERLINE_SCOPE_OR_TRANSPARENCY.** The topic and design are within R2's remit and the paper is transparently structured. However, the public shipped dataset is HRS **Wave 6 = 2002**, the **same wave as the original study**, and every reported number reproduces exactly from it (see §7). On the public evidence, the paper is not yet a replication on a later wave. This must be resolved before review.

---

## 2. Administrative completeness (OJS)

| Item | Status | Notes |
|---|---|---|
| Ethical approval | ✅ Met | "This study is a secondary analysis of de-identified existing data and thus did not require IRB approval." |
| Author contributions (CRediT) | ✅ Met | Formal CRediT statement (Lee & Arp: Writing – Original Draft Preparation, Writing – Review & Editing, Formal analysis; Sun: Data curation, Formal analysis; Trivedi & Yam: Writing – Original Draft Preparation, Formal analysis; Stites: Writing – Original Draft Preparation, Writing – Review & Editing, Supervision). |
| Conflicts of interest | ✅ Met | "The authors declare that they have no conflicts of interest." |
| Funding transparency | ✅ Met | "This project was supported by a grant from the National Institute on Aging (R25AG069719) awarded to Shana Stites." |
| AI use statement | ✅ Met | "No artificial intelligence-assisted technologies were used in the research or the creation of this article." |

## 3. Study registration & reproducibility

**Registration.** The study is **not preregistered**, and the authors say so: "*No aspects of the study were preregistered, and no analysis plan was registered.*" This is appropriate for a secondary analysis of observational data. No preregistration-vs-report comparison applies.

**Data and code availability.** The Zenodo record `https://doi.org/10.5281/zenodo.24459556` (CC BY 4.0) contains `replication loneliness_dataset.dta`, `Replication Paper Code.do` and `RAND HRS Longitudinal File 2022.pdf`. The file sizes match the local copies checked here. The package is open, but it **does not match the study as described**:

- the dataset is Wave 6 (2002), not 2020 (§7);
- the code does not run as shipped (§4, §7);
- the PDF labelled "2022" is the RAND HRS Longitudinal File **2020 (V2)** documentation (title page; May 2024).

**Reproducibility.** The reproducibility check on the 2020 wave was **NOT performed** (source data not public; not used with AI). Only the consistency of the reported numbers with the public shipped dataset was checked (§7).

---

## 4. Manuscript contents & technical checks (metacheck / ChetaMeck + manual re-check)

| Item | Status | Notes |
|---|---|---|
| References | ✅ Met | 24 references. Key references checked: Theeke (2009) 23(5):387–396, DOI resolves; Bugliari et al. (2024), the RAND HRS Longitudinal File 2020 (V2) documentation, matches the shipped PDF; HRS Cross-Wave Tracker DOI 10.7826/OZGE2932 resolves to HRS. ChetaMeck ref_consistency "red" (18 orphan citations, 1 uncited) and ref_accuracy "yellow" are GROBID parsing artifacts. |
| Statistical reporting | ⚠️ BEFORE | All model statistics are internally consistent with the shipped data. **(1) Table 3 marital rows.** The "Lonely" column sums to 1,746, not 1,766. Footnote c ("Missing data (n = 20)", widowed) is not supported: in the data, widowed-lonely = **1,022** (printed 1,002), there are no missing marital values in the analytic sample, and all 9,055 cases enter the Table 5 model. The printed χ² = 1,030.72 matches the misprinted cells (n = 9,035); the data give χ²(6) = 1,055.46 (V = .34 either way). **(2) p-values.** "<.005" is used throughout Tables 3–4 and the text, although every such p is < 10⁻¹¹; report p < .001 (metacheck: 8 imprecise p; ChetaMeck: 10 of 12). **(3)** Table 5 fine-motor B = 0.158 (matches the data) vs Table 6 0.157. **(4)** The gender and home-care χ² (91.07, 62.32) are uncorrected Pearson values and match the data; this corrects the earlier report, which listed them as discrepancies. **(5)** At the .19 cutoff, overall accuracy is 68.51%, below the 80.5% majority-class baseline, and Hosmer-Lemeshow χ²(8) = 18.13, p = .020 (poor fit, acknowledged). |
| Effect size reporting | ✅ Met | Effect sizes **are** reported (this corrects the earlier report). Table 3: φ for gender (.10) and home care (.08); Cramér's V for marital status (.34) and health (.21). Table 4: Hedges' g with 95% CIs. The model: ORs with 95% CIs and McFadden/Nagelkerke pseudo-R². Minor: the data give V = .216 for health (rounds to .22) and g = 0.347 / 0.397 for chronic illnesses / fine motor (printed 0.34 / 0.39), which look truncated. The `.do` computes Cohen's d, not Hedges' g. |
| URL integrity | ⚠️ BEFORE | Re-checked 2026-12-04. Resolve: Zenodo (200); preprint DOI (redirects to UPenn, 200); Theeke DOI (200); SCIRP DOI 10.4236/ojn.2015.52016 (200, now reachable). **Broken:** the GILC position-statement URL returns **404**. The HRS codebooks, RAND data-product, hrsonline and RAND TLA2097-1-v3 pages return 403 to automated clients (bot-block, not dead). |
| Retractions | ✅ Met | None found. |
| OSF / repository links | ✅ Met | The Zenodo record and the preprint resolve. |
| Supplementary materials | ✅ Met (present) | Dataset, script and RAND documentation at Zenodo. Content problems are listed under §7. |
| Manuscript text quality | ⚠️ BEFORE | Clearly written and well structured. **(a)** The 2020 wave claim is contradicted by the shipped 2002 data (§7). **(b)** The RAND release is named inconsistently: p. 3 "RAND Longitudinal data file 2020, version 2"; p. 7 "RAND HRS Longitudinal Data File 2022, version 2", which "includes data from the inception of the survey through 2020"; reference "2020 (V2)". The "18,165 participants in the RAND HRS Longitudinal Data File 2022" (p. 8) is the Wave-6 respondent count; the file has 42,405 rows. **(c)** Table 3 widowed-lonely misprint and the unsupported "missing n = 20" footnote. **(d)** The 21-word statement is partial (§6). |

---

## 5. Supplementary materials & publication transparency

| Item | Status | Notes |
|---|---|---|
| Open access (preprint) | ✅ Met | Preprint `https://doi.org/20.500.14332/62226.2` (UPenn institutional repository). |
| Peer review transparency | ➖ N/A | Decided at the editorial outcome. |
| Plagiarism check | ✅ Met (0.7%) | Automated text-overlap check: **0.7%** across 4 sources, 0.7% from sources not in the reference list, 120 of 201 phrases searched (green). The Editorial Board's own Grammarly screening was not run. |
| Social impact & responsibility | ✅ Met | Section present. |
| Problematic Paper Screener | ➖ NOT CHECKED | No tool access. |
| PubPeer author screening | ➖ NOT CHECKED | Not performed. No PubPeer comments on the cited references (ChetaMeck). |

---

## 6. Submission-guideline compliance

| Guideline item | Status | Notes |
|---|---|---|
| Preprint on a non-commercial repository with DOI | ✅ Met | `20.500.14332/62226.2` (UPenn). |
| Cover letter: preprint DOI | ✅ Met | Given; resolves. |
| Cover letter: ≥2 reviewer suggestions | ✅ Met | Ashwin Kotwal (UCSF); Luana Colloca (University of Maryland). |
| Cover letter: list of applied-for badges | ✅ Met | Open Data, Open Materials, Open Code, Code Works ("(N/A) Preregistered"). Note: *Code Works* is currently not earned, because the code does not run as shipped. |
| Cover letter: reference to reporting guideline(s) | ⚠️ BEFORE | The full option list (APA/JARS, PRISMA, ARRIVE, ACRE, STROBE, SQuIRE, Other) is pasted with **no selection**. STROBE appears appropriate. |
| Cover letter: optional results-blind review request | ➖ Optional | Marked N/A. |
| Preregistration link / non-preregistration statement | ✅ Met | Not preregistered; stated. |
| Deviations from preregistration | ➖ N/A | Not preregistered. |
| Data, materials, code openly available & linked | ⚠️ Caveat | Available (Zenodo, CC BY 4.0), but the data are the 2002 wave and the code does not run as shipped (§7). |
| Reproducibility instructions + link | ⚠️ Caveat | The link is given, but no README/run instructions are provided, and the script needs an unshipped file. |
| Not under review elsewhere / licences / copyright | ➖ OJS | Standard submission declaration. |
| Authors agree with content, order, CRediT, policies | ➖ OJS | Standard submission declaration. |
| 'Social Impact & Responsibility' subsection | ✅ Met | Present. |
| COI and funding statements | ✅ Met | Present. |
| Ethics statement | ✅ Met | Secondary analysis of de-identified data. |
| Legal right / sources cited / no plagiarism | ✅ Met | 0.7% text overlap. |
| 21-word transparency statement | ⚠️ BEFORE | "We report all data exclusions (Fig. 1), all measures, and all analyses conducted for this study" does not say how the sample size was determined. For secondary data: "fixed by the available respondents meeting the inclusion criteria". |
| File-drawer statement (empirical) | ✅ Met (implicit) | "…all analyses conducted for this study" covers it. |
| AI-use disclosure | ✅ Met | No AI used (stated). |
| Replication of a prior study | ✅ Met | Close replication of Theeke (2009); no author overlap with the original. |

---

## 7. Reproducibility & data-integrity assessment (ReproAI scope, re-checked)

**Reproducibility of the study as described (2020 HRS wave): NOT CHECKED.** The 2020-wave analysis was not re-run because the source data (RAND HRS Longitudinal File) are not publicly available and are not used with AI. The earlier "REPRODUCIBLE (statistics)" verdict should **not** be read as a reproduction of the described 2020 study. It is a consistency check against the public shipped 2002 file only.

**Data-integrity verdict (public data only): DATA-INCONSISTENT (wave).** Stata is not installed. The reported analysis was independently re-implemented in R 4.6.1 (`haven`, `glm`) on the public `replication_loneliness_dataset.dta`. The script is saved as `Recheck_2002_wave_verification.R` in this folder and takes the dataset path as its argument.

**What the shipped file is.** It has 42,405 rows, the documented size of the RAND HRS Longitudinal File 2020 (V2): "*It contains 42,405 observations or rows*". It has 23 variables. Apart from `hhidpn`, `hhid` and `ragender`, all are `r6*` and labelled "w6 …" (e.g. `r6flone` "w6 cesd: felt lonely"). The RAND wave table maps **Wave 6 → 2002** and **Wave 15 → 2020**. No Wave-15 variable is present.

**What reproduces exactly from the 2002 file:**

| Reported | From shipped 2002 data |
|---|---|
| Figure 1 "Total participants in **2020** HRS (n = 18,165)" | 18,165 Wave-6 respondents (RAND: INW6 "Resp, alive" = 18,165) |
| Figure 1: aged ≤64 = 7,221; 65+ = 10,944; proxy = 1,439; 9,505; missing = 450; final 9,055 | 7,221; 10,944; 1,439; 9,505; 450; **9,055** |
| 1,766 lonely (19.5%) / 7,289 not lonely | 1,766 (19.50%) / 7,289 |
| Table 1: 5,327 female; age M = 74.3, SD = 7.10, range 65–109, mode 65; marital counts | identical |
| Table 2 distributions (health, chronic illnesses, home care, gross/fine motor) | identical |
| Table 4: t = 11.50, 13.09, 20.55, 14.96, 6.84 (with means and SDs) | identical |
| Table 5: all B/SE/OR/95% CI; −2LL 8936.11 → 7534.38; LR χ²(12) = 1401.74; McFadden .157; Nagelkerke .229; HL χ²(8) = 18.13, p = .020 | identical |
| Classification at .19: 77.35% / 66.37% / 68.51% | identical |
| Age, gender, home care and doctor visits not retained | p = .244, .270, .613, .387 when added to the final model |

**Interpretation.** On the public evidence, the reported analysis is the Theeke analysis re-run on the **2002** wave, the same wave as the original. The 2002 data are taken from the RAND 2020 V2 release, which explains the "2020" file-version label. Exact agreement across a seven-box flow chart, 13 coefficients and every descriptive table cannot plausibly arise from a different wave.

Either:

- **(a)** the analyses were run on 2002 data. Then the "close replication on a later wave" framing, the "stand up over time" question, the sample-size explanation ("different survey waves (2002 vs. 2020)"), the Table 6 interpretation and the period/COVID-19 discussion (pp. 18–19) are all unsupported. The study would be a re-analysis of the same wave with a different data release and variable construction, without living arrangement, and with n = 9,055 vs 8,932.
- **(b)** 2020 analyses exist, but the wrong data and the wrong results were shipped and reported.

Under (a), the close agreement in Table 6 (all p ≥ .095) is expected.

**Findings (P1–P3):**

- **LEE-001 (P1) — wave mismatch.** The shipped data and every reported number are from HRS Wave 6 (2002), while the manuscript repeatedly claims the 2020 wave (abstract; p. 7; p. 8; Figure 1; pp. 18–19).
- **LEE-002 (P2) — code does not run as shipped and does not match the reported method.**
  - It loads the unshipped `randhrs1992_2020v2.dta`.
  - It uses variable names that exist in neither the shipped nor the RAND file (`ragey_b`, `rcesd_lonely`, `rmstat`, `radl_walk1blk`, `radl_dress`, …).
  - It has syntax errors: `replace marital*= 2 if rmstat==2*`; a multi-line `drop if missing(` without `///`; pasted prose after `END`.
  - It builds item-sum motor scores, whereas the reported numbers reproduce with the RAND indices `r6grossa`/`r6finea`.
  - `stepwise, pe(.05) pr(.15)` without `forward` is a backward-stepwise specification, while the manuscript reports forward stepwise.
  - A stale internal NOTE refers to "p < .19" and to relaxing to "p < .15". The current manuscript correctly states entry p < .05 and cutoff .19.
- **LEE-003 (P2) — Table 3 marital cells.** The widowed-lonely cell is printed as 1,002 instead of 1,022. The "missing data (n = 20)" footnote is unsupported. The printed χ² = 1,030.72 matches the misprinted cells; the data give 1,055.46.
- **LEE-004 (P3) — RAND file naming and participant count.** The release is named "2020 v2", "2022 v2" and "2020 (V2)" in different places, and the Zenodo PDF is labelled "2022". "18,165 participants" is the Wave-6 respondent count.
- **LEE-005 (P3) — minor value inconsistencies.** Fine-motor B 0.158 (Table 5) vs 0.157 (Table 6); V = .21 vs .216; g = .34/.39 vs .347/.397.
- *Withdrawn from the earlier report:* the "gender and home-care χ² differ under corrections" finding (both match the data as uncorrected Pearson χ²); "effect sizes missing" (they are reported); "SCIRP DOI unreachable" (it now resolves).

**What the package does right:** clear writing; complete transparency disclosures; effect sizes and fit statistics reported; data and code openly deposited with a DOI. The reported statistics are internally consistent with the deposited data.

---

## 8. What I did NOT check (please treat accordingly)

- **The reproducibility check on the 2020 HRS wave** (the wave the manuscript describes). This was **NOT performed**: the RAND HRS Longitudinal File source data are not publicly available and are not used with AI. Whether 2020-wave analyses exist, and what they would show, is unknown.
- **A Stata run** of the `.do`. Stata is not installed; the analysis was re-implemented in R 4.6.1 on the public 2002 file. The `.do` problems listed above were found by reading the code.
- The Editorial Board's own **plagiarism** screening (e.g. Grammarly). An automated text-overlap check was run (0.7%).
- **Problematic Paper Screener**.
- **PubPeer author screening**.
- **Each reference against CrossRef.** Only the key references were checked.
- **The original Theeke (2009) analysis in detail.** Only the "original" estimates in Table 6 were taken as printed; the Table 6 z-tests were spot-checked (widowed, separated/divorced, gross motor).
- The stale `ANNOTATED_manuscript.html` and `Initial Checks _ R2 (FILLED).docx` were **not** regenerated in this re-check.

---

## 9. Desk-stage signal

**BORDERLINE_SCOPE_OR_TRANSPARENCY.**

This is a clearly written, transparently structured close replication of a classic loneliness study (Theeke 2009). It openly shares data and code and reports effect sizes and model fit, and it is within a replication journal's remit.

**However, it cannot go to review as it stands.** The public shipped dataset is HRS **Wave 6 = 2002**, the **same wave as the original**. Every reported number reproduces exactly from it, including the Figure 1 flow chart labelled "2020 HRS", while the paper is framed throughout as a replication on the **2020** wave. The authors must state which wave was analysed.

- **If 2002:** the paper must be reframed as a re-analysis or reproduction of the same wave with a different data release and variable construction. That may still suit R2. The over-time comparison and the COVID/period discussion must then be removed.
- **If 2020:** the correct data, code and results must be shipped and reported.

The 2020-wave reproducibility check was **not** performed (source data not public; not used with AI).

**Recommended path: Option A** (return to the authors before peer review). Points to raise:

- the wave mismatch (P1);
- the code (P2);
- the Table 3 marital misprint (P2);
- the RAND version/year/participant-count naming;
- p-value reporting ("<.005" → p < .001);
- minor value inconsistencies;
- the partial 21-word statement;
- the reporting guideline in the cover letter;
- the broken GILC link.

Reviewers should then assess what the study adds beyond the original, given which wave was actually analysed. They should also assess the model's limited predictive performance (68.51% overall vs an 80.5% majority-class baseline; HL p = .020, acknowledged). The authors suggest Ashwin Kotwal (UCSF) and Luana Colloca (University of Maryland) as reviewers.
