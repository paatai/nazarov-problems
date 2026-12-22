# Curated by Paata Ivanisvili
# Illustration of the lemmas behind Theorem C (evidence only).  Gaussian mollifier phi_r(z) = exp(-|z|^2/r^2)/(pi r^2):
#   (1/z)*phi_r = (1-e^{-t})/z,  K*phi_r = conj(z)/z^2 (1+e^{-t}-2(1-e^{-t})/t),  t = |z|^2/r^2.
# For a cube Q: F_Q, c_Q = means of u_r = K*mu*phi_r and C_r = (1/z)*mu*phi_r over (mu|_Q)*phi_r, h_Q = -(3/pi^2) Cov_Q(u_r,C_r).
# Printed: (1) the exact identity int u_r C_r d(mu*phi_r) = 0 for compactly supported mu; (2) h_Q on a segment of density D (exact value D^2 inside);
# (3) for AD-regular sets with many scales: sup |h_Q| over all cubes stays bounded, while Var(C_r) grows with the number of scales.
import numpy as np
x, w = np.polynomial.hermite.hermgauss(6); V = (x[:, None] + 1j * x[None, :]).ravel(); WV = (w[:, None] * w[None, :]).ravel() / np.pi
def fields(y, m, r):                               # values at y_i + r v_k, shape (len(y), len(V)); kernels written without the removable singularity at z = 0
    U = np.empty((len(y), len(V)), complex); C = U.copy()
    for k, v in enumerate(V):
        for s in range(0, len(y), 512):
            zb = np.conj((y[s:s + 512, None] - y[None, :]) / r + v); t = np.abs(zb)**2; small = t < 1e-2; T = np.where(small, 1., t); e = np.exp(-T); A = (1 - e) / T
            A1 = np.where(small, 1 - t / 2 + t * t / 6, A); B1 = np.where(small, 1 / 6 - t / 12 + t * t / 40, (1 + e - 2 * A) / T**2)
            C[s:s + 512, k] = (zb * A1 / r) @ m; U[s:s + 512, k] = (zb**3 * B1 / r) @ m
    return U, C
def cov(U, C, idx, m):
    p = m[idx] / m[idx].sum(); mean = lambda f: p @ (f[idx] @ WV); return mean(U * C) - mean(U) * mean(C), mean(abs(C)**2) - abs(mean(C))**2, mean(abs(U)**2) - abs(mean(U))**2
rng = np.random.default_rng(3)
y = rng.normal(size=60) + 1j * rng.normal(size=60); m = rng.uniform(.5, 1, 60); U, C = fields(y, m, .7)
print("random compact measure: |int u_r C_r d mu_r| / int |u_r C_r| d mu_r = %.1e (quadrature error)" % (abs(m @ ((U * C) @ WV)) / (m @ (abs(U * C) @ WV))))
n = 1500; D = 1.7; a = .6; y = np.exp(1j * a) * np.linspace(-1, 1, n); m = np.full(n, 2 * D / n); U, C = fields(y, m, .02)
q = np.abs(np.linspace(-1, 1, n)) < .05; print("segment, density %.1f, angle %.1f: h_Q near the centre = %s, D^2 e^{-4ia} = %s" % (D, a, np.round(-3 / np.pi**2 * cov(U, C, q, m)[0], 4), np.round(D * D * np.exp(-4j * a), 4)))
def corner(k):                                     # four corner Cantor set, 4^k points, mass 4^-k each; cubes = blocks of length 4^j
    y = np.zeros(1, complex)
    for _ in range(k): y = np.concatenate([(y + s) / 4 for s in (0, 3, 3j, 3 + 3j)])
    return y, 4
def huov(k, N=4):                                  # alternate directions: N equal pieces, each turned by 90 degrees about its centre
    y = np.zeros(1, complex)
    for _ in range(k): y = np.concatenate([((j + .5) / N - .5) + 1j * y / N for j in range(N)])
    return y, N
for name, f, K in (("4-corner Cantor set", corner, 5), ("perpendicular segments, N = 4", huov, 5)):
    for k in range(2, K + 1):
        y, N = f(k); m = np.full(len(y), 1. / len(y)); U, C = fields(y, m, 1. / len(y)); tot = cov(U, C, np.arange(len(y)), m)
        sup = max(abs(-3 / np.pi**2 * cov(U, C, np.arange(i * N**j, (i + 1) * N**j), m)[0]) for j in range(0, k + 1) for i in range(len(y) // N**j))
        print("%-30s levels %d: sup_Q |h_Q| = %.3f, Var(C_r) = %.3f, Var(u_r) = %.3f" % (name, k, sup, tot[1], tot[2]))
