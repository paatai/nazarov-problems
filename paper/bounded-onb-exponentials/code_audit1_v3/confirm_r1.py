"""Paper audit 1, version 3, confirmation round for revision 1 (main.tex md5 65bc3400fdda55a6ec4150aed4f8e71e).

Recomputes the numbers that revision 1 changed:
  (A) Theorem F, eps = 1/2: alpha = lambda_min(M) with two-sided certified bounds, K_m, delta, a(delta), the exact
      ceilings n_0, C for n >= n_0 with the factor 0.641949 of (CF), and (n_0+m)^(1/2);
  (B) the products from displayed inputs in the proof of Theorem E and the rounded constants of (7.8);
  (C) the Chebyshev block at the endpoint t = 1/1.24 (exact), b_1.24 and the good-pair constant;
  (D) equal_l1 cases at full precision (growth factors, mean |Q_{n+j,j}|^2), computed in-process with the functions
      of code/equal_kernel.py imported from a copy in /tmp (nothing is written to code/);
  (E) numbers of Remark 7.20(b) and Section 8 against the stored outputs in code/.
Output: confirm_r1.txt next to this file.
"""
import glob
import os
import re
import shutil
import sys

from flint import arb, arb_mat, fmpq
import mpmath as mp

HERE = os.path.dirname(os.path.abspath(__file__))
CODE = os.path.join(HERE, "..", "code")
out = open(os.path.join(HERE, "confirm_r1.txt"), "w")


def P(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    out.write(s + "\n")


def lt(x, y):
    return bool(arb(x) < arb(y))


from flint import ctx

ctx.prec = 300
pi = arb.pi()

# ------------------------------------------------------------------ (A) Theorem F, eps = 1/2
P("(A) Theorem F, eps = 1/2")
b3 = (1 - arb(1) / 9) ** (-0.5)
k3 = 2 / (pi * 3).sqrt() * (1 - arb(1) / 9) ** (arb(1) / 8)
phi0 = (arb(1) / 3).acos()
ss = 2 * arb(2).sqrt() / 3 / (1 + arb("0.5"))
dl = phi0 - ss.asin()
s1 = (1 + ss) / 2
s2 = (1 + s1) / 2
k1 = (1 - s1 ** 2).sqrt()
Om = 2 * (pi - 2 * s1.asin())
a_ = s2.asin()


def a_delta(d):
    return 2 / pi * ((1 / (d / 4).tan()).log() + d + (2 * d / (d / 2).sin()).sqrt())


ad = a_delta(dl)
P(f"   delta = {dl.str(12)}; a(delta) = {ad.str(12)} < 2.890: {lt(ad, '2.890')}; (m3M3)^(1/4) = {k3.str(12)} < 0.641949: {lt(k3, '0.641949')}")


def Cint(k):
    if k == 0:
        return pi - 2 * a_
    if k % 2:
        return arb(0)
    return -2 * (k * a_).sin() / k


def Mmat(m):
    return arb_mat([[(Cint(abs(j - l)) - Cint(j + l + 2)) / pi for l in range(m)] for j in range(m)])


def pd_sylvester(M, a):
    m = M.nrows()
    for k in range(1, m + 1):
        sub = arb_mat([[M[i, j] - (a if i == j else 0) for j in range(k)] for i in range(k)])
        if not (sub.det() > 0):
            return False
    return True


mp.mp.dps = 80
disp = {2: dict(K="61.252", alpha="0.11958", alpha_draft="0.1196", n0=326942, C="62.65", root="571.8"),
        3: dict(K="66.636", alpha="0.014126", alpha_draft="0.01413", n0=27727047, C="649.50", root="5265.7"),
        4: dict(K="72.020", alpha="0.001178", alpha_draft="0.001178", n0=4657117483, C="8993.01", root="68243.1")}
for m in (2, 3, 4):
    M = Mmat(m)
    Mf = mp.matrix([[mp.mpf(M[i, j].mid().str(70, radius=False)) for j in range(m)] for i in range(m)])
    E, V = mp.eigsy(Mf)
    i0 = min(range(m), key=lambda i: E[i])
    ev = E[i0]
    alo = arb(mp.nstr(ev * (1 - mp.mpf("1e-25")), 60))
    x = [arb(mp.nstr(V[i, i0], 60)) for i in range(m)]
    num = sum(x[i] * M[i, j] * x[j] for i in range(m) for j in range(m))
    den = sum(xi * xi for xi in x)
    ahi = (num / den).upper()
    lower_ok = pd_sylvester(M, alo)
    alpha = arb(alo).union(arb(ahi))
    Km = (k1 / (s2 - s1) + m) / (s1 - ss) + k1 / (s1 - ss) ** 2
    Q = 4 * ss ** 2 * Km ** 2 * Om / (pi * alpha ** 2)
    n0lo = int(Q.lower().floor().unique_fmpz()) + 1 if Q.lower().floor().unique_fmpz() is not None else None
    n0hi = int(Q.upper().ceil().unique_fmpz())
    Cn = arb("0.641949") * 2 * arb(m).sqrt() * b3 * (1 + ad) / alpha
    root = (arb(disp[m]["n0"]) + m).sqrt()
    d = disp[m]
    P(f"   m={m}: alpha in [{arb(alo).str(15)}, {arb(ahi).str(15)}] (lower by Sylvester: {lower_ok}, upper by Rayleigh quotient);"
      f" alpha >= {d['alpha']}: {lt(d['alpha'], alo)}; draft 'alpha >= {d['alpha_draft']}' true: {not lt(ahi, d['alpha_draft'])}")
    P(f"        K_m = {Km.str(12)} < {d['K']}: {lt(Km, d['K'])}; 4 s*^2 K^2 |Omega|/(pi alpha^2) in [{Q.lower().str(15)}, {Q.upper().str(15)}]"
      f" -> n_0 = {n0hi} (both ends give the same ceiling: {n0lo == n0hi}); displayed {d['n0']}: {n0hi == d['n0']}")
    P(f"        C(n >= n_0) = 0.641949 * 2 m^(1/2) b3 (1+a(delta))/alpha = {Cn.str(12)} <= {d['C']}: {lt(Cn, d['C'])};"
      f" (n_0+m)^(1/2) = {root.str(12)} < {d['root']}: {lt(root, d['root'])};"
      f" C with the displayed alpha: {(Cn * alpha / arb(d['alpha'])).str(10)}")

# ------------------------------------------------------------------ (B) displayed-input products, (7.8)
P("(B) Theorem E and (7.8) from the displayed values")
th = arb("0.7254")
r = (1 - (1 - th ** 2).sqrt()) / th
beta = 2 - th * r
cp = 2 / (beta ** 2 - th ** 2)
cD = cp * th ** 2
cpp = (2 + cp * th ** 2) * (4 + 2 * cp * th ** 2) / beta ** 3 / (1 - r ** 2)
am = cp * th ** 2 + r * cpp * th ** 3 + cp ** 2 * th ** 4 - 1
P(f"   r < 0.4296560: {lt(r, '0.4296560')}; beta = {beta.str(12)} (displayed 1.6883275...); c' < 0.8604946: {lt(cp, '0.8604946')};"
  f" c_Delta < 0.4527967: {lt(cD, '0.4527967')}; c'' < 3.066300: {lt(cpp, '3.066300')}; a_- < 0.1607058: {lt(am, '0.1607058')};"
  f" eta_bar < 0.580353: {lt((1 + am) / 2, '0.580353')}; 1 + c_Delta < 1.4527967: {lt(1 + cD, '1.4527967')}")
b124 = (1 - 1 / arb("1.24") ** 2) ** (-0.5)
k124 = 2 / (pi * arb("1.24")).sqrt() * (1 - 1 / arb("1.24") ** 2) ** (arb(1) / 8)
S1 = r / (1 - r) ** 2
S2 = r * (1 + r) / (1 - r) ** 3
T0 = (1 + cD) * r * (arb(4) / 3 * S1 + arb(1) / 3 * S2)
T1 = r / (1 - r) + (arb(5) / 4 + cD) * S1 + (1 + cD) / 4 * S2
BV = b124 * ((1 + T0) ** 2 + (1 + T1) ** 2).sqrt()
P(f"   T0 = {T0.str(12)} < 1.788172: {lt(T0, '1.788172')}; T1 = {T1.str(12)} < 4.204938: {lt(T1, '4.204938')}; B_V = {BV.str(12)} < 9.985932: {lt(BV, '9.985932')};"
  f" (m M)^(1/4) = {k124.str(12)} <= 0.888580: {lt(k124, '0.888580')}; 9.985932*0.888580 = {(arb('9.985932') * arb('0.888580')).str(12)} < 8.8733: {lt(arb('9.985932') * arb('0.888580'), '8.8733')}")
v = 1 / arb("1.755")
Q0 = 1 - v ** 2
A11, A12, A22 = 1 / Q0, v / Q0, v ** 2 / Q0 + 4
lmax = (A11 + A22 + ((A11 - A22) ** 2 + 4 * A12 ** 2).sqrt()) / 2
X2 = 8 / (3 * pi) * v ** 3 * lmax
rl = b3 * (1 + a_delta(arb("0.36")))
BVd = arb(2).sqrt() * arb("4.281984") / arb("0.261671").sqrt()
P(f"   lambda_max(A) = {lmax.str(12)} < 4.701780: {lt(lmax, '4.701780')}; lambda_min(G) >= {(1 - X2).str(12)} >= 0.261671: {lt('0.261671', 1 - X2)};"
  f" 4/(3*1.755) < 0.759735: {lt(arb(4) / (3 * arb('1.755')), '0.759735')}; sin(phi0-0.36) > 0.764947: {lt('0.764947', (phi0 - arb('0.36')).sin())};"
  f" b3(1+a(0.36)) = {rl.str(12)} < 4.281984: {lt(rl, '4.281984')}")
P(f"   2^(1/2)*4.281984*0.261671^(-1/2) = {BVd.str(12)} < 11.83811: {lt(BVd, '11.83811')}; 11.83811*0.641949 = {(arb('11.83811') * arb('0.641949')).str(12)} < 7.5995: {lt(arb('11.83811') * arb('0.641949'), '7.5995')}")

# ------------------------------------------------------------------ (C) Chebyshev block
P("(C) Chebyshev block U_k o t_1.24, k < n, on I (|t| <= 1/1.24)")
mp.mp.dps = 40
Lm = mp.mpf("1.24")
phi1 = mp.acos(1 / Lm)
bL = 1 / mp.sin(phi1)
P(f"   b_1.24 = 1/sin(arccos(1/1.24)) = {mp.nstr(bL, 15)}; < 1.6912: {bL < mp.mpf('1.6912')}; > 1.6911: {bL > mp.mpf('1.6911')}")
for n in (32, 128, 2048):
    best = max(abs(mp.sin((k + 1) * phi1)) for k in range(n)) * bL
    kbest = max(range(n), key=lambda k: abs(mp.sin((k + 1) * phi1)))
    P(f"   n = {n}: max_(k<n) |U_k(1/1.24)| = {mp.nstr(best, 12)} (k = {kbest}); exceeds 1.6911: {best > mp.mpf('1.6911')};"
      f" equals b_1.24: {best == bL}")
P(f"   b_1.24 (m_1.24 M_1.24)^(1/4) = {(b124 * k124).str(12)} < 1.503: {lt(b124 * k124, '1.503')};"
  f" b_1.24^(1/2) = {b124.sqrt().str(8)}; 1.6861*0.888580 = {(arb('1.6861') * arb('0.888580')).str(8)}; L=3: max(b3, 1.6572)*0.641949 = {(arb('1.6572') * arb('0.641949')).str(8)}")

# ------------------------------------------------------------------ (D) equal_l1 at full precision
P("(D) equal_l1 cases (m = n), degree-order Gram-Schmidt basis of V; full precision")
tmp = "/tmp/pa1v3r1_code"
shutil.rmtree(tmp, ignore_errors=True)
shutil.copytree(CODE, tmp)
sys.path.insert(0, tmp)
import numpy as np
from equal_kernel import coeffs, tonp

res = {}
for L, dps, rs in ((1.24, 300, (0.6, 1.17, 1.5)), (3.0, 200, (1.5, 2.0))):
    mp.mp.dps = dps
    for r in rs:
        for n in (32, 64):
            Y = coeffs(n, n, r * n, L, fast=True)
            R = mp.cholesky(Y.H * Y).H
            Qm = tonp(Y * R ** -1)
            l1 = np.abs(Qm).sum(axis=0)
            diag = np.abs(np.array([Qm[j, j] for j in range(n)]))
            res[(L, r, n)] = (l1.max(), np.mean(diag ** 2))
            P(f"   L={L} D/n={r} n=m={n}: max l1 = {l1.max():.6f}, mean |Q_(n+j,j)|^2 = {np.mean(diag ** 2):.6f}")
fac = {k[:2]: res[(k[0], k[1], 64)][0] / res[(k[0], k[1], 32)][0] for k in res if k[2] == 32}
means = [v[1] for v in res.values()]
P("   growth factors 64/32: " + ", ".join(f"L={k[0]} D/n={k[1]}: {v:.6f}" for k, v in fac.items()))
P(f"   all factors in [1.292, 1.391]: {all(1.292 <= v <= 1.391 for v in fac.values())}; in [1.29, 1.39]: {all(1.29 <= v <= 1.39 for v in fac.values())};"
  f" max < 2^(1/2) = {2 ** 0.5:.6f}: {max(fac.values()) < 2 ** 0.5}")
P(f"   mean |Q|^2: min {min(means):.6f}, max {max(means):.6f}; in [0.0067, 0.153]: {all(0.0067 <= v <= 0.153 for v in means)};"
  f" in [0.007, 0.153]: {all(0.007 <= v <= 0.153 for v in means)}")

# ------------------------------------------------------------------ (E) stored outputs
P("(E) Remark 7.20(b) and Section 8 against the stored outputs in code/")


def fixed_rows(fn):
    rows = []
    for line in open(fn):
        mm = re.search(r"m=\s*(\d+) n=\s*(\d+) D/n=\s*([\d.]+)\s+sup2=\s*([\d.]+).*lmin=\s*([-\d.e+]+)", line)
        if mm:
            rows.append((int(mm[1]), int(mm[2]), float(mm[3]), float(mm[4]), float(mm[5])))
    return rows


for name in ("fixed_m_scan_L1.24_below.txt", "fixed_m_scan_L3_above.txt", "fixed_m_scan_L1.24_below_large.txt"):
    R = fixed_rows(os.path.join(CODE, name))
    P(f"   {name}: m in {sorted(set(x[0] for x in R))}, n in {sorted(set(x[1] for x in R))}, D/n in {sorted(set(x[2] for x in R))},"
      f" max sup2 = {max(x[3] for x in R)}")
R3 = fixed_rows(os.path.join(CODE, "fixed_m_scan_L3_above.txt"))
for r_, boxes in ((1.17, [(0.70, 0.72), (0.45, 0.48), (0.25, 0.27), (0.0059, 0.0070)]),
                  (6.0, [(0.997, 0.998), (0.993, 0.995), (0.988, 0.989), (0.936, 0.938)])):
    for m_, (lo, hi) in zip((2, 3, 4, 8), boxes):
        vals = [x[4] for x in R3 if x[0] == m_ and abs(x[2] - r_) < 1e-9]
        P(f"   lambda_min(G), D/n={r_}, m={m_}, n in {{32,128,512}}: [{min(vals)}, {max(vals)}] inside [{lo}, {hi}]: {lo <= min(vals) and max(vals) <= hi}")
ek = {}
for fn in sorted(glob.glob(os.path.join(CODE, "equal_kernel*.txt"))):
    L = None
    for line in open(fn):
        h = re.match(r"# L = ([\d.]+)", line)
        if h:
            L = float(h[1])
            continue
        mm = re.search(r"n=m=\s*(\d+) D/n=\s*([\d.]+)\s+kap=max K_V/m=\s*([\d.]+)\s+gs=\s*([\d.]+)", line)
        if mm:
            ek.setdefault((L, int(mm[1]), round(float(mm[2]), 3)), []).append(float(mm[4]))
g124 = [max(v) for (L, n, r), v in ek.items() if L == 1.24 and n in (32, 64) and r <= 1.65]
g124min = [min(v) for (L, n, r), v in ek.items() if L == 1.24 and n in (32, 64) and r <= 1.65]
P(f"   Gram-Schmidt sup, L=1.24, n=m in {{32,64}}, D/n <= 1.65: [{min(g124min)}, {max(g124)}] inside [1.67, 1.70]: {min(g124min) >= 1.67 and max(g124) <= 1.70}")
for n in (32, 64, 128):
    pts = sorted(set(r for (L, nn, r) in ek if nn == n and 1.55 <= r <= 2.0 and L in (1.24, 3.0)))
    vals = []
    for r in pts:
        cand = [max(ek[(L, n, r)]) for L in (1.24, 3.0) if (L, n, r) in ek]
        vals.append((min(cand), r, len(cand)))
    worst = max(vals)
    P(f"   window 1.55<=D/n<=2, n=m={n}: computed D/n {pts}; max of the smaller computed sup = {worst[0]} at D/n={worst[1]} ({worst[2]} weight(s) computed there)")
lm = [x for x in open(os.path.join(CODE, "equal_kernel_L3.txt")) if re.search(r"n=m=\s*64 D/n=1.50", x)]
P(f"   lambda_min(G), L=3, n=m=64, D/n=1.5: {re.search(r'lmin=([-\d.e+]+)', lm[0])[1]} (text: about 2.7e-36)")
en = open(os.path.join(CODE, "energy_m3_probe.txt")).read().splitlines()
for line in en:
    if line.startswith("m=3"):
        Es = [float(x) for x in re.findall(r"E=([\d.]+)", line)]
        P(f"   energy probe {line.split(':')[0]}: E from {min(Es)} to {max(Es)}")
out.close()
