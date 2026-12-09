"""Numerical check of the second-order defect formula (constructor_A.md, Prop. 4.3):

  for h_K = 1 + eps*f on S^2 (f a fixed smooth function),
      P_K(u) - M_K(u) = (eps^2/2) V_f(u) + O(eps^3),
      V_f(u) = int_{C_u} (d_u f)^2 - (1/2pi) (int_{C_u} d_u f)^2 .

M_K is computed by exact geometry: boundary points X(v) = grad H(v) (H = 1-homogeneous extension of h),
section of K by {<x,u> = t} in polar form around t*u (Newton solve for the normal v of the boundary point in
direction theta), area = 1/2 int s(alpha)^2 d alpha (periodic trapezoid rule), then maximized over t (bounded Brent).
P_K(u) = 1/2 int_{C_u} (h^2 - h_tau^2) (area of the planar body with support function h|_{C_u}).
"""
import numpy as np
from scipy.optimize import minimize_scalar

# f = sum_k F_k with F_k homogeneous harmonic polynomials (value, gradient) ; odd part + a small even part
def F_and_grad(x):
    X, Y, Z = x[..., 0], x[..., 1], x[..., 2]
    terms = []
    # degree 3: xyz + 0.3 Re(x+iy)^3 + 0.2 z(2z^2-3x^2-3y^2)
    v3 = X * Y * Z + 0.3 * (X**3 - 3 * X * Y**2) + 0.2 * (2 * Z**3 - 3 * X**2 * Z - 3 * Y**2 * Z)
    g3 = np.stack([Y * Z + 0.3 * (3 * X**2 - 3 * Y**2) + 0.2 * (-6 * X * Z),
                   X * Z + 0.3 * (-6 * X * Y) + 0.2 * (-6 * Y * Z),
                   X * Y + 0.2 * (6 * Z**2 - 3 * X**2 - 3 * Y**2)], axis=-1)
    terms.append((3, v3, g3))
    # degree 5: 0.15 Re(x+iy)^5
    v5 = 0.15 * (X**5 - 10 * X**3 * Y**2 + 5 * X * Y**4)
    g5 = 0.15 * np.stack([5 * X**4 - 30 * X**2 * Y**2 + 5 * Y**4,
                          -20 * X**3 * Y + 20 * X * Y**3,
                          0 * X], axis=-1)
    terms.append((5, v5, g5))
    # even part, degree 2: 0.25 (x^2 - y^2) + 0.1 (2z^2 - x^2 - y^2)
    v2 = 0.25 * (X**2 - Y**2) + 0.1 * (2 * Z**2 - X**2 - Y**2)
    g2 = np.stack([0.5 * X - 0.2 * X, -0.5 * Y - 0.2 * Y, 0.4 * Z], axis=-1)
    terms.append((2, v2, g2))
    return terms


def f_val(v):
    return sum(t[1] for t in F_and_grad(v))


def f_grad_amb(v):
    """Euclidean gradient of the homogeneous extensions at unit v; its tangential part is grad_S f."""
    return sum(t[2] for t in F_and_grad(v))


def boundary_point(v, eps):
    """X(v) = grad H(v) for unit v, H(y) = |y| + eps*sum_k F_k(y)|y|^{1-k}."""
    out = v.copy()
    for k, val, grad in F_and_grad(v):
        out = out + eps * (grad + (1 - k) * val[..., None] * v)
    return out


def section_area(u, t, eps, n_alpha=192):
    # orthonormal frame e1, e2 of u^perp
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - u * (a @ u); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    al = np.arange(n_alpha) * 2 * np.pi / n_alpha
    th = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2      # directions in the plane
    w = np.cross(u[None, :], th)                                   # w = u x theta, so (theta, w, u) frame
    ab = np.zeros((n_alpha, 2))
    def resid(ab):
        v = th + ab[:, :1] * w + ab[:, 1:2] * u[None, :]
        v = v / np.linalg.norm(v, axis=1, keepdims=True)
        X = boundary_point(v, eps)
        return np.stack([np.einsum('ij,ij->i', X, w), X @ u - t], axis=1), X
    for it in range(30):
        r, X = resid(ab)
        J = np.zeros((n_alpha, 2, 2)); hstep = 1e-7
        for c in range(2):
            d = np.zeros_like(ab); d[:, c] = hstep
            rp, _ = resid(ab + d); rm, _ = resid(ab - d)
            J[:, :, c] = (rp - rm) / (2 * hstep)
        step = np.linalg.solve(J, r[..., None])[..., 0]
        ab = ab - step
        if np.max(np.abs(step)) < 1e-15:
            break
    r, X = resid(ab)
    assert np.max(np.abs(r)) < 1e-12, np.max(np.abs(r))
    s = np.einsum('ij,ij->i', X, th)
    return 0.5 * np.mean(s**2) * 2 * np.pi


def M_K(u, eps):
    res = minimize_scalar(lambda t: -section_area(u, t, eps), bounds=(-0.3, 0.3), method='bounded',
                          options={'xatol': 1e-10})
    return -res.fun, res.x


def circle(u, n=256):
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - u * (a @ u); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    al = np.arange(n) * 2 * np.pi / n
    th = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2
    tau = -np.sin(al)[:, None] * e1 + np.cos(al)[:, None] * e2
    return th, tau


def P_K(u, eps):
    th, tau = circle(u)
    h = 1 + eps * f_val(th)
    ht = eps * np.einsum('ij,ij->i', f_grad_amb(th), tau)
    return 0.5 * np.mean(h**2 - ht**2) * 2 * np.pi


def V_f(u):
    th, tau = circle(u)
    du = f_grad_amb(th) @ u
    return np.mean(du**2) * 2 * np.pi - (np.mean(du) * 2 * np.pi) ** 2 / (2 * np.pi)


def Qf_over_2pi(u):
    th, tau = circle(u)
    return np.mean(f_grad_amb(th) @ u)


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    us0 = rng.normal(size=(5, 3)); us0 /= np.linalg.norm(us0, axis=1, keepdims=True)
    print("predicted first-order shift of the maximal section t*/eps -> Qf(u)/(2pi):",
          " ".join(f"{Qf_over_2pi(u):.5f}" for u in us0))
    rng = np.random.default_rng(1)
    us = rng.normal(size=(5, 3)); us /= np.linalg.norm(us, axis=1, keepdims=True)
    print("u-index  eps      (P-M)/eps^2     V_f/2        diff        diff/eps   t*/eps")
    for i, u in enumerate(us):
        for eps in (0.04, 0.02, 0.01, 0.005):
            M, tstar = M_K(u, eps)
            P = P_K(u, eps)
            D = (P - M) / eps**2
            half_V = 0.5 * V_f(u)
            print(f"{i:5d}  {eps:6.3f}  {D:13.9f}  {half_V:13.9f}  {D - half_V:11.3e}  {(D - half_V) / eps:9.4f}  {tstar / eps:8.5f}")
