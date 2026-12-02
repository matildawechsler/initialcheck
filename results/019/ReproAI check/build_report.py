#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build REPROAI_REPORT.html / .md / risk_register.json for the van der Wel revision (v7)."""
import os, json, html, re

HERE = os.path.dirname(os.path.abspath(__file__))
esc = lambda x: html.escape(str(x))

# optional cluster-level RoBMA sensitivity result
cl = ""
p = os.path.join(HERE, "exec_check", "run_robma_cluster.log")
if os.path.exists(p):
    t = open(p, encoding="utf-8", errors="replace").read()
    m = re.search(r"Effect inclusion: ([^\n]+)", t); e = m.group(1) if m else "n/a"
    m = re.search(r"Pooled effect: ([^\n]+)", t); pe = m.group(1) if m else "n/a"
    m = re.search(r"Publication Bias inclusion: ([^\n]+)", t); pb = m.group(1) if m else "n/a"
    cl = f"RoBMA with cluster = article (Studies, 21 clusters): {e}; {pb}; {pe}"

FINDINGS = [
 dict(id="ADV-001", sev="P2", claim="The RoBMA model for the 'valid-only' subset (k = 30) that the manuscript reports (BF01 = 7.13, BFpb = 1.34, BFfr = 5.01) is not in the shipped code or output.",
  evidence="analyses.qmd (dated 2026-09-16, byte-identical to the version audited in round 1) contains RoBMA calls only for all 64 effects and for the no-imputed subset; the shipped analyses.html (2026-10-16) shows BF01 = 4.934 and 3.111 only. When we ran the identical RoBMA call on the valid subset (seed = 1) we obtained BF01 = 7.130, BFpb = 1.336, BFfr = 5.010: it reproduces, but only from our reconstruction, not from the authors' package.",
  method="Live R 4.6.1, RoBMA 4.0.0, JAGS 4.3.2; call copied from the no-imputed chunk with ma3_data_valid.",
  fix="Add the valid-only RoBMA chunk (and re-render analyses.html) so that every number in the Results is produced by the shipped script."),
 dict(id="ADV-002", sev="P3", claim="Sign of the valid-only RoBMA estimate: the manuscript reports gz = -0.009, 95% CrI [-0.033, 0.176]; the model gives +0.009.",
  evidence="RoBMA output: mu = 0.009, 95% CrI [-0.033, 0.176] (posterior median 0.000). A negative point estimate with a CrI that extends 0.176 to the positive side but only -0.033 to the negative side is internally implausible; the sign in the text appears to be a typo.",
  method="Same run as ADV-001; value-by-value comparison with page 8.", fix="Report +0.009 (or, with the authors' effect_direction = 'negative', explain the sign convention)."),
 dict(id="ADV-003", sev="P3", claim="Degrees of freedom of the no-imputed standardised model: manuscript t(17.8) = -2.6, p = .018; reproduced t(18.0) = -2.598, p = .0181.",
  evidence="df = 17.8 belongs to the unstandardised no-imputed model (t = -2.878, p = .0101); the standardised model has df = 18.0 (also in the shipped analyses.html). Estimate (-0.0896), t and p reproduce.",
  method="coef_test(vcov = 'CR2'), Satterthwaite df.", fix="Correct to t(18.0)."),
 dict(id="ADV-004", sev="P3", claim="Footnote 2 is still wrong (flagged in round 1 as ADV-006): it says Moreton et al.'s Exp2 and Exp4 'were given the same, imputed, SD'.",
  evidence="In TC_Delta.xlsx the effects with the imputed SD (149.9077 ms; ss_within missing) are Moreton Exp1 and Exp2; Exp4 has its own SD (158.4 ms; N = 24). In TC_Positive.xlsx the same holds (Exp1, Exp2 SD about 147; Exp4 134, ss_within present). Because the paragraph uses Exp2 vs Exp4 to illustrate non-comparability, the caveat applies to the Exp1/Exp2 pair, not to Exp4.",
  method="Count of effects with DeltaTC_SD == 149.907706901803 per Author label (11 labels, 15 effects).", fix="Correct the footnote (Exp1 and Exp2) or compare an unimputed pair."),
 dict(id="ADV-005", sev="P3", claim="Tanaka and Kawabata check: reproduces, but the data source is not part of the package or cited in the manuscript, and the sign differs.",
  evidence="Exp1_analysed_data.xlsx is not shipped (authors cite licence reasons; link in README). We downloaded it from the linked OSF project (osf.io/byv5c): free-choice positive minus negative, action + outcome shifts, n = 24, mean = -8.83 ms, SD = 45.00 ms (manuscript: 'actually 45ms'; imputed 149.9 ms). The magnitude of the mean equals Mariano's DeltaTC (8.83) but the sign is opposite, i.e. a sign convention difference that does not affect the SD. The manuscript does not name or cite the dataset it 'downloaded and analysed'.",
  method="Authors' own chunk 'Tanaka et al.'s SD comparison', run live.", fix="Cite the dataset (Tanaka & Kawabata data on OSF) in the text and say that the dataset is deliberately not redistributed."),
 dict(id="ADV-006", sev="P3", claim="Robustness / hygiene: dependence structure and brittle code.",
  evidence="(i) The random effects are nested in 'Author', which is a sub-article label (34 labels, e.g. 'Beck - Condition1'), not the article (21 articles, column Studies); the manuscript says 'effect and study levels'. Sensitivity with article-level clustering (rma.mv ~1|Studies/effect, CR2): all gz = -0.072, p = .022; no-imputed gz = -0.103, p = .029; valid gz = -0.052, p = .298; valid unstandardised p = .237: conclusions unchanged. " + (cl + ". " if cl else "") + "(ii) The valid flag is attached positionally (pull(valid)); we verified that recoding.csv$Conditions equals TC_Delta$Conditions row by row (64/64), so it is correct, but a join by key would be safer. (iii) The no-imputed filter compares a numeric column with the string '149.907706901803'.",
  method="Own sensitivity scripts (run_sens.R, run_robma_cluster.R, chk_map.R).", fix="State what 'study' means in the Methods; optionally report the article-level sensitivity; join recoding.csv by Conditions."),
]

CLAIMS = [
 # (claim, manuscript, reproduced, ok)
 ("All 64: gz, t(df), p", "-.07, t(24.6) = -2.8, p = .010", "-0.0674, t(24.6) = -2.804, p = .0097", True),
 ("RoBMA all 64", "BF01 = 4.93; gz = -.002 [-0.082, 0.070]; BFpb = 6.42; BFfr = 7.19", "4.934; -0.002 [-0.082, 0.070]; 6.418; 7.188", True),
 ("No imputed SD (k = 49): gz", "-.09, t(17.8) = -2.6, p = .018", "-0.0896, t(18.0) = -2.598, p = .0181", "df"),
 ("RoBMA no imputed", "BF01 = 3.11; gz = -0.012 [-0.117, 0.046]; BFpb = 3.77; BFfr = 3.29", "3.111; -0.012 [-0.117, 0.046]; 3.774; 3.286", True),
 ("Valid only (k = 30), unstandardised", "p = .20", "est = -5.49, t(10.2) = -1.365, p = .2017", True),
 ("Valid only, standardised", "p = .30", "-0.0357, t(12.3) = -1.071, p = .3046", True),
 ("RoBMA valid only", "BF01 = 7.13; gz = -0.009 [-0.033, 0.176]; BFpb = 1.34; BFfr = 5.01", "7.130; +0.009 [-0.033, 0.176]; 1.336; 5.010", "sign"),
 ("Counts: 64 effects, 21 articles; 7 (4 articles) self-related; 4 (1) no negative; 23 (6) no positive", "as stated", "7 / 4 / 23 = 34 FALSE; 11 articles; 21 articles in total", True),
 ("Tanaka & Kawabata Exp1 free choice: SD of delta TC", "45 ms (imputed 149 ms)", "45.0007 ms (n = 24); imputed 149.9077 ms", True),
 ("Moreton Exp2 / Exp4 TC", "14.8 ms / 280 ms ('around 18 times')", "-14.8 / -280 (ratio 18.9)", True),
 ("Footnote 2: Exp2 and Exp4 share the imputed SD", "as stated", "Exp1 and Exp2 are imputed; Exp4 is not", False),
 ("Figure 2: 64 delta TC and 64 g values", "printed values", "64/64 match the corrected data (delta TC within 0.06 ms, g within 0.006)", True),
 ("Heterogeneity (all gz)", "'evidence against heterogeneity'", "tau^2 = 0 at both levels; RoBMA BFfr = 7.19", True),
]

ROUND1 = [
 ("ADV-001 RoBMA BFs not reproducible; stale analyses.html", "RESOLVED: JAGS 4.3.2 available; RoBMA reproduces all BFs; analyses.html regenerated 2026-10-16 (k = 64, BF01 = 4.934)."),
 ("ADV-002 recoding.csv missing", "RESOLVED: shipped; 64 rows, 30 TRUE / 34 FALSE; valid p = .2017."),
 ("ADV-003 Figure 2 g values not matching", "RESOLVED: 64/64 values match (Chiarella -0.62, Bu Exp1 0.02/-0.27)."),
 ("ADV-004 Exp1_analysed_data.xlsx missing", "PARTLY: still not shipped (licence), now linked in README; reproduces (SD = 45.00). Cite in the text (see ADV-005)."),
 ("ADV-005 count 22 vs 23 effects", "RESOLVED: manuscript now says 23 effects (6 articles)."),
 ("ADV-006 Footnote 2 Exp2/Exp4", "NOT RESOLVED (now ADV-004)."),
 ("ADV-007 'Bu' vs 'Yu-Bo' label", "RESOLVED: 'Bu' used throughout."),
]

FM = [
 ("1. Raw to clean label/mapping swap", "Does not apply in the usual form: the package ships no raw export and no raw-to-clean pipeline (data are Mariano et al.'s corrected TC_Delta.xlsx, byte-identical to the current file in osf.io/t87md, SHA-256 745f1c2d...). The one mapping the authors add is recoding.csv (valid flag). It was verified against two independent sources: (a) the Conditions ID key (64/64 aligned to TC_Delta) and (b) the explanation text vs the Author labels (self/other = Chiarella, Hari, Makwana, Muth; no negative = Bu; neutral/mild vs painful = Beck, Borhani, Hayashida; severe vs moderate = Moretto) and the manuscript's own article list (11 articles, 34 effects). One FALSE row (Hayashida, 'Heat stimulus', row 60) has an empty explanation; it is counted in the 23 'no positive outcome' effects by the manuscript. No swap found."),
 ("2. Runs-and-reproduces-but-semantically-wrong model spec", "Checked. The standardised models are fed gz and its own sampling variance (variance_gz, Viechtbauer 2007), not the raw-ms variance; RoBMA is fed yi = gz and v = variance_gz with effect_direction = 'negative' (our PET-style sanity check with the standardised SE gives an intercept of 0.139, p = .33; no contradiction of the RoBMA conclusion). dz = delta TC / SD(delta TC) is the paired-difference formula; the SD of the paired difference was verified independently only for Tanaka and Kawabata (45.00 ms); for the remaining 63 effects it is taken from Mariano et al.'s workbook (NOT CHECKED). Clustering is at sub-article level (ADV-006), conclusions robust to article-level clustering."),
 ("3. Stale / version-mismatched artifacts", "analyses.qmd is dated 2026-09-16 (unchanged since round 1) while analyses.html, funnel.svg, standardization_shift_plot.svg were regenerated 2026-10-16 and recoding.csv/README on 2026-10-16; the OSF project was last modified 2026-10-16, i.e. before the v7 preprint (2026-10-25). All v7 numbers match the 2026-10-16 output, so no drift found, except that the valid-only RoBMA (ADV-001) is in neither script nor output. renv.lock (2026-09-16) pins RoBMA/metafor/clubSandwich; we ran RoBMA 4.0.0, metafor 5.0.1, clubSandwich 0.7.0, which is what the manuscript cites (RoBMA v. 4.0.0)."),
 ("4. Method note for every non-reproduced value", "Every deviation carries a method note: t(17.8) vs t(18.0) = typo (df of the other model); gz sign = text typo (same run, posterior mean +0.009); footnote 2 = factual error (count of imputed-SD effects per Author label); Tanaka mean sign = convention difference, SD unaffected. No numeric value was left as a bare 'cannot verify' except the items listed under 'Not checked'."),
]

NOT_CHECKED = [
 "Whether DeltaTC_SD is the SD of the paired difference for all studies other than Tanaka and Kawabata Exp1 (taken from Mariano et al.'s workbook; their extraction was not audited).",
 "Whether Mariano et al.'s corrected data match the 21 primary articles (extraction not audited).",
 "The corrigendum, Mariano et al.'s own scripts (03_Analysis_Scripts) and the original (pre-corrigendum) results.",
 "Re-render of analyses.qmd with Quarto from scratch (we ran the chunks as R code with the same packages; the shipped analyses.html output was compared instead).",
 "Pixel-level content of Figures 1 and 2 (values were checked, not the drawn rank lines or the funnel plot).",
 "Zhao et al. (2025) numbers (beta = 0.38, p = .028, CI [-0.01, 0.78]) were not recomputed (consistent with each other: two-sided p about .056).",
 "Whether the RoBMA prior settings (defaults) are appropriate for these data; no alternative bias-correction method (PET-PEESE, 3PSM, p-curve) is reported by the authors; our PET-style sanity check was informal.",
]

def sev_counts():
    c = {"P0": 0, "P1": 0, "P2": 0, "P3": 0}
    for f in FINDINGS: c[f["sev"]] += 1
    return c

def build():
    c = sev_counts()
    css = """body{font-family:Carlito,Calibri,Segoe UI,Arial,sans-serif;max-width:1100px;margin:24px auto;padding:0 20px;line-height:1.5;color:#222;background:#fff}
h1{font-size:1.4em}h2{font-size:1.15em;border-bottom:2px solid #6495ED;padding-bottom:4px;margin-top:1.6em}
table{border-collapse:collapse;width:100%;margin:10px 0 18px;font-size:.88em}th,td{border:1px solid #ccc;padding:5px 8px;text-align:left;vertical-align:top}th{background:#f2f2f2}
blockquote{background:#f7f7f7;border-left:4px solid #6495ED;margin:10px 0;padding:10px 16px}
.finding{background:#fbfbfb;border:1px solid #eee;border-left:4px solid #d9534f;padding:8px 14px;margin:10px 0}.finding.p2{border-left-color:#f0ad4e}.finding.p3{border-left-color:#5bc0de}
.badge{display:inline-block;font-weight:bold;color:#fff;background:#666;padding:1px 8px;border-radius:3px;font-size:.8em}
.header{background:#eef3f8;border:1px solid #d0dcea;padding:14px 18px;border-radius:6px}code{background:#f4f4f4;padding:1px 4px;border-radius:3px}
.ok{color:#2e7d32;font-weight:bold}.bad{color:#c62828;font-weight:bold}.warn{color:#b26a00;font-weight:bold}"""
    h = ['<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>ReproAI Report &mdash; R2 van der Wel (revision, preprint v7)</title><style>%s</style></head><body>' % css]
    h.append('<div class="header"><h1>ReproAI run report &mdash; <em>No evidence that positive outcomes elicit a stronger sense of agency once correcting for publication bias: a commentary on, and re-analysis of, Mariano et al. (2025)</em> &mdash; revision (PsyArXiv v7)</h1>'
             '<p><b>Engine:</b> Claude Code (claude-sonnet-5-5) &middot; <b>rules:</b> REPRO_STANDARDS.md &sect;2&ndash;3 &middot; <b>audit date:</b> 2026-11-09 &middot; <b>prompter:</b> L. R&ouml;seler</p>'
             '<p><b>Package audited:</b> OSF <code>ubc3e</code> (<code>analyses.zip</code>, modified 2026-10-16) plus the authors&rsquo; linked data: Mariano et al. corrected <code>TC_Delta.xlsx</code> / <code>TC_Positive.xlsx</code> (osf.io/t87md) and Tanaka &amp; Kawabata <code>Exp1_analysed_data.xlsx</code> (osf.io/byv5c). Previous round: <code>ReproAI/R2 van der Wel</code> (v1).</p>'
             '<p><b>Mode:</b> static audit + <b>live R run</b> (R 4.6.1; metafor 5.0.1, clubSandwich 0.7.0, RoBMA 4.0.0, JAGS 4.3.2) of every analysis in the Results, including the RoBMA models, plus own sensitivity scripts. Originals untouched; all work in <code>exec_check/</code>.</p></div>')
    h.append('<h2>Bottom line</h2><table><tr><th>Severity</th><th>Count</th></tr>'
             f'<tr><td><b>Total findings</b></td><td><b>{len(FINDINGS)}</b></td></tr><tr><td>P0 / P1</td><td>{c["P0"]} / {c["P1"]}</td></tr><tr><td>P2 / P3</td><td>{c["P2"]} / {c["P3"]}</td></tr></table>')
    h.append('<blockquote><b>Verdict: the revised re-analysis reproduces.</b> Every statistic in the Results (standardised and unstandardised models, all three RoBMA models, Tanaka SD = 45 ms, 64 Figure 2 values) was reproduced from the shipped data and code, with three small reporting slips (a sign, a df, a footnote) and one reproducibility gap (the valid-only RoBMA is not in the shipped script). Six of the seven round-1 findings are resolved; the footnote error persists.</blockquote>')
    h.append('<h2>Claims reproduced (manuscript vs live run)</h2><table><tr><th>Claim</th><th>Manuscript</th><th>Reproduced</th><th></th></tr>')
    for a, b, cc, ok in CLAIMS:
        mark = '<span class="ok">match</span>' if ok is True else ('<span class="bad">mismatch</span>' if ok is False else f'<span class="warn">match except {esc(ok)}</span>')
        h.append(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(cc)}</td><td>{mark}</td></tr>')
    h.append('</table>')
    h.append('<h2>The four failure modes (REPRO_STANDARDS &sect;2&ndash;3)</h2><table><tr><th>Mode</th><th>Result</th></tr>')
    for a, b in FM: h.append(f'<tr><td><b>{esc(a)}</b></td><td>{esc(b)}</td></tr>')
    h.append('</table><h2>Findings</h2>')
    for f in FINDINGS:
        h.append(f'<div class="finding {f["sev"].lower()}"><span class="badge">{f["sev"]}</span> <b>{f["id"]}</b> &mdash; {esc(f["claim"])}<br><b>Evidence:</b> {esc(f["evidence"])}<br><b>Method:</b> {esc(f["method"])}<br><b>Suggested fix:</b> {esc(f["fix"])}</div>')
    h.append('<h2>Round-1 findings: status</h2><table><tr><th>Round 1</th><th>Status now</th></tr>')
    for a, b in ROUND1: h.append(f'<tr><td>{esc(a)}</td><td>{esc(b)}</td></tr>')
    h.append('</table><h2>NOT checked</h2><ul>' + ''.join(f'<li>{esc(x)}</li>' for x in NOT_CHECKED) + '</ul>')
    h.append('<p>Artifacts: <code>exec_check/run_new.log</code>, <code>run_tanaka_robma.log</code>, <code>run_sens.log</code>, <code>run_robma_cluster.log</code>, <code>chk_map.R</code>, <code>chk2.R</code>.</p></body></html>')
    open(os.path.join(HERE, "REPROAI_REPORT.html"), "w", encoding="utf-8").write("\n".join(h))

    m = ["# ReproAI report: van der Wel et al. revision (PsyArXiv v7), 2026-11-09", "",
         f"Findings: {len(FINDINGS)} (P0 0, P1 0, P2 {c['P2']}, P3 {c['P3']}). Verdict: the revised re-analysis reproduces.", "", "## Findings"]
    for f in FINDINGS: m += [f"- **{f['sev']} {f['id']}**: {f['claim']} Evidence: {f['evidence']} Fix: {f['fix']}"]
    m += ["", "## Not checked"] + [f"- {x}" for x in NOT_CHECKED]
    open(os.path.join(HERE, "REPROAI_REPORT.md"), "w", encoding="utf-8").write("\n".join(m))
    json.dump([{k: f[k] for k in ("id", "sev", "claim", "evidence", "method", "fix")} for f in FINDINGS],
              open(os.path.join(HERE, "risk_register.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)

build()
print("built")
