# Initial Editorial Assessment — Shinskey (R1)

**Submission:** *Decalage in Infants' Search for a Person Versus an Object in a Delayed Response Task*
**Author:** Dr Jeanne L Shinskey (Department of Psychology, Royal Holloway, University of London)
**Journal:** *Replication Research* (R2)
**Submission ID:** — (to be confirmed in OJS)
**Assessment date:** 2026-11-19
**Assessor:** AI-assisted editorial screen (metacheck remote server + ChetaMeck + plagiarism/text-overlap check + ReproAI reproducibility assessment)

> **Note on the version assessed.** This assessment was re-run against the **tracked-changes DOCX** (`Decalage in Search for Person vs Object unblinded R1.docx`, with changes resolved to their accepted/final state) as the authoritative latest manuscript, rather than the blinded submitted PDF. The DOCX resolves two points from the earlier PDF-based check: it now contains a **Lay Summary** and a **"Social Impact and Responsibility"** section, and it **names the institution** (Royal Holloway, University of London) instead of a placeholder. It also explicitly discloses the study's provenance (2011–2012 undergraduate project), the non-preregistration, and the retrospective power analysis.

---

## 1. What the manuscript does (desk-stage classification)

- **Proposed article type:** Conceptual replication (LeBel et al. 2018 taxonomy) of a previously published study.
- **One-sentence summary:** The study tests whether the "positive decalage" (a search-persistence advantage for a person over an object) reported by Slaughter and Boh (2001) generalises to an unfamiliar woman vs. a person-sized unfamiliar object; it finds the opposite (negative decalage), which the author interprets via attachment/motivation rather than a general person-permanence advantage.
- **Original study targeted:** Slaughter, V., & Boh, W. (2001). *Decalage in infants' search for mothers versus toys demonstrated with a delayed response task*. Infancy, 2(3), 405–413. doi:10.1207/S15327078IN0203_8.
- **Fit with R2 scope:** BORDERLINE_SCOPE_OR_TRANSPARENCY. It is a genuine conceptual replication and is transparently reported, but the participant-level data and analysis code are **not available** and the study was **not preregistered**, so the results cannot be independently verified. This is a central concern for a reproducibility-focused journal.

---

## 2. Administrative completeness (OJS)

| Item | Status | Notes |
|---|---|---|
| Ethical approval | ✅ Met | Approved by the Department of Psychology Ethics Committee at Royal Holloway, University of London and conformed to the Declaration of Helsinki; informed consent obtained. Now stated explicitly in the manuscript (Participants section) — the institution is named (no longer a "XXXX" placeholder). Metacheck ethics check: green. Cover letter notes the original 2011 approval email is no longer available (application retained). |
| Author contributions (CRediT) | ⚠️ BEFORE | Only in the cover letter (single author; "order of authorship is not applicable"). No CRediT/contribution statement in the manuscript body. Add to the manuscript. |
| Conflicts of interest | ⚠️ BEFORE | Only in the cover letter ("The author declares no conflicts of interest"). No COI statement in the manuscript (ChetaMeck flagged correctly). Add to the manuscript. |
| Funding transparency | ⚠️ BEFORE | Only in the cover letter ("unfunded undergraduate research project"). No funding statement in the manuscript (ChetaMeck flagged correctly). Add to the manuscript. |
| AI use statement | ⚠️ BEFORE | Only in the cover letter (ChatGPT GPT-6 used for manuscript revision and to generate Figure 1; appropriately qualified). No AI-use statement in the manuscript. Add to the manuscript. |

## 3. Study registration & reproducibility

| Item | Status | Notes |
|---|---|---|
| Study registration | ✅ Met (transparent) | Not preregistered (data collected 2011–2012, before preregistration became established). Clearly disclosed. No preregistration link (correctly, none exists). |
| Study protocol | ✅ Met | Design, stimuli (curtained tables, 67×67×63 cm teddy bear, female assistant), procedure (practice + test trials, delay escalation 3→5→8→10 s) and scoring are described in detail. |
| Analysis plan | ✅ Met (not preregistered) | Analyses enumerated: non-parametric delay comparisons, failure-type McNemar tests, AQS correlation matrix (Table 2), Fisher's exact direction comparison. No prospective plan. |
| Materials transparency | ✅ Met | Materials described; the adapted 31-item AQS questionnaire is provided in full in the Appendix (themes + reverse-scored items). |
| Data transparency | ⚠️ BEFORE (key) | **Participant-level data are NOT available** — parental consent for public data sharing was not obtained. The author is transparent (in the cover letter; the manuscript body has no data-availability statement), but the results cannot be independently verified. This is the central limitation for R2. |
| Analytic code transparency | ⚠️ BEFORE (key) | **No analysis code** (all analyses in SPSS). Cannot be independently checked. |
| Data repository standards | ➖ N/A | No data/code repository exists (data not shared, no code). No OSF/Dataverse/Zenodo deposit. |

## 4. Manuscript contents & technical checks (metacheck / ChetaMeck)

| Item | Status | Notes |
|---|---|---|
| References | ✅ Met (formatting) | 40 references; all DOIs verified against CrossRef and correct. Minor: 8 have a malformed DOI prefix (`https://doi.org/https://doi.org/...` for 7; Diamond 1985 has `https://doi.org/DOI: 10.2307/1130099`). ChetaMeck "30 not cited / 12 orphan" is a GROBID parsing artifact. |
| Statistical reporting | ⚠️ BEFORE | **Table 2 correlation p-values appear one-tailed** (each ≈ half the two-tailed value, df = 20; e.g. Sociability r = .31 reported as p = .080, two-tailed p = .160), though the Table 2 note states "two-tailed". Direction not stated. Other reported statistics are internally consistent (Wilcoxon Z = 2.34 → p = .019, r = .55; McNemar person exact p = .004, φ = .59; Fisher's exact p < .001, OR = 33.8). StatCheck: no t/F tests (non-parametric). |
| Effect size reporting | ✅ Met | r = .55, φ = .59, r ≈ .79 (original study), correlation coefficients. Means/SDs plus medians/IQRs (added per reviewer feedback). |
| URL integrity | ⚠️ BEFORE | **Preprint DOI in the cover letter (10.5281/zenodo.24321381) does not resolve (HTTP 404); no matching Zenodo record.** Manuscript body contains no URLs. Reference DOIs resolve. |
| Retractions | ✅ Met | None found (no retraction warnings). |
| OSF / repository links | ➖ N/A | No OSF or data/code repository links. |
| Supplementary materials | ✅ Met | Appendix provides the full adapted AQS questionnaire. No data/code supplement (none available). Figures 1–2 in text. |
| Manuscript text quality | ⚠️ BEFORE | A duplicated/misplaced citation block opens the Participants section (stray "(Bell, 1970; … Slaughter & Boh, 2001)" before "Twenty-four 1-year-old infants…"), and the demographics sentence reads "The sample was73% White-British" (missing space) and "At least one parent with a university degree in 64% of families" (ungrammatical). |

## 5. Supplementary materials & publication transparency

| Item | Status | Notes |
|---|---|---|
| Open access (preprint) | ⚠️ BEFORE | Cover letter cites a Zenodo preprint (10.5281/zenodo.24321381) that does not resolve. Submitted to the open-access R2 journal (CC BY 4.0 on acceptance). |
| Peer review transparency | ➖ N/A | Review-report publication decided at outcome. (Prior Infancy reviews could not be read — `Infancy reviews.pdf` is 0 bytes.) |
| Plagiarism check | ✅ Met (0.0%) | Automated text-overlap check: 0.0% overlap across 0 sources; effectively no plagiarised passages (green). Editorial Board's own Grammarly screening not run. |
| Social impact & responsibility | ✅ Met | The manuscript now includes a "Social Impact and Responsibility" section and a Lay Summary, consistent with the cover-letter statement. |
| Problematic Paper Screener | ➖ NOT CHECKED | Not run (no tool access). |
| PubPeer author screening | ➖ NOT CHECKED | Not performed. No PubPeer comments on cited refs. |

## 6. AI-led reproducibility assessment (ReproAI / ReproCrowd)

The **ReproAI** assessment was performed against the submitted package (`ReproAI\R2 Shinskey`, engine opencode/DeepSeek-V4-Flash, rules REPRO_STANDARDS.md, audit 2026-11-19), re-run on the tracked-changes DOCX. Full report: `ReproAI check/REPROAI_REPORT.html` in this folder.

**Bottom line:** **NOT independently reproducible.** No participant-level data (parental consent for public data sharing was not obtained) and no analysis code (SPSS), so the study's central results cannot be recomputed. **0 P0 / 2 P1 / 2 P2 / 3 P3.**

Findings:
- **P1** SHK-001: no participant-level data — results cannot be independently reproduced.
- **P1** SHK-002: no analysis code — analytic reproducibility cannot be verified.
- **P2** SHK-003: Table 2 correlation p-values appear **one-tailed** (each ≈ half the two-tailed value), despite the Table 2 note stating "two-tailed"; affects the "marginally significant" framing of r = .31, p = .080.
- **P2** SHK-004: power analysis is retrospective (disclosed) and incomplete (no alpha level, no effect-size metric).
- **P3** SHK-005: preprint DOI 10.5281/zenodo.24321381 broken (404) — cited in the cover letter only.
- **P3** SHK-006: 8 reference DOIs have a malformed DOI prefix.
- **P3** SHK-008: misplaced/duplicated citation block at the start of the Participants section (plus minor "was73%" copy-edit).
- ~~P3 SHK-007~~ (no longer applies): the manuscript now includes the "Social Impact & Responsibility" section and the Lay Summary.

**Verified (static):** internal consistency of every reported statistic (Wilcoxon, McNemar, Fisher's exact, sign test, effect sizes); correctness of all 40 reference DOIs against CrossRef; replication classification and the comparison with the original study.

> Note: the ReproCrowd certification bundle (myst.yml / pixi / Snakefile / notebooks / certificate) was **NOT** produced. The ReproAI report above is provided instead of a ReproCrowd certificate. No data/code package was available to certify.

---

## 7. What I did NOT check (please treat accordingly)

- The Editorial Board's **plagiarism** screening (e.g. Grammarly). An automated text-overlap check WAS run (0.0% overlap) — see section 5.
- **Problematic Paper Screener** run.
- **PubPeer author screening**.
- **The actual data and code** — neither is available. No independent re-analysis of the reported results was possible; only the internal consistency of the reported statistics was verified.
- **The original study's (Slaughter & Boh, 2001) individual-level data** — not available; the Fisher's exact direction comparison was checked as a 2×2 table on the reported counts only.
- **The Infancy reviews** — `Infancy reviews.pdf` is 0 bytes (empty/corrupt), so the prior-review context was not available.
- **The manuscript's reported means/SDs and the AQS correlations** — these cannot be recomputed without the participant-level data (only the internal consistency of the p-values was checked).

---

## 8. Desk-stage signal

**BORDERLINE_SCOPE_OR_TRANSPARENCY.**

The submission is a genuine, well-reasoned conceptual replication that is within R2's remit, and the author is transparent about the provenance (an undergraduate project from 2011–2012, retrospectively framed as a replication), the retrospective power analysis, the non-preregistration, and the AI-use. The DOCX version resolves the earlier completeness concerns (Lay Summary, Social Impact & Responsibility section, named institution) but introduces a minor manuscript-quality issue (a stray/misplaced citation block in the Participants section). However, the **participant-level data and analysis code are not available**, so the results cannot be independently verified — a central concern for a reproducibility-focused journal.

Recommended path: **Option A (send back to the author)** to address the addressable points (add the declaration sections to the manuscript, fix/correct the preprint DOI, clarify the one-tailed correlation p-values, complete the power-analysis reporting, fix the reference DOI formatting, and remove the stray citation block / copy-edit the demographics line). In parallel, the handling editor should weigh whether the no-data/no-code constraint is acceptable for R2 given that the results cannot be independently verified; if it is, proceed to review with the data-unavailability limitation as explicit reviewer context. If the journal requires verifiable data/code for replications, this would be a desk-reject candidate.
