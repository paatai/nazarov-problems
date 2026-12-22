# Curated by Paata Ivanisvili
# Data of Figure 1.  Part 1: meridian curve of the body rho*G(z/rho) <= 1 with a bent side and spherical ends (half-length c).
# Part 2: solutions a of the mode-4 equation on the infinite cylinder,
#     int_0^P a(v) T_4(v/P) (1+P^2-v^2)^(-3/2) (P^2-v^2)^(-1/2) dv = 0  for all P > 0,
# with a = 1+O(v^4) and a = v^2+O(v^4), and the combination A_* with integral 0, normalized by A_*(0) = 1.
import numpy as np
from scipy.special import gammaln

# --- Part 1 ---------------------------------------------------------------------------------------------------------
c, Z = 6.0, 2.0
psi = lambda v: np.where(np.abs(v) < Z, np.exp(1 - 1/np.maximum(1 - (v/Z)**2, 1e-12)), 0.0)
x, w = np.polynomial.legendre.leggauss(200)
def moments(v):                                   # int_0^v psi, int_0^v s psi
    s = (x + 1)/2*min(v, Z); q = w/2*min(v, Z); return np.sum(q*psi(s)), np.sum(q*s*psi(s))
p0, p1 = moments(Z); nu, th = 1 - p1/c**2, p0/c**2; n = np.hypot(nu, th)
R = (1 - th*c)/n; rho_c, z_c = R*nu/n, c + R*th/n; v_c = z_c/rho_c
G = lambda v: 1 + (v*moments(v)[0] - moments(v)[1])/c**2
print("p0=%.4f p1=%.4f R_c=%.4f rho_c=%.4f z_c=%.4f v_c=%.4f" % (p0, p1, R, rho_c, z_c, v_c))
vs = np.linspace(0, Z, 13); side = [(v/G(v), 1/G(v)) for v in vs] + [(z_c, rho_c)]
print("side   ", " ".join("(%.3f,%.4f)" % q for q in side))
al = np.linspace(np.arctan2(rho_c, z_c - c), 0, 19)
print("sphere ", " ".join("(%.3f,%.4f)" % (c + R*np.cos(a), R*np.sin(a)) for a in al))
print("point v=Z: (%.3f,%.4f)" % (Z/G(Z), 1/G(Z)))

# --- Part 2 ---------------------------------------------------------------------------------------------------------
T4 = lambda y: 8*y**4 - 8*y**2 + 1
def series(a0, a2, m=60):                          # power series in v^2, used for v < 0.6
    beta = lambda k, i: 0.5*np.exp(gammaln(k + .5) + gammaln(i + .5) - gammaln(k + i + 1))
    iota = lambda k, i: 8*beta(k + 2, i) - 8*beta(k + 1, i) + beta(k, i)
    b = [1.0]
    for i in range(m): b.append(b[-1]*(-1.5 - i)/(i + 1))
    a = [a0, a2]
    for k in range(2, m): a.append(-sum(a[i]*b[k - i]*iota(i, k - i) for i in range(k))/iota(k, 0))
    return np.array(a)
def solve(a0, a2, v0=0.6, h=0.01, t1=12.0, q=1.01, tmax=2500.0):
    """Collocation in t = v^2 with piecewise linear a; step h up to t1, then a geometric grid with the ratio q."""
    se = series(a0, a2)[::-1]; t = [v0**2]
    while t[-1] < tmax: t.append(t[-1] + max(h, (q - 1)*t[-1]) if t[-1] > t1 else t[-1] + h)
    t = np.array(t); a = np.zeros(len(t)); a[0] = np.polyval(se, t[0])
    gs, gw = np.polynomial.legendre.leggauss(40); u = (gs + 1)/2*v0; gw = gw/2*v0; au = np.polyval(se, u**2)
    ys, yw = np.polynomial.legendre.leggauss(16); ys = (ys + 1)/2; yw = yw/2
    for i in range(1, len(t)):
        s = t[i]; F = np.sum(gw*au*T4(u/np.sqrt(s))*(1 + s - u**2)**-1.5/np.sqrt(s - u**2))
        y1 = np.sqrt(s - t[:i]); y0 = np.sqrt(s - t[1:i+1]); Y = y0[:, None] + (y1 - y0)[:, None]*ys; tt = s - Y**2
        W = (y1 - y0)[:, None]*yw*T4(np.sqrt(tt/s))*(1 + Y**2)**-1.5/np.sqrt(tt); lam = (tt - t[:i][:, None])/(t[1:i+1] - t[:i])[:, None]
        cL, cR = (W*(1 - lam)).sum(1), (W*lam).sum(1); a[i] = -(F + cL@a[:i] + cR[:-1]@a[1:i])/cR[-1]
    x0 = np.linspace(0, v0, 400)[:-1]; v = np.concatenate([x0, np.sqrt(t)]); a = np.concatenate([np.polyval(se, x0**2), a])
    return v, a, np.trapezoid(a, v) + a[-1]*v[-1]/2  # the tail behaves like v^-3
v, A0, m0 = solve(1, 0); v, A2, m2 = solve(0, 1); As = A0 - m0/m2*A2
i = np.argmax(As < 0); z0 = v[i-1] + As[i-1]/(As[i-1] - As[i])*(v[i] - v[i-1])
print("integrals of the two solutions: %.4f %.4f ; zero of A_*: %.3f ; minimum %.4f at v=%.2f" % (m0, m2, z0, As.min(), v[np.argmin(As)]))
grid = np.concatenate([np.arange(0, 2.41, .1), np.arange(2.6, 6.01, .2)])
print("A_*    ", " ".join("(%.1f,%.4f)" % (g, np.interp(g, v, As)) for g in grid))
