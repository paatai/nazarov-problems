"""Evidence-only checks for claims B1-B4 (blind reconstruction B).

1. gamma_d closed form versus quadrature; D_d by exact polynomial integration and a fine search.
2. The two-scale family K_eps = {0<=t<=1, |y|_inf <= eps*l(t), 0<=z<=eps^2 t} in R^3 (exact polytope).
3. Thin cones, thin double cones, thin tetrahedra in R^3.
"""
import numpy as np
from math import gamma, pi, sqrt
from scipy.integrate import quad
from polytope3d import centers_and_width, diam, mc_mean_width


def gamma_d(d):
    return gamma(d / 2) / (sqrt(pi) * gamma((d + 1) / 2))


def gamma_d_quad(d):
    # density of u_1 on [-1,1]: c (1-s^2)^((d-3)/2)
    f = lambda s: (1 - s * s) ** ((d - 3) / 2)
    Z = quad(f, -1, 1)[0]
    return quad(lambda s: abs(s) * f(s), -1, 1, points=[0])[0] / Z


def I(j, lam, n):
    # int_0^1 t^j ((1-lam)(1-t)+lam t)^n dt as a sum of positive Beta integrals (stable for large n)
    from math import comb, lgamma, exp, log
    s = 0.0
    for k in range(n + 1):
        if (k > 0 and lam == 0.0) or (k < n and lam == 1.0):
            continue
        lw = log(comb(n, k))
        if n - k > 0:
            lw += (n - k) * log(1 - lam)
        if k > 0:
            lw += k * log(lam)
        lw += lgamma(j + k + 1) + lgamma(n - k + 1) - lgamma(j + n + 2)
        s += exp(lw)
    return s


def f(lam, d):
    n = d - 2
    I0, I1, I2 = I(0, lam, n), I(1, lam, n), I(2, lam, n)
    return I2 / I1 - I1 / I0


def D(d, N=200001):
    lams = np.linspace(0, 1, N)
    vals = np.array([f(l, d) for l in lams]) if N < 5000 else None
    if vals is None:
        # coarse then refine
        lams = np.linspace(0, 1, 2001)
        vals = np.array([f(l, d) for l in lams])
        k = int(vals.argmax())
        lo, hi = lams[max(k - 1, 0)], lams[min(k + 1, len(lams) - 1)]
        fine = np.linspace(lo, hi, 4001)
        fv = np.array([f(l, d) for l in fine])
        k2 = int(fv.argmax())
        return fv[k2], fine[k2]
    k = int(vals.argmax())
    return vals[k], lams[k]


def two_scale_body(lam, eps):
    a, b = 1 - lam, lam  # l(0)=a, l(1)=b
    V = [[0, a * eps, 0], [0, -a * eps, 0], [1, b * eps, 0], [1, -b * eps, 0], [1, b * eps, eps ** 2], [1, -b * eps, eps ** 2]]
    if a == 0:
        V = [v for v in V if v[0] == 1] + [[0, 0, 0]]
    if b == 0:
        V = [[0, a * eps, 0], [0, -a * eps, 0], [1, 0, 0], [1, 0, eps ** 2]]
    return np.array(V, float)


def two_scale_exact_ct(lam, eps):
    """Exact t-coordinates of c and c(dK) for the two-scale body in R^3 (n = d-2 = 1)."""
    n = 1
    I0, I1, I2 = I(0, lam, n), I(1, lam, n), I(2, lam, n)
    l1 = lam
    lp = 2 * lam - 1
    J1, J2 = 0.5, 1 / 3
    s4 = sqrt(1 + eps ** 4)
    sl = sqrt(1 + eps ** 2 * lp ** 2)
    num = (1 + s4) * I1 + l1 ** n * eps ** 2 + n * eps * sl * J2
    den = (1 + s4) * I0 + l1 ** n * eps ** 2 + n * eps * sl * J1
    return I2 / I1, num / den


def cone(eps, N=720, base_center=(1.0, 0, 0)):
    th = 2 * pi * np.arange(N) / N
    B = np.stack([np.full(N, base_center[0]), base_center[1] + eps * np.cos(th), base_center[2] + eps * np.sin(th)], 1)
    return np.vstack([[0, 0, 0], B])


def double_cone(beta, eps, N=720):
    th = 2 * pi * np.arange(N) / N
    B = np.stack([np.full(N, beta), eps * np.cos(th), eps * np.sin(th)], 1)
    return np.vstack([[0, 0, 0], [1, 0, 0], B])


def report(name, V, expect=None):
    c, cb, w, vol, ar = centers_and_width(V)
    r = np.linalg.norm(c - cb) / w
    s = f"{name:48s} |c-cb|={np.linalg.norm(c-cb):.6f} wbar={w:.6f} ratio={r:.6f}"
    if expect is not None:
        s += f"  (limit claimed {expect:.6f})"
    print(s)
    return r


if __name__ == "__main__":
    print("gamma_d: closed form vs quadrature")
    for d in [2, 3, 4, 5, 10, 50]:
        g, gq = gamma_d(d), gamma_d_quad(d)
        print(f"  d={d:3d} gamma={g:.12f} quad={gq:.12f}  sqrt(2/(pi d))={sqrt(2/(pi*d)):.6f}  upper sqrt(2(d+1)/pi)/d={sqrt(2*(d+1)/pi)/d:.6f}")
    print("D_d (max over lam in [0,1] of I2/I1 - I1/I0, l=(1-lam)(1-t)+lam t)")
    for d in [2, 3, 4, 5, 6, 8, 10, 20, 50]:
        Dd, lam = D(d)
        print(f"  d={d:3d} D_d={Dd:.9f} at lam={lam:.6f}   D_d/gamma_d={Dd/gamma_d(d):.6f}  f(l=1)={f(0.5,d):.6f}")
    print("  D_3 closed form 1-sqrt(2/3) =", 1 - sqrt(2 / 3), " lam* = sqrt(3/2)-1 =", sqrt(1.5) - 1)
    print("  M_3 = 2 D_3 = 2-(2/3)sqrt6 =", 2 - 2 / 3 * sqrt(6))

    lam_star = sqrt(1.5) - 1
    print("\nTwo-scale family in R^3 (optimal lam, and lam=0 = tetrahedron)")
    for lam in [lam_star, 0.0, 0.5]:
        for eps in [0.1, 0.03, 0.01, 0.003]:
            V = two_scale_body(lam, eps)
            c, cb, w, vol, ar = centers_and_width(V)
            ct, cbt = two_scale_exact_ct(lam, eps)
            print(f"  lam={lam:.4f} eps={eps:6.3f}: c_t={c[0]:.9f} (exact {ct:.9f}) cb_t={cb[0]:.9f} (exact {cbt:.9f}) "
                  f"|c-cb|/wbar={np.linalg.norm(c-cb)/w:.6f}  wbar={w:.6f} diam={diam(V):.6f}")
        print(f"   -> limit (I2/I1-I1/I0)/gamma_3 = {2*f(lam,3):.6f}")

    print("\nThin circular cones (apex 0, base disk radius eps at t=1)")
    for eps in [0.1, 0.03, 0.01]:
        report(f"cone eps={eps}", cone(eps), 1 / 6)
    print("Thin oblique cone (base centre (1,0.5,0)), limit 1/6")
    for eps in [0.03, 0.01]:
        report(f"oblique cone eps={eps}", cone(eps, base_center=(1.0, 0.5, 0.0)), 1 / 6)
    print("\nThin double cones (base disk radius eps at t=beta)")
    for beta in [0.0, 0.1, 0.25, 0.5, 0.75, 0.9]:
        for eps in [0.01, 0.003]:
            if beta == 0.0:
                V = cone(eps)
                V[:, 0] = 1 - V[:, 0]
            else:
                V = double_cone(beta, eps)
            report(f"double cone beta={beta} eps={eps}", V, abs(2 * beta - 1) / 6)

    print("\nThin tetrahedra")
    for eps in [0.03, 0.01, 0.003]:
        V = np.array([[0, eps, 0], [0, -eps, 0], [1, 0, 0], [1, 0, eps ** 2]], float)
        report(f"two-scale tetra eps={eps}", V, 1 / 3)
    for eps in [0.03, 0.01]:
        V = np.array([[0, eps, 0], [0, -eps, 0], [1, 0, eps], [1, 0, -eps]], float)
        report(f"symmetric tetra eps={eps}", V, 0.0)
        V = np.array([[0, 0, 0], [1, eps, 0], [1, -eps, 0], [1, 0, eps]], float)
        report(f"triangular thin cone eps={eps}", V, 1 / 6)
