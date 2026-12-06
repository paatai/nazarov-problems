"""Print markdown tables from results/*.json (used to fill computation.md)."""
import glob
import json
import math


def f(x, d=2):
    return f"{x:.{d}f}"


def star():
    d = json.load(open("results/star_example.json"))
    for case in ("A", "B"):
        rows = [r for r in d["rows"] if r["case"] == case]
        print(f"\nstar case {case}")
        print("| n (leaves) | p2 | eps | R | E tau_2 / N | E tau_p2 / N | ratio | ratio / ln n | P(tau_p2 > 3N) |")
        print("|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            print(f"| {r['n']} | {f(r['p2'])} | {r['eps']:.4g} | {r['R']} | {f(r['Etau2_over_N'],4)} ± {f(r['se2'],4)} | "
                  f"{f(r['Etaup2_over_N'],3)} ± {f(r['sep2'],3)} | {f(r['ratio'],3)} ± {f(r['ratio_se'],3)} | "
                  f"{f(r['ratio']/math.log(r['n']),3)} | {f(r['frac_tau_gt_3N'],3)} |")
        fit = d["fits"][case]
        print(f"fit: ratio = {f(fit['a'],3)}(±{f(fit['a_se'],3)}) + {f(fit['b'],3)}(±{f(fit['b_se'],3)}) ln n, chi2 {f(fit['chi2'],1)}/{fit['dof']}")


def broadcast():
    for fn in sorted(glob.glob("results/broadcast_*.json")):
        d = json.load(open(fn))
        print(f"\nbroadcast {d['set']}  K={d['K']} A={d['A']}  hub amplitudes p1 {f(d['hub_amp'][0],4)}  p2 {f(d['hub_amp'][1],4)}")
        print("| M | n | R | E tau_p1 / n | E tau_p2 / n | ratio | ln M + 0.577 | P(tau_p1 = T_s) |")
        print("|---|---|---|---|---|---|---|---|")
        for r in d["rows"]:
            ts = r.get("frac_tau1_eq_Ts")
            print(f"| {r['M']} | {r['n']} | {r['R']} | {f(r['Etau1_over_n'],3)} ± {f(r['se1'],3)} | {f(r['Etau2_over_n'],2)} ± {f(r['se2'],2)} | "
                  f"{f(r['ratio'],2)} ± {f(r['ratio_se'],2)} | {f(r['pred_lnM_gamma'],2)} | {'—' if ts is None else f(ts,3)} |")
        if d["fit"]:
            ft = d["fit"]
            print(f"fit: ratio = {f(ft['a'],2)}(±{f(ft['a_se'],2)}) + {f(ft['b'],3)}(±{f(ft['b_se'],3)}) ln M, chi2 {f(ft['chi2'],1)}/{ft['dof']}")


def broom():
    for fn in sorted(glob.glob("results/broom_*.json")):
        d = json.load(open(fn))
        print(f"\nbroom {d['set']} rho={d['rho']} hub0={d['hub0']} L=ceil(n^{d['lexp']})  locks p1 {f(d['lock'][0],4)} p2 {f(d['lock'][1],4)}")
        print("| n | L | R | E tau_p1 / N | E tau_p2 / N | min / median / max of tau_p2 / N | ratio |")
        print("|---|---|---|---|---|---|---|")
        for r in d["rows"]:
            print(f"| {r['n']} | {r['L']} | {r['R']} | {f(r['Etau1_over_N'],2)} ± {f(r['se1'],2)} | {f(r['Etau2_over_N'],1)} ± {f(r['se2'],1)} | "
                  f"{f(r['min_tau2_over_N'],1)} / {f(r['median_tau2_over_N'],1)} / {f(r['max_tau2_over_N'],1)} | {f(r['ratio'],1)} ± {f(r['ratio_se'],1)} |")
        if d["fit"]:
            a = d["fit"]["log_Etau2_over_N"]
            b = d["fit"]["log_ratio"]
            print(f"log-log fits: E tau_p2/N ~ n^{f(a['slope'],3)}(±{f(a['slope_se'],3)}) chi2 {f(a['chi2'],1)}; "
                  f"ratio ~ n^{f(b['slope'],3)}(±{f(b['slope_se'],3)}) chi2 {f(b['chi2'],1)} (dof {d['fit']['dof']})")


def survey(k=8):
    for fn in sorted(glob.glob("results/survey_*.json")):
        d = json.load(open(fn))
        rows = [r for r in d["rows"] if r["ratio"] == r["ratio"]]
        print(f"\nsurvey {fn}: {len(rows)} cells, {len(d.get('censored', []))} censored")
        print("top forward:")
        for r in sorted(rows, key=lambda r: -r["ratio"])[:k]:
            print(f"| {r['family']} | {r['par']} | {r['profile']} | {r['n']} | {r['R']} | {f(r['ratio'],2)} ± {f(r['ratio_se'],2)} |")
        print("top reverse (E tau_p1 / E tau_p2):")
        for r in sorted(rows, key=lambda r: r["ratio"])[:k]:
            print(f"| {r['family']} | {r['par']} | {r['profile']} | {r['n']} | {r['R']} | {r['Etau_p1']:.4g} | {r['Etau_p2']:.4g} | {1/r['ratio']:.3g} |")
        for c in d.get("censored", []):
            print(f"censored: {c['family']} {c['par']} {c['profile']} n={c['n']} cap {c['cap']:.0e} p1 {c['pilot_p1']} p2 {c['pilot_p2']}")


if __name__ == "__main__":
    import sys
    what = sys.argv[1:] or ["star", "broadcast", "broom", "survey"]
    for w in what:
        globals()[w]()
