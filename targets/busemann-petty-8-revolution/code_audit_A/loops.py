# Curated by Paata Ivanisvili
"""Independent numerical attack on the strict monotonicity behind Theorems 1, 2 and 5 (evidence only).

A body of revolution Q in R^n is given by its meridian curvature radius r(phi) = h+h'' >= 0 on (0,pi/2), a random STEP function (so h is only
C^{1,1}; zeros of r = corners of the meridian are allowed on short intervals), or by a smooth trigonometric h.  Then
    x(phi) = int_0^phi r cos,  z(phi) = int_phi^{pi/2} r sin,  g = x/(z tan phi)   (g is constant iff Q is an ellipsoid of revolution).
One turn of the loop, for each of the three problems:
    P8:  S_{Q'} = a^{n+1} sigma      =>  p'^{n-1} = (n-1) int_0^1 F(s sin phi) s^{n-2} ds,  z'/cos phi = mean over 0<c<cos phi of f p'^{-(n-2)}
    P5:  h' = 1/a                     (formal support function)
    PI:  Q' = Pi Q, formulas (8.3) of the report with the exact law of <omega,e_1> on S^{n-2}
Claims tested:  P8, P5: [min g', max g'] inside [min g, max g];   PI: [min g', max g'] inside [1/max g, 1/min g].  For P8 the inclusion is strict
unless g is constant.  For P5 and PI ONE turn is not strict at the pole: g'(0) = g(pi/2) for P5 and g'(0) = 1/g(pi/2) for PI (exact identities,
checked below); strictness needs a second use of the equation, as in the proofs.
"""
import sys
import numpy as np
from scipy.special import betainc, gamma

rng = np.random.default_rng(20261221)
N = 6000                                   # grid in phi (midpoints)
d = np.pi / 2 / N
phm = (np.arange(N) + 0.5) * d             # midpoints
ph = np.arange(N + 1) * d                  # nodes


def body(kind):
    """returns r at midpoints"""
    if kind == "step":
        m = rng.integers(2, 9)
        br = np.sort(rng.uniform(0, np.pi / 2, m - 1))
        val = np.exp(rng.normal(size=m) * rng.uniform(0.1, 1.2))
        if m > 2 and rng.uniform() < 0.3:
            val[rng.integers(1, m - 1)] = 0.0   # a corner of the meridian (not at the pole or the equator, where g would be 0 or infinite)
        return val[np.searchsorted(br, phm)]
    J = rng.integers(1, 7)
    while True:
        c = rng.normal(size=J) * 10 ** rng.uniform(-1.5, 0) / (1 + np.arange(1, J + 1) ** 2)
        k = 2 * np.arange(1, J + 1)
        r = 1 + ((1 - k ** 2) * c) @ np.cos(np.outer(k, phm))
        if r.min() > 0.01:
            return r


def profile(r):
    x = np.concatenate([[0], np.cumsum(r * np.cos(phm)) * d])
    zz = np.concatenate([[0], np.cumsum((r * np.sin(phm))[::-1]) * d])[::-1]
    return x, zz


def ghat(x, z):
    """g at interior nodes, away from the last few nodes at both ends (discretization)"""
    i = np.arange(8, N - 7)
    return x[i] / (z[i] * np.tan(ph[i]))


def section(x, z, n, y):
    """a and A'(y)/y-type integral: returns A(y), A'(y) for y = sin(phi)"""
    rho = np.hypot(x, z)
    t = z / rho                             # cos beta, decreasing in phi
    M = 1500
    u = (np.arange(M) + 0.5) * np.pi / 2 / M
    w = np.cos(u) ** (n - 3)
    w = w / w.sum()
    s = np.sin(u)
    T, PHI, RHO = t[::-1], ph[::-1], rho[::-1]
    arg = np.outer(y, s)
    rr = np.interp(arg, T, RHO)
    be = np.arccos(np.clip(arg, 0, 1))
    pp = np.interp(arg, T, PHI)
    P = rr ** (n - 1)
    dP = (n - 1) * P * np.tan(pp - be) / np.sin(be)
    return P @ w, (dP * s) @ w


def loop8(x, z, n):
    sub = np.linspace(0, N, 601).astype(int)
    A, _ = section(x, z, n, np.sin(ph[sub]))
    f = np.interp(ph, ph[sub], A) ** (n + 1)
    fm = (f[1:] + f[:-1]) / 2
    s1 = np.sin(ph)
    X = np.concatenate([[0], np.cumsum(fm * (s1[1:] ** (n - 1) - s1[:-1] ** (n - 1)))]) ** (1 / (n - 1))   # x'^{n-1}, exact for step f
    p = np.concatenate([[f[0] ** (1 / (n - 1))], X[1:] / s1[1:]])
    q = f * p ** (-(n - 2.0))
    qm = (q[1:] + q[:-1]) / 2
    c1 = np.cos(ph)
    Z = np.concatenate([[0], np.cumsum((qm * (c1[:-1] - c1[1:]))[::-1])])[::-1]
    return X, Z


def loop5(x, z, n):
    sub = np.arange(8, N - 7, 10)
    y = np.sin(ph[sub])
    A, dA = section(x, z, n, y)
    return (1 - (1 - y * y) * dA / (y * A)) / (1 + y * dA / A)


def loopPi(r, x, z, n):
    """(8.3): for alpha < pi/2-phi the whole parallel contributes to z' and nothing to x'; for alpha > pi/2-phi the kink at the left end is
    removed by alpha = pi/2-phi+phi u^2."""
    xm = (x[1:] + x[:-1]) / 2
    dens = xm ** (n - 2) * r                   # law of the angle alpha, up to a constant
    cum = np.concatenate([[0], np.cumsum(np.cos(phm) * dens) * d])
    sub = np.arange(8, N - 7, 10)
    f = ph[sub]
    u = (np.arange(1500) + 0.5) / 1500
    al = np.pi / 2 - f[:, None] + f[:, None] * u ** 2
    jac = 2 * u * f[:, None] / 1500
    j = np.minimum((al / d).astype(int), N - 1)
    D = np.interp(al, ph, x) ** (n - 2) * r[j]
    cc = np.minimum(1, 1 / (np.tan(f)[:, None] * np.tan(al)))
    cn = gamma((n - 1) / 2) / (np.sqrt(np.pi) * gamma((n - 2) / 2)) * 2      # density of |omega_1| is cn (1-r^2)^{(n-4)/2}
    E = cn * (1 - cc ** 2) ** ((n - 2) / 2) / (n - 2)
    Pr = betainc(0.5, (n - 2) / 2, cc ** 2)
    X = (E * np.sin(al) * D * jac).sum(1)
    Z = cum[N - sub] + (Pr * np.cos(al) * D * jac).sum(1)
    return X / (Z * np.tan(f))


def main(cnt):
    # sanity: ellipsoid of revolution with axes 1.7, 0.6
    a_, b_ = 1.7, 0.6
    r = a_ ** 2 * b_ ** 2 / (a_ ** 2 * np.sin(phm) ** 2 + b_ ** 2 * np.cos(phm) ** 2) ** 1.5
    x, z = profile(r)
    for n in (3, 5):
        g = ghat(x, z)
        g8 = ghat(*loop8(x, z, n)); g5 = loop5(x, z, n); gp = loopPi(r, x, z, n)
        print("ellipsoid n=%d: g=%.6f (exact %.6f), spread(log) of g %.1e, P8 %.1e, P5 %.1e, Pi %.1e; product g_Pi*g-1 %.1e" % (
            n, g.mean(), a_ ** 2 / b_ ** 2, np.ptp(np.log(g)), np.ptp(np.log(g8)), np.ptp(np.log(g5)), np.ptp(np.log(gp)), (gp * a_ ** 2 / b_ ** 2 - 1).max()), flush=True)
    for n in (3, 4, 5, 6, 8, 11):
        res = {k: [0, -9.0, -9.0, 0.0, 0.0] for k in ("P8", "P5", "PI")}
        for i in range(cnt):
            smooth = i % 2 == 0
            r = body("smooth" if smooth else "step")
            x, z = profile(r)
            g = np.log(ghat(x, z))
            L = np.ptp(g)
            if L < 0.02:
                continue
            allphi = ph[np.arange(8, N - 7)]
            for key, lg in (("P8", np.log(ghat(*loop8(x, z, n)))), ("P5", np.log(loop5(x, z, n))), ("PI", -np.log(loopPi(r, x, z, n)))):
                pp = allphi if key == "P8" else allphi[::10][: len(lg)]
                e = np.maximum(lg - g.max(), g.min() - lg) / L
                res[key][0] += e.max() > 1e-3
                res[key][1] = max(res[key][1], e.max())
                res[key][2] = max(res[key][2], e[pp > 0.35].max())
                res[key][3] = max(res[key][3], np.ptp(lg) / L)
                if smooth:
                    res[key][4] = max(res[key][4], abs(lg[0] - g[-1]) / L)
        print("n=%2d, %d bodies: " % (n, cnt) + " | ".join("%s: violations %d, max excess/L %.5f, same for phi>0.35 %.4f, max ratio of lengths %.3f, |log g'(pole)-log g(equator)|/L %.4f" % (k, *v) for k, v in res.items()), flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 60)
