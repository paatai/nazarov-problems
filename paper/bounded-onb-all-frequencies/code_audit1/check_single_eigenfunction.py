# Curated by Paata Ivanisvili
# evidence only: size of single eigenfunctions of A_s = (D+D*)/2 + s(Q_a+Q_b), D = -i d/dx.
# Real frequencies 2 pi j, 1<=j<=n, each with multiplicity m, J = (0,m+1/2) (Proposition "single" of optional_rev2.diff).
# Printed: n, s, (largest eigenvalue - 2 pi n)/n, max of |v| over the points i and i-1/2, 1<=i<=m, divided by n^(1/2),
# and the mean over all eigenfunctions of sup d|v|^2, divided by nothing.
import numpy as np


def run(n, m, s):
    L = m + .5
    q = int(80 + 2 * m + 0.62 * 2 * np.pi * n * L)
    t, w = np.polynomial.legendre.leggauss(q)
    x = L / 2 * (1 + t); w = w * L / 2
    pts = np.array(sorted([float(i) for i in range(1, m + 1)] + [i - .5 for i in range(1, m + 1)]))
    y = np.concatenate([[0.0, L], pts, np.linspace(0, L, 4001)])

    def cols(p):
        tt = p * 2 / L - 1; V = []; dV = []
        for j in range(1, n + 1):
            xi = 2 * np.pi * j; e = np.exp(1j * xi * p)
            for k in range(m):
                P = np.polynomial.legendre.Legendre.basis(k) * np.sqrt((2 * k + 1) / L)
                V.append(e * P(tt)); dV.append(e * ((P.deriv()(tt) * 2 / L if k else 0) + 1j * xi * P(tt)))
        return np.array(V).T, np.array(dV).T
    V, dV = cols(x); Vy, _ = cols(y)
    Q, R = np.linalg.qr(np.sqrt(w)[:, None] * V); Ri = np.linalg.inv(R)
    D = (np.conj(V @ Ri).T * w) @ (-1j * (dV @ Ri)); E = Vy @ Ri
    A = (D + D.conj().T) / 2 + s * (np.outer(E[0].conj(), E[0]) + np.outer(E[1].conj(), E[1]))
    lam, U = np.linalg.eigh((A + A.conj().T) / 2)
    F = np.abs(E @ U); d = np.minimum(y, L - y)
    return (lam[-1] - 2 * np.pi * n) / n, F[2:2 + 2 * m, -1].max() / n ** .5, (d[:, None] * F ** 2).max(axis=0).mean()


if __name__ == '__main__':
    for m in (4, 6):
        for s in (0.0, 0.5, 1.0):
            for n in (20, 40, 80):
                r = run(n, m, s)
                print('m %d s %.1f n %3d  (lambda-2 pi n)/n = %8.4f   |v|/n^(1/2) = %.4f   mean of sup d|v_j|^2 = %.3f' % (m, s, n, *r), flush=True)
