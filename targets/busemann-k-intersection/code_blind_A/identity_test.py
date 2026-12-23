"""Numerical check of the multilinear identity
   int_{S^{n-1}} prod_i M_{z_i} h_i dsigma = (2 pi)^n int_{S^{n-1}} h_l (H_1 * ... * H_{l-1}) dsigma ,  sum z_i = n,
H_i(x) = h_i(x/|x|)|x|^{-(n-z_i)}, M_z = Fourier transform of the homogeneous extension, restricted to the sphere.
(a) n = 2, l = 3, real and complex z_i, tensor quadrature;  (b) n = 3, 6 with integer k_i, Monte Carlo.
Curated by Paata Ivanisvili.  Evidence only."""
import sys
import numpy as np
from scipy.special import gamma, loggamma, eval_gegenbauer, beta as Beta


def cg(z):
    return np.exp(loggamma(z))


def mj(n, z, j):
    return (-1) ** (j // 2) * np.pi ** (n / 2) * 2 ** z * cg((j + z) / 2) / cg((j + n - z) / 2)


# ---------- (b) Monte Carlo ----------
def G(n, j, t):
    return eval_gegenbauer(j, n / 2 - 1, t) / eval_gegenbauer(j, n / 2 - 1, 1.0)


def mc(n, ks, coeffs, axes, M=2_400_000, seed=0):
    rng = np.random.default_rng(seed)
    area = 2 * np.pi ** (n / 2) / gamma(n / 2)

    def h(i, u):
        t = u @ axes[i]
        return sum(c * G(n, 2 * j, t) for j, c in enumerate(coeffs[i]))

    def Mh(i, u):
        t = u @ axes[i]
        return sum(c * mj(n, ks[i], 2 * j).real * G(n, 2 * j, t) for j, c in enumerate(coeffs[i]))
    L, R = [], []
    k1, k2, k3 = ks
    for _ in range(8):
        m = M // 8
        w = rng.normal(size=(m, n)); w /= np.linalg.norm(w, axis=1)[:, None]
        L.append(np.mean(Mh(0, w) * Mh(1, w) * Mh(2, w)))
        # proposal: |x| ~ beta prime (k1,k3) around 0, or |w-x| ~ beta prime (k2,k3) around w
        flip = rng.random(m) < 0.5
        r = np.where(flip, *[(lambda B: B / (1 - B))(rng.beta(a, k3, size=m)) for a in (k2, k1)])
        d = rng.normal(size=(m, n)); d /= np.linalg.norm(d, axis=1)[:, None]
        x = r[:, None] * d
        x[flip] = w[flip] - x[flip]
        y = w - x
        rx = np.linalg.norm(x, axis=1); ry = np.linalg.norm(y, axis=1)
        q = lambda t, a: t ** (a - n) * (1 + t) ** (-(a + k3)) / (area * Beta(a, k3))
        dens = 0.5 * q(rx, k1) + 0.5 * q(ry, k2)
        val = h(2, w) * h(0, x / rx[:, None]) * h(1, y / ry[:, None]) * rx ** (k1 - n) * ry ** (k2 - n) / dens
        R.append((2 * np.pi) ** n * np.mean(val))
    L, R = np.array(L), np.array(R)
    return L.mean(), L.std() / 7 ** 0.5, R.mean(), R.std() / 7 ** 0.5


print("(b) Monte Carlo: LHS and RHS of the identity")
for n, ks in ((3, (1, 1, 1)), (6, (2, 2, 2)), (6, (1, 2, 3)), (5, (1, 2, 2))):
    rng = np.random.default_rng(5)
    axes = [v / np.linalg.norm(v) for v in rng.normal(size=(3, n))]
    axes[1] = axes[0] + 0.4 * axes[1]; axes[1] /= np.linalg.norm(axes[1])
    axes[2] = axes[0] - 0.3 * axes[2]; axes[2] /= np.linalg.norm(axes[2])
    co = [[1.0, 1.2, 0.8], [1.0, -0.9, 0.7], [1.0, 1.5, -0.6]]
    one = [[1.0], [1.0], [1.0]]
    print(n, ks, "LHS %.5g +- %.1g   RHS %.5g +- %.1g" % mc(n, ks, co, axes), "| h=1: LHS %.5g +- %.1g   RHS %.5g +- %.1g" % mc(n, ks, one, axes, M=400000))
    sys.stdout.flush()


# ---------- (a) n = 2 ----------
def gl(a, b, m):
    x, w = np.polynomial.legendre.leggauss(m)
    return 0.5 * (b - a) * x + 0.5 * (a + b), 0.5 * (b - a) * w


def composite(points, m):
    X, W = zip(*[gl(a, b, m) for a, b in zip(points[:-1], points[1:])])
    return np.concatenate(X), np.concatenate(W)


def h2(c, d, phi):
    return sum(c[i] * np.cos(2 * i * phi) + d[i] * np.sin(2 * i * phi) for i in range(len(c)))


def Mh2(z, c, d, phi):
    return sum(mj(2, z, 2 * i) * (c[i] * np.cos(2 * i * phi) + d[i] * np.sin(2 * i * phi)) for i in range(len(c)))


# half-plane {x.w < 1/2}: polar angle p relative to w; radial variable r = exp(s)
gr = 10.0 ** (-np.arange(0, 12.0))
pin = np.concatenate([-np.pi / 2 + gr[::-1] * 0.9, np.linspace(-0.6, 0.6, 5), np.pi / 2 - gr * 0.9])
pout = np.concatenate([np.pi / 2 + gr[::-1] * 0.9, [np.pi], 3 * np.pi / 2 - gr * 0.9])
S0, W0 = composite(np.concatenate([np.linspace(-45, -6, 9), np.linspace(-6, 0, 9)[1:]]), 12)   # s in (-45,0)


def half(w0, za, ha, zb, hb):
    tot = 0
    # inner directions: r from 0 to R(p) = 1/(2 cos p)
    ph, wph = composite(np.unique(pin), 10)
    R = 1 / (2 * np.cos(ph))
    for (P, WP, seg) in ((ph, wph, "in"), (*composite(np.unique(pout), 10), "out")):
        if seg == "in":
            # s = log R + S for S<0, but resolve the region near r ~ 1 separately when R is large
            lR = np.log(1 / (2 * np.cos(P)))
            s1 = np.minimum(lR, 0.7)[:, None] + S0[None, :]
            w1 = np.broadcast_to(W0, s1.shape)
            xg, wg = np.polynomial.legendre.leggauss(12)
            # [min(lR,.7), lR] split in 12 pieces
            a = np.minimum(lR, 0.7); Lh = (lR - a) / 12
            s2 = np.concatenate([a[:, None] + Lh[:, None] * (i + 0.5 * (xg + 1))[None, :] for i in range(12)], axis=1)
            w2 = np.concatenate([Lh[:, None] * 0.5 * wg[None, :] for i in range(12)], axis=1)
            s = np.concatenate([s1, s2], axis=1); w = np.concatenate([w1, w2], axis=1)
        else:
            sp, wp = composite(np.concatenate([np.linspace(-45, -6, 9), np.linspace(-6, 6, 17)[1:], np.linspace(6, 45, 9)[1:]]), 12)
            s = np.broadcast_to(sp, (len(P), len(sp))); w = np.broadcast_to(wp, s.shape)
        r = np.exp(s); A = P[:, None] + w0
        U = np.cos(w0) - r * np.cos(A); V = np.sin(w0) - r * np.sin(A)
        val = np.exp(za * s) * ha(A) * np.exp((zb - 2) * 0.5 * np.log(U * U + V * V)) * hb(np.arctan2(V, U))
        tot = tot + WP @ np.sum(w * val, axis=1)
    return tot


def test_n2(zs, seed):
    rng = np.random.default_rng(seed)
    cs = [np.concatenate([[1.0], rng.normal(size=2) * 0.5]) for _ in range(3)]
    ds = [np.concatenate([[0.0], rng.normal(size=2) * 0.5]) for _ in range(3)]
    m = 16
    ph = 2 * np.pi * np.arange(m) / m
    lhs = np.mean(np.prod([Mh2(z, c, d, ph) for z, c, d in zip(zs, cs, ds)], axis=0))
    f = [lambda p, c=c, d=d: h2(c, d, p) for c, d in zip(cs, ds)]
    m2 = 8
    rhs = 0
    for a in np.pi * np.arange(m2) / m2:
        rhs = rhs + f[2](a) * (half(a, zs[0], f[0], zs[1], f[1]) + half(a, zs[1], f[1], zs[0], f[0])) / m2
    return lhs, rhs * (2 * np.pi) ** 2


print("(a) n=2, quadrature")
for zs, seed in (((2 / 3, 2 / 3, 2 / 3), 1), ((0.5, 0.7, 0.8), 2), ((2 / 3 + 0.3j, 2 / 3 - 0.5j, 2 / 3 + 0.2j), 3)):
    a, b = test_n2(zs, seed)
    print(zs, np.round(a, 8), np.round(b, 8), "rel diff %.1e" % (abs(a - b) / abs(a)))
    sys.stdout.flush()
