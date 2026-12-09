"""Numerical check of the global twisted MPS dual of Theorem G (constructor_C.md, Section 3).

T = sum_j f_j g_j phi_j with f_j = sum_{lam in Lambda_j} (u/R) e_{-lam}, h_j = |f_j|^natural (analytic completion
via FFT), g_j = exp(-eta sum_{r>j} h_r), phi_j = v_{delta_j}(e(t)), delta_j = eps^2 2^{-j}.
Reports sup|T| (bound E_eta) and max_lambda R(lambda)|int_I e_lambda T - u_lambda/R(lambda)| (bound rho0 of Thm G
when (H_kappa) holds).  Midpoint rule on M points of I (T has jumps at +-1/2; error O(1/M)).
"""
import numpy as np, sys, time

kM = 2 + np.sqrt(2)


def natural(psi):
    """psi real samples on the grid t_k = -1/2 + (k+1/2)/M; returns samples of psi^natural."""
    M = len(psi)
    c = np.fft.fft(psi) / M            # c[k] ~ coefficient of e(k s), s = t + 1/2 - 1/(2M) shifted grid
    k = np.fft.fftfreq(M, 1.0 / M)
    c2 = np.where(k > 0, 2 * c, np.where(k == 0, c, 0))
    return np.fft.ifft(c2) * M


def build_T(lam, u, eta, eps, M):
    t = -0.5 + (np.arange(M) + 0.5) / M
    N = len(lam)
    R = np.arange(1, N + 1)
    J = int(np.floor(np.log2(N))) + 1
    f = []
    for j in range(J):
        idx = np.where((R >= 2 ** j) & (R < 2 ** (j + 1)))[0]
        fj = np.zeros(M, complex)
        for i in idx:
            fj += (u[i] / R[i]) * np.exp(-2j * np.pi * lam[i] * t)
        f.append(fj)
    h = [natural(np.abs(fj)) for fj in f]
    z = np.exp(2j * np.pi * t)
    T = np.zeros(M, complex)
    tail = np.zeros(M, complex)
    for j in range(J - 1, -1, -1):
        g = np.exp(-eta * tail)
        delta = eps ** 2 * 2.0 ** (-j)
        phi = (1 + z) / (1 + z + delta) if eps > 0 else 1.0
        T += f[j] * g * phi
        tail += h[j]
    return t, T


def check(lam, u, eta, eps, M=2 ** 17):
    t, T = build_T(lam, u, eta, eps, M)
    N = len(lam)
    R = np.arange(1, N + 1)
    pair = np.array([np.mean(np.exp(2j * np.pi * l * t) * T) for l in lam])
    rel = R * np.abs(pair - u / R)
    return np.abs(T).max(), rel


def rho0(eta, eps, kap):
    L = np.log(1 / eps)
    return 8 * kM * eta + 4 * eps + kap * (7 + 2 * np.log(2) + 12 * L + 4 * L * L)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    N = 256
    j = np.arange(1, N + 1, dtype=float)
    eta, eps = 0.03, 0.1
    E = 1 / (1 - np.exp(-eta))
    print("eta=%.3f eps=%.2f E_eta=%.2f; N=%d, grid M=2^17" % (eta, eps, E, N))
    for name, lam, kap in [("integers", j.copy(), 0.0),
                           ("j+0.01 log j", j + 0.01 * np.log(j), 0.01),
                           ("j+0.05 log j", j + 0.05 * np.log(j), 0.05),
                           ("j+0.2 log j", j + 0.2 * np.log(j), 0.2),
                           ("j+1.0 log j", j + 1.0 * np.log(j), 1.0),
                           ("Z/Z+1/2 runs of 4 (fast gaps)", np.concatenate([[0.0], np.cumsum(np.where(np.arange(1, N) % 4 == 0, 1.5, 1.0))]), None),
                           ("dyadic twist 1/2 (fast gaps)", j + 0.5 * np.floor(np.log2(j)), None)]:
        for uname, u in [("random", np.exp(2j * np.pi * rng.random(N))), ("alternating", (-1.0) ** np.arange(N)),
                         ("ones", np.ones(N, complex))]:
            t0 = time.time()
            sup, rel = check(lam, u, eta, eps)
            b = rho0(eta, eps, kap) if kap is not None else float("nan")
            print("%-32s u=%-11s sup|T|=%.3f  max rel.err=%.4f (at rank %d)  median=%.4f  [Thm G bound rho0=%s]  %.0fs" %
                  (name, uname, sup, rel.max(), int(np.argmax(rel)) + 1, np.median(rel),
                   "%.3f" % b if kap is not None else "n/a", time.time() - t0), flush=True)
