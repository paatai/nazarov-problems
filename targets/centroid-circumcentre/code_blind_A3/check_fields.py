# Curated by Paata Ivanisvili
"""N121 A3: independent floating point sanity check (not part of the proof): inequality (2.1) and |beta| <= alpha for the certificates, directly in R^d,
with central differences for D beta and div(alpha x), at random points x of the ball and random unit vectors q with <q,v>^2 in [s1^2, s2^2]; v = first coordinate vector."""
import json, sys
import numpy as np
rng = np.random.default_rng(121)
for c in json.load(open(sys.argv[1])):
    d, g = c['d'], c['gamma'][0] / c['gamma'][1]; s1, s2 = c['s1sq'][0] / c['s1sq'][1], c['s2sq'][0] / c['s2sq'][1]; D = 2. ** c['den_log2']; I, J = np.array(c['mons']).T; a, b1, bb = (np.array([float(x) for x in cf]) / D for cf in c['coeff'][:3])
    ev = lambda x: (lambda m: (m @ a, m @ b1, m @ bb))(x[:, :1] ** I * (np.sum(x[:, 1:] ** 2, axis=1)[:, None]) ** J)
    def fields(x): A, B1, B = ev(x); return A, np.concatenate([B1[:, None], B[:, None] * x[:, 1:]], axis=1)
    N = 200000; x = rng.normal(size=(N, d)); x *= (rng.uniform(size=N) ** (1 / d) / np.linalg.norm(x, axis=1))[:, None]; x[:N // 4] /= np.linalg.norm(x[:N // 4], axis=1)[:, None]
    s = np.sqrt(rng.uniform(s1, s2, N)) * rng.choice([-1, 1], N); s[::7] = np.sqrt(s1); s[3::7] = np.sqrt(s2); u = rng.normal(size=(N, d - 1)); k = rng.integers(3, size=N) == 0; u[k] = x[k, 1:]; u /= np.linalg.norm(u, axis=1)[:, None]; q = np.concatenate([s[:, None], np.sqrt(1 - s ** 2)[:, None] * u], axis=1)
    h = 1e-5; Db = (fields(x + h * q)[1] - fields(x - h * q)[1]) / (2 * h); A, B = fields(x); r = 1 + h; m = 1 - h; dv = d * A + (fields(r * x)[0] - fields(m * x)[0]) / (2 * h)
    print('d=%d gamma=%.3f s^2 in [%.4f, %.4f]: min of (2.1) = %.6f, min of alpha - |beta| = %.6f' % (d, g, s1, s2, (np.sum(q * Db, axis=1) - dv - x[:, 0] + g).min(), (A - np.linalg.norm(B, axis=1)).min()))
