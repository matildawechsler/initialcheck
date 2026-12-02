# Initial Editorial Assessment: Volmer, Göritz, Baranzew, Illies & Müller (2026)

**Submission:** *Replication of Comparative Framing in the Workplace: Who Is Seen as Liable for Gender Inequality?* (StaRT template, file `…_20261101.docx`)
**Journal:** *Replication Research* (R2) · **Assessment date:** 2026-11-02
**Assessor:** Claude (AI-assisted editorial screen), prompted by L. Röseler.
**Engines:** metacheck remote server v0.4.2.2, ChetaMeck v0.6.3, plagcheck v0.2.0 (GROBID 0.9.1 via HF server), OSF API v2, Crossref/OpenAlex/DataCite, Python/R recomputation.
**Environment note:** the DOCX was converted to PDF via Word for GROBID.

---

## 1. What the manuscript does

- **Type:** close replication of Bruckmüller & Braun (2020, *J. Language and Social Psychology* 39(4), 457–475) using the German online panel WiSoPanel, English materials, N = 505 after excluding 745 of 1250 cases (1250 − 52 − 404 − 30 − 10 − 21 − 210 − 11 − 7 = 505, arithmetic checked). Based on a master's thesis (A.-M. Müller).
- **Result per authors:** original focus effects on explanations and own intervention suggestions not replicated; an effect of description focus on *support for given interventions* appears in exploratory sum-score DVs.
- **Fit with R2 scope:** within scope.

## 2. Administrative completeness

| Item | Status | Notes |
|---|---|---|
| Ethics | Met | Bamberg, 4 Feb 2023, dossier 2023-01/03; letter in the folder matches. Metadata oddities (PDF created 3 Feb; 4 Feb 2023 is a Saturday) are minor. |
| Contributions | Met (partly) | Free-text roles; "Müler" vs "Müller". |
| COI / Funding | Met | "No conflict of interest" / "No funding". |
| AI-use statement | **Missing** | Add. |
| Social Impact & Responsibility | **Missing** | Only "Practical Relevance". |
| Lay summary, data/code sections (3.4–3.7), FAIR statement | **Missing** | Template sections not filled. |

## 3. Data and code

**No data and no code are shared**: no link, no availability statement. The registration `osf.io/ajrnm` is public but contains no files and no code (API: storage empty, no components). Searches of Zenodo, GitHub, OSF and Crossref found nothing. The original paper was not accessible (HTTP 403), so original-study numbers are unverified.

## 4. Preregistration vs. reported study

Full detail: `Prereg_Comparison.md`. Summary:

- **Registered:** yes, public OSF registration `osf.io/ajrnm` (Replication Recipe form), **2023-02-12**, after ethics approval (4 Feb 2023) and before the stated data collection ("March 2023", authors' statement only).
- **Link error:** the Method section and Table 1 cite `osf.io/3xab8`, the **private** source project (API 401/404). Only `ajrnm` is public.
- **What was registered:** H2, H3a, H3b; N ≥ 100 (power field empty); three exclusion rules (language level, failed control checks, missing gender); "same analysis as the original" (robust trimmed-mean ANOVAs). The omission of the original metaphor hypothesis is therefore registered, but the manuscript's reason ("results were homogeneous") cannot be checked.
- **Not registered / not flagged as deviations:**
  - parametric Type III ANOVAs instead of the original robust analysis (mentioned in the Method, never called a deviation);
  - 6 of 8 exclusion categories (311 of 745 cases): <3 years' experience (52), age/experience plausibility (10), duration −1 (21), "fraud" (210, never defined), diverse gender (11), non-responses (7);
  - exploratory factor analysis and two new sum-score DVs;
  - one-tailed testing (Table 1) was neither registered nor used for the F tests.
- **Consequence:** the only significant focus effects (F = 8.31, p = .004; F = 6.19, p = .013) come from exploratory DVs; the registered relative-support DV is null (p = .453). The Abstract's "effects on different types of interventions" overstates this.
- **Undocumented analyses in the Discussion:** reanalysis of the original studies, "one-fifth mentioned quotas", reactance reading of men's open answers: no method, table or numbers.
- **No "Deviations from the preregistration" section.**

## 5. Technical checks

| Check | Result |
|---|---|
| metacheck server | statcheck no errors; 2 imprecise p-values; 11 non-significant p-values to interpret; effect sizes reported; ethics statement present |
| ChetaMeck | 25 p-values; 5 statcheck flags (mostly sentence-parsing artefacts); 42 references; "no funding statement" is a false positive; GROBID mis-assigned the template DOI to the manuscript |
| Plagiarism | 0.9% overlap, 18 sources, all outside the reference list (SPSS textbook boilerplate); 120 of 519 phrases searched online; **master's thesis not compared** |
| URLs | OSF `ajrnm`, `zvktc`, DOI links resolve; `3xab8` private; Cranfield URL dead; science.org 403 (bot block) |
| References | `References_Verification_claude.md`: 42 entries, none fabricated; 30 OK, 9 minor, 3 need correction (Dietze & Craig: issue not article number; Hegewisch: cite IWPR fact sheet; Vinnicombe & Tessaro: dead Cranfield URL). Template reference (Röseler et al., StaRT) not in the list. "Check claim" flags: Miron et al. 2006 (collective-guilt study cited for attention-check wording), Kahneman & Tversky 1979, Barsalou 2008, Chambers & Windschitl, Lowery. |

## 6. Reproducibility (ReproAI, claude)

**NOT ASSESSABLE: no data or code.** Nothing was reproduced from raw data. Instead an internal-consistency audit (`ReproAI_Volmer_NoData/REPROAI_REPORT.html`): 276 values recomputed from the printed Appendix tables, **249 match, 7 discrepant, 20 informational**. All five 2×2 ANOVAs rebuild from cell n/M/SD (Python/SciPy and R). Findings: 1 P0 (no data/code), 2 P1, 6 P2, 1 P3.

- "Item difficulty index" = M/3 × 100 (10/10 items), which is not a difficulty index and gives −0.40 for Gender Quotas.
- §4.2 "no trend in the predicted direction" vs +.065 and +.061 in Tables A.11/A.31.
- Statement counts: 939 (text) vs 938 (A.5); Table A.6 valid Ns sum to 725; A.7 819 vs 821.
- Exploratory simple effects (Tables A.33/A.35): the focus effect sits in men (p ≈ .006–.007), not in women; not reported.
- Hygiene: hypothesis numbering (original H1/H2/H3 vs "Hypothesis 2/2a/2b"), "Table 2" cited for loadings in Table 3, extra unlabeled column in Table 2, "RStudio 4.6.1" vs SPSS-style output, "March 2023" vs "2022/2023".

The four failure modes from `REPRO_STANDARDS.md` §2–§3: raw→clean swap, wrong model quantity and stale artifacts **cannot be assessed without data/code**; non-reproduced values each carry a method note in the report.

## 7. What I did NOT check

- The Editorial Board's own plagiarism screening (Grammarly); the thesis overlap.
- Problematic Paper Screener; PubPeer author screening.
- ReproCrowd certification bundle.
- **Anything from raw data** (none available): coded statements, inter-rater kappas, KMO/Bartlett, factor loadings beyond rounding, the "fraud" classification, raw timestamps.
- **Original-study numbers** (original paper inaccessible); the quoted Bruckmüller & Braun passage was verified in the abstract only.
- Content of the private project `3xab8`.
- Figure pixel content (Figure 1 matches Table A.35).
- Whether the cited works support every sentence they are cited for (done for empirical claims only; see flags).

## 8. Desk-stage signal

**WITHIN_SCOPE_BUT_SEND_BACK_FOR_DATA_AND_CODE.** Without data and code R2 cannot proceed to review; the preregistration description also needs substantial correction. Recommended: send back (Option A in `Email_to_authors.txt`); if you prefer to assign an AE now, use Option B.
