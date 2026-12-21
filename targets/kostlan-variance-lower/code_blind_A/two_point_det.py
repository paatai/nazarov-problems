#!/usr/bin/env python3
"""Evidence only (not proof) for Lemma C of blind_reconstruction_A.md.

Kostlan kernel on S^m(sqrt n): K(x,y) = (x.y/n)^n.  For rho = d(x,y), theta = rho/sqrt(n):
  s_n(rho) = det Cov(U(x),U(y)) = det S_2 * tau^(m-1),
  S_2 = [[1-k^2-k'^2, -k'(k+k'')], [-k'(k+k''), 1-k'^2-k''^2]],  tau = 1 - cos^(2n-2) theta,
  k = cos^n theta, k' = -sqrt(n) sin theta cos^(n-1) theta, k'' = (n-1) sin^2 theta cos^(n-2) theta - cos^n theta.

Part 1 checks this closed form against a direct computation of the 2(m+1) x 2(m+1) covariance
matrix of (f, grad f) at two points, using ambient derivatives of the polynomial kernel.
Part 2 tabulates min over rho in [r, pi sqrt(n) - r] of s_n(rho) for several n, r, m, and the
Bargmann-Fock limit min over [r, 6] of det S_2^BF * (1 - e^{-rho^2})^(m-1).
"""
import numpy as np


def closed_form(n, m, rho):
    th = rho / np.sqrt(n)
    c, s = np.cos(th), np.sin(th)
    k = c ** n
    k1 = -np.sqrt(n) * s * c ** (n - 1)
    k2 = (n - 1) * s ** 2 * c ** (n - 2) - c ** n
    a = 1 - k ** 2 - k1 ** 2
    b = -k1 * (k + k2)
    d = 1 - k1 ** 2 - k2 ** 2
    tau = 1 - c ** (2 * n - 2)
    return (a * d - b * b) * tau ** (m - 1)


def direct(n, m, rho):
    """Cov of (f(x), D_{e_1}f(x),...,D_{e_m}f(x), same at y) from E f(x)f(y) = (x.y)^n / n^n."""
    R = np.sqrt(n)
    th = rho / R
    x = np.zeros(m + 1); x[0] = R
    y = np.zeros(m + 1); y[0] = R * np.cos(th); y[1] = R * np.sin(th)
    ex = [np.eye(m + 1)[i] for i in range(1, m + 1)]            # orthonormal frame of T_x
    t = np.zeros(m + 1); t[0] = -np.sin(th); t[1] = np.cos(th)   # transported first vector at y
    ey = [t] + [np.eye(m + 1)[i] for i in range(2, m + 1)]       # orthonormal frame of T_y

    def K(a, b):
        return (a @ b) ** n / n ** n

    def D1(a, b, e):      # derivative in the second slot along e
        return n * (a @ b) ** (n - 1) * (a @ e) / n ** n

    def D2(a, b, e, f):   # derivative along e in the first slot and f in the second
        return (n * (n - 1) * (a @ b) ** (n - 2) * (e @ b) * (a @ f) + n * (a @ b) ** (n - 1) * (e @ f)) / n ** n

    pts = [(x, ex), (y, ey)]
    M = np.zeros((2 * (m + 1), 2 * (m + 1)))
    for I, (p, ep) in enumerate(pts):
        for J, (q, eq) in enumerate(pts):
            blk = np.zeros((m + 1, m + 1))
            blk[0, 0] = K(p, q)
            for j in range(m):
                blk[0, j + 1] = D1(p, q, eq[j])
                blk[j + 1, 0] = D1(q, p, ep[j])
            for i in range(m):
                for j in range(m):
                    blk[i + 1, j + 1] = D2(p, q, ep[i], eq[j])
            M[I * (m + 1):(I + 1) * (m + 1), J * (m + 1):(J + 1) * (m + 1)] = blk
    return np.linalg.det(M)


def bf_limit(m, rho):
    k = np.exp(-rho ** 2 / 2)
    k1 = -rho * k
    k2 = (rho ** 2 - 1) * k
    a = 1 - k ** 2 - k1 ** 2
    b = -k1 * (k + k2)
    d = 1 - k1 ** 2 - k2 ** 2
    return (a * d - b * b) * (1 - np.exp(-rho ** 2)) ** (m - 1)


def main():
    out = []
    out.append("Part 1: closed form (Lemma 6.1 of [KV]) vs direct 2(m+1)x2(m+1) determinant")
    worst = 0.0
    for m in (2, 3):
        for n in (5, 8, 13, 20):
            for rho in (0.3, 0.9, 1.7, 2.5, 0.5 * np.pi * np.sqrt(n), np.pi * np.sqrt(n) - 0.7):
                cf, dr = closed_form(n, m, rho), direct(n, m, rho)
                rel = abs(cf - dr) / max(abs(dr), 1e-300)
                worst = max(worst, rel)
                out.append(f"  m={m} n={n:3d} rho={rho:8.4f}  closed={cf:.10e}  direct={dr:.10e}  rel.err={rel:.1e}")
    out.append(f"  worst relative error: {worst:.2e}")

    out.append("")
    out.append("Part 2: min_{rho in [r, pi sqrt(n) - r]} s_n(rho)  (grid of 200001 points on [r, pi sqrt(n)/2], symmetry rho -> pi sqrt(n) - rho)")
    rs = (0.05, 0.1, 0.25, 0.5, 1.0)
    ns = (10, 30, 100, 300, 1000, 3000, 10000, 100000)
    for m in (2, 3, 4):
        out.append(f"  m={m}")
        out.append("    n \\ r  " + "".join(f"{r:>12}" for r in rs))
        for n in ns:
            row = []
            for r in rs:
                grid = np.linspace(r, 0.5 * np.pi * np.sqrt(n), 200001)
                row.append(np.min(closed_form(n, m, grid)))
            out.append(f"    {n:7d} " + "".join(f"{v:12.4e}" for v in row))
        row = []
        for r in rs:
            grid = np.linspace(r, 6.0, 200001)
            row.append(np.min(bf_limit(m, grid)))
        out.append("    BF lim  " + "".join(f"{v:12.4e}" for v in row) + "   (min over [r,6]; for rho>=6 the BF value exceeds 0.99)")
    out.append("")
    out.append("Small-rho behaviour of the BF limit (det S_2 ~ c rho^8 and tau ~ rho^2, so s ~ c rho^(8+2(m-1)) as rho->0;")
    out.append("irrelevant for Lemma C, which only uses rho >= r):")
    for m in (2, 3):
        e = 8 + 2 * (m - 1)
        for rho in (0.05, 0.1, 0.2):
            out.append(f"  m={m} rho={rho}: s_BF={bf_limit(m, rho):.4e}, s_BF/rho^{e}={bf_limit(m, rho) / rho ** e:.5f}")
    text = "\n".join(out)
    print(text)
    with open(__file__.replace(".py", "_output.txt"), "w") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
