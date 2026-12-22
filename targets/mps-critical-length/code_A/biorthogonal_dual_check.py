# Curated by Paata Ivanisvili
"""Check of the dual function of Theorem 7 (constructor_A2.md) for arbitrary phases. Floating point, evidence only.

Length L = 1, shorter interval L' = 1 - 2 rho.  q_j = L^2(I_{L'}) biorthogonal functions (Gram matrix inverse),
psi_j = q_j * (e(-lambda_j .) g), g a smooth bump on [-rho, rho], int g = 1; p_m = sum_{j in J_m} (u_j/j) psi_j,
G_m = exp(-eps sum_{l>m} h_l), h_l = analytic completion of |p_l|/A0 on the circle of length 1, F = sum p_m G_m.
Exactness: int psi_j e(lambda_k .) = delta_jk.  Printed: condition number of the Gram matrix, A0 = max|psi_j|, sup|F|,
max_k |k P_k - u_k| (needs < 1 for the inequality), for random, alternating and constant phases u.
"""
import sys
import numpy as np


def run(lam, name, rho=0.05, eps=0.05, M=2 ** 13, rng=None):
    N = len(lam); lam = lam - lam[0]; Lp = 1 - 2 * rho
    t = (np.arange(M) - M // 2) / M; dt = 1.0 / M
    d = lam[:, None] - lam[None, :]
    Gram = Lp * np.sinc(Lp * d)                      # int_{I'} e((l_k - l_i) t) dt
    c = np.linalg.inv(Gram)                          # q_j = sum_i c_ij e(-l_i t) 1_{I'}
    E = np.exp(-2j * np.pi * np.outer(t, lam))
    q = (np.abs(t) <= Lp / 2)[:, None] * (E @ c)
    g = np.zeros(M); ins = np.abs(t) < rho; g[ins] = np.exp(-1 / (1 - (t[ins] / rho) ** 2)); g /= g.sum() * dt
    ker = np.fft.fft(np.fft.ifftshift(g[:, None] * E, axes=0), axis=0)
    psi = np.fft.ifft(np.fft.fft(q, axis=0) * ker, axis=0) * dt
    Ep = np.exp(2j * np.pi * np.outer(t, lam))
    A0 = np.abs(psi).max()
    exact = np.abs((Ep.T @ psi) * dt - np.eye(N)).max()
    j = np.arange(1, N + 1)
    blocks = [np.where((j >= 2 ** m) & (j < 2 ** (m + 1)))[0] for m in range(int(np.log2(N)) + 1)]
    out = []
    for kind in ['random', 'alternating', 'constant']:
        u = {'random': np.exp(2j * np.pi * rng.random(N)), 'alternating': np.exp(1j * np.pi * lam),
             'constant': np.ones(N, complex)}[kind]
        p = [psi[:, b] @ (u[b] / j[b]) for b in blocks]
        F = np.zeros(M, complex); tail = np.zeros(M, complex)
        for pm in reversed(p):
            F += pm * np.exp(-eps * tail)
            cc = np.fft.fft(np.abs(pm) / A0) / M; cc[1:M // 2] *= 2; cc[M // 2:] = 0
            tail += np.fft.ifft(cc) * M
        P = (Ep.T @ F) * dt
        out.append(f"{kind}: sup|F|={np.abs(F).max():.2f} err={np.abs(j * P - u).max():.3f}")
    print(f"{name:34s} N={N} cond={np.linalg.cond(Gram):.1e} A0={A0:.2f} exactness={exact:.1e} | " + " | ".join(out), flush=True)


if __name__ == '__main__':
    rng = np.random.default_rng(5)
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 64
    gaps = lambda pat: np.cumsum(np.concatenate([[0.0], np.resize(pat, N - 1)]))
    run(gaps([1.0, 1.5]), 'gaps 1, 3/2 (density 0.8)', rng=rng)
    run(gaps([1.0, 1.0, 1.0, 1.5]), 'runs of 4, junctions 3/2 (0.889)', rho=0.03, rng=rng)
    r = rng.uniform(0.2, 0.8, N); run(np.cumsum(np.where(np.arange(N) % 3 == 0, 1 + r, 1.0)), 'gaps 1,1,1+random (0.857)', rho=0.03, rng=rng)
