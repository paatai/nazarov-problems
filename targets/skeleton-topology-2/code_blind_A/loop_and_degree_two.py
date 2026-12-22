"""Numerical check of the two explicit examples used for Theorems 3(b) and 4.

Loop saddle (reflection in the circle |z| = R, R^2 = n + 1/2): for ANY points z_1..z_n in |z| < R
   g(z) = (z - R) prod_j (z - z_j)(R^2 - conj(z_j) z)
leaves the circle invariant.  Used in the proof: rho = R - d, N = n+1, z_j = -rho exp(2 pi i j/N).
With z = -R e^{it}, U on the circle is, up to a constant,
   u(t) = log cos(t/2) - log(R^2+rho^2-2R rho cos t) + log(1+q^2-2q cos Nt),   q = (rho/R)^N.
Needed: u' < 0 on (0,pi) and u''(0)/R^2 < -2.

For the perturbation test in double precision another choice of the z_j is better (the orbits next
to the circle separate less): angles at the quantiles of the density 1 - kappa log(2 cos(t/2)).

Degree two:  g(z) = (z^2 - 1) exp((1/2+eps) z^2 + z^4), eps small.
"""
import numpy as np
from skeleton_tools import newton_critical, dedupe, split, trace


def du(t, n, d):
    R = np.sqrt(n + .5); rho = R - d; N = n + 1; q = (rho / R) ** N
    return (-.5 * np.tan(t / 2) - 2 * R * rho * np.sin(t) / (R * R + rho * rho - 2 * R * rho * np.cos(t))
            + 2 * N * q * np.sin(N * t) / (1 + q * q - 2 * q * np.cos(N * t)))


def ddu0(n, d):
    R = np.sqrt(n + .5); rho = R - d; N = n + 1; q = (rho / R) ** N
    return -.25 - 2 * R * rho / d ** 2 + 2 * N * N * q / (1 - q) ** 2


def zeros_equal(n, d):
    R = np.sqrt(n + .5)
    return R, -(R - d) * np.exp(2j * np.pi * np.arange(1, n + 1) / (n + 1))


def zeros_quantile(n, d, kap):
    R = np.sqrt(n + .5)
    tt = np.linspace(0, 2 * np.pi, 200001)
    x = tt - 2 * np.pi * (tt > np.pi)
    nu = 1 - kap * np.log(np.maximum(2 * abs(np.cos(x / 2)), 1e-12))
    F = np.concatenate([[0], np.cumsum((nu[1:] + nu[:-1]) / 2)])
    a = np.interp(np.arange(1, n + 1) / (n + 1), F / F[-1], tt)
    return R, -(R - d) * np.exp(1j * a)


def loopfun(R, zj, pert=None, dpert=None):
    zeros = np.concatenate([[R], zj, R * R / np.conj(zj)])

    def L(z):
        z = np.asarray(z, complex)
        r = (1 / (z[..., None] - zeros)).sum(-1)
        return r if pert is None else r + pert(z)

    def dL(z):
        z = np.asarray(z, complex)
        r = (-1 / (z[..., None] - zeros) ** 2).sum(-1)
        return r if pert is None else r + dpert(z)
    return L, dL, zeros


def circle_test(R, zj):
    """max |U_r| on the circle, min of -U_t/t on (0,pi), Hessian at s, number of zeros inside"""
    L, dL, zeros = loopfun(R, zj)
    t = np.linspace(0, np.pi, 40001)[1:-1]
    z = -R * np.exp(1j * t)
    g = np.conj(L(z)) - z
    Ur = (g * np.conj(z / R)).real
    Ut = (g * np.conj(1j * z)).real
    s = np.array([-R + 0j])
    return abs(Ur).max(), (-Ut / t).min(), abs(dL(s))[0], abs(L(s) - np.conj(s))[0], int((abs(zeros) < R * (1 - 1e-12)).sum())


if __name__ == "__main__":
    print("--- loop saddle: for which n does the explicit family work (scan over d)? ---")
    t = np.linspace(0, np.pi, 20001)[1:-1]
    fails = []
    for n in range(1, 400):
        ds = [d for d in np.linspace(.05, .99, 95) if d < np.sqrt(n + .5) and du(t, n, d).max() < 0 and ddu0(n, d) / (n + .5) < -2]
        if not ds:
            fails.append(n)
        elif n in (18, 20, 30, 50, 100, 200, 300):
            print("n = %3d works for d in [%.2f, %.2f]" % (n, min(ds), max(ds)))
    print("n <= 399 for which no d of the scan works:", fails)

    print("--- direct test on the circle |z| = R (no use of the formula for u) ---")
    for n, d in ((20, .7), (40, .6), (80, .6), (200, .6)):
        a = circle_test(*zeros_equal(n, d))
        print("equal angles n=%3d d=%.2f: max|U_r|=%.1e  min(-U_t/t)=%.4f  |L'(s)|=%.3f (saddle iff > 1)  |grad U(s)|=%.0e  zeros inside=%d" % ((n, d) + a))
    for n, d, k in ((40, .6, .6), (80, .55, .9)):
        a = circle_test(*zeros_quantile(n, d, k))
        print("quantiles    n=%3d d=%.2f: max|U_r|=%.1e  min(-U_t/t)=%.4f  |L'(s)|=%.3f (saddle iff > 1)  |grad U(s)|=%.0e  zeros inside=%d" % ((n, d) + a))

    print("--- persistence: f = g exp(eta p), p random polynomial, |p| <= 1 on |z| <= R+1, n = 80, quantile angles ---")
    rng = np.random.default_rng(3)
    R, zj = zeros_quantile(80, .55, .9)
    for eta in (0., 1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3):
        co = rng.normal(size=8) + 1j * rng.normal(size=8)
        P = np.polynomial.Polynomial(co / (R + 1) ** np.arange(8) / abs(co).sum())
        dP, ddP = P.deriv(), P.deriv(2)
        L, dL, zeros = loopfun(R, zj, (lambda z: eta * dP(z)) if eta else None, lambda z: eta * ddP(z))
        s = newton_critical(L, dL, np.array([-R]))
        mx, sd, e = split(dL, s)
        path = np.array([sd[0] + 1e-3 * e[0], sd[0] - 1e-3 * e[0]])
        P1, P2, end = [sd[0]], [sd[0]], np.array([-1, -1])
        for _ in range(20000):
            P1.append(path[0]); P2.append(path[1])
            if (end >= 0).all():
                break
            end, path = trace(L, path, +1, zeros=zeros, h=.005, nmax=10)
        same = end[0] == end[1]
        msg = ""
        if same and end[0] >= 0:
            loop = np.array(P1 + [zeros[end[0]]] + P2[::-1])
            w = [int(round(np.diff(np.unwrap(np.angle(loop - p))).sum() / (2 * np.pi))) for k, p in enumerate(zeros) if k != end[0]]
            msg = f"loop saddle, end zero {zeros[end[0]]:.3f}, zeros enclosed: {sum(abs(np.array(w)))}"
        print(f"eta={eta:7.0e}: |L'(s)|={abs(dL(sd))[0]:.3f}, separatrices end at zeros {end} {msg}")

    print("--- degree two: g = (z^2-1) exp((1/2+eps) z^2 + z^4), perturbed by exp(eta p) ---")
    for eps, eta in ((.1, 0), (.01, 0), (.003, 0), (.01, 1e-5), (.01, 1e-4), (.003, 1e-5)):
        co = rng.normal(size=6) + 1j * rng.normal(size=6)
        P = np.polynomial.Polynomial(co / 1.5 ** np.arange(6) / abs(co).sum())
        dP, ddP = P.deriv(), P.deriv(2)
        zeros = np.array([1., -1.], complex)
        L = lambda z: 2 * z / (z * z - 1) + (1 + 2 * eps) * z + 4 * z ** 3 + eta * dP(z)
        dL = lambda z: -2 * (z * z + 1) / (z * z - 1) ** 2 + 1 + 2 * eps + 12 * z * z + eta * ddP(z)
        g = np.linspace(-1.2, 1.2, 49)
        X, Y = np.meshgrid(g, g)
        cr = dedupe(newton_critical(L, dL, (X + 1j * Y).ravel() + .003))
        cr = cr[abs(cr) < 1.6]
        mx, sd, e = split(dL, cr)
        k0 = abs(mx).argmin()
        asc = np.concatenate([sd + 1e-3 * 1j * e, sd - 1e-3 * 1j * e])
        tg, _ = trace(L, asc, -1, maxima=mx, h=.002, nmax=8000, rout=3, rm=.01)
        deg = int((tg == k0).sum())
        y0 = np.sqrt((-(1 - eps) + np.sqrt((1 - eps) ** 2 + 8 * eps)) / 4)
        th = 2 * np.pi * (np.arange(720) + .5) / 720
        tz, _ = trace(L, mx[k0] + 5e-3 * np.exp(1j * th), +1, zeros=zeros, h=.005, nmax=8000, rout=3)
        near = np.round(sd[np.argsort(abs(sd - mx[k0]))][:2], 4)
        print(f"eps={eps} eta={eta:.0e}: maximum {mx[k0]:.4f}, two nearest saddles {near} (formula +-{y0:.4f}i), degree of m = {deg}; "
              f"of 720 trajectories from m {np.sum(tz == 0)} end at +1, {np.sum(tz == 1)} at -1, {np.sum(tz < 0)} elsewhere")
    print("(for eps = 0.1 four more saddles are joined to m: eps has to be small, as in the proof)")
