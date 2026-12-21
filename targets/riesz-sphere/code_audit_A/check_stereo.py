"""Lemma 4 identities, the area formula, and U_sigma(S^m) = 2^{m+1-s}/c_{m,alpha} (so that Lemma 5 with f = 1
is exactly the paper identity (I0)/(I1) at t = 1).  Evidence only."""
import numpy as np
import mpmath as mp

rng = np.random.default_rng(20261221)


def Psi_m(x):
    return x[..., :-1] / (1.0 - x[..., -1:])


def Phi_m(xi):
    n2 = np.sum(xi ** 2, axis=-1, keepdims=True)
    return np.concatenate([2.0 * xi, n2 - 1.0], axis=-1) / (1.0 + n2)


def random_sphere(n, m):
    v = rng.standard_normal((n, m + 1))
    return v / np.linalg.norm(v, axis=1, keepdims=True)


print("== Lemma 4 identities on S^m, random points (m = 2, 3, 5) ==")
for m in (2, 3, 5):
    Npole = np.zeros(m + 1)
    Npole[-1] = 1.0
    x = random_sphere(4000, m)
    y = random_sphere(4000, m)
    px, py = Psi_m(x), Psi_m(y)
    lhs = np.linalg.norm(px - py, axis=1)
    rhs = 2.0 * np.linalg.norm(x - y, axis=1) / (np.linalg.norm(x - Npole, axis=1) * np.linalg.norm(y - Npole, axis=1))
    e1 = np.max(np.abs(lhs / rhs - 1.0))
    e2 = np.max(np.abs(Phi_m(px) - x))
    lam = 2.0 / (1.0 + np.sum(px ** 2, axis=1))
    e3 = np.max(np.abs(lam - np.linalg.norm(x - Npole, axis=1) ** 2 / 2.0))
    # conformality: dPhi^T dPhi = lam^2 I (central differences)
    xi0 = 3.0 * rng.standard_normal((50, m))
    h = 1e-6
    err_conf = 0.0
    for p in xi0:
        J = np.stack([(Phi_m(p + h * np.eye(m)[j]) - Phi_m(p - h * np.eye(m)[j])) / (2 * h) for j in range(m)], axis=1)
        lam0 = 2.0 / (1.0 + p @ p)
        err_conf = max(err_conf, np.max(np.abs(J.T @ J / lam0 ** 2 - np.eye(m))))
    print(f"m={m}: max rel err |Psi x-Psi y| identity {e1:.2e}; |Phi(Psi x)-x| {e2:.2e}; "
          f"lambda=|x-N|^2/2 {e3:.2e}; conformality {err_conf:.2e}")

print("\n== area formula on S^2: int_S h dsigma = int_{R^2} h(Phi) lambda^2 (h = exp(y.a)) ==")
a = np.array([0.3, -0.5, 0.8])
exact = 4.0 * np.pi * np.sinh(np.linalg.norm(a)) / np.linalg.norm(a)
f2 = lambda r, ph: (np.exp(Phi_m(np.stack([r * np.cos(ph), r * np.sin(ph)], -1)) @ a)
                    * (2.0 / (1.0 + r ** 2)) ** 2 * r)
val = mp.quad(lambda r, ph: float(f2(np.array(float(r)), np.array(float(ph)))), [0, 1, 10, mp.inf], [0, mp.pi, 2 * mp.pi])
print(f"exact {exact:.12f}  planar {float(val):.12f}  rel err {abs(float(val) / exact - 1):.2e}")

print("\n== U_sigma(S^m) = 2^{m+1-s}/c_{m,alpha}, alpha = m+1-s, c_{m,alpha} = Gamma((m+alpha)/2)/(pi^{m/2} Gamma(alpha/2)) ==")
mp.mp.dps = 30
worst = 0
for m in (2, 3, 4, 6):
    for s in (0.3, 0.9, 1.2, 1.5, 1.9, m - 0.5, m - 0.05):
        if not (0 < s < m):
            continue
        area = 2 * mp.pi ** (mp.mpf(m) / 2) / mp.gamma(mp.mpf(m) / 2)
        Us = area * mp.quad(lambda th: (2 * mp.sin(th / 2)) ** (1 - s) * mp.sin(th) ** (m - 1), [0, mp.pi])
        al = m + 1 - s
        c = mp.gamma((m + al) / 2) / (mp.pi ** (mp.mpf(m) / 2) * mp.gamma(al / 2))
        rel = abs(Us / (mp.mpf(2) ** (m + 1 - s) / c) - 1)
        worst = max(worst, rel)
        print(f"m={m} s={s:5.2f}: U_sigma={float(Us):.12g}  2^(m+1-s)/c={float(mp.mpf(2) ** (m + 1 - s) / c):.12g}  rel {float(rel):.1e}")
print(f"worst rel err {float(worst):.1e}")
print("For f = 1: g = 2^{m+1-s}(1+|eta|^2)^{(s-1)/2-m} = U_sigma P_1, so Lemma 5(b) and (5.1) are (I0), (I1) at t = 1.")
