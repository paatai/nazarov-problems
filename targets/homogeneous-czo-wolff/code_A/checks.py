"""Numerical sanity checks for constructor_A.md (evidence only).

1. Lemma N2: permutation symmetrization of K_Omega on collinear triples equals
   2*Omega(e)^2*(u v (u+v))^(-s)*(u^s+v^s-(u+v)^s), negative for s>1.
2. Prop 4.1(a): int_R K_Omega(w,z'') dw = |z''|^(1-s) * Omega_tilde(theta'').
3. Prop 4.1(b): the kernel omega(z''/|z''|)|z''|^(-s) phi(w/|z''|) integrates to omega(theta'')|z''|^(1-s).
4. Lemma 3.4: the realization kernel is odd, (-s)-homogeneous and equals h on H.
"""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(0)
d = 3


def make_odd_omega(nterms=6):
    """Odd function on S^2: sum of c_k * <a_k,theta>^(odd power) + sin(<b,theta>)."""
    A = rng.normal(size=(nterms, d))
    c = rng.normal(size=nterms)
    pw = rng.choice([1, 3, 5], size=nterms)
    b = rng.normal(size=d)

    def om(theta):
        theta = np.asarray(theta, float)
        return float(sum(ck * (ak @ theta) ** p for ck, ak, p in zip(c, A, pw)) + np.sin(b @ theta))

    return om


def K(om, s, x):
    x = np.asarray(x, float)
    r = np.linalg.norm(x)
    return om(x / r) * r ** (-s)


def check_collinear(s, trials=200):
    worst = 0.0
    signs_ok = True
    for _ in range(trials):
        om = make_odd_omega()
        e = rng.normal(size=d)
        e /= np.linalg.norm(e)
        p0 = rng.normal(size=d)
        t = np.sort(rng.uniform(-3, 3, size=3))
        pts = [p0 + ti * e for ti in t]
        u, v = t[1] - t[0], t[2] - t[1]
        tot = 0.0
        for i in range(3):
            j, k = [m for m in range(3) if m != i]
            tot += 2 * K(om, s, pts[j] - pts[i]) * K(om, s, pts[k] - pts[i])
        pred = 2 * om(e) ** 2 * (u * v * (u + v)) ** (-s) * (u ** s + v ** s - (u + v) ** s)
        worst = max(worst, abs(tot - pred) / (abs(pred) + 1e-300))
        if s > 1 and not tot < 0:
            signs_ok = False
    return worst, signs_ok


def omega_tilde(om, s, th2):
    """th2 in S^1 (embedded as last two coords); first coordinate is the integrated one."""
    f = lambda t: om(np.array([t, th2[0], th2[1]]) / np.sqrt(1 + t * t)) * (1 + t * t) ** (-s / 2)
    return quad(f, -np.inf, np.inf, limit=400)[0]


def check_integrated_kernel(s, trials=5):
    worst = 0.0
    for _ in range(trials):
        om = make_odd_omega()
        z = rng.normal(size=2)
        rz = np.linalg.norm(z)
        direct = quad(lambda w: K(om, s, [w, z[0], z[1]]), -np.inf, np.inf, limit=400)[0]
        pred = rz ** (1 - s) * omega_tilde(om, s, z / rz)
        worst = max(worst, abs(direct - pred) / abs(pred))
        # oddness of Omega_tilde
        worst = max(worst, abs(omega_tilde(om, s, z / rz) + omega_tilde(om, s, -z / rz)) / abs(pred))
    return worst


def check_surjectivity(s, trials=5):
    def phi(t):
        t = abs(t)
        return np.exp(-1.0 / (1 - t * t)) if t < 1 else 0.0

    Z = quad(phi, -1, 1)[0]
    worst = 0.0
    for _ in range(trials):
        a = rng.normal(size=2)
        omega = lambda th: float(a @ th) ** 3 + np.sin(float(a @ th))  # odd on S^1
        z = rng.normal(size=2)
        rz = np.linalg.norm(z)
        Kw = lambda w: omega(z / rz) * rz ** (-s) * phi(w / rz) / Z
        val = quad(Kw, -rz, rz, limit=200)[0]
        pred = omega(z / rz) * rz ** (1 - s)
        worst = max(worst, abs(val - pred) / (abs(pred) + 1e-300))
    return worst


def check_realization(s, trials=200):
    aa = 1.7
    c = rng.normal(size=2)

    def h(y2):  # bump on H={z1=a}, y2 = (z2,z3)
        r2 = np.sum((np.asarray(y2) - c) ** 2)
        return np.exp(-1.0 / (1 - r2)) if r2 < 1 else 0.0

    def Kr(z):
        z = np.asarray(z, float)
        if z[0] == 0:
            return 0.0
        return np.sign(z[0]) * (abs(z[0]) / aa) ** (-s) * h(aa * z[1:] / z[0])

    worst = 0.0
    for _ in range(trials):
        z = rng.normal(size=3)
        lam = rng.uniform(0.1, 10)
        worst = max(worst, abs(Kr(-z) + Kr(z)))
        worst = max(worst, abs(Kr(lam * z) - lam ** (-s) * Kr(z)))
        y2 = c + rng.uniform(-1, 1, size=2) * 0.7
        worst = max(worst, abs(Kr(np.array([aa, *y2])) - h(y2)))
    return worst


if __name__ == "__main__":
    for s in (0.5, 1.3, 1.7, 2.5):
        w, ok = check_collinear(s)
        print(f"s={s}: collinear formula max rel err {w:.2e}; negative for all trials (s>1): {ok if s > 1 else 'n/a'}")
    for s in (1.3, 1.7):
        print(f"s={s}: integrated kernel / Omega_tilde max rel err {check_integrated_kernel(s):.2e}")
        print(f"s={s}: surjectivity construction max rel err {check_surjectivity(s):.2e}")
        print(f"s={s}: realization kernel max abs err {check_realization(s):.2e}")
