"""Consistency of Theorem F4(a) (lower bound, n >= n0) with the paper's
Theorem H(b) upper bound eps*_ball <= theta_n(lam) - 1 (p > n/(n-2)).
theta_n(lam) = max_{v in [lam, 1+lam]} h(v), h(v) = v^{n-2}(n - (n-2)(v-lam)^2)/2.
A0 is unknown; any A0 >= 1 only lowers the F4 bound, so A0 = 1 is the
most demanding test.  Evidence only."""
import numpy as np
for lam in (0.02, 0.05, 0.1, 0.3, 0.7):
    for p in (1.5, 3.0, 10.0):
        epsB = lam / (2 * (1 + lam) * (p - 1))
        n0 = (8 / lam ** 2) * max(0.0, np.log(4 * (1 + lam) * (p - 1) / lam ** 2))
        n = max(3, int(np.ceil(n0)))
        gain = min(1.0, epsB ** 2 / (4 * 1.0 + 2 * epsB ** 2))
        lowF4 = (1 + gain) ** (1 / p) - 1
        v = np.linspace(lam, 1 + lam, 200001)
        logh = (n - 2) * np.log(v) + np.log(np.maximum(n - (n - 2) * (v - lam) ** 2, 1e-300) / 2)
        log_theta = logh.max()
        hb = "n/a (p <= n/(n-2))" if p <= n / (n - 2) else "log(theta_n) = %.3g" % log_theta
        ok = (p <= n / (n - 2)) or (np.log1p(lowF4) <= log_theta)
        print("lam=%.2f p=%4.1f  n0=%9.1f  F4 lower eps* >= %.3e   H(b): %s   consistent: %s"
              % (lam, p, n0, lowF4, hb, ok))
