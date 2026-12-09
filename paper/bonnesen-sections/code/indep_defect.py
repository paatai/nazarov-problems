"""Independent check (hostile audit A) of Prop. 4.4 / Lemma 4.3 of constructor_A.md:
    P_K(u) - M_K(u) = (1/2) V_f(u) + O(eps^3),   t*(u) = Qf(u)/(2 pi) + O(eps^2),   h_K = 1 + eps*f.

Method (different from code_A/defect_check.py):
  * section support function by convex duality: for e in u^perp,
        h_{K cap {x.u=t}}(e) = min_lambda [ H(e + lambda u) - lambda t ],
    solved by Newton on lambda; the minimizer gives the boundary point x(e) = grad H(e + lambda* u) of the section;
  * section area = (1/2) oint (x1 dx2 - x2 dx1) with spectral (FFT) differentiation;
  * P_K(u) = (1/2) int (p^2 - p'^2), p(alpha) = H(e(alpha)), p' by FFT (no analytic gradient used);
  * test functions f = sum_k sum_j c_kj P_k(<v, a_kj>) (random zonal harmonics, random axes), and a C^3 (not C^4) test
    function f = (<v,a>)_+^{3.5} (minus nothing: Prop. 4.4 is stated for every C^3 f).
Usage: python3 indep_defect.py
"""
import numpy as np
from numpy.polynomial import legendre as npleg
from scipy.optimize import minimize_scalar


class ZonalSum:
    """f(v) = sum_k sum_j c_kj P_k(<v,a_kj>) on S^2 (each term in H_k)."""

    def __init__(self, degs, nterms, scale, seed):
        rng = np.random.default_rng(seed)
        self.terms = []
        for k in degs:
            a = rng.normal(size=(nterms, 3)); a /= np.linalg.norm(a, axis=1, keepdims=True)
            c = rng.normal(size=nterms) * scale
            coef = np.zeros(k + 1); coef[k] = 1.0
            self.terms.append((k, a, c, coef, npleg.legder(coef)))

    def val_grad(self, v):
        """value and spherical gradient at unit vectors v (shape (...,3))."""
        val = np.zeros(v.shape[:-1]); g = np.zeros(v.shape)
        for k, a, c, coef, dcoef in self.terms:
            s = v @ a.T                                  # (..., nterms)
            val += npleg.legval(s, coef) @ c
            dP = npleg.legval(s, dcoef) * c              # (..., nterms)
            amb = dP @ a                                 # ambient gradient of extension P_k(<y,a>)
            g += amb
        g = g - np.sum(g * v, -1, keepdims=True) * v     # tangential part
        return val, g


class PlusPower:
    """f(v) = s_+^p, s = <v,a>; C^3 but not C^4 on S^2 for p = 3.5."""

    def __init__(self, a, p=3.5, amp=1.0):
        self.a = np.asarray(a, float) / np.linalg.norm(a); self.p = p; self.amp = amp

    def val_grad(self, v):
        s = v @ self.a; sp = np.maximum(s, 0.0)
        val = self.amp * sp**self.p
        amb = self.amp * self.p * sp[..., None]**(self.p - 1) * self.a
        g = amb - np.sum(amb * v, -1, keepdims=True) * v
        return val, g


class Body:
    def __init__(self, f, eps):
        self.f, self.eps = f, eps

    def H(self, y):
        r = np.linalg.norm(y, axis=-1); vh = y / r[..., None]
        val, _ = self.f.val_grad(vh)
        return r * (1 + self.eps * val)

    def gradH(self, y):
        vh = y / np.linalg.norm(y, axis=-1, keepdims=True)
        val, g = self.f.val_grad(vh)
        return vh + self.eps * (val[..., None] * vh + g)


def frame(u):
    a = np.array([1.0, 0, 0]) if abs(u[0]) < 0.9 else np.array([0, 1.0, 0])
    e1 = a - u * (a @ u); e1 /= np.linalg.norm(e1); e2 = np.cross(u, e1)
    return e1, e2


def fft_deriv(y):
    n = y.shape[0]; k = np.fft.fftfreq(n, d=1.0 / n)
    yh = np.fft.fft(y, axis=0)
    if n % 2 == 0:
        k[n // 2] = 0.0
    return np.real(np.fft.ifft(1j * k[:, None] * yh if y.ndim == 2 else 1j * k * yh, axis=0))


def section_area(body, u, t, n=256):
    e1, e2 = frame(u)
    al = 2 * np.pi * np.arange(n) / n
    E = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2
    lam = np.full(n, t / np.sqrt(1 - t * t))
    for _ in range(60):
        g0 = body.gradH(E + lam[:, None] * u) @ u - t
        hstep = 1e-6
        gp = body.gradH(E + (lam + hstep)[:, None] * u) @ u
        gm = body.gradH(E + (lam - hstep)[:, None] * u) @ u
        d = (gp - gm) / (2 * hstep)
        step = g0 / d
        lam -= step
        if np.max(np.abs(step)) < 1e-15:
            break
    X = body.gradH(E + lam[:, None] * u)
    assert np.max(np.abs(X @ u - t)) < 1e-12
    xy = np.stack([X @ e1, X @ e2], 1)
    dxy = fft_deriv(xy)
    return 0.5 * np.mean(xy[:, 0] * dxy[:, 1] - xy[:, 1] * dxy[:, 0]) * 2 * np.pi


def M_K(body, u, n=256):
    res = minimize_scalar(lambda t: -section_area(body, u, t, n), bounds=(-0.3, 0.3), method='bounded',
                          options={'xatol': 1e-12})
    return -res.fun, res.x


def P_K(body, u, n=512):
    e1, e2 = frame(u)
    al = 2 * np.pi * np.arange(n) / n
    E = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2
    p = body.H(E)
    dp = fft_deriv(p)
    return 0.5 * np.mean(p**2 - dp**2) * 2 * np.pi


def V_and_Q(f, u, n=512):
    e1, e2 = frame(u)
    al = 2 * np.pi * np.arange(n) / n
    TH = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2
    _, g = f.val_grad(TH)
    du = g @ u
    Q = np.mean(du) * 2 * np.pi
    V = np.mean(du**2) * 2 * np.pi - Q**2 / (2 * np.pi)
    return V, Q


def du_fd(f, u, n=64, h=1e-4):
    """finite-difference check of the analytic normal derivative on C_u."""
    e1, e2 = frame(u)
    al = 2 * np.pi * np.arange(n) / n
    TH = np.cos(al)[:, None] * e1 + np.sin(al)[:, None] * e2
    def fv(s):
        return f.val_grad(np.cos(s) * TH + np.sin(s) * u)[0]
    fd = (-fv(2 * h) + 8 * fv(h) - 8 * fv(-h) + fv(-2 * h)) / (12 * h)
    return np.max(np.abs(fd - f.val_grad(TH)[1] @ u))


if __name__ == "__main__":
    np.set_printoptions(linewidth=150)
    rng = np.random.default_rng(2026)
    # sanity: translated unit ball, h = 1 + <a,v>: M = P = pi exactly
    lin = ZonalSum([1], 1, 1.0, seed=5)
    for eps in (0.05, 0.01):
        b = Body(lin, eps); u = rng.normal(size=3); u /= np.linalg.norm(u)
        M, ts = M_K(b, u); P = P_K(b, u)
        print(f"[sanity, translated ball] eps={eps}: M-pi={M - np.pi:.2e}  P-pi={P - np.pi:.2e}")
    tests = [("zonal sum, degrees 2..6, seed 11", ZonalSum([2, 3, 4, 5, 6], 3, 0.25, seed=11)),
             ("zonal sum, odd degrees 3,5,7 + degree 2, seed 7", ZonalSum([2, 3, 5, 7], 3, 0.2, seed=7)),
             ("C^3 test f=(<v,a>)_+^3.5", PlusPower([0.3, -0.5, 0.8], 3.5, 1.0))]
    for name, f in tests:
        us = rng.normal(size=(3, 3)); us /= np.linalg.norm(us, axis=1, keepdims=True)
        print(f"\n=== {name}; FD check of d_u f: max err {max(du_fd(f, u) for u in us):.1e}")
        print("u  eps       (P-M)/eps^2      V/2           diff/eps^2   diff/eps^3      t*/eps     Q/2pi")
        for i, u in enumerate(us):
            V, Q = V_and_Q(f, u)
            for eps in (0.02, 0.01, 0.005, 0.0025):
                b = Body(f, eps)
                n = 256 if not isinstance(f, PlusPower) else 2048
                M, ts = M_K(b, u, n); P = P_K(b, u, max(512, n))
                D = (P - M) / eps**2
                print(f"{i}  {eps:7.4f}  {D:14.9f}  {V / 2:14.9f}  {D - V / 2:11.3e}  {(D - V / 2) / eps:11.4f}  "
                      f"{ts / eps:9.5f}  {Q / (2 * np.pi):9.5f}")
