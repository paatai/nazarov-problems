# Curated by Paata Ivanisvili
# Paper audit 1 of paper/bergman-angular-mass-sectors: independent floating point checks (evidence only).
# One process.
import numpy as np
from math import pi, sqrt, log, exp, cos, sin

rng = np.random.default_rng(62)
GL = {}


def gl(n):
    if n not in GL:
        GL[n] = np.polynomial.legendre.leggauss(n)
    return GL[n]


def quad(f, a, b, n=40, pieces=1):
    x, w = gl(n)
    e = np.linspace(a, b, pieces + 1)
    s = 0.0
    for i in range(pieces):
        h = (e[i + 1] - e[i]) / 2
        s = s + (w * f(h * x + (e[i + 1] + e[i]) / 2)).sum() * h
    return s


print("== 1. Lemma 3.1 (affine averaging), h = |F|^p with F(w) = f(e^{iw})")
f = lambda z: (1 - 0.93 * z) ** (-1.7) - 1.2 + 0.4j * z ** 3
F = lambda w: f(np.exp(1j * w))
for p, beta, w, y0 in ((1.0, 0.0, 0.7 + 2.3j, 0.4), (0.6, -0.5, -1.9 + 0.35j, 0.9), (2.2, 1.3, 5.0 + 0.9j, 1.0)):
    X = 2 * pi * np.arange(512) / 512
    inner = lambda y, W: np.array([np.mean(np.abs(F(X + yy * W)) ** p) * 2 * pi for yy in y])
    # substitution y = Y^(1/(1+beta)) removes the weight
    lhs = quad(lambda Y: inner(Y ** (1 / (1 + beta)), w), 0, y0 ** (1 + beta), 40, 4) / (1 + beta)
    v = w.imag
    rhs = v ** (-1 - beta) * quad(lambda Y: inner(Y ** (1 / (1 + beta)), 1j), 0, (y0 * v) ** (1 + beta), 40, 4) / (1 + beta)
    print("   p=%.1f beta=%.1f w=%s: %.10f  %.10f" % (p, beta, w, lhs, rhs))

print("== 2. Lemma 2.1: r-uniformity of the exponent -(1+beta)+sigma for one-point measures")
for p, beta, eps in ((1.0, 0.0, 0.3), (1.0, 0.0, 1.5), (0.5, -0.5, 1.0), (2.0, 1.5, 0.9)):
    al = 2 - 2 * eps / pi
    q = al * p
    s = q if q > 1 else 1 + 0.5 * min(1.0, (1 + beta) / max(q, 1e-9))
    sig = 1 + beta - q * (1 - 1 / s)
    out = []
    for k in (1, 4, 16, 64, 256):
        d = 2.0 ** (-k)  # d = 1 - a
        g = lambda th: ((4 * (1 - d) * np.cos(th / 2) ** 2 + d * d) / (d * d + 4 * (1 - d) * np.sin(th / 2) ** 2)) ** (q / 2)
        edges = [0] + [2.0 ** (-j) for j in range(k + 6, -2, -1)] + [pi]
        val = 2 * sum(quad(g, edges[i], edges[i + 1], 30) for i in range(len(edges) - 1)) / (2 * pi)
        out.append(val * d ** (1 + beta - sig))
    print("   p=%.1f beta=%.1f eps=%.1f q=%.3f sigma=%.3f:" % (p, beta, eps, q, sig), " ".join("%.4f" % o for o in out))

print("== 3. implication (5.1) and identity (5.2), random points")
bad = tot = 0
for _ in range(400):
    eps = rng.uniform(0.02, 3.1)
    al = 2 - 2 * eps / pi
    r = 1 - 10 ** rng.uniform(-6, -0.4)
    t = 10 ** rng.uniform(-5, 0, 4000)
    ph = (pi / 2 - 10 ** rng.uniform(-9, 0.19, 4000)) * rng.choice([-1, 1], 4000)
    z = (1 - t * np.exp(1j * ph)) / r
    ok = (np.abs(z) < 1) & (t ** (-al) >= 2)
    fr = 1 - (1 - r * z) ** (-al)
    sec = ok & (np.abs(np.angle(fr)) < eps)
    tot += sec.sum()
    bad += (sec & ~(np.abs(ph) > pi / 2 - pi / al * t ** al - 1e-12)).sum()
    Y = 2 * t * np.cos(ph) - t ** 2 - (1 - r * r)
    assert np.allclose((r * r * (1 - np.abs(z) ** 2))[ok], Y[ok], rtol=1e-5, atol=1e-9)
print("   points of the sector: %d, violations of (5.1): %d" % (tot, bad))


def masses(p, beta, eps, delta, s=None):
    """m(f_r;D) and m(f_r;sector) for f_r = 1-(1-rz)^(-s), 1-r^2 = delta (s = alpha by default),
    polar coordinates zeta = 1-rz = t e^{i phi}; Y = 2t cos(phi)-t^2-delta is used as a variable near |phi|=pi/2"""
    al = s if s else 2 - 2 * eps / pi
    r = sqrt(1 - delta)
    x, w = gl(24)
    tmin = 1 - r
    L = np.concatenate([np.linspace(log(tmin), log(1 + r), int(6 * log((1 + r) / tmin)) + 8)])
    tot = sec = 0.0
    for i in range(len(L) - 1):
        h = (L[i + 1] - L[i]) / 2
        for xx, ww in zip(x, w):
            t = exp(h * xx + (L[i + 1] + L[i]) / 2)
            Ymax = 2 * t - t * t - delta
            if Ymax <= 0:
                continue
            # Y = Ymax * u^k resolves Y^beta at 0; graded in u
            ue = np.concatenate([[0.0], np.geomspace(1e-9, 1, 46)])
            uu = np.concatenate([(ue[j + 1] - ue[j]) / 2 * x + (ue[j + 1] + ue[j]) / 2 for j in range(len(ue) - 1)])
            wu = np.concatenate([(ue[j + 1] - ue[j]) / 2 * w for j in range(len(ue) - 1)])
            k = 1 / (1 + beta)
            # u = 1 - v^2 near phi = 0 is not needed: dphi = dY/(2 t sin phi) has an integrable singularity at Y = Ymax
            vv = uu
            U = 1 - (1 - vv) ** 2
            dU = 2 * (1 - vv)
            Y = Ymax * U ** k
            dY = Ymax * k * U ** (k - 1) * dU
            c = np.clip((Y + t * t + delta) / (2 * t), -1, 1)
            ph = np.arccos(c)
            sn = np.sqrt(np.maximum(1 - c * c, 1e-300))
            fr = 1 - (t * np.exp(1j * ph)) ** (-al)
            dens = np.abs(fr) ** p * (Y / r ** 2) ** beta * dY / (2 * t * sn) * wu
            base = 2 * r ** (-2) * t * t * ww * h
            tot += base * dens.sum()
            sec += base * dens[np.abs(np.angle(fr)) < eps].sum()
    return tot, sec


print("== 4. Section 5: ratio sector/total for f_r; at the threshold q = 2+beta the product ratio*log(1/(1-r^2)) should settle")
for p, beta, eps in ((1.5, 0.0, pi / 3), (1.0, -0.5, pi / 4), (0.7, -0.8, pi * (1 - 1.2 / 1.4)), (2.0, 0.0, pi / 4), (1.0, 0.0, 0.5)):
    q = p * (2 - 2 * eps / pi)
    row = []
    for e in (2, 4, 6, 8):
        a, b = masses(p, beta, eps, 10.0 ** (-e))
        row.append((b / a, b / a * log(10.0 ** e)))
    print("   p=%.1f beta=%.1f eps=%.3f q-(2+beta)=%+.3f ratio:" % (p, beta, eps, q - 2 - beta), " ".join("%.2e" % x[0] for x in row), "| *log:", " ".join("%.3f" % x[1] for x in row))

print("== 5. f = 1-(1-z)^(-alpha), p=1, beta=0: ratio/eps^2 as eps -> 0 (upper bound delta(eps) <= C eps^2)")
for eps in (0.8, 0.4, 0.2, 0.1, 0.05):
    al = 2 - 2 * eps / pi
    # total mass: t^{1-al} is integrated down to t = T0 numerically, the rest is pi T0^{2-al}/(2-al) up to O(T0^2)
    a, b = masses(1.0, 0.0, eps, 1e-6)
    r = sqrt(1 - 1e-6)
    # extrapolation in 1-r^2: tail of the total mass
    a2, b2 = masses(1.0, 0.0, eps, 1e-8)
    kap = 2 - al
    Ainf = a2 + (a2 - a) / ((1e-6 / 1e-8) ** kap - 1)
    print("   eps=%.2f  total %.4f (pi^2/(2 eps) = %.4f)  sector %.5f = %.4f eps   ratio/eps^2 = %.4f" % (eps, Ainf, pi ** 2 / (2 * eps), b2, b2 / eps, b2 / Ainf / eps ** 2))
