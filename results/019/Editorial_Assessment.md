# Initial Editorial Assessment (revision): van der Wel, Azaad, Hemmer & Michael (2026)

**Submission:** *No evidence that positive outcomes elicit a stronger sense of agency once correcting for publication bias: a commentary on, and re-analysis of, Mariano et al. (2025)* (#10441; preprint `osf.io/preprints/psyarxiv/wkcgf_v7`, v7, 2026-10-25)
**Journal:** *Replication Research* (R2) · **Assessment date:** 2026-11-09
**Assessor:** Claude Code (claude-sonnet-5-5), prompted by L. Röseler. All checks below were run by this assessor (the earlier partial DeepSeek pass was discarded and redone).
**Engines:** metacheck remote server v0.4.3.23, ChetaMeck, plagcheck (GROBID via HF server), OSF API v2, Crossref, live R 4.6.1 (metafor 5.0.1, clubSandwich 0.7.0, RoBMA 4.0.0, JAGS 4.3.2).
**What this is:** the second pass. The first Initial Editorial Assessment (Zenodo 18229852) and the editor's message of 2026-10-16 asked for specific changes; the authors replied point by point. Section 1 checks each of those replies against the v7 PDF and the OSF package (`osf.io/ubc3e`, last modified 2026-10-16).

---

## 1. Point-by-point check of the authors' replies

Legend: **MET** / **PARTLY** / **NOT MET**.

### R2 requirements

| # | Request | Authors' reply | Verdict and evidence |
|---|---|---|---|
| 1 | Explain temporal compression (TC), sense of agency (SoA), "positive outcomes" in one sentence each | "two introductory paragraphs" | **MET (small gaps).** SoA is defined (p. 4: "a feeling or sense that we are in control of our actions and their outcomes"), TC/intentional binding too (interval underestimation for voluntary vs. involuntary actions), valence is illustrated (reward vs. punishment). Gaps: "implicit" measure is never explained; the Social Impact statement (p. 2) uses SoA before it is defined; the discussion uses "TB effect" (p. 10, undefined; presumably "TC"). |
| 2 | Social Responsibility Statement should not read like a second abstract; consider relevance beyond theory, likely misreadings, limits to generalizability, vulnerable populations/clinical use | revised for real-world relevance (responsibility attribution) and one sentence on TC validity | **PARTLY.** It no longer repeats the abstract and now names a real-world link (reluctance to take responsibility for harm) and a limit (validity of implicit SoA measures). Still missing: likely misreadings (e.g. "no evidence" read as "evidence of no valence effect on agency"; the null refers to TC only), implications for vulnerable/clinical populations, and who might misuse the result. One short paragraph would meet the request. Editor's call whether to insist. |
| 3 | AI Use Statement (model, name, version) | added under "Re-analysis" | **PARTLY.** "We used GPT-5 and 6 (via OpenAI Codex) to partially generate plot code and to debug analysis code." Version/model strings are not precise ("GPT-5 and 6" is ambiguous, no exact model identifiers, no dates), and it is unclear whether AI was used for writing/editing. Please give exact model names/versions and state use for text (or "none"). The statement should also sit under its own heading. |
| 4 | Cite the references from Figure 2 (appendix allowed) | second list "Studies included in the meta-analysis" | **PARTLY.** The list exists (pp. 17-21), but 16 of its entries are duplicated verbatim in the main list (Beck, Borhani, Bu, Caspar ×2, Chiarella, Hari, Hayashida, Makwana, Moreton, Moretto, Muth, Takahata, Tanaka, Yoshie ×2); Several entries (e.g. Hayashida, Takahata) also break across pages. Figure 2 labels (e.g. "Barlas - Exp2 - Condition1 (2019)", "Yoshie (2017)") are not linked to entries, and the labels are illegible at page size. Suggest one reference list with asterisks for included studies, and a table (label, article, effect id) in a supplement. |
| 5a | "Neuroscience &amp; Biobehavioral Reviews" error | fixed | **MET.** Now "Neuroscience & Biobehavioral Reviews" in both entries. |
| 5b | Page-break formatting error in the corrigendum entry | "fixed the page break"; journal abbreviation is part of the corrigendum's *title* | **PARTLY.** Verified: the Crossref title of 10.1016/j.neubiorev.2026.106917 indeed contains "Neurosci. Biobehav. Rev., 179 (2025) 106443", so the authors are right and the editor's reading was mistaken. But the entry still splits across pp. 15/16 (title on p. 15, journal name on p. 16) and reads awkwardly. APA form: "Corrigendum to "Feeling in control…" [*Neuroscience & Biobehavioral Reviews*, *179*, 106443]. *Neuroscience & Biobehavioral Reviews*, *190*, 106917." Keep-together/typesetting item. |
| 5c | Sentence case for article titles | "standardised to sentence case" | **NOT MET (partly).** Still title case: Buehner & Humphreys (2009) "Causal Binding of Actions to Their Effects"; Carter et al. (2019) "Correcting for Bias in Psychology: A Comparison of Meta-Analytic Methods"; Takahata et al. (2012) "It's Not My Fault: Postdictive Modulation…" (twice); Yoshie & Haggard (2013) "Negative Emotional Outcomes Attenuate Sense of Agency over Voluntary Actions" (twice); Viechtbauer (2007) and (2010). "robust bayesian" in Bartoš et al. (2022) lacks the capital B. |
| 5d | Other reference problems found now | n/a | Pustejovsky (2016) is given as "(p. 0.7.0) [Data set]": the version string was written into the page slot, and an R package is not a data set (use "[R package]", version 0.7.0). Hayashida et al. title ends "…whether negative outcomes" (matches Crossref, but looks truncated; check against the publisher page). 35 of 37 DOIs resolved against Crossref and match title/journal/volume/pages (the two others, Buehner & Humphreys 2009 and Yoshie & Haggard 2017, are split by line breaks in the PDF text and were not machine-resolved; they were not checked individually); no fabricated entries found. |
| 6a | `recoding.csv` missing from the OSF | uploaded | **MET.** Present in `analyses.zip` (modified 2026-10-16); 64 rows (30 TRUE / 34 FALSE) aligned with `TC_Delta.xlsx` on the Conditions key (64/64). |
| 6b | Figure 2 standardized g values did not match gz | not addressed explicitly, implied by new files | **MET.** All 64 ΔTC and 64 g values printed in Figure 2 match the recomputed data (ΔTC within 0.06 ms, g within 0.006). The old values (Yu-Bo g = -1.16, Chiarella -0.59) are gone; "Yu-Bo" is now "Bu". |
| 6c | `Exp1_analysed_data.xlsx` missing | not redistributed (no licence), link in README | **PARTLY.** Acceptable in principle, link works (HTTP 200) and we reproduced the SD (45.00 ms). But the manuscript still does not cite or name this dataset (it only says "we downloaded and analysed the raw data"). Cite it in text. |

### Points expected in peer review

| # | Request | Authors' reply | Verdict and evidence |
|---|---|---|---|
| 7 | Full results for the imputed-SD exclusion (not a footnote) | "full results now in-text" | **PARTLY.** p. 7-8 now gives standardized gz = -.09, t, p and the RoBMA-PSMA numbers. Missing: k and number of articles (49 effects), CIs, tau/heterogeneity, and the **unstandardized** no-imputed result (-13.2 ms, p = .010; larger than with all studies) which the code produces but the text omits. One reporting error: df should be 18.0, not 17.8 (see ReproAI ADV-003). A single results table (all / no-imputed / valid-only × unstandardized / standardized / RoBMA) would settle this. |
| 8 | Justify RoBMA as the only bias-correction method (Carter & Schönbrodt) | added RoBMA-PSMA justification citing Carter et al. (2019) and Bartoš et al. (2023) | **PARTLY.** The new text cites Carter et al. for "individual methods do not consistently outperform one another", which is actually an argument for reporting several methods or a model-average; the chosen justification is that PSMA averages across methods and sits closer to RRR "gold standards" (Bartoš et al. 2023, written by the method's developers). That is a defensible rationale, but there is still no sensitivity analysis (PET-PEESE, 3PSM, p-uniform*) and no limitation sentence. Our informal check with the standardized SE as moderator (not reported by the authors) points the same way (intercept 0.139, p = .33). Request a sensitivity analysis or an explicit limitation. Also note the headline depends on the correction: the *unadjusted* standardized effect is significant (gz = -.07, p = .010). |
| 9 | OSF may go read-only; migration needed | will migrate to Zenodo if needed | **MET (acknowledged).** Suggest depositing the package on Zenodo now (DOI) since `analyses.qmd` and the README are already final. |
| 10a | Zhao et al. surprising in the Conclusion; mention earlier or compare systematically | clarified CI only | **NOT MET.** Zhao et al. (2025) still first appears in the last paragraph. |
| 10b | Stress that the *two-tailed* 95% CI crosses zero | done | **MET.** p. 11: "the two-tailed 95% CI for the estimate crosses zero [-0.01, 0.78]"; consistent with the one-sided p = .028 (two-sided p ≈ .056). |

## 2. New issues found in v7 (not raised before)

- **Tone/label:** the heading "Data integrity issues" (also in the abstract, "data integrity issues") suggests misconduct; the content is imputation and eligibility decisions in a meta-analysis. Suggest "Data issues" / "Eligibility and imputation issues". Consider whether Mariano et al. should be invited to respond (editor's call).
- **Calibration of the claim:** title and conclusion say "no evidence" / "likely no outcome valence effect on SoA", but (a) the evidence is BF01 = 4.9 (moderate evidence *against* an effect, not absence of evidence), (b) it rests on a model-averaged correction, and (c) the outcome variable is TC, whose validity the authors themselves question. The Discussion's "shows" should be "suggests"; the title could say "temporal compression".
- **Standardization argument:** dz (mean/SD of the paired difference) is itself design-dependent (trial numbers, correlation between conditions), and 15 of 64 effects share imputed SDs; the manuscript argues standardization is needed but does not discuss this limitation. A peer-review point.
- **Moreton illustration (p. 5-6):** 14.8 ms vs 280 ms are TCs for positive outcomes in Exp2 and Exp4 (verified); "around 18 times" is 18.9. Footnote 2 is wrong (Exp1/Exp2 are imputed, not Exp4): see ReproAI ADV-004.
- **Typos/housekeeping:** funding sentence "funded by research was funded by" (p. 1); "Robrecht van Wel" in CRediT; "280.ms"; "Hedge's"; "TB effect"; "the outcome valence on TC"; "Moretto" vs "Moreton" are easy to confuse in the text.
- **Reference list in-text consistency:** every in-text citation has a main-list entry; no orphan citations found by hand (the metacheck figure of 45 "uncited" is GROBID counting the second list).

## 3. Administrative completeness (form items)

| Item | Status | Notes |
|---|---|---|
| Ethics | N/A | Re-analysis of published data. |
| Contributions (CRediT) | Met | Name inconsistency ("van Wel"). |
| COI / Funding | Met | Statements present (typo in funding sentence). ChetaMeck "no COI statement" is a false positive. |
| AI Use Statement | Partly | See 1.3. |
| Social Impact & Responsibility | Partly | See 1.2. |
| Preregistration | N/A | Commentary/re-analysis; nothing preregistered. |
| Data and code | Met | Code on OSF; data are Mariano et al.'s public corrected data. |

## 4. Technical checks

| Check | Result |
|---|---|
| metacheck server v0.4.3.23 | StatCheck no errors; 5 exact p-values; 2 non-significant p-values to interpret (p = .20, p = .30: both interpreted as non-significant, consistent with the BFs); no power/marginal/ethics items. |
| ChetaMeck | 93 "references" / 48 cited / 45 not cited = GROBID counting the duplicate included-studies list; "no COI statement" false positive; ref_accuracy yellow (not an issue after our Crossref pass); no retractions/PubPeer. |
| Plagiarism | 0.7% overlap, 6 sources, none relevant (an unrelated CT paper). Green. Online-only (no local PDF folder; API email given). |
| URLs | osf.io/ubc3e, osf.io/t87md/files/cnk3r, wkcgf_v7, osf.io/byv5c/files/gd672, zenodo 18229852: all HTTP 200. |
| References | 35 of 37 DOIs resolved against Crossref (2 split by line breaks, not checked): metadata match; formatting issues in 1.5. |

## 5. Reproducibility (ReproAI, own live run)

Full report: `ReproAI check/REPROAI_REPORT.html`. **The revised re-analysis reproduces**: every statistic in the Results incl. all three RoBMA models (now runnable; JAGS 4.3.2) and all 64 Figure 2 values. Six of the seven round-1 findings are resolved. Remaining: **P2** the valid-only RoBMA (BF01 = 7.13) is not in the shipped `analyses.qmd`/`.html` (qmd unchanged since 2026-09-16); **P3** sign of the valid-only estimate (+0.009, not -0.009), df t(18.0) not t(17.8), footnote 2 (Exp1/Exp2 not Exp2/Exp4), Tanaka dataset uncited and opposite sign convention, random effects nested in 34 sub-article labels rather than 21 articles (conclusions robust to article-level clustering, RoBMA BF01 = 4.47).

The four failure modes (`REPRO_STANDARDS.md` §2-§3): (1) raw→clean mapping swap: no raw-to-clean pipeline shipped; `recoding.csv` verified by Conditions key and by explanation-vs-author consistency (no swap); (2) wrong quantity fed to model: not found (gz with its own variance_gz); (3) stale artifacts: partial, the valid-only RoBMA; (4) method note for each deviation: given.

## 6. What I did NOT check

- Editorial Board's plagiarism screening (Grammarly); Problematic Paper Screener; PubPeer author screening; ReproCrowd bundle.
- Whether `DeltaTC_SD` is the paired-difference SD for the 63 effects other than Tanaka & Kawabata Exp1; whether Mariano et al.'s corrected data match the 21 primary articles; the corrigendum and Mariano et al.'s scripts.
- A from-scratch Quarto render of `analyses.qmd` (chunks were run as R; shipped HTML compared).
- Pixel content of Figures 1-2 (values checked, not rank lines/funnel).
- Zhao et al. (2025) numbers (internally consistent, not recomputed).
- Appropriateness of RoBMA default priors; no alternative bias method was run formally (only an informal PET-type check).
- Whether each cited work supports the sentence it is cited for (only spot checks: Furukawa 2006, Moreton 2017, Zhao 2025 as characterised).
- The first-round assessment document itself (Zenodo 18229852) was not re-read; the editor's message was taken as the list of requests.
- Rendered typesetting/layout beyond reading the PDF (e.g. whether the page-break issue is a hard break or natural flow).

## 7. Desk-stage signal

**WITHIN_SCOPE_MINOR_REVISION_BEFORE_REVIEW.** No P0/P1; the revision addressed most requests and the analysis reproduces. Still open from the editor's own list: AI statement precision (3), references (4, 5b-d), Social Impact statement (2, optional), full results/table (7), RoBMA sensitivity or limitation (8), Zhao placement (10a). New: ADV-001 to ADV-006, tone/calibration. Recommendation: one short send-back (Option A) so that the points the authors were already asked to meet are finished, then assign. If you prefer to assign now, use Option B and let the AE carry the list.
