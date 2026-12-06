"""Numerical sanity checks of the reduction chain.

(1) Tall functional with optimal shear equals Phi(l) = p*(l)/2 - c_l, where
    p* is the root of G_l(p) = |p| l(p) + int_{-1}^p l - int_p^0 l.
(2) Cauchy-Crofton: perimeter measure = (1/2) int cos(th) nu_tall(L_th K) dth.
(3) Finite functional of random admissible polygons stays below kappa.
"""
import numpy as np
from scipy.optimize import brentq

KAPPA = 0.09028658295807028088901409


def grid(N):
    return np.linspace(-1.0, 0.0, N + 1)


def area_moment(t, l):
    h = np.diff(t)
    A = np.sum(h * (l[:-1] + l[1:]) / 2)
    M = np.sum(h / 6 * (t[:-1] * (2 * l[:-1] + l[1:]) + t[1:] * (l[:-1] + 2 * l[1:])))
    return A, M


def G(t, l, p):
    lp = np.interp(p, t, l)
    mask = t <= p
    tl = np.concatenate([t[mask], [p]])
    ll = np.concatenate([l[mask], [lp]])
    Aleft, _ = area_moment(tl, ll)
    A, _ = area_moment(t, l)
    return -p * lp + 2 * Aleft - A


def Phi(t, l):
    A, M = area_moment(t, l)
    ps = brentq(lambda p: G(t, l, p), -1.0, 0.0)
    return ps / 2 - M / A, ps


def tall_functional(t, u, v):
    l = u - v
    A, M = area_moment(t, l)
    du = np.abs(np.diff(u))
    dv = np.abs(np.diff(v))
    mid = (t[:-1] + t[1:]) / 2
    mass = du.sum() + dv.sum() + l[0] + l[-1]
    mom = np.sum((du + dv) * mid) - l[0]
    return mom / mass - M / A


def finite_functional(t, u, v):
    l = u - v
    A, M = area_moment(t, l)
    h = np.diff(t)
    su = np.sqrt(h**2 + np.diff(u) ** 2)
    sv = np.sqrt(h**2 + np.diff(v) ** 2)
    mid = (t[:-1] + t[1:]) / 2
    P = su.sum() + sv.sum() + l[0] + l[-1]
    Mp = np.sum((su + sv) * mid) - l[0]
    return Mp / P - M / A


def random_profile(rng, N):
    t = grid(N)
    # concave nondecreasing l with l(0)=1: l' = nonincreasing >= 0
    nk = rng.integers(1, 5)
    ks = np.sort(rng.uniform(-1, 0, nk))
    w = rng.exponential(1, nk)
    a = rng.uniform(0, 1) * rng.integers(0, 2)
    l = a + sum(wi * (1 + np.minimum(t, s)) for wi, s in zip(w, ks))
    return t, l / l[-1]


def optimal_shear_tall(t, l):
    """Tall functional maximized over shears by Dinkelbach iteration using the
    explicit optimal e for threshold m."""
    A, M = area_moment(t, l)
    m = M / A + 0.05
    for _ in range(100):
        lp = np.diff(l) / np.diff(t)  # slopes on cells
        mid = (t[:-1] + t[1:]) / 2
        # optimal e on cells: e = 2(l'(2m+) - l'(t)) for t > 2m, else 0
        idx = np.searchsorted(mid, 2 * m)
        ref = lp[min(idx, len(lp) - 1)]
        e = np.where(mid > 2 * m, 2 * (ref - lp), 0.0)
        e = np.maximum(e, 0)
        U = np.concatenate([[0], np.cumsum(-e / 2 * np.diff(t))])
        V = U - l
        val = tall_functional(t, U, V)
        mnew = M / A + val
        if abs(mnew - m) < 1e-14:
            break
        m = mnew
    return val


rng = np.random.default_rng(1)
print("(1) Phi(l) vs optimal-shear tall functional")
for _ in range(6):
    t, l = random_profile(rng, 4000)
    ph, ps = Phi(t, l)
    print(f"  Phi={ph:.8f}  tall_opt={optimal_shear_tall(t, l):.8f}  p*={ps:.4f}")

print("(2) Cauchy-Crofton identity check")
N = 400
t, l = random_profile(rng, N)
g = np.cumsum(rng.normal(0, 0.3, N + 1)) * 0  # start
u = l / 2 + 0.7 * t
v = -l / 2 + 0.7 * t
ths = np.linspace(-np.pi / 2, np.pi / 2, 20001)
mid = (t[:-1] + t[1:]) / 2
tot = np.zeros(N)
end0 = 0.0
for th in ths:
    c = np.cos(th)
    ut = u - t * np.tan(th) if abs(c) > 1e-12 else u
    vt = v - t * np.tan(th) if abs(c) > 1e-12 else v
    tot += c * (np.abs(np.diff(ut)) + np.abs(np.diff(vt)))
tot *= (ths[1] - ths[0]) / 2
true = np.sqrt(np.diff(t) ** 2 + np.diff(u) ** 2) + np.sqrt(np.diff(t) ** 2 + np.diff(v) ** 2)
print("  max rel err of density:", np.max(np.abs(tot - true) / true))

print("(3) random finite polygons: max finite functional")
best = -1
for _ in range(20000):
    t, l = random_profile(rng, 60)
    H = 10 ** rng.uniform(-1, 3)
    sl = rng.normal(0, 2)
    # random shear consistent with convexity: U = l/2*w + g ... use simple
    lam = rng.uniform(0, 1)
    u = H * (lam * l + sl * t)
    v = H * ((lam - 1) * l + sl * t)
    # u concave needs lam>=0, v convex needs lam<=1: ok
    val = finite_functional(t, u, v)
    best = max(best, val)
print("  best random finite value:", best, " kappa:", KAPPA)
