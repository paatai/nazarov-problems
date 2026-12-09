"""Paper audit 2 (N110): independent check of Theorem B, Corollary 5.4, Lemma 5.8 and Corollary 5.9.

Method (primal, different from the paper's dual/support-function proof and from the three scripts in code/):
  * K has support function H(x) = |x| (1 + eps*fbar(x)), fbar the 0-homogeneous extension of phi.
  * The section L_t = K cap (u^perp + t u) is described by its RADIAL function about the point t u:
        r_t(w) = inf_{a,b} [ H(w + a u + b tau) - t a ],   tau = u x w,
    (tu + r w lies in K iff <tu + r w, y> <= H(y) for all y with <w,y> = 1). The 2-d convex
    minimization is solved by Newton's method, vectorized over the angle.
  * A_K(u,t) = (1/2) int r_t^2 dtheta (trapezoid rule, spectrally accurate); M_K = max_t A_K (Brent).
  * P_K(u) = (1/2) int rho^2 with rho(w) = inf_b H(w + b tau), the radial function of K|u^perp
    (NOT the formula (1/2) int (p^2 - p'^2) of Lemma 5.2).
  * rho_K(v) = inf_{a,b} H(v + a e1 + b e2) (radial function of K).
Outputs ratios that the paper predicts to stay bounded as eps -> 0.
"""
import numpy as np
import sympy as sp
from scipy.optimize import minimize_scalar

X, Y, Z = sp.symbols('x y z', real=True)
r = sp.sqrt(X**2 + Y**2 + Z**2)
sx, sy, sz = X / r, Y / r, Z / r
# test function: odd cubic (P_3 zonal), even quadratic, a degree-5 monomial mix, and a non-polynomial term
phi = (sp.Rational(1, 2) * (5 * sz**3 - 3 * sz) + sp.Rational(7, 10) * sx * sy
       - sp.Rational(1, 2) * sx**3 * sy**2 + sp.Rational(3, 10) * sp.exp(sp.Rational(4, 5) * (0.6 * sx - 0.8 * sy)))
grad = [sp.diff(phi, v) for v in (X, Y, Z)]
hess = [[sp.diff(g, v) for v in (X, Y, Z)] for g in grad]
f_num = sp.lambdify((X, Y, Z), phi, 'numpy')
g_num = sp.lambdify((X, Y, Z), grad, 'numpy')
h_num = sp.lambdify((X, Y, Z), hess, 'numpy')


def fvals(P):
    """phi, grad phibar, Hess phibar at points P (..., 3) (any nonzero points)."""
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    one = np.ones_like(x)
    f = f_num(x, y, z) * one
    g = np.stack([gi * one for gi in g_num(x, y, z)], -1)
    hm = h_num(x, y, z)
    Hm = np.stack([np.stack([hm[i][j] * one for j in range(3)], -1) for i in range(3)], -2)
    return f, g, Hm


def H_derivs(P, eps):
    """H, grad H, Hess H at points P for H = |x|(1 + eps fbar)."""
    f, g, Hm = fvals(P)
    rr = np.linalg.norm(P, axis=-1)
    n = P / rr[..., None]
    Hv = rr * (1 + eps * f)
    gH = (1 + eps * f)[..., None] * n + eps * rr[..., None] * g
    I = np.eye(3)
    proj = (I - n[..., :, None] * n[..., None, :]) / rr[..., None, None]
    HH = ((1 + eps * f)[..., None, None] * proj
          + eps * (n[..., :, None] * g[..., None, :] + g[..., :, None] * n[..., None, :])
          + eps * rr[..., None, None] * Hm)
    return Hv, gH, HH


def frame(u, N):
    u = u / np.linalg.norm(u)
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - u * (a @ u); e1 /= np.linalg.norm(e1)
    e2 = np.cross(u, e1)
    th = 2 * np.pi * np.arange(N) / N
    W = np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2
    T = -np.sin(th)[:, None] * e1 + np.cos(th)[:, None] * e2
    return u, W, T


def section_radial(u, t, eps, W, T, iters=40):
    """radial function of K cap (u^perp + t u) about t u, in directions W (N,3)."""
    a = np.full(len(W), t); b = np.zeros(len(W))
    for _ in range(iters):
        Yp = W + a[:, None] * u + b[:, None] * T
        Hv, gH, HH = H_derivs(Yp, eps)
        ga = gH @ u - t
        gb = np.einsum('ij,ij->i', gH, T)
        Haa = np.einsum('j,ijk,k->i', u, HH, u)
        Hab = np.einsum('j,ijk,ik->i', u, HH, T)
        Hbb = np.einsum('ij,ijk,ik->i', T, HH, T)
        det = Haa * Hbb - Hab**2
        da = (Hbb * ga - Hab * gb) / det
        db = (-Hab * ga + Haa * gb) / det
        a -= da; b -= db
        if max(np.abs(da).max(), np.abs(db).max()) < 1e-15:
            break
    Yp = W + a[:, None] * u + b[:, None] * T
    Hv, _, _ = H_derivs(Yp, eps)
    return Hv - t * a


def projection_radial(u, eps, W, T, iters=40):
    b = np.zeros(len(W))
    for _ in range(iters):
        Yp = W + b[:, None] * T
        Hv, gH, HH = H_derivs(Yp, eps)
        gb = np.einsum('ij,ij->i', gH, T)
        Hbb = np.einsum('ij,ijk,ik->i', T, HH, T)
        db = gb / Hbb
        b -= db
        if np.abs(db).max() < 1e-15:
            break
    Hv, _, _ = H_derivs(W + b[:, None] * T, eps)
    return Hv


def area(rvals):
    return 0.5 * np.mean(rvals**2) * 2 * np.pi


def radial_K(V, eps, iters=40):
    """radial function of K (about 0) at unit vectors V (M,3)."""
    a0 = np.where(np.abs(V[:, 0:1]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    E1 = a0 - V * np.sum(a0 * V, 1, keepdims=True); E1 /= np.linalg.norm(E1, axis=1, keepdims=True)
    E2 = np.cross(V, E1)
    a = np.zeros(len(V)); b = np.zeros(len(V))
    for _ in range(iters):
        Yp = V + a[:, None] * E1 + b[:, None] * E2
        Hv, gH, HH = H_derivs(Yp, eps)
        ga = np.einsum('ij,ij->i', gH, E1); gb = np.einsum('ij,ij->i', gH, E2)
        Haa = np.einsum('ij,ijk,ik->i', E1, HH, E1)
        Hab = np.einsum('ij,ijk,ik->i', E1, HH, E2)
        Hbb = np.einsum('ij,ijk,ik->i', E2, HH, E2)
        det = Haa * Hbb - Hab**2
        da = (Hbb * ga - Hab * gb) / det; db = (-Hab * ga + Haa * gb) / det
        a -= da; b -= db
        if max(np.abs(da).max(), np.abs(db).max()) < 1e-15:
            break
    Hv, _, _ = H_derivs(V + a[:, None] * E1 + b[:, None] * E2, eps)
    return Hv


def main():
    N = 256
    rng = np.random.default_rng(2026)
    dirs = [np.array([0, 0, 1.0]), np.array([1.0, 0, 0])] + [v / np.linalg.norm(v) for v in rng.normal(size=(4, 3))]
    epss = [0.04, 0.02, 0.01, 0.005, 0.0025]
    print("Theorem B / Corollary 5.4 / Corollary 5.9 via primal radial computation; N =", N)
    print("ratios: D3=(P-M-V/2)/eps^3, Ts=(t*-m)/eps^2, MF=(M-Mformula)/eps^3, C0=(A(u,0)-Cor5.9)/eps^3, PF=(P-Lemma5.2)/eps^2")
    worst = {}
    for k, u0 in enumerate(dirs):
        u, W, T = frame(u0, N)
        f, g, _ = fvals(W)
        du = g @ u                      # d_u phi on C_u
        dtau = np.einsum('ij,ij->i', g, T)
        m = np.mean(du)                 # m_phi(u) = Q phi/(2 pi)
        Vphi = 2 * np.pi * np.mean((du - m)**2)
        for eps in epss:
            P = area(projection_radial(u, eps, W, T))
            Afun = lambda t: -area(section_radial(u, t, eps, W, T))
            res = minimize_scalar(Afun, bounds=(eps * m - 0.3 * eps, eps * m + 0.3 * eps), method='bounded',
                                  options={'xatol': 1e-13, 'maxiter': 500})
            tstar, M = res.x, -res.fun
            A0 = -Afun(0.0)
            V = eps**2 * Vphi
            Rf = 2 * np.pi * np.mean(eps * f)
            R2 = 2 * np.pi * np.mean(eps**2 * (f**2 - (du**2 + dtau**2)))
            Qf = 2 * np.pi * eps * m
            Mform = np.pi + Rf + 0.5 * R2 + Qf**2 / (4 * np.pi)
            Pform = 0.5 * 2 * np.pi * np.mean((1 + eps * f)**2 - (eps * dtau)**2)
            C59 = np.pi + Rf + 0.5 * R2
            row = dict(D3=(P - M - V / 2) / eps**3, Ts=(tstar - eps * m) / eps**2,
                       MF=(M - Mform) / eps**3, C0=(A0 - C59) / eps**3, PF=(P - Pform) / eps**2)
            for key, val in row.items():
                worst[(key, eps)] = max(worst.get((key, eps), 0.0), abs(val))
            print(f"u{k} eps={eps:<7} P-M={P - M:.10e} V/2={V / 2:.10e} " +
                  " ".join(f"{key}={val:+.4f}" for key, val in row.items()) + f"  t*/eps={tstar / eps:.6f} m={m:.6f}")
    print("\nmax over directions of |ratio|:")
    for key in ['D3', 'Ts', 'MF', 'C0']:
        print(f"  {key}: " + "  ".join(f"eps={e}: {worst[(key, e)]:.4f}" for e in epss))
    print(f"  PF (exact projection formula, should be ~1e-10 or less / eps^2): " +
          "  ".join(f"{worst[('PF', e)]:.1e}" for e in epss))

    # Lemma 5.8: rho_K - h + |grad f|^2/2 = O(eps^3) (sup), ||rho_K - h||_{C^1} = O(eps^2)
    print("\nLemma 5.8 (radial function), on 600 random points of S^2:")
    Vp = rng.normal(size=(600, 3)); Vp /= np.linalg.norm(Vp, axis=1, keepdims=True)
    f, g, _ = fvals(Vp)
    gt = g - np.sum(g * Vp, 1, keepdims=True) * Vp           # spherical gradient
    for eps in epss:
        rho = radial_K(Vp, eps)
        h = 1 + eps * f
        c = rho - h + 0.5 * eps**2 * np.sum(gt**2, 1)
        # tangential derivative of rho - h by central differences along great circles
        hstep = 1e-4
        E = rng.normal(size=Vp.shape); E -= np.sum(E * Vp, 1, keepdims=True) * Vp; E /= np.linalg.norm(E, axis=1, keepdims=True)
        Vp_p = np.cos(hstep) * Vp + np.sin(hstep) * E; Vp_m = np.cos(hstep) * Vp - np.sin(hstep) * E
        d = ((radial_K(Vp_p, eps) - 1 - eps * fvals(Vp_p)[0]) - (radial_K(Vp_m, eps) - 1 - eps * fvals(Vp_m)[0])) / (2 * hstep)
        print(f"  eps={eps:<7} max|rho-h+|grad f|^2/2|/eps^3 = {np.abs(c).max() / eps**3:.4f}   "
              f"max|rho-h|/eps^2 = {np.abs(rho - h).max() / eps**2:.4f}   max|d_E(rho-h)|/eps^2 = {np.abs(d).max() / eps**2:.4f}")


if __name__ == "__main__":
    main()
