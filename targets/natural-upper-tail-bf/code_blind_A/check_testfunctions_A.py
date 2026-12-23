# Curated by Paata Ivanisvili
# Evidence only: checks inequality (3.1) of blind_reconstruction_A.md with the explicit test functions of Lemma 3.2,
# Bargmann-Fock field, m = k = 2, all other points treated as "killed" (N_i = all i' != i), alpha = 1/(5a) = 0.4.
import math, random
import numpy as np
import mpmath as mp
from checks_blind_A import cov_matrix

random.seed(11)
mp.mp.dps = 60
ALPHA = 0.4
nodes, weights = np.polynomial.hermite.hermgauss(14)


def poly_part(i, pts, w1, w2):
    val = np.ones_like(w1, dtype=complex)
    b = np.zeros(2)
    for k, q in enumerate(pts):
        if k == i:
            continue
        d = np.array(pts[i]) - np.array(q)
        t = np.linalg.norm(d)
        e = d / t
        val = val * (((w1 - q[0]) * e[0] + (w2 - q[1]) * e[1]) / t) ** 2
        b += 2 * e / t
    return val, b


def norms(i, pts):
    # ||h||_H^2 = pi^{-2} int |h(u+iv)|^2 e^{-2|v|^2} du dv ; Gauss-Hermite is exact for polynomial x Gaussian
    su, sv = 1 / math.sqrt(2 * ALPHA), 1 / math.sqrt(2 - 2 * ALPHA)
    U1, U2, V1, V2 = np.meshgrid(nodes * su, nodes * su, nodes * sv, nodes * sv, indexing="ij")
    W = np.einsum("a,b,c,d->abcd", weights, weights, weights, weights) * su**2 * sv**2
    w1, w2 = pts[i][0] + U1 + 1j * V1, pts[i][1] + U2 + 1j * V2
    P, b = poly_part(i, pts, w1, w2)
    z1, z2 = U1 + 1j * V1, U2 + 1j * V2
    out = []
    for fac in (1 - b[0] * z1 - b[1] * z2, z1, z2):
        out.append(float(np.sum(W * np.abs(P * fac) ** 2)) / math.pi**2)
    return out


print("n scale  log det Sigma   lower bound -sum log||h||^2   (det A = 1 here)")
ok = True
for n in (1, 2, 3, 4, 5):
    for scale in (1.0, 0.3, 0.03):
        pts = [(scale * random.random(), scale * random.random()) for _ in range(n)]
        L = mp.cholesky(cov_matrix(pts))
        logdet = float(2 * sum(mp.log(L[i, i]) for i in range(L.rows)))
        lb = -sum(math.log(x) for i in range(n) for x in norms(i, pts))
        ok &= lb <= logdet + 1e-9
        print(n, scale, round(logdet, 3), round(lb, 3))
print("inequality (3.1) holds in all cases:", ok)
