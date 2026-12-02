# Initial Editorial Assessment — de Leeuw et al. (2026)

**Submission:** *Visual search with many targets in mind: A successful replication of Drew, Boettcher, and Wolfe (2017)*
**Authors:** Joshua R. de Leeuw, John H. Long, Jr., Hana Colley, Asher Donnelly, Layla Fakki, Carmen Haley, John Jarolimek, Sydney Jones, Ellie Kogan, Gabriel Leonard, Mingyang Liao, Nicholas Misko, Esme Nix, Zoe North, Nidhi Pandruvada, Samip Paudel, Cassidy Schuchat, Hannah Tsukamoto, Kinsey Wang, Joselyn Xa-Chin & Aijia Zou (Vassar College, Cognitive Science Dept.)
**Journal:** *Replication Research* (R2)
**Submission ID:** 10441
**Assessment date:** 2026-10-29
**Assessor:** AI-assisted editorial screen (metacheck v0.4.1.8 local + metacheck v0.4.1.11 remote server + ChetaMeck v0.6.3 + plagiarism/text-overlap check v0.2.0 + ReproAI reproducibility check)

---

## 1. What the manuscript does (desk-stage classification)

- **Proposed article type:** Close replication (direct replication) of Drew, Boettcher, & Wolfe (2017), *Journal of Vision* 17(11):5.
- **One-sentence summary:** The authors directly replicated a hybrid (visual + memory) search eye-tracking experiment with a larger sample (N=38 vs original N=14) and report that the key pattern ("one visual search, many memory searches") reproduces.
- **Original study targeted:** Drew, Boettcher, & Wolfe (2017), *One visual search, many memory searches: An eye-tracking investigation of hybrid search*, JOV 17(11):5.
- **Fit with R2 scope:** CLEARLY_WITHIN_SCOPE_FOR_REVIEW. It is a close replication of a previously published study, is transparent, and adds methodological value (per-fixation dwell-time measure, larger sample, different equipment/population).

---

## 2. Administrative completeness (OJS)

| Item | Status | Notes |
|---|---|---|
| Ethical approval | ✅ Met | Methods: "approved (as exempt) by the Vassar College Institutional Review Board." No approval number (exempt). |
| Author contributions (CRediT) | ✅ Met | Full CRediT section, all 20 authors have roles. Broad "All authors" assignments; no ORCIDs. |
| Conflicts of interest | ✅ Met | "All authors declare that they have no conflicts of interest." |
| Funding transparency | ⚠️ Address before review | "Funding was provided through internal college funds for our laboratory class." No grant no./recipient. Recommend stating explicitly whether external funding exists. |
| AI use statement | ✅ Met (minor) | "We used an LLM (Claude Opus 5.5)…" model + purpose given; no explicit version number. |

## 3. Study registration & reproducibility

| Item | Status | Notes |
|---|---|---|
| Study registration | ✅ Met | OSF https://osf.io/b58mc/ public, registered **2026-02-09**, timestamped. Footnote discloses one participant run before final prereg (data not examined until after). |
| Study protocol | ✅ Met | Full procedure described; protocol materials on Zenodo/OSF. |
| Analysis plan | ✅ Met | Preregistered analysis plan; deviation from pre-registered cumulative-dwell measure disclosed. |
| Materials transparency | ✅ Met | Zenodo 23503684 + OSF; demo at jodeleeuw.github.io (verified live). |
| Data transparency | ✅ Met | 38 raw jsPsych JSON files (incl. Tobii samples) on Zenodo/OSF. |
| Analytic code transparency | ✅ Met (verified) | Code fully reproducible; see ReproAI findings (P2/P3): stale manuscript.qmd, README/folder mismatch, undocumented Quarto version. |
| Data repository standards | ✅ Met | Zenodo + OSF (DOI-assigning, FAIR). |

## 4. Manuscript contents & technical checks (metacheck / ChetaMeck)

| Item | Status | Notes |
|---|---|---|
| References | ✅ Met | 36 refs, all cited & all in-text cited. Tool flags are GROBID parsing artifacts (mangled author names); the metacheck module warns of high false-positive rate. |
| Statistical reporting | ✅ Met | StatCheck: no t/F errors. Exact P: no imprecise p-values (23 detected). No nonsignificant anomalies. |
| Effect size reporting | ✅ Met (tool false positive) | Generalized η²G + 90% bootstrap CIs reported for every ANOVA; η²G_O also given. metacheck's "6 tests missing effect sizes" is a false positive — the module does not recognise generalized η². |
| URL integrity | ✅ Met | All key URLs verified live (Zenodo, OSF, demo, preprint, stimuli). Tool URL flags were truncation artifacts. |
| Retractions | ✅ Met | None found (RetractionWatch). |
| OSF / repository links | ✅ Met | Public, open, not request-restricted. |

## 5. Supplementary materials & publication transparency

| Item | Status | Notes |
|---|---|---|
| Supplementary materials | ✅ Met (minor) | Data/code/experiment on Zenodo (DOI). Minor: submitted demo archive has "app.js.Download" (should be app.js). |
| Open access (preprint) | ✅ Met | DOI 10.31234/osf.io/erp9w_v1 resolves. |
| Peer review transparency | ➖ N/A | Review-report publication decided at outcome; nothing to check now. |
| Plagiarism check | ✅ Met (low overlap) | Automated text-overlap check (plagcheck v0.2.0) against 734 local library PDFs + open full texts (Europe PMC / OpenAlex): **1.0% overlap** across 43 sources, 1.0% from sources not in the reference list. No plagiarised passages. The Editorial Board's own Grammarly screening was not run. |
| Social impact & responsibility | ✅ Met | SIR Statement present and coherent. |
| Problematic Paper Screener | ➖ NOT CHECKED | Not run (no tool access). |
| PubPeer author screening | ➖ NOT CHECKED | Not performed. No PubPeer comments on cited refs. |

## 6. AI-led reproducibility check (ReproAI / ReproCrowd)

The **ReproAI** reproducibility check was performed against the author's OSF package (`ReproAI\R2 de Leeuw`, engine opencode/DeepSeek-V4-Flash, rules REPRO_STANDARDS.md, audit 2026-10-22). Full report: `ReproAI check/REPROAI_REPORT.html` in this folder.

**Bottom line:** 0 P0 / 0 P1 / 3 P2 / 3 P3. Every numeric claim reproduces **exactly** at printed precision from the shipped code and raw data, confirmed by a live run of the author's R/afex code and an independent Python reimplementation. The single-search/many-memory-search conclusion is fully supported.

Findings (all documentation/hygiene, no effect on the numbers):
- **P2** ADV-001: shipped `manuscript.qmd` is a stale/different version from the published PDF (author name "Klaus Misko" vs "Nicholas Misko"; data link differs).
- **P2** ADV-002: README reproduction instructions do not match the shipped folder layout.
- **P2** ADV-003: Quarto ≥ 1.9.36 requirement not documented; `quarto render` fails on common installs.
- **P3** ADV-004: demographics claim (age 19.9; 12M/24F/2NB) not verifiable from the package.
- **P3** ADV-005: stimulus-assignment helper script is unseeded and destructive.
- **P3** ADV-006: data-availability location stated inconsistently (GitHub / OSF / Zenodo).

> Note: the ReproCrowd certification bundle (myst.yml / pixi / Snakefile / notebooks / certificate) was **NOT** produced. The ReproAI reproducibility report above is provided instead of a ReproCrowd certificate.

---

## 7. What I did NOT check (please treat accordingly)

- The Editorial Board's **plagiarism** screening (e.g. Grammarly). An automated text-overlap check (plagcheck) WAS run - see section 5 - but the board's own screening was not.
- **Problematic Paper Screener** run.
- **PubPeer author screening**.
- **Original-study (Drew et al., 2017) background numbers** cited in the manuscript (N=14, 53/291 ms, 0.26/1.27 visits, 86% accuracy, 285/150 ms/item, η²G_O) — taken as given, **not** independently recomputed.
- **ReproCrowd certification bundle** was not generated.
- **Pixel-level figure content** (heatmap, Figure 4) was not regenerated by the ReproAI check; figures were validated via their underlying statistics.
- The ReproAI report was generated against a 13-page `manuscript.pdf`; the submitted PDF is 14 pages. Content and all statistics match, but I did not diff the two PDFs page-by-page.
- **Demographics** (age/sex) and the "3 participants failed the N=100 memory test" claim could not be verified from the shipped package.

---

## 8. Desk-stage signal

**CLEARLY_WITHIN_SCOPE_FOR_REVIEW.** No desk-reject-level issues. The submission is transparent, openly available, preregistered, and fully reproducible. Only minor administrative/transparency points remain (funding specificity, AI-use version number, and the P2/P3 reproducibility-check hygiene items). Recommend either (a) sending back to the authors for the minor pre-review changes (see email), or (b) forwarding to an associate editor with these as the requested pre-review items and the findings/assessment.
