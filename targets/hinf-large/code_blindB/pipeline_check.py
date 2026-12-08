"""Pipeline sanity check (evidence only) for Theorem A of blind_reconstruction_B.md.

System: n normalised Szego kernels at w_j (|w_j| = r), scaled by kappa = lambda_max(Re Gram)^{-1/2} so that (B_R) holds;
continuous dual norms b_j = kappa (1-|w_j|^2)^{1/2} (paper, Remark 6.1(b)).
Scheme: paper's Phi (phi' = arctan), amplitudes a_j/s with s = 2, maximise Psi_lambda(f_eps) over all sign patterns,
then report  min_j eps_j Re<F_lambda, psi_j> / (a_j b_j^2)  against the proved value 1/Lambda = 1/8.1828 = 0.1222,
max ||g||^2 over all minimisers against Yhat(1/2) = 1.5457, and max |G| against pi/2.
Discrete model: N-point grid, anti-analytic part = frequencies -1..-(N/2-1). Single-threaded.
"""
import os
os.environ.setdefault('OMP_NUM_THREADS', '1')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
import itertools
import numpy as np
from scipy.optimize import minimize

N = 1024
D = N // 2 - 1
z = np.exp(2j * np.pi * np.arange(N) / N)


def phi(r):
    return r * np.arctan(r) - 0.5 * np.log1p(r * r)


def k_of(c):
    K = np.zeros(N, complex)
    K[N - D:] = c[::-1]
    return np.fft.ifft(K) * N


def partial_min(f, lam, x0=None):
    def fun(x):
        c = x[:D] + 1j * x[D:]
        g = f + k_of(c)
        r = np.abs(g)
        val = phi(r).mean() + 0.5 * lam * np.sum(np.abs(c) ** 2)
        G = np.arctan(r) * g / np.maximum(r, 1e-300)
        Gh = np.fft.fft(G) / N
        gc = Gh[N - D:][::-1] + lam * c
        return val, np.concatenate([gc.real, gc.imag])
    if x0 is None:
        x0 = np.zeros(2 * D)
    res = minimize(fun, x0, jac=True, method='L-BFGS-B',
                   options={'maxiter': 20000, 'maxcor': 30, 'gtol': 1e-12, 'ftol': 1e-15})
    c = res.x[:D] + 1j * res.x[D:]
    g = f + k_of(c)
    r = np.abs(g)
    G = np.arctan(r) * g / np.maximum(r, 1e-300)
    return res.fun, g, G, res.x


def P_plus(u):
    uh = np.fft.fft(u)
    uh[N // 2 + 1:] = 0
    return np.fft.ifft(uh)


def ip(u, v):
    return np.mean(u * np.conj(v))


def run(n, r, lam, seed, s=2.0):
    rng = np.random.default_rng(seed)
    w = r * np.exp(2j * np.pi * rng.random(n))
    psi = [np.sqrt(1 - abs(wj) ** 2) / (1 - np.conj(wj) * z) for wj in w]
    Gram = np.array([[ip(p, q) for q in psi] for p in psi])
    kappa = 1 / np.sqrt(np.max(np.linalg.eigvalsh(Gram.real)))
    psi = [kappa * p for p in psi]
    b = kappa * np.sqrt(1 - np.abs(w) ** 2)
    a = rng.random(n) + 0.2
    a /= np.linalg.norm(a)
    ah = a / s
    best = None
    maxg2 = 0.0
    for eps in itertools.product([1, -1], repeat=n):
        if eps[0] == -1:
            continue                       # Psi_lambda is even: f and -f have the same value
        f = sum(e * aj * p for e, aj, p in zip(eps, ah, psi))
        val, g, G, _ = partial_min(f, lam)
        maxg2 = max(maxg2, np.mean(np.abs(g) ** 2))
        if best is None or val > best[0]:
            best = (val, np.array(eps), g, G)
    val, eps, g, G = best
    F = P_plus(G)
    ratios = [eps[j] * ip(F, psi[j]).real / (a[j] * b[j] ** 2) for j in range(n)]
    # minimisers for the flipped patterns (part of the proof) also obey the L2 bound
    for j in range(n):
        e2 = eps.copy(); e2[j] = -e2[j]
        f2 = sum(e * aj * p for e, aj, p in zip(e2, ah, psi))
        _, g2, _, _ = partial_min(f2, lam)
        maxg2 = max(maxg2, np.mean(np.abs(g2) ** 2))
    print('n=%d r=%.3f lam=%.0e seed=%d  beta=min b=%.4f  min ratio=%.4f (proved >= 0.1222)  max||g||^2=%.4f (<= 1.5457)  max|G|=%.4f'
          % (n, r, lam, seed, b.min(), min(ratios), maxg2, np.max(np.abs(G))))


if __name__ == '__main__':
    for (n, r) in [(4, 0.9), (4, 0.98), (6, 0.95)]:
        for seed in [0, 1]:
            for lam in [1e-2, 1e-4]:
                run(n, r, lam, seed)
