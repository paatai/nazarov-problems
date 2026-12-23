"""Deterministic check of identity (A) for n = 3, k = (1,1,1) (Busemann case) and for real k = (k1,k2,k3), k1+k2+k3 = 3:
   int_{S^2} prod M_{k_i}h_i dsigma = (2 pi)^3 int_{S^2} h_3(w) (H_1*H_2)(w) dsigma(w).
The convolution is computed in prolate spheroidal coordinates with foci 0 and w: |x|=(mu+nu)/2, |w-x|=(mu-nu)/2,
dx = (mu^2-nu^2)/8 dmu dnu dphi.  h_i = combinations of P_0, P_2, P_4 about three different axes.
Curated by Paata Ivanisvili.  Evidence only."""
import numpy as np
from scipy.special import eval_legendre, gammaln

n = 3


def m(k, j):
    return (-1) ** (j // 2) * np.pi ** 1.5 * 2 ** k * np.exp(gammaln((j + k) / 2) - gammaln((j + 3 - k) / 2))


rng = np.random.default_rng(5)
axes = [v / np.linalg.norm(v) for v in rng.normal(size=(3, 3))]
axes[1] = axes[0] + 0.4 * axes[1]; axes[1] /= np.linalg.norm(axes[1])
axes[2] = axes[0] - 0.3 * axes[2]; axes[2] /= np.linalg.norm(axes[2])
co = [[1.0, 1.2, 0.8], [1.0, -0.9, 0.7], [1.0, 1.5, -0.6]]


def h(i, u):
    t = u @ axes[i]
    return sum(c * eval_legendre(2 * j, t) for j, c in enumerate(co[i]))


def Mh(i, u, k):
    t = u @ axes[i]
    return sum(c * m(k, 2 * j) * eval_legendre(2 * j, t) for j, c in enumerate(co[i]))


def comp(br, q):
    xg, wg = np.polynomial.legendre.leggauss(q)
    X = np.concatenate([0.5 * (b - a) * xg + 0.5 * (a + b) for a, b in zip(br[:-1], br[1:])])
    W = np.concatenate([0.5 * (b - a) * wg for a, b in zip(br[:-1], br[1:])])
    return X, W


def run(ks, nt=14, nphi=16, q=6):
    k1, k2, k3 = ks
    ct, wt = np.polynomial.legendre.leggauss(nt)
    ang = np.pi * np.arange(nt) / nt                     # integrand is even: half circle in azimuth is enough
    C, A = np.meshgrid(ct, 2 * ang, indexing="ij")
    S = np.sqrt(1 - C ** 2)
    om = np.stack([S * np.cos(A), S * np.sin(A), C], -1).reshape(-1, 3)
    wom = (np.outer(wt, np.ones(nt)) / (2 * nt)).ravel()
    lhs = wom @ (Mh(0, om, k1) * Mh(1, om, k2) * Mh(2, om, k3))
    # t = exp(-a) = 1-|nu|, mu-1 = t e^b
    a, wa = comp(np.array([0, 0.35, 0.8, 1.5, 2.5, 4, 6, 9, 14, 22, 36.0]), q)
    b, wb = comp(np.array([-36, -22, -14, -9, -6, -4, -2.5, -1.2, 0, 1.2, 2.5, 4, 6, 9, 14, 22, 36, 60, 90.0]), q)
    AA, BB = np.meshgrid(a, b, indexing="ij")
    W2 = np.outer(wa, wb)
    t, v = np.exp(-AA), np.exp(BB)
    s = t * v
    mu = 1 + s
    phi = 2 * np.pi * (np.arange(nphi) + 0.5) / nphi
    rhs = 0
    for w, ww in zip(om, wom):
        e = np.eye(3)[np.argmin(np.abs(w))]
        e1 = e - (e @ w) * w; e1 /= np.linalg.norm(e1); e2 = np.cross(w, e1)
        tot = 0
        for sg in (1, -1):
            nu = sg * (1 - t)
            rx, ry = (mu + nu) / 2, (mu - nu) / 2
            if sg == 1:
                ry = (s + t) / 2
            else:
                rx = (s + t) / 2
            varrho = 0.5 * np.sqrt(s * (2 + s) * t * (2 - t))
            # axial coordinates of x (from 0) and of w-x, computed without cancellation
            ax = 0.5 * (1 + mu * nu) if sg == 1 else 0.5 * (t - s + s * t)
            ay = 0.5 * (1 - mu * nu) if sg == -1 else 0.5 * (t - s + s * t)
            jac = rx * ry / 2 * t * s                    # dmu dnu = ds dt, dt = t da, ds = s db ; dx = rx ry /2 ds dt dphi
            base = W2 * jac * rx ** (k1 - 3) * ry ** (k2 - 3)
            for p in phi:
                d = np.cos(p) * e1 + np.sin(p) * e2
                ux = (ax[..., None] * w + varrho[..., None] * d) / rx[..., None]
                uy = (ay[..., None] * w - varrho[..., None] * d) / ry[..., None]
                tot += np.sum(base * h(0, ux) * h(1, uy)) * 2 * np.pi / nphi
        rhs += ww * h(2, w[None])[0] * tot
    return lhs, (2 * np.pi) ** 3 * rhs


for ks in ((1, 1, 1), (0.8, 1.3, 0.9)):
    L, R = run(ks)
    print("n=3, k =", ks, " LHS %.8f  RHS %.8f  rel diff %.1e" % (L, R, abs(L - R) / abs(L)), flush=True)
