# Curated by Paata Ivanisvili
# Section 10.2 of the audit: M = (1/s)(I - E_K) + sum_k 2^{ks}(I - E_k), E_k = mean over the rho-balls of radius 2^-k.
# Check: (a) -ML f_X = -2 pi n(.,X) off X, n = jump kernel of -M; (b) the kernel of -ML is positive for small s, uniformly in the generation;
# (c) the formula sum c_k [ j(z,w) + (L 1_B)(w)/mu(B) ], B = B(z,2^-k), agrees with the matrix product.
import numpy as np
from cantor import Model, points_line, points_four

for name, mk, ms in (('line, ratio 1/3', lambda m: points_line(1 / 3, m), (4, 6, 8, 10)), ('four corners, ratio 0.20', lambda m: points_four(0.20, m), (2, 3, 4, 5))):
    for m in ms:
        M0 = Model(*mk(m)); n = M0.n; mu = M0.mu; o = ~np.eye(n, dtype=bool)
        L = M0.power(1.0) * M0.sq[None, :] / M0.sq[:, None]                      # matrix acting on functions
        rho = M0.rho.copy(); np.fill_diagonal(rho, 0)
        kmax = int(np.ceil(np.log2(1 / mu.min()))) + 1
        res = []
        for s in (0.05, 0.1, 0.2, 0.3):
            ML = L / s - np.outer(np.ones(n), mu @ L) / s
            Mm = (np.eye(n) - np.outer(np.ones(n), mu)) / s
            form = np.full((n, n), 0.0); form += M0.j / s
            for k in range(kmax + 1):
                B = rho <= 2.0 ** (-k); mB = B @ mu
                E = B * mu[None, :] / mB[:, None]
                Mm += 2 ** (k * s) * (np.eye(n) - E)
                form += 2 ** (k * s) * (M0.j + (B @ (mu[:, None] * L)) / mB[:, None] / mu[None, :])
            A = -Mm @ L
            ker = A / mu[None, :]
            err = np.max(np.abs(ker - form)[o] / np.abs(ker[o]))
            X = 0
            lhs = A @ M0.F[:, X]; rhs = 2 * np.pi * Mm[:, X] / mu[X]              # off X: kernel of -M is -Mm/mu
            e2 = np.max(np.abs(lhs - rhs)[1:] / np.abs(rhs[1:]))
            res.append(f's={s}: {np.min((ker * M0.rho ** (2 + s))[o]) * s:8.3f} (errors {err:.0e}, {e2:.0e})')
        print(f'{name}, m = {m}: s * inf of kernel * rho^(2+s):  ' + ';  '.join(res))
