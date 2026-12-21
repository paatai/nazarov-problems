"""Sanity check (evidence only) of the shift polynomial and of the deterministic lemma (Lemma 4) of blind reconstruction B.

For m = 1, 2 and odd n: build h~ = H_n / mu_n as an actual homogeneous polynomial from its Bombieri-Weyl coefficient vector
c = (1/mu_n) * int sgn(y_0) kappa(y) dsigma(y), kappa(y)_alpha = (n!/alpha!)^{1/2} y^alpha (exact moments), evaluate it on S^m,
compare with the closed form G_n(x_0) = E[Psi(psi(x_0) R)], and check |c|^2 <= 1/mu_n.
Then draw samples f of Kostlan's ensemble, rescale g = f / max(sup|f|, sup|grad_T f|/sqrt n) (so that g lies in the set A_n of
the proof, up to grid error), and count the sign changes of F = lam*h~ + g along meridians (m = 2) or around the circle (m = 1).
"""
import itertools
import math

import numpy as np
from scipy import integrate, special

rng = np.random.default_rng(20261221)


def mu(n, m):
    return math.exp(math.lgamma((n + 1) / 2) + math.lgamma((m + 1) / 2)
                    - 0.5 * math.log(math.pi) - math.lgamma((n + m + 1) / 2))


def Gt_formula(t, n):
    if abs(t) >= 1:
        return math.copysign(1.0, t)
    p = t / math.sqrt(1 - t * t)
    f = lambda r: special.erf(p * r / math.sqrt(2)) * math.exp(
        n * math.log(r) - r * r / 2 - ((n - 1) / 2) * math.log(2) - math.lgamma((n + 1) / 2))
    return integrate.quad(f, max(1e-12, math.sqrt(n) - 40), math.sqrt(n) + 40, limit=400, epsabs=1e-13)[0]


def multi_indices(n, m):
    return [a for a in itertools.product(range(n + 1), repeat=m + 1) if sum(a) == n]


def log_sqrt_multinom(n, a):
    return 0.5 * (math.lgamma(n + 1) - sum(math.lgamma(k + 1) for k in a))


def shift_coeffs(n, m):
    """c_alpha = (n!/alpha!)^{1/2} int sgn(y_0) y^alpha dsigma / mu_n, via E[sgn(Z_0) Z^alpha] = E|Z|^n int sgn(y_0) y^alpha."""
    logEZn = (n / 2) * math.log(2) + math.lgamma((n + m + 1) / 2) - math.lgamma((m + 1) / 2)
    idx = multi_indices(n, m)
    c = np.zeros(len(idx))
    for j, a in enumerate(idx):
        if a[0] % 2 == 0 or any(k % 2 for k in a[1:]):
            continue
        lg = (a[0] / 2) * math.log(2) + math.lgamma((a[0] + 1) / 2) - 0.5 * math.log(math.pi)  # E|Z_0|^{a0}
        for k in a[1:]:
            lg += math.lgamma(k + 1) - math.lgamma(k / 2 + 1) - (k / 2) * math.log(2)  # log (k-1)!!
        c[j] = math.exp(log_sqrt_multinom(n, a) + lg - logEZn) / mu(n, m)
    return idx, c


def evaluate(idx, coeff_times_weight, pts):
    """p(x) = sum_alpha coeff_alpha * x^alpha for points pts (N x (m+1))."""
    out = np.zeros(pts.shape[0])
    for a, w in zip(idx, coeff_times_weight):
        if w != 0.0:
            out += w * np.prod(pts ** np.array(a), axis=1)
    return out


def kostlan_weights(n, idx):
    return np.array([math.exp(log_sqrt_multinom(n, a)) for a in idx])


def run_m1(n, lam, trials):
    idx, c = shift_coeffs(n, 1)
    w = kostlan_weights(n, idx)
    th = np.linspace(0, 2 * np.pi, 20001)[:-1]
    pts = np.stack([np.cos(th), np.sin(th)], axis=1)  # x_0 = cos(th)
    # h~ as a polynomial: coefficient of x^alpha is c_alpha (n!/alpha!)^{1/2}
    h = evaluate(idx, c * w, pts)
    closed = np.array([Gt_formula(t, n) for t in pts[::500, 0]])
    err = np.max(np.abs(h[::500] - closed))
    bad = 0
    for _ in range(trials):
        f = evaluate(idx, rng.standard_normal(len(idx)) * w, pts)
        df = np.gradient(np.concatenate([f[-1:], f, f[:1]]), th[1] - th[0])[1:-1]
        g = f / max(np.max(np.abs(f)), np.max(np.abs(df)) / math.sqrt(n))
        F = lam * h + g
        changes = np.count_nonzero(np.sign(F) != np.sign(np.roll(F, 1)))
        bad += changes != 2
    return err, float(c @ c), 1 / mu(n, 1), bad


def run_m2(n, lam, trials):
    idx, c = shift_coeffs(n, 2)
    w = kostlan_weights(n, idx)
    th = np.linspace(-np.pi / 2, np.pi / 2, 801)  # latitude, x_0 = sin(th)
    ph = np.linspace(0, 2 * np.pi, 241)[:-1]
    TH, PH = np.meshgrid(th, ph, indexing="ij")
    pts = np.stack([np.sin(TH), np.cos(TH) * np.cos(PH), np.cos(TH) * np.sin(PH)], axis=-1).reshape(-1, 3)
    h = evaluate(idx, c * w, pts).reshape(TH.shape)
    closed = np.array([Gt_formula(t, n) for t in np.sin(th[::40])])
    err = np.max(np.abs(h[::40, 0] - closed))
    bad = 0
    for _ in range(trials):
        f = evaluate(idx, rng.standard_normal(len(idx)) * w, pts).reshape(TH.shape)
        dth = np.gradient(f, th[1] - th[0], axis=0)
        dph = np.gradient(f, ph[1] - ph[0], axis=1) / np.maximum(np.cos(TH), 1e-3)
        grad = np.sqrt(dth ** 2 + dph[:, :] ** 2)[20:-20]  # drop rows next to the poles (chart singularity)
        g = f / max(np.max(np.abs(f)), np.max(grad) / math.sqrt(n))
        F = lam * h + g
        changes = np.count_nonzero(np.sign(F[1:, :]) != np.sign(F[:-1, :]), axis=0)  # sign changes along each meridian
        bad += np.any(changes != 1)
    return err, float(c @ c), 1 / mu(n, 2), bad


def main():
    lam = 45.0  # the proof's choice with a = 1/2 is lam = 1 + max(2/Psi(1/4), 2/(sqrt 3 kappa_{1/2})) ~ 43.7
    for n in (11, 21, 41):
        err, cc, inv_mu, bad = run_m1(n, lam, 200)
        print(f"m=1 n={n:3d}: max|h~ - closed form| = {err:.2e}; |c|^2 = {cc:.4f} <= 1/mu_n = {inv_mu:.4f};"
              f" samples with #zeros != 2: {bad}/200")
    for n in (11, 21):
        err, cc, inv_mu, bad = run_m2(n, lam, 40)
        print(f"m=2 n={n:3d}: max|h~ - closed form| = {err:.2e}; |c|^2 = {cc:.4f} <= 1/mu_n = {inv_mu:.4f};"
              f" samples with a meridian not crossing exactly once: {bad}/40")


if __name__ == "__main__":
    main()
