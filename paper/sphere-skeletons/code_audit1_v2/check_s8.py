"""Spot checks of Section 8 (three points) of paper/sphere-skeletons, v2.

Evidence only (floating point, no interval arithmetic). Single-threaded numpy.
Usage: python3 check_s8.py [seed] [n_chamber]
"""
import sys
import numpy as np

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
NCH = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
om = np.exp(2j * np.pi / 3)
ZETA_C = np.array([1, om, om ** 2])


def W(w):
    """Inverse of x -> (x1 + i x2)/(1 - x3); w = inf maps to e3."""
    if np.isinf(w):
        return np.array([0.0, 0.0, 1.0])
    r2 = abs(w) ** 2
    return np.array([2 * w.real, 2 * w.imag, r2 - 1]) / (1 + r2)


def chart(x):
    return complex(x[0], x[1]) / (1 - x[2])


ZETA = np.array([W(z) for z in ZETA_C])


def P(x, v):
    return v - np.dot(v, x) * x


def rand_sphere(n):
    v = rng.normal(size=(n, 3))
    return v / np.linalg.norm(v, axis=1)[:, None]


def X_conf(A, x):
    """X_A = -grad_S U_A, U_A = sum log|x - a|."""
    return -P(x, sum((x - a) / np.dot(x - a, x - a) for a in A))


def X_par(c, x):
    """X_c = -grad_S U_c, U_c = sum log|x - zeta_k| - 3/2 log(1 - c.x)."""
    g = sum((x - z) / np.dot(x - z, x - z) for z in ZETA) + 1.5 * c / (1 - np.dot(c, x))
    return -P(x, g)


def U_conf(A, x):
    return sum(np.log(np.linalg.norm(x - a)) for a in A)


def U_par(c, x):
    return sum(np.log(np.linalg.norm(x - z)) for z in ZETA) - 1.5 * np.log(1 - np.dot(c, x))


def hA(zs, z):
    p = np.poly(zs)
    return z - len(zs) * np.polyval(p, z) / np.polyval(np.polyder(p), z)


worst = {}


def rec(key, val):
    worst[key] = max(worst.get(key, 0.0), float(val))


# 1. Proposition 8.1: X_A(x) = (N/2) P_x(y)/(1 - x.y), y = h_A(x)
for N in (3, 4, 5):
    for _ in range(200):
        A = rand_sphere(N)
        x = rand_sphere(1)[0]
        y = W(hA([chart(a) for a in A], chart(x)))
        lhs = X_conf(A, x)
        rhs = 0.5 * N * P(x, y) / (1 - np.dot(x, y))
        rec("Prop 8.1 gradient formula (rel)", np.linalg.norm(lhs - rhs) / np.linalg.norm(lhs))


# 2. Proposition 8.4(a),(b) and Lemma 8.3
def mob_to_0_1_inf(p1, p2, p3):
    return np.array([[p2 - p3, -p1 * (p2 - p3)], [p2 - p1, -p3 * (p2 - p1)]], dtype=complex)


def apply(M, w):
    return (M[0, 0] * w + M[0, 1]) / (M[1, 0] * w + M[1, 1])


for _ in range(300):
    A = rand_sphere(3)
    zs = [chart(a) for a in A]
    M = np.linalg.inv(mob_to_0_1_inf(*zs)) @ mob_to_0_1_inf(*ZETA_C)
    M = M / np.sqrt(np.linalg.det(M))
    al, be, ga, de = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    X0 = 0.5 * (abs(al) ** 2 + abs(be) ** 2 + abs(ga) ** 2 + abs(de) ** 2)
    X3 = 0.5 * (abs(be) ** 2 + abs(de) ** 2 - abs(al) ** 2 - abs(ga) ** 2)
    X12 = -(np.conj(al) * be + np.conj(ga) * de)
    c = np.array([X12.real, X12.imag, X3]) / X0
    rec("mu_A(zeta_k) = a_k", max(abs(apply(M, ZETA_C[k]) - zs[k]) for k in range(3)))
    rec("X0 = (1-|c|^2)^(-1/2)", abs(X0 - (1 - c @ c) ** -0.5))
    diffs = []
    for xi in rand_sphere(6):
        w = chart(xi)
        mw = apply(M, w)
        dmu = 1 / (ga * w + de) ** 2
        sharp = abs(dmu) * (1 + abs(w) ** 2) / (1 + abs(mw) ** 2)
        rec("Prop 8.4(a) mu^# formula (rel)", abs(sharp - np.sqrt(1 - c @ c) / (1 - c @ xi)) / sharp)
        diffs.append(U_conf(A, W(mw)) - U_par(c, xi))
        rec("Lemma 8.3 h_A(mu_A(w)) = mu_A(1/w^2) (chordal)",
            np.linalg.norm(W(hA(zs, mw)) - W(apply(M, 1 / w ** 2))))
    rec("Prop 8.4(b) U_A o mu_A - U_c constant", np.ptp(diffs))


# 3. Lemma 8.9 (crossing formula on the mirror circles)
n60 = np.array([-np.sqrt(3) / 2, 0.5, 0.0])
n120 = np.array([-np.sqrt(3) / 2, -0.5, 0.0])
planes = {"Pi_C": np.array([0, 0, 1.0]), "Pi_0": np.array([0, 1.0, 0]), "Pi_60": n60, "Pi_120": n120}
for _ in range(200):
    c = rand_sphere(1)[0] * rng.uniform(0, 0.99) ** (1 / 3)
    for name, n in planes.items():
        e1 = np.cross(n, [0.3, 0.7, 0.2]); e1 /= np.linalg.norm(e1); e2 = np.cross(n, e1)
        t = rng.uniform(0, 2 * np.pi)
        xi = np.cos(t) * e1 + np.sin(t) * e2
        if min(np.linalg.norm(xi - z) for z in ZETA) < 1e-3:
            continue
        lhs = n @ X_par(c, xi)
        rhs = -1.5 * (n @ c) / (1 - c @ xi)
        rec("Lemma 8.9 n.X_c formula", abs(lhs - rhs) / (1 + abs(rhs)))


def in_ch(c):
    return c[2] > 0 and c[1] > 0 and np.sqrt(3) * c[0] - c[1] > 0 and c @ c < 1


def k_of(w):
    r = abs(w)
    return 2 * r * (1 + r ** 2) / (1 + r ** 4)


def hess_u(c, w, h=1e-4):
    """Hessian of U_c in the conformal chart w (|w| <= 1) or v = 1/w (|w| > 1)."""
    inv = abs(w) > 1

    def u(x, y):
        z = complex(x, y)
        return U_par(c, W(1 / z if inv else z))

    if inv:
        w = 1 / w
    x, y = w.real, w.imag
    fxx = (u(x + h, y) - 2 * u(x, y) + u(x - h, y)) / h ** 2
    fyy = (u(x, y + h) - 2 * u(x, y) + u(x, y - h)) / h ** 2
    fxy = (u(x + h, y + h) - u(x + h, y - h) - u(x - h, y + h) + u(x - h, y - h)) / (4 * h ** 2)
    return np.array([[fxx, fxy], [fxy, fyy]])


# 4. Lemmas 8.8(c) and 8.10: fold points
mism = 0
for _ in range(2000):
    w = complex(*rng.uniform(-3, 3, 2))
    if abs(w) < 1e-3 or min(abs(w - z) for z in ZETA_C) < 1e-3:
        continue
    xi, eta = W(w), W(1 / w ** 2)
    k = k_of(w)
    cs = (k * xi + eta) / (1 + k)
    in_s0in = abs(w) < 1 and 0 < np.angle(w) < np.pi / 3
    mism += in_ch(cs) != in_s0in
    if in_s0in and abs(w) < 0.97 and min(abs(w - z) for z in ZETA_C) > 0.05:
        rec("Lemma 8.8: |X_c*(w)(w)|", np.linalg.norm(X_par(cs, xi)))
        H = hess_u(cs, w)
        ev = np.linalg.eigvalsh(H)
        rec("Lemma 8.8(c): |small eig|/|large eig| at fold", min(abs(ev)) / max(abs(ev)))
        rec("Lemma 8.12: large eig at fold is negative (max of large eig)", -1 if ev.min() < 0 else 1)
        for lam, kind in ((0.5 / (1 + k), "max"), (0.5 + 0.5 / (1 + k), "saddle")):
            c = (1 - lam) * xi + lam * eta
            ev = np.linalg.eigvalsh(hess_u(c, w))
            ok = (ev.max() < 0) if kind == "max" else (ev.min() < 0 < ev.max())
            rec("Lemma 8.8(c) max/saddle on the two sides of c*: failures", 0 if ok else 1)
rec("Lemma 8.10: c*(w) in Ch <=> w in S0in, mismatches", mism)


# 5. Theorem 8.14: positions of the critical points for random c in Ch
def crit_points(c):
    """Fixed points of w -> conj(g(w)), g(w) = (conj(b) - beta w^2)/(alpha - b w^2)."""
    b, al, be = complex(c[0], c[1]), 1 - c[2], 1 + c[2]
    N1 = np.array([-be, 0, np.conj(b)])
    D1 = np.array([-b, 0, al])
    num = np.polysub(b * np.polymul(D1, D1) - be * np.polymul(N1, N1),
                     np.polymul([1, 0], al * np.polymul(D1, D1) - np.conj(b) * np.polymul(N1, N1)))
    out = []
    for w in np.roots(num):
        g = np.polyval(N1, w) / np.polyval(D1, w)
        if abs(np.conj(g) - w) < 1e-6 * (1 + abs(w)):
            out.append(w)
    return out


def region(w):
    t = np.angle(w) % (2 * np.pi)
    j = int(t // (np.pi / 3))
    return j, ("in" if abs(w) < 1 else "out"), t


stats = {"samples": 0, "fail": 0, "M=1": 0, "M=2": 0, "maxres": 0.0}
fails = []
while stats["samples"] < NCH:
    c = rng.uniform(-1, 1, 3)
    if not in_ch(c):
        continue
    stats["samples"] += 1
    cps = crit_points(c)
    for w in cps:
        stats["maxres"] = max(stats["maxres"], np.linalg.norm(X_par(c, W(w))))
    kinds = []
    for w in cps:
        ev = np.linalg.eigvalsh(hess_u(c, w))
        kinds.append("max" if ev.max() < 0 else ("saddle" if ev.min() < 0 < ev.max() else "degen"))
    reg = [region(w) for w in cps]
    s0out = [kd for (j, io, t), kd in zip(reg, kinds) if j == 0 and io == "out"]
    s2in = [(kd, t) for (j, io, t), kd in zip(reg, kinds) if j == 2 and io == "in"]
    s5in = [kd for (j, io, t), kd in zip(reg, kinds) if j == 5 and io == "in"]
    s0in = sorted(kd for (j, io, t), kd in zip(reg, kinds) if j == 0 and io == "in")
    others = len(cps) - len(s0out) - len(s2in) - len(s5in) - len(s0in)
    ok = (s0out == ["max"] and len(s2in) == 1 and s2in[0][0] == "saddle"
          and 5 * np.pi / 6 < s2in[0][1] < np.pi and s5in == ["saddle"] and others == 0
          and s0in in ([], ["max", "saddle"]))
    if not ok:
        stats["fail"] += 1
        fails.append((c.round(4).tolist(), len(cps), list(zip(kinds, [r[:2] for r in reg]))))
    else:
        stats["M=1" if not s0in else "M=2"] += 1

# 6. Proposition 8.23(c): wall Pi_60
wall = {"five": 0, "order_ok": 0, "s2s5_mirror_ok": 0}
d60 = np.exp(1j * np.pi / 3)
for _ in range(4000):
    s, c3 = rng.uniform(0, 1, 2)
    c = s * np.array([0.5, np.sqrt(3) / 2, 0]) + c3 * np.array([0, 0, 1.0])
    if c @ c >= 0.999 or s < 1e-3:
        continue
    cps = crit_points(c)
    if len(cps) != 5:
        continue
    wall["five"] += 1
    kinds = ["max" if np.linalg.eigvalsh(hess_u(c, w)).max() < 0 else "saddle" for w in cps]
    on_ray = [(abs(w), kd) for w, kd in zip(cps, kinds) if abs(np.angle(w) - np.pi / 3) < 1e-6]
    on_ray.sort()
    if [kd for _, kd in on_ray] == ["max", "saddle", "max"] and on_ray[0][0] < 1 < on_ray[2][0]:
        wall["order_ok"] += 1
    rest = [w for w in cps if abs(np.angle(w) - np.pi / 3) >= 1e-6]
    if len(rest) == 2 and abs(om * np.conj(rest[0]) - rest[1]) < 1e-6:
        wall["s2s5_mirror_ok"] += 1

for key, val in worst.items():
    print(f"{key}: {val:.2e}")
print("Theorem 8.14 chamber samples:", stats)
for f in fails[:5]:
    print("  failure:", f)
print("Proposition 8.23(c) wall Pi_60:", wall)
