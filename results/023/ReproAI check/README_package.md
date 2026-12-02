# ReproAI check — Phua (2026)

**Package:** `R2 Phua` — "AI background and advice uptake after low practice performance: A reproduction and exploratory extension of Horowitz and Kahn"
**Audit date:** 2026-11-16
**Engine:** opencode (DeepSeek-V4-Flash), rules `REPRO_STANDARDS.md`

## Verdict

**Fully reproducible.** 0 P0 / 0 P1 / 0 P2 / 2 P3.

The reproduction of Horowitz & Kahn (2024a) Table 2 model 7 reproduces **exactly** to published precision, and the extension's sample construction, accounting identity and primary adoption contrasts also reproduce exactly. The two P3 findings are scoping/transparency notes, not errors in the reported statistics.

## Files

- `REPROAI_REPORT.html` — full run report (findings, tables, verdict).
- `risk_register.json` — machine-readable findings register.
- `advisory_plan.json` — recommended remediation for each finding.
- `architecture_report.json` — inputs, method and verification summary.
- `README_package.md` — this file.

## What was verified

| Item | Result |
|---|---|
| Four pinned SHA-256 hashes | ✅ match byte-for-byte |
| Data structure (90,160 rows / 9,016 caseids / 10 trials / 9 countries) | ✅ |
| Table 2 model 7 — B = 1.288577 (SE 0.483002), B² = -1.547172 (SE 0.653225) | ✅ exact |
| Low-practice parent (18,560 / 4,191 / 9) | ✅ |
| Table S3 partition (all 8 cells, counts + weights) | ✅ |
| Beneficial (4,169/2,764) and harmful (5,043/3,097) opportunity sets | ✅ |
| Weighted net-accuracy change (-0.457 pp) | ✅ |
| Table 4 within-group gains (B ≥ 0.6: +3.74; B ≥ 0.7: +3.21) | ✅ |
| Spline knots (0.04 / 0.2066667 / 0.4511111) | ✅ |
| Original-variable complete-case subset (12,922 / 2,915 / 8) | ✅ |
| Primary beneficial adoption contrast (B = 0.6 vs median) | ✅ -8.75 pp (interval within 0.03 pp) |
| Primary harmful adoption contrast (B = 0.6 vs median) | ✅ -10.93 pp (interval within 0.09 pp) |

## Method

The four pinned native files were downloaded from Harvard Dataverse (10.7910/DVN/K60W5D, version 1.0) and their SHA-256 hashes verified against the manuscript. The reproduction and extension were then re-implemented **from scratch in R 4.6.1** (`glm` binomial/WLS with survey weights, plus a hand-built cluster-robust sandwich estimator with the G/(G-1) correction). The author's own Python implementation was not re-executed.

## Scope limits

- The full multiverse (all 120 reported contrasts, the spline form at both comparison points, the WLS net-accuracy models, the bootstrap intervals) was not exhaustively re-derived; the foundational construction, accounting identity and both primary adoption contrasts were verified.
- The Zenodo archives are behind a Cloudflare browser check, so their file contents could not be enumerated automatically.
- Original-study background numbers beyond the recomputed reproduction were not independently verified.
