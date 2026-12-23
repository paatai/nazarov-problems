"""Check of the counting formula of the report:  int Ltilde(D f_t / s) dA = area-weighted number of extra local minima
E_t(s) = int (N_s(w) - 1) dw,  Psi_{s,w}(z) = s|z-w|^2/2 - U_t(z),  f_t = grad U_t,
and of I(t) = c_p int s^{p-1} E_t(s) ds.
E_t(s) is computed in two independent ways: (a) from the integrand Ltilde = L - det, on a grid;
(b) as an area: critical set {lambda_1 = s} is a curve, its image under T_s(z) = z - f_t(z)/s is a caustic (astroid-like);
E_t(s) = - int_{lambda_1 > s} det D T_s dA is evaluated by Stokes on the caustic = signed area enclosed.
Finally two distinct strict local minima at w = 0 are exhibited.
"""
import numpy as np
from check_heat_flow import profiles, I
from scipy.optimize import brentq, minimize

t = 0.06
rmax = 1 + 11 * np.sqrt(t) + .2
pr = {R: profiles(R, t, rmax + .6) for R in (1., .25, .125)}
comp = [(0., 1., 1.)] + [(s * .5, c, R) for s in (1, -1) for c, R in ((4., .125), (-1., .25))]

def fields(z):
    ap = 0; am = 0; f = 0
    for cen, c, R in comp:
        zz = z - cen; q = np.maximum(np.abs(zz), 1e-14); v = pr[R][0](q); m = pr[R][1](q)
        ap = ap + c * v; am = am - c * (zz / q) ** 2 * (m - v); f = f + c * m * zz
    return ap, am, f                       # d_z f (real), d_zbar f, f

lam = lambda z: (lambda a: a[0].real + np.abs(a[1]))(fields(z))
s0 = float(lam(np.array([0j]))[0]); print("t =", t, " s0 = lambda_1(0) =", s0)

def E_grid(s, nr=700, nth=720):
    # int over {lambda_1>s} of -(1-l1/s)(1-l2/s), star-shaped region: r from 0 to R_s(theta)
    th = 2 * np.pi * (np.arange(nth) + .5) / nth; tot = 0
    x, w = np.polynomial.legendre.leggauss(80)
    for a in th:
        e = np.exp(1j * a)
        rs = brentq(lambda r: float(lam(np.array([r * e]))[0]) - s, 1e-9, rmax)
        r = rs / 2 * (x + 1); ap, am, _ = fields(r * e); y = np.abs(am)
        tot += 2 * np.pi / nth * rs / 2 * np.sum(w * r * (y ** 2 - (s - ap.real) ** 2)) / s ** 2
    return tot

def E_caustic(s, nth=720):
    th = 2 * np.pi * np.arange(nth) / nth
    rs = np.array([brentq(lambda r: float(lam(np.array([r * np.exp(1j * a)]))[0]) - s, 1e-9, rmax) for a in th])
    z = rs * np.exp(1j * th); T = z - fields(z)[2] / s
    dT = np.fft.ifft(1j * np.fft.fftfreq(nth, 1 / nth) * np.fft.fft(T))
    return -0.5 * np.sum((np.conj(T) * dT).imag) * 2 * np.pi / nth, np.abs(T).max()

for s in [s0 * .95, 1.0, .8, .6, .4, .2]:
    a = E_grid(s, nth=360); b, size = E_caustic(s)
    print(f"s={s:.4f}: E_t(s) from L-det = {a:.6e}   minus signed area inside the caustic = {b:.6e}   (caustic radius {size:.2e})", flush=True)

# full comparison: E_t(s) by radial Gauss quadrature on the star-shaped region {lambda_1 > s}, vectorised bisection for its boundary
th = np.pi / 2 * (np.arange(90) + .5) / 90; e = np.exp(1j * th); xg, wg = np.polynomial.legendre.leggauss(64)
def l1(z):
    a, b, _ = fields(z); return a.real + np.abs(b)
rr = np.linspace(0.002, rmax, 1500); prof = l1(rr[:, None] * e[None]); print("max lambda_1 on the grid:", prof.max(), "; lambda_1 decreasing along rays:", bool((np.diff(prof, axis=0) < 0).all()))
def Efun(s):
    lo, hi = np.full(90, 1e-9), np.full(90, rmax)
    for _ in range(50):
        mid = (lo + hi) / 2; g = l1(mid * e) > s; lo = np.where(g, mid, lo); hi = np.where(g, hi, mid)
    r = lo[None] / 2 * (xg[:, None] + 1); a, b, _ = fields(r * e[None])
    return 2 * np.pi / 90 * np.sum(lo[None] / 2 * wg[:, None] * r * (np.abs(b) ** 2 - (s - a.real) ** 2)) / s ** 2
xs, ws = np.polynomial.legendre.leggauss(30)
pts = [((a + b) / 2 + (b - a) / 2 * q, (b - a) / 2 * v) for a, b in ((.13, .5), (.5, .9), (.9, s0)) for q, v in zip(xs, ws)]
Es = np.array([Efun(q) for q, _ in pts]); print("min over the s-nodes of E_t(s):", Es.min())
for p in (1.5, 3., 4.):
    c = p * (p - 1) * (p - 2) / 2 if p > 2 else p * (2 - p) / 2
    print(f"p={p}: c_p int s^(p-1) E_t(s) ds = {c*sum(v*q**(p-1)*e_ for (q, v), e_ in zip(pts, Es)):.7e}    I(t) = {I(t,[p])[0]:.7e}")

s = .8                                       # two global minimisers of s|z|^2/2 - U_t
grad = lambda z: s * z - fields(np.array([z]))[2][0]
for start in (0.7 + 0.1j, -0.7 + 0.1j, 0.1 + 0.7j, 0.1 - 0.7j):
    z = start
    for _ in range(20000): z = z - 0.8 * grad(z)
    ap, am, _ = fields(np.array([z])); a, b = ap[0].real, abs(am[0])
    print(f"gradient descent from {start}: z={z:.6f}, |grad|={abs(grad(z)):.1e}, Hessian eigenvalues {s-a-b:.4e}, {s-a+b:.4e}")
