"""Estimates with error bars from results/mc_<tag>.npz (several tags are pooled).  Usage: python3 analyze.py [TAG ...]
All errors are 1-sigma, computed from the between-sample variation (samples are independent; points within a
sample are correlated, so ratio estimators use the delta method on per-sample totals).  For events never observed
the one-sided 95% Poisson upper bound 3.0/exposure is reported."""
import os
import sys

sys.dont_write_bytecode = True

import json
import math
import numpy as np
from scipy import integrate

HERE = os.path.dirname(os.path.abspath(__file__))
TAGS = sys.argv[1:] or ["main"]
TAG = "+".join(TAGS)
parts, exjs = [], []
for t in TAGS:
    parts.append(dict(np.load(os.path.join(HERE, "results", f"mc_{t}.npz"))))
    with open(os.path.join(HERE, "results", f"mc_{t}_examples.json")) as fh:
        exjs.append(json.load(fh))
assert len({(e["params"]["R"], e["params"]["Rint"], e["params"]["Rw"]) for e in exjs}) == 1
common = set.intersection(*[set(p) for p in parts])
d = {k: np.concatenate([p[k] for p in parts]) for k in common}
assert len(np.unique(d["seed"])) == len(d["seed"])
V2KEYS = ["cyc_bad_zero", "cyc_bad_zero_ms", "cyc_bad_max", "M_sector_mismatch", "n_res_all", "n_loop_all",
          "n_multi_pairs_all", "n_M_gt_deg"]
d2 = {k: np.concatenate([p[k] for p in parts if k in p]) for k in V2KEYS if any(k in p for p in parts)}
P = dict(exjs[0]["params"])
P["runs"] = [dict(tag=t, seed0=e["params"]["seed0"], nsamp=e["n_samples"], v2=e["params"].get("v2", False))
             for t, e in zip(TAGS, exjs)]
Rw = P["Rw"]
A = math.pi * Rw ** 2
n = len(d["seed"])
out = dict(tag=TAG, params=P, n_samples=n, window_area=A)


def mean_se(x):
    x = np.asarray(x, float)
    return float(x.mean()), float(x.std(ddof=1) / math.sqrt(len(x)))


def ratio(x, y):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    r = x.sum() / y.sum()
    res = x - r * y
    se = math.sqrt(np.sum(res ** 2) / (len(x) * (len(x) - 1))) / y.mean()
    return float(r), float(se)


def fmt(v, se, k=4):
    return f"{v:.{k}f} ± {se:.{k}f}"


nz, ns, nm = d["nz"], d["ns"], d["nm"]
tot = dict(zeros=int(nz.sum()), saddles=int(ns.sum()), maxima=int(nm.sum()), saddles_resolved=int(d["ns_ok"].sum()))
out["totals"] = tot

# ---- intensities
I = {}
for name, x, th in (("zeros", nz, 1 / math.pi), ("saddles", ns, 4 / (3 * math.pi)), ("maxima", nm, 1 / (3 * math.pi))):
    m, se = mean_se(x / A)
    I[name] = dict(est=m, se=se, theory=th, z=(m - th) / se)
I["saddles/zeros"] = dict(zip(("est", "se"), ratio(ns, nz)), theory=4 / 3)
I["maxima/zeros"] = dict(zip(("est", "se"), ratio(nm, nz)), theory=1 / 3)
out["intensities"] = I

# ---- zeros: S and N
ES = ratio(d["S_sum"], nz)
EN = ratio(d["N_sum"], nz)
ES2 = ratio(d["S2_sum"], nz)
EN2 = ratio(d["N2_sum"], nz)
hS = d["hS"].sum(0)
hN = d["hN"].sum(0)
zer = dict(E_S=dict(est=ES[0], se=ES[1], theory=8 / 3), E_N=dict(est=EN[0], se=EN[1], conjectured_NSV=8 / 3),
           E_S_minus_N=int(d["S_sum"].sum() - d["N_sum"].sum()), n_zero_N_lt_S=int(d["n_zero_N_lt_S"].sum()),
           Var_S=ES2[0] - ES[0] ** 2, Var_N=EN2[0] - EN[0] ** 2,
           E_S_via_2ns_over_nz=dict(zip(("est", "se"), ratio(2 * ns, nz))))
zer["P_S"] = {int(k): dict(zip(("est", "se"), ratio(d["hS"][:, k], nz))) for k in range(len(hS)) if hS[k] > 0}
zer["P_N_gt"] = {}
for k in range(0, 9):
    x = d["hN"][:, k + 1:].sum(1)
    zer["P_N_gt"][k] = dict(zip(("est", "se"), ratio(x, nz)), count=int(x.sum()))
zer["P_pendant(S=1)"] = dict(zip(("est", "se"), ratio(d["n_pendant"], nz)))
out["zeros"] = zer

# ---- saddles: loops, double edges, dual loops
nres = d["ns_ok"]
sad = dict(n_resolved=int(nres.sum()), n_loop=int(d["n_loop"].sum()), n_double_edge_saddles=int(d["n_multi"].sum()),
           loop_upper95=3.0 / nres.sum(), double_upper95=3.0 / nres.sum(),
           zero_S_ne_N_upper95=3.0 / nz.sum(),
           dual_loop=dict(zip(("est", "se"), ratio(d["n_dloop"], nres))),
           dual_multi=dict(zip(("est", "se"), ratio(d["n_dmulti"], nres))))
out["saddles"] = sad

# ---- maxima: deg and M
Edeg = ratio(d["deg_sum"], nm)
EM = ratio(d["M_sum"], nm)
Edeg2 = ratio(d["deg2_sum"], nm)
EM2 = ratio(d["M2_sum"], nm)
hdeg = d["hdeg"].sum(0)
hM = d["hM"].sum(0)
hdM = d["hdM"].sum(0)
mx = dict(E_deg=dict(est=Edeg[0], se=Edeg[1], theory=8.0), E_M=dict(est=EM[0], se=EM[1], conjectured=8.0),
          E_deg_minus_M=dict(zip(("est", "se"), ratio(d["deg_sum"] - d["M_sum"], nm))),
          Var_deg=Edeg2[0] - Edeg[0] ** 2, Var_M=EM2[0] - EM[0] ** 2,
          P_M_lt_deg=dict(zip(("est", "se"), ratio(d["n_M_lt_deg"], nm))),
          hist_deg_minus_M={int(k): int(v) for k, v in enumerate(hdM) if v},
          n_deg1=int(d["n_deg1"].sum()), n_deg2=int(d["n_deg2"].sum()), deg12_upper95=3.0 / nm.sum(),
          min_deg=int(np.nonzero(hdeg)[0].min()), max_deg=int(np.nonzero(hdeg)[0].max()),
          min_M=int(np.nonzero(hM)[0].min()), max_M=int(np.nonzero(hM)[0].max()))
mx["P_deg"] = {int(k): dict(zip(("est", "se"), ratio(d["hdeg"][:, k], nm))) for k in range(len(hdeg)) if hdeg[k]}
mx["P_M_gt"] = {}
for k in range(2, 21):
    x = d["hM"][:, k + 1:].sum(1)
    mx["P_M_gt"][k] = dict(zip(("est", "se"), ratio(x, nm)), count=int(x.sum()))
mx["P_deg_gt"] = {}
for k in range(2, 21):
    x = d["hdeg"][:, k + 1:].sum(1)
    mx["P_deg_gt"][k] = dict(zip(("est", "se"), ratio(x, nm)), count=int(x.sum()))
out["maxima"] = mx

# ---- validation
V = {}
for k in ("wind_f_minus_nz", "wind_F_minus_sm", "n_cell_mismatch_crit_final", "n_cell_mismatch_zero", "n_winding_bad",
          "nflag", "n_zcap_fail", "n_mcap_fail", "n_sep_fail", "n_sep_escaped", "n_sep_long", "z_incomplete"):
    V[k] = dict(n_samples_nonzero=int(np.sum(d[k] != 0)), total=int(np.sum(np.abs(d[k]))))
V["n_cell_mismatch_crit_before_refinement"] = int(d["n_cell_mismatch_crit"].sum())
V["n_refined_cells"] = int(d["n_refined_cells"].sum())
for k in ("S_total_check", "deg_total_check", "euler"):
    m, se = mean_se(d[k])
    V[k] = dict(mean=m, se=se, sd=float(np.std(d[k], ddof=1)))
V["min_dist_separatrix_to_other_saddle"] = float(d["min_md"].min())
hl = d["hlogmd"].sum(0)
V["hist_log10_min_dist"] = {f"{-10 + 0.5 * i:.1f}": int(v) for i, v in enumerate(hl) if v}
V["dz_max"] = float(d["dz_max"].max())
V["dm_max"] = float(d["dm_max"].max())
dzh = d["dz_hist"].sum(0)
dmh = d["dm_hist"].sum(0)
edges = np.arange(0, 8.25, 0.25)
V["frac_zero_edges_longer_than"] = {L: float(dzh[edges[:-1] >= L].sum() / dzh.sum()) for L in (3.0, 4.0, 5.0, 6.0)}
V["frac_max_edges_longer_than"] = {L: float(dmh[edges[:-1] >= L].sum() / dmh.sum()) for L in (3.0, 4.0, 5.0, 6.0)}
V["margin"] = P["Rint"] - Rw


def pD(D):
    return 0.6 * 8 * abs(D) / (3 - D) ** 3


hD = d["hD"].sum(0).astype(float)
bins = np.linspace(-5, 1, len(hD) + 1)
pb = np.array([integrate.quad(pD, bins[i], bins[i + 1])[0] for i in range(len(hD))])
pb[0] += integrate.quad(pD, -np.inf, -5)[0]
exp_ = pb * hD.sum()
chi2 = float(np.sum((hD - exp_) ** 2 / exp_))
V["palm_D"] = dict(n=int(hD.sum()), chi2=chi2, dof=len(hD) - 1,
                   frac_max_obs=float(hD[bins[:-1] >= 0].sum() / hD.sum()), frac_max_theory=0.2,
                   P_absD_lt_0p1_obs=float(hD[(bins[:-1] >= -0.1) & (bins[:-1] < 0.1)].sum() / hD.sum()),
                   P_absD_lt_0p1_theory=float(integrate.quad(pD, -0.1, 0.1)[0]))
ha = d["hang"].sum(0).astype(float)
V["angle_uniformity"] = dict(chi2=float(np.sum((ha - ha.mean()) ** 2 / ha.mean())), dof=len(ha) - 1)
for k in ("z_ann", "s_ann", "m_ann"):
    h = d[k].sum(0).astype(float)
    V[k] = dict(counts=h.astype(int).tolist(), rel_dev=((h - h.mean()) / h.mean()).round(5).tolist())
V["mean_time_per_sample_s"] = float(d["t_total"].mean())
with open(os.path.join(HERE, "results", "validation.json")) as fh:
    V["single_sample_validation"] = json.load(fh)
if d2:
    V["v2_runs"] = {k: int(np.sum(v)) for k, v in d2.items()}
    V["v2_runs"]["n_samples"] = int(len(d2["n_res_all"]))
    V["v2_runs"]["loop_or_double_upper95_all_resolved"] = 3.0 / max(int(np.sum(d2["n_res_all"])), 1)
out["validation"] = V
out["example_counts"] = [e["params"].get("example_counts_total") for e in exjs]
allres = int(d["ns_ok"].sum()) if not d2 else int(d2["n_res_all"].sum())
out["saddles"]["exposure_note"] = ("window saddles (all runs) = %d; all resolved saddles in v2 runs = %d"
                                   % (int(d["ns_ok"].sum()), allres if d2 else 0))

with open(os.path.join(HERE, "results", f"summary_{TAG}.json"), "w") as fh:
    json.dump(out, fh, indent=1)

# ---- printout
print(f"samples {n}, window radius {Rw}, totals {tot}")
for k, v in I.items():
    print(f"  {k:15s} {fmt(v['est'], v['se'], 5)}   theory {v['theory']:.5f}")
print(f"E S = {fmt(*ES)}   E N = {fmt(*EN)}   (8/3 = {8/3:.4f});  sum(S-N) = {zer['E_S_minus_N']}")
print(f"Var S = {zer['Var_S']:.4f}, Var N = {zer['Var_N']:.4f};  2 ns/nz = {fmt(*ratio(2 * ns, nz))}")
print("P(S=k):", {k: round(v['est'], 6) for k, v in zer["P_S"].items()})
print("P(N>k):", {k: f"{v['est']:.3e}±{v['se']:.1e} ({v['count']})" for k, v in zer["P_N_gt"].items()})
print(f"loops {sad['n_loop']}, double-edge saddles {sad['n_double_edge_saddles']} among {sad['n_resolved']} resolved "
      f"saddles; 95% upper bound per saddle {sad['loop_upper95']:.2e}")
print(f"dual loops (bridges) per saddle {fmt(*ratio(d['n_dloop'], nres), 5)}; P(S=1) {fmt(*ratio(d['n_pendant'], nz), 5)}")
print(f"E deg = {fmt(*Edeg)}  E M = {fmt(*EM)}  E(deg-M) = {fmt(*ratio(d['deg_sum'] - d['M_sum'], nm))}  "
      f"P(M<deg) = {fmt(*ratio(d['n_M_lt_deg'], nm))}")
print(f"Var deg {mx['Var_deg']:.3f}  Var M {mx['Var_M']:.3f}  deg range [{mx['min_deg']},{mx['max_deg']}]  "
      f"M range [{mx['min_M']},{mx['max_M']}]  deg-M hist {mx['hist_deg_minus_M']}")
print("P(deg=k):", {k: round(v['est'], 5) for k, v in mx["P_deg"].items()})
print("P(M>m):", {k: f"{v['est']:.3e}±{v['se']:.1e} ({v['count']})" for k, v in mx["P_M_gt"].items()})
print("P(deg>m):", {k: f"{v['est']:.3e}±{v['se']:.1e} ({v['count']})" for k, v in mx["P_deg_gt"].items()})
print(f"deg1 {mx['n_deg1']} deg2 {mx['n_deg2']} of {tot['maxima']} maxima; 95% bound {mx['deg12_upper95']:.2e}")
print("validation:")
for k, v in V.items():
    if k != "single_sample_validation":
        print("  ", k, v)
