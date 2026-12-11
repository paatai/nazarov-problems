"""Paper audit 1 of version 5: compare the numbers quoted in Section 8.4 (and Corollary 8.14(b))
of main.tex with the stored outputs in code/. Parsing only; no new computation.
Usage: python3 check_sec84_numbers.py"""
import os
import re

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")


def read(name):
    with open(os.path.join(CODE, name)) as fh:
        return fh.read()


results = []


def check(label, ok):
    results.append((label, ok))
    print(("ok    " if ok else "FAIL  ") + label)


# --- check_F1_outside_mass_output.txt (sixth write-up) ---------------------------------------
F = read("check_F1_outside_mass_output.txt")
rows = re.findall(r"K=(\S+), U=(.+?)\s+n=\s*(\d+) lam=([\d.]+)\s+Out/\|U\|=([\d.]+) \(\+-([\d.]+)\)\s+"
                  r"Out/\(\(1-lam\)\|U\|\)=([\d.]+)", F)
tab = {}
for K, U, n, lam, q, pm, r in rows:
    tab[(K, U.strip(), int(n), float(lam))] = (float(q), float(pm), float(r))

for lam, lo, hi in ((0.5, 0.599, 0.669), (0.75, 0.542, 0.573), (0.9, 0.520, 0.536), (0.99, 0.497, 0.519)):
    vals = [tab[("cube", "cube", n, lam)][2] for n in (1, 2, 5, 20, 200)]
    check("cube in cube, lam=%.2f: ratio range [%.3f, %.3f] (paper %.3f..%.3f)" % (lam, min(vals), max(vals), lo, hi),
          abs(min(vals) - lo) < 1e-9 and abs(max(vals) - hi) < 1e-9)
q, pm, r = tab[("cube", "cube", 1, 0.99)]
print("      note: lam=0.99 printed +- (two standard errors) of Out/|U| is %.4f, i.e. %.3f in the ratio" % (pm, pm / 0.01))

for n, s in zip((2, 5, 20, 100), ("0.292", "0.182", "0.0148", "0.0000")):
    v = tab[("ball", "ball", n, 0.5)][0]
    d = len(s.split(".")[1])
    check("Euclidean ball, lam=0.5, n=%d: %.4f -> %s" % (n, v, s), ("%.*f" % (d, v)) == s)
for n, s in zip((2, 5, 20), ("0.0258", "0.0020", "0.0000")):
    v = tab[("ball", "ball", n, 0.9)][0]
    check("Euclidean ball, lam=0.9, n=%d: %.4f -> %s" % (n, v, s), ("%.4f" % v) == s)
for n, s in zip((2, 5, 20, 100), ("0.218", "0.0782", "0.0008", "0.0000")):
    v = tab[("cube", "ball", n, 0.5)][0]
    d = len(s.split(".")[1])
    check("cube norm, U = ball, lam=0.5, n=%d: %.4f -> %s" % (n, v, s), ("%.*f" % (d, v)) == s)
holes = [v[2] for k, v in tab.items() if "holes" in k[1]]
check("cubes with holes: max ratio %.3f (paper 0.667), %d cases" % (max(holes), len(holes)), abs(max(holes) - 0.667) < 1e-9)
m = re.search(r"max over 4000 random profiles of \|O\|/\(2\|P\|\) = ([\d.]+)", F)
check("Lemma 8.4 profiles: %s -> 0.866" % m.group(1), "%.3f" % float(m.group(1)) == "0.866")

# --- irregular_2d.txt (hostile) ------------------------------------------------------------------
I = read("irregular_2d.txt")
cases = re.findall(r"^(\S+)\s+(\S+)\s+lam=([\d.]+)\s+Out=", I, re.M)
check("irregular_2d: %d cases, %d norms, %d sets, %d lambdas (paper 225 = 5 x 9 x 5)"
      % (len(cases), len({c[0] for c in cases}), len({c[1] for c in cases}), len({c[2] for c in cases})),
      len(cases) == 225 and len({c[0] for c in cases}) == 5 and len({c[1] for c in cases}) == 9)
mx = re.findall(r"K=(\S+)\s+lam=([\d.]+)\s+([\d.]+)$", I, re.M)
best = {}
for K, lam, v in mx:
    if lam not in best or float(v) > best[lam][1]:
        best[lam] = (K, float(v))
want = {"0.25": 0.776, "0.50": 0.654, "0.75": 0.560, "0.90": 0.531, "0.97": 0.522}
check("irregular_2d maxima per lambda %s, all square: %s"
      % ({k: v[1] for k, v in sorted(best.items())}, all(v[0] == "square" for v in best.values())),
      all(abs(best[k][1] - want[k]) < 1e-9 and best[k][0] == "square" for k in want))

# --- caps_highdim.txt (hostile) ------------------------------------------------------------------
C = read("caps_highdim.txt")
tight = re.findall(r"Out=([\d.]+)\+-[\d.]+\s+F1a\(iii\)=([\d.]+)", C)
ex = [float(b) / float(a) - 1 for a, b in tight]
check("tightest cases: Lemma 8.3(iii) exceeds Out by %.1f%% .. %.1f%%" % (100 * min(ex), 100 * max(ex)),
      all(e > 0 for e in ex))
check("Lemma 8.4: max best/bound = 1.0000, 30 pairs",
      "max best/bound = 1.0000" in C and len(re.findall(r"lam=[\d.]+ mu=[+-][\d.]+\s+best=", C)) == 30)
check("original example g(beta-3l) = l(4 lam - 1) < 0 for lam < 1/4", "lam=0.10: -0.60, lam=0.20: -0.20" in C)
check("Lemma 8.6(b): exact/bound <= 0.7071 for n <= 1000", "max exact/bound over n<=1000, mu in [0,1/sqrt2]: 0.7071" in C)
check("unsymmetrised excess +0.0067", "+0.0067" in C)
fr = [float(y) for x in re.findall(r"\[/\(1-lam\): ([\d. ]+)\]", C) for y in x.split()]
check("frames, boxes, unions of two cubes: max ratio %.3f <= 0.68" % max(fr), max(fr) <= 0.68)
check("Theorem 8.15 thresholds on a grid: 0 violations", "violations: 0" in C)
pf = dict(re.findall(r"lam=([\d.]+)\s+p_F=([\d.]+)", C))
check("p_F(0.8), p_F(0.9), p_F(0.95), p_F(0.99) = %s, %s, %s, %s (paper 1.854.., 2.691.., 4.359.., 17.69..)"
      % (pf["0.8000"], pf["0.9000"], pf["0.9500"], pf["0.9900"]),
      pf["0.8000"].startswith("1.854") and pf["0.9000"].startswith("2.691")
      and pf["0.9500"].startswith("4.359") and pf["0.9900"].startswith("17.69"))

# --- poly_caps_sym.txt (hostile) -----------------------------------------------------------------
P = read("poly_caps_sym.txt")
check("polytopes: cap max z < 0 and Brunn-step max z = +1.18",
      re.search(r"cap\s+comparisons=\d+\s+max z=\(estimate-bound\)/se = -", P) is not None and "+1.18" in P)

# --- consistency_F4_Hb.txt (hostile) -------------------------------------------------------------
H = read("consistency_F4_Hb.txt")
check("consistency with Theorem I(b): all %d lines consistent" % len(H.strip().splitlines()),
      H.count("consistent: True") == len(H.strip().splitlines()))

# --- blind outputs -------------------------------------------------------------------------------
R = read("check_ray_flow_out.txt")
check("flow: minima 0.6303 (96000) and 0.5357 (48000, lam >= 0.8) -> 0.630, 0.536",
      "96000 profiles" in R and "= 0.6303" in R and "48000 profiles, lam>=0.8" in R and "= 0.5357" in R)
M = read("mc_outside_mass_out.txt")
mc = {(k, int(n), float(l)): float(v) for k, n, l, v in re.findall(r"^(\w+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)", M, re.M)}
ball = ["%.3f" % mc[("ball", n, 0.5)] if mc[("ball", n, 0.5)] > 0.01 else "%.4f" % mc[("ball", n, 0.5)]
        for n in (2, 10, 50, 200, 1000)]
l1 = ["%.3f" % mc[("l1", n, 0.5)] if mc[("l1", n, 0.5)] > 0.01 else "%.4f" % mc[("l1", n, 0.5)]
      for n in (2, 10, 50, 200, 1000)]
cube = [mc[("cube", n, 0.5)] for n in (2, 10, 50, 200, 1000)]
check("mc ball %s (paper 0.294, 0.078, 0.0001, 0.0000, 0.0000)" % ball,
      ball == ["0.294", "0.078", "0.0001", "0.0000", "0.0000"])
check("mc cross-polytope %s (paper 0.326, 0.166, 0.0067, 0.0000, 0.0000)" % l1,
      l1 == ["0.326", "0.166", "0.0067", "0.0000", "0.0000"])
check("mc cube range [%.4f, %.4f] (paper 0.327 .. 0.334)" % (min(cube), max(cube)),
      "%.3f" % min(cube) == "0.327" and "%.3f" % max(cube) == "0.334")

print("\n%d checks, %d failed" % (len(results), sum(not ok for _, ok in results)))
