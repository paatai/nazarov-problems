# Curated by Paata Ivanisvili
# Evidence only: Step 6 of the key lemma (Lemma 4 of audit_hostile_B.md) for quasiregular maps w = P o psi, P a polynomial, psi one of
# the K-quasiconformal maps z|z|^(1/K-1), z|z|^(K-1), x+iKy.
# For a level c* that (nearly) maximizes the number nu of solutions of w = ic in |z|<r, the rays arg(w-ic*) = t, |t|<pi/2, are followed
# from the nu solutions; dzeta/dsigma = (P-ic*)/P' = 1/sum_j 1/(zeta-root_j), sigma = log|w-ic*|.  Recorded: sigma_3 - sigma_2, the
# variation of log|w| between the distances rho/2 and rho from the first point Q on |z|=r.  The lemma claims
# sigma_3 - sigma_2 <= 2 C_3(K) nu whenever N(r+5rho) <= 2 nu.  Printed: max over all rays of (sigma_3-sigma_2)/nu.
# The second family has zeros crowded near a point of the circle |z|=r (the worst case for the minimum modulus lemma).
import numpy as np

rng = np.random.default_rng(7)


def fwd(name, K, z):
    if name == "aff":
        return z.real + 1j * K * z.imag
    q = 1 / K if name == "radA" else K
    r = np.abs(z)
    return z * r ** (q - 1)


def inv(name, K, s):
    if name == "aff":
        return s.real + 1j * s.imag / K
    q = K if name == "radA" else 1 / K
    r = np.abs(s)
    return s * r ** (q - 1)


def roots_level(co, c):
    cc = co.copy()
    cc[-1] -= 1j * c
    return np.roots(cc)


def valence(co, name, K, R, cs):
    best = (0, 0.0)
    for c in cs:
        n = int(np.sum(np.abs(inv(name, K, roots_level(co, c))) < R))
        if n > best[0]:
            best = (n, c)
    return best


def follow(rt, zi, t, dlead, name, K, r, rho):
    s = zi + 1e-6 * np.exp(1j * (t - np.angle(dlead)))
    sig = 0.0
    Q = None
    s2 = None
    for _ in range(40000):
        def vel(x):
            return 1.0 / np.sum(1.0 / (x - rt))
        v = vel(s)
        near = np.min(np.abs(s - rt))
        h = min(0.25, 0.02 * near / max(abs(v), 1e-300), 0.004 / max(abs(v), 1e-300))
        k2 = vel(s + 0.5 * h * v)
        s = s + h * k2
        sig += h
        z = inv(name, K, np.array([s]))[0]
        if Q is None:
            if abs(z) >= r:
                Q = z
        else:
            d = abs(z - Q)
            if s2 is None and d >= rho / 2:
                s2 = sig
            if d >= rho:
                return sig - s2
    return None


print("%6s %4s %8s %6s %10s %14s" % ("map", "K", "family", "cases", "rays", "max(ds)/nu"))
for name in ("aff", "radA", "radB"):
    for K in ((1, 2, 4, 8) if name == "aff" else (2, 4, 8)):
        for fam in ("random", "crowded"):
            mx = 0.0
            nr = 0
            nc = 0
            for trial in range(10):
                p = int(rng.choice([4, 8, 14]))
                r, rho = 0.5, float(rng.choice([0.05, 0.02]))
                if fam == "random":
                    zz = 0.9 * np.sqrt(rng.random(p)) * np.exp(2j * np.pi * rng.random(p))
                else:
                    zz = np.concatenate([0.4 * np.sqrt(rng.random(p // 2)) * np.exp(2j * np.pi * rng.random(p // 2)),
                                         0.5 + rho * (0.8 * np.sqrt(rng.random(p - p // 2)) * np.exp(2j * np.pi * rng.random(p - p // 2)))])
                co = np.poly(fwd(name, K, zz)) * np.exp(2j * np.pi * rng.random())
                samp = np.abs(np.polyval(co, fwd(name, K, 0.55 * np.sqrt(rng.random(400)) * np.exp(2j * np.pi * rng.random(400)))))
                sc = np.quantile(samp, 0.5)
                cs = np.concatenate([[0.0], rng.normal(size=60) * sc, rng.normal(size=60) * sc * 0.05])
                nu, c = valence(co, name, K, r, cs)
                nu2, _ = valence(co, name, K, r + 5 * rho, cs)
                if nu == 0 or nu2 > 2 * nu:
                    continue
                nc += 1
                rt = roots_level(co, c)
                d1 = np.polyder(co)
                for zi in rt[np.abs(inv(name, K, rt)) < r]:
                    for t in rng.uniform(-np.pi / 2, np.pi / 2, 3):
                        ds = follow(rt, zi, t, np.polyval(d1, zi), name, K, r, rho)
                        if ds is not None:
                            nr += 1
                            mx = max(mx, ds / nu)
            print("%6s %4d %8s %6d %10d %14.3f" % (name, K, fam, nc, nr, mx), flush=True)
