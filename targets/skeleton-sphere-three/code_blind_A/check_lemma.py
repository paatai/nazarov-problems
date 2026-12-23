# Curated by Paata Ivanisvili
# Lemma (one-way lines): sign of n.X on the great circle through a critical point p and a_k,
# computed in R^3 directly from the definition, against the claimed sign.
import sys
import numpy as np
from common import critical_points, stereo, inv_stereo, random_sphere

rng = np.random.default_rng(1)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 4000


def field(a, x):
    r2 = np.sum((a - x) ** 2, axis=1)
    t = a - (a @ x)[:, None] * x
    return np.sum(t / r2[:, None], axis=0)


bad = tested = skipped = 0
worst_zero = 0.0
for trial in range(N):
    a = random_sphere(rng)
    mode = trial % 4
    if mode == 1:                          # short triangle
        a = a[0] + 10 ** rng.uniform(-2, 0) * (a - a[0]); a /= np.linalg.norm(a, axis=1)[:, None]
    if mode == 2:                          # nearly on a great circle
        a[:, 2] *= 10 ** rng.uniform(-4, 0); a /= np.linalg.norm(a, axis=1)[:, None]
    if mode == 3:                          # nearly isosceles
        a[2] = a[1] * np.array([1, 1, -1]) + 10 ** rng.uniform(-4, 0) * rng.normal(size=3)
        a[0, 2] = 0; a /= np.linalg.norm(a, axis=1)[:, None]
    for w, _ in critical_points(stereo(a)):
        p = inv_stereo(np.array(w))
        if np.linalg.norm(field(a, p)) > 1e-8:
            skipped += 1
            continue
        for k in range(3):
            i, j = [m for m in range(3) if m != k]
            e = a[k] - (a[k] @ p) * p
            if np.linalg.norm(e) < 1e-6:
                continue
            e /= np.linalg.norm(e)
            n = np.cross(p, e)
            gam = 1 / np.tan(0.5 * np.arccos(np.clip(a[k] @ p, -1, 1)))
            for t in list(rng.uniform(-np.pi, np.pi, 6)) + [np.pi, -2 * np.arctan(2 / gam) * (1 + 1e-3), -2 * np.arctan(2 / gam) * (1 - 1e-3)]:
                if t < -np.pi:
                    continue
                x = p * np.cos(t) + e * np.sin(t)
                val = n @ field(a, x)
                T = np.tan(t / 2)
                fac = 1.0 if t == np.pi else T * (T + 2 / gam)
                claim = (n @ a[i]) * (np.linalg.norm(p - a[i]) - np.linalg.norm(p - a[j])) * fac
                tested += 1
                r2 = np.sum((a - x) ** 2, axis=1)
                if abs(val) < 1e-9 * np.sum(1 / np.sqrt(r2)) or abs(claim) < 1e-9:
                    worst_zero = max(worst_zero, min(abs(val), abs(claim)))
                    continue
                if np.sign(val) != np.sign(claim):
                    bad += 1
print("tested signs:", tested, " wrong:", bad, " critical points skipped (residual):", skipped)

# degenerate case n.a_i = 0: three points on a great circle through p
w = 0
for _ in range(500):
    th = rng.uniform(0, 2 * np.pi, 3)
    a = np.stack([np.cos(th), np.sin(th), 0 * th], axis=1)
    for q, _ in critical_points(np.exp(1j * th)):
        p = inv_stereo(np.array(q))
        if abs(p[2]) < 1e-9:
            t = rng.uniform(-np.pi, np.pi)
            x = np.array([np.cos(t), np.sin(t), 0])
            w = max(w, abs(field(a, x)[2]))
print("great circle: max |n.X| on the circle:", w)
