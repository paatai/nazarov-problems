"""Numerical evidence for Theorem 9.1 (Section 9) of the paper: geometric amplitudes.

Same shells as in Theorem A, amplitudes Lam_n = Lam kappa^n:
  x(t) = a e^-t e_0 + Lam sum_{n>=1} kappa^n 2^-n Z(2^n (t-1) + 2) e_n,   g = Lam sum kappa^n 2^-n psi(...) e_n.
With C_* = 2^(11/4) e^2 m1 / J (~ 329.55), the proof gives, for 1 < kappa <= 2^(1/4) and
Lam = gamma_kappa a / (2^(11/4) e m1), the chord bound
  ||g(s)-g(t)|| <= gamma_kappa ||x(s)-x(t)||,   gamma_kappa = C_* sqrt(1 - kappa^-2),
and, with beta = log2 kappa and c = Lam J e^-3 / kappa,
  ||x(1 +- h) - x(1)|| >= c h^(1-beta),  ||x'(1 +- h)|| >= c h^(-beta)   (0 < h <= 1/2).
In the theorem kappa^-2 = 1 - gamma^2/C_*^2 with gamma <= 1, so kappa is extremely close to 1, and the power law
only shows up after ~ C_*^2 / gamma^2 modes; here moderate kappa (for which gamma_kappa > 1) are used to test the
mechanism on 44 modes.  Evidence only.
Run:  python3 check_power.py > check_power_output.txt
"""
import numpy as np

from bump import J, Response, m1, psi

rng = np.random.default_rng(9)
R = Response(1.0)
N = 44
n = np.arange(1, N + 1)
alpha = 2.0 ** (-n)
a = 0.5
Cstar = 2 ** 2.75 * np.e**2 * m1 / J


def tau(t):
    return (np.asarray(t, dtype=float)[:, None] - 1.0) / alpha[None, :] + 2.0


print(f"C_* = 2^(11/4) e^2 m1 / J = {Cstar:.4f}")
print("kappa   beta    gamma_kappa   max chord ratio   ratio/gamma_kappa   min incr/(c h^(1-beta))   "
      "min ||x'||/(c h^-beta)   fitted slope of log||x(1-h)-x(1)|| (expected 1-beta)")
for kappa in [1.01, 1.02, 1.05, 1.1, 1.15, 2.0**0.25]:
    gk = Cstar * np.sqrt(1 - kappa**-2)
    Lam = gk * a / (2 ** 2.75 * np.e * m1)
    amp = Lam * kappa**n * alpha

    def x(t):
        return np.hstack([a * np.exp(-np.asarray(t))[:, None], amp[None, :] * R.Z(tau(t))])

    def g(t):
        return np.hstack([np.zeros((len(t), 1)), amp[None, :] * psi(tau(t))])

    def xdiff(s, t):
        d0 = -a * np.exp(-s) * np.expm1(-(t - s))
        return np.hstack([d0[:, None], amp[None, :] * R.diff(tau(s), tau(t))])

    def dx(t):
        return np.hstack([-a * np.exp(-np.asarray(t))[:, None], (Lam * kappa**n)[None, :] * R.dZ(tau(t))])

    pts = np.concatenate([rng.uniform(0, 3, 30000), 1 - 2.0 ** (-rng.uniform(0, 40, 50000)),
                          1 + 2.0 ** (-rng.uniform(0, 40, 20000))])
    s = rng.choice(pts, 120000)
    t = rng.choice(pts, 120000)
    lo, hi = np.minimum(s, t), np.maximum(s, t)
    keep = hi - lo > 1e-15
    lo, hi = lo[keep], hi[keep]
    ratio = (np.linalg.norm(g(lo) - g(hi), axis=1) / np.linalg.norm(xdiff(lo, hi), axis=1)).max()

    beta = np.log2(kappa)
    c = Lam * J * np.exp(-3) / kappa
    hs = 2.0 ** (-np.arange(1, 41, dtype=float))
    one = np.ones_like(hs)
    incl = np.linalg.norm(xdiff(one - hs, one), axis=1)
    incr = np.linalg.norm(xdiff(one, one + hs), axis=1)
    drv = np.minimum(np.linalg.norm(dx(one - hs), axis=1), np.linalg.norm(dx(one + hs), axis=1))
    q_inc = min((incl / (c * hs ** (1 - beta))).min(), (incr / (c * hs ** (1 - beta))).min())
    q_drv = (drv / (c * hs ** (-beta))).min()
    sel = hs <= 2.0**-20
    slope = np.polyfit(np.log(hs[sel]), np.log(incl[sel]), 1)[0]
    print(f"{kappa:.4f}  {beta:.4f}  {gk:10.4f}    {ratio:12.4f}      {ratio / gk:10.4f}        "
          f"{q_inc:14.3f}            {q_drv:14.3f}          {slope:.4f} ({1 - beta:.4f})")
