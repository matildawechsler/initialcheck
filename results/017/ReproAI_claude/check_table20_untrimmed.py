"""Independent check of v2 Table 20 Panel B (food expenditure WITHOUT trimming) and Table 4 Panel B (1% trimming).
Reuses the Oct-2026 Python reimplementation (ReproAI/R2 Veer/ReproAI/reproduce) of the authors' Stata specification."""
import sys, numpy as np
sys.path.insert(0, r"C:\Users\[user].[host]\[claude-code]\ReproAI\R2 Veer\ReproAI\reproduce")
import table4
from data_utils import load_women, ols_fe, wald_eq
df, _ = load_women()
controls = ["district1", "district2", "district3"]
for label, trim in [("1% trimming (BJZ24 Table 4)", True), ("NO trimming (v2 Table 20)", False)]:
    d = df.copy()
    orig = table4.build_panel_b
    if not trim:
        # same as build_panel_b but without the 99th-percentile NaN step
        import types
        src = d.copy()
        src["Ew_growmoreveg_12mo"] = src["Ew_change_crops_how1"]; src.loc[src["Ew_change_crops"] == 0, "Ew_growmoreveg_12mo"] = 0
        src["Ew_num_adults"] = src["Ew_num_adults"].replace(18, np.nan)
        src["Ehh_num_member"] = src["Ew_num_adults"] + 0.5 * src["Em_hhkids_num"]
        src["hh_num_member"] = src["w_num_adults"] + 0.5 * src["w_numkids18"]
        src["Ew_exp_meats"] = src["Ew_last7d_meats"] / src["Ehh_num_member"]; src["Ew_exp_rice"] = src["Ew_last7d_rice"] / src["Ehh_num_member"]
        src["Ew_exp_protein"] = src["Ew_exp_meats"]; src["w_exp_protein"] = src["w_mtfs_own"] / src["hh_num_member"]
        src["w_rice_7d"] = (src["w_last6m_rice"] / 181) * 7; src["w_exp_rice"] = src["w_rice_7d"] / src["hh_num_member"]
        db = src
    else:
        db = table4.build_panel_b(d)
    print("==", label)
    for y in ["w_exp_rice", "w_exp_protein"]:
        r = ols_fe(db, f"E{y}", ["wemp", "whn", "mhn"], fe="stratum", cluster="villageid", controls=controls + [y])
        c = db[(db.control == 1)][f"E{y}"].dropna()
        print(f" {y}: N={r['_N']}", " | ".join(f"{t}: {r[t]['b']:.3f} ({r[t]['se']:.3f}) p={r[t]['p']:.3f}" for t in ["wemp", "whn", "mhn"]))
        for a, b in [("whn", "wemp"), ("wemp", "mhn"), ("whn", "mhn")]:
            print("    p(", a, "=", b, ") =", round(wald_eq(r, a, b)[1], 3))
