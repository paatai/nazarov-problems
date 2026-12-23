# Curated by Paata Ivanisvili
"""Soundness test of cover.cpp (evidence only).  A copy of cover.cpp is patched so that it prints, for a given box, the upper bound P+ of P, the flag
"window found", and the lower bounds N- of inf N for A=A_1 and A=A_0, for the three pairs of contact points.  For a random point of the box the true values
are computed in another way: vector geometry in R^3, the planar maximum by bisection with Gauss quadrature, integrals over phi on 2401 points.
Expected: P+ >= P, N- <= inf N, and a window is reported whenever there is one.  Needs table.bin and g++."""
import os
import subprocess
import tempfile
import numpy as np
C3 = 0.5970825175; gl, gw = np.polynomial.legendre.leggauss(20)


def V(kap, ve, tau, gam):
    R = np.sqrt(1 + kap * kap); pm = np.arccos(-kap / R); a = np.maximum(np.hypot(ve, tau) * R, 1e-12); p0 = np.arctan2(ve, tau)
    xR = ((4 * gam - ve) / 3 - tau * kap) / a; xL = ((4 * gam + ve) / 3 - tau * kap) / a; ok = (xR < 1) & (xL < 1)
    fR = np.minimum(p0 + np.arccos(np.clip(xR, -1, 1)), pm); fL = np.maximum(p0 - np.arccos(np.clip(xL, -1, 1)), -pm); ok &= fR > fL
    sR, rR = R * np.sin(fR), kap + R * np.cos(fR); uR = ve * sR + tau * rR - gam; val = rR * (rR * (-2 * gam + uR) + rR * uR) / 12
    ph = (fR + fL)[:, None] / 2 + (fR - fL)[:, None] / 2 * gl; wt = (fR - fL)[:, None] / 2 * gw; R, kap, tau, gam = R[:, None], kap[:, None], tau[:, None], gam[:, None]
    s = R * np.sin(ph); r = kap + R * np.cos(ph); cr = np.abs((s + 1) * (-R * np.sin(ph)) - r * R * np.cos(ph)) / 2
    return np.where(ok, val + (wt * cr * r * (-ve - gam + 3 * (ve * s + tau * r - gam)) / 6).sum(1), 0.0)


def M(kap, ve, tau):
    lo = np.zeros_like(kap); hi = 1.5 + 2 * np.abs(kap)
    for _ in range(34): mid = (lo + hi) / 2; pos = V(kap, ve, tau, mid) > 1e-13; lo = np.where(pos, mid, lo); hi = np.where(pos, hi, mid)
    return (lo + hi) / 2


def mass(k):
    H = k + np.sqrt(1 + k * k); x = (gl + 1) / 2 * np.pi / 2; r = H * np.sin(x) ** 2; return (gw * np.pi / 4 * 2 * H * np.sin(x) * np.cos(x) * 2 * r * np.sqrt(np.maximum(1 + 2 * k * r - r * r, 0))).sum()


s = open("cover.cpp").read()


def rep(a, b, n=1):
    global s
    assert s.count(a) == n, a[:50]; s = s.replace(a, b)


rep("int main(int argc, char **argv) {", "int main_old(int argc, char **argv) {")
rep("Nmin = min(Nmin, N); if (!(P * (1 + 1e-9) + 1e-10 < Nmin * (1 - 1e-9))) ok = false; }", "Nmin = min(Nmin, N); }")
rep("    if (ok) { stat_ = 2; ratio_ = P / Nmin; return true; } }", "    recN[&Q-&F.A[0]] = ok ? Nmin : -1; }")
rep("  if (!win) { stat_ = 1; return true; }", "  recP=P; recWin=win; recN[0]=recN[1]=-2; if (!win) { stat_ = 1; return false; }")
rep("static int stat_; static double ratio_;", "static int stat_; static double ratio_, recP, recN[4]; static bool recWin;")
rep("    if (crit(F, GB)) { cnt[stat_ == 1 ? 3 : 4]++; return true; } }", "    crit(F, GB); printf(\"%d %d %d %.12g %d %.12g %.12g\\n\", i, j, k, recP, (int)recWin, recN[0], recN[1]); }")
s = s.replace("{ cnt[2]++; return true; }", "{ }").replace("{ cnt[1]++; return true; }", "{ }")
s += '''
int main() { FILE *f = fopen("table.bin", "rb"); size_t r = fread(U, 8, 91 * NK, f); r += fread(MS, 8, NK, f); fclose(f); vector<double> g; int n = 90; for (int i = 0; i <= n; i++) g.push_back(i == n ? PI : PI * i / n); GB = mkgrid(g);
  double x[5], h; while (scanf("%lf %lf %lf %lf %lf %lf", x, x + 1, x + 2, x + 3, x + 4, &h) == 6) { Box b; for (int k = 0; k < 5; k++) { b.lo[k] = x[k] - h; b.hi[k] = x[k] + h; } boxB(b); printf("end\\n"); } }
'''
d = tempfile.mkdtemp(); open(os.path.join(d, "s.cpp"), "w").write(s); subprocess.run(["g++", "-O2", "-ffp-contract=off", "-o", os.path.join(d, "s"), os.path.join(d, "s.cpp")], check=True)
rng = np.random.default_rng(12); pts = []
while len(pts) < 220:
    y = np.sort(rng.uniform(-.82, 1, 3))[::-1] * rng.choice([1, .4]); a, b = rng.uniform(0, np.pi, 2)
    if a + b < np.pi: a, b = np.pi - a, np.pi - b
    c = 2 * np.pi - a - b; r = np.sqrt(1 - y * y)
    if r[1] * r[2] * np.sin(b) * y[0] + r[2] * r[0] * np.sin(c) * y[1] + r[0] * r[1] * np.sin(a) * y[2] > 0 or y[2] > 0 or y[1] + y[2] > 0 or y[2] < -.82: continue
    pts.append((*y, a, b, rng.choice([1e-9, .003, .01])))
out = subprocess.run([os.path.join(d, "s")], input="\n".join(" ".join("%.15g" % v for v in p) for p in pts), capture_output=True, text=True).stdout.split("end\n")
KK = np.linspace(-3.2, 3.2, 1601); MM = np.array([mass(k) for k in KK]); n = badP = badW = badN = 0; q = []
for p, o in zip(pts, out):
    x = np.array(p[:5]) + p[5] * rng.uniform(-1, 1, 5); y = x[:3]; r = np.sqrt(1 - y * y); az = [0, x[3], x[3] + x[4]]
    P = np.array([[r[i] * np.cos(az[i]), r[i] * np.sin(az[i]), y[i]] for i in range(3)]); v = np.array([0, 0, 1.])
    D = max(np.sqrt(8 / 3), *(np.linalg.norm(P[i] - P[j]) for i in range(3) for j in range(i)), -4 * y[2] / (3 - 2 * C3))
    for line in o.strip().split("\n"):
        if not line.strip(): continue
        t = line.split(); i, j, k = map(int, t[:3]); Pp, win, N1, N0 = float(t[3]), int(t[4]), float(t[5]), float(t[6]); m = (P[i] + P[j]) / 2; rho = np.linalg.norm(P[i] - P[j]) / 2
        e = (P[i] - P[j]) / (2 * rho); z0 = -m / rho; ve = v @ e; w = v - ve * e; W = np.linalg.norm(w)
        if W < .03: continue
        wh = w / W; A1 = (P[k] - m) / rho; A1 = (A1 - (A1 @ e) * e) / np.sqrt(3); pe = np.cross(e, wh); pe = pe if A1 @ pe >= 0 else -pe
        phi = np.linspace(-np.pi, np.pi, 2401); c, s_ = np.cos(phi), np.sin(phi); kap = (z0 @ wh) * c + (z0 @ pe) * s_
        E = M(kap, abs(ve), W * c) - C3 * D / (2 * rho) - z0 @ w; R2 = np.interp(kap, KK, MM); Pt = np.trapezoid(np.clip(E, 0, None) * R2, phi); n += 1; badW += E.max() > 1e-7 and not win; badP += Pp < Pt - 1e-7
        if E.max() <= 0: continue
        for A, Nc in ((A1, N1), (z0 / np.sqrt(3), N0)):
            if Nc < 0: continue
            ax, ay = A @ wh, A @ pe; Nt = 9e9
            for h in np.where(E > 0)[0][::7]:
                B = np.sqrt(R2[h]) * np.array([c[h], s_[h]]); cr = B[0] * ay - B[1] * ax
                if cr <= 0: Nt = 0; break
                x1, x2 = B[0] * s_ - B[1] * c, c * ay - s_ * ax; ins = (x1 >= 0) & (x2 >= 0) & (x1 + x2 > 1e-12); Nt = min(Nt, np.trapezoid(np.where(ins, cr / np.where(ins, x1 + x2, 1), 0) ** 2 * np.clip(-E, 0, None), phi))
            badN += Nc > Nt * (1 + 2e-3) + 1e-6; q.append(Nc / max(Nt, 1e-12))
print("Curated by Paata Ivanisvili"); print("pairs checked: %d; P+ < P: %d; window missed: %d; N- > inf N: %d (of %d)" % (n, badP, badW, badN, len(q))); print("N-/inf N: median %.3f, largest %.3f" % (np.median(q), max(q)))
