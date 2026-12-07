"""Numerical sanity checks for blind reconstruction B (evidence only, not proof).

Run single-threaded:  OMP_NUM_THREADS=1 taskset -c 0 python3 checks.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np
from scipy import integrate
from scipy.special import gamma as Gam


def M(kappa, x, y, d):
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    if kappa == 0:
        return x**d * y ** (1 - d)
    return (d * x**kappa + (1 - d) * y**kappa) ** (1 / kappa)


def phi(kappa, u, d):
    return M(kappa, u, 1.0, d)


def check_concavity_phi():
    worst = -np.inf
    u = np.linspace(1e-4, 1, 4001)
    for kappa in [-5, -1, -0.3, 0, 0.3, 0.7, 1.0]:
        for d in [0.05, 0.3, 0.5, 0.8, 0.95]:
            f = phi(kappa, u, d)
            sec = f[2:] - 2 * f[1:-1] + f[:-2]
            worst = max(worst, sec.max())
    print(f"[P4b/D6a] max second difference of phi_kappa on (0,1], kappa<=1: {worst:.3e} (should be <= ~0)")


def check_D3():
    worst = -np.inf
    for kappa in [-5, -1, -0.3, 0, 0.3, 0.7, 1.0]:
        for d in [0.05, 0.3, 0.5, 0.8, 0.95]:
            for G in np.linspace(0.01, 0.99, 50):
                r = np.linspace(G, 1, 200)
                val = (M(kappa, G, 1.0, d) - M(kappa, G, r, d)) - (1 - d) * (1 - r)
                worst = max(worst, val.max())
    print(f"[D3] max of F(1)-F(r)-(1-delta)(1-r) over grid, kappa<=1: {worst:.3e} (should be <= ~0)")
    # kappa > 1 reverses (illustration only)
    kappa, d, G = 2.0, 0.5, 0.3
    r = np.linspace(G, 1, 200)
    val = (M(kappa, G, 1.0, d) - M(kappa, G, r, d)) - (1 - d) * (1 - r)
    print(f"[D3] illustration kappa=2: max of the same quantity = {val.max():.3e} (> 0: inequality fails for kappa>1)")


def check_L2_exponential():
    """Deficit rho((db,c)) - rho([b,c))^d for truncated exponentials on (0,c)."""
    c, b, d = 2.0, 1.0, 0.5
    rows = []
    for s in [0.5, 1, 2, 5, 10, 20]:
        Z = 1 - np.exp(-s * c)
        T = lambda x: (np.exp(-s * x) - np.exp(-s * c)) / Z
        deficit = T(d * b) - T(b) ** d
        mass_gap = T(d * b) - T(b)
        rows.append((s, deficit, mass_gap, deficit / mass_gap))
    print("[L2] truncated exponential on (0,2), b=1, delta=1/2: s, deficit, rho((db,b)), ratio")
    for r in rows:
        print("      s=%5.1f  deficit=%.3e  rho((db,b))=%.3e  ratio=%.3e" % r)
    print("      (deficit > 0 always; ratio -> 0 as s grows: no uniform linear dual bound, hence the compactness argument)")


def check_D5b():
    rng = np.random.default_rng(1)
    worst_formula = 0.0
    worst_ineq = np.inf
    for _ in range(40):
        m = rng.uniform(0.3, 4)
        eps, a = rng.uniform(0.2, 3, size=2)
        b = rng.uniform(0, 5)
        d = rng.uniform(0.05, 0.95)
        N = (eps + a) / (m * eps * a)
        theta = eps / (eps + a)
        # quadrature: val = int rho_s([b,inf))^d Gamma(m,1)(ds), rho_s propto exp(-sV)
        def Zs(s):
            return np.exp(-s) * (1 / (s * eps) + 1 / (s * a))

        def tail_s(s):
            # rho_s([b,inf)) = (e^{-s} e^{-sab}/(sa)) / Z(s), with the common factor e^{-s}/s cancelled
            return np.exp(-s * a * b) / a / (1 / eps + 1 / a)

        W = lambda s: s**m * Zs(s) / (Gam(m + 1) * N)
        val_q = integrate.quad(lambda s: tail_s(s) ** d * W(s), 0, np.inf, limit=200)[0]
        mass_q = integrate.quad(W, 0, np.inf, limit=200)[0]
        G_q = integrate.quad(lambda x: (1 + a * x) ** (-(m + 1)) / N, b, np.inf)[0]
        val_f = theta**d * (1 + d * a * b) ** (-m)
        G_f = theta * (1 + a * b) ** (-m)
        worst_formula = max(worst_formula, abs(val_q - val_f), abs(G_q - G_f), abs(mass_q - 1))
        target = (d * G_f ** (-1 / m) + 1 - d) ** (-m)
        worst_ineq = min(worst_ineq, val_f - target)
    print(f"[D5b] max |quadrature - formula| (val, G(b), mixing mass): {worst_formula:.2e}")
    print(f"[D5b] min over 40 random (m,eps,a,b>=0,delta) of val - phi_kappa(G(b)): {worst_ineq:.3e} (should be > 0)")


def check_D4_example():
    """K=(0,inf), Psi = 1 + x + x^2/2 (convex, Psi' = 1+x log-concave); G = Psi^{-m}."""
    m, d = 1.5, 0.4
    Psi = lambda x: 1 + x + x**2 / 2
    G = lambda x: Psi(x) ** (-m)
    worst = 0.0
    for x in [0.1, 0.7, 2.0, 5.0]:
        mix = integrate.quad(
            lambda s: np.exp(-s * (Psi(x) - 1)) * s ** (m - 1) * np.exp(-s) / Gam(m), 0, np.inf
        )[0]
        worst = max(worst, abs(mix - G(x)))
    print(f"[D4] mixture identity, max error at 4 points: {worst:.2e}")
    margins = []
    for b in [0.3, 1.0, 3.0]:
        target = 1 - (d * Psi(b) + 1 - d) ** (-m)
        # B' = (0, d*b]  (in B_b since alpha = 0)
        nuB = 1 - G(d * b)
        margins.append(target - nuB)
    print(f"[D4] margins 1-phi(G(b)) - nu((0,db]) for b in (0.3,1,3): {np.round(margins, 5)} (should be >= 0)")


def check_D4ii():
    """log Psi' for mu_{eps,a} (power left tail) is convex far left."""
    m, eps, a = 1.0, 1.0, 1.0
    N = (eps + a) / (m * eps * a)
    # for x <= 0: F(x) = mu((-inf,x]) = (1-eps x)^{-m}/(m eps N); G = 1 - F; q = (1-eps x)^{-(m+1)}/N
    def logPsiprime(x):
        F = (1 - eps * x) ** (-m) / (m * eps * N)
        q = (1 - eps * x) ** (-(m + 1)) / N
        Gx = 1 - F
        return np.log(q / m) - (1 + 1 / m) * np.log(Gx)

    out = []
    for x in [-3.0, -10.0, -100.0, -1000.0]:
        h = abs(x) * 1e-3
        sec = (logPsiprime(x + h) - 2 * logPsiprime(x) + logPsiprime(x - h)) / h**2
        out.append((x, sec, (m + 1) / x**2))
    print("[D4ii] mu_{1,1}, m=1: x, (log Psi')'' numerically, (m+1)/x^2")
    for r in out:
        print("      x=%8.1f  second derivative=%.4e  (m+1)/x^2=%.4e" % r)


def check_D5a_example():
    """V(x) = lam*sqrt(1+x^2), m=2 (density V^{-3} integrable), normalized; x_m=0; b>0; c=p(b)."""
    m = 2.0
    k = m + 1
    base = lambda x: np.sqrt(1 + x**2)
    Z0 = integrate.quad(lambda x: base(x) ** (-k), -np.inf, np.inf)[0]
    lam = Z0 ** (1 / k)  # p = (lam*base)^{-k} has mass 1
    V = lambda x: lam * base(x)
    p = lambda x: V(x) ** (-k)
    d = 0.3
    for b in [0.5, 2.0]:
        c = p(b)
        # V_c convex on K_c=(-b,b): second differences
        xs = np.linspace(-b + 1e-3, b - 1e-3, 2001)
        Vc = (p(xs) - c) ** (-1 / k)
        sec = Vc[2:] - 2 * Vc[1:-1] + Vc[:-2]
        # mixture identity at a point
        x0 = 0.3 * b
        Zc = lambda s: integrate.quad(lambda x: np.exp(-s * (p(x) - c) ** (-1 / k)), -b, b, limit=200)[0]
        # value formula vs direct
        muJ = integrate.quad(p, -np.inf, b)[0]
        excess = integrate.quad(lambda x: max(p(x) - c, 0.0), -b, b)[0]
        val_formula = 1 - d * muJ - (1 - d) * excess
        lam_inc = integrate.quad(lambda x: min(p(x), c), -np.inf, b)[0]
        lam0 = integrate.quad(lambda x: min(p(x), c), b, np.inf)[0]
        val_direct = (1 - d) * lam_inc + lam0
        mix_pt = integrate.quad(lambda s: s**m * np.exp(-s * (p(x0) - c) ** (-1 / k)), 0, np.inf)[0] / Gam(m + 1)
        target = (d * (1 - muJ) ** (-1 / m) + 1 - d) ** (-m)
        print(
            f"[D5a] b={b}: min 2nd diff of V_c = {sec.min():.2e} (>=0 convex); "
            f"mixture at x0: {mix_pt:.6f} vs p-c = {p(x0)-c:.6f}; "
            f"val formula {val_formula:.6f} vs direct {val_direct:.6f}; target phi(G)={target:.6f}"
        )


if __name__ == "__main__":
    check_concavity_phi()
    check_D3()
    check_L2_exponential()
    check_D5b()
    check_D4_example()
    check_D4ii()
    check_D5a_example()
