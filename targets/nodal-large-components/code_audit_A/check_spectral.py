# Curated by Paata Ivanisvili
"""Hostile check of Lemma 4.1 of constructor_A.md (nodal-large-components): mu_X(B) <= (r/a)(N+1/2) Var X for discs B of radius r<a.
Random plane wave (a=b=1): rho = uniform measure on the unit circle. One chaos of order q = 1, 2, 3 with symmetric kernels
phi_q = sum_i c_i p_i x ... x p_i, p_i trigonometric polynomials of degree <= N with p(phi+pi) = conj p(phi) (random ones, and kernels
concentrated near +-one direction, which are the dangerous ones: they see bundles of parallel lines).
mu_X(B)/Var X is computed by quadrature; the maximum over the centres of B is searched on a grid that contains 0.
Run: nice -n 10 python3 check_spectral.py > check_spectral.out"""
import numpy as np

rng = np.random.default_rng(91)


def poly(N, M, kind):
    m = np.arange(-N, N + 1)
    if kind == "random":
        c = rng.normal(size=2 * N + 1) + 1j * rng.normal(size=2 * N + 1)
    elif kind == "beam":                                  # Dirichlet kernels at phi0 and phi0+pi
        c = np.exp(-1j * m * 0.3) * (1 + (-1.0) ** m)
    else:                                                 # smoother beam
        c = np.exp(-1j * m * 0.3) * (1 + (-1.0) ** m) * (1 - np.abs(m) / (N + 1))
    # reality condition: conj(c_m) = (-1)^m c_{-m}
    c = 0.5 * (c + np.conj(c[::-1]) * (-1.0) ** m)
    ph = 2 * np.pi * (np.arange(M) + .5) / M
    return np.exp(1j * np.outer(ph, m)) @ c


worst = {}
for q, M, Ns in ((1, 20000, (1, 3, 10, 40)), (2, 1500, (0, 1, 3, 10, 40, 100)), (3, 180, (0, 1, 3, 10))):
    ph = 2 * np.pi * (np.arange(M) + .5) / M
    e = np.exp(1j * ph)
    for N in Ns:
        for kind in ("random", "beam", "fejer"):
            for trial in range(4 if kind == "random" else 1):
                P = [poly(N, M, kind) for _ in range(3 if kind == "random" else 1)]
                cs = rng.normal(size=len(P))
                if q == 1:
                    phi = sum(c * p for c, p in zip(cs, P)); S = e
                elif q == 2:
                    phi = sum(c * np.outer(p, p) for c, p in zip(cs, P)); S = e[:, None] + e[None, :]
                else:
                    phi = sum(c * p[:, None, None] * p[None, :, None] * p[None, None, :] for c, p in zip(cs, P))
                    S = e[:, None, None] + e[None, :, None] + e[None, None, :]
                w = np.abs(phi) ** 2
                w = (w / w.sum()).ravel(); s = S.ravel()
                for r in (0.02, 0.05, 0.1, 0.3, 0.9):
                    if r * M < 12 and q < 3: continue
                    if q == 3 and r < 0.1: continue
                    centres = [0] + [t * np.exp(1j * (0.3 + d)) for t in (0.5, 1.0, 1.5, 2.0, 2.5) for d in (0, np.pi / 2, 1.0)]
                    best = max(w[np.abs(s - c) <= r].sum() for c in centres)
                    ratio = best / (r * (N + .5))
                    key = (q, N, kind)
                    if key not in worst or ratio > worst[key][0]: worst[key] = (ratio, r, best)
print("largest value of mu_X(B)/[(r/a)(N+1/2) Var X] found (Lemma 4.1 says <= 1, up to the quadrature error):")
for k, v in worst.items():
    print("  q=%d N=%3d %-7s ratio %.3f at r=%.2f (mu/Var = %.4f)" % (*k, *v))
print("overall maximum: %.3f" % max(v[0] for v in worst.values()))
