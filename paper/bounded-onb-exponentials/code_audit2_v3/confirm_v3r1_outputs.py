"""Confirmation round, version 3 revision 1: the numerical statements that the revision changed
in Remarks 7.10 and 7.20, after the proof of Theorem G and in Section 8, checked against the
shipped outputs in ../code/ (parsed, not recomputed). Run: python3 confirm_v3r1_outputs.py
"""
import os
import re

C = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")
ok_all = True


def check(label, cond):
    global ok_all
    ok_all &= bool(cond)
    print(f"[{'OK ' if cond else 'FAIL'}] {label}")


def read(name):
    return open(os.path.join(C, name)).read()


def rows(name):
    out = []
    for line in read(name).splitlines():
        mm = re.match(r"m=\s*(\d+) n=\s*(\d+) D/n=\s*([\d.]+)\s+sup2=\s*([\d.]+).*lmin=([\d.e+-]+)\s+tau=([\d.e+-]+)", line)
        if mm:
            m, n, r, s, l, t = mm.groups()
            out.append((int(m), int(n), float(r), float(s), float(l), float(t)))
    return out


bc = read("bessel_checks.txt")
f = lambda pat, s: float(re.search(pat, s).group(1))
print("== Remark 7.10 ==")
check("d_j ratio 0.999036 exceeds 0.99903", f(r"max d_j / \(c' Lam.*?= ([\d.]+)", bc) > 0.99903)
check("d2_j ratio 0.997291 exceeds 0.99729", f(r"max e_j / \(c'' Lam.*?= ([\d.]+)", bc) > 0.99729)
lD = f(r"Lam\*Delta_k in \[1.0, ([\d.]+)\]", bc)
check("Lam Delta_k max 1.4520292 exceeds 1.45202", lD > 1.45202)
cD = 0.452796673279323
check("lowering c', c'', c_Delta by more than 0.3% contradicts the data",
      1 - 0.999036 < 0.003 and 1 - 0.997291 < 0.003 and (cD - (lD - 1)) / cD < 0.003)

print("== Remark 7.20(a) ==")
dg = read("dual_gram.txt")
t0, t1 = map(float, re.search(r"m=2: max T_i = ([\d.]+) .*?, ([\d.]+) at", dg).groups())
check(f"actual m=2 tails {t0}, {t1} at most 0.561, 2.055", t0 <= 0.561 and t1 <= 2.055)
check("||X||^2 max 0.288903 <= 0.289", f(r"max \|\|X\|\|\^2 = ([\d.]+)", dg) <= 0.289)
check("sup |r_l| max 1.16815 <= 1.169", f(r"max sup_\(\|t\|<=1/3\) \|r_l\| = ([\d.]+)", dg) <= 1.169)
check("Lam^2(omega_(k+1)-omega_k) reaches -0.15675", f(r"Lam\^2 \(eps_\(k\+1\)-eps_k\) in \[(-[\d.]+)", bc) <= -0.15675)
check("tau' reaches 1.44705", f(r"tau' in \[1.0, ([\d.]+)\]", bc) >= 1.44705)
check("bessel_checks: |a_1| <= 0.197, |Q| ratio <= 0.68",
      f(r"max\|a_1\| = ([\d.]+)", bc) <= 0.197 and f(r"max \|Q\|/\(\|Lam'\|/\|mu\+1\|\) = ([\d.]+)", bc) <= 0.68)
wc = read("worpitzky_check.txt")
check("worpitzky_check boundary values print as 0.1957 and 0.6779",
      round(f(r"max \|a_j\| = ([\d.]+)", wc), 4) == 0.1957 and round(f(r"max \|Q\| / .*? = ([\d.]+)", wc), 4) == 0.6779)

print("== Remark 7.20(b), (c) ==")
below = rows("fixed_m_scan_L1.24_below.txt")
large = rows("fixed_m_scan_L1.24_below_large.txt")
above = rows("fixed_m_scan_L3_above.txt")
check("grid: m in {2,3,4,8}, n in {32,128,512}, D/n from 0.25 to 6",
      {x[0] for x in below + above} == {2, 3, 4, 8} and {x[1] for x in below + above} == {32, 128, 512}
      and min(x[2] for x in below) == 0.25 and max(x[2] for x in above) == 6.0)
check("extra grid: m in {2,4,8}, n in {1024,2048}, D/n in {1,1.17}",
      {x[0] for x in large} == {2, 4, 8} and {x[1] for x in large} == {1024, 2048} and {x[2] for x in large} == {1.0, 1.17})
smax = max(x[3] for x in below + large + above)
check(f"largest supremum {smax} at most 1.687", smax <= 1.687)
ranges = {(2, 1.17): (0.70, 0.72), (3, 1.17): (0.45, 0.48), (4, 1.17): (0.25, 0.27), (8, 1.17): (0.0059, 0.0070),
          (2, 6.0): (0.997, 0.998), (3, 6.0): (0.993, 0.995), (4, 6.0): (0.988, 0.989), (8, 6.0): (0.936, 0.938)}
for (m, r), (lo, hi) in ranges.items():
    vals = [x[4] for x in above if x[0] == m and x[2] == r]
    check(f"lambda_min, m={m}, D/n={r}: {min(vals)}..{max(vals)} in [{lo},{hi}] (3 values of n)",
          len(vals) == 3 and lo <= min(vals) and max(vals) <= hi)
taus = {x[0]: x[5] for x in large if x[1] == 2048 and x[2] == 1.17}
check(f"head-domination ratio at n=2048, D/n=1.17: {taus[2]}, {taus[4]}, {taus[8]} ~ 2.14, 11.6, 349",
      round(taus[2], 2) == 2.14 and round(taus[4], 1) == 11.6 and round(taus[8]) == 349)

print("== after Theorem G: energy probe ==")
ep = read("energy_m3_probe.txt")
vals = {}
for line in ep.splitlines():
    mm = re.match(r"m=3 Lam/\(n\+1\)=([\d.]+): (.*)", line)
    if mm:
        vals[float(mm.group(1))] = [float(x) for x in re.findall(r"E=([\d.]+)", mm.group(2))]
big = [e for k, v in vals.items() if k >= 2.2 for e in v]
check(f"bound for ||X||^2 at the computed Lam >= 2.2(n+1): max {max(big)} <= 0.661", max(big) <= 0.661)
check("it increases with n at Lam = 2.2(n+1)", vals[2.2] == sorted(vals[2.2]))
sw = vals[1.755]
check(f"at the switching point: {min(sw)}..{max(sw)} in [1.01, 1.155]", 1.01 <= min(sw) and max(sw) <= 1.155)

print("== Section 8 ==")
l1 = {}
for line in read("equal_l1.txt").splitlines():
    if line.startswith("# L"):
        L = float(re.search(r"L = ([\d.]+)", line).group(1))
    mm = re.match(r"n=m=\s*(\d+) D/n=([\d.]+)\s+max l1=\s*([\d.]+)", line)
    if mm:
        l1[(L, float(mm.group(2)), int(mm.group(1)))] = float(mm.group(3))
cases = sorted({(L, r) for (L, r, n) in l1})
fac = [l1[(L, r, 64)] / l1[(L, r, 32)] for (L, r) in cases]
check(f"five cases {cases}", len(cases) == 5)
check(f"factors {[round(x, 4) for x in fac]} between 1.292 and 1.391 (3-decimal data)", min(fac) >= 1.2915 and max(fac) <= 1.3915)
check("3.75 -> 4.85 (L=1.24, 0.6) and 7.92 -> 10.94 (L=3, 1.5)",
      (round(l1[(1.24, 0.6, 32)], 2), round(l1[(1.24, 0.6, 64)], 2), round(l1[(3.0, 1.5, 32)], 2), round(l1[(3.0, 1.5, 64)], 2))
      == (3.75, 4.85, 7.92, 10.94))
gs = {}
for name in ["equal_kernel_L1.24.txt", "equal_kernel_L1.24turn.txt", "equal_kernel_window.txt", "equal_kernel_window124.txt",
             "equal_kernel_window3.txt", "equal_kernel_cross.txt", "equal_kernel_Lscan.txt", "equal_kernel_L3.txt",
             "equal_kernel_switch.txt"]:
    L = None
    for line in read(name).splitlines():
        if line.startswith("# L"):
            L = float(re.search(r"L = ([\d.]+)", line).group(1))
        mm = re.match(r"n=m=\s*(\d+) D/n=([\d.]+)\s+kap=max K_V/m=\s*[\d.]+\s+gs=\s*([\d.]+)", line)
        if mm and L in (1.24, 3.0):
            gs.setdefault((L, int(mm.group(1)), round(float(mm.group(2)), 3)), set()).add(float(mm.group(3)))
w124 = [v for (L, n, r), s in gs.items() if L == 1.24 and n in (32, 64) and r <= 1.65 for v in s]
check(f"W_1.24, n=m in {{32,64}}, D/n <= 1.65: {min(w124)}..{max(w124)} in [1.67, 1.70]", 1.67 <= min(w124) and max(w124) <= 1.70)
check("turning point D/n = 1/0.62 = 1.613 is computed for n=m=32, 64", (1.24, 32, 1.613) in gs and (1.24, 64, 1.613) in gs)
for n, bound in [(32, 1.70), (64, 1.89), (128, 2.19)]:
    pts = sorted({r for (L, nn, r) in gs if nn == n and 1.55 <= r <= 2.0})
    worst = max(min(v for L in (1.24, 3.0) for v in gs.get((L, n, r), ())) for r in pts)
    print(f"    n=m={n}: window points {pts}")
    check(f"n=m={n}: max over the window of the smaller computed GS supremum = {worst} <= {bound}", worst <= bound)
pts64 = sorted({r for (L, nn, r) in gs if nn == 64 and 1.55 <= r <= 2.0})
check("grid step 0.05 for n=64 in the window", all(round(x, 2) in [round(1.55 + 0.05 * k, 2) for k in range(10)] or x == 1.613 for x in pts64)
      and all(round(1.55 + 0.05 * k, 2) in [round(x, 2) for x in pts64] for k in range(10)))

print("\nALL OK" if ok_all else "\nSOME CHECK FAILED")
