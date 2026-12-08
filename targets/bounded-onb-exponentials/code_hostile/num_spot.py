"""Spot checks of two numerical claims of constructor_A §7 (evidence only).

(i) §7.2/7.4 (NOTE N1/N3): two clusters of n points (spacing 0.05), second cluster shifted by D = n, weight 1_{[-1,2]}:
    frequency-ordered Gram-Schmidt sup over a 121-point grid of I, and the Christoffel barrier
    lambda = max_I (K(x,x)/N)^{1/2}.  Claimed: N=32: GS 0.976, lambda 0.4895; N=64: GS 1.160, lambda 0.4882.
    Closed-form Gram matrix, mpmath Cholesky (independent of code_A).
(ii) §7.3 (NOTE N2): Schur norm eta of the cross-Gram of two Geronimus AP blocks (step delta, size n) shifted by D;
    claimed D* (smallest stable D with eta <= 1/2) ~ 0.6-0.7 n^2 for delta = 0.5.
"""
import mpmath as mp
import numpy as np

out = []
def pr(*s):
    line = " ".join(str(x) for x in s)
    print(line, flush=True)
    out.append(line)

def gram_leb(xis):
    n = len(xis)
    G = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            t = xis[k] - xis[j]
            G[j, k] = mp.mpf(3) if t == 0 else (mp.expj(2 * t) - mp.expj(-t)) / (1j * t)
    return G

def gs_and_lambda(xis, ngrid=121):
    N = len(xis)
    G = gram_leb(xis)
    L = mp.cholesky(G)
    A = mp.inverse(L).H          # upper triangular, A^* G A = I
    gs, lam2 = mp.mpf(0), mp.mpf(0)
    for i in range(ngrid):
        x = mp.mpf(i) / (ngrid - 1)
        ex = [mp.expj(xi * x) for xi in xis]
        K = mp.mpf(0)
        for m in range(N):
            v = abs(mp.fsum(A[j, m] * ex[j] for j in range(m + 1)))
            gs = max(gs, v)
            K += v * v
        lam2 = max(lam2, K / N)
    return gs, mp.sqrt(lam2)

for N, dps in [(32, 200), (64, 330)]:
    mp.mp.dps = dps
    n = N // 2
    e = mp.mpf("0.05")
    xis = [e * j for j in range(n)] + [n + e * j for j in range(n)]
    gs, lam = gs_and_lambda(xis)
    pr(f"(i) two clusters n={n}, D=n, N={N} (dps {dps}): GS sup_I = {mp.nstr(gs, 5)}, lambda = {mp.nstr(lam, 5)}")

def Wx(x, delta):
    beta = 1.5 * delta
    psi = delta * (x - 0.5)
    num = np.sqrt(np.maximum(np.sin((beta + psi) / 2) * np.sin((beta - psi) / 2), 0))
    return delta / (2 * np.pi) * num / (2 * np.sin(beta / 4) ** 2 * np.cos(psi / 2))

def eta(delta, n, D, m):
    beta = 1.5 * delta
    a = np.cos(beta / 2)
    rho = np.sin(beta / 2)
    g, gw = np.polynomial.legendre.leggauss(m)
    ph = (g + 1) * np.pi / 2
    x = 0.5 + 1.5 * np.cos(ph)
    dx = 1.5 * np.sin(ph) * gw * np.pi / 2
    z = -np.exp(1j * delta * (x - 0.5))
    P = np.empty((n, m), dtype=complex)
    p = np.ones(m, dtype=complex)
    ps = np.ones(m, dtype=complex)
    for k in range(n):
        P[k] = p
        p, ps = (z * p + a * ps) / rho, (ps + a * z * p) / rho
    wq = Wx(x, delta) * dx
    X = (P.conj() * wq) @ (P * np.exp(1j * D * x)).T     # X_{kl} = int e^{iDx} phi_l conj(phi_k) W
    A = np.abs(X)
    return max(A.sum(0).max(), A.sum(1).max())

for n in [8, 16, 32]:
    vals = []
    for c in [0.3, 0.5, 0.7, 1.0, 1.4]:
        D = c * n * n
        m = int(400 + 3 * (1.5 * D + 2 * n))
        vals.append(f"c={c}: {eta(0.5, n, D, m):.3f}")
    pr(f"(ii) delta=0.5, n={n}: eta at D = c n^2 -> " + ", ".join(vals))

with open(__file__.replace(".py", ".txt"), "w") as f:
    f.write("\n".join(out) + "\n")
