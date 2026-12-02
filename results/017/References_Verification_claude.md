# Reference verification (Veer & Fiala v2), 2026-11-25

Sources: Crossref API, DataCite API, Harvard Dataverse API. All 6 reference-list entries were resolved by DOI and compared on title, authors, year, container, volume/issue and pages. No claim-support check was done.

| # | Reference as in v2 | DOI check | Verdict | Correction |
|---|---|---|---|---|
| 1 | Anderson, M. L. (2008). Multiple inference and gender differences… JASA 103(484), 1481–1495 | 10.1198/016214508000000841: match (1 author, title, volume, issue, pages) | OK | none |
| 2 | Benjamini, Krieger & Yekutieli (2006). Adaptive linear step-up procedures… Biometrika 93(3), 491–507 | 10.1093/biomet/93.3.491: match (3 authors) | OK | none |
| 3 | Björkman Nyqvist, Jayachandran & Zipfel (2024a). A mother's voice… J. Dev. Econ. 168, 103263 | 10.1016/j.jdeveco.2024.103263: match | OK | DOI is line-broken in the PDF ("https://doi.org/10.1016/j. jdeveco…"): keep on one line |
| 4 | Björkman Nyqvist et al. (2024b). Replication Data for: "A Mother's Voice…". https://doi.org/10.7910/DVN/QLRMBX | DataCite/Dataverse: resolves; V1 released 2024-02-24, V2 released 2026-04-17 | Incomplete | Add the website's recommended citation form: "Björkman Nyqvist, Jayachandran, Zipfel, 2024, 'Replication Data for: …', https://doi.org/10.7910/DVN/QLRMBX, Harvard Dataverse, V2, UNF:6:iO0NzQv8lRa/+xl0fv7epg== [fileUNF]"; cite V1 where used |
| 5 | Brodeur, Cook, Mikola, Fiala, … "and et al." (2026). Computational Reproducibility and Robustness of Empirical Economics and Political Science Research. Nature 652, 151—-156 | 10.1038/s41586-026-10251-x: resolves; Crossref title "Reproducibility and robustness of economics and political science research", Nature 652(8108), 151–156, 347 authors | Wrong metadata (title) and formatting | Use Crossref title; "151–156"; "et al." instead of "and et al."; add issue 8108 |
| 6 | Kling, Liebman & Katz (2007). Experimental analysis of neighborhood effects. Econometrica 75(1), 83–119 | 10.1111/j.1468-0262.2007.00733.x: match | OK | none |

In-text/list consistency: ChetaMeck reported 6 references, 6 cited, 0 not cited; its "7 orphan citations" are parsing artefacts (the manuscript cites BJZ24 as "BJZ24" in many places). The StaRT/R2 template reference does not appear. **None of the references appears to be fabricated.**

Not checked: whether each cited work supports the sentence it is attached to; the original BJZ24 reference list.
