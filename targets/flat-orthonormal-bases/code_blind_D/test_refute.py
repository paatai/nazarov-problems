# Curated by Paata Ivanisvili
"""Attempts to refute (3) of blind_reconstruction_D.md (floating point).  For a multiset Z and J=(0,T) the program computes
   S(eta) = (1/N) sum_l sup_J d(x)|u_l(x)|^2     for the eigenbasis of A_eta, eta in {0, 1/2, 1}^2;
printed: smallest, mean and largest value over the 9 choices of eta, the largest single value sup d|u_l|^2 for the best eta, and, for comparison, the same average for the
orthonormal basis of the chain H(Z_1) c H(Z_2) c ... (Legendre functions for one real frequency, Laguerre functions for zeta=i/2 on a long interval)."""
import numpy as np, sys
from basis import Space, panels
def run(name, Z, T, k, small=None, show=True, sort=False):
    if sort: Z = sorted(Z, key=lambda z: -z.imag)       # neighbours in the chain then live at the same end of J: better conditioned
    S = Space(Z, T, panels(T, k, 1.35, small or T / k / 60)); r1, r2, r3, n1, n2 = S.checks(); ok = max(r1, r2) < 1e-6 and abs(n1 + n2 - S.N) < 1e-5 * S.N; res = []
    for e1 in (0, .5, 1):
        for e2 in (0, .5, 1): t, U = S.basis(e1, e2); res.append(S.stat(S, U) if False else S.stat(U))
    m = np.array(res); b = m[:, 0].argmin(); ch = S.stat(S.Q)[0]
    if show: print("%-46s N=%3d  S: min %.3f mean %.3f max %.3f   largest single %.2f   chain basis %.2f %s" % (name, S.N, m[b, 0], m[:, 0].mean(), m[:, 0].max(), m[b, 1], ch, "" if ok else "  (NUMERICALLY UNRELIABLE)"), flush=True)
    return m[:, 0].mean(), ok
if __name__ == '__main__':
    rng = np.random.default_rng(5)
    for N in (1, 2, 5, 10, 20, 40, 80, 160): run("one real frequency, multiplicity N, T=1", [0j] * N, 1.0, max(20, N // 2), 1.0 / max(4, N) ** 2 / 4)
    for N in (10, 20, 40, 80): run("i/2 with multiplicity N, long J, T=6N", [.5j] * N, 6.0 * N, 2 * N + 20, .02)
    for s in (1., 10., 40., 150., 1000.): run("i*sigma, multiplicity 40, T=1, sigma=%g" % s, [1j * s] * 40, 1.0, 60 if s < 200 else 150, 1e-4)
    for s in (5., 60.): run("+-i*sigma, multiplicities 20+20, sigma=%g" % s, [1j * s] * 20 + [-1j * s] * 20, 1.0, 60, 1e-4)
    for sep in (1., 10., 40., 200.): run("5 clusters of multiplicity 8, spacing %g" % sep, [complex(sep * c) for c in range(5) for _ in range(8)], 1.0, int(40 + sep), 2e-4)
    for q in (.02, .3, .7, .95, 1.0, 1.05, 1.5, 5.): run("60 equally spaced real, spacing*T/2pi=%g" % q, [complex(2 * np.pi * q * j) for j in range(60)], 1.0, int(40 + 25 * q), 2e-4)
    for a in (10., 100., 1000.): run("random, |Re|<100, |Im|<%g, T=1" % a, list(rng.uniform(-100, 100, 40) + 1j * rng.uniform(-a, a, 40)), 1.0, int(80 + a / 5), 1e-6, sort=True)
    run("lacunary i*2^j, j=0..19, T=1", [1j * 2.0 ** j for j in range(20)], 1.0, 60, 1e-7); run("lacunary i*2^j and -i*2^j, T=1", [s * 1j * 2.0 ** j for j in range(12) for s in (1, -1)], 1.0, 60, 2e-6)
    run("very short J: |zeta|<1, T=1e-4", list(rng.uniform(-1, 1, 40) + 1j * rng.uniform(-1, 1, 40)), 1e-4, 40, 1e-8); run("very long J: |Re|<20, Im=0, T=400", list(rng.uniform(-20, 20, 40) + 0j), 400.0, 700, 1e-2)
    run("very long J: complex, |Im|<1, T=400", list(rng.uniform(-3, 3, 40) + 1j * rng.uniform(-1, 1, 40)), 400.0, 500, 1e-2)
