# Curated by Paata Ivanisvili
# Sanity checks for blind_reconstruction_A.md (gradient-curve-tail-2).
# 1. J = det(grad U, grad |grad U|^2) = 2 Im(g^2 conj G), H = |f|^4 J / 2  (finite differences)
# 2. |H_f(c)| = exp(2|c|^2) |H_{f_c}(0)| for the translated function f_c
# 3. P{tau > t} = exp(-2t) (Monte Carlo)
# 4. Lemma 2: length of gradient arcs in a disc <= H^1({H=0} in the disc) + length of the circle
# Nothing in the proofs depends on this file.
import numpy as np

rng = np.random.default_rng(20261221)
DEG = 90
SQ = np.sqrt(np.cumprod(np.concatenate(([1.0], np.arange(1, DEG + 1)))))


def coeffs(m):
    z = (rng.standard_normal((m, DEG + 1)) + 1j * rng.standard_normal((m, DEG + 1))) / np.sqrt(2)
    return z / SQ


def fder(a, z):
    """f, f', f'' at z by Horner; a has shape (m, DEG+1), z has shape (m,) or (m, k)."""
    f0 = np.zeros_like(z)
    f1 = np.zeros_like(z)
    f2 = np.zeros_like(z)
    for k in range(DEG, -1, -1):
        f2 = f2 * z + 2 * f1
        f1 = f1 * z + f0
        c = a[:, k] if z.ndim == 1 else a[:, k][:, None]
        f0 = f0 * z + c
    return f0, f1, f2


def H_of(f0, f1, f2, z):
    return np.imag((f1 - np.conj(z) * f0) ** 2 * np.conj(f2 * f0 - f1 ** 2))


def check1():
    m = 200
    a = coeffs(m)
    z = (rng.uniform(-1.5, 1.5, m) + 1j * rng.uniform(-1.5, 1.5, m))
    e = 1e-4

    def grad(w):
        f0, f1, _ = fder(a, w)
        return np.conj(f1 / f0) - w

    def phi(w):
        return np.abs(grad(w)) ** 2

    px = (phi(z + e) - phi(z - e)) / (2 * e)
    py = (phi(z + 1j * e) - phi(z - 1j * e)) / (2 * e)
    g = grad(z)
    Jnum = g.real * py - g.imag * px
    f0, f1, f2 = fder(a, z)
    Jth = 2 * H_of(f0, f1, f2, z) / np.abs(f0) ** 4
    rel = np.abs(Jnum - Jth) / (1 + np.abs(Jth))
    print("1. median and 95% relative error of J formula:", np.median(rel), np.quantile(rel, 0.95))


def check2():
    m = 200
    a = coeffs(m)
    c = (rng.uniform(-1.5, 1.5, m) + 1j * rng.uniform(-1.5, 1.5, m))
    f0, f1, f2 = fder(a, c)
    e = np.exp(-np.abs(c) ** 2 / 2)
    cb = np.conj(c)
    g0, g1, g2 = f0 * e, (f1 - cb * f0) * e, (f2 - 2 * cb * f1 + cb ** 2 * f0) * e
    lhs = H_of(f0, f1, f2, c)
    rhs = np.exp(2 * np.abs(c) ** 2) * H_of(g0, g1, g2, np.zeros(m, complex))
    print("2. max relative error of the translation formula for H:", np.max(np.abs(lhs - rhs) / (np.abs(lhs) + 1e-300)))


def check3(m=6000, ds=0.004, nmax=6000):
    a = coeffs(m)
    z = np.zeros(m, complex)
    tau = np.zeros(m)
    length = np.zeros(m)
    alive = np.ones(m, bool)
    for _ in range(nmax):
        idx = np.nonzero(alive)[0]
        if idx.size == 0:
            break
        aa = a[idx]
        zz = z[idx]

        def rhs(w):
            f0, f1, _ = fder(aa, w)
            v = -(np.conj(f1 / f0) - w)
            s = np.abs(v)
            wt = 1 / np.sqrt(1 + s ** 2)
            return v * wt, wt, s * wt

        k1, t1, l1 = rhs(zz)
        # step shorter near a zero, where 1/|grad U| is about the distance to the zero
        h = np.minimum(ds, 0.2 * t1)
        k2, t2, l2 = rhs(zz + 0.5 * h * k1)
        k3, t3, l3 = rhs(zz + 0.5 * h * k2)
        k4, t4, l4 = rhs(zz + h * k3)
        z[idx] = zz + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        tau[idx] += h * (t1 + 2 * t2 + 2 * t3 + t4) / 6
        length[idx] += h * (l1 + 2 * l2 + 2 * l3 + l4) / 6
        done = (t1 < 3e-3) | (np.abs(z[idx]) > 6.5)
        alive[idx[done]] = False
    print("3. trajectories:", m, " not finished:", int(alive.sum()))
    for t in (0.1, 0.25, 0.5, 1.0, 1.5, 2.0):
        p = np.mean(tau > t)
        print("   t = %.2f  P{tau>t} empirical %.4f +- %.4f   exp(-2t) = %.4f"
              % (t, p, np.sqrt(p * (1 - p) / m), np.exp(-2 * t)))
    print("   mean length %.3f, max length %.3f" % (length.mean(), length.max()))


def check4(ntest=12, rad=1.0, n=700):
    worst = 0.0
    x = np.linspace(-rad, rad, n)
    X, Y = np.meshgrid(x, x)
    Z = X + 1j * Y
    h = x[1] - x[0]
    for _ in range(ntest):
        a = coeffs(1)
        f0, f1, f2 = fder(a, Z.reshape(1, -1))
        H = H_of(f0, f1, f2, Z.reshape(1, -1)).reshape(n, n)
        Hy, Hx = np.gradient(H, h)
        gr = np.hypot(Hx, Hy)
        inside = np.abs(Z) <= rad
        d = 2 * h
        # length of {H=0} = area{|H| < d |grad H|}/(2d), approximately
        len_sigma = np.sum(inside & (np.abs(H) < d * gr)) * h * h / (2 * d)
        bound = len_sigma + 2 * np.pi * rad
        # longest arcs inside the disc, 60 starting points
        k = 60
        z = rad * np.sqrt(rng.uniform(0, 1, k)) * np.exp(2j * np.pi * rng.uniform(0, 1, k))
        aa = np.repeat(a, k, axis=0)
        best = 0.0
        for sign in (1.0,):
            w = z.copy()
            L = np.zeros(k)
            alive = np.ones(k, bool)
            for _ in range(4000):
                f0, f1, _ = fder(aa, w)
                v = -sign * (np.conj(f1 / f0) - w)
                s = np.abs(v)
                wt = 1 / np.sqrt(1 + s ** 2)
                hh = np.minimum(0.004, 0.2 * wt)
                step = v * wt * hh
                mid = w + 0.5 * step
                f0, f1, _ = fder(aa, mid)
                v = -sign * (np.conj(f1 / f0) - mid)
                wt2 = 1 / np.sqrt(1 + np.abs(v) ** 2)
                step = v * wt2 * hh
                alive &= (np.abs(w) <= rad) & (wt > 3e-3)
                if not alive.any():
                    break
                w = np.where(alive, w + step, w)
                L = np.where(alive, L + np.abs(step), L)
            best = max(best, L.max())
        worst = max(worst, best / bound)
    print("4. max over samples of (longest arc)/(bound of Lemma 2): %.3f (must be <= 1)" % worst)


check1()
check2()
check3()
check4()
