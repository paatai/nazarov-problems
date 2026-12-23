# Curated by Paata Ivanisvili
# Sanity checks for blind_reconstruction_R6.md, section 4 (evidence only, not part of the proof).
# (W3), m=2, k=0: I(P) = int_{B(0,2)} (1+|grad P|)^{-3} * sum_{|I|=|J|} |det(d_i d_j P)_{I,J}| dx
#      must stay bounded for polynomials of degree <= D with coefficients of any size.
# (W4): R(b,lam) = (1+|b|)^p * int e^{-|z|^2/4} lam^{-n kap} (1+lam^{-kap}|b+c z|)^{-p} dz
#      must be bounded uniformly in b and in lam = 2^{-bb}.
import numpy as np
rng = np.random.default_rng(20261221)

def derivs(c, X, Y, D):
    px = py = pxx = pxy = pyy = 0.0
    for i in range(D + 1):
        for j in range(D + 1 - i):
            a = c[i, j]
            if a == 0.0:
                continue
            xi = lambda q: X**q if q > 0 else np.ones_like(X)
            yj = lambda q: Y**q if q > 0 else np.ones_like(Y)
            if i >= 1: px = px + a * i * xi(i - 1) * yj(j)
            if j >= 1: py = py + a * j * xi(i) * yj(j - 1)
            if i >= 2: pxx = pxx + a * i * (i - 1) * xi(i - 2) * yj(j)
            if j >= 2: pyy = pyy + a * j * (j - 1) * xi(i) * yj(j - 2)
            if i >= 1 and j >= 1: pxy = pxy + a * i * j * xi(i - 1) * yj(j - 1)
    return px, py, pxx, pxy, pyy

def integral(c, D, n=4_000_000, depth=0):
    # stratified sampling in the square [-2,2]^2, restricted to the disc
    k = int(np.sqrt(n))
    t = (np.arange(k) + 0.5) / k
    X = -2 + 4 * (t[:, None] + (rng.random((k, k)) - 0.5) / k)
    Y = -2 + 4 * (t[None, :] + (rng.random((k, k)) - 0.5) / k)
    px, py, pxx, pxy, pyy = derivs(c, X, Y, D)
    g = np.sqrt(px**2 + py**2)
    f = (1 + g)**(-3.0) * (np.abs(pxx * pyy - pxy**2) + np.abs(pxx) + 2 * np.abs(pxy) + np.abs(pyy) + 1)
    f = f * (X**2 + Y**2 <= 4)
    return 16 * f.mean(), 16 * f.std() / k

print("(W3) largest value of I(P) over random polynomials, by coefficient size")
for D in (2, 3, 5):
    for size in (1.0, 1e1, 1e2, 1e3):
        best = 0.0
        for rep in range(6):
            c = np.zeros((D + 1, D + 1))
            for i in range(D + 1):
                for j in range(D + 1 - i):
                    c[i, j] = rng.normal() * size
            v, e = integral(c, D, n=1_000_000)
            best = max(best, v)
        print(f"  D={D} size={size:8.0e}  max I = {best:9.3f}   ((D-1)^2 = {(D-1)**2})")
print("(W3) valleys P = S*(y - q x^2)^2 + small")
for S in (1.0, 1e1, 1e2, 1e3, 1e4):
    D = 4
    c = np.zeros((5, 5)); q = 0.3
    c[0, 2] += S; c[2, 1] += -2 * S * q; c[4, 0] += S * q * q
    c[1, 0] += 0.3; c[2, 0] += -0.4
    v, e = integral(c, D, n=9_000_000)
    print(f"  S={S:7.0e}  I = {v:8.3f} +- {e:.3f}")

print("(W4) max over b of (1+|b|)^p * integral, n=1,p=2 (value) and n=2,p=3 (gradient), gamma=2.5, c=0.2")
gam = 2.5
for bb in (3, 6, 10, 16):
    lam = 2.0**(-bb)
    # n=1
    m1 = 0.0
    for b in np.concatenate([[0.0], np.geomspace(1e-3, 60, 40)]):
        kap = gam; c = 0.2
        # substitution t = lam^{-kap}(b+c z) resolves the peak; log grid in |t|
        t = np.concatenate([-np.geomspace(1e14, 1e-6, 40000), np.geomspace(1e-6, 1e14, 40000)])
        z = (t * lam**kap - b) / c
        f = np.exp(-z**2 / 4) / (1 + np.abs(t))**2 / c
        m1 = max(m1, (1 + b)**2 * np.trapezoid(f, t))
    # n=2, polar coordinates in t
    m2 = 0.0
    kap = gam - 1
    r = np.geomspace(1e-6, 1e12, 6000); ph = np.linspace(0, 2 * np.pi, 721)
    Rg, Pg = np.meshgrid(r, ph, indexing="ij")
    for b in np.concatenate([[0.0], np.geomspace(1e-2, 60, 16)]):
        wx = Rg * np.cos(Pg) * lam**kap - b; wy = Rg * np.sin(Pg) * lam**kap
        f = np.exp(-(wx**2 + wy**2) / (4 * c * c)) / (1 + Rg)**3 * Rg / c**2
        m2 = max(m2, (1 + b)**3 * np.trapezoid(np.trapezoid(f, ph, axis=1), r))
    print(f"  bb={bb:2d}: value {m1:8.3f}   gradient {m2:9.3f}")
