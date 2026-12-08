"""Numerical check of Lemma E: ||T v||_{L^2(T)} <= sqrt(1.8) (K + d/(kappa s))^d e^{1.6 kappa lambda} ||v||_2,
T v(z) = e^{-Phi(rz)} (P(theta)(e^Phi v))(rz), |Re Phi - c| <= lambda/2.  Phi = Herglotz transform of a step function
q in {-lambda/2, +lambda/2}.  Taylor coefficients via FFT on the circle of radius R = 1 - s/2 (aliasing ~ R^M).
Reports the ratio LHS / (best bound over kappa in (0,1/4]).  Evidence only.  Single-threaded."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

M = 1 << 15


def herglotz_coeffs(lam, arcs, kmax):
    # q = +lam/2 off the arcs, -lam/2 on the arcs; Phi = qhat_0 + 2 sum_{k>=1} qhat_k z^k
    k = np.arange(kmax)
    qh = np.zeros(kmax, dtype=complex)
    qh[0] = lam / 2
    for (t0, ell) in arcs:
        qh[0] += -lam * ell
        kk = k[1:]
        qh[1:] += -lam * (np.exp(-2j * np.pi * kk * (t0 + ell)) - np.exp(-2j * np.pi * kk * t0)) / (-2j * np.pi * kk)
    co = 2 * qh
    co[0] = qh[0]
    return co


def evalseries(co, rad):
    k = np.arange(len(co))
    buf = np.zeros(M, dtype=complex)
    buf[:len(co)] = co * rad ** k
    return np.fft.ifft(buf) * M  # values at rad*exp(2 pi i j/M)


def test(lam, arcs, roots, s, vco):
    r, R = 1 - s, 1 - s / 2
    phico = herglotz_coeffs(lam, arcs, M // 2)
    phiR = evalseries(phico, R)
    vR = evalseries(vco, R)
    wR = np.exp(phiR) * vR
    kmax = min(M // 2, int(600 / -np.log(R)))         # beyond kmax, r^k is below e^{-600}
    wco = np.fft.fft(wR)[:kmax] / M / R ** np.arange(kmax)   # Taylor coeffs of e^Phi v (aliasing ~ R^M tiny)
    kk = np.arange(kmax)
    Pk = np.ones(kmax)
    for kj in roots:
        Pk = Pk * (kk - kj)
    lhs_vals = np.exp(-evalseries(phico, r)) * evalseries(wco * Pk, r)
    lhs = np.sqrt(np.mean(np.abs(lhs_vals) ** 2))
    vnorm = np.sqrt(np.sum(np.abs(vco) ** 2))
    d, K = len(roots), max(roots) if roots else 0
    kappas = np.linspace(1e-3, 0.25, 500)
    bound = np.min(np.sqrt(1.8) * (K + d / (kappas * s)) ** d * np.exp(1.6 * kappas * lam)) * vnorm
    return lhs / bound, lhs / vnorm


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    arcs = [(0.1, 0.3), (0.55, 0.05)]
    print("lambda  d  K   s     ||Tv||/||v||   ratio to Lemma-E bound")
    for lam in [2.0, 10.0, 40.0]:
        for d, K in [(1, 0), (1, 40), (3, 40), (5, 80)]:
            roots = sorted(rng.integers(0, K + 1, size=d).tolist()) if K > 0 else [0] * d
            for s in [0.2, 0.05]:
                worst = 0.0
                for trial in range(3):
                    vco = (rng.standard_normal(200) + 1j * rng.standard_normal(200)) * np.exp(-np.arange(200) / 60)
                    if trial == 2:   # v = e^{-Phi} * polynomial (adversarial-ish): coefficients of e^{-Phi} w
                        phico = herglotz_coeffs(lam, arcs, M // 2)
                        Rv = 1 - 1 / 2000
                        vals = np.exp(-evalseries(phico, Rv)) * evalseries(vco, Rv)
                        vco = np.fft.fft(vals)[:4000] / M / Rv ** np.arange(4000)
                    ratio, amp = test(lam, arcs, roots, s, vco)
                    worst = max(worst, ratio)
                print(f"{lam:6.1f} {d:2d} {K:3d} {s:5.2f}   {amp:12.4e}   {worst:10.3e}")
