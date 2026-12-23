"""Audit check of the energy part (Lemmas 6, 8, 10, 12) of leja-smooth-curves on one- and two-component sets.

All functions live on the circle(s) in the equilibrium parameter x; f_m = phi_r * (sum of nu_j, j < m) - m mu~ is a smooth
density on a grid, K = s + k (s exact in Fourier space, k smooth, trapezoid rule).
Printed: the constant C_6 needed in E_{m+1} <= E_m - 2 M_m + 2 C_6 (r (lambda+1) + L), the constant needed in
|V_m'| <= C (lambda+1+L/r), the constant needed in max V_m <= C[(E_m log(e/rho))^{1/2} + rho |V_m'|_inf + r^2 lambda] (rho = 1/8),
and the constant needed in the balanced inequality of Lemma 6 for random x, a, b.
usage: energy_check.py n G"""
import sys
import numpy as np
from analyse import Param, run, logabs, NAMES

rng = np.random.default_rng(11)


def bump(t, r):
    u = t / r
    out = np.zeros_like(u)
    m = np.abs(u) < 1
    out[m] = np.exp(-1 / (1 - u[m] ** 2))
    return out


def main(S, n, G, N=2048):
    P = Param(S)
    c, t, z, lm = run(S, n, G, 0, 1.0, 0, "en_%d" % S)
    M = lm - np.arange(n) * P.gamma
    M[0] = 0
    nc = len(P.C)
    x = 2 * np.pi * np.arange(N) / N
    h = 2 * np.pi / N
    Z = [P.z(i, x) for i in range(nc)]
    pos = [P.h(c[j], t[j]) for j in range(n)]
    l = np.fft.fftfreq(N, 1 / N)
    mult = np.where(l == 0, 0.0, -np.pi / np.abs(np.where(l == 0, 1, l)))       # f -> int log|e(x)-e(y)| f(y) dy
    # smooth kernels
    ker = {}
    e1 = np.exp(1j * x)
    for i in range(nc):
        for j in range(nc):
            D = np.abs(Z[i][:, None] - Z[j][None, :])
            if i == j:
                s = np.abs(e1[:, None] - e1[None, :])
                if P.C[i][1]:
                    s = s * np.abs(e1[:, None] - np.conj(e1)[None, :])
                with np.errstate(divide='ignore', invalid='ignore'):
                    R = np.log(D / s)
                bad = ~np.isfinite(R) | (s < 1e-9)
                for a, b in zip(*np.nonzero(bad)):
                    R[a, b] = np.nan
                for a, b in zip(*np.nonzero(bad)):
                    R[a, b] = np.nanmean([R[a, (b + 1) % N], R[a, b - 1], R[(a + 1) % N, b], R[a - 1, b]])
                    if not np.isfinite(R[a, b]):
                        R[a, b] = np.nanmean([R[a, (b + 2) % N], R[a, b - 2]])
            else:
                R = np.log(D)
            ker[i, j] = R - P.gamma
    for r in (1 / 8, 1 / 32):
        f = [np.full(N, 0.0) for _ in range(nc)]
        E = np.zeros(n + 1)
        dV = np.zeros(n + 1)
        mV = np.zeros(n + 1)
        g = np.exp(-1j * np.outer(l, [0.0]))
        ph = bump((x + np.pi) % (2 * np.pi) - np.pi, r)
        ph /= ph.sum() * h
        for m in range(1, n + 1):
            i = c[m - 1]
            sh = [pos[m - 1]] + ([-pos[m - 1]] if P.C[i][1] else [])
            for q in sh:
                b = bump((x - q + np.pi) % (2 * np.pi) - np.pi, r)
                f[i] += b / (b.sum() * h) / len(sh)
            F = [f[a] - m * P.mass[a] / (2 * np.pi) for a in range(nc)]
            KF = []
            for a in range(nc):
                v = np.fft.ifft(np.fft.fft(F[a]) * mult).real * (2 if P.C[a][1] else 1)
                for b_ in range(nc):
                    v = v + ker[a, b_] @ F[b_] * h
                KF.append(v)
            E[m] = -sum((KF[a] * F[a]).sum() * h for a in range(nc))
            dV[m] = max(np.abs(np.diff(np.append(v, v[0]))).max() / h for v in KF)
            mV[m] = max(v.max() for v in KF)
        lam = np.maximum.accumulate(M)
        L = 1 + np.log(np.maximum(1, np.arange(n))) + np.log(1 / r)
        need = (E[1:n] - E[0:n - 1] + 2 * M[0:n - 1]) / (2 * (r * (lam[-1] + 1) + 1 + np.log(n) + np.log(1 / r)))
        lip = dV[1:n] / (lam[1:n] + 1 + L[1:n] / r)
        lip2 = dV[1:n] / (lam[1:n] + 1)
        rho = 1 / 8
        mx = mV[1:n] / (np.sqrt(np.maximum(E[1:n], 0) * np.log(np.e / rho)) + rho * dV[1:n] + r * r * lam[1:n])
        print("%-26s r=1/%d: max E_m=%.3f (E_m>=0: %s)  C_6 needed %.3f  |V'|/(lam+1+L/r)<=%.3f  |V'|/(lam+1)<=%.3f  max V/(..)<=%.3f" % (
            NAMES[S], round(1 / r), E.max(), E.min() > -1e-6, need.max(), lip.max(), lip2.max(), mx.max()), flush=True)
    # Lemma 6
    for m in (n // 8, n - 1):
        X = z[:m]
        la = M[:m + 1].max()
        best = -9
        for ic in range(nc):
            q = np.array([pos[j] for j in range(1, m) if c[j] == ic] + ([-pos[j] for j in range(1, m) if c[j] == ic] if P.C[ic][1] else []))
            K = 8000
            xx = np.concatenate([rng.uniform(0, 2 * np.pi, K // 2), q[rng.integers(0, len(q), K // 2)] + rng.choice([-1, 1], K // 2) * 10 ** rng.uniform(-7, -.5, K // 2)])
            a = 10 ** rng.uniform(-5, 0, K)
            b = 10 ** rng.uniform(-5, 0, K)
            A, B = 2 * np.tan(a / 2), 2 * np.tan(b / 2)
            lhs = B / (A + B) * logabs(P.z(ic, xx - a), X) + A / (A + B) * logabs(P.z(ic, xx + b), X) - logabs(P.z(ic, xx), X)
            qs = np.sort(np.mod(q, 2 * np.pi))
            xm = np.mod(xx, 2 * np.pi)
            k = np.searchsorted(qs, xm)
            dd = np.minimum(np.abs(((xm - qs[k % len(qs)]) + np.pi) % (2 * np.pi) - np.pi), np.abs(((xm - qs[k - 1]) + np.pi) % (2 * np.pi) - np.pi))
            dd = np.clip(dd, 1e-12, 1)
            Dx = np.maximum(0, -np.log(np.abs(P.z(ic, xx) - z[0])))
            best = max(best, np.nanmax(lhs / ((la + 1) * a * b + 1 + np.log(1 / dd) + Dx)))
        print("      Lemma 6, m=%d: constant needed %.3f" % (m, best), flush=True)


if __name__ == "__main__":
    n, G = int(sys.argv[1]), int(sys.argv[2])
    for S in (1, 4, 2, 5, 3):
        main(S, n, G)
