"""Paper audit 2 (v2): independent checks for Proposition K2 and Remark K2 (uniform on (0,1) times
the exponential distribution on (0,inf), kappa = 0, C = {x2 >= h(x1)}).

Knothe map: T1' = a = e^{-h}/s, T2(x) = x2 - h(x1).  Rays Phi(x1,lam) = (x1 + lam D(x1), (1-lam) h(x1)),
D = T1 - id.  We check, without using code/h3_k2_criteria.py:
 (A) hypothesis (a): for each fixed abscissa y1, lam -> height of Phi on the vertical line over y1 is strictly
     decreasing (so Phi is injective, lam decreases in x2, and the image is all of U);
 (B) hypothesis (b) by direct finite differences of rho(lam) = p(Phi)|det DPhi| (numerical Jacobian), and the
     claimed criterion min_x1 [T1' h (1+h) - h - D h'];
 (C) Remark K2(b): mu(R_delta) computed two ways (area formula over the rays, and 1 - mu(T_delta(C)) via the
     Jacobian of the interpolant) and the ratio mu(R_delta)/chi(1-s);
 (D) Step 2 inclusion by sampling: T_delta(C) lies on or above Gamma, R_delta strictly below;
 (E) Step 3 pointwise inequalities on random data: Cauchy-Schwarz determinant bound, the identity for the
     failure of the linear bound, and Hoelder for power means with exponents (gamma, 1/2) -> kappa,
     gamma = kappa/(1-2 kappa), and (gamma, 1) -> kappa, gamma = kappa/(1-kappa) (the 1D bound (eq:holder1))."""
import math
import random
import numpy as np
from scipy import integrate, optimize

shapes = {
    "linear 0.3+1.2x": (lambda x: 0.3 + 1.2 * x, lambda x: 1.2),
    "V 0.3+2|x-1/2|": (lambda x: 0.3 + 2 * abs(x - 0.5), lambda x: 2.0 * np.sign(x - 0.5)),
    "cap 1.4-4(x-1/2)^2": (lambda x: 1.4 - 4 * (x - 0.5)**2, lambda x: -8 * (x - 0.5)),
    "steep 0.1+2.5x": (lambda x: 0.1 + 2.5 * x, lambda x: 2.5),
}


def setup(h):
    s = integrate.quad(lambda x: math.exp(-h(x)), 0, 1, points=[0.5], limit=200, epsabs=1e-14)[0]
    xs = np.linspace(0, 1, 20001)
    a = np.exp(-np.array([h(x) for x in xs])) / s
    T1 = integrate.cumulative_trapezoid(a, xs, initial=0.0)
    T1 /= T1[-1]
    return s, xs, a, T1


for name, (h, hp) in shapes.items():
    s, xs, a, T1 = setup(h)
    D = T1 - xs
    hv = np.array([h(x) for x in xs])
    hpv = np.array([hp(x) for x in xs])
    crit = a * hv * (1 + hv) - hv - D * hpv
    E0 = hv**2 + hv * (a - 1) + D * hpv * (hv - 1)          # rho'(0) * e^{h} (affine in lam)
    print(f"{name}: s={s:.6f}, min D h' = {np.min(D * hpv):+.2e}, min criterion (lam=1) = {np.min(crit):+.4f}, "
          f"min rho'(0) factor = {np.min(E0):+.4f}")
    # (A) monotonicity of the height in lam on vertical lines
    lam_grid = np.linspace(0.0, 1.0, 101)
    T1f = lambda x: np.interp(x, xs, T1)
    worst = -np.inf
    for y1 in np.linspace(0.01, 0.99, 99):
        heights = []
        for lam in lam_grid:
            x1 = optimize.brentq(lambda x: x + lam * (T1f(x) - x) - y1, 0.0, 1.0, xtol=1e-13)
            heights.append((1 - lam) * h(x1))
        worst = max(worst, np.max(np.diff(heights)))
    print(f"    (A) max increment of the height along lam on 99 vertical lines: {worst:+.3e} (must be < 0)")
    # (B) direct rho monotonicity via numerical Jacobian of Phi
    rng = np.random.default_rng(1)
    viol = 0
    for x1 in np.linspace(0.005, 0.995, 199):
        if "V" in name and abs(x1 - 0.5) < 2e-3:
            continue
        eps = 1e-6
        def Phi(x, lam):
            return np.array([x + lam * (T1f(x) - x), (1 - lam) * h(x)])
        rho = []
        for lam in np.linspace(0.0, 1.0, 51):
            J1 = (Phi(x1 + eps, lam) - Phi(x1 - eps, lam)) / (2 * eps)
            J2 = (Phi(x1, lam + eps) - Phi(x1, lam - eps)) / (2 * eps)
            det = abs(J1[0] * J2[1] - J1[1] * J2[0])
            rho.append(math.exp(-Phi(x1, lam)[1]) * det)
        if np.min(np.diff(rho)) < -1e-7:
            viol += 1
    print(f"    (B) vertical fibres where rho fails to be nondecreasing (direct numerical Jacobian): {viol} of 199")
    # (C) mu(R_delta) two ways
    for d in (0.25, 0.5, 0.8):
        # area formula: rho(lam) = e^{-(1-lam)h} [h(1+lam D') + (1-lam) D h'] on (1-d,1); integrate in lam exactly
        Dp = a - 1
        def int_rho(i):
            hh, dd_, Dh = hv[i], Dp[i], D[i] * hpv[i]
            f = lambda lam: math.exp(-(1 - lam) * hh) * (hh * (1 + lam * dd_) + (1 - lam) * Dh)
            return integrate.quad(f, 1 - d, 1)[0]
        idx = np.arange(0, len(xs), 20)
        vals = np.array([int_rho(i) for i in idx])
        muR = integrate.simpson(vals, x=xs[idx])
        # 1 - mu(T_delta(C)) = 1 - int e^{-delta h} (delta + (1-delta) a) dx1
        muTd = integrate.simpson(np.exp(-d * hv) * (d + (1 - d) * a), x=xs)
        chi = 1 - s**d
        print(f"    (C) delta={d}: mu(R_delta) area formula = {muR:.6f}, 1-mu(T_delta C) = {1 - muTd:.6f}, "
              f"ratio mu(R_delta)/chi(1-s) = {muR / chi:.4f}")
    # (D) Step 2 by sampling: points of C mapped by T_delta vs Gamma
    d = 0.5
    gam_x = xs + (1 - d) * (T1 - xs)                      # abscissa of Phi(x1, 1-d)
    gam_h = d * hv                                       # height of Phi(x1, 1-d) = (1-(1-d)) h = d h
    rng = np.random.default_rng(2)
    bad = 0
    for _ in range(20000):
        x1 = rng.uniform(0, 1); x2 = h(x1) + rng.exponential()
        y1 = d * x1 + (1 - d) * T1f(x1); y2 = d * x2 + (1 - d) * (x2 - h(x1))
        if y2 < np.interp(y1, gam_x, gam_h) - 1e-9:
            bad += 1
    badR = 0
    for _ in range(20000):
        x1 = rng.uniform(0, 1); lam = rng.uniform(1 - d, 1)
        y1 = x1 + lam * (T1f(x1) - x1); y2 = (1 - lam) * h(x1)
        if y2 >= np.interp(y1, gam_x, gam_h) - 1e-12 and lam > 1 - d + 1e-6:
            badR += 1
    print(f"    (D) samples of T_delta(C) below Gamma: {bad}/20000; samples of R_delta on/above Gamma: {badR}/20000")

# (E) Step 3 and (eq:holder1) pointwise inequalities
def M(k, u, v, t):
    if k == 0:
        return u**t * v**(1 - t)
    if k == math.inf:
        return max(u, v)
    return (t * u**k + (1 - t) * v**k)**(1 / k)


rng = random.Random(3)
worst_cs = worst_id = worst_h2 = worst_h1 = -math.inf
for _ in range(200000):
    th = rng.random(); a1 = math.exp(rng.uniform(-4, 4)); c2 = math.exp(rng.uniform(-4, 4))
    lhs = ((1 - th) + th * a1) * ((1 - th) + th * c2)
    worst_cs = max(worst_cs, ((1 - th) + th * math.sqrt(a1 * c2))**2 - lhs)
    worst_id = max(worst_id, abs(lhs - ((1 - th) + th * a1 * c2) + th * (1 - th) * (1 - a1) * (1 - c2)))
    k = rng.choice([-5.0, -1.0, -0.3, 0.0, 0.2, 0.4, 0.5])
    p1, p2, q1, q2 = (math.exp(rng.uniform(-3, 3)) for _ in range(4))
    eta = rng.random()
    g2 = math.inf if k == 0.5 else (0.0 if k == 0 else k / (1 - 2 * k))
    worst_h2 = max(worst_h2, (M(k, p1 * q1, p2 * q2, eta) - M(g2, p1, p2, eta) * M(0.5, q1, q2, eta))
                   / M(k, p1 * q1, p2 * q2, eta))
    k1 = rng.choice([-5.0, -1.0, -0.3, 0.0, 0.3, 0.7, 0.95])
    g1 = 0.0 if k1 == 0 else k1 / (1 - k1)
    worst_h1 = max(worst_h1, (M(k1, p1 * q1, p2 * q2, eta) - M(g1, p1, p2, eta) * M(1.0, q1, q2, eta))
                   / M(k1, p1 * q1, p2 * q2, eta))
print(f"(E) max[CS lower bound - det] = {worst_cs:.2e} (<=0); identity residual = {worst_id:.2e}; "
      f"Hoelder (gamma,1/2)->kappa max rel. defect = {worst_h2:.2e} (<=0); (gamma,1)->kappa = {worst_h1:.2e} (<=0)")
