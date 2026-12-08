"""Independent numerical checks for paper audit 1 (boundary-doubling-cones).

Part A re-derives the constants of Proposition 4.3, Remark 4.4, Corollary 4.5
and Corollary 4.7.  Part B tests, for two nonconvex Lipschitz graph cones T in
R^3 and near-identity maps Theta = id + phi with Lip(phi) <= beta, whether
Theta(T) intersected with B(x1, sigma) is star-shaped with respect to
x1 = a*rho*e_3, sigma = 3.9*rho, and compares the smallest such a with
sup (F - w'.grad F)/rho, F the graph function of Theta(T).  Numerics only.
"""
import math

import numpy as np

LOG2 = math.log(2.0)


def kappa(a):
    return np.log((2 + a) / (1 - a)) / np.log((4 - a) / (2 + a))


def a_of_tau(t):
    return 8 * t / (1 + 2 * t)


def part_a():
    print("Part A: constants")
    tau = np.linspace(1e-9, 1 / 64, 2_000_001)[1:-1]
    ratio = (kappa(a_of_tau(tau)) - 1) / tau
    print(f"  sup_(0<tau<1/64) (kappa(a(tau))-1)/tau ~ {ratio.max():.4f} at tau ~ {tau[ratio.argmax()]:.6f}")
    t0 = 1e-8
    print(f"  (kappa(a(tau))-1)/tau at tau=1e-8: {(kappa(a_of_tau(t0)) - 1) / t0:.4f};  18/log2 = {18 / LOG2:.4f}")
    print(f"  (kappa(16 tau)-1)/tau at tau=1e-8: {(kappa(16 * t0) - 1) / t0:.4f};  36/log2 = {36 / LOG2:.4f}")
    a = np.linspace(0, 4 / 33, 1_000_001)[1:]
    print(f"  max (kappa(a)-1)/a on (0,4/33]: {((kappa(a) - 1) / a).max():.4f} (< 3.99: {((kappa(a) - 1) / a).max() < 3.99})")
    up = np.log((2 + a) / (1 - a)) <= LOG2 + 95 * a / 58
    lo = np.log((4 - a) / (2 + a)) >= LOG2 - 97 * a / 128
    print(f"  log((2+a)/(1-a)) <= log2 + 95a/58 on grid: {bool(up.all())}")
    print(f"  log((4-a)/(2+a)) >= log2 - 97a/128 on grid: {bool(lo.all())}")
    print(f"  log2 - (97/128)(4/33) = {LOG2 - 97 / 128 * 4 / 33:.6f} (>= 0.6012: {LOG2 - 97 / 128 * 4 / 33 >= 0.6012})")
    c = (95 / 58 + 97 / 128) / 0.6012
    print(f"  (95/58 + 97/128)/0.6012 = {c:.5f} (< 3.99: {c < 3.99});  8*3.99 = {8 * 3.99:.2f}")
    print(f"  a(1/64) = {a_of_tau(1 / 64):.6f}, 4/33 = {4 / 33:.6f}")
    print(f"  32/log2 = {32 / LOG2:.4f} (< 46.17: {32 / LOG2 < 46.17});  47*4/3 = {47 * 4 / 3:.4f} (< 63: {47 * 4 / 3 < 63})")
    tau = np.linspace(0, 1 / 64, 200_001)[1:-1]
    print(f"  kappa(a(tau)) <= 1 + 31.92 tau on (0,1/64): {bool((kappa(a_of_tau(tau)) <= 1 + 31.92 * tau).all())}")


L1 = 1.0


def g_cone1(yp):
    """Complement of the convex cone {y3 <= -|y'|}: nonconvex, Lipschitz constant 1."""
    return -L1 * np.linalg.norm(yp, axis=-1)


def g_cone2(yp):
    """|y'| * 0.5*cos(3 theta): neither convex nor concave, Lipschitz constant < 1.6."""
    r = np.linalg.norm(yp, axis=-1)
    th = np.arctan2(yp[..., 1], yp[..., 0])
    return r * 0.5 * np.cos(3 * th)


def make_phi(beta):
    """phi(0)=0 and Lip(phi) <= (sqrt2 + 1) beta / 2.5 < beta."""

    def phi(y):
        r = np.linalg.norm(y, axis=-1)
        lr = np.log(np.maximum(r, 1e-300))
        out = np.empty_like(y)
        out[..., 0] = r * np.cos(lr)
        out[..., 1] = r * np.sin(lr)
        out[..., 2] = np.sin(3 * y[..., 0]) / 3
        return (beta / 2.5) * out

    return phi


def in_theta_T(Y, g, phi):
    y = Y.copy()
    for _ in range(45):
        y = Y - phi(y)
    return y[..., 2] > g(y[..., :2])


def sup_q(g, phi, beta, sigma, rng, n=200_000):
    """sup and sup|.|/(beta|Y'|) of F - Y'.grad F at Y' = A(y'), over |A(y')| < sigma."""
    r = sigma * 1.05 * np.sqrt(rng.uniform(1e-6, 1, n))
    th = rng.uniform(0, 2 * np.pi, n)
    yp = np.stack([r * np.cos(th), r * np.sin(th)], axis=-1)

    def AB(z):
        y = np.concatenate([z, g(z)[..., None]], axis=-1)
        w = y + phi(y)
        return w[..., :2], w[..., 2]

    A, B = AB(yp)
    h = 1e-7 * np.maximum(np.linalg.norm(yp, axis=-1), 1e-3)[..., None]
    DA = np.empty(yp.shape + (2,))
    gB = np.empty(yp.shape)
    for k in range(2):
        e = np.zeros(2)
        e[k] = 1
        Ap, Bp = AB(yp + h * e)
        Am, Bm = AB(yp - h * e)
        DA[..., :, k] = (Ap - Am) / (2 * h)
        gB[..., k] = (Bp - Bm) / (2 * h[..., 0])
    v = np.linalg.solve(DA, A[..., None])[..., 0]
    q = B - np.sum(v * gB, axis=-1)
    keep = np.linalg.norm(A, axis=-1) < sigma
    q, nA = q[keep], np.linalg.norm(A[keep], axis=-1)
    return q.max(), (np.abs(q) / nA).max() / beta


def star_ok(a, rho, sigma, g, phi, rng, npts=3000, nseg=64):
    x1 = np.array([0.0, 0.0, a * rho])
    if not in_theta_T(x1[None, :], g, phi)[0]:
        return False
    v = rng.normal(size=(npts, 3))
    v /= np.linalg.norm(v, axis=1, keepdims=True)
    Y = x1 + v * sigma * rng.uniform(0, 1, (npts, 1)) ** (1 / 3)
    Y = Y[in_theta_T(Y, g, phi)]
    t = np.linspace(0, 1, nseg + 1)[1:-1]
    P = x1 + t[None, :, None] * (Y[:, None, :] - x1)
    return bool(in_theta_T(P.reshape(-1, 3), g, phi).all())


def part_b():
    print("Part B: star-shapedness of Theta(T) cap B(x1, sigma) about x1 = a rho e3, sigma = 3.9 rho")
    rng = np.random.default_rng(20261208)
    for name, g in (("T1 = {y3 > -|y'|}", g_cone1), ("T2 = {y3 > |y'| cos(3 theta)/2}", g_cone2)):
        print(f"  cone {name}")
        for beta in (0.0, 0.01, 0.03, 0.06):
            phi = make_phi(beta)
            for rho in (1.0, 1e-2):
                sigma = 3.9 * rho
                lo, hi = 0.0, 0.6
                for _ in range(12):
                    mid = 0.5 * (lo + hi)
                    if star_ok(mid, rho, sigma, g, phi, rng):
                        hi = mid
                    else:
                        lo = mid
                if beta > 0:
                    M, C = sup_q(g, phi, beta, sigma, rng)
                    extra = f"sup(F - w'.gradF)/rho = {M / rho:.4f}, sup|F - w'.gradF|/(beta|w'|) = {C:.3f}"
                else:
                    extra = "beta = 0: F = g and F - w'.gradF = 0"
                print(f"    beta={beta:<5} rho={rho:<6} smallest a found ~ {hi:.4f};  {extra}")


if __name__ == "__main__":
    part_a()
    part_b()
