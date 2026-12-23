"""Numerical checks of the explicit formulas and constants in main.tex (version 2).

Evidence only: no proof in the paper depends on this script.  Single process, a few seconds.
"""
import numpy as np

rng = np.random.default_rng(147)
ok = True


def report(name, passed, info=""):
    global ok
    ok = ok and bool(passed)
    print(("PASS " if passed else "FAIL ") + name + (": " + info if info else ""))


def log1pexp(x):
    return np.logaddexp(0.0, x)


def log_rho(ld, L):
    """log rho(delta, eps), ld = log delta, L = log(1/eps)."""
    return ld - np.log(log1pexp(ld + L))


# ---------------------------------------------------------------- Lemma 2.3
L = 10 ** rng.uniform(-3, 5, 200000)
ld = np.log(L) - rng.exponential(5, L.size) * rng.integers(0, 2, L.size)      # delta <= log(1/eps)
lr = log_rho(ld, L)
tol = 1e-9
report("Lemma 2.3(i), eps <= rho <= eps + delta", np.all(lr >= -L - tol) and np.all(lr <= np.logaddexp(-L, ld) + tol))
report("Lemma 2.3(ii), delta/(2 log(1/eps)) <= rho <= 1", np.all(lr <= tol) and np.all(lr >= ld - np.log(2 * L) - tol))

# ---------------------------------------------------------------- Lemma 3.2 (moving mass into the disc)
worst_i, worst_ii, inside = 0.0, -np.inf, True
for _ in range(4000):
    kmax = 1 - 10 ** rng.uniform(-6, 0)
    y = kmax * np.sqrt(rng.uniform(0, 1, 40)) * np.exp(2j * np.pi * rng.uniform(0, 1, 40))
    y[0] = kmax * np.exp(2j * np.pi * rng.uniform())
    d = min(0.5, 1 - np.abs(y).max())
    az = 1 + 0.5 * rng.uniform() ** rng.integers(1, 12)
    az = min(az, 1.4999999)
    z = az * np.exp(1j * (np.angle(y[0]) + (0 if rng.uniform() < 0.5 else rng.uniform(-np.pi, np.pi))))
    h = az - 1 + d
    b = (1 - h) * z / az
    zp = b + 0.5 * h * np.exp(2j * np.pi * np.arange(64) / 64)
    inside = inside and np.abs(zp).max() < 1
    worst_i = max(worst_i, (np.abs(zp[:, None] - y[None, :]) / np.abs(z - y)[None, :]).max())
    yy = np.concatenate([y, z + h * 10 ** rng.uniform(-3, 2, 40) * np.exp(2j * np.pi * rng.uniform(0, 1, 40)), [z + (z - b)]])
    worst_ii = max(worst_ii, (np.log(np.abs(z - yy)) - np.log(np.maximum(h / 2, np.abs(b - yy)))).max())
report("Lemma 3.2, circles in the disc", inside)
report("Lemma 3.2(i), ratio <= 7/2", worst_i <= 3.5, "largest %.3f" % worst_i)
report("Lemma 3.2(ii), <= log 5", worst_ii <= np.log(5) + 1e-12, "largest exp = %.3f" % np.exp(worst_ii))

# ---------------------------------------------------------------- Lemma 4.1 and (4.1)
err_u, err_disc = 0.0, 0.0
th = 2 * np.pi * (np.arange(4096) + 0.5) / 4096
zeta = np.exp(1j * th)
for a in (0.0, 0.3, 0.7, 0.9):
    m = (1 - a) / (1 + a)
    dens = 1 - m * (1 - a * a) / np.abs(zeta - a) ** 2
    err_u = max(err_u, abs(m + dens.mean() - 1), max(0, -dens.min()))
    for z in 0.95 * np.sqrt(rng.uniform(0, 1, 30)) * np.exp(2j * np.pi * rng.uniform(0, 1, 30)):
        U = m * np.log(abs(z - a)) + np.mean(dens * np.log(np.abs(z - zeta)))
        err_u = max(err_u, abs(U - m * np.log(abs((z - a) / (1 - a * z)))))
    for r in (0.01, 0.3, 0.9):
        rad = r * (1 - a * a) / (1 - r * r * a * a)
        cen = a * (1 - r * r) / (1 - r * r * a * a)
        w = cen + rad * zeta
        err_disc = max(err_disc, np.abs(np.abs((w - a) / (1 - a * w)) - r).max())
report("Lemma 4.1(i), potential of mu_a", err_u < 1e-9, "error %.1e" % err_u)
report("Lemma 4.1(ii), radius of the disc", err_disc < 1e-12, "error %.1e" % err_disc)


# ---------------------------------------------------------------- Theorem 1.4 on the family of Section 4 (in logarithms)
def family(lm, ld, c):
    """returns L = log(1/cap E), log N, log cap A_{c delta} for m = exp(lm), delta = exp(ld)"""
    m = np.exp(lm)
    a2 = ((1 - m) / (1 + m)) ** 2
    oma2 = 4 * m / (1 + m) ** 2
    q = np.exp(ld - lm)                                   # delta / m
    den = -np.expm1(-2 * q) + np.exp(-2 * q) * oma2       # 1 - r^2 a^2
    denc = -np.expm1(-2 * c * q) + np.exp(-2 * c * q) * oma2
    logN = np.log(oma2) - np.log(den)
    return q - logN, logN, -c * q + np.log(oma2) - np.log(denc)


n = 400000
lm = np.log(10.0) * rng.uniform(-9, 0, n)
ldm = lm + np.log(10.0) * rng.uniform(-8, 4, n)
c = np.where(rng.uniform(size=n) < 0.5, rng.uniform(0, 1, n), 10 ** rng.uniform(-6, 0, n))
c = np.clip(c, 1e-6, 1 - 1e-6)
Lf, lN, lA = family(lm, ldm, c)
keep = np.exp(ldm) <= Lf
lr = log_rho(ldm, Lf)
report("delta <= log(1/eps) for all m, delta in the family", keep.all(), "%d parameters" % n)
report("Step 1, N <= 6 rho", np.all(lN - lr <= np.log(6)), "largest N/rho = %.3f" % np.exp((lN - lr).max()))
quot = lA + c * Lf - (1 - c) * lr
report("Theorem 1.4(b), quotient <= 6/c", np.all(quot + np.log(c) <= np.log(6)), "largest c*quotient = %.3f" % np.exp((quot + np.log(c)).max()))
big = np.log(c) + ldm >= lr
report("Theorem 1.4(b), quotient <= 24 if c delta >= rho", np.all(quot[big] <= np.log(24)), "largest quotient = %.3f" % np.exp(quot[big].max()))
report("Theorem 1.4(a), quotient >= k0 exp(-3/2)", np.all(quot >= np.log(2 / 175) - 1.5), "smallest quotient = %.3f" % np.exp(quot.min()))
mainq = lA + c * Lf - (1 - c) * np.minimum(0, ldm - np.log(Lf))
report("Theorem 1.2, quotient >= k0 exp(-3/2)/2", np.all(mainq >= np.log(1 / 175) - 1.5), "smallest quotient = %.3f" % np.exp(mainq.min()))

# every pair (delta, eps) with delta <= log(1/eps) occurs
bad = 0
for _ in range(300):
    Lam = 10 ** rng.uniform(-2, 4)
    dl = Lam * 10 ** (-rng.exponential(2))
    lo, hi = np.log(1e-300), 0.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        with np.errstate(over="ignore"):
            lo, hi = (lo, mid) if family(mid, np.log(dl), 0.5)[0] < Lam else (mid, hi)
    bad += abs(family(0.5 * (lo + hi), np.log(dl), 0.5)[0] - Lam) > 1e-6 * max(1, Lam)
report("every pair with delta <= log(1/eps) occurs (bisection)", bad == 0)

# the limit 4^(1-c), and the factor 1/c for delta = m <= c
for cc, dd in ((0.3, 1.0), (0.7, 0.2)):
    Lx, _, lAx = family(np.log(1e-9), np.log(dd), cc)
    val = np.exp(lAx + cc * Lx - (1 - cc) * (np.log(dd) - np.log(Lx)))
    report("limit 4^(1-c), c = %.1f, delta = %.1f" % (cc, dd), abs(val - 4 ** (1 - cc)) < 1e-3, "%.6f, %.6f" % (val, 4 ** (1 - cc)))
cs = 10 ** rng.uniform(-6, -0.2, 20000)
ms = cs * 10 ** (-rng.exponential(1, 20000))
Lx, _, lAx = family(np.log(ms), np.log(ms), cs)
qx = lAx + cs * Lx - (1 - cs) * log_rho(np.log(ms), Lx) + np.log(cs)
report("factor 1/c is present for delta = m <= c", np.exp(qx.min()) > 0.05, "c*quotient between %.3f and %.3f" % (np.exp(qx.min()), np.exp(qx.max())))

# ---------------------------------------------------------------- Corollary 5.3(b) on the family
eta = 10 ** rng.uniform(-6, 0, 50000)
lm5 = np.log(eta / (2 - eta))
c5 = rng.uniform(0.01, 0.99, eta.size)
ld5 = lm5 + np.log(np.log(5) + 10 ** rng.uniform(-3, 2, eta.size))            # r <= 1/5, so E lies in the disc of radius eta/2
L5, _, lA5 = family(lm5, ld5, c5)
low = np.log(c5 / 2) - c5 * np.log(3) + (1 - c5) * np.log(eta) - c5 * L5
report("Corollary 5.3(b) on the family", np.all(lA5 >= low), "smallest quotient %.3f" % np.exp((lA5 - low).min()))

# ---------------------------------------------------------------- Proposition 6.1
for R, dl, cc in ((0.5, 1.0, 0.5), (0.2, 0.3, 0.3)):
    x = np.linspace(-1, 1, 801)
    X, Y = np.meshgrid(x, x)
    Z = X + 1j * Y
    Z = Z[np.abs(Z) <= 1]
    g = 2 * dl * R * np.real(1 / (1 + R / 2 - Z))
    deg = 1
    while 2 * dl * R * (1 + R / 2) ** (-deg - 1) / (R / 2) > cc * dl / 4:
        deg += 1
    h = np.zeros(Z.shape)
    zk = np.ones_like(Z)
    for k in range(deg + 1):
        h -= 2 * dl * R * np.real(zk) / (1 + R / 2) ** (k + 1)
        zk = zk * Z
    h -= cc * dl / 4
    good = np.all(h <= -g + 1e-12) and np.all(h >= -g - cc * dl / 2 - 1e-12)
    e1 = np.abs(Z - (1 - R / 2)) <= R / 2
    good = good and np.all(h[e1] <= -dl + 1e-12)
    s1 = np.abs(Z[h <= -dl] - (1 + R / 2 - 2 * R)).max() <= 2 * R + 1e-9
    s2 = np.abs(Z[h <= -cc * dl] - (1 + R / 2 - 2 * R / cc)).max() <= 2 * R / cc + 1e-9
    report("Proposition 6.1, R = %.1f, delta = %.1f, c = %.1f" % (R, dl, cc), good and s1 and s2, "degree %d" % deg)

print("ALL PASS" if ok else "SOME CHECK FAILED")
