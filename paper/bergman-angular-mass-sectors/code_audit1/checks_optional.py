# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bergman-angular-mass-sectors: floating point checks of the OPTIONAL additions (evidence only).
# One process.
import numpy as np
from math import pi, log, exp, atan, asin, sqrt, cos

rng = np.random.default_rng(162)
x0, w0 = np.polynomial.legendre.leggauss(40)


def quad(f, edges):
    s = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        h = (b - a) / 2
        s += (w0 * f(h * x0 + (a + b) / 2)).sum() * h
    return s


print("== A2. half-plane, q = 2+beta: sector mass/total mass for F_s, divided by (s-alpha)^(1+beta), s -> alpha")
for p, beta in ((1.5, 0.0), (1.0, -0.5), (2.0, 1.0)):
    al = (2 + beta) / p
    out = []
    for h in (0.1, 0.03, 0.01, 0.003):
        s = al + h

        def inner(tau, lo):
            # integral of (tau cos(phi)-1)^beta over lo < phi < arccos(1/tau); v = V*(1-(1-y)^2)^(1/(1+beta))
            V = tau * np.cos(lo) - 1
            if V <= 0:
                return 0.0
            e = np.concatenate([[0], np.geomspace(1e-8, 1, 25)])
            k = 1 / (1 + beta)

            def g(y):
                U = 1 - (1 - y) ** 2
                v = V * U ** k
                dv = V * k * U ** (k - 1) * 2 * (1 - y)
                # tau sin(phi) = sqrt((tau-1-v)(tau+1+v)), without cancellation
                gap = tau * (1 - np.cos(lo)) - V * np.expm1(k * np.log1p(-(1 - y) ** 2))
                return v ** beta * dv / np.sqrt(gap * (tau + 1 + v))
            return quad(g, e)

        def dens(X, lo):
            # inner(tau, lo) is proportional to tau^beta for tau > exp(30) up to rounding
            Xm = min(X, 30.0)
            return exp((2 - s * p) * X + beta * (X - Xm)) * inner(exp(Xm), lo)

        L = 45 / (s * p - 2 - beta)
        ed = np.concatenate([[0], np.geomspace(1e-6, 1, 14), np.linspace(1, 12, 23)[1:], np.geomspace(12, L, 30)[1:]])
        lo = al * pi / (2 * s)
        tot = 2 * quad(lambda X: np.array([dens(a, 0.0) for a in X]), ed)
        sec = 2 * quad(lambda X: np.array([dens(a, lo) for a in X]), ed)
        out.append(sec / tot / h ** (1 + beta))
    print("   p=%.1f beta=%.1f alpha=%.4f:" % (p, beta, al), " ".join("%.4f" % o for o in out))

print("== B, constants in Lemma 7.3")
print("   1-(2/pi)arcsin(4/5) = %.4f > 2/5" % (1 - 2 / pi * asin(0.8)))
for eta in (1e-3, 1e-2, 0.1):
    mu = pi / (2 * (pi / 2 - atan(eta)))
    print("   eta=%.3f mu=%.5f <= 1+eta: %s" % (eta, mu, mu <= 1 + eta))
r1, r2, tn = (1 - 0.01) / 2, sqrt(1 / 64 + 1 / 4), 0.125 / ((1 - 0.01) / 2)
print("   |xi-p|/s in [%.4f, %.4f], |tan psi| <= %.4f, 1-(rho/(3s/4))^2 >= %.3f, cos(mu psi) >= %.3f" % (r1, r2, tn, 1 - (r2 / 0.75) ** 2, cos(1.1 * atan(tn))))

print("== B, Lemma 7.3(b): harmonic measure of J_b by walk on spheres, s=1, b_0=0, compared with g(xi)")


def wos(E, b, t, eta, n):
    """harmonic measure of J_b seen from xi = i/2"""
    E = np.array(E)
    z = np.full(n, 0.5j)
    alive = np.ones(n, bool)
    hit = 0
    kk = 1 / sqrt(1 + eta * eta)
    y = lambda u: t / 2 + eta * np.min(np.abs(u[:, None] - E[None, :]), axis=1)
    for _ in range(4000):
        idx = np.nonzero(alive)[0]
        if len(idx) == 0:
            break
        zz = z[idx]
        g = zz.imag - y(zz.real)
        d1 = g * kk            # distance to a graph with Lipschitz constant eta is >= g*kk
        d2 = 1 - np.abs(zz)
        d = np.minimum(d1, d2)
        stop = d < 2e-5 * t
        s1 = stop & (d1 <= d2)
        hit += (np.abs(zz[s1].real - b) < t / 8).sum()
        alive[idx[stop]] = False
        go = idx[~stop]
        z[go] = z[go] + d[~stop] * np.exp(2j * pi * rng.random(len(go)))
    return hit / n, sqrt(max(hit, 1)) / n


for eta, t, E, b in ((0.1, 0.01, [0.125], 0.125), (0.1, 0.01, [-0.125, 0.125], 0.125), (0.05, 0.01, [0.0], 0.0), (0.1, 0.003, [0.125], 0.125)):
    om, err = wos(E, b, t, eta, 400000)
    mu = pi / (2 * (pi / 2 - atan(eta)))
    p = b + 0.5j * t
    q = 0.5j - p
    rho, psi = abs(q), np.angle(q / 1j)
    gx = 0.4 * ((t / (16 * rho)) ** mu - (t * rho / (16 * 0.75 ** 2)) ** mu) * cos(mu * psi)
    print("   eta=%.2f t=%.3f E=%s b=%.3f: omega(J_b) = %.5f +- %.5f, lower bound g(xi) = %.5f, omega*(1/t)^(1+eta) = %.3f" % (eta, t, E, b, om, err, gx, om * t ** (-1 - eta)))
