"""ReproAI (claude) - internal-consistency audit, Volmer et al. replication of Bruckmueller & Braun (2020).
NO data/code available: every input below is transcribed from the manuscript's Appendix A tables
(manuscript_text.txt). Convention: a reported value is 'OK' if it matches the recomputation after
rounding to the precision at which it is printed (tolerance = half a unit in the last printed digit,
widened for propagation where the inputs are themselves rounded). Run: python -I 01_consistency_audit.py
"""
import json, math, sys, os
import numpy as np
from scipy import stats, optimize

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "audit_results.json")
R = []   # results rows


def rec(block, qty, reported, recomputed, tol, note="", verdict=None):
    if verdict is None:
        try:
            ok = abs(float(reported) - float(recomputed)) <= tol
        except Exception:
            ok = None
        verdict = "OK" if ok else ("DISCREPANT" if ok is False else "NA")
    rc = round(recomputed, 5) if isinstance(recomputed, float) else recomputed
    R.append(dict(block=block, quantity=qty, reported=reported, recomputed=rc, tol=tol, verdict=verdict, note=note))
    print(f"[{verdict:10s}] {block} | {qty} | reported={reported} | recomputed={rc} {note}")


# ---------------------------------------------------------------- A. participant flow
excl = dict(lt3y=52, english=404, attention=30, plaus=10, dur_m1=21, fraud=210, diverse=11, nonresp=7)
tot = sum(excl.values())
rec("A flow", "sum of exclusions", 745, tot, 0)
rec("A flow", "1250 - exclusions = final N", 505, 1250 - tot, 0)
rec("A flow", "exclusion % (59.6)", 59.6, 100 * tot / 1250, .05)
rec("A flow", "women+men = 505", 505, 285 + 220, 0)
rec("A flow", "% women (56.4)", 56.4, 100 * 285 / 505, .05)
rec("A flow", "occupational levels sum", 505, 39 + 203 + 189 + 74, 0)
for lab, n, p in [("junior", 39, 7.7), ("intermediate", 203, 40.2), ("senior", 189, 37.4), ("very senior", 74, 14.7)]:
    rec("A flow", f"% occ level {lab}", p, 100 * n / 505, .05)
rec("A flow", "mean occupational level (2.59)", 2.59, (39 * 1 + 203 * 2 + 189 * 3 + 74 * 4) / 505, .005)
rec("A flow", "mean gender code (1.44)", 1.44, 1 + 220 / 505, .005)
rec("A flow", "mean cond code (1.48) = 1+240/505", 1.48, 1 + 240 / 505, .005)
rec("A flow", "95.25% Germany/DACH implies integer n", 95.25, 100 * round(.9525 * 505) / 505, .005, note=f"n={round(.9525*505)} of 505")
cells = {"expl": dict(wf=(140, 109), mf=(130, 101)), "int": dict(wf=(139, 108), mf=(130, 99)),
         "scale": dict(wf=(150, 115), mf=(135, 105))}
rec("A flow", "A.11 cell Ns sum to 480", 480, sum(cells["expl"]["wf"]) + sum(cells["expl"]["mf"]), 0)
rec("A flow", "A.16 cell Ns sum to 476", 476, sum(cells["int"]["wf"]) + sum(cells["int"]["mf"]), 0)
rec("A flow", "A.31 cell Ns sum to 505", 505, sum(cells["scale"]["wf"]) + sum(cells["scale"]["mf"]), 0)
rec("A flow", "A.4 missing: 480+25 / 476+29", 505, 480 + 25, 0, note="analysis-level attrition 25 (explanations) / 29 (interventions) not in the exclusion flow")
rec("A flow", "statements: text 939 vs Table A.5 938", 939, 938, 0, note="text says 939; Table A.5 prints 938 and its footnote says 'a total sum score of 939'", verdict="DISCREPANT")
kappaN_expl = [382, 195, 91, 33, 13, 4, 4, 1, 2]
kappaN_int = [475, 208, 92, 32, 10, 2]
rec("A flow", "sum of N valid in Table A.6 (focus stmt 1-9) vs 938", 938, sum(kappaN_expl), 0,
    note="gap of %d; statement-1 N=382 although 479 participants have >=1 statement" % (938 - sum(kappaN_expl)), verdict="DISCREPANT")
rec("A flow", "sum of N valid in Table A.7 (cat int 1-6) vs 821", 821, sum(kappaN_int), 0, note="gap of 2", verdict="DISCREPANT")


# ---------------------------------------------------------------- B. one-sample tests
def d_ci(d, n, conf=.95):
    """Exact CI for d from the non-centrality parameter of t (computed for |d|, sign restored by symmetry)."""
    sgn = 1 if d >= 0 else -1
    t = abs(d) * math.sqrt(n)
    df = n - 1

    def f(nc, q):
        return stats.nct.cdf(t, df, nc) - q
    lo = optimize.brentq(f, max(t - 8, 0), t + 8, args=(1 - (1 - conf) / 2,)) / math.sqrt(n)
    hi = optimize.brentq(f, max(t - 8, 0), t + 8, args=((1 - conf) / 2,)) / math.sqrt(n)
    return (lo, hi) if sgn > 0 else (-hi, -lo)


one = [("A.8-10 explanation focus", 480, .2164, .71136, .03247, 6.664, .21637, (.1629, None), .304, (.213, .396)),
       ("A.13-15 intervention focus", 476, -.178, .766, .035, -5.078, -.178, (None, -.120), -.233, (-.324, -.142)),
       ("A.28-30 conceptual diff", 505, -.4941, 1.09652, .04879, -10.125, -.49406, (-.5899, -.3982), -.451, (-.542, -.359))]
for nm, n, m, sd, se, t, md, ci, d, dci in one:
    se_c = sd / math.sqrt(n)
    t_c = m / se_c
    df = n - 1
    rec("B one-sample", f"{nm}: SE", se, se_c, .0006)
    rec("B one-sample", f"{nm}: t", t, t_c, .05, note="from rounded M/SE")
    rec("B one-sample", f"{nm}: d = M/SD", d, m / sd, .0015)
    lo, hi = d_ci(m / sd, n)
    rec("B one-sample", f"{nm}: d CI lower", dci[0], lo, .003)
    rec("B one-sample", f"{nm}: d CI upper", dci[1], hi, .003)
    p2 = 2 * stats.t.sf(abs(t_c), df)
    rec("B one-sample", f"{nm}: two-sided p (<.001)", "<.001", p2, 0, verdict="OK" if p2 < .001 else "DISCREPANT")
    tc2 = stats.t.ppf(.975, df)
    tc1 = stats.t.ppf(.95, df)
    if ci[0] is not None and ci[1] is not None:
        okc = abs(ci[0] - (md - tc2 * se_c)) < .0008 and abs(ci[1] - (md + tc2 * se_c)) < .0008
        rec("B one-sample", f"{nm}: 95% CI of difference (two-sided)", f"{ci[0]},{ci[1]}",
            f"{md - tc2 * se_c:.4f},{md + tc2 * se_c:.4f}", .0008, verdict="OK" if okc else "DISCREPANT")
    elif ci[0] is not None:
        rec("B one-sample", f"{nm}: lower bound (table prints 'inf' upper)", ci[0], md - tc1 * se_c, .0008,
            note="table A.9 CI is ONE-sided (t_.95), whereas A.29 is two-sided")
    else:
        rec("B one-sample", f"{nm}: upper bound (table prints '-Inf' lower)", ci[1], md + tc1 * se_c, .0008,
            note="table A.14 CI is ONE-sided")


# ---------------------------------------------------------------- C. 2x2 ANOVAs rebuilt from cell n/M/SD
def anova22(cell):  # order: wf-female, wf-male, mf-female, mf-male ; each (n, m, sd)
    n = np.array([c[0] for c in cell], float)
    m = np.array([c[1] for c in cell])
    sd = np.array([c[2] for c in cell])
    sse = float(((n - 1) * sd ** 2).sum())
    dfe = int(n.sum() - 4)
    mse = sse / dfe
    out = {}
    for nm, c in [("cond", [1, 1, -1, -1]), ("sex", [1, -1, 1, -1]), ("inter", [1, -1, -1, 1])]:
        c = np.array(c) / 2.0
        L = (c * m).sum()
        ss = L ** 2 / (c ** 2 / n).sum()          # Type III SS for a 2x2 (unweighted-means contrast)
        F = ss / mse
        out[nm] = (ss, F, stats.f.sf(F, 1, dfe), ss / (ss + sse))
    out["sse"] = sse
    out["dfe"] = dfe
    return out


anovas = {
    "A.11/12 explanation focus": ([(140, .2372, .7030), (109, .2616, .7743), (130, .1778, .6678), (101, .1884, .7131)],
                                  dict(sse=241.833, dfe=476, cond=(.520, 1.023, .312, .002), sex=(.036, .071, .790, .000), inter=(.006, .011, .916, .000))),
    "A.16/17 intervention focus": ([(139, -.232, .772), (108, -.119, .836), (130, -.183, .735), (99, -.161, .724)],
                                   dict(sse=278.112, dfe=472, cond=(.001, .002, .961, .000), sex=(.540, .916, .339, .002), inter=(.243, .412, .521, .001))),
    "A.31/32 conceptual diff": ([(150, -.513, .999), (115, -.402, 1.108), (135, -.485, .990), (105, -.579, 1.331)],
                                dict(sse=604.195, dfe=501, cond=(.681, .564, .453, .001), sex=(.010, .008, .928, .000), inter=(1.296, 1.074, .300, .002))),
    "A.33/34 Sum_Int_women_org": ([(150, 1.7117, 1.10899), (115, 1.2511, 1.10416), (135, 1.5333, 1.21559), (105, .7964, 1.47935)],
                                  dict(sse=747.841, dfe=501, cond=(12.407, 8.312, .004, .016), sex=(44.404, 29.748, .0005, .056), inter=(2.364, 1.584, .209, .003))),
    "A.35/36 Total_Int_Scale": ([(150, 1.4873, 1.12132), (115, .9522, 1.09331), (135, 1.3867, 1.25048), (105, .5067, 1.43703)],
                                dict(sse=747.914, dfe=501, cond=(9.237, 6.188, .013, .012), sex=(62.015, 41.541, .0005, .077), inter=(3.682, 2.467, .117, .005))),
}
for nm, (cell, rep) in anovas.items():
    a = anova22(cell)
    rec("C ANOVA", f"{nm}: error SS (sum (n-1)SD^2)", rep["sse"], a["sse"], max(.05, rep["sse"] * 5e-4), note="rebuilt from rounded cell SDs")
    rec("C ANOVA", f"{nm}: error df", rep["dfe"], a["dfe"], 0)
    for eff in ["cond", "sex", "inter"]:
        ss, F, p, e2 = a[eff]
        rss, rF, rp, re2 = rep[eff]
        rec("C ANOVA", f"{nm}: {eff} SS", rss, ss, max(.01, rss * .02))
        rec("C ANOVA", f"{nm}: {eff} F(1,{rep['dfe']}) rebuilt from cell stats", rF, F, max(.02, rF * .02))
        p_rep = stats.f.sf(rF, 1, rep["dfe"])
        if rp < .001:
            okp = p_rep < .001
            rec("C ANOVA", f"{nm}: {eff} p from reported F ('<.001')", "<.001", p_rep, 0, verdict="OK" if okp else "DISCREPANT")
        else:
            # F is printed to 3 decimals: allow the p-range implied by F +- .0005 (matters only for F ~ 0)
            plo, phi = stats.f.sf(rF + .0005, 1, rep["dfe"]), stats.f.sf(max(rF - .0005, 0), 1, rep["dfe"])
            okp = (plo - .0006) <= rp <= (phi + .0006)
            rec("C ANOVA", f"{nm}: {eff} p from reported F", rp, p_rep, .0006, verdict="OK" if okp else "DISCREPANT",
                note="p-range from F rounding: %.4f-%.4f" % (plo, phi))
        rec("C ANOVA", f"{nm}: {eff} partial eta2 from reported F", re2, rF / (rF + rep["dfe"]), .0006)
for nm, ssm, sst, n, k, rr, ra in [("A.12", .557, 242.390, 480, 4, .002, -.004), ("A.17", .821, 278.934, 476, 4, .003, -.003),
                                   ("A.32", 1.787, 605.982, 505, 4, .003, -.003), ("A.34", 57.281, 805.121, 505, 4, .071, .066),
                                   ("A.36", 72.469, 820.384, 505, 4, .088, .083)]:
    r2 = ssm / sst
    adj = 1 - (1 - r2) * (n - 1) / (n - k)
    rec("C ANOVA", f"{nm}: R2", rr, r2, .0006)
    rec("C ANOVA", f"{nm}: adj R2", ra, adj, .0011)
for nm, sd, n, ss in [("A.12", .71136, 480, 242.390), ("A.17", .766, 476, 278.934), ("A.32", 1.09652, 505, 605.982),
                      ("A.34", 1.26391, 505, 805.121), ("A.36", 1.27583, 505, 820.384)]:
    rec("C ANOVA", f"{nm}: corrected total SS = SD^2 (n-1)", ss, sd ** 2 * (n - 1), max(.3, ss * 1e-3))
rec("C ANOVA", "A.12 intercept F = 22.062/.508", 43.425, 22.062 / .508, .1)
rec("C ANOVA", "A.12 total SS = corrected + n*M^2", 264.862, 242.390 + 480 * .2164 ** 2, .05)
rec("C text", "text: F(1,501)=8.31 p=.004", .004, stats.f.sf(8.31, 1, 501), .0006)
rec("C text", "text: F(1,501)=29.75 p<.001", "<.001", stats.f.sf(29.75, 1, 501), 0, verdict="OK" if stats.f.sf(29.75, 1, 501) < .001 else "DISCREPANT")
rec("C text", "text: F(1,501)=6.19 p=.013", .013, stats.f.sf(6.19, 1, 501), .0006)
rec("C text", "text: F(1,501)=41.54 p<.001", "<.001", stats.f.sf(41.54, 1, 501), 0, verdict="OK" if stats.f.sf(41.54, 1, 501) < .001 else "DISCREPANT")
rec("C text", "text: eta2p .02 for F=8.31 (table .016)", .02, 8.312 / (8.312 + 501), .005)
rec("C text", "text: eta2p .01 for F=6.19 (table .012)", .01, 6.188 / (6.188 + 501), .003)


# ---------------------------------------------------------------- D. marginal means / d conversions (Table 1)
def marg(c1, c2):
    return (c1[0] * c1[1] + c2[0] * c2[1]) / (c1[0] + c2[0])


tab = {"expl": ([(140, .2372, .7030), (109, .2616, .7743), (130, .1778, .6678), (101, .1884, .7131)], [.2479, .1824, .2086, .2264, .2164]),
       "int": ([(139, -.232, .772), (108, -.119, .836), (130, -.183, .735), (99, -.161, .724)], [-.183, -.174, -.209, -.139, -.178]),
       "diff": ([(150, -.513, .999), (115, -.402, 1.108), (135, -.485, .990), (105, -.579, 1.331)], [-.465, -.526, -.500, -.486, -.494]),
       "sum8": ([(150, 1.7117, 1.10899), (115, 1.2511, 1.10416), (135, 1.5333, 1.21559), (105, .7964, 1.47935)], [1.5118, 1.2109, 1.6272, 1.0341, 1.3688]),
       "tot10": ([(150, 1.4873, 1.12132), (115, .9522, 1.09331), (135, 1.3867, 1.25048), (105, .5067, 1.43703)], [1.2551, 1.0017, 1.4396, .7395, 1.1347])}
for k, (c, rep) in tab.items():
    wf = marg(c[0], c[1]); mf = marg(c[2], c[3]); fe = marg(c[0], c[2]); ma = marg(c[1], c[3])
    allm = sum(x[0] * x[1] for x in c) / sum(x[0] for x in c)
    for lab, rv, cv in zip(["wf total", "mf total", "female total", "male total", "grand"], rep, [wf, mf, fe, ma, allm]):
        rec("D marginals", f"{k}: {lab} mean", rv, cv, .0011)


def pooledd(c, idx_a, idx_b):
    na = sum(c[i][0] for i in idx_a)
    nb = sum(c[i][0] for i in idx_b)
    ma = sum(c[i][0] * c[i][1] for i in idx_a) / na
    mb = sum(c[i][0] * c[i][1] for i in idx_b) / nb

    def gv(idx, n, m):
        return sum((c[i][0] - 1) * c[i][2] ** 2 + c[i][0] * (c[i][1] - m) ** 2 for i in idx) / (n - 1)
    sp = math.sqrt(((na - 1) * gv(idx_a, na, ma) + (nb - 1) * gv(idx_b, nb, mb)) / (na + nb - 2))
    return (ma - mb) / sp


for k, tgt in [("expl", .09), ("int", -.01), ("diff", .06), ("sum8", .24), ("tot10", .20)]:
    rec("D Table 1 d", f"{k}: focus effect d (Table 1, pooled SD)", tgt, pooledd(tab[k][0], [0, 1], [2, 3]), .006)
rec("D Table 1 d", "sum8: participant-gender d (.48)", .48, pooledd(tab["sum8"][0], [0, 2], [1, 3]), .006)
rec("D Table 1 d", "tot10: participant-gender d (.57)", .57, pooledd(tab["tot10"][0], [0, 2], [1, 3]), .006)
rec("D direction", "A.11: women-focused minus men-focused on explanation focus (predicted > 0)",
    "s4.2: 'no trend in the predicted direction'", round(.2479 - .1824, 4), 0,
    note="+.065 IS in the predicted direction (Table 1 comment also says so) -> s4.2 claim not supported for explanations", verdict="DISCREPANT")
rec("D direction", "A.31: women-focused minus men-focused on relative support (predicted > 0)",
    "s4.2: 'no trend in the predicted direction'", round(-.465 - -.526, 4), 0,
    note="+.061 in predicted direction -> s4.2 claim not supported for the support DV", verdict="DISCREPANT")
rec("D direction", "A.16: women-focused minus men-focused on intervention focus (predicted > 0)", "predicted >0", round(-.183 - -.174, 4), 0,
    note="-.009: opposite sign but ~0", verdict="INFO")
for k, mse in [("sum8", 747.841 / 501), ("tot10", 747.914 / 501)]:
    c = tab[k][0]
    for lab, (a, b) in {"women": (0, 2), "men": (1, 3)}.items():
        diff = c[a][1] - c[b][1]
        se = math.sqrt(mse * (1 / c[a][0] + 1 / c[b][0]))
        t = diff / se
        rec("D exploratory", f"{k}: simple focus effect among {lab} participants (wf minus mf)", "not reported by authors",
            f"diff={diff:.3f}, t(501)={t:.2f}, p={2 * stats.t.sf(abs(t), 501):.4f}", 0, verdict="INFO")

# ---------------------------------------------------------------- E. item table (Table 2 / A.18) & reliability
items = ["Leadership and Career Training", "Mentoring Programs", "Female Role Models", "Recognition of Successful Women",
         "Objective Evaluation Criteria", "Diversity Training", "Work-Life Balance Programs", "Hiring Process Review",
         "Gender Quotas", "Preferential Hiring of Women"]
M = np.array([1.16, .95, 1.50, .87, 1.66, 1.28, 1.98, 1.54, -.01, .41])
SD = np.array([1.72, 1.83, 1.61, 1.85, 1.44, 1.86, 1.38, 1.64, 2.23, 2.01])
PI = np.array([38.75, 31.67, 50.01, 29.04, 55.44, 42.77, 65.94, 51.29, -.40, 13.60])
for it, m, p in zip(items, M, PI):
    rec("E item difficulty", f"{it}: pi vs M/3*100", p, m / 3 * 100, .18)
    rec("E item difficulty", f"{it}: pi vs (M+3)/6*100 [standard 0-100 difficulty for a -3..3 scale]", p, (m + 3) / 6 * 100, .18,
        note="standard formula would give %.1f (informational: the paper's pi follows M/3*100 instead)" % ((m + 3) / 6 * 100), verdict="INFO")
rec("E item difficulty", "pi (Gender Quotas) = -0.40 is impossible for a difficulty index (defined on 0-100)", -0.40, "valid range 0-100", 0, verdict="DISCREPANT",
    note="pi = M/3*100 is a scaled mean, not an item difficulty; 'difficult to solve' wording (text) does not apply to an attitude scale")
rec("E item difficulty", "SD <= sqrt(9-M^2) (bound for a -3..3 variable)", "all items", float(np.min(np.sqrt(9 - M ** 2) - SD)), 0,
    verdict="OK" if np.all(SD <= np.sqrt(9 - M ** 2) + 1e-9) else "DISCREPANT")
S8 = M[:8].sum()
S10 = M.sum()
rec("E scale means", "8-item mean (A.33 1.3688) = sum(M)/8", 1.3688, S8 / 8, .005)
rec("E scale means", "10-item mean (A.35 1.1347) = sum(M)/10", 1.1347, S10 / 10, .005)
rec("E scale means", "A.33/A.35 are item MEANS (range -3..3) but text calls them 'sum scores'", "'sum score'", "mean of items", 0, verdict="DISCREPANT", note="labelling only")
rec("E scale means", "diff score A.31 (-.4941) = mean(women items) - mean(org items)", -.4941, M[:4].mean() - M[4:8].mean(), .005)
A23 = [9.788, 10.00, 9.448, 10.079, 9.287, 9.667, 8.972, 9.412]
A27 = [10.184, 10.396, 9.844, 10.475, 9.683, 10.063, 9.368, 9.808, 11.358, 10.939]
for i, v in enumerate(A23):
    rec("E alpha", f"A.23 scale mean if '{items[i]}' deleted", v, S8 - M[i], .02)
for i, v in enumerate(A27):
    rec("E alpha", f"A.27 scale mean if '{items[i]}' deleted", v, S10 - M[i], .02)
rec("E alpha", "A.25 scale mean if deleted (.408 / -.012) = M of the other item", ".408/-.012", f"{M[9]:.2f}/{M[8]:.2f}", 0,
    verdict="OK" if abs(M[9] - .408) < .006 and abs(M[8] + .012) < .006 else "DISCREPANT")


def alpha_from_deleted(sds, vdel, rit):
    vtot = [v + s ** 2 + 2 * r * s * math.sqrt(v) for s, v, r in zip(sds, vdel, rit)]
    k = len(sds)
    return k / (k - 1) * (1 - sum(s ** 2 for s in sds) / np.mean(vtot)), vtot


vdel8 = [78.144, 76.262, 77.914, 76.279, 85.812, 75.611, 86.206, 79.671]
rit8 = [.696, .708, .764, .697, .536, .718, .549, .676]
a8, vt8 = alpha_from_deleted(SD[:8], vdel8, rit8)
rec("E alpha", "A.22 alpha 8 items (.892) from A.23 item stats", .892, a8, .01, note="implied total var per item: " + ", ".join(f"{v:.1f}" for v in vt8))
rec("E alpha", "var of 8-item total from A.33 SD, (1.26391*8)^2", float(np.mean(vt8)), (1.26391 * 8) ** 2, 3, note="cross-table check A.23 vs A.33")
vdel10 = [133.115, 129.791, 132.942, 129.488, 143.622, 129.254, 143.146, 133.544, 130.838, 127.927]
rit10 = [.674, .711, .733, .709, .493, .712, .534, .698, .529, .679]
a10, vt10 = alpha_from_deleted(SD, vdel10, rit10)
rec("E alpha", "A.26 alpha 10 items (.896) from A.27 item stats", .896, a10, .01, note="implied total var per item: " + ", ".join(f"{v:.1f}" for v in vt10))
rec("E alpha", "var of 10-item total from A.35 SD, (1.27583*10)^2", float(np.mean(vt10)), (1.27583 * 10) ** 2, 4, note="cross-table check A.27 vs A.35")
r2i = .698
rec("E alpha", "A.24 alpha 2 items (.820) from covariance with r_it=.698", .820,
    2 * (1 - (2.23 ** 2 + 2.01 ** 2) / (2.23 ** 2 + 2.01 ** 2 + 2 * r2i * 2.23 * 2.01)), .006)
rec("E alpha", "A.24 standardized alpha (.822) = 2r/(1+r)", .822, 2 * r2i / (1 + r2i), .0015)
rec("E alpha", "A.25 squared multiple corr (.488) = r^2", .488, r2i ** 2, .002)
rec("E alpha", "A.25 scale variance if deleted (4.024/4.972) = SD^2 of the other item", "4.024/4.972", f"{2.01 ** 2:.3f}/{2.23 ** 2:.3f}", 0, verdict="OK")
t2_rit2 = [.70, .71, .76, .70, .54, .72, .55, .68, .70, .70]
t2_rit1 = [.67, .71, .73, .71, .49, .71, .53, .70, .53, .68]
src2 = rit8 + [.698, .698]
src1 = rit10
for i in range(10):
    rec("E Table 2", f"{items[i]}: rit_2 vs A.23/A.25", t2_rit2[i], src2[i], .0051)
    rec("E Table 2", f"{items[i]}: rit_1 vs A.27", t2_rit1[i], src1[i], .0051)

# ---------------------------------------------------------------- F. EFA tables
ev = np.array([5.295, 1.081, .848, .620, .540, .450, .338, .316, .264, .247])
pct = [52.952, 10.814, 8.484, 6.201, 5.396, 4.502, 3.380, 3.157, 2.642, 2.472]
rec("F EFA", "initial eigenvalues sum = 10 items", 10.0, ev.sum(), .01)
for i, (e, pr) in enumerate(zip(ev, pct)):
    rec("F EFA", f"eigenvalue {i + 1}: % of variance", pr, 10 * e, .06)
rec("F EFA", "cumulative % after factor 2 (63.767)", 63.767, np.cumsum(pct)[1], .01)
rec("F EFA", "cumulative % after factor 10 (100)", 100.0, np.cumsum(pct)[-1], .01)
rec("F EFA", "ML extraction cumulative (31.730+25.800)", 57.530, 31.730 + 25.800, .001)
rec("F EFA", "rotation cumulative (38.370+19.160)", 57.530, 38.370 + 19.160, .001)
rec("F EFA", "text 38.37%/19.16% are ROTATED variance shares (eigenvalue shares are 52.95/10.81)", "38.37/19.16", "rotated", 0, verdict="INFO",
    note="not an error, but the eigenvalue>1 criterion and the % quoted refer to different tables")
rec("F EFA", "Bartlett df = p(p-1)/2", 45, 10 * 9 / 2, 0)
L1 = [.717, .695, .792, .691, .566, .699, .558, .631, 0, .442]
L2 = [0, .314, 0, .331, 0, 0, 0, .347, .986, .640]
ss1 = sum(x * x for x in L1)
ss2 = sum(x * x for x in L2)
rec("F EFA", "SS of printed F1 loadings vs rotated SS 3.837", 3.837, ss1, .35, note="printed %.3f (loadings <.30 suppressed): plausible" % ss1)
rec("F EFA", "SS of printed F2 loadings vs rotated SS 1.916", 1.916, ss2, .35, note="printed %.3f; remainder %.3f spread over 5 suppressed loadings (avg |.18|): plausible" % (ss2, 1.916 - ss2))
rec("F EFA", "quota item communality >= .986^2", "<1", .986 ** 2, 0, verdict="INFO",
    note="near-Heywood: factor 2 is essentially the single quota item (r(quota,pref)=.698 ~ .986*.640 + cross-loading product)")
rec("F EFA", "implied quota F1 loading from r(quota,pref)=.698", "suppressed (<.30)", (.698 - .986 * .640) / .442, 0, verdict="INFO")

# ---------------------------------------------------------------- G. original-study figures (internal consistency only; paper not accessible, HTTP 403)
for nm, chi, p_rep, tail in [("S1 explanations", 8.82, .007, 2), ("S1 interventions", 7.96, .006, 2), ("S2 explanations", 2.84, .047, 1),
                             ("S2 interventions", 6.46, .006, 1), ("S2 support diff (chi2<3.21; p>.075)", 3.21, .075, 2)]:
    p2 = stats.chi2.sf(chi, 1)
    pc = p2 / 2 if tail == 1 else p2
    rec("G original (UNVERIFIED)", f"{nm}: chi2={chi}; p vs chi2(1) {'one' if tail == 1 else 'two'}-tailed", p_rep, pc, .002,
        note="WRS2 t3way chi2 is reported without df in the paper; p need not equal chi2(1)",
        verdict=("OK" if abs(pc - p_rep) <= .002 else "NOT_COMPARABLE"))
rec("G original (UNVERIFIED)", "S2 expl one-tailed p=.047 -> two-tailed ~.094 (Table 1)", .094, 2 * .047, .001)
rec("G original (UNVERIFIED)", "S1 N=228 (110+118); S2 N=495 (274+221)", "228/495", f"{110 + 118}/{274 + 221}", 0, verdict="OK")
rec("G original (UNVERIFIED)", "prereg item5 n's (H2: 206/452; H3a: 228/462) vs Table 1 N (228/495)", "206/452/228/462", "228/495", 0,
    verdict="NOT_COMPARABLE", note="cannot be reconciled without the original paper")

cnt = {}
for r in R:
    cnt[r["verdict"]] = cnt.get(r["verdict"], 0) + 1
print("\nSUMMARY", cnt, "n checks =", len(R))
json.dump(dict(summary=cnt, n=len(R), rows=R, python=sys.version, scipy=__import__("scipy").__version__), open(OUT, "w", encoding="utf8"), ensure_ascii=False, indent=1)
