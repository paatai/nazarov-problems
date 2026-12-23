"""Theorem F for functions that are not tensor products: arbitrary signs, |f| a product on the two leaves x_1 = +1, -1 of a tree of depth 1.
E f = E f x_j = 0 (level d = 2) are n+1 equations for 2(n-1)+1 unknowns, so many sign patterns have families of solutions.  The quotient
E|f|^(p-2) f Nf / E|f|^p is then minimized along the family.  Theorem F with depth 1 and d = 2 (delta = 1/2): quotient >= c_F(p)(1-3/4)2 = c_F(p)/2."""
import numpy as np
from signs_lib import cube, ratio, cF, is_tensor
rng = np.random.default_rng(5)


def make(v, sig, x):
    n = x.shape[1]; a, b, g = v[:n - 1], v[n - 1:2 * n - 2], v[-1]; y = x[:, 1:]
    return sig * np.where(x[:, 0] > 0, np.prod(1 + a * y, axis=1), np.exp(g) * np.prod(1 + b * y, axis=1))


def jac(v, sig, x, low):
    J = np.empty((low.shape[1], len(v)))
    for i in range(len(v)):
        e = np.zeros(len(v)); e[i] = 1e-6; J[:, i] = low.T @ (make(v + e, sig, x) - make(v - e, sig, x)) / 2e-6 / len(x)
    return J


def project(v, sig, x, low, it=30):
    n = x.shape[1]
    for _ in range(it):
        F = low.T @ make(v, sig, x) / len(x)
        if np.abs(F).max() < 1e-12: return v
        v = v - np.linalg.lstsq(jac(v, sig, x, low), F, rcond=1e-9)[0]; v[:-1] = np.clip(v[:-1], -1, 1); v[-1] = np.clip(v[-1], -6, 6)
    return None


for n, tries in ((4, 1500), (5, 1500)):
    x, deg, W = cube(n); low = W[:, deg <= 1]; sols = []; nt = 0; pats = set()
    for _ in range(tries):
        q = rng.normal(size=2 ** n) * (rng.random(2 ** n) < rng.choice([.3, 1])) * (deg >= rng.integers(0, 3)); sig = np.sign(W @ q + 1e-9)
        for _ in range(3):
            v = project(np.append(rng.uniform(-.9, .9, 2 * n - 2), rng.normal() * .5), sig, x, low)
            if v is None or np.abs(v[:-1]).max() < 1e-3: continue
            f = make(v, sig, x); t = is_tensor(f, n); nt += not t; sols.append((v, sig, t)); pats.add(tuple(sig))
    print(f'n={n}: {len(sols)} solutions for {len(pats)} sign patterns, {nt} not tensor products')
    for p in (2.5, 4, 8, 16):
        val = lambda v, sig: ratio(make(v, sig, x), p, deg, W)
        raw = sorted((val(v, s), i) for i, (v, s, t) in enumerate(sols) if not t); best = raw[0][0]
        for r, i in raw[:25]:
            v, sig, _ = sols[i]; r0 = r; h = .1
            for _ in range(60):
                g = np.array([(val(v + e, sig) - val(v - e, sig)) / 2e-5 for e in 1e-5 * np.eye(len(v))]); J = jac(v, sig, x, low)
                g -= np.linalg.lstsq(J, J @ g, rcond=1e-9)[0]; w = v - h * g / (np.linalg.norm(g) + 1e-12); w[:-1] = np.clip(w[:-1], -1, 1); w = project(w, sig, x, low)
                if w is not None and val(w, sig) < r0: v, r0, h = w, val(w, sig), h * 1.3
                else: h /= 3
                if h < 1e-7: break
            best = min(best, r0)
        print(f'   p={p}: smallest quotient over the solutions found {raw[0][0]:.4f}, after descent {best:.4f}; Theorem F gives {cF(p)/2:.4f}')
