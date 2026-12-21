"""Evidence for Section 3 (R3): radial component of the s-Riesz field of a uniform sphere.

k(r,t) = e_1 . int K_s(r e_1 - x) dsigma_t(x),  K_s(z) = z/|z|^{s+1},  sigma_t = normalised measure on |x| = t.

Polar form: k(r,t) = (1/Z_d) int_0^pi (r - t cos p) (r^2 + t^2 - 2 r t cos p)^{-(s+1)/2} sin^{d-2} p dp,
Z_d = int_0^pi sin^{d-2} p dp.

Checks:
  * s < d-1: k(r,t) > 0 and k(r,t) >= (d-1-s) r / (d (r+t)^{s+1})  (Lemma 3.1);
  * s = d-1: k(r,t) = r^{1-d} for t < r, 0 for t > r, r^{1-d}/2 for t = r (shell theorem).
Run: nice -n 10 python3 r3_kernel_check.py
"""
import numpy as np
from scipy.integrate import quad


def k_val(r, t, s, d):
    def integrand(p):
        num = r - t * np.cos(p)
        den = (r * r + t * t - 2 * r * t * np.cos(p)) ** ((s + 1) / 2)
        return num / den * np.sin(p) ** (d - 2)

    Z = quad(lambda p: np.sin(p) ** (d - 2), 0, np.pi)[0]
    pts = [0.0] if abs(r - t) < 1e-12 else None
    val = quad(integrand, 0, np.pi, points=pts, limit=400, epsabs=1e-13, epsrel=1e-11)[0]
    return val / Z


def main():
    ratios = np.concatenate([np.logspace(-2, 2, 81), [1.0]])
    t = 1.0
    print("== s < d-1: positivity and Lemma 3.1 lower bound ==")
    worst_overall = np.inf
    for d in (2, 3, 4, 5):
        for s in np.linspace(0.05, d - 1 - 0.05, 7):
            if s >= d - 1:
                continue
            min_ratio = np.inf
            min_k = np.inf
            for rho in ratios:
                r = rho * t
                kv = k_val(r, t, s, d)
                lb = (d - 1 - s) * r / (d * (r + t) ** (s + 1))
                min_k = min(min_k, kv)
                min_ratio = min(min_ratio, kv / lb)
            worst_overall = min(worst_overall, min_ratio)
            print(f"d={d} s={s:.3f}: min k = {min_k:.3e}, min k/lowerbound = {min_ratio:.3f}")
    print(f"smallest k/lowerbound over all cases: {worst_overall:.3f} (must be >= 1)")

    print("== s = d-1: shell theorem ==")
    for d in (2, 3, 4, 5):
        s = d - 1
        err = 0.0
        for rho in ratios:
            r = rho * t
            kv = k_val(r, t, s, d)
            if abs(r - t) < 1e-12:
                exact = 0.5 * r ** (1 - d)
            elif t < r:
                exact = r ** (1 - d)
            else:
                exact = 0.0
            err = max(err, abs(kv - exact) / max(r ** (1 - d), 1e-300))
        print(f"d={d}: max relative deviation from shell formula = {err:.2e}")


if __name__ == "__main__":
    main()
