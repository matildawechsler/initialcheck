# Copy-editing and typesetting requests: Kaicher, Markman & Gwilliams (R2, DOI …-2026-9615)

*Are Redundant Labels Helpful during Category Learning? Replication of Lupyan, Rakison, & McClelland (2007)*

Prepared 2026-11-02 (AI-assisted, Claude Sonnet 5.5; prompter: L. Röseler).

## Basis of this list (read first)

- **Compared:** the copy-edited Google Doc (`1gBlyB-_x6hzZWQlsBQzSzDAitAf4GJujPrEaVI83Sz0`, read via the service account, body + tables + header/footer + formatting JSON) against the **R2 house style as typeset in the published article 10085** (Aggarwal et al.; PDF + HTML read in full).
- **There is no published version of the Kaicher article yet.** `articles/9615` and `ejournals …/article/view/9615` both return 404, and the current issue contains only 10085, 9414 and 9577. I therefore treated 10085 as the example of the final typeset layout (your "eg"), not as the Kaicher final. If a Kaicher proof exists somewhere, send it and I will diff against that.
- **Not checked:** content correctness of the science (see `Editorial_Assessment.md` for the preregistration, model and reproducibility findings, which are separate from this list); the reference-list DOIs were not resolved one by one; figure image content (see 2.1); whether the Google Doc renders identically in Word/PDF export.
- **Part A** can go to the authors. **Part B** is our own typesetting/editorial to-do and should not be sent.

---

## Part A. Requests to the authors

### A1. Needs an answer or correction (content-adjacent)

1. **Preregistration statement (§3.8).** "We did not deviate from the preregistration in any way" is contradicted by the shipped code (Šidák instead of the preregistered Tukey adjustment, ad-hoc age/gender cleaning, unregistered exploratory analyses; 9 vs 14 verification trials). Please revise and list the deviations. Details: `Editorial_Assessment.md` §4.3.
2. **Power-analysis sentence (§2.4).** "partial Cohen's *f* of 0.87" is wrong; ηp² = 0.07 gives *f* ≈ 0.27. Please correct.
3. **Figure 5 vs. text.** The text says the younger group has *n* = 38; the caption says "*n* = 40" (8 + 11 + 9 + 12 = 40). Please reconcile.
4. **Age-covariate contrast (§3.3).** "the Auditory Label versus No Label contrast remains weak, t(594) = 0.040, Cohen's d = 0.218, 95% CI [0.01, 0.45]". A *t* of 0.040 cannot go with *d* = 0.22 and a CI excluding 0; *t* or *p* is probably mistyped. Please check.
5. **Table 4, pooled and Written-vs-Location rows.** Labelled "t(8, 666)" and "t(8, 324)"; these are *F* tests (as in the Results text).
6. **p-value inconsistency.** Main effect of Condition is "*p* < .001" in the text but "*p* = .0002" in Table 4. Use one convention throughout (APA: exact *p* to three decimals, "< .001" below that).
7. **Original-study *p* value.** F(24, 568) = 1.66 is quoted as "*p* < .01"; the computed value is about .026 (".03" would match the main-effect row). Please check against the original paper.
8. **Evaluation paragraph.** "the Written Label group had lower performance than the Auditory Label and Location groups" is not supported by Table 6 (Location − Written Label: CI includes 0) or by §3.3. Please rephrase or add the contrast.
9. **Missing AI-use statement.** The published article carries an "AI Use Statement" section. Please supply one (also "none used" if applicable).
10. **R packages.** The scripts use `emmeans`, `lme4`, `lmerTest`, `effectsize`, `tidyverse` and `patchwork`, but only R and RStudio are cited. R2 articles list packages with versions and citations in an "R Packages" section.
11. **View-only links (§3.6, §3.7).** `…?view_only=0a18126d…` is an anonymised review link. Please replace it with the public OSF link or the DOI (https://doi.org/10.17605/OSF.IO/XJFPU).
12. **Uncited references.** *Evans (2024)* and *Röseler et al. (2025)* are in the list but not cited in the text. Cite them (e.g. "we used the StaRT report template") or remove them.

### A2. Copy-editing: language, consistency, numbers

13. **Citations in running text.**
    - Narrative citations should read "Lupyan et al. (2007)" or "Lupyan, Rakison, and McClelland (2007)", not "Lupyan, Rakison, & McClelland (2007)" (Abstract, Background, title). Consider "Lupyan et al. (2007)" in the title, as 10085 does for Irving et al.
    - "Brojde et al., (2011)": delete the comma.
    - "the seminal study Lupyan, … (2007) showed" → "the seminal study by Lupyan et al. (2007) showed".
14. **Numbers and units.**
    - Numerals at sentence start: "76 participants completed the study" → "Seventy-six participants…".
    - "2 experiments" → "two"; "3–4 year-old children" → "3- to 4-year-old children".
    - Units need a space: "500ms", "200ms", "300ms", "1800ms", "2000ms" → "500 ms" etc. (you already write "300 ms" once). "17in" → "17 in."; "$8/hr" → "US$8 per hour".
15. **Statistics formatting (APA 7).**
    - Italicise *p*, *F*, *t*, *r*, *d*, *M*, *SD*, *n*, *N*, *z*, *SE*; none are italic in the document.
    - Write ηp² with a real superscript "2" (currently "ηp2"). In tables, replace "partial etasq" by ηp².
    - No leading zero for quantities that cannot exceed 1 (*p*, *r*, ηp²): "ηp² = .07", "r(55) = .47". The document mixes "0.07" and ".339".
    - Replace "1.17e-3" by ".001".
    - Use a true minus sign "−1.094" (currently a hyphen).
    - Use "×" in "Condition × Block" (currently "x").
    - Three-decimal CI bound in Table 6, "0.833" → "0.83".
    - Table 5 column "s2" → σ². The caption says "LME model" but it is a logistic mixed model → "GLMM".
16. **Dashes.** Table 2 uses hyphens in "18-24" and "22-78"; use en dashes (the running text already does).
17. **Terminology to unify.**
    - "nonlinguistic" / "non-linguistic".
    - "pre-registered" / "preregistered" / "Preregistration". Pick one; 10085 uses "pre-registered".
    - "No Label / no-label / no label" and "Location / location condition": capitalise as named conditions or not, consistently.
    - "US" / "USA" / "United States".
    - Apostrophes: straight (Cohen's f, Table 3) vs curly (Cohen’s d); use curly throughout.
18. **Sentences to fix.**
    - "the original sample were people living in the US" → "was".
    - "Participants completed 9 blocks of 16 trials of the category learning trials" → drop the repeated "trials of the".
    - "There is evidence for this position in adults (Boutonnet et al., 2013), finding that event-related potentials (ERPs) lead to distinct neural responses…" is a dangling modifier ("…, who found that ERPs differed for…").
    - "trials were excluded if their response time is more than 3 minutes" → "was".
    - Table 1 and 2 fragments: "Want to ensure participants were engaging…" → "We wanted to ensure…"; "Both using trial accuracy".
    - Table 2 header: "Closeness (type: exact, close, different, or does not apply." is missing its closing parenthesis.
    - "All present values were reported…" (Table 3 caption) → "All values presented here were reported…".
19. **Cross-references and placeholders.**
    - The lay summary in the abstract box starts with "Lay summary (to be finalised):". Please confirm or finalise the text, then the label goes.
    - §2.5 "Original" preregistration cell is empty: state "Not preregistered" / "not reported".
    - The checkbox line "X failure" → ☒ failure (others ☐).
    - The abstract has 101 words; 10085 states a 100-word abstract. Trim one word if that is the R2 limit.
    - The citation box should read "Kaicher, C., Markman, E. M., & Gwilliams, L. (2026). Title. *Replication Research*, 2. DOI" (APA initials, as in 10085).

### A3. Reference list (APA 7)

20. **Journal names, volumes and article numbers.**
    - No reference has italics: italicise the journal/book/proceedings title and the volume number.
    - Lupyan (2012): journal is *Frontiers in Psychology* (not "Frontiers in Cognition"), 3, Article 54.
    - Barnhart et al. (2018): *Frontiers in Psychology*, 9, Article 358 (currently "358(9)").
    - Agrawal et al. (2008): journal name capitalised and italic, *Archives of Internal Medicine*; page range and DOI incomplete.
21. **Incomplete or malformed entries.**
    - Mervis (1987): no source (book/chapter, publisher) and no DOI.
    - Murphy (2010): "(p. 0)" is a placeholder; supply the page range.
    - Mertens et al. (2025): "47(0)" → volume 47 only.
    - Faul et al. (2009): missing issue and DOI (*Behavior Research Methods*, 41(4), 1149–1160; use an en dash).
    - Tolins & Colunga (2013): "Wachsmuch" → "Wachsmuth"; add publisher/pages if available.
    - Brandt et al. (2014): the "…" author truncation is not APA 7 (list up to 20 authors) and "replication?." has double punctuation.
    - Gauthier et al. (2003): initials need spaces ("James, T. W., Curby, K. M.").
22. **Software entries.**
    - "R Core Team (2025). _R: …_" shows literal underscores (Markdown artefact): italic title, "(2025)." with a period.
    - "Posit team (2025)" lacks a period after the year and differs from the in-text "Posit Team".
    - Add "[Computer software]" as in 10085.
23. **Order.** Lupyan (2012, single author) must precede Lupyan, Rakison, & McClelland (2007). "R Core Team" belongs before "Rosch", and "Posit Team" before "R Core Team" (alphabetical).

### A4. Figures

24. Please send the five figures as separate files (vector PDF/SVG preferred; otherwise ≥ 300 dpi) with alt text. In the submitted DOCX they are PNGs between 960 × 540 and 2048 × 2048 px; the 960 × 540 one is too small for print.

---

## Part B. Internal typesetting and editorial to-do (our side, not for authors)

1. **Running head is wrong.** The Google Doc header reads "Reproduction and Replication of an Adversarial Stylometry Experiment" (article 9414). It must be this article's short title (10085 uses its short title).
2. **Header box metadata.**
    - "Article type: Multi-study articles": this is a single replication; 10085 uses "Replication". Confirm.
    - "Discipline: Linguistics": the authors are in psychology and the original is in *Psychological Science*; confirm (10085: "Psychology").
    - Confirm that DOI suffix 9615 is the correct OJS ID.
3. **Layout parity with 10085.** Page 1 should carry the header box, title, authors/affiliations, abstract, keywords, lay summary and citation, then a page break. The Google Doc differs in these points:
    - **"Social Impact and Responsibility"** sits immediately after page 1 and before the Introduction in 10085; here it sits before the Declarations. Heading text is "Social Impact and Responsibility", not "…&…".
    - There is an empty second "Lay Summary" heading near the end (delete it).
    - Body text is 12 pt Calibri with Carlito headings (15/18 pt bold); the footer in 10085 reads "Replication Research (R2), 2026, vol 2, DOI | page".
4. **Heading numbering.** The StaRT template numbers some headings (1.1–1.2, 2.1–2.5, 3.1–3.9, 4.1–4.3), but Methods begin with unnumbered subsections and the sequence is irregular. 10085 has no numbering. Decide whether to keep the template numbers; if kept, make them consistent.
5. **Declarations naming.** "Contribution Statement" → "CRediT Statement"; add "AI Use Statement", "Open Research Practices" and "R Packages" sections as in 10085.
6. **Submission Data block.** 10085 ends with Submission date, Publication date and Handling editor. Not present here; add once dates are fixed.
7. **Badges.** The badge block exists. In 10085 the reproducibility badge reads "Human and AI-checked"; here "AI-checked". Keep "AI-checked" only if no human check was done. Verify the Zenodo DOIs resolve.
8. **Blue highlights.** 35 text runs still carry the blue editorial highlight (template elements marked in the earlier pass). Remove before export.
9. **Tables.** Table 4 "Calc" column repeats the same DOI in every row, and the header spacing is inconsistent ("95 % CI" vs "95% CI"). Table captions: bold label then regular text, as in 10085.
10. **Link text.** Raw URLs in Analysis/Results/Limits to sharing should be hyperlinks; the data link should be the DOI, not the view-only link (see A1.11).
