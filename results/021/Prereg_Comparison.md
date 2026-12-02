# Preregistration vs. reported study: Volmer, Göritz, Baranzew, Illies & Müller

*Replication of Comparative Framing in the Workplace: Who Is Seen as Liable for Gender Inequality?* (replication of Bruckmüller & Braun, 2020).
Runbook Step 4 (`CHECK_RUNBOOK.md`). Check run 2026-11-02 by Claude (coding agent), prompted by the editorial office. Sources: OSF API v2 (public, unauthenticated), the manuscript text/DOCX/PDF, the Bamberg ethics letter. Nothing in the authors' files was edited.

## 0. Bottom line

| Question | Answer |
|---|---|
| Was the study preregistered? | **Yes, but minimally.** Public OSF registration `osf.io/ajrnm` (Replication Recipe template), registered **2023-02-12 10:47 UTC**, embargo ended 2023-02-25. It precedes the stated data collection (March 2023). |
| Which link is the preregistration? | `ajrnm` is the registration. `osf.io/3xab8`, which the Method section and Table 1 cite as "the preregistration", is the **private source project** the registration was made from (`registered_from = 3xab8`; API: `/registrations/3xab8/` = 404, `/nodes/3xab8/` = 401 private). The manuscript is inconsistent (Method + Table 1 row "Preregistration" cite 3xab8; the §2.5 table and the citation row cite ajrnm). Readers following 3xab8 hit a login wall. |
| What exactly was registered? | Hypotheses (H2, H3a, H3b of the original), a sample size of "N≥100", three exclusion criteria (language level, failed control questions, missing gender), "We will use the same analysis as the original study." No design details, no DV construction, no coding plan, no tails/alpha, no factor-analytic plan, no files, no materials. |
| Is the "preregistered close replication" description accurate? | **Partly.** True as to hypotheses, population switch (Germany/English test) and the three exclusion rules. **Overstated** as to "paralleling the … analytical approach" and Table 1's "higher confirmatory status": the registered analysis ("same as the original" = robust 20%-trimmed-mean ANOVA, one-sample tests) was **not** the analysis run (parametric Type III ANOVA), and the only significant focus effects come from unregistered post hoc DVs. |
| Is there a "Deviations from the preregistration" section? | **No.** `grep -i deviat` finds only the word "deviation" in unrelated theory text; no section 3.x/Method heading on deviations. Some deviations are disclosed in passing (parametric ANOVA in Method; EFA/sum scores in Results; the exclusions as "Selection Criteria"), none labelled as deviations from the registration, and several are not disclosed. |

## 1. Registration facts (API snapshot in `ReproAI_Volmer_NoData/osf_snapshot/`)

* Title: "Replication of Comparative Framing in the Workplace (Bruckmüller & Braun, 2020)"; contributor: Anna Maria Müller (admin; also listed under J. Volmer's profile). `has_data/has_analytic_code/has_materials = false`; OSF storage empty; no linked nodes; no components. Wiki `home` = abstract only (1,553 bytes).
* Registration form (`registered_meta`, 28 items). Content that matters:
  * item1: H2 explanations, H3a own interventions, H3b support for given interventions (all "women-focused > men-focused, relative"). **No metaphor hypothesis (original H1) in the registration.**
  * item2: "The effects (H2 & H3a) haven't been replicated so far and parts of the analyses showed heterogenous results (H3b)."
  * item5: original ns "H2) Study 1 n=206, Study 2 n=452; H3a) Study 1 n=228; Study 2 n=462". item3: original d's (H2 .46/.18; H3a .31/.16). item4 (power/effect-size justification): **empty**.
  * item15 (sample size): "N≥100". item24: "Differences in participant population (Germany vs. UK)". item25: "Brief English Test to ensure language skills".
  * item26 (exclusions): "without required language level; failed control questions; missing indication of gender (important control variable)".
  * item27 (analysis): "We will use the same analysis as the original study." item28 (success criterion): "Replicating the effects postulated by H2 & H3a" (H3b not part of the success criterion).
* Original study 2 registration `osf.io/zvktc` (registered 2016-10-26): registration form only says "No, data collection has not begun"; wiki is a short study description. So the original's own "one-tailed for preregistered directional hypotheses" cannot be verified from the registration.
* Ethics: letter in the Volmer folder (University of Bamberg Ethikrat, "Antrag 2023-01/03", dated **04.02.2023**, German + English page, title "Replication of Comparative Framing in the Workplace"). Manuscript Ethical Statement: approved February 4th, 2023, dossier 2023-01/03 → **matches** date, committee and number. The letter names only the title (no sample, panel, English pretest or data-handling description), so it cannot confirm that the protocol as run (e.g., English-language materials for German panelists, 1,250 recruited) was what was approved. Minor oddities for the file: 4 Feb 2023 was a Saturday; the PDF metadata creation date is 2023-02-03 16:33; the PDF text layer also contains the string "den 30.01.2021" at the same position as the visible date (not rendered; looks like template residue). Not an inconsistency with the manuscript, worth a one-line confirmation only if the office wants it.
* Timeline: ethics 2023-02-04 → registration 2023-02-12 (embargoed to 02-25) → data collection "March 2023" (§4.2; Table 1 says "2022/2023", an internal inconsistency). No raw-data timestamps are available, so "registered before data collection" rests on the authors' statement only.

## 2. Item-by-item comparison

Legend: **P** = preregistered as stated; **P(part)** = partly; **PH** = post hoc / not in the registration; **R?** = disclosed as a deviation by the authors? (Y / part / N).

| # | Element | Registration (ajrnm) | Reported study (manuscript) | Status | Reported as deviation? | Judgement |
|---|---|---|---|---|---|---|
| 1 | Hypotheses | H2, H3a, H3b (original numbering) | H1, H2a, H2b (renumbered in §1.2) | **P** | Y (renumbering stated) | Faithful. Method section still uses the original numbers ("To test Hypothesis 2 …", "Hypothesis 3a") inside sections headed H1/H2a: confusing. |
| 2 | Original H1 (metaphors) omitted | Not in the registration (only "hypotheses 2, 3a and 3b") | Omitted "because the results were homogeneous and aligned with intuitive expectations" | **P** (omission) | Y | The omission was registered; the stated *reason* appears nowhere in the registration and is not checkable (no metaphor data). The registration (item2) instead speaks of "heterogenous results (H3b)". Design consequence (2 of 5 original conditions; no metaphor factor) is disclosed in Table 1 and §4.2. |
| 3 | Design | Not described (item6-14 only "online", "UK", "various backgrounds") | 2 (focus) × 2 (participant gender) between-subjects; random assignment | **P(part)** | Y (Table 1) | Gender as a second factor is implied by the original, not registered. |
| 4 | Sample size / stopping | "N≥100"; power justification empty; original n's 206-462 listed | Target "based on the original studies' sample size" (§2.4); 1,250 recruited, **505** analysed | **P(part)** | N | N≥100 is met trivially; §2.4 is not what was registered (no power analysis, no target N). 1,250 recruited / stopping rule unregistered. Final N is as large as original Study 2 (495). |
| 5 | Exclusion: English proficiency | "without required language level"; Brief English test | 15-item pretest, ≥11 correct ("C2"); **404** excluded | **P(part)** | N | Principle registered; test, cut-off (11/15) and level (C2) not. Per Materials the test gated survey entry, so 404 are screen-outs rather than data exclusions. |
| 6 | Exclusion: failed control questions | "failed control questions" | >1 of 3 failed; **30** excluded | **P(part)** | N | Threshold not registered; matches the original's rule (≥2 of 3 passed). |
| 7 | Exclusion: missing gender | "missing indication of gender" | not reported (0?); instead **11 "diverse"** excluded | **P(part)** / **PH** for diverse | Y (stated as "small sample size") | Excluding the 11 'diverse' respondents is a new, post hoc rule; the registered rule (missing gender) has no count. |
| 8 | Exclusion: <3 years professional experience | not registered | **52** excluded | **PH** | N (listed under "Selection Criteria") | Copied from the original's Maximiles rule; not registered. |
| 9 | Exclusion: age minus experience <15 (plausibility) | not registered | **10** | **PH** | N | |
| 10 | Exclusion: duration = -1 | not registered | **21** | **PH** | N | Data-artefact rule, unregistered. |
| 11 | Exclusion: "fraud" | not registered | **210** (16.8% of recruits; 42% of the final N) | **PH** | N | **Criteria are not described anywhere** in the manuscript. Largest post hoc exclusion; no sensitivity analysis. |
| 12 | Exclusion: non-responses in the text summary | not registered (original had an analogous "had not read the stimulus" rule) | **7** | **PH** | N | |
| 13 | Further analysis-level attrition | not registered | 25 (explanations) and 29 (interventions) of 505 have no codable statements (Table A.4) | **PH** | N | Not part of the flow; reason not given. Also "do nothing" participants were **not** excluded from the intervention analysis although the original excluded them (n=46 / 81); disclosed only in the Table 1 justification column. |
| 14 | Test statistics: parametric vs robust | "same analysis as the original" (= robust 2×2×2 ANOVA, 20% trimmed means, WRS2 t3way + one-sample t) | Parametric Type III 2×2 ANOVA "despite" non-normality and heteroskedasticity (no test statistics reported for either) | **Deviation** | Y, in Method ("Unlike the original…") and §4.2 | The main analytical deviation is disclosed but never labelled as a deviation from the registration, and §Method simultaneously claims to parallel the "analytical approach". No robust (WRS2) sensitivity analysis, which the registration implied would be the primary analysis. |
| 15 | One- vs two-tailed | not registered | Table 1: "One-tailed for directional hypotheses". Results: F tests and one-sample tests reported two-sided; the one-sample tables carry one-sided CIs (A.9, A.14) but a two-sided CI in A.29 | **PH** / inconsistent | N | The tail claim in Table 1 is not what the analyses show. Conclusions would not change (H1 one-tailed p ≈ .16). |
| 16 | Alpha / multiplicity | not registered | alpha never stated; no correction; 15 ANOVA tests + 3 one-sample tests across 5 DVs | **PH** | N | The two "significant" focus effects (p = .004, .013) are among the unregistered DVs. |
| 17 | Coding procedure / number of coders | not registered | 1 splitter + 2 blind coders; discrepancies "discussed and resolved"; analyses use "Coder 1" | **PH** | N | Coder labels are inconsistent (Appendix C: coders 2 and 3 code; Table A.6 "Coder 1_Coder 2"; text "Coder 1"). Kappas .95-1.00 reported; whether these are pre- or post-resolution is not stated. |
| 18 | DV construction (difference/proportion scores) | not registered ("same as original") | Proportion scores; difference score women minus men (H1), women minus system (H2a), women-items minus organisation-items (H2b) | **P(part)** (via "same as original") | Y ("Following Bruckmüller and Braun") | Reasonable reading of "same analysis". |
| 19 | One-sample tests vs zero | not registered | Reported for all three difference scores | **PH** (implied by "same analysis") | N | Labelled as the first analysis step, not as exploratory. |
| 20 | Support-for-interventions scale: three-factor expectation and handling | not registered | EFA (ML, varimax) → two factors (eigenvalue > 1), scree = one factor; α computed; **two new DVs** (mean of 8 women+organisation items "Sum_Int_women_org"; mean of all 10 "Total_Int_Scale") | **PH / exploratory** | Partly (Results: "To address this inconclusive factor structure, we analyzed …") | Not labelled exploratory. These two DVs yield the only significant focus effects (F(1,501) = 8.31 and 6.19). The registered H2b DV (relative support, women vs organisation items) is null (F = 0.56, p = .453). |
| 21 | Headline claim | H3b/H2b registered as relative support | Abstract: "we found effects on support for interventions, indicating that women-focused descriptions increase support for different types of interventions"; General Discussion: "led to greater overall support" | exploratory | N | Overstated: the effect is on an unregistered overall/mean-level DV, not on "different types" (the type-contrast DV is null; the authors themselves say they "cannot determine which specific measures participants supported"). Exploratory recomputation from Table A.33/A.35: the effect is carried by male participants (simple focus effect among men t(501) ≈ 2.7, p ≈ .006-.007; among women p = .22 / .49), a pattern not tested or reported as such. |
| 22 | Materials | "All materials … are available … in the preregistration" (§Method) | Appendix B (full items, German-language coding notes in Appendix C) | **Statement inaccurate** | N | The registration contains no files and no materials (storage empty, wiki = abstract). Materials exist only in the manuscript appendix. |
| 23 | Further analyses described in the Discussion | none | (a) "Reanalyses of the original studies" showing the Hypothesis-2a effect would not be significant without metaphor conditions; (b) "almost one-fifth" of participants mentioned a quota; (c) male open responses "appeared consistent with" reactance | **PH** | N | None of these has a Methods description, table or number in the Results/Appendix: (a)-(c) are unverifiable and unregistered. |
| 24 | Data collection date | not given | "March 2023" (§4.2); Table 1 "2022/2023" | n/a | n/a | After registration and after ethics approval; inconsistent labels. |

## 3. Counts

* Exclusion categories listed in the manuscript: **8**, totalling 745 (59.6% of 1,250). Preregistered in principle: language level (404), control questions (30) = **2 categories, 434 cases**; missing gender is registered but yields no reported count; the 11 "diverse" cases are a post hoc substitute. Post hoc: <3 y experience (52), plausibility (10), duration -1 (21), fraud (210), diverse gender (11), non-response (7) = **6 categories, 311 cases**.
* Preregistered hypotheses tested: 3 of 3 (renumbered); omitted: original H1 (metaphors) - registered as omitted.
* Registered analysis implemented as registered: none of the inferential tests (parametric instead of robust ANOVA). One-sample tests and difference-score DVs: implied by "same as original".
* Exploratory/unregistered analyses actually run: EFA + reliability, two new sum/mean DVs and their ANOVAs, original-study reanalysis (not documented), qualitative reactance reading (not documented).

## 4. Accuracy of the authors' own statements

| Statement | Verdict |
|---|---|
| "We conducted a preregistered, close replication" | Accurate as to registration; "close" is qualified by the German/English-test and parametric-analysis departures (disclosed). |
| "paralleling the procedure, design, materials, and analytical approach" | **Inaccurate for the analytical approach** (parametric vs registered "same as original"; different exclusions; extra DVs). |
| "(for preregistration, see https://osf.io/3xab8/)" | **Not accessible**: private project; the public registration is osf.io/ajrnm. |
| Table 1: "Preregistered (osf.io/3xab8) … higher confirmatory status than Study 1" | Link wrong (see above); confirmatory status overstated given a 5-line registration that leaves analysis, exclusions beyond three, tails and DV construction open. |
| "We based our target sample size on the original studies' sample size" (§2.4) | Not in the registration (N≥100; empty power field). |
| Table 1: "One-tailed for directional hypotheses" | Not preregistered; not what the reported F/p values are. |
| "All materials … in the preregistration" | **Inaccurate** (registration has no files). |
| "We omitted Hypothesis 1 … because the results were homogeneous" | Omission was registered; reason unverifiable. |
| Ethical statement (4 Feb 2023, 2023-01/03, Univ. Bamberg) | **Matches** the letter. |
| No "we did not deviate" claim is made, but also no deviation section. | Should be added. |

## 5. Not checked / limits

No data, code, analysis script, raw-data timestamps or private project `3xab8` content were available, so the Step-4 comparison against the shipped analysis script was impossible (code-level choices such as `variance.equal`, SS type implementation, outlier handling cannot be audited; the manuscript states Type III SS). The original paper (SAGE, CC-BY-NC) returned HTTP 403 to automated fetches, so all numbers attributed to Bruckmüller & Braun come only from the submission's Table 1/§3.2 and the registration; they are **unverified**. Whether 3xab8 contains additional registered detail cannot be established (a private project's content is not the frozen registration anyway). Software: manuscript says "RStudio (Version 4.6.1)" (4.6.1 is an R version) while the appendix tables carry SPSS-style German labels ("Konstanter Term") and R-style output ("Residuals", "inf"); the toolchain is undocumented.

Reproducibility recomputations from the reported statistics are in `ReproAI_Volmer_NoData/REPROAI_REPORT.html`.
