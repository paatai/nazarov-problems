# Curated by Paata Ivanisvili
"""Search for discretely self-similar equilibria made of N orbits of T^2 per period (n=2, d=4).
Unknowns: radii (s_i, phi_i), densities in [cmin,1], ratio lam.  Residual = forces / (2 pi).
Exploration only."""
import sys
import time
import numpy as np
from scipy.optimize import least_squares
import torus_forces as tf

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
CMIN = 0.2


def forces(v, N):
    s, ph, de, ll = v[:N], v[N:2 * N], v[2 * N:3 * N], v[3 * N]
    K = int(np.ceil(np.log(3e3) / ll))
    ks = np.arange(-K, K + 1)
    sc = np.exp(ll * ks)
    a = np.exp(s) * np.cos(ph)
    b = np.exp(s) * np.sin(ph)
    A2 = np.concatenate([a[j] * sc for j in range(N)])
    B2 = np.concatenate([b[j] * sc for j in range(N)])
    D2 = np.concatenate([de[j] * np.ones_like(sc) for j in range(N)])
    out = []
    for i in range(N):
        keep = np.ones(len(A2), bool)
        keep[i * len(ks) + K] = False
        fa, fb = tf.pair((a[i], b[i]), (A2[keep], B2[keep]))
        sa, sb = tf.self_force((a[i], b[i]))
        out += [np.sum(D2[keep] * fa) + de[i] * sa, np.sum(D2[keep] * fb) + de[i] * sb]
    return np.array(out) / (2 * np.pi)


def run(N, starts, budget):
    t0, best = time.time(), (np.inf, None)
    for st in range(starts):
        if time.time() - t0 > budget:
            break
        ll0 = rng.uniform(0.8, 1.3) * max(0.5, 0.35 * N)
        v0 = np.concatenate([np.sort(rng.uniform(0, ll0, N)), rng.uniform(0.08, np.pi / 2 - 0.08, N),
                             rng.uniform(CMIN, 1, N), [ll0]])
        lo = np.concatenate([-0.5 * np.ones(N), 0.03 * np.ones(N), CMIN * np.ones(N), [0.25]])
        hi = np.concatenate([(ll0 + 3) * np.ones(N), (np.pi / 2 - 0.03) * np.ones(N), np.ones(N), [6.0]])
        try:
            r = least_squares(forces, v0, bounds=(lo, hi), args=(N,), max_nfev=40, xtol=1e-9, ftol=1e-9)
        except Exception as ex:
            continue
        res = np.max(np.abs(r.fun))
        if res < best[0]:
            best = (res, r.x)
    v = best[1]
    print("N=%d  best max residual %.4f" % (N, best[0]))
    if v is not None:
        print("   s   ", np.round(v[:N], 3), "\n   phi ", np.round(v[N:2 * N], 3), "\n   dens", np.round(v[2 * N:3 * N], 3),
              "\n   log lam %.3f" % v[3 * N], "\n   F", np.round(forces(v, N), 3))
    sys.stdout.flush()


if __name__ == "__main__":
    tf.M = 96
    tf.BE = (np.arange(tf.M) + 0.5) * 2 * np.pi / tf.M
    tf.CB = np.cos(tf.BE)
    for N, starts, budget in ((1, 10, 20), (2, 14, 60), (3, 12, 90), (4, 10, 120)):
        run(N, starts, budget)
