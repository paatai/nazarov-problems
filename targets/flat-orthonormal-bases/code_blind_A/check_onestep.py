"""One-step lemma: the measure  mu = Z^{-1} exp(-|v|^2/2) prod_z theta(<v,b_z>/T) dv.

Part A (n = 2, quadrature on a grid, arbitrary T, so far outside the range used in the proof):
   (A1) Cramer-Rao:  E<v,l>^2 >= |l|^4 / E[d_l^2 W],
        E[d_l^2 W] = |l|^2 + T^{-2} sum_z <l,b_z>^2 E psi''(<v,b_z>/T);
   (A2) integration by parts:  E (d_l W)^2 = E d_l^2 W;
   (A3) E psi''(<v,b_z>/T) <= 6 P(|g|>=T/|b_z|)/P(|g|<=T/|b_z|);
   (A4) moments at most Gaussian: E<v,l>^2 <= |l|^2, E<v,l>^4 <= 3|l|^4;
   (A5) Z >= prod_z P(|g| <= T/|b_z|).
Part B (n = 40..160, rejection sampling, T^2 = 2 tau log(28B/tau) as in the proof):
   extreme eigenvalues of the covariance, |v|^2/n, acceptance rate against exp(-n/20).
"""
import numpy as np
from math import erf, erfc, sqrt, log, exp


def theta(s):
    r = np.clip(np.abs(s) - 1, 0, 1)
    return (1 - r * r) ** 3


def dpsi(s):
    r = np.clip(np.abs(s) - 1, 0, 1 - 1e-15)
    return np.sign(s) * 6 * r / (1 - r * r)


def d2psi(s):
    a = np.abs(s)
    r = np.clip(a - 1, 0, 1 - 1e-15)
    return np.where(a <= 1, 0.0, 6 * (1 + r * r) / (1 - r * r) ** 2)


def P_in(s):                       # P(|g| <= s)
    return erf(s / sqrt(2))


def part_A(rng, trials=40):
    g = np.linspace(-7, 7, 801)
    dx = g[1] - g[0]
    X, Y = np.meshgrid(g, g, indexing="ij")
    worst_cr = np.inf
    worst_ibp = 0
    worst_a3 = 0
    worst_a5 = np.inf
    for t in range(trials):
        m = int(rng.integers(1, 9))
        b = rng.normal(size=(m, 2))
        b /= np.linalg.norm(b, axis=1)[:, None]
        b *= rng.uniform(0.1, 1, size=(m, 1))
        if t % 5 == 0:
            b[:] = b[0]                          # repeated vectors
        T = float(rng.uniform(0.35, 2.5))
        S = [(b[z, 0] * X + b[z, 1] * Y) / T for z in range(m)]
        rho = np.exp(-(X * X + Y * Y) / 2)
        for s in S:
            rho = rho * theta(s)
        Z = rho.sum() * dx * dx / (2 * np.pi)
        w = rho / rho.sum()
        E2 = [float((w * d2psi(s)).sum()) for s in S]
        lower = np.prod([P_in(T / np.linalg.norm(b[z])) for z in range(m)])
        worst_a5 = min(worst_a5, Z / lower)
        for z in range(m):
            q = T / np.linalg.norm(b[z])
            bound = 6 * erfc(q / sqrt(2)) / P_in(q)
            if bound > 1e-9:
                worst_a3 = max(worst_a3, E2[z] / bound)
        for a in np.linspace(0, np.pi, 7, endpoint=False):
            l = np.array([np.cos(a), np.sin(a)])
            u = l[0] * X + l[1] * Y
            var = float((w * u * u).sum())
            m4 = float((w * u ** 4).sum())
            fish = 1 + sum((b[z] @ l) ** 2 * E2[z] for z in range(m)) / T ** 2
            dW = u + sum((b[z] @ l) * dpsi(S[z]) for z in range(m)) / T
            fish2 = float((w * dW * dW).sum())
            worst_ibp = max(worst_ibp, abs(fish2 / fish - 1))
            worst_cr = min(worst_cr, var * fish)
            assert var <= 1 + 1e-6 and m4 <= 3 + 1e-6
    print("A: min Var*Fisher =", round(worst_cr, 4), "(must be >= 1);",
          " |E(dW)^2/E d2W - 1| <=", round(worst_ibp, 4), "(grid error);",
          " max E psi''/bound =", round(worst_a3, 4), "(<= 1);",
          " min Z/Sidak =", round(worst_a5, 4), "(>= 1)")


def family(rng, n, kind):
    """rows = vectors b_z; returns (b, B, tau)."""
    if kind == "repeated onb x4":
        b = np.vstack([np.eye(n)] * 4)
    elif kind == "4 random onb":
        b = np.vstack([np.linalg.qr(rng.normal(size=(n, n)))[0] for _ in range(4)])
    elif kind == "projection of onb of R^{4n}":
        Q = np.linalg.qr(rng.normal(size=(4 * n, n)))[0]
        b = Q
    elif kind == "half onb kept, half projected":
        # n/2 unit vectors plus many short ones
        Q = np.linalg.qr(rng.normal(size=(6 * n, n // 2)))[0]
        b = np.zeros((n // 2 + 6 * n, n))
        b[: n // 2, : n // 2] = np.eye(n // 2)
        b[n // 2:, n - n // 2:] = Q
    elif kind == "one direction + noise":
        b = np.zeros((2 * n, n))
        b[:, 0] = (1 / (2 * n)) ** 0.5
        b[:n, :] += 0.7 * np.eye(n)
    B = np.linalg.eigvalsh(b.T @ b)[-1]
    tau = min(1.0, (b * b).sum(1).max())
    return b, max(1.0, B), tau


def part_B(rng):
    for n in (40, 80, 160):
        for kind in ("repeated onb x4", "4 random onb", "projection of onb of R^{4n}",
                     "half onb kept, half projected", "one direction + noise"):
            b, B, tau = family(rng, n, kind)
            T = sqrt(2 * tau * log(28 * B / tau))
            got, tried = [], 0
            while len(got) < 40 * n:
                V = rng.normal(size=(2000, n))
                p = theta(V @ b.T / T).prod(1)
                keep = V[rng.random(2000) < p]
                got.extend(keep)
                tried += 2000
            V = np.array(got)
            acc = len(V) / tried
            C = V.T @ V / len(V)
            ev = np.linalg.eigvalsh(C)
            r = (V * V).sum(1) / n
            U = V / np.linalg.norm(V, axis=1)[:, None]
            sup = (np.abs(U @ b.T).max()) ** 2 * n / (32 * tau * log(28 * B / tau))
            print(f"B: n={n:4d} {kind:32s} B={B:5.2f} tau={tau:4.2f} acc={acc:6.3f} (>= {exp(-n / 20):.1e})"
                  f"  cov eig in [{ev[0]:.2f},{ev[-1]:.2f}] (sampling noise about +-{2 * sqrt(n / len(V)):.2f})"
                  f"  |v|^2/n in [{r.min():.2f},{r.max():.2f}]  sup^2/bound={sup:.2f}")


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    part_A(rng)
    part_B(rng)
