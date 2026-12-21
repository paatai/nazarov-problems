"""Audit checks of the Gaussian framework (constructor_A.md, section 6.1) and of Lemma P2.

Evidence only. Run: OMP_NUM_THREADS=2 nice -n 10 python3 check_framework.py

Lemma P2 is checked through an exact reduction: translating x0 to 0 multiplies phi by the unimodular e^{i x0.lambda},
and in polar coordinates the Fourier modes of phi are orthogonal on every circle, so
    int_{D(x0,rho)} |E phi|^2 = 2 pi sum_k |c_k|^2 int_0^rho J_k(r)^2 r dr      (c_k: Fourier coefficients of phi e^{i x0.lambda}).
Hence the sharp constant in Lemma P2 is S(rho) := sup_k (2 pi / rho) int_0^rho J_k(r)^2 r dr, and Lemma P2 is equivalent to
S(rho) <= C_AH for all rho > 0. We use int_0^rho J_k^2 r dr = (rho^2/2)(J_k(rho)^2 - J_{k-1}(rho) J_{k+1}(rho)).
"""
import math

import numpy as np
from scipy import special

rng = np.random.default_rng(20261221)
ok = True


def check(name, cond, detail=""):
    global ok
    ok &= bool(cond)
    print(f"[{'OK' if cond else 'FAIL'}] {name} {detail}")


NPSI = 1024
PSI = np.linspace(0.0, 2 * math.pi, NPSI, endpoint=False)


def E_op(phi_vals, x1, x2):
    """h(x) = (1/2pi) int e^{i x.lambda(psi)} phi(psi) dpsi by the trapezoid rule; x1, x2 may be complex."""
    x1 = np.asarray(x1, dtype=complex)[..., None]
    x2 = np.asarray(x2, dtype=complex)[..., None]
    return np.mean(np.exp(1j * (x1 * np.cos(PSI) + x2 * np.sin(PSI))) * phi_vals, axis=-1)


def phi_j(k, kind):
    if k == 0:
        return np.ones(NPSI, dtype=complex)
    trig = np.cos(k * PSI) if kind == "c" else np.sin(k * PSI)
    return (1j) ** (-k) * math.sqrt(2) * trig


def e_j_direct(k, kind, x1, x2):
    r = np.hypot(x1, x2)
    th = np.arctan2(x2, x1)
    if k == 0:
        return special.j0(r)
    f = np.cos(k * th) if kind == "c" else np.sin(k * th)
    return math.sqrt(2) * special.jv(k, r) * f


# (FB2): e_j = E phi_j
err = 0.0
for k in range(0, 25):
    for kind in ("c", "s"):
        if k == 0 and kind == "s":
            continue
        x1, x2 = rng.uniform(-20, 20, 40), rng.uniform(-20, 20, 40)
        err = max(err, np.max(np.abs(E_op(phi_j(k, kind), x1, x2) - e_j_direct(k, kind, x1, x2))))
check("(FB2) e_j = E phi_j (k < 25, |x| < 29)", err < 1e-11, f"max err = {err:.2e}")

# (FB2) orthonormality of the phi_j in complex L^2(sigma)
Gm = np.array([phi_j(k, kind) for k in range(12) for kind in ("c", "s") if not (k == 0 and kind == "s")])
gram = (Gm @ Gm.conj().T) / NPSI
check("(FB2) phi_j orthonormal", np.max(np.abs(gram - np.eye(len(Gm)))) < 1e-12)

# (FB2) real a in l^2 gives real h_a
a = rng.normal(size=len(Gm)) / (1 + np.arange(len(Gm)))
h = E_op((a[:, None] * Gm).sum(axis=0), rng.uniform(-9, 9, 30), rng.uniform(-9, 9, 30))
check("(FB2) h_a real for real a", np.max(np.abs(h.imag)) < 1e-12)

# (FB1) Graf: J_0(|x-y|) = sum_j e_j(x) e_j(y), including points far apart
errs = []
for _ in range(30):
    x, y = rng.uniform(-40, 40, 2), rng.uniform(-40, 40, 2)
    r1, t1 = np.hypot(*x), math.atan2(x[1], x[0])
    r2, t2 = np.hypot(*y), math.atan2(y[1], y[0])
    ks = np.arange(1, 160)
    s = special.j0(r1) * special.j0(r2) + np.sum(2 * special.jv(ks, r1) * special.jv(ks, r2) * np.cos(ks * (t1 - t2)))
    errs.append(abs(s - special.j0(np.hypot(*(x - y)))))
check("(FB1) Graf addition, |x|,|y| < 57", max(errs) < 1e-10, f"max err = {max(errs):.2e}")

# (FB3) |e_j(x)| <= sqrt2 (sqrt2 T)^k e^{sqrt2 T}/k! for complex x with |x| <= T.
# Exact evaluation (mpmath, 60 digits): J_k(r) e^{+-ik theta} = (x1 +- i x2)^k g_k(x1^2 + x2^2) with the entire
# g_k(s) = sum_m (-1)^m (s/4)^m / (m! (m+k)! 2^k). (Double-precision quadrature is useless here: the values can be far
# below the roundoff of an O(1) integrand, which produced a spurious failure in a first version of this check.)
import mpmath as mp  # noqa: E402

mp.mp.dps = 60


def e_j_complex(k, kind, x1, x2):
    s = x1 * x1 + x2 * x2
    g = mp.nsum(lambda m: (-1) ** int(m) * (s / 4) ** m / (mp.factorial(m) * mp.factorial(m + k)), [0, mp.inf]) / mp.mpf(2) ** k
    if k == 0:
        return g
    p, q = (x1 + 1j * x2) ** k, (x1 - 1j * x2) ** k
    trig = (p + q) / 2 if kind == "c" else (p - q) / (2j)
    return mp.sqrt(2) * trig * g


# consistency of the exact formula with the quadrature where the values are not tiny
for k, kind in ((0, "c"), (3, "s"), (7, "c")):
    x1, x2 = mp.mpc(1.3, 0.4), mp.mpc(-2.1, 0.7)
    q = E_op(phi_j(k, kind), complex(x1), complex(x2))
    check(f"exact complex e_j vs quadrature (k={k})", abs(complex(e_j_complex(k, kind, x1, x2)) - q) < 1e-10 * max(1, abs(q)))
worst = mp.mpf(0)
for _ in range(300):
    k = int(rng.integers(0, 30))
    kind = "c" if (k == 0 or rng.random() < 0.5) else "s"
    T = float(rng.uniform(0.1, 15))
    z = rng.normal(size=4)
    z = T * z / np.linalg.norm(z)
    x1, x2 = mp.mpc(z[0], z[1]), mp.mpc(z[2], z[3])
    val = abs(e_j_complex(k, kind, x1, x2))
    bound = mp.sqrt(2) * (mp.sqrt(2) * T) ** k * mp.e ** (mp.sqrt(2) * T) / mp.factorial(k)
    worst = max(worst, val / bound)
check("(FB3) entire-extension bound (300 random complex points, exact)", worst <= 1,
      f"worst ratio = {mp.nstr(worst, 4)}")

# Lemma P2 (exact reduction, see the docstring)
C_AH = math.exp(0.5) * math.pi ** 1.5 / math.sqrt(2)


def S_of_rho(rho):
    kmax = int(rho + 40 + 10 * rho ** (1 / 3))
    ks = np.arange(0, kmax + 1)
    jk = special.jv(ks, rho)
    jkm = special.jv(ks - 1, rho)
    jkp = special.jv(ks + 1, rho)
    integ = 0.5 * rho ** 2 * (jk ** 2 - jkm * jkp)
    return float(np.max(2 * math.pi * integ / rho)), int(ks[np.argmax(integ)])


# sanity of the closed form against quadrature
from scipy import integrate  # noqa: E402

for k, rho in ((0, 7.3), (5, 11.0), (30, 29.0)):
    q, _ = integrate.quad(lambda r: special.jv(k, r) ** 2 * r, 0, rho, limit=400)
    cf = 0.5 * rho ** 2 * (special.jv(k, rho) ** 2 - special.jv(k - 1, rho) * special.jv(k + 1, rho))
    check(f"closed form int_0^rho J_k^2 r dr (k={k}, rho={rho})", abs(q - cf) < 1e-9 * max(1, q))

rhos = np.concatenate([np.linspace(0.05, 10, 400), np.linspace(10, 200, 400), np.array([400.0, 800.0, 1600.0])])
vals = [S_of_rho(r) for r in rhos]
Smax = max(v[0] for v in vals)
i_max = int(np.argmax([v[0] for v in vals]))
check("Lemma P2: sup_{k, rho in [0.05,1600]} S(rho) <= C_AH", Smax <= C_AH,
      f"sup S = {Smax:.4f} at rho = {rhos[i_max]:.3f}, k = {vals[i_max][1]} (C_AH = {C_AH:.4f}); "
      f"S(200) = {S_of_rho(200.0)[0]:.4f}, S(1600) = {S_of_rho(1600.0)[0]:.4f}")

# a direct test of the reduction on one random phi (trigonometric polynomial, degree 25) and an off-centre disc
deg = 25
c = rng.normal(size=2 * deg + 1) + 1j * rng.normal(size=2 * deg + 1)
ks = np.arange(-deg, deg + 1)
phi = (c[None, :] * np.exp(1j * ks[None, :] * PSI[:, None])).sum(axis=1)
x0, rho = np.array([6.0, -3.0]), 9.0
nr, nt = 120, 256
rr, wr = np.polynomial.legendre.leggauss(nr)
rr, wr = 0.5 * rho * (rr + 1), 0.5 * rho * wr
tt = np.linspace(0, 2 * math.pi, nt, endpoint=False)
hv = E_op(phi, x0[0] + rr[:, None] * np.cos(tt), x0[1] + rr[:, None] * np.sin(tt))
lhs = float(np.sum((np.abs(hv) ** 2).mean(axis=1) * 2 * math.pi * rr * wr))
phis = phi * np.exp(1j * (x0[0] * np.cos(PSI) + x0[1] * np.sin(PSI)))
chat = np.fft.fft(phis) / NPSI
kk = np.fft.fftfreq(NPSI, d=1.0 / NPSI).astype(int)
rhs = float(np.sum(np.abs(chat) ** 2 * 2 * math.pi * 0.5 * rho ** 2
                   * (special.jv(np.abs(kk), rho) ** 2 - special.jv(np.abs(kk) - 1, rho) * special.jv(np.abs(kk) + 1, rho))))
check("Lemma P2 reduction identity (direct quadrature vs Fourier-Bessel sum)", abs(lhs - rhs) < 1e-6 * lhs,
      f"{lhs:.8f} vs {rhs:.8f}; ratio to rho||phi||^2 = {lhs / (rho * np.mean(np.abs(phi) ** 2)):.4f}")

# Net multiplicity #{i : |x - z_i| < r} <= (2r+1)^2 for a maximal 1-separated set (greedy net on a fine grid)
g = np.arange(-12, 12.0001, 0.25)
cand = np.array([(a1, a2) for a1 in g for a2 in g if a1 * a1 + a2 * a2 <= 100.0])
cand = cand[rng.permutation(len(cand))]
pts = np.empty((0, 2))
for p in cand:
    if len(pts) == 0 or np.min(np.hypot(pts[:, 0] - p[0], pts[:, 1] - p[1])) >= 1:
        pts = np.vstack([pts, p])
for r in (1, 2, 4, 9):
    probe = rng.uniform(-10, 10, size=(3000, 2))
    d = np.hypot(probe[:, None, 0] - pts[None, :, 0], probe[:, None, 1] - pts[None, :, 1])
    mult = int((d < r).sum(axis=1).max())
    check(f"net multiplicity r={r}: max #{{i:|x-z_i|<r}} <= (2r+1)^2", mult <= (2 * r + 1) ** 2, f"{mult} <= {(2 * r + 1) ** 2}")
check("|I| <= (2R+1)^2 for the R = 10 net", len(pts) <= 21 ** 2, f"|I| = {len(pts)}")

# Lemma P5: Var d_iF = 1/2, E F d_iF = 0 (independence of F(0) and grad F(0))
hh = 1e-3
var_dF = -(special.j0(hh) - 2.0 + special.j0(hh)) / hh ** 2
check("Lemma P5: Var d_iF(0) = 1/2", abs(var_dF - 0.5) < 1e-6, f"{var_dF:.8f}")
check("Lemma P5: Cov(F(0), d_iF(0)) = 0", abs((special.j0(hh) - special.j0(-hh)) / (2 * hh)) < 1e-12)
Bs = np.linspace(0.001, 1, 1000)
check("Lemma P5: 1 - e^{-B^2} <= B^2", bool(np.all(1 - np.exp(-Bs ** 2) <= Bs ** 2)))
check("Lemma P5: P(|N(0,1)| <= A) <= A", math.sqrt(2 / math.pi) <= 1)

print("ALL OK" if ok else "SOME CHECK FAILED")
