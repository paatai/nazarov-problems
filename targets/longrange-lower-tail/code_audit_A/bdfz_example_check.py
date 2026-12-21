"""Check of the example in fix F1: p(lam) = 1/log(e/(1-|lam|)) on (-1,1) is bounded, continuous and compactly supported
(so BDFZ20 Proposition 1.3 applies), but its covariance r(t) = int e^{i t lam} p(lam) dlam is not integrable.

With x = 1 - lam and f(x) = 1/log(e/x): r(t) = 2 Re[e^{it} int_0^1 f(x) e^{-itx} dx]. Integrating by parts (f(0) = 0, f(1) = 1; the
boundary term at x = 1, i.e. lam = 0, is purely imaginary after multiplication by e^{it}):
    r(t) = (2/t) Im[e^{it} K(t)],   K(t) = int_0^1 f'(x) e^{-itx} dx,   f'(x) = 1/(x (1 + log(1/x))^2).
Prediction: K(t) ~ 1/log t, so the envelope (2/t)|K(t)| ~ 2/(t log t) and 2|K(t)| log t -> 2; then int^T |r| ~ (4/pi) log log T = inf.
K is computed without singular quadrature: on [0, 1/t] via x = e^{-s} (integrand e^{-i t e^{-s}}/(1+s)^2, non-oscillatory), on
[1/t, 1] by QUADPACK's oscillatory rule (f' smooth there). Cross-check: direct 2 int_0^1 cos(t lam) p(lam) dlam for small t.
Control: p = (1-|lam|)_+, r(t) = 2(1 - cos t)/t^2 (integrable), envelope * t log t -> 0.
Run: OMP_NUM_THREADS=2 nice -n 10 python3 bdfz_example_check.py
"""
import numpy as np
from scipy.integrate import quad


def fprime(x):
    return 1.0 / (x * (1.0 + np.log(1.0 / x)) ** 2)


def K(t):
    s0 = np.log(t)
    near_re = quad(lambda s: np.cos(t * np.exp(-s)) / (1 + s) ** 2, s0, np.inf, limit=500)[0]
    near_im = -quad(lambda s: np.sin(t * np.exp(-s)) / (1 + s) ** 2, s0, np.inf, limit=500)[0]
    far_re = quad(fprime, 1.0 / t, 1.0, weight="cos", wvar=t, limit=5000)[0]
    far_im = -quad(fprime, 1.0 / t, 1.0, weight="sin", wvar=t, limit=5000)[0]
    return complex(near_re + far_re, near_im + far_im)


def r_ibp(t):
    k = K(t)
    return 2.0 / t * (np.exp(1j * t) * k).imag, k


def r_direct(t):
    p = lambda lam: 1.0 / np.log(np.e / (1.0 - lam)) if lam < 1 else 0.0
    pts = list(np.linspace(0, 1, 41)[1:-1]) + [1 - 1e-6, 1 - 1e-10]
    return 2 * quad(lambda lam: np.cos(t * lam) * p(lam), 0, 1, points=sorted(pts), limit=5000)[0]


if __name__ == "__main__":
    print("Cross-check of the integration by parts against direct quadrature (small t):")
    for t in (3.0, 10.0, 30.0, 100.0):
        print(f"  t={t:6.1f}  r_ibp={r_ibp(t)[0]:+.6e}  r_direct={r_direct(t):+.6e}")
    print("\nEnvelope: 2|K(t)| log t (prediction -> 2, slowly; |K| log t = 1 + O(1/log t)):")
    for t in (1e1, 1e2, 1e3, 1e4, 1e5, 1e6, 1e7):
        r, k = r_ibp(t)
        print(f"  t={t:8.0e}  r(t)={r:+.3e}  2|K|log t={2 * abs(k) * np.log(t):.4f}")
    print("\nControl p = (1-|lam|)_+: envelope 4/t^2 times t log t -> 0:")
    for t in (1e1, 1e2, 1e3, 1e4):
        print(f"  t={t:8.0e}  {4 / t ** 2 * t * np.log(t):.5f}")
