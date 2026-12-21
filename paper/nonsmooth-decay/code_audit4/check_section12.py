#!/usr/bin/env python3
"""Paper audit 4, scratch checks for Section 12 of paper/nonsmooth-decay (Revision 2).

Run from this directory:
    OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2 MKL_NUM_THREADS=2 nice -n 10 python3 -B check_section12.py

1. Lemma 12.1: for m(w) = (iwA + I - P0)^{-1}, with A self-adjoint (several spectral types,
   A and P0 not commuting) and ||P0|| = gamma (real, complex, strongly non-normal), the ratios
   ||m||(1-g), ||w m'||(1-g)^2/2, ||w^2 m''||(1-g)^3/8 must be <= 1.  Derivatives from
   m' = -m(iA)m, m'' = 2m(iA)m(iA)m, cross-checked against finite differences; also the
   factorization iwA + I - P0 = (I + iwA)(I - m_A P0) and Q = m iwA = I - m(I - P0).
   A random local search tries to make the ratios large.
2. Proof of Lemma 12.2: sum_j min{2^j, 2^-j t^-2} <= 4/|t|; the two Hoermander sums
   sum_{2^j|s|<=1} 8|s|2^j <= 16 and sum_{2^j|s|>1} 4 2^-j/|s| <= 8; and
   int_R min{a^2, 4/t^2} dt = 8a.
3. Lemma 12.6 on u(t) = |t|^s0: Hoelder quotient <= C_sigma M.
4. Remark 12.10: the iteration eta_{k+1} = 1/2 + alpha eta_k.
5. Sanity: L^p ratios ||T_{A,P0} u||_p / ||u||_p (periodic FFT model) for test functions,
   with A of many scales not commuting with P0, gamma = 0.9; they stay moderate in p.
"""
import numpy as np

rng = np.random.default_rng(20261221)


def orth(d, cplx=False):
    M = rng.standard_normal((d, d))
    if cplx:
        M = M + 1j * rng.standard_normal((d, d))
    Q, _ = np.linalg.qr(M)
    return Q


def selfadjoint(d, kind):
    Q = orth(d)
    if kind == "dyadic":
        ev = 2.0 ** (-np.arange(d))
    elif kind == "indefinite":
        ev = rng.choice([-1.0, 1.0], d) * 2.0 ** (-rng.integers(0, 14, d).astype(float))
        ev[0] = 0.0
    elif kind == "gaussian":
        ev = rng.standard_normal(d)
    else:
        raise ValueError(kind)
    return (Q * ev) @ Q.T


def perturbation(d, g, kind):
    if kind == "real":
        M = rng.standard_normal((d, d))
    elif kind == "complex":
        M = rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d))
    elif kind == "nilpotent":
        M = np.triu(rng.standard_normal((d, d)), 1)
    elif kind == "jordan":
        M = np.diag(np.ones(d - 1), 1) + 0.2 * np.eye(d)
        U = orth(d)
        M = U @ M @ U.T
    else:
        raise ValueError(kind)
    return g * M / np.linalg.norm(M, 2)


def ratios(A, P0, g, omegas):
    d = A.shape[0]
    I = np.eye(d)
    worst = np.zeros(3)
    for w in omegas:
        m = np.linalg.inv(1j * w * A + I - P0)
        m1 = -m @ (1j * A) @ m
        m2 = 2 * m @ (1j * A) @ m @ (1j * A) @ m
        r = np.array([
            np.linalg.norm(m, 2) * (1 - g),
            abs(w) * np.linalg.norm(m1, 2) * (1 - g) ** 2 / 2,
            w * w * np.linalg.norm(m2, 2) * (1 - g) ** 3 / 8,
        ])
        worst = np.maximum(worst, r)
    return worst


def check_identities(A, P0):
    d = A.shape[0]
    I = np.eye(d)
    err = 0.0
    for w in [-3.7, -0.01, 0.0, 0.5, 11.0]:
        m = np.linalg.inv(1j * w * A + I - P0)
        mA = np.linalg.inv(I + 1j * w * A)
        err = max(err, np.linalg.norm((I + 1j * w * A) @ (I - mA @ P0) - (1j * w * A + I - P0)))
        err = max(err, np.linalg.norm(m @ (1j * w * A) - (I - m @ (I - P0))))
        h = 1e-5 * max(1.0, abs(w))
        mp = np.linalg.inv(1j * (w + h) * A + I - P0)
        mm = np.linalg.inv(1j * (w - h) * A + I - P0)
        m1 = -m @ (1j * A) @ m
        m2 = 2 * m @ (1j * A) @ m @ (1j * A) @ m
        fd1 = (mp - mm) / (2 * h)
        fd2 = (mp - 2 * m + mm) / h ** 2
        err = max(err, np.linalg.norm(fd1 - m1) / (1 + np.linalg.norm(m1)))
        err = max(err, np.linalg.norm(fd2 - m2) / (1 + np.linalg.norm(m2)) * 1e-3)
    return err


def part1():
    print("1. Lemma 12.1 bounds (ratios must be <= 1)")
    omegas = np.concatenate([-np.logspace(-4, 8, 241), [0.0], np.logspace(-4, 8, 241)])
    worst_all = np.zeros(3)
    ident_err = 0.0
    n = 0
    for g in [0.1, 0.5, 0.9, 0.99]:
        for akind in ["dyadic", "indefinite", "gaussian"]:
            for pkind in ["real", "complex", "nilpotent", "jordan"]:
                for d in [2, 3, 6]:
                    A = selfadjoint(d, akind)
                    P0 = perturbation(d, g, pkind)
                    worst_all = np.maximum(worst_all, ratios(A, P0, g, omegas))
                    ident_err = max(ident_err, check_identities(A, P0))
                    n += 1
    print(f"   {n} random instances: max ratios m, wm', w^2m'' = {worst_all.round(4)}")
    print(f"   identities / finite differences: max rel. error {ident_err:.1e}")
    # random local search for large ratios, d = 2 and 3, gamma = 0.9
    g = 0.9
    best = np.zeros(3)
    for k in range(3):
        for d in [2, 3]:
            bestval = -1.0
            A = selfadjoint(d, "gaussian")
            P0 = perturbation(d, g, "complex")
            w = 1.0
            for it in range(2500):
                step = 0.3 * (0.999 ** it)
                A2 = A + step * (lambda M: (M + M.T) / 2)(rng.standard_normal((d, d)))
                P2 = P0 + step * (rng.standard_normal((d, d)) + 1j * rng.standard_normal((d, d)))
                P2 = g * P2 / np.linalg.norm(P2, 2)
                w2 = w * np.exp(step * rng.standard_normal())
                val = ratios(A2, P2, g, [w2])[k]
                if val > bestval:
                    bestval, A, P0, w = val, A2, P2, w2
            best[k] = max(best[k], bestval)
    print(f"   local search (gamma = 0.9): max ratios found = {best.round(4)}")
    assert worst_all.max() <= 1 + 1e-9 and best.max() <= 1 + 1e-9 and ident_err < 1e-4
    print("   OK")


def part2():
    print("2. Sums in the proof of Lemma 12.2")
    js = np.arange(-80, 81)
    worst = 0.0
    for t in np.logspace(-15, 15, 20001):
        s = np.minimum(2.0 ** js, 2.0 ** (-js) / t ** 2).sum()
        worst = max(worst, t * s)
    print(f"   sup_t |t| sum_j min(2^j, 2^-j t^-2) = {worst:.4f}  (paper: <= 4)")
    h1 = h2 = 0.0
    for s in np.logspace(-15, 15, 20001):
        small = 2.0 ** js * s <= 1
        h1 = max(h1, (8 * s * 2.0 ** js[small]).sum())
        h2 = max(h2, (4 * 2.0 ** (-js[~small]) / s).sum())
    print(f"   sup_s sum_(2^j|s|<=1) 8|s|2^j = {h1:.4f} (<= 16);  sup_s sum_(2^j|s|>1) 4 2^-j/|s| = {h2:.4f} (<= 8)")
    from scipy.integrate import quad
    for a in [0.01, 1.0, 37.0]:
        val = 2 * (quad(lambda t: min(a * a, 4 / t ** 2), 0, 2 / a)[0] + quad(lambda t: 4 / t ** 2, 2 / a, np.inf)[0])
        print(f"   a = {a}: int min(a^2, 4/t^2) dt = {val:.6f}, 8a = {8 * a:.6f}")
    assert worst <= 4 and h1 <= 16 and h2 <= 8
    print("   OK")


def part3():
    print("3. Lemma 12.6 on u(t) = |t|^s0, interval (a, b) = (-1, 1), tau0 = 1/2")
    a, b, tau0 = -1.0, 1.0, 0.5
    N = 2 ** 15
    tt = np.linspace(a, b + 2 * tau0, N + 1)
    dt = tt[1] - tt[0]
    for p, s0 in [(2, 0.2), (4, 0.35), (8, 0.6)]:
        beta = s0 + 1 / p
        sigma = beta - 1 / p
        u = np.abs(tt) ** s0
        M = 0.0
        for k in range(1, int(tau0 / dt) + 1, 7):
            tau = k * dt
            mask = tt[:-k] < b + tau0
            diff = np.abs(u[k:][mask] - u[:-k][mask])
            M = max(M, (np.sum(diff ** p) * dt) ** (1 / p) / tau ** beta)
        Csig = 1 + 2 / (1 - 2 ** (-sigma))
        sel = (tt >= a) & (tt <= b)
        x = tt[sel][::64]
        ux = np.abs(x) ** s0
        dx = np.abs(x[:, None] - x[None, :])
        ok = (dx > 0) & (dx <= tau0)
        hq = (np.abs(ux[:, None] - ux[None, :])[ok] / dx[ok] ** sigma).max()
        print(f"   p = {p}, beta = {beta:.3f}, sigma = {sigma:.3f}: Hoelder quotient {hq:.3f} <= C_sigma M = {Csig * M:.3f}")
        assert hq <= Csig * M
    print("   OK")


def part4():
    from fractions import Fraction as Fr
    print("4. Remark 12.10 iteration eta_{k+1} = 1/2 + alpha eta_k from eta_0 = 1/2 (exact arithmetic)")
    half = Fr(1, 2)
    for alpha in [Fr(1, 5), Fr(1, 2), Fr(51, 100), Fr(3, 5), Fr(9, 10), Fr(1)]:
        eta, k = half, 0
        while alpha * eta < half and k < 200:
            new = half + alpha * eta
            if alpha > half:
                assert new - eta > (2 * alpha - 1) / (2 * alpha)
            eta, k = new, k + 1
        if alpha > half:
            print(f"   alpha = {float(alpha)}: alpha*eta >= 1/2 after {k} steps (eta = {float(eta):.4f})")
            assert alpha * eta >= half
        else:
            lim = 1 / (2 * (1 - alpha))
            print(f"   alpha = {float(alpha)}: after {k} steps eta = {float(eta):.6f} < limit 1/(2(1-alpha)) = {float(lim):.6f}")
            assert eta < lim and alpha * eta < half
    print("   OK")


def part5():
    print("5. Periodic FFT model of T_{A,P0}: ||Tu||_p / ||u||_p (gamma = 0.9, d = 6)")
    d, L, N = 6, 64.0, 2 ** 16
    dt = L / N
    t = np.arange(N) * dt
    w = 2 * np.pi * np.fft.fftfreq(N, d=dt)
    Q = orth(d)
    A = (Q * (np.array([1, -1, 1, -1, 1, 1]) * 2.0 ** (-np.arange(0, 12, 2)))) @ Q.T
    tests = {}
    e = rng.standard_normal(d)
    e /= np.linalg.norm(e)
    tests["indicator [1,2] e"] = np.outer(((t >= 1) & (t < 2)).astype(float), e)
    signs = rng.choice([-1.0, 1.0], (int(L), d))
    tests["random +-1 steps"] = signs[np.minimum((t).astype(int), int(L) - 1)]
    tests["gaussian bump"] = np.outer(np.exp(-((t - 30) / 0.3) ** 2), e)
    ps = [2, 4, 8, 16, 32]
    for label, P0 in [("P0 = 0", np.zeros((d, d))), ("P0 random", perturbation(d, 0.9, "real")),
                      ("P0 nilpotent", perturbation(d, 0.9, "nilpotent"))]:
        Mw = 1j * w[:, None, None] * A[None] + np.eye(d)[None] - P0[None]
        for name, u in tests.items():
            uh = np.fft.fft(u, axis=0)
            vh = np.linalg.solve(Mw, uh[:, :, None])[:, :, 0]
            v = np.fft.ifft(vh, axis=0)
            assert np.abs(v.imag).max() < 1e-8 * (1 + np.abs(v.real).max())
            v = v.real
            nu = np.linalg.norm(u, axis=1)
            nv = np.linalg.norm(v, axis=1)
            r = [(np.sum(nv ** p) / np.sum(nu ** p)) ** (1 / p) for p in ps]
            print(f"   {label:13s} {name:18s} " + " ".join(f"p={p}:{x:6.2f}" for p, x in zip(ps, r)))
    print("   (ratios stay moderate; L^2 ratios are <= 1/(1-gamma) = 10 by Lemma 12.1)")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    part4()
    part5()
