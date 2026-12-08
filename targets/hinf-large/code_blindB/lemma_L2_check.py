"""Numerical sanity check (evidence only) of Lemma L2 of blind_reconstruction_B.md.

Discretisation: N-point grid on T, k = sum_{m=1}^{D} c_m conj(z)^m (D = N/2 - 1), Phi_s with phi_s' = s*arctan(r/s).
Minimise J(c) = mean Phi_s(f+k) + (lam/2) sum |c_m|^2 by L-BFGS, then compare
    LHS = ||R||_2^2 + (mean R)^2,   R = v + lam |k|^2,  v = |g| phi_s'(|g|) = g conj(G),
    RHS = 2 ||P_+(f conj(G))||_2^2,
which are EQUAL in the continuous setting (Lemma L2); the discrete model has aliasing, so only approximate equality is expected.
Also prints ||g||_2^2 against the bound Y_s.
Single-threaded (set OMP/MKL threads to 1 before running).
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
os.environ.setdefault('MKL_NUM_THREADS', '1')
import numpy as np
from scipy.optimize import minimize


def phi_s(r, s):
    x = r / s
    return s * s * (x * np.arctan(x) - 0.5 * np.log1p(x * x))


def dphi_s(r, s):
    return s * np.arctan(r / s)


def solve(f, lam, s, N):
    D = N // 2 - 1
    z = np.exp(2j * np.pi * np.arange(N) / N)

    def k_of(c):
        # k(zeta) = sum_{m=1}^D c_m zeta^{-m}; via inverse FFT on negative frequencies
        K = np.zeros(N, complex)
        K[N - D:] = c[::-1]           # index N-m <-> frequency -m
        return np.fft.ifft(K) * N

    def unpack(x):
        return x[:D] + 1j * x[D:]

    def fun(x):
        c = unpack(x)
        g = f + k_of(c)
        r = np.abs(g)
        val = phi_s(r, s).mean() + 0.5 * lam * np.sum(np.abs(c) ** 2)
        with np.errstate(invalid='ignore', divide='ignore'):
            G = np.where(r > 0, dphi_s(r, s) * g / np.maximum(r, 1e-300), 0)
        Gh = np.fft.fft(G) / N               # Gh[n] = mean(G conj(z)^n)
        gradc = Gh[N - D:][::-1] + lam * c   # frequencies -1..-D
        return val, np.concatenate([gradc.real, gradc.imag])

    x0 = np.zeros(2 * D)
    res = minimize(fun, x0, jac=True, method='L-BFGS-B', options={'maxiter': 20000, 'maxcor': 30, 'gtol': 1e-13, 'ftol': 1e-16})
    c = unpack(res.x)
    k = k_of(c)
    g = f + k
    r = np.abs(g)
    G = np.where(r > 0, dphi_s(r, s) * g / np.maximum(r, 1e-300), 0)
    return g, k, G, res


def check(f, lam, s, N, label):
    g, k, G, res = solve(f, lam, s, N)
    v = np.real(g * np.conj(G))
    R = v + lam * np.abs(k) ** 2
    Q = f * np.conj(G)
    Qh = np.fft.fft(Q) / N
    PplusQ2 = np.sum(np.abs(Qh[:N // 2]) ** 2)       # frequencies 0..N/2-1
    lhs = np.mean(R ** 2) + np.mean(R) ** 2
    rhs = 2 * PplusQ2
    # E-L residual: negative frequencies of G + lam k
    ELh = np.fft.fft(G + lam * k) / N
    el = np.sqrt(np.sum(np.abs(ELh[N // 2 + 1:]) ** 2))
    print('%-28s lam=%.0e  ||f||=%.3f  max|g|=%7.3f  ||g||^2=%7.4f  ||v||^2+(mean v)^2=%8.5f  LHS(R)=%8.5f  RHS=%8.5f  2M^2||f||^2=%8.5f  EL-res=%.1e'
          % (label, lam, np.sqrt(np.mean(np.abs(f) ** 2)), r_max(g), np.mean(np.abs(g) ** 2),
             np.mean(v ** 2) + np.mean(v) ** 2, lhs, rhs, 2 * (s * np.pi / 2) ** 2 * np.mean(np.abs(f) ** 2), el))


def r_max(g):
    return np.max(np.abs(g))


def main():
    N = 2048
    z = np.exp(2j * np.pi * np.arange(N) / N)
    rng = np.random.default_rng(1)
    s = 2.0
    cases = []
    # normalised Szego kernels (spiky analytic functions)
    for r in [0.9, 0.97]:
        f = np.sqrt(1 - r * r) / (1 - r * z)
        cases.append(('Szego r=%.2f' % r, f))
    # Riesz projection of a real spike, normalised
    u = np.zeros(N); u[:8] = 1.0
    uh = np.fft.fft(u) / N; uh[N // 2:] = 0
    f = np.fft.ifft(uh) * N; f /= np.sqrt(np.mean(np.abs(f) ** 2))
    cases.append(('P+ spike width 8', f))
    # random analytic polynomial
    co = rng.standard_normal(30) + 1j * rng.standard_normal(30)
    f = np.polyval(co[::-1], z); f /= np.sqrt(np.mean(np.abs(f) ** 2))
    cases.append(('random poly deg 29', f))
    # sum of signed Szego kernels at different points
    w = 0.95 * np.exp(2j * np.pi * rng.random(5))
    f = sum(((-1) ** j) * np.sqrt(1 - abs(wj) ** 2) / (1 - np.conj(wj) * z) for j, wj in enumerate(w)) / np.sqrt(5)
    f /= max(1.0, np.sqrt(np.mean(np.abs(f) ** 2)))
    cases.append(('5 signed Szego kernels', f))
    for label, f in cases:
        for lam in [1e-1, 1e-3]:
            check(f, lam, s, N, label)
    print('Y_s bound for s=2: 6.1826 (||g||^2 must be <= this)')


if __name__ == '__main__':
    main()
