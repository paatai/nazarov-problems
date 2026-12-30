# Curated by Paata Ivanisvili
# Test 8: Lemma III.8, Case 2, for weights with equal multiplicities 2m=4 that contain +-2 and an interior point:
#  (i) A=((x^2-1)(4-x^2))^4 (points 2cos(pi l/3)), theta0=pi/3;  (ii) A=((x-2cos1)(4-x^2))^4, theta0=1.
# x^t_j=t(f_nu(tj/2)+2g(tj/2)cos(theta0 j)), f_nu=chi_0 cos(nu X), g real.  Lower bound of H_A by the integral over [-2,2],
# H_A >= (1/2) int W_A log(1+|b|^2) dm;  N(x)=||b(S)x||^2+||x||_6^6.  The quotient must grow like nu^2 (m=2).
import numpy as np
import numpy.polynomial.polynomial as Pl

def bump(x, a, b):
    y = np.zeros_like(x); m = (x > a) & (x < b); u = (x[m] - a) / (b - a)
    y[m] = np.exp(4 - 1 / (u * (1 - u))); return y
def plateau(x, a, a1, b1, b):
    def s(u):
        u = np.clip(u, 0, 1)
        e = lambda v: np.where(v > 0, np.exp(-1 / np.maximum(v, 1e-9)), 0)
        return e(u) / (e(u) + e(1 - u))
    return s((x - a) / (a1 - a)) * s((b - x) / (b - b1))

def b_coeff(q, p, n, phi):
    """|b(e^{-i phi})| for all phi (vector), from the solution u_n=e^{-i phi n} on the right"""
    E = 2 * np.cos(phi)
    u1 = np.exp(-1j * phi * (n[-1] + 1)); u0 = np.exp(-1j * phi * n[-1]); pn1 = 1.0
    for i in range(len(n) - 1, 0, -1):
        um = ((E - q[i]) * u0 - pn1 * u1) / p[i]; pn1 = p[i]; u1, u0 = u0, um
    m = n[0]
    # u_n = a e^{-i phi n}+b e^{i phi n}: b = (u_{m+1}-e^{-i phi}u_m)/(e^{i phi(m+1)}-e^{i phi (m-1)})
    return np.abs((u1 - np.exp(-1j * phi) * u0) / (np.exp(1j * phi * (m + 1)) - np.exp(1j * phi * (m - 1))))

def quotient(zeros, theta0, t, nu, amp_f=1.0, amp_g=1.0):
    g = lambda X: amp_g * bump(X, -1.0, 1.0)
    f = lambda X: amp_f * plateau(X, -2.0, -1.0, 1.0, 2.0) * np.cos(nu * X)
    n = np.arange(int(-2.3 / t), int(2.3 / t) + 1)
    xj = lambda j: t * (f(t * j / 2) + 2 * g(t * j / 2) * np.cos(theta0 * j))
    q = xj(2 * n + 1.0); p = 1 + xj(2.0 * n) / 2
    jj = np.arange(2 * n[0], 2 * n[-1] + 2)
    x = xj(jj.astype(float))
    bp = np.array([1.0])
    for z in zeros:                       # A=prod (x-z)^4 : b=prod (z^2-z0 z+1)^2 ; +-2 : (z-+1)^4
        for _ in range(2):
            bp = Pl.polymul(bp, [1.0, -z, 1.0])
    y = np.convolve(x, bp[::-1])
    N = np.sum(y ** 2) + np.sum(np.abs(x) ** 6)
    # quadrature: fine near critical angles (scale t), coarse elsewhere
    crit = sorted([np.arccos(z / 2) for z in zeros])
    pts = set(np.linspace(0, np.pi, 400))
    for c in crit:
        pts |= set(c + t * np.concatenate([np.linspace(-60, 60, 1201)]))
    ph = np.array(sorted(v for v in pts if 0 < v < np.pi))
    mid = (ph[1:] + ph[:-1]) / 2; w = np.diff(ph)
    bb = b_coeff(q, p, n, mid)
    Av = np.ones_like(mid)
    for z in zeros:
        Av *= (2 * np.cos(mid) - z) ** 4
    WA = 4 * np.sin(mid) ** 2 * Av
    H = np.sum(w * WA * np.log1p(bb ** 2)) / (2 * np.pi)      # (1/2) int_T dm = (1/2pi) int_0^pi
    near = np.abs(mid - theta0) < 20 * t
    H0 = np.sum((w * WA * np.log1p(bb ** 2))[near]) / (2 * np.pi)
    return H / t ** 5, H0 / t ** 5, N / t ** 5, H / N
for zeros, th, name in (([2.0, 1.0, -1.0, -2.0], np.pi / 3, '((x^2-1)(4-x^2))^4'), ([2.0, 2 * np.cos(1.0), -2.0], 1.0, '((x-2cos1)(4-x^2))^4')):
    for t in (0.01, 0.005):
        for nu in (0, 2, 4, 8, 16, 32):
            r = quotient(zeros, th, t, nu)
            print(f"{name} t={t} nu={nu:2d}: H/t^5={r[0]:.3e} (part near theta0 {r[1]:.3e}) N/t^5={r[2]:.3e}  H/N>={r[3]:.3f}", flush=True)
