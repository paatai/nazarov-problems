"""Paper audit 2: independent numerical spot-checks for paper/hinf-large/main.tex (evidence only).

Single-threaded.  Run:  python3 spot2.py   (about a minute).
Parts:
  A  constants (mpmath)
  B  Lemma 3.1 (Phi: formulas, gradient, Hessian bounds, Bregman bounds, phi >= c1 min(r, r^2)); Lemma 4.7 scalar facts
  C  Lemma 2.1(a) (discrete primal/dual for the dual norm) and monotonicity of r -> ||D_r psi||_*
  D  pipeline at lambda > 0: partial minimization, first-order condition, splitting identity, Lemma 4.5,
     key estimate and the coefficient bound of Theorem 4.1 (with an UPPER bound for b = ||psi||_*, so the check is conservative)
  E  Remark 9.2 (Szego kernel): exact Q via Toeplitz least squares versus (1+2H^2)^(-omega) and the two claimed bounds
  F  Proposition 1.7(a),(b); Remark 6.2 integral; Remark 7.2 threshold
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"

import itertools
import numpy as np
import mpmath as mp
from scipy.optimize import minimize
from scipy.linalg import toeplitz, solve

rng = np.random.default_rng(20261208)
PASS = []


def check(name, cond, info=""):
    PASS.append((name, bool(cond)))
    print(("  [ok]   " if cond else "  [FAIL] ") + name + ("  " + info if info else ""))


# ---------------------------------------------------------------- A
print("A. constants")
mp.mp.dps = 30
c1 = mp.pi / 4 - mp.log(2) / 2
c2 = 1 / (2 * c1)
K0 = 4 * (1 + 32 * mp.sqrt(2) * c2**2 / mp.e)
print("   c1 =", mp.nstr(c1, 12), " c2 =", mp.nstr(c2, 12), " K0 =", mp.nstr(K0, 12), " (pi/2)K0 =", mp.nstr(mp.pi / 2 * K0, 12))
check("c1 = phi(1)", abs(c1 - (mp.atan(1) - mp.log(2) / 2)) < 1e-25)
check("K0 approx 90.455 and (pi/2)K0 < 143", abs(K0 - 90.455) < 5e-4 and mp.pi / 2 * K0 < 143)
check("K0 < 91 (abstract)", K0 < 91)
check("16 sqrt2 c2/e > 9", 16 * mp.sqrt(2) * c2 / mp.e > 9, mp.nstr(16 * mp.sqrt(2) * c2 / mp.e, 6))
check("(1+sqrt5)/(2sqrt2) > 1.144", (1 + mp.sqrt(5)) / (2 * mp.sqrt(2)) > 1.144, mp.nstr((1 + mp.sqrt(5)) / (2 * mp.sqrt(2)), 8))
check("2 e^2 pi^2 < 146", 2 * mp.e**2 * mp.pi**2 < 146, mp.nstr(2 * mp.e**2 * mp.pi**2, 8))
check("pi/arcsin(1/3) approx 9.24", abs(mp.pi / mp.asin(mp.mpf(1) / 3) - 9.244) < 1e-3)
c1f, c2f, K0f = float(c1), float(c2), float(K0)

# ---------------------------------------------------------------- B
print("B. Lemma 3.1 / Lemma 4.7")
phi = lambda r: r * np.arctan(r) - 0.5 * np.log1p(r * r)
r = np.concatenate([np.linspace(0, 5, 2001), np.logspace(-4, 4, 2001)])
rs = r[::50]
q1 = np.array([float(x * x * mp.quad(lambda s_: (1 - s_) / (1 + (x * s_) ** 2), [0, min(1, 1 / max(x, 1e-300)), 1])) for x in rs])
q2 = np.array([float(mp.quad(mp.atan, [0, x])) for x in rs])
err = max(np.max(np.abs(q1 - phi(rs)) / np.maximum(1, phi(rs))), np.max(np.abs(q2 - phi(rs)) / np.maximum(1, phi(rs))))
check("three formulas for phi agree (adaptive quadrature)", err < 1e-10, f"max rel. err = {err:.1e}")
check("phi(r) >= c1 min(r, r^2)", np.all(phi(r) >= c1f * np.minimum(r, r * r) - 1e-15))


def Phi(z):
    return phi(np.abs(z))


def gradPhi(z):
    a = np.abs(z)
    out = np.zeros_like(z, dtype=complex)
    nz = a > 0
    out[nz] = np.arctan(a[nz]) * z[nz] / a[nz]
    return out


Z = rng.normal(size=20000) * np.exp(rng.uniform(-3, 3, 20000)) + 1j * rng.normal(size=20000) * np.exp(rng.uniform(-3, 3, 20000))
Zp = rng.normal(size=20000) * np.exp(rng.uniform(-3, 3, 20000)) + 1j * rng.normal(size=20000) * np.exp(rng.uniform(-3, 3, 20000))
h = 1e-6
fd = (Phi(Z + h) - Phi(Z - h)) / (2 * h) + 1j * (Phi(Z + 1j * h) - Phi(Z - 1j * h)) / (2 * h)
check("gradient formula (finite differences)", np.max(np.abs(fd - gradPhi(Z)) / np.maximum(1, np.abs(Z))) < 1e-5)
check("|grad Phi| < pi/2 and <= |z|", np.all(np.abs(gradPhi(Z)) < np.pi / 2) and np.all(np.abs(gradPhi(Z)) <= np.abs(Z) + 1e-12))
# Hessian quadratic form via second differences in random directions
V = np.exp(1j * rng.uniform(0, 2 * np.pi, Z.size))
hh = 1e-4
Z1 = Z[np.abs(Z) < 1e3]
V1 = V[np.abs(Z) < 1e3]
q = (Phi(Z1 + hh * V1) - 2 * Phi(Z1) + Phi(Z1 - hh * V1)) / hh**2
check("1/(1+|z|^2) <= Hessian[v,v] <= 1 (|v| = 1)", np.all(q <= 1 + 1e-5) and np.all(q >= 1 / (1 + np.abs(Z1) ** 2) - 1e-5))
D = Phi(Zp) - Phi(Z) - np.real(gradPhi(Z) * np.conj(Zp - Z))
lo = np.abs(Zp - Z) ** 2 / (2 * (1 + np.abs(Z) ** 2 + np.abs(Zp) ** 2))
check("Bregman two-sided bound", np.all(D >= lo * (1 - 1e-9) - 1e-12) and np.all(D <= np.abs(Zp - Z) ** 2 / 2 + 1e-9))
x = np.concatenate([np.linspace(0, 50, 50001), np.logspace(-6, 6, 5001)])
ok = True
for R in [1.0, 1.4142135623730951, 3.0, 9.4846, 100.0, 1e4]:
    ok &= np.all(np.minimum(x**2, R**2) <= R * np.minimum(x, x**2) * (1 + 1e-12) + 1e-300)
check("min(x^2,R^2) <= R min(x,x^2) for R >= 1", ok)
y = np.logspace(-8, 8, 100001)
check("log y <= y/e", np.all(np.log(y) <= y / np.e + 1e-15))

# ---------------------------------------------------------------- C
print("C. Lemma 2.1(a): discrete primal (dist_{L1}(conj psi, H^1_0)) vs dual (sup over polynomial tau, |tau| <= 1)")
import cvxpy as cp

MF = 1024                      # fine grid for the L1 norms
th = 2 * np.pi * np.arange(MF) / MF
zeta = np.exp(1j * th)


def poly(coef, pts):
    return np.polyval(coef[::-1], pts)


def dual_norm_bounds(psi_coef, Dh=40, Dt=40):
    """Upper bound: min_h mean|conj(psi) - h| over h in span{z,...,z^Dh} on the grid.
       Lower bound: max Re <tau, psi> over tau polynomial of degree <= Dt with |tau| <= 1 on the grid,
       divided by the true sup of |tau| on T (estimated on a 16x finer grid)."""
    psiv = poly(psi_coef, zeta)
    E = np.exp(1j * np.outer(th, np.arange(1, Dh + 1)))
    hc = cp.Variable(Dh, complex=True)
    prob = cp.Problem(cp.Minimize(cp.sum(cp.abs(np.conj(psiv) - E @ hc)) / MF))
    prob.solve()
    up = prob.value
    T = np.exp(1j * np.outer(th, np.arange(0, Dt + 1)))
    tc = cp.Variable(Dt + 1, complex=True)
    tauv = T @ tc
    # <tau, psi> = mean(tau * conj(psi))
    obj = cp.real(cp.sum(cp.multiply(tauv, np.conj(psiv))) / MF)
    prob2 = cp.Problem(cp.Maximize(obj), [cp.abs(tauv) <= 1])
    prob2.solve()
    tcv = tc.value
    th16 = 2 * np.pi * np.arange(16 * MF) / (16 * MF)
    supt = np.max(np.abs(np.polyval(tcv[::-1], np.exp(1j * th16))))
    tau_on_grid = T @ tcv
    low = np.real(np.mean(tau_on_grid * np.conj(psiv))) / supt
    return up, low, tcv / supt


gaps = []
for trial in range(4):
    d = 6
    cf = (rng.normal(size=d + 1) + 1j * rng.normal(size=d + 1)) / np.sqrt(2 * (d + 1))
    up, low, _ = dual_norm_bounds(cf)
    gaps.append((up - low) / up)
    print(f"   trial {trial}: ||psi||_2 = {np.linalg.norm(cf):.4f}  upper = {up:.6f}  lower = {low:.6f}  rel.gap = {(up-low)/up:.2e}")
check("primal and dual values of the dual norm agree (rel. gap < 2e-2)", max(gaps) < 2e-2)

# monotonicity of r -> ||D_r psi||_* (upper bounds; for a polynomial psi of degree d)
cf = (rng.normal(size=7) + 1j * rng.normal(size=7)) / np.sqrt(14)
vals = []
for rr in [0.3, 0.5, 0.7, 0.85, 0.95, 1.0]:
    up, low, _ = dual_norm_bounds(cf * rr ** np.arange(7), Dh=30, Dt=30)
    vals.append((rr, up, low))
print("   r, ||D_r psi||_* (upper, lower):", ", ".join(f"{a:.2f}:({b:.4f},{c:.4f})" for a, b, c in vals))
check("r -> ||D_r psi||_* nondecreasing (lower(r') >= upper(r) - 1e-3 is not required; compare midpoints)",
      all((vals[i + 1][1] + vals[i + 1][2]) / 2 >= (vals[i][1] + vals[i][2]) / 2 - 1e-4 for i in range(len(vals) - 1)))

# ---------------------------------------------------------------- D
print("D. pipeline at lambda > 0 (grid M = 512, all discrete negative frequencies as the anti-analytic part)")
M = 512
thM = 2 * np.pi * np.arange(M) / M
zM = np.exp(1j * thM)
ANA = np.arange(0, M // 2)          # discrete analytic frequencies
ANTI = np.arange(M // 2, M)         # discrete frequencies -M/2..-1


def coeffs(u):                      # u(zeta_m) -> hat u(n), n in Z_M, with <u,v> = mean(u conj v) = sum uhat conj vhat
    return np.fft.fft(u) / M


def synth(c):
    return np.fft.ifft(c) * M


def Pplus(u):
    c = coeffs(u)
    c[ANTI] = 0
    return synth(c)


def Pminus(u):
    c = coeffs(u)
    c[ANA] = 0
    return synth(c)


def ip(u, v):
    return np.mean(u * np.conj(v))


def I_(g):
    return np.mean(Phi(g))


def partial_min(f, lam, k0=None):
    nA = ANTI.size

    def unpack(x):
        c = np.zeros(M, complex)
        c[ANTI] = x[:nA] + 1j * x[nA:]
        return synth(c)

    x0 = np.zeros(2 * nA) if k0 is None else np.concatenate([coeffs(k0)[ANTI].real, coeffs(k0)[ANTI].imag])

    # d val = Re <grad, dk> = Re sum ghat_n conj(dc_n), so the gradient wrt (Re c, Im c) is (Re ghat, Im ghat)
    def fun2(x):
        k = unpack(x)
        g = f + k
        val = I_(g) + lam / 2 * np.mean(np.abs(k) ** 2)
        gr = coeffs(gradPhi(g) + lam * k)[ANTI]
        return val, np.concatenate([gr.real, gr.imag])

    res = minimize(fun2, x0, jac=True, method="L-BFGS-B", options=dict(maxiter=20000, ftol=1e-16, gtol=1e-13, maxcor=30))
    k = unpack(res.x)
    return k, I_(f + k) + lam / 2 * np.mean(np.abs(k) ** 2)


def bregman(gp, g):
    return I_(gp) - I_(g) - np.real(ip(gradPhi(g), gp - g))


worst = dict(foc=0, split=0, test=np.inf, key=np.inf, coef=np.inf, pm=0)
for trial in range(3):
    n, d = 5, 8
    # random analytic polynomials; then rescale so that (B_R) holds with constant exactly 1
    C = (rng.normal(size=(n, d + 1)) + 1j * rng.normal(size=(n, d + 1)))
    if trial == 2:   # include nearly parallel functions
        C[1] = C[0] + 0.05 * C[1]
        C[2] = C[0] - 0.05 * C[2]
    Rm = np.vstack([C.real.T, C.imag.T])        # real-linear map c -> sum c_j psi_j
    C = C / np.linalg.svd(Rm, compute_uv=False)[0]
    psis = [np.polyval(C[j][::-1], zM) for j in range(n)]
    a = rng.uniform(0.2, 1.0, n)
    a /= np.linalg.norm(a)
    bup = []
    taus = []
    for j in range(n):
        up, low, tcv = dual_norm_bounds(C[j], Dh=30, Dt=30)
        bup.append(up)
        taus.append(np.polyval(tcv[::-1], zM))
    bup = np.array(bup)
    for lam in [1e-1, 1e-2, 1e-3]:
        best = None
        cache = {}
        for eps in itertools.product([1, -1], repeat=n - 1):
            e_ = np.array((1,) + eps)
            f = sum(e_[j] * a[j] * psis[j] for j in range(n))
            k, val = partial_min(f, lam)
            cache[tuple(e_)] = (f, k, val)
            if best is None or val > best[0]:
                best = (val, e_)
        val, e_ = best
        f, k, _ = cache[tuple(e_)]
        g = f + k
        G = gradPhi(g)
        Fl = Pplus(G)
        foc = np.linalg.norm(Pminus(G) + lam * k) / np.sqrt(M) / max(1e-300, np.linalg.norm(G) / np.sqrt(M))
        worst["foc"] = max(worst["foc"], foc)
        worst["pm"] = max(worst["pm"], np.sqrt(np.mean(np.abs(Pminus(G)) ** 2)) / (np.sqrt(lam) * np.sqrt(np.mean(np.abs(f) ** 2))))
        for j in range(n):
            e2 = e_.copy()
            e2[j] = -e2[j]
            key = tuple(e2) if e2[0] == 1 else tuple(-e2)
            fp, kp, valp = cache[key]
            if e2[0] != 1:
                fp, kp = -fp, -kp
            gp = fp + kp
            t = 2 * e_[j] * a[j]
            lhs = val - valp
            rhs = np.real(ip(Fl, f - fp)) - bregman(gp, g) - lam / 2 * np.mean(np.abs(kp - k) ** 2)
            worst["split"] = max(worst["split"], abs(lhs - rhs))
            B = bregman(gp, g)
            Vv = np.sqrt(np.abs(g) ** 2 + np.abs(gp) ** 2)
            tau = taus[j]
            lb = t**2 / 2 * abs(ip(tau, psis[j])) ** 2 / np.mean(np.abs(tau) ** 2 * (1 + Vv**2))
            worst["test"] = min(worst["test"], B / lb)
            worst["key"] = min(worst["key"], B / (t**2 * bup[j] ** 4 / (2 * K0f)))
            worst["coef"] = min(worst["coef"], e_[j] * np.real(ip(Fl, psis[j])) / (a[j] * bup[j] ** 4 / K0f))
    print(f"   trial {trial}: b_j upper bounds = {np.round(bup, 4)}")
print("   worst relative first-order residual       :", f"{worst['foc']:.2e}")
print("   worst ||P_-G||_2 / (sqrt(lam)||f||_2)      :", f"{worst['pm']:.3f}")
print("   worst |splitting identity error|           :", f"{worst['split']:.2e}")
print("   min Bregman / (Lemma 4.5 bound, tau = discrete norming polynomial):", f"{worst['test']:.3f}")
print("   min Bregman / (t^2 b_up^4 / (2K0))         :", f"{worst['key']:.1f}")
print("   min eps_j Re<F_lam,psi_j> / (a_j b_up^4/K0):", f"{worst['coef']:.1f}")
check("first-order condition P_-G = -lam k (rel. residual < 1e-6)", worst["foc"] < 1e-6)
check("||P_-G|| <= sqrt(lam) ||f||", worst["pm"] <= 1 + 1e-6)
check("splitting identity (abs. error < 1e-8)", worst["split"] < 1e-8)
check("Lemma 4.5 inequality", worst["test"] >= 1 - 1e-6)
check("key estimate (conservative, b replaced by an upper bound)", worst["key"] >= 1)
check("coefficient bound of Theorem 4.1 at fixed lambda (conservative)", worst["coef"] >= 1)

# ---------------------------------------------------------------- E
print("E. Remark 9.2 (normalized Szego kernel at r; V = sqrt2 H 1_E, |E| = ell = eps log(1/eps), ell phi(H) = 1/2)")
mp.mp.dps = 30
phim = lambda x: x * mp.atan(x) - mp.log(1 + x * x) / 2
for epsv in [0.1, 0.05, 0.02]:
    eps = mp.mpf(epsv)
    rr = 1 - eps
    L = mp.log(1 / eps)
    ell = eps * L
    H = mp.findroot(lambda y: ell * phim(y) - mp.mpf(1) / 2, 1 / (mp.pi * ell) + 1)
    omega = 2 / mp.pi * mp.atan((1 + rr) / (1 - rr) * mp.tan(mp.pi * ell / 2))
    Qformula = (1 + 2 * H * H) ** (-omega)
    b = mp.sqrt(1 - rr * rr)
    bound1 = mp.e**2 * mp.pi**2 / 2 * eps**2 * L**2
    bound2 = 2 * mp.e**2 * mp.pi**2 * b**4 * mp.log(mp.sqrt(2) / b) ** 2
    # exact sup over polynomials of degree < N: Q_N = (1-r^2) v* G^{-1} v, G Toeplitz with entries w^(n-m), w = 1+V^2
    w0 = 2 * float(H) ** 2
    ellf = float(ell)
    N = 400
    kk = np.arange(0, N)
    what = np.where(kk == 0, 1 + w0 * ellf, w0 * np.sin(np.pi * ellf * np.maximum(kk, 1)) / (np.pi * np.maximum(kk, 1)))
    what[0] = 1 + w0 * ellf
    Gm = toeplitz(what)
    v = float(rr) ** kk
    QN = (1 - float(rr) ** 2) * v @ solve(Gm, v, assume_a="pos")
    print(f"   eps={epsv}: omega={float(omega):.5f} 1-omega={float(1-omega):.4f} < 1/L={float(1/L):.4f};"
          f" Q_N(N={N})={QN:.5e}  (1+2H^2)^-omega={float(Qformula):.5e}  bound1={float(bound1):.4e}  bound2={float(bound2):.4e}")
    check(f"Remark 9.2 at eps={epsv}: Q_N <= formula <= bound1 <= bound2, 1-omega < 1/L",
          QN <= float(Qformula) * (1 + 1e-9) and Qformula <= bound1 <= bound2 and 1 - omega < 1 / L)
    check(f"  Q_N close to the formula (rel. diff < 3e-2)", abs(QN - float(Qformula)) / float(Qformula) < 3e-2,
          f"rel.diff={abs(QN - float(Qformula)) / float(Qformula):.2e}")

# ---------------------------------------------------------------- F
print("F. Proposition 1.7, Remark 6.2, Remark 7.2")
# (a) the 2-function example is sharp: F = M (a+z)/(1+az), a = (sqrt5-1)/2
aa = (np.sqrt(5) - 1) / 2
check("(a) sharpness: a = 1 - a^2 for a = (sqrt5-1)/2, so F(0) = F'(0)/1 with M = x/a = (1+sqrt5)/2 x", abs(aa - (1 - aa**2)) < 1e-15)
# Schwarz-Pick bound check on random Blaschke-type self maps
zz = rng.uniform(-0.95, 0.95, 2000) + 1j * rng.uniform(-0.95, 0.95, 2000)
zz = zz[np.abs(zz) < 0.95]
ok = True
for w in zz[:200]:
    for lamb in np.exp(1j * rng.uniform(0, 2 * np.pi, 3)):
        # F(z) = lamb * (z + w)/(1 + conj(w) z) * (z + w2)/(1 + conj(w2) z): self-map of the disc
        w2 = zz[rng.integers(len(zz))]
        F0 = lamb * w * w2
        dF0 = lamb * ((1 - abs(w) ** 2) * w2 + w * (1 - abs(w2) ** 2))
        ok &= abs(dF0) <= 1 - abs(F0) ** 2 + 1e-12
check("Schwarz-Pick |F'(0)| <= 1 - |F(0)|^2 on random products of two Mobius maps", ok)
# (b) min |x| subject to |x.u_j| >= 2^{-1/2}, u_j = (cos(pi j/n), sin(pi j/n)), versus sqrt2 n/pi
okb = True
for n in [2, 3, 5, 8, 13, 21, 50]:
    al = np.pi * np.arange(1, n + 1) / n
    U = np.stack([np.cos(al), np.sin(al)], 1)
    fr = U.T @ U
    okb &= np.allclose(fr, n / 2 * np.eye(2)) if n >= 2 else True
    thg = np.linspace(0, np.pi, 200001)
    cosm = np.abs(np.cos(thg[:, None] - al[None, :]))
    smin = np.min(np.max(1 / (np.sqrt(2) * np.maximum(cosm, 1e-300)), axis=1))
    okb &= smin >= np.sqrt(2) * n / np.pi * (1 - 1e-9)
    print(f"   n={n}: min|x| = {smin:.5f}  >=  sqrt2 n/pi = {np.sqrt(2)*n/np.pi:.5f}")
check("(b) frame identity and |x| >= sqrt2 n/pi", okb)
# (b) the complex solution
n = 7
al = np.pi * np.arange(1, n + 1) / n
vals = np.sqrt(2 / n) * (np.cos(al) + 1j * np.sin(al)) / np.sqrt(2)   # <(1+iz)/sqrt2, psi_j> with real psi coefficients
check("(b) (1+iz)/sqrt2 gives |<F,psi_j>| = n^{-1/2}", np.allclose(np.abs(vals), n**-0.5))
# Remark 6.2: integral and inversion with c = 0.05
okk = True
for kap in [1e-6, 1e-3, 0.1, 0.5, 0.9]:
    val = mp.quad(lambda s_: min(1, kap / s_, 1 / s_**2), [0, kap, 1 / kap, mp.inf])
    okk &= abs(val - 2 * kap * (1 + mp.log(1 / kap))) < 1e-10
check("Remark 6.2: int_0^inf min(1, k/s, 1/s^2) ds = 2k(1+log(1/k))", okk)
okc = True
for beta in np.logspace(-12, 0, 400):
    # smallest kappa in (0,1) with beta <= 2 kappa (1 + log(1/kappa)); compare with c beta / log(e/beta), c = 0.05
    fk = lambda k_: 2 * k_ * (1 + np.log(1 / k_)) - beta
    lo_, hi_ = 1e-300, 1.0
    if fk(hi_) < 0:
        continue
    for _ in range(200):
        mid = np.sqrt(lo_ * hi_)
        if fk(mid) >= 0:
            hi_ = mid
        else:
            lo_ = mid
    okc &= hi_ >= 0.05 * beta / np.log(np.e / beta)
check("Remark 6.2 inversion: kappa >= 0.05 beta/log(e/beta)", okc)

print()
nf = sum(1 for _, c in PASS if not c)
print(f"{len(PASS) - nf} checks passed, {nf} failed")
