# Curated by Paata Ivanisvili
# Hostile audit, inequality (6.3): min over random points of (lambda_max+lambda_min)(D^2(F o y))/beta, dimensions n = 3, 4, 5.
# D^2(F o y) = F_1 D^2 phi_Q + sum F_ij grad y_i (x) grad y_j,  F = y_1 + mu(y'') psi(y'),  phi_Q of type N(s1, delta0).
# Second table (control): a = 40 a_0, the cut-off of psi is then too expensive and the sum becomes negative in the ring R < |y'| < 2R.
import sys
import numpy as np
rng = np.random.default_rng(7)

def step(u):
    u = np.clip(u, 0, 1); q = u * (1 - u)
    return 140 * (u**4 / 4 - 3 * u**5 / 5 + u**6 / 2 - u**7 / 7), 140 * q**3, 420 * q**2 * (1 - 2 * u)

def k012(t, eps):
    q = t * t + eps * eps
    h, h1, h2 = 2 * (q**.25 - 1), t * q**-.75, (eps * eps - t * t / 2) * q**-1.75
    f, f1, f2 = step(2 - t)                     # cut-off 1 on [0,1], 0 on [2,oo)
    return f * h, f * h1 - f1 * h, f * h2 - 2 * f1 * h1 + f2 * h

tt = np.linspace(1, 2, 20001)
C0 = max(1, max(np.abs(x).max() for x in k012(tt, 1e-9)), np.abs(k012(tt, 1e-9)[1] / tt).max())

def run(n, s1, R, afac, region, M=20000, delta=1 / 4000):
    a = afac / (20 * C0); Lam = 1 / (a * R * s1); eps = min(.5, (4 * Lam)**-2)
    if region == 'inner': t = np.exp(rng.uniform(np.log(eps * 1e-2), 0, M)); h = rng.uniform(0, .125, M)
    if region == 'equal': t = np.exp(rng.uniform(np.log(.02 * a**(2 / 3)), np.log(30 * a**(2 / 3)), M)); h = rng.uniform(0, .125, M)
    if region == 'mu-edge': t = np.exp(rng.uniform(np.log(eps), np.log(2), M)); h = .125 * (1 - 10**rng.uniform(-3.5, -.7, M))
    if region == 'ring': t = rng.uniform(1, 2, M); h = rng.uniform(0, .125, M)
    th = rng.uniform(0, 2 * np.pi, M); u = np.stack([np.cos(th), np.sin(th)], 1); w = np.stack([-u[:, 1], u[:, 0]], 1)
    d = rng.normal(size=(M, n - 2)); d /= np.linalg.norm(d, axis=1)[:, None]; ypp = h[:, None] * d
    r2 = 64 * h * h; D = 1 - r2; mu = np.exp(1 - 1 / D); mu1 = (-128 / D**2 * mu)[:, None] * ypp
    mu2 = mu[:, None, None] * ((128**2 / D**4 - 4 * 64 * 128 / D**3)[:, None, None] * ypp[:, :, None] * ypp[:, None, :] - (128 / D**2)[:, None, None] * np.eye(n - 2))
    k, k1, k2 = k012(t, eps); m = a * R * R * s1
    H = np.zeros((M, n, n)); p1 = (m / R * k1)[:, None] * u
    H[:, :2, :2] = (mu * m / R**2)[:, None, None] * (k2[:, None, None] * u[:, :, None] * u[:, None, :] + (k1 / t)[:, None, None] * w[:, :, None] * w[:, None, :])
    H[:, :2, 2:] = p1[:, :, None] * mu1[:, None, :]; H[:, 2:, :2] = np.transpose(H[:, :2, 2:], (0, 2, 1)); H[:, 2:, 2:] = (m * k)[:, None, None] * mu2
    F1 = 1 + mu * p1[:, 0]
    E = rng.normal(size=(M, n, n)); E = E + np.transpose(E, (0, 2, 1)); E /= np.abs(np.linalg.eigvalsh(E)).max(1)[:, None, None]
    DP = s1 * delta * E; DP[:, 2, 2] += s1                                   # e_3 = xi
    z = rng.normal(size=(M, n)); z *= (np.sqrt(n) * s1 / np.linalg.norm(z, axis=1))[:, None]
    J = np.tile(np.eye(n), (M, 1, 1)); J[:, 0, :] += z                        # rows grad y_i
    A = np.einsum('nia,nij,njb->nab', J, H, J) + F1[:, None, None] * DP
    ev = np.linalg.eigvalsh(A); b = np.where(t <= 1, mu * a * s1 * (t * t + eps * eps)**-.75, 0); beta = np.maximum(s1, b)
    return ((ev[:, 0] + ev[:, -1]) / beta).min()

print('C0 = %.3f, a_0 = 1/(20 C0) = %.5f ; required ratio 1/80 = 0.0125' % (C0, 1 / (20 * C0)))
for afac in ([int(v) for v in sys.argv[1:]] or (1, 40)):
    print('--- a = %d a_0' % afac)
    print('%3s %8s %8s' % ('n', 's1', 'R') + ''.join('%12s' % r for r in ('inner', 'equal', 'mu-edge', 'ring')))
    for n in (3, 4, 5):
        for s1, R in ((1e-3, 1e-3), (1e-4, 1e-3), (1e-4, 5e-3)):
            print('%3d %8.0e %8.0e' % (n, s1, R) + ''.join('%12.4f' % run(n, s1, R, afac, r) for r in ('inner', 'equal', 'mu-edge', 'ring')), flush=True)
