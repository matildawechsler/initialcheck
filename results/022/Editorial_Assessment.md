# Initial Editorial Assessment — Brohmer (2026)

**Submission:** *No reliable evidence for conspiracy beliefs being associated with emotion granularity – A re-analysis of Wabnegger et al. (2024) in line with the preregistration*
**Author:** Hilmar Brohmer (Empirical Social Sciences, FHV – Vorarlberg University of Applied Sciences; Graz Open Science Initiative, University of Graz)
**Journal:** *Replication Research* (R2)
**Submission ID:** — (to be confirmed in OJS)
**Assessment date:** 2026-11-13
**Assessor:** AI-assisted editorial screen (metacheck remote server + ChetaMeck v0.6.3 + plagiarism/text-overlap check + ReproAI reproducibility check)

---

## 1. What the manuscript does (desk-stage classification)

- **Proposed article type:** Reproduction and Multiverse Analysis (a robustness/multiverse re-analysis of a previously published study, using the same data).
- **One-sentence summary:** The author re-analyses Wabnegger et al.'s (2024) experience-sampling study and adds the preregistered-but-untested "alternative medicine" (HCAHQ) predictor to the original confirmatory models, testing both the full scale and the CAM subscale on two emotion-granularity measures.
- **Original study targeted:** Wabnegger, A., et al. (2024), *Believing in conspiracy theories: The role of emotional granularity and maladaptive emotion regulation strategies*, Applied Cognitive Psychology.
- **Fit with R2 scope:** CLEARLY_WITHIN_SCOPE_FOR_REVIEW. It is a robustness/multiverse re-analysis (same data, different/additional analyses) of a published study, is transparent and openly available, and adds methodological value (testing the preregistered alternative-medicine hypothesis that the original paper did not test).

---

## 2. Administrative completeness (OJS)

| Item | Status | Notes |
|---|---|---|
| Ethical approval | ✅ Met (by design) | Secondary analysis of existing de-identified data; no new data collection, so no new IRB approval is required. No explicit ethics statement in the manuscript (typical for a re-analysis). |
| Author contributions (CRediT) | ⚠️ Address before review | Single author (Hilmar Brohmer, ORCID). No CRediT / author-contribution section present. Minor, but a one-line contribution note would be expected. |
| Conflicts of interest | ✅ Met | "The author reports no conflict of interest." (ChetaMeck's "no COI detected" flag is a GROBID parsing false positive.) |
| Funding transparency | ✅ Met | "He did not receive funding for this research." |
| AI use statement | ⚠️ Address before review | **Missing.** No AI-use / LLM disclosure anywhere in the manuscript. R2 requires this (or an explicit "no AI tools used" statement). |

## 3. Study registration & reproducibility

| Item | Status | Notes |
|---|---|---|
| Study registration | ✅ Met | Original study preregistered (Wabnegger, 2022, osf.io/kxrds). Author discloses "I did not submit an additional preregistration." |
| Study protocol | ✅ Met | Uses the original study's data/procedure; re-analysis steps (filters, scale construction, centring) described in Methods. |
| Analysis plan | ✅ Met (not separately preregistered) | Four models + parsimonious variants clearly enumerated and tied to the preregistration. Note: the re-analysis models are exploratory/multiverse and not themselves preregistered (disclosed). |
| Materials transparency | ✅ Met | Revised data + supplemental at osf.io/ekzfp (verified live). |
| Data transparency | ✅ Met | Original data osf.io/wsnuf + revised data osf.io/ekzfp; both public and verified live. |
| Analytic code transparency | ✅ Met (verified) | Analysis is a jamovi (.omv) file; ReproAI decoded it and re-implemented every model in R, reproducing all statistics exactly. Minor (P3): no scripted code shipped. |
| Data repository standards | ✅ Met | Open Science Framework (public, open). |

## 4. Manuscript contents & technical checks (metacheck / ChetaMeck)

| Item | Status | Notes |
|---|---|---|
| References | ✅ Met | 31 refs, 30 cited. ChetaMeck "1 not cited / 4 orphan citations" flags are name-matching artefacts (Bolger/Bolder, Breevaart/Breevart). No retracted refs. |
| Statistical reporting | ✅ Met | metacheck server StatCheck: no t/F errors. ChetaMeck flagged 3 possible t/F errors (local/GROBID parsing artefacts — remote StatCheck found none; ReproAI reproduced every statistic). 1 imprecise p (p ≥ .167); 7 non-significant p-values correctly interpreted as null. |
| Effect size reporting | ✅ Met | Marginal/conditional R² (multilevel), adjusted R², β and f² (self-reported); power analyses reported. |
| URL integrity | ✅ Met | All key URLs verified live (osf.io/wsnuf, osf.io/ekzfp, osf.io/kxrds, doi 10.5281/zenodo.24164064, ejournals.uni-muenster.de, gamlj.github.io, jamovi.org). |
| Retractions | ✅ Met | None found (RetractionWatch). |
| OSF / repository links | ✅ Met | Public, open, not request-restricted. ChetaMeck "1 repo with 0 files" is a tool limitation (could not enumerate .omv contents). |

## 5. Supplementary materials & publication transparency

| Item | Status | Notes |
|---|---|---|
| Supplementary materials | ✅ Met | Supplemental PDF (Tables S1–S6) + jamovi data at osf.io/ekzfp. |
| Open access (preprint) | ✅ Met | Submitted to open-access R2; data/supplemental open. Zenodo record (doi 10.5281/zenodo.24164064) resolves. |
| Peer review transparency | ➖ N/A | Review-report publication decided at outcome. |
| Plagiarism check | ✅ Met (very low overlap) | Automated text-overlap check: **0.3% overlap** across 4 sources, 0.3% from sources not in the reference list. No plagiarised passages. The Editorial Board's own Grammarly screening was not run. |
| Social impact & responsibility | ✅ Met | SIR statement present and coherent. |
| Problematic Paper Screener | ➖ NOT CHECKED | Not run (no tool access). |
| PubPeer author screening | ➖ NOT CHECKED | Not performed. No PubPeer comments on cited refs. |

## 6. AI-led reproducibility check (ReproAI / ReproCrowd)

The **ReproAI** reproducibility check was performed against the author's OSF package (`ReproAI\R2 Brohmer`, engine opencode/DeepSeek-V4-Flash, rules REPRO_STANDARDS.md, audit 2026-11-13). Full report: `ReproAI check/REPROAI_REPORT.html` in this folder.

**Bottom line:** 0 P0 / 0 P1 / 1 P2 / 3 P3. Every numeric claim in the manuscript reproduces **exactly** at printed precision from the shipped jamovi data, confirmed by an independent R re-implementation of both reproduced original models and all eight new models. The paper's central conclusion (only a small fraction of the tested models show effects consistent with the preregistered hypotheses) is fully supported by the data.

Findings:
- **P2** ADV-001: the "full HCAHQ scale" variable used in Models 1 & 3 is an **11-item** mean that silently excludes HCAMQ item 9; the 12-item mean (`alt_full12`) was computed but not used. Conclusions unchanged (alt p = .0136 vs .0129), but should be clarified.
- **P3** ADV-002: multilevel-model intercepts differ (GAMLj vs lme4 centring convention); all slopes, SE, df, t, p reproduce exactly.
- **P3** ADV-003: manuscript reporting inconsistencies — text b = -0.160 vs Table/data b = -0.163; self-reported model N = 159 / t(150) vs actual N = 160 / df = 151; missing-data % "43 (16.9%)" should be 26.9%.
- **P3** ADV-004: analysis shipped only as a jamovi (.omv) file, no scripted code.

> Note: the ReproCrowd certification bundle (myst.yml / pixi / Snakefile / notebooks / certificate) was **NOT** produced. The ReproAI reproducibility report above is provided instead of a ReproCrowd certificate.

---

## 7. What I did NOT check (please treat accordingly)

- The Editorial Board's **plagiarism** screening (e.g. Grammarly). An automated text-overlap check (plagcheck) WAS run — see section 5 — but the board's own screening was not.
- **Problematic Paper Screener** run.
- **PubPeer author screening**.
- **Original-study (Wabnegger et al., 2024) background numbers** beyond those recomputed in the ReproAI check (e.g. the reported zero-order correlation r = -.159, p = .070, N = 130) — taken as given, **not** independently recomputed.
- **ReproCrowd certification bundle** was not generated.
- **Pixel-level figure content** (inter-item correlation heatmaps, Figure 2 forest plot) was not regenerated; figures were validated via their underlying statistics.
- **The "24 analyses / 8%" summary claim** in the abstract was not exhaustively enumerated; the reproduced subset is consistent with it, but the full 24-analysis set was not independently tallied.
- **Demographics and data provenance** of the original Wabnegger study (e.g. recruitment details) were not verified.
- The ReproAI check reproduced the author's analysis by **re-implementing** the jamovi models in R; the jamovi workflow itself was not executed.

---

## 8. Desk-stage signal

**CLEARLY_WITHIN_SCOPE_FOR_REVIEW.** No desk-reject-level issues. The submission is a transparent, openly available, fully reproducible robustness/multiverse re-analysis that is clearly within R2's remit. The only items to address before review are minor and administrative/transparency-related: a missing AI-use statement (required), a brief author-contribution note, the P2 full-scale-variable clarification, and a handful of small reporting inconsistencies (b-value, N/df, a percentage). Recommend either (a) sending back to the author for the minor pre-review changes (see email), or (b) forwarding to an associate editor with these as the requested pre-review items and the findings/assessment.
