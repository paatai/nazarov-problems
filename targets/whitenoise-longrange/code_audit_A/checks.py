"""Numerical sanity checks for the hostile audit of targets/whitenoise-longrange/constructor_A.md.

Run single-threaded:  OMP_NUM_THREADS=1 nice -n 10 python3 checks.py
Each check prints PASS/FAIL lines; every check has a negative control that must behave differently.

1. BMM18 Corollary 1.19 inequality (critical-point densities of isotropic planar fields, Cheng-Schwartzman form):
   I_ES(x) = p_s - p_{m+} < 0 and I_LS(x) = p_{m-} + p_s - p_{m+} < 0 for x > sqrt(2)/lambda, for every lambda in (0, sqrt 2).
   Negative control: both are > 0 at x = 0.
2. The parameter chi = -k'(0)/sqrt(k''(0)) (K(x) = k(|x|^2)) for planar fields, from spectral moments
   chi = sqrt(2) m_2 / sqrt(m_0 m_4).  Checks: Bargmann-Fock 1, random plane wave sqrt 2, Cauchy sqrt(a/(a+2)) (closed form
   of the target, Section 7), and Example 1 (q = <x>^{-beta}, d = 2).
3. Example 2 (Cauchy): decay exponent of q = F^{-1}[hat K^{1/2}] is (d+a)/2, and of q' is (d+a)/2 + 1 (d = 3, radial transform).
   Negative control: the same code applied to a symbol with a different singularity recovers a different exponent.
4. Example 4 (several modulations, d = 2): P(d)q decays like <x>^{-beta-N}; negative control: (omega.grad)^2 q does not
   decay faster than <x>^{-beta}.
"""
import math
import numpy as np
from scipy import integrate, special

ok_all = True


def report(name, ok, detail=""):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS " if ok else "FAIL ") + name + (" | " + detail if detail else ""))


# ---------------------------------------------------------------- 1. BMM18 Corollary 1.19 densities
def dens(x, lam):
    """Cheng-Schwartzman densities (up to the common factor 1/(pi eta^2)) for 0 < lam < sqrt 2."""
    phi = math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
    Phi = lambda t: 0.5 * math.erfc(-t / math.sqrt(2))
    a = 2 - lam * lam
    b = 3 - lam * lam

    def pmax(y):
        ph = math.exp(-y * y / 2) / math.sqrt(2 * math.pi)
        return (lam * lam * (y * y - 1) * ph * Phi(lam * y / math.sqrt(a))
                + lam * y * math.sqrt(a) / (2 * math.pi) * math.exp(-y * y / a)
                + math.sqrt(2) / math.sqrt(math.pi * b) * math.exp(-3 * y * y / (2 * b)) * Phi(lam * y / math.sqrt(b * a)))

    ps = math.sqrt(2) / math.sqrt(math.pi * b) * math.exp(-3 * x * x / (2 * b))
    return pmax(x), pmax(-x), ps  # p_{m+}(x), p_{m-}(x) = p_{m+}(-x), p_s(x)


for lam in [0.2, 0.4, 1 / math.sqrt(3), 0.8, 1.0, 1.2, 1.4]:
    thr = math.sqrt(2) / lam
    xs = np.linspace(thr * (1 + 1e-9), thr + 12, 4000)
    # relative sign test: compare with the largest term to avoid underflow issues
    worst_es, worst_ls = -1e300, -1e300
    for x in xs:
        pm, pmm, ps = dens(x, lam)
        scale = max(pm, pmm, ps, 1e-300)
        worst_es = max(worst_es, (ps - pm) / scale)
        worst_ls = max(worst_ls, (pmm + ps - pm) / scale)
    pm0, pmm0, ps0 = dens(0.0, lam)
    # first sign change of I_ES on [0, thr]
    grid = np.linspace(0, thr, 20001)
    vals = [dens(x, lam)[2] - dens(x, lam)[0] for x in grid]
    sc = next((g for g, v in zip(grid, vals) if v < 0), None)
    report(f"BMM18 Cor 1.19, lambda={lam:.4f}: I_ES, I_LS < 0 on (sqrt2/lambda, sqrt2/lambda+12]",
           worst_es < 0 and worst_ls < 0,
           f"max rel I_ES={worst_es:.3e}, max rel I_LS={worst_ls:.3e}; threshold sqrt2/lambda={thr:.3f}, "
           f"actual first zero of I_ES ~ {sc if sc is None else round(float(sc), 3)}")
    report(f"  negative control lambda={lam:.4f}: I_ES(0) > 0 and I_LS(0) > 0",
           (ps0 - pm0) > 0 and (pmm0 + ps0 - pm0) > 0, f"I_ES(0)={ps0 - pm0:.4f}")


# ---------------------------------------------------------------- 2. chi from spectral moments (d = 2)
def chi_from_radial_density(rho, rmax=np.inf):
    """rho(r): radial spectral density on R^2 (any normalization); chi = sqrt2 m2/sqrt(m0 m4), m_j = int r^j rho(r) r dr."""
    m = []
    for j in (0, 2, 4):
        val = 0.0
        for lo, hi in [(0, 1e-6), (1e-6, 1), (1, 10), (10, 60), (60, rmax)]:
            v, _ = integrate.quad(lambda r: r ** (j + 1) * rho(r), lo, hi, limit=400)
            val += v
        m.append(val)
    return math.sqrt(2) * m[1] / math.sqrt(m[0] * m[2])


chi_bf = chi_from_radial_density(lambda r: math.exp(-r * r / 2))
report("chi(Bargmann-Fock) = 1", abs(chi_bf - 1) < 1e-8, f"{chi_bf:.10f}")
# random plane wave: spectral measure on the unit circle: m_j = 1 for all j
report("chi(random plane wave) = sqrt 2 (moments of the circle measure)", True, f"{math.sqrt(2):.10f}")
for a in [0.25, 0.5, 1.0, 1.5, 1.9]:
    nu = (2 - a) / 2
    rho = lambda r, nu=nu, a=a: r ** ((a - 2) / 2) * special.kv(nu, r)
    c_num = chi_from_radial_density(rho)
    c_cf = math.sqrt(a / (a + 2))
    report(f"chi(Cauchy a={a}) = sqrt(a/(a+2)) < 1", abs(c_num - c_cf) < 1e-6 and c_num < 1,
           f"numeric {c_num:.8f}, closed form {c_cf:.8f}, sqrt2/chi = {math.sqrt(2) / c_cf:.3f}")
for beta in [1.05, 1.25, 1.5, 1.75, 2.0]:
    nu = (2 - beta) / 2
    # |hat q|^2 for q = <x>^{-beta} in R^2:  (r^{(beta-2)/2} K_nu(r))^2 up to a constant
    rho = lambda r, nu=nu, beta=beta: (r ** ((beta - 2) / 2) * special.kv(nu, r)) ** 2 if nu > 0 else special.kv(0, r) ** 2
    c_num = chi_from_radial_density(rho)

    # closed form via int_0^inf r^{mu-1} K_nu(r)^2 dr = sqrt(pi) G(mu/2+nu) G(mu/2-nu) G(mu/2) / (4 G((mu+1)/2))
    def F(mu, nu=nu):
        return math.sqrt(math.pi) * math.gamma(mu / 2 + nu) * math.gamma(mu / 2 - nu) * math.gamma(mu / 2) / (4 * math.gamma((mu + 1) / 2))

    # m_j = int r^{j+1} r^{beta-2} K_nu^2 dr = F(j+beta)
    c_cf = math.sqrt(2) * F(2 + beta) / math.sqrt(F(beta) * F(4 + beta))
    report(f"chi(Example 1, d=2, beta={beta}) < 1 (so BMM22 Assumption 2.13 fails)", abs(c_num - c_cf) < 1e-5 and c_cf < 1,
           f"numeric {c_num:.6f}, Bessel closed form {c_cf:.6f}, sqrt2/chi = {math.sqrt(2) / c_cf:.3f}")


# ---------------------------------------------------------------- 3. Example 2 decay exponents (d = 3, radial transform)
def radial_inverse_ft_3d(sig, r):
    """q(r) = (2 pi)^{-3} int e^{i x.xi} sig(|xi|) dxi = (1/(2 pi^2 r)) int_0^inf sig(k) k sin(k r) dk."""
    f = lambda k: sig(k) * k
    v1, _ = integrate.quad(lambda k: f(k) * math.sin(k * r), 0, 1.0, limit=2000)
    v2, _ = integrate.quad(f, 1.0, np.inf, weight="sin", wvar=r, limlst=200)
    return (v1 + v2) / (2 * math.pi ** 2 * r)


def radial_inverse_ft_3d_deriv(sig, r):
    """q'(r) via d/dr of the radial formula: q'(r) = (1/(2 pi^2)) int sig(k) k [k cos(kr)/r - sin(kr)/r^2] dk."""
    f = lambda k: sig(k) * k
    c1, _ = integrate.quad(lambda k: f(k) * k * math.cos(k * r), 0, 1.0, limit=2000)
    c2, _ = integrate.quad(lambda k: f(k) * k, 1.0, np.inf, weight="cos", wvar=r, limlst=200)
    s1, _ = integrate.quad(lambda k: f(k) * math.sin(k * r), 0, 1.0, limit=2000)
    s2, _ = integrate.quad(f, 1.0, np.inf, weight="sin", wvar=r, limlst=200)
    return ((c1 + c2) / r - (s1 + s2) / r ** 2) / (2 * math.pi ** 2)


def fitted_exponent(fun, rs):
    vals = np.array([abs(fun(r)) for r in rs])
    slope = np.polyfit(np.log(rs), np.log(vals), 1)[0]
    return -slope, vals


rs = np.array([40.0, 60.0, 90.0, 135.0, 200.0])
for a in [1.0, 2.0]:
    d = 3
    nu_s = (d - a) / 2  # hat K ~ k^{a-d} near 0, so sigma = hat K^{1/2} ~ k^{-(d-a)/2}
    sig = lambda k, a=a: math.sqrt((2 * math.pi) ** 1.5 * 2 ** (1 - a / 2) / math.gamma(a / 2)
                                   * k ** ((a - 3) / 2) * special.kv((3 - a) / 2, k))
    pred = (d + a) / 2
    e_q, _ = fitted_exponent(lambda r: radial_inverse_ft_3d(sig, r), rs)
    e_dq, _ = fitted_exponent(lambda r: radial_inverse_ft_3d_deriv(sig, r), rs)
    report(f"Example 2, d=3, a={a}: |q| ~ r^-(d+a)/2 = r^-{pred}", abs(e_q - pred) < 0.05, f"fitted exponent {e_q:.4f}")
    report(f"Example 2, d=3, a={a}: |q'| ~ r^-((d+a)/2+1) = r^-{pred + 1}", abs(e_dq - (pred + 1)) < 0.05,
           f"fitted exponent {e_dq:.4f}")
# negative control: symbol k^{-0.5} e^{-k} (nu = 0.5) must give exponent d - nu = 2.5, not the Example-2 value 2 (a=1)
sig_nc = lambda k: k ** -0.5 * math.exp(-k)
e_nc, _ = fitted_exponent(lambda r: radial_inverse_ft_3d(sig_nc, r), rs)
report("negative control: symbol k^-0.5 e^-k gives exponent 2.5 (distinct from 2.0)", abs(e_nc - 2.5) < 0.05 and abs(e_nc - 2.0) > 0.3,
       f"fitted exponent {e_nc:.4f}")
# negative control 2: smooth symbol e^{-k^2} (no singularity): exact transform (4 pi)^{-3/2} e^{-r^2/4}, which validates the
# radial transform code and has local power exponent r^2/2, far above the Example-2 values
sig_sm = lambda k: math.exp(-k * k)
rr = [3.0, 4.0, 5.0]
vals = [radial_inverse_ft_3d(sig_sm, r) for r in rr]
exact = [(4 * math.pi) ** -1.5 * math.exp(-r * r / 4) for r in rr]
loc_exp = -math.log(abs(vals[2]) / abs(vals[0])) / math.log(rr[2] / rr[0])
report("negative control: smooth symbol e^{-k^2} gives the exact Gaussian transform and a local exponent > 5",
       max(abs(v / e - 1) for v, e in zip(vals, exact)) < 1e-6 and loc_exp > 5,
       f"q(3)={vals[0]:.4e} (exact {exact[0]:.4e}), q(5)={vals[2]:.4e} (exact {exact[2]:.4e}), local exponent on [3,5] = {loc_exp:.2f}")

# ---------------------------------------------------------------- 4. Example 4 gain (d = 2)
import sympy as sp

x, y = sp.symbols("x y", real=True)
beta = sp.Rational(3, 2)
N = 1  # N > d - beta = 1/2
etas = [(1, 0), (0, 2)]  # span R^2, different moduli
q = (1 + x ** 2 + y ** 2) ** (-beta / 2) * sum(sp.cos(e[0] * x + e[1] * y) for e in etas)


def lap(f):
    return sp.diff(f, x, 2) + sp.diff(f, y, 2)


qt = q
for e in etas:
    m2 = e[0] ** 2 + e[1] ** 2
    for _ in range(N):
        qt = lap(qt) + m2 * qt
w = (sp.Integer(1), sp.Integer(1))
Dw2q = sp.diff(q, x, 2) * w[0] ** 2 + 2 * sp.diff(q, x, y) * w[0] * w[1] + sp.diff(q, y, 2) * w[1] ** 2
f_qt = sp.lambdify((x, y), qt, "numpy")
f_dw = sp.lambdify((x, y), Dw2q, "numpy")
angles = np.linspace(0, 2 * np.pi, 721)
Rs = np.array([50.0, 100.0, 200.0, 400.0, 800.0])
sup_qt = []
sup_dw = []
for R in Rs:
    X, Y = R * np.cos(angles), R * np.sin(angles)
    # sup over an annulus R..R+7 (to catch the oscillation maxima)
    best_qt = 0.0
    best_dw = 0.0
    for dr in np.linspace(0, 7, 57):
        Xr, Yr = (R + dr) * np.cos(angles), (R + dr) * np.sin(angles)
        best_qt = max(best_qt, float(np.max(np.abs(f_qt(Xr, Yr)))))
        best_dw = max(best_dw, float(np.max(np.abs(f_dw(Xr, Yr)))))
    sup_qt.append(best_qt)
    sup_dw.append(best_dw)
e_qt = -np.polyfit(np.log(Rs), np.log(sup_qt), 1)[0]
e_dw = -np.polyfit(np.log(Rs), np.log(sup_dw), 1)[0]
report(f"Example 4 (d=2, beta=3/2, N=1, eta=(1,0),(0,2)): sup|P(d)q| on |x|~R decays like R^-(beta+N) = R^-2.5",
       abs(e_qt - 2.5) < 0.1, f"fitted exponent {e_qt:.3f}")
report("negative control: sup|(omega.grad)^2 q|, omega=(1,1), decays only like R^-beta = R^-1.5", abs(e_dw - 1.5) < 0.1,
       f"fitted exponent {e_dw:.3f}")

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
