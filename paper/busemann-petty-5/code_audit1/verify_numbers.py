"""Paper audit 1: recompute every number quoted in Section 5 of main.tex from the stored outputs in ../code.

Reads only the JSON/TXT outputs of the paper's scripts (no recomputation of the bodies themselves; the scripts were rerun
separately and their outputs are byte-identical to the stored ones).  Written independently of writer_checks.py.
Run:  python3 -B verify_numbers.py  >  verify_numbers.txt
"""
import json
import math
import os
import re

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")


def load(name):
    with open(os.path.join(CODE, name)) as f:
        return json.load(f)


def line(label, value, quoted):
    print(f"{label:78s} computed {value:<28} paper: {quoted}")


print("=== 5.1 Model and validation (test_rev.json) ===")
t = load("test_rev.json")
ell = {k: v for k, v in t.items() if k.startswith("ellipse") and not k.startswith("ellipse a=1 b=1")}
line("max BP5 residual, ellipsoids (1,2),(2,1/2), n=2.5,3,4,5", f"{max(ell.values()):.4e}", "at most 1.0e-7")
line("argmax", max(ell, key=ell.get), "")
line("ball residual (a=b=1), max over n", f"{max(v for k, v in t.items() if k.startswith('ellipse a=1 b=1')):.2e}", "-")
line("cylinder A(alpha<=pi/4) error", f"{t['cylinder R^3 A(alpha<=pi/4) err']:.3e}", "3e-9")
line("cylinder A(pi/2) - 4/pi", f"{t['cylinder R^3 A(pi/2) - 4/pi']:.3e}", "3.3e-6")
line("T(ellipse 1x2), n=3 / n=4", f"{t['T(ellipse 1x2) normalised, n=3: max|rho-1|']:.3e} / "
     f"{t['T(ellipse 1x2) normalised, n=4: max|rho-1|']:.3e}", "7.7e-8 for n=3,4")

print("\n=== 5.2 Iteration (rev_iterate_3.0_4.0.json) ===")
r = load("rev_iterate_3.0_4.0.json")
for n in ("3.0", "4.0"):
    runs = {k: v for k, v in r.items() if k.startswith(f"n={n} ")}
    print(f"n={n}: {len(runs)} runs")
    line("  max residual after 40 steps", f"{max(v['last']['res'] for v in runs.values()):.4e}",
         "4.0e-6 (n=3), 7.0e-10 (n=4)")
    line("  max distance to ball after 40 steps", f"{max(v['last']['dist'] for v in runs.values()):.3e}", "(converge to ball)")
    line("  convex at step 5 / step 40 (all?)", f"{all(v['after5']['convex'] for v in runs.values())} / "
         f"{all(v['last']['convex'] for v in runs.values())}", "passes for all runs")
    bad0 = [k.split(' ', 1)[1] for k, v in runs.items() if not v['first']['convex']]
    line("  number failing convexity test at step 0", f"{len(bad0)}", "seven in each dimension")
    print("    failing at step 0:", bad0)
    cyl = runs[f"n={n} cylinder"]["res_trace"]
    ratios = [cyl[i + 1] / cyl[i] for i in range(len(cyl) - 1)]
    print("    cylinder res_trace (every 5 steps):", cyl)
    print("    cylinder 5-step ratios:", [round(x, 4) for x in ratios])
    nn = float(n)
    line("  (3/(n+1))^5", f"{(3 / (nn + 1)) ** 5:.4f}", "0.23-0.24 ~ (3/4)^5 (n=3); ~0.078 ~ (3/5)^5 (n=4)")

print("\n=== 5.3 Least squares (newton_rev.json) ===")
nr = load("newton_rev.json")
conv = {k: v for k, v in nr.items() if v["res"] < 1e-12}
stall = {k: v for k, v in nr.items() if v["res"] >= 1e-12}
line("runs / reaching residual < 1e-12", f"{len(nr)} / {len(conv)}", "30 / 28")
line("max residual of converged runs", f"{max(v['res'] for v in conv.values()):.3e}", "at most 4.4e-16")
line("max ell_dist of converged runs", f"{max(v['ell_dist'] for v in conv.values()):.3e}", "(reach the ball)")
for k, v in stall.items():
    line(f"  stalled {k}", f"res={v['res']:.3e} nfev={v['nfev']}", "6.7e-3 (n=3), 8.1e-3 (n=4); max nfev")
line("amplitudes", str(sorted(set(v["amp"] for v in nr.values()))), "0.03, 0.08, 0.15")
line("number of coefficients", str(len(next(iter(nr.values()))["c"])), "8")

print("\n=== 5.4 Volume product ===")
sr = load("santalo_random.json")
ly = load("lyapunov_test.json")
s3 = load("santalo_3d.json")
is_ell = lambda k: k.split(" ", 1)[1].startswith("ellipse")
sr_ne = {k: v for k, v in sr.items() if not is_ell(k)}
sr_e = {k: v for k, v in sr.items() if is_ell(k)}
line("santalo_random non-ellipsoidal cases (56 bodies x 4 dims)", str(len(sr_ne)), "56 x 4 = 224")
line("dimensions in santalo_random", str(sorted(set(k.split()[0] for k in sr_ne))), "n=3,4,5,6")
line("lyapunov cases (16 bodies x 2 dims)", str(len(ly)), "16 x 2 = 32")
rev_cases = {**{("SR", k): v for k, v in sr_ne.items()}, **{("LY", k): v for k, v in ly.items()}}
line("revolution cases total", str(len(rev_cases)), "256")
dups = [(k, ly[k], sr[k]) for k in ly if k in sr]
for k, a, b in dups:
    print(f"    duplicate name {k:22s} LY Psi_K={a['Psi_K']:.10f} SR Psi_K={b['Psi_K']:.10f}  "
          f"LY Psi_IK={a['Psi_IK']:.10f} SR Psi_IK={b['Psi_IK']:.10f}")
line("duplicates (same name in both lists)", str(len(dups)), "4 (cylinder, double cone in R^3, R^4) -> 252 distinct")
margins = {kk: v["Psi_IK"] - v["Psi_K"] for kk, v in rev_cases.items()}
line("all revolution margins positive", str(all(m > 0 for m in margins.values())), "in every case")
kmin = min(margins, key=margins.get)
line("smallest revolution margin", f"{margins[kmin]:.3e} at {kmin}", "3.8e-7, band eps=2e-4 w=0.08, R^3")
line("  its own deficit 1 - Psi(K)", f"{1 - rev_cases[kmin]['Psi_K']:.3e}", "4.5e-7")
srt = sorted(margins.items(), key=lambda kv: kv[1])[:4]
print("    four smallest margins:", [(k[1], f"{m:.3e}") for k, m in srt])
line("ellipsoid controls max |Psi(IK)-Psi(K)|", f"{max(abs(v['Psi_IK'] - v['Psi_K']) for v in sr_e.values()):.3e}",
     "<= 5.2e-9")
line("ellipsoid controls max |Psi(K)-1|", f"{max(abs(v['Psi_K'] - 1) for v in sr_e.values()):.3e}", "-")

print("  3D bodies not of revolution (santalo_3d.json):")
quoted = {"cube": (0.6079, 0.8103), "octahedron": (0.6079, 0.7372), "cuboctahedron": (0.7599, 0.8627),
          "hexagonal_prism": (0.6839, 0.8702), "l1.2": (0.8230, 0.8915), "l1.5": (0.9554, 0.9747),
          "l3": (0.9554, 0.9775), "l6": (0.8230, 0.9137), "cylinder": (0.7500, 0.8964)}
for k, v in s3.items():
    q = quoted.get(k)
    print(f"    {k:22s} Psi_K={v['Psi_K']:.4f} Psi_IK={v['Psi_IK']:.4f} margin={v['Psi_IK'] - v['Psi_K']:.4f}"
          + (f"   paper: {q[0]:.4f} -> {q[1]:.4f}  match={round(v['Psi_K'], 4) == q[0] and round(v['Psi_IK'], 4) == q[1]}"
             if q else ""))
ne3 = {k: v for k, v in s3.items() if k not in ("ball",) and not k.startswith("ellipsoid")}
line("3D non-ellipsoidal cases", str(len(ne3)), "15")
rp = [v["Psi_IK"] - v["Psi_K"] for k, v in s3.items() if k.startswith("random_polytope")]
line("random polytopes: number, margin range", f"{len(rp)}, [{min(rp):.4f}, {max(rp):.4f}]", "six, between 0.13 and 0.18")
line("min margin over 3D non-ellipsoidal cases", f"{min(v['Psi_IK'] - v['Psi_K'] for v in ne3.values()):.4f}",
     "all margins exceed 0.019")
ctrl = [abs(s3[k][f] - 1) for k in s3 if k == "ball" or k.startswith("ellipsoid") for f in ("Psi_K", "Psi_IK")]
line("ball/ellipsoid controls max |Psi-1|", f"{max(ctrl):.3e}", "2.1e-4, upward bias")
print("    controls:", {k: s3[k] for k in s3 if k == "ball" or k.startswith("ellipsoid")})
line("cylinder 3D vs revolution (lyapunov n=3) |dPsi_K|, |dPsi_IK|",
     f"{abs(s3['cylinder']['Psi_K'] - ly['n=3.0 cylinder']['Psi_K']):.2e}, "
     f"{abs(s3['cylinder']['Psi_IK'] - ly['n=3.0 cylinder']['Psi_IK']):.2e}", "to 1.4e-4")
line("cylinder 3D vs revolution (santalo_random n=3)",
     f"{abs(s3['cylinder']['Psi_K'] - sr['n=3.0 cylinder']['Psi_K']):.2e}, "
     f"{abs(s3['cylinder']['Psi_IK'] - sr['n=3.0 cylinder']['Psi_IK']):.2e}", "")
line("all 3D margins positive", str(all(v['Psi_IK'] > v['Psi_K'] for v in ne3.values())), "yes")
total = len(rev_cases) + len(ne3)
distinct = len(rev_cases) - len(dups) + len(ne3) - 1  # the 3D cylinder is the revolution cylinder in R^3
line("total cases / distinct (3D cylinder = revolution cylinder)", f"{total} / {distinct}", "271 / 266")
line("exact Psi of cube, octahedron = 6/pi^2", f"{6 / math.pi ** 2:.5f}", "0.6079")
line("exact Psi of cylinder B^2x[-1,1] = 3/4", "0.75000", "0.7500")

print("\n  deficit ratios (1-Psi(IK))/(1-Psi(K)) over cases with 1-Psi(K) > 1e-3:")
allc = {**{("SR",) + (k,): v for k, v in sr_ne.items()}, **{("LY",) + (k,): v for k, v in ly.items()},
        **{("3D", "n=3.0 " + k): v for k, v in ne3.items()}}
for n in ("3.0", "4.0", "5.0", "6.0"):
    rows = {k: v for k, v in allc.items() if k[1].startswith(f"n={n} ") and 1 - v["Psi_K"] > 1e-3}
    ratio = {k: (1 - v["Psi_IK"]) / (1 - v["Psi_K"]) for k, v in rows.items()}
    rows_rev = {k: x for k, x in ratio.items() if k[0] != "3D"}
    kk = max(ratio, key=ratio.get)
    kr = max(rows_rev, key=rows_rev.get)
    print(f"    n={n}: cases={len(rows)}  max ratio (all) = {ratio[kk]:.4f} at {kk}   max ratio (revolution) = "
          f"{rows_rev[kr]:.4f} at {kr}")
print("    paper: 0.670 in R^3 (octahedron); revolution 0.601, 0.392, 0.282, 0.216 for n=3,4,5,6")
expo = {k: math.log(v["Psi_IK"]) / math.log(v["Psi_K"]) for k, v in allc.items()
        if k[1].startswith("n=3.0 ") and 1 - v["Psi_K"] > 1e-3}
ke = max(expo, key=expo.get)
line("max exponent log Psi(IK)/log Psi(K), R^3, deficit > 1e-3", f"{expo[ke]:.4f} at {ke}", "at most 0.613")
expo_all = {k: math.log(v["Psi_IK"]) / math.log(v["Psi_K"]) for k, v in allc.items() if k[1].startswith("n=3.0 ")}
ke2 = max(expo_all, key=expo_all.get)
line("max exponent, R^3, all cases", f"{expo_all[ke2]:.4f} at {ke2}", "")
print("    9/(n+1)^2:", [round(9 / (n + 1) ** 2, 4) for n in (3, 4, 5, 6)], "  paper: 0.5625, 0.36, 0.25, 0.184")

print("\n=== 5.5 Banach-Mazur (lyapunov_test.json) ===")
for n in ("3.0", "4.0"):
    v = ly[f"n={n} band_eps2e-4_w0.08"]
    print(f"    n={n} band eps=2e-4 w=0.08: d_K - 1 = {v['d_K'] - 1:.3e}, d_IK - 1 = {v['d_IK'] - 1:.3e}")
print("    paper: 1+1.92e-4 for K; 1+3.04e-4 (n=3), 1+4.1e-4 (n=4) for IK")
inc = [k for k, v in ly.items() if v["d_IK"] > v["d_K"]]
print("    cases where d(IK) > d(K):", inc)

print("\n=== 5.6 Checks of the proofs (text outputs) ===")
for name in ("kink_formula_check.txt", "r1_check.txt", "r3_reduction_check.txt", "r6_check.txt",
             "jet_recursion_check.txt", "r4_jets.txt"):
    with open(os.path.join(CODE, name)) as f:
        txt = f.read()
    print(f"--- {name}: {len(txt.splitlines())} lines; numbers of the form x.xe-yy: "
          f"{sorted(set(re.findall(r'[0-9]\.[0-9]+e-[0-9]+', txt)))[:12]}")
