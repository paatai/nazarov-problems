# Curated by Paata Ivanisvili
"""Numerical tests for paper audit 2 of "The Marshall-Smith inequality for Bergman functions without univalence".

Written from the statements of the paper only.  Nothing here is used in a proof.
A  Lemma 2.1 (means of functions with positive real part): the quotient of the two sides stays bounded as r -> 1.
B  Lemma 3.1 and the averaged identity behind (3.3), both sides by quadrature.
C  (3.3) and Proposition 3.2 on functions omitting the sector: M(s_0) <= const (1-r)^sigma M(1).
D  Section 5: (5.1), (5.2) at random points; the ratio of the masses for f_r, at and above the threshold q = 2+beta.
E  Remark 4.1: change of variables in H; the ratio of the masses for -(1-iw)^{-a}, closed form against quadrature.
F  The function 1-(1-z)^{-alpha}, alpha = 2-2 eps/pi: ratio of the masses against eps^2.
G  The pointwise inequalities used in Section 6 and in the optional version of Corollary 3.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad

rng = np.random.default_rng(20261221)
pi = np.pi


def arg_in_sector(w, eps):
    return (w != 0) & (np.abs(np.angle(w)) < eps)


# ---------------------------------------------------------------- A
print("A. Lemma 2.1")
def sigma_of(p, beta, eps):
    q = p * (2 - 2 * eps / pi)
    if q > 1:
        s = q
    else:
        s = 1.05
        while q * (1 - 1 / s) >= 1 + beta:
            s = 1 + (s - 1) / 2
    return q, s, 1 + beta - q * (1 - 1 / s)

N = 1 << 16
th = 2 * pi * np.arange(N) / N
for (p, beta, eps) in [(1, 0, 0.3), (1, 0, 0.02), (2, 1, 0.8), (0.5, -0.5, 0.5), (1, -0.5, 1.0), (3, 2.5, 1.0)]:
    q, s, sig = sigma_of(p, beta, eps)
    if q >= 2 + beta:
        print("   skipped", p, beta, eps); continue
    worst = 0
    for r in (0.5, 0.9, 0.99, 0.999):
        z = r * np.exp(1j * th)
        for k in range(12):
            n = 1 if k == 0 else int(rng.integers(1, 7))
            c = rng.random(n) ** 3; c /= c.sum()
            t = 2 * pi * rng.random(n) if k > 1 else rng.normal(0, 2 * (1 - r), n)
            phi = sum(ci * (1 + z * np.exp(-1j * ti)) / (1 - z * np.exp(-1j * ti)) for ci, ti in zip(c, t))
            phi = phi + 1j * rng.normal() * (k % 3 == 2)
            phi0 = 1 + (phi.mean() - 1)                      # value at 0
            m = np.mean(np.abs(phi) ** q)
            worst = max(worst, m * (1 - r) ** (1 + beta - sig) / abs(phi0) ** q)
    print("   p=%g beta=%g eps=%g: q=%.3f s=%.3f sigma=%.3f, sup of (mean)(1-r)^{1+beta-sigma}/|phi(0)|^q = %.3f" % (p, beta, eps, q, s, sig, worst))

# ---------------------------------------------------------------- B
print("B. Lemma 3.1 and the averaged identity")
coef = rng.normal(size=9) + 1j * rng.normal(size=9)
def F(w):                                                    # f(e^{iw}) for a polynomial f with f(0) = coef[0]
    e = np.exp(1j * w); out = np.zeros_like(e)
    for c in coef[::-1]:
        out = out * e + c
    return out
gx, gw = leggauss(400)
def intY(g, y0, beta):                                       # int_0^{y0} g(y) y^beta dy, substitution y = y0 u^{1/(1+beta)}
    u = (gx + 1) / 2
    y = y0 * u ** (1 / (1 + beta))
    return y0 ** (1 + beta) / (1 + beta) * np.sum(gw / 2 * g(y))
X = 2 * pi * np.arange(4096) / 4096
lam = lambda z: 1j * (1 + z) / (1 - z)
for (p, beta, eps) in [(1, 0, 0.6), (0.7, -0.6, 0.9), (2.3, 1.4, 1.2)]:
    bad = 0
    for trial in range(8):
        z = 0.93 * np.sqrt(rng.random()) * np.exp(2j * pi * rng.random())
        w = lam(z); v = w.imag; y0 = 0.5 * rng.random() / max(v, 1)
        for ind in (False, True):
            def h(W):
                a = np.abs(F(W)) ** p
                return a * arg_in_sector(F(W), eps) if ind else a
            L = intY(lambda y: np.array([2 * pi * np.mean(h(X + yy * w)) for yy in y]), y0, beta)
            R = v ** (-1 - beta) * intY(lambda y: np.array([2 * pi * np.mean(h(X + 1j * yy)) for yy in y]), y0 * v, beta)
            bad = max(bad, abs(L - R) / R) if not ind else bad
            if ind: badi = max(locals().get('badi', 0), abs(L - R) / max(R, 1e-9))
    print("   p=%g beta=%g: max relative difference %.1e (full mass), %.1e (mass in the sector; discontinuous integrand)" % (p, beta, bad, badi)); badi = 0

# ---------------------------------------------------------------- C
print("C. functions omitting the sector: M(s_0)/M(1) against (1-r)^sigma")
def Mfun(fz, s, p, beta):                                     # int_0^s int_0^{2pi} |f(e^{iw})|^p du v^beta dv, singularity at z = 1
    k = 260
    gy, gyw = leggauss(k)
    vv = s * np.exp(-14 * (1 - (gy + 1) / 2)); wv = gyw / 2 * 14 * vv
    tot = 0
    for v, wt in zip(vv, wv):
        uu = v * np.sinh((gy + 1) / 2 * np.arcsinh(pi / v)); wu = gyw / 2 * np.arcsinh(pi / v) * v * np.cosh((gy + 1) / 2 * np.arcsinh(pi / v))
        zz = np.exp(1j * (uu + 1j * v)); tot += wt * v ** beta * 2 * np.sum(wu * np.abs(fz(zz)) ** p)
    return tot
for (p, beta, eps) in [(1, 0, 0.5), (1, 0, 0.2), (1.5, 1.5, 0.4)]:
    al = 2 - 2 * eps / pi; q, s, sig = sigma_of(p, beta, eps)
    g = lambda z: -((1 + z) / (1 - z)) ** al
    M1 = Mfun(g, 1.0, p, beta); row = []
    for r in (0.5, 0.8, 0.9, 0.97, 0.99):
        rho = (1 + r) / 2; y0 = (1 - rho) / (1 + rho); s0 = y0 * (1 - r) / 2
        row.append("%.3f" % (Mfun(g, s0, p, beta) / M1 / (1 - r) ** sig))
    print("   p=%g beta=%g eps=%g sigma=%.3f: M(s_0)/(M(1)(1-r)^sigma) for r=.5,.8,.9,.97,.99: %s" % (p, beta, eps, sig, "  ".join(row)))

# ---------------------------------------------------------------- D
print("D. Section 5")
viol = cnt = 0; dY = 0
for _ in range(400):
    eps = rng.uniform(0.05, 3.0); al = 2 - 2 * eps / pi; r = 1 - 10 ** rng.uniform(-6, -0.4)
    t = 10 ** rng.uniform(-6, 0, 4000); ph = pi / 2 * (1 - 10 ** rng.uniform(-7, 0, 4000)) * rng.choice([-1, 1], 4000)
    ze = t * np.exp(1j * ph); z = (1 - ze) / r; ok = np.abs(z) < 1
    f = 1 - ze ** (-al); Y = 2 * t * np.cos(ph) - t ** 2 - (1 - r * r)
    dY = max(dY, np.max(np.abs((r * r * (1 - np.abs(z) ** 2) - Y)[ok]), initial=0))
    hit = ok & arg_in_sector(f, eps) & (t ** (-al) >= 2)
    cnt += hit.sum(); viol += np.sum(np.abs(ph[hit]) <= pi / 2 - pi / al * t[hit] ** al)
print("   (5.1): %d points of the sector, %d violations; (5.2): max error %.1e" % (cnt, viol, dY))

def masses(eps, p, beta, r):
    """total mass and mass in the sector of f_r, coordinates zeta = 1-rz = t e^{i phi}; t on a log grid, phi by Gauss with the edge Y=0 resolved"""
    al = 2 - 2 * eps / pi; d = 1 - r * r
    lo, hi = np.log((1 - r) * (1 + 1e-13)), np.log(1 + r)
    g1, w1 = leggauss(1200); g2, w2 = leggauss(1200)
    T = np.exp(lo + (hi - lo) * (g1 + 1) / 2); WT = w1 / 2 * (hi - lo) * T
    tot = sec = 0.0
    for t, wt in zip(T, WT):
        c = (t * t + d) / (2 * t)                             # Y > 0  <=>  cos phi > c
        if c >= 1: continue
        pm = np.arccos(c)
        u = (g2 + 1) / 2; k = max(3.0, 3 / (1 + beta))
        ph = pm * (1 - (1 - u) ** k); wp = w2 / 2 * pm * k * (1 - u) ** (k - 1)
        # cos phi - cos pm without cancellation
        Y = 2 * t * 2 * np.sin((pm + ph) / 2) * np.sin(pm * (1 - u) ** k / 2)
        dens = (Y / r ** 2) ** beta * t / r ** 2
        f = 1 - (t * np.exp(1j * ph)) ** (-al)
        a = np.abs(f) ** p * dens
        tot += wt * 2 * np.sum(wp * a); sec += wt * 2 * np.sum(wp * a * arg_in_sector(f, eps))
    return tot, sec
for (eps, p, beta, name) in [(pi / 2, 2, 0, "q=2+beta"), (pi / 4, 1, -0.5, "q=2+beta"), (pi / 3, 1.5, 0, "q=2+beta"), (0.7, 2, 0, "q>2+beta"), (0.3, 0.8, -0.7, "q>2+beta")]:
    q = p * (2 - 2 * eps / pi); out = []
    for e in (2, 4, 6, 8, 10):
        T_, S_ = masses(eps, p, beta, 1 - 10.0 ** (-e)); out.append("%.4f (m=%.3g)" % (S_ / T_, T_))
    print("   eps=%.3f p=%g beta=%g q=%.3f %s: ratio for 1-r=1e-2,1e-4,..,1e-10: %s" % (eps, p, beta, q, name, "  ".join(out)))
T_, S_ = masses(1.0, 1, 0, 1e-9 + 0.0 if False else 0.5)
zz = np.sqrt(rng.random(4000000)) * np.exp(2j * pi * rng.random(4000000)); ff = 1 - (1 - 0.5 * zz) ** (-(2 - 2 / pi))
print("   control of the quadrature (eps=1, p=1, beta=0, r=1/2) by random points: total %.4f / %.4f, sector %.4f / %.4f" % (T_, pi * np.mean(np.abs(ff)), S_, pi * np.mean(np.abs(ff) * arg_in_sector(ff, 1.0))))

# ---------------------------------------------------------------- E
print("E. Remark 4.1: F = -(1-iw)^{-a}, ratio of the masses in H")
def ratio_closed(a, p, eps):
    e = a * p - 2; th0 = (pi - eps) / a
    num = quad(lambda x: np.sin(x) ** e, 0, max(pi / 2 - th0, 0), limit=400)[0]
    return num / quad(lambda x: np.sin(x) ** e, 0, pi / 2, limit=400)[0]
def ratio_quad(a, p, beta, eps):                              # zeta = 1-iw = t e^{i phi}, im w = t cos phi - 1
    g, wg = leggauss(700); u = (g + 1) / 2
    ph = pi / 2 * (1 - (1 - u) ** 3); wp = wg / 2 * pi / 2 * 3 * (1 - u) ** 2
    tot = sec = 0
    for x, wx in zip(ph, wp):
        c = np.cos(x)
        s = (1 / (1 - u) - 1) ** 3 + 1; ws = wg / 2 * 3 * (1 / (1 - u) - 1) ** 2 / (1 - u) ** 2     # s = t cos phi in (1, inf)
        val = np.sum(ws * (s / c) ** (1 - a * p) * (s - 1) ** beta) / c
        F_ = -(np.exp(1j * x)) ** (-a)
        tot += wx * val; sec += wx * val * arg_in_sector(np.array(F_), eps)
    return sec / tot
for (p, beta, eps) in [(1, 0, 0.5), (2, 0, pi / 2), (1, -0.5, pi / 4), (1.5, 1, pi / 3 * 0.9)]:
    al = 2 - 2 * eps / pi; row = []
    amin = max(al, (2 + beta) / p)
    for h in (0.3, 0.1, 0.03, 0.01, 0.001):
        a = min(amin + h, 1.99999) if amin < 1.99 else amin + h
        row.append("%.4f/%.4f" % (ratio_closed(a, p, eps), ratio_quad(a, p, beta, eps)))
    print("   p=%g beta=%g eps=%.3f: q=%.3f, 2+beta=%g; a = max(alpha,(2+beta)/p)+h, h=.3,.1,.03,.01,.001 (closed form/quadrature): %s" % (p, beta, eps, al * p, 2 + beta, "  ".join(row)))

# ---------------------------------------------------------------- F
print("F. f = 1-(1-z)^{-alpha}, p=1, beta=0: ratio of the masses, predicted limit of ratio/eps^2 = 2(log 2 + 3/4)/pi^2 = %.4f" % (2 * (np.log(2) + 0.75) / pi ** 2))
def ratioF(eps):
    al = 2 - 2 * eps / pi
    g, wg = leggauss(1500); u = (g + 1) / 2
    # total: zeta = t e^{i phi}, 0<t<2cos phi; int |1-zeta^{-al}| t dt; substitution t = tm x, x = y^{1/(2-al)} for y small handled by splitting the singular part
    tot = 0
    ph = pi / 2 * u; wp = wg / 2 * pi / 2
    k = 60
    for x, wx in zip(ph[::3], wp[::3]):
        pass
    gg, ww = leggauss(200); U = (gg + 1) / 2; P = pi / 2 * U; WP = ww / 2 * pi / 2
    for x, wx in zip(P, WP):
        tm = 2 * np.cos(x)
        sing = tm ** (2 - al) / (2 - al)                      # int_0^{tm} t^{1-al} dt
        t = tm * u; diff = (np.abs(1 - (t * np.exp(1j * x)) ** (-al)) - t ** (-al)) * t
        tot += 2 * wx * (sing + np.sum(wg / 2 * tm * diff))
    # sector: |phi| < 2 pi eps, 1<t<2 (proved in the report for small eps)
    lim = min(2 * pi * eps, pi / 2); sec = 0
    for x, wx in zip(lim * U, ww / 2 * lim):
        t = 1 + (2 * np.cos(x) - 1) * u if 2 * np.cos(x) > 1 else np.array([1.0])
        if 2 * np.cos(x) <= 1: continue
        f = 1 - (t * np.exp(1j * x)) ** (-al)
        sec += 2 * wx * np.sum(wg / 2 * (2 * np.cos(x) - 1) * t * np.abs(f) * arg_in_sector(f, eps))
    return sec / tot, tot
for eps in (pi / 4, pi / 6, 0.2, 0.1, 0.05, 0.02, 0.005):
    R, T = ratioF(eps)
    print("   eps=%.4f: ratio=%.3e, ratio/eps^2=%.4f, (eps/pi)=%.3e, norm*eps=%.4f (limit pi^2/2=4.9348)" % (eps, R, R / eps ** 2, eps / pi, T * eps))
eps = pi / 6; al = 2 - 2 * eps / pi
s = 0; s2 = 0
for _ in range(20):
    zz = np.sqrt(rng.random(2000000)) * np.exp(2j * pi * rng.random(2000000)); ff = 1 - (1 - zz) ** (-al); hit = arg_in_sector(ff, eps)
    s += np.sum(np.abs(ff[hit])); s2 = max(s2, np.max(np.abs(np.angle((1 - zz)[hit]))))
print("   control at eps=pi/6 by random points: mass in the sector %.4f (quadrature %.4f)" % (s / 4e7 * pi, ratioF(eps)[0] * ratioF(eps)[1]))

# ---------------------------------------------------------------- G
print("G. pointwise inequalities of Section 6")
n = 2000000
k = 0.7; eps = rng.uniform(0.01, pi / 4, n); t0 = rng.uniform(-pi, pi, n)
ak = t0 + rng.choice([-1, 1], n) * rng.uniform(1, 1, n) * (2 * eps + (pi - 2 * eps) * rng.random(n)); mk = k * rng.random(n)
ps = np.exp(1j * (-t0 + eps * rng.uniform(-1, 1, n)))
print("   max of re(kappa psi) - k|psi| cos(eps) = %.2e (must be <= 0)" % np.max((mk * np.exp(1j * ak) * ps).real - k * np.cos(eps)))
rr = k * rng.random(n); w0 = k * np.exp(1j * t0); ka = k * np.sqrt(rng.random(n)) * np.exp(2j * pi * rng.random(n)); ok = np.abs(ka - w0) >= rr
e2 = rr ** 2 / (4 * k ** 2); ps = np.exp(1j * (-t0 + e2 * rng.uniform(-1, 1, n)))
print("   optional version: max of re(kappa psi) - (k - r^2/(4k))|psi| where |kappa-k e^{it0}|>=r: %.2e (must be <= 0)" % np.max(((ka * ps).real - (k - rr ** 2 / (4 * k)))[ok]))
