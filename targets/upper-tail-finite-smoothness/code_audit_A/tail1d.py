# Curated by Paata Ivanisvili
# m=1 analogue of the one-box tail: number of zeros in an interval for stationary Matern processes of finite smoothness
# nu_M = 5/2 (spectral density ~ |xi|^{-6}, s=3, gamma=5/2) and nu_M = 3/2 (s=2, gamma=3/2, the borderline of a remark).
# Exact simulation on a grid through the state space model.  Evidence only: P(N>=k) should decay like e^{-ck}, not faster.
import numpy as np, sys
from scipy.linalg import expm, solve_continuous_lyapunov
rng = np.random.default_rng(3)

def model(p, lam):
    if p == 2:
        F = np.array([[0, 1, 0], [0, 0, 1], [-lam**3, -3*lam**2, -3*lam]], float); L = np.array([[0.], [0.], [1.]])
    else:
        F = np.array([[0, 1], [-lam**2, -2*lam]], float); L = np.array([[0.], [1.]])
    P = solve_continuous_lyapunov(F, -L @ L.T)
    q = 1 / P[0, 0]; P *= q
    return F, P

def run(p, lam, T, n, N):
    F, P = model(p, lam); A = expm(F * T / n); Q = P - A @ P @ A.T; Q = (Q + Q.T) / 2
    w, V = np.linalg.eigh(Q); Lq = V * np.sqrt(np.maximum(w, 0))
    x = (np.linalg.cholesky(P) @ rng.standard_normal((len(P), N)))
    cnt = np.zeros(N, int); s = np.sign(x[0])
    for i in range(n):
        x = A @ x + Lq @ rng.standard_normal((len(P), N))
        s2 = np.sign(x[0]); cnt += (s2 != s); s = s2
    return cnt

for p, lam, name in [(2, 2.0, "nu_M=5/2"), (1, 2.0, "nu_M=3/2")]:
    tot = np.zeros(60)
    n = 400; N = 200000
    for rep in range(6):
        c = run(p, lam, 2.0, n, N); b = np.bincount(c, minlength=60)[:60]; tot += b
    tail = np.cumsum(tot[::-1])[::-1] / tot.sum()
    print(name, "mean", (np.arange(60) * tot).sum() / tot.sum())
    print("  k : P(N>=k), ratio", [(k, float(f"{tail[k]:.3g}"), float(f"{tail[k]/tail[k-1]:.3f}")) for k in range(1, 14) if tail[k] * tot.sum() > 20], flush=True)
