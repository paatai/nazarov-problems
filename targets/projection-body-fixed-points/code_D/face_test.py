"""Numerical test [numerical] of the face structure in constructor C's Lemma 2.1 (n = 3).

Model body of type (P_3), not a fixed point:
    K = Z + C_1 + C_2 + C_3 + sum_l s_l I_l,
    Z = diag(z_1, z_2, z_3) B^3 (ellipsoid: zonoid with diffuse generating measure),
    C_l = ellipse in E_l = e_l^perp with semi-axes w^l_m along e_m (m != l),
    I_l = [-e_l, e_l].
Lemma 2.1 predicts that F(Pi K, e_i) is a translate of G_i + A_j I_j + A_k I_k with G_i = 4 s_i J_i N_i,
N_i = Z|E_i + C_i, A_j = |F(K, e_j)|.  Hence for unit v = cos(t) e_j + sin(t) e_k in E_i the one-sided
directional derivative of h_{Pi K} at e_i is
    D_i(v) = 4 s_i h_{N_i}(J_i^{-1} v) + A_j |cos t| + A_k |sin t|.
We compute h_{Pi K}(u) = |K|u^perp| by adaptive quadrature of (1/2) int (p^2 - p'^2) over the circle of
u^perp (p = support function of the shadow) and compare finite-difference derivatives with D_i(v).
"""
import math
import numpy as np
from scipy.integrate import quad

z = np.array([0.7, 1.1, 0.9])
s = np.array([1.0, 1.3, 0.8])
W = {(0, 1): 0.5, (0, 2): 0.8, (1, 0): 0.6, (1, 2): 0.4, (2, 0): 0.9, (2, 1): 0.3}


def oth(i):
    return [m for m in range(3) if m != i]


def hK_grad(n):
    """support function of K at n (any vector) and its gradient"""
    hz = math.sqrt(sum((z[m] * n[m]) ** 2 for m in range(3)))
    h = hz
    g = np.array([z[m] ** 2 * n[m] for m in range(3)]) / hz
    for l in range(3):
        hc = math.sqrt(sum((W[(l, m)] * n[m]) ** 2 for m in oth(l)))
        h += hc
        if hc > 0:
            gc = np.zeros(3)
            for m in oth(l):
                gc[m] = W[(l, m)] ** 2 * n[m] / hc
            g = g + gc
        h += s[l] * abs(n[l])
        g[l] += s[l] * np.sign(n[l])
    return h, g


def shadow_area(u):
    u = np.asarray(u, float)
    u = u / np.linalg.norm(u)
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    f1 = a - np.dot(a, u) * u
    f1 /= np.linalg.norm(f1)
    f2 = np.cross(u, f1)

    def integrand(t):
        n = math.cos(t) * f1 + math.sin(t) * f2
        dn = -math.sin(t) * f1 + math.cos(t) * f2
        h, g = hK_grad(n)
        dp = float(np.dot(g, dn))
        return 0.5 * (h * h - dp * dp)

    br = set()
    for l in range(3):
        el = np.zeros(3)
        el[l] = 1
        t0 = math.atan2(np.dot(el, f2), np.dot(el, f1))   # closest point to e_l
        t1 = math.atan2(np.dot(el, f1), -np.dot(el, f2))  # zero of n_l
        for t in (t0, t0 + math.pi, t1, t1 + math.pi):
            br.add(t % (2 * math.pi))
    pts = sorted(br) + [2 * math.pi]
    pts = [0.0] + pts if pts[0] > 0 else pts
    tot = 0.0
    for x0, x1 in zip(pts[:-1], pts[1:]):
        if x1 - x0 < 1e-15:
            continue
        val, _ = quad(integrand, x0, x1, epsabs=1e-14, epsrel=1e-13, limit=400)
        tot += val
    return tot


def hPiK(u):
    u = np.asarray(u, float)
    return np.linalg.norm(u) * shadow_area(u)


def A(i):
    j, k = oth(i)
    a = math.pi * W[(i, j)] * W[(i, k)]
    return a + 4 * s[j] * W[(i, k)] + 4 * s[k] * W[(i, j)] + 4 * s[j] * s[k]


def hN(i, x, y):
    """support of N_i = Z|E_i + C_i at x e_j + y e_k"""
    j, k = oth(i)
    return math.hypot(z[j] * x, z[k] * y) + math.hypot(W[(i, j)] * x, W[(i, k)] * y)


def predicted(i, t):
    j, k = oth(i)
    return 4 * s[i] * hN(i, math.sin(t), -math.cos(t)) + A(j) * abs(math.cos(t)) + A(k) * abs(math.sin(t))


EPS = (4e-3, 2e-3, 1e-3, 5e-4, 2.5e-4, 1.25e-4)


def extrapolate(eps, fd):
    """least-squares fit fd(eps) = D + alpha eps log eps + beta eps + gamma eps^2; returns D"""
    M = np.array([[1.0, e * math.log(e), e, e * e] for e in eps])
    sol, *_ = np.linalg.lstsq(M, np.array(fd), rcond=None)
    return sol[0]


def main():
    import warnings
    warnings.simplefilter("error")
    worst = 0.0
    for i in range(3):
        j, k = oth(i)
        ei = np.zeros(3)
        ei[i] = 1
        h0 = hPiK(ei)
        for t in (0.0, math.pi / 2, math.pi / 6, 1.0, 2.3, 4.0):
            v = np.zeros(3)
            v[j], v[k] = math.cos(t), math.sin(t)
            pred = predicted(i, t)
            fd = [(hPiK(ei + eps * v) - h0) / eps for eps in EPS]
            D = extrapolate(EPS, fd)
            rel = abs(D - pred) / pred
            worst = max(worst, rel)
            print(f"i={i+1} t={t:.4f}  predicted={pred:.8f}  extrapolated={D:.8f}  "
                  f"rel.err={rel:.1e}  (raw FD at 1.25e-4: {fd[-1]:.6f})")
    print("worst relative error (faces at e_i):", f"{worst:.1e}")

    # faces at other directions: u in E_i generic -> face is a translate of A_i I_i;
    # u off the three circles -> face is a point (W and the G_l charge no further great circle)
    worst2 = 0.0

    def centered(u, v):
        h0 = hPiK(u)
        fdp = [(hPiK(u + e * v) - h0) / e for e in EPS]
        fdm = [(hPiK(u - e * v) - h0) / e for e in EPS]
        return 0.5 * (extrapolate(EPS, fdp) + extrapolate(EPS, fdm))

    rng = np.random.default_rng(1)
    for i in range(3):
        j, k = oth(i)
        for _ in range(2):
            th = rng.uniform(0.2, 1.3)
            u = np.zeros(3)
            u[j], u[k] = math.cos(th), math.sin(th)
            ei = np.zeros(3)
            ei[i] = 1
            tang = np.cross(ei, u)
            r1 = abs(centered(u, ei) - A(i)) / A(i)
            r2 = abs(centered(u, tang)) / A(i)
            worst2 = max(worst2, r1, r2)
            print(f"u in E_{i+1} (angle {th:.3f}): width/2 along e_{i+1} rel.err={r1:.1e}; along e_{i+1} x u: {r2:.1e}")
    for _ in range(3):
        u = rng.normal(size=3)
        u /= np.linalg.norm(u)
        v = np.cross(u, rng.normal(size=3))
        v /= np.linalg.norm(v)
        r = abs(centered(u, v)) / A(0)
        worst2 = max(worst2, r)
        print(f"generic u={np.round(u, 3)}: half-width of face {r:.1e} (should be 0)")
    print("worst (other faces):", f"{worst2:.1e}")
    print("PASS" if max(worst, worst2) < 1e-5 else "FAIL")


if __name__ == "__main__":
    main()
