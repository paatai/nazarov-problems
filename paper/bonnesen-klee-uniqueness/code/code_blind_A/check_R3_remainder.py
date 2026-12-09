"""Numerical sanity checks of the two analytic facts used in the proof of R3 (evidence only).

For f in P_L (here L = 5) let K_f be the body with h = 1 + f and
    E(f)(u) = M_{K_f}(u) - P_{K_f}(u) + (1/2) V_f(u)          (the remainder of the second-order defect formula).
Checked:
  (i)   E(f_e + phi) = E(f_e - phi)  (K_{f_e - phi} = -K_{f_e + phi});
  (ii)  E(s f) / s^3 stays bounded as s -> 0 (2-jet of E at 0 vanishes);
  (iii) key estimate of the proof: for phi_1, phi_2 odd with a = phi_1 + phi_2, b = phi_1 - phi_2,
            sup_u |E(f_e + phi_1) - E(f_e + phi_2)|  <=  C eps ||a|| ||b||,
        uniformly in the size rho of the odd parts (rho << eps is the regime where the bare O(eps^3) bound is useless).
        Also compared with the main term ||B(a,b)||_inf = ||V_phi1 - V_phi2||_inf.
Sections: support function of K_f cap {x.u = t} in direction w by p = min_alpha (1 + F(alpha) - t sin alpha)/cos alpha,
F(alpha) = f(cos alpha w + sin alpha u) (Newton), derivative p' = <grad_S f(n*), tau>; area = (1/2) int (p^2 - p'^2) (trapezoid);
M = max_t area (bounded Brent).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize_scalar

rng = np.random.default_rng(7)
NTH = 160


def rand_isotropic(n):
    out = []
    for _ in range(n):
        q, _ = np.linalg.qr(rng.standard_normal((3, 2)))
        out.append(q[:, 0] + 1j * q[:, 1])
    return np.array(out)


class Poly:
    """f = sum over components (k, a_j, c_j) of Re sum_j c_j (a_j . x)^k restricted to S^2 (each component in H_k)."""

    def __init__(self, comps):
        self.comps = comps          # list of (k, a (J,3) complex, c (J,) complex)

    def scaled(self, s):
        return Poly([(k, a, s * c) for (k, a, c) in self.comps])

    def __add__(self, other):
        return Poly(self.comps + other.comps)

    def antipodal(self):
        return Poly([(k, a, ((-1) ** k) * c) for (k, a, c) in self.comps])

    def val(self, x):
        out = 0.0
        for k, a, c in self.comps:
            out = out + np.real(((x @ a.T) ** k) @ c)
        return out

    def grad(self, x):
        out = 0.0
        for k, a, c in self.comps:
            if k == 0:
                continue
            out = out + np.real((k * (x @ a.T) ** (k - 1) * c) @ a)
        return out

    def along(self, w, u, alpha):
        """F, F', F'' of alpha -> f(cos alpha w + sin alpha u), vectorised over rows of w and alpha."""
        F = np.zeros(alpha.shape); F1 = np.zeros(alpha.shape); F2 = np.zeros(alpha.shape)
        ca, sa = np.cos(alpha)[:, None], np.sin(alpha)[:, None]
        for k, a, c in self.comps:
            A = w @ a.T
            Bv = (u @ a.T)[None, :]
            s = A * ca + Bv * sa
            s1 = -A * sa + Bv * ca
            if k == 0:
                F = F + np.real(np.ones_like(s) @ c)
                continue
            F = F + np.real((s ** k) @ c)
            F1 = F1 + np.real((k * s ** (k - 1) * s1) @ c)
            t2 = (k * (k - 1) * s ** (k - 2) * s1 ** 2 if k >= 2 else 0.0) - k * s ** k
            F2 = F2 + np.real(t2 @ c)
        return F, F1, F2


def rand_component(k, J=None):
    J = J or (2 * k + 3)
    return (k, rand_isotropic(J), rng.standard_normal(J) + 1j * rng.standard_normal(J))


X_Q, W_Q = None, None


def l2norm(f):
    global X_Q, W_Q
    if X_Q is None:
        z, wz = leggauss(24)
        nphi = 50
        phi = 2 * np.pi * np.arange(nphi) / nphi
        Z, PHI = np.meshgrid(z, phi, indexing="ij")
        R = np.sqrt(1 - Z ** 2)
        X_Q = np.stack([R * np.cos(PHI), R * np.sin(PHI), Z], -1).reshape(-1, 3)
        W_Q = (wz[:, None] * np.full(nphi, 2 * np.pi / nphi)[None, :]).reshape(-1)
    return np.sqrt(np.sum(W_Q * f.val(X_Q) ** 2))


def normalized(f, r):
    return f.scaled(r / l2norm(f))


def frame(u):
    t = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = t - (t @ u) * u
    e1 /= np.linalg.norm(e1)
    return e1, np.cross(u, e1)


def circle(u):
    e1, e2 = frame(u)
    th = 2 * np.pi * np.arange(NTH) / NTH
    w = np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2
    tau = -np.sin(th)[:, None] * e1 + np.cos(th)[:, None] * e2
    return w, tau


def section_area(f, u, t, w, tau):
    alpha = np.full(len(w), np.arcsin(t))
    for _ in range(40):
        F, F1, F2 = f.along(w, u, alpha)
        ca, sa = np.cos(alpha), np.sin(alpha)
        sec, tan = 1 / ca, sa / ca
        num = 1 + F - t * sa
        G1 = (F1 - t * ca) * sec + num * sec * tan
        G2 = (F2 + t * sa) * sec + 2 * (F1 - t * ca) * sec * tan + num * (sec * tan ** 2 + sec ** 3)
        step = G1 / G2
        alpha = alpha - step
        if np.max(np.abs(step)) < 1e-15:
            break
    F, _, _ = f.along(w, u, alpha)
    p = (1 + F - t * np.sin(alpha)) / np.cos(alpha)
    n = np.cos(alpha)[:, None] * w + np.sin(alpha)[:, None] * u
    dp = np.sum(f.grad(n) * tau, axis=1)
    return 0.5 * (2 * np.pi / NTH) * np.sum(p ** 2 - dp ** 2)


def M_P_V(f, u):
    w, tau = circle(u)
    res = minimize_scalar(lambda t: -section_area(f, u, t, w, tau), bounds=(-0.25, 0.25),
                          method="bounded", options={"xatol": 1e-11})
    M = -res.fun
    fw = f.val(w)
    dtau = np.sum(f.grad(w) * tau, axis=1)
    P = 0.5 * (2 * np.pi / NTH) * np.sum((1 + fw) ** 2 - dtau ** 2)
    du = f.grad(w) @ u
    V = (2 * np.pi / NTH) * np.sum((du - du.mean()) ** 2)
    return M, P, V


def E(f, U):
    return np.array([m - p + 0.5 * v for (m, p, v) in (M_P_V(f, u) for u in U)])


def Bsup(a, b, U):
    out = 0.0
    for u in U:
        w, _ = circle(u)
        da, db = a.grad(w) @ u, b.grad(w) @ u
        ds = 2 * np.pi / NTH
        out = max(out, abs(ds * np.sum(da * db) - ds * da.sum() * ds * db.sum() / (2 * np.pi)))
    return out


def main():
    U = rng.standard_normal((10, 3))
    U /= np.linalg.norm(U, axis=1, keepdims=True)
    ge = Poly([rand_component(0, 1), rand_component(2), rand_component(4)])
    go = Poly([rand_component(3), rand_component(5)])
    eta0 = Poly([rand_component(3), rand_component(5)])
    lines = []

    fe = normalized(ge, 0.08)
    ph = normalized(go, 0.03)
    d = np.max(np.abs(E(fe + ph, U) - E(fe + ph.scaled(-1.0), U)))
    lines.append(f"(i) evenness: max_u |E(f_e+phi) - E(f_e-phi)| = {d:.2e}   (|f_e|=0.08, |phi|=0.03; |E| itself ~ "
                 f"{np.max(np.abs(E(fe + ph, U))):.2e})")

    lines.append("(ii) cubic remainder: g = random element of H_0+...+H_5, |g|_L2 = 1")
    g = normalized(Poly([rand_component(k) for k in range(0, 6)]), 1.0)
    for s in [0.04, 0.02, 0.01, 0.005]:
        e = np.max(np.abs(E(g.scaled(s), U)))
        lines.append(f"     s={s:<6} max_u|E(s g)| / s^3 = {e / s ** 3:.4f}")

    lines.append("(iii) key estimate.  f_1 = f_e + phi_1, f_2 = f_e + phi_2, a = phi_1+phi_2, b = phi_1-phi_2 (L2 norms).")
    lines.append("      ratio1 = sup|E(f_1)-E(f_2)| / (eps |a||b|),  ratio2 = sup|E(f_1)-E(f_2)| / sup|B(a,b)|,"
                 "  naive = eps^2 * min(|a|,|b|) (first-derivative bound)")
    for branch in ["minus", "plus"]:
        for eps in [0.1, 0.05, 0.025]:
            fe = normalized(ge, eps)
            for rho in [1e-2, 1e-3]:
                phi1 = normalized(go, rho)
                eta = normalized(eta0, rho / 10)
                phi2 = (phi1.scaled(-1.0) + eta) if branch == "minus" else (phi1 + eta)
                a, b = phi1 + phi2, phi1 + phi2.scaled(-1.0)
                na, nb = l2norm(a), l2norm(b)
                dE = np.max(np.abs(E(fe + phi1, U) - E(fe + phi2, U)))
                bs = Bsup(a, b, U)
                lines.append(f"  {branch:5s} eps={eps:<6} rho={rho:<6} |a|={na:.2e} |b|={nb:.2e}  sup|dE|={dE:.3e}  "
                             f"ratio1={dE / (eps * na * nb):.4f}  ratio2={dE / bs:.2e}  naive/sup|dE|={eps ** 2 * min(na, nb) / dE:.1f}")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
