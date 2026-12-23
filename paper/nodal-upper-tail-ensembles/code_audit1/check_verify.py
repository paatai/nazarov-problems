# Sanity checks for Section 3 and Lemma 5.1 of nodal-upper-tail-ensembles (paper audit 1).
# Numerics are evidence only; every step was also checked by hand in AUDIT_paper_1.md.
import numpy as np
from math import factorial, comb
from numpy.polynomial import legendre as Leg
from scipy.special import eval_legendre
from scipy.integrate import quad

rng = np.random.default_rng(1)


def rand_unit(d):
    v = rng.normal(size=d)
    return v / np.linalg.norm(v)


def rand_tube(m, scale, near=None, dist=None):
    """random z = sqrt(1+|b|^2) x + i b on the complexified sphere, optionally x near a point"""
    if near is None:
        x = rand_unit(m + 1)
    else:
        t = rng.normal(size=m + 1)
        t -= t.dot(near) * near
        t /= np.linalg.norm(t)
        x = np.cos(dist) * near + np.sin(dist) * t
    b = rng.normal(size=m + 1)
    b -= b.dot(x) * x
    b *= scale * rng.random() / np.linalg.norm(b)
    return np.sqrt(1 + b @ b) * x + 1j * b, x, b


# (3.14): |z . conj(zeta)| <= exp(-delta^2/pi^2 + 7|b|^2 + 7|b'|^2)
worst = -1e9
for m in (2, 3, 5):
    for _ in range(60000):
        sc = 10 ** rng.uniform(-3, 1)
        z, x, b = rand_tube(m, sc)
        w, y, bb = rand_tube(m, sc * 10 ** rng.uniform(-1, 1), near=x, dist=np.pi * rng.random())
        delta = np.arccos(min(1.0, abs(x @ y)))
        lhs = np.log(max(1e-300, abs(z @ np.conj(w))))
        rhs = -delta ** 2 / np.pi ** 2 + 7 * (b @ b) + 7 * (bb @ bb)
        worst = max(worst, lhs - rhs)
print("(3.14) max of log lhs - log rhs (must be <= 0):", worst)

# (3.10)/(3.13) orbit formula, m = 2: E_U |h(Uz)|^2 = ||h||^2 G_j(z.zbar)/vol, h = zonal and sectoral harmonics
from scipy.stats import special_ortho_group

for j in (1, 2, 3, 6):
    z, x, b = rand_tube(2, 0.4)
    U = special_ortho_group.rvs(3, size=40000, random_state=2)
    Uz = U @ z
    # sectoral harmonic (x1 + i x2)^j, ||h||^2_{L2} by exact formula
    h = (Uz[:, 0] + 1j * Uz[:, 1]) ** j
    # ||h||^2 = int (1-t^2)^j dt * 2 pi
    nrm = 2 * np.pi * quad(lambda t: (1 - t * t) ** j, -1, 1)[0]
    zz = (z @ np.conj(z)).real
    print("orbit j=%d  MC %.5f  formula %.5f   bound %.5f" % (
        j, np.mean(abs(h) ** 2), nrm / (4 * np.pi) * eval_legendre(j, zz), nrm / (4 * np.pi) * np.exp(2 * j * np.linalg.norm(b))))

# Schur bound for (K), m = 2: exact eigenvalues of the embedding H_C -> L^2(mu_1) on the degree-j component
for n in (10, 20, 40, 80, 160):
    best = 0
    for j in range(n % 2, n + 1, 2):
        sig = 2 * np.pi * quad(lambda t: t ** n * eval_legendre(j, t), -1, 1, limit=400)[0]
        # int_{R^2} P_j(1+2b^2) e^{-15 n b^2} db
        I = quad(lambda r: 2 * np.pi * r * eval_legendre(j, 1 + 2 * r * r) * np.exp(-15 * n * r * r), 0, 6 / np.sqrt(n), limit=400)[0]
        best = max(best, n ** 2 * sig * I)
    print("(3.2) for (K), m=2, n=%d: largest eigenvalue %.5f" % (n, best))

# windows for (S): bounds used in (c): |1-c.z| >= 0.1 D^2/T^2, |Im theta| <= |beta|, |O^t z| L <= 4D, |c.z| <= 2
bad = 0
mn = 1e9
for m in (2, 3, 4):
    for _ in range(60000):
        T = 10 ** rng.uniform(4, 7)
        c0 = 1 / 384
        r = 10 ** rng.uniform(0, np.log10(c0 * T))
        rp = 10 ** rng.uniform(0, np.log10(c0 * T))
        Dmin = 240 * (r + rp)
        if Dmin > np.pi * T:
            continue
        D = np.exp(rng.uniform(np.log(Dmin), np.log(np.pi * T)))
        c = rand_unit(m + 1)
        t = rng.normal(size=m + 1)
        t -= t.dot(c) * c
        t /= np.linalg.norm(t)
        cp = np.cos(D / T) * c + np.sin(D / T) * t
        Q, _ = np.linalg.qr(np.column_stack([cp, rng.normal(size=(m + 1, m))]))
        O = Q[:, 1:]
        s = rng.normal(size=m) + 1j * rng.normal(size=m)
        s *= 12 * rp * rng.random() / np.linalg.norm(s)
        z = (cp + O @ s / T) / np.sqrt(1 + (s @ s) / T ** 2)
        be = z.imag
        cz = c @ z
        th = np.arccos(cz + 0j)
        proj = z - cz * c
        ok = (abs(1 - cz) >= 0.1 * D ** 2 / T ** 2 and abs(th.imag) <= np.linalg.norm(be) * (1 + 1e-6) + 1e-12
              and T * np.linalg.norm(proj) <= 4 * D and abs(cz) <= 2 and T * np.linalg.norm(be) <= 24 * rp * (1 + 1e-9))
        mn = min(mn, abs(1 - cz) * T ** 2 / D ** 2)
        bad += (not ok)
print("windows on the sphere, violations:", bad, " min of |1-c.z| T^2/D^2:", mn)

# Lemma 5.1, m = 1 check of the constant 2 (Kergin = Hermite interpolation) and of the double zeros
from numpy.polynomial import polynomial as P

worst = 0
for k in (1, 2, 3, 5, 8):
    for _ in range(200):
        r = 1.0
        x = rng.uniform(-1, 1, size=k)
        if rng.random() < 0.5:
            x = x[0] + 1e-1 * x
            x = np.clip(x, -1, 1)
        a = 12.0 * np.exp(1j * rng.uniform(0, 2 * np.pi))
        # g(w) = Blaschke-type / Cauchy kernel functions, sup over |w|<12 known
        q = 12.0 * rng.uniform(0.0, 0.999) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        g = lambda w: 12 * (w - q) / (144 - np.conj(q) * w)
        dg = lambda w: 12 * ((144 - np.conj(q) * w) + np.conj(q) * (w - q)) / (144 - np.conj(q) * w) ** 2
        # contour formula for the Hermite interpolant: L g(w) = g(w) - prod (w-x)^2 1/(2 pi i) int g/(prod (t-x)^2 (t-w)) dt
        t = 11.99 * np.exp(2j * np.pi * np.arange(4096) / 4096)
        w = np.exp(2j * np.pi * np.arange(64) / 64) * r
        pt = np.prod([(t - xi) ** 2 for xi in x], axis=0)
        pw = np.prod([(w - xi) ** 2 for xi in x], axis=0)
        rem = np.array([np.mean(g(t) / pt / (t - wi) * t) for wi in w]) * pw
        Lg = g(w) - rem
        worst = max(worst, np.max(abs(Lg)))
print("Lemma 5.1, m=1: max |L g|_r / sup|g| =", worst, "(claimed <= 2)")
