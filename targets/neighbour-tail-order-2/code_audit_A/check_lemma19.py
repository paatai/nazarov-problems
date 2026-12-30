# Curated by Paata Ivanisvili
# Hostile audit of N066 T3: independent check of the first variation phi'(0)=Im V(r_2) and of the second-variation identity (Lemma 19):
#   phi''_g(0)+phi''_{ig}(0) = -4 int_{-inf}^{r_2} e^{2r}|X|^{-2}[Im(conj V V')+|V|^2 alpha'] dr   if V_g(r_2)=0,
# phi(theta) = e^{-2 rho(r_a)}(omega_theta(r_a)-omega^W_theta(r_a)): offsets (in units of iX) at the normal line of gamma at gamma(r_a) of the perturbed
# separatrix and of the perturbed trajectory W_theta through gamma(r_2). Direct RK4 integration of trajectories; formula (7.7) is not used.
import numpy as np, numba as nb
from math import factorial
P = np.polynomial.polynomial
@ nb.njit(fastmath=False)
def X(c, z):
    f = 0j; d = 0j
    for k in range(len(c) - 1, -1, -1): d = d * z + f; f = f * z + c[k]
    return z - np.conj(d / f), abs(f)
@ nb.njit
def traj(c, z, h, n):
    out = np.empty(n + 1, np.complex128); out[0] = z
    for i in range(n):
        a, _ = X(c, z); b, _ = X(c, z + h / 2 * a); e, _ = X(c, z + h / 2 * b); g, _ = X(c, z + h * e); z = z + h / 6 * (a + 2 * b + 2 * e + g); out[i + 1] = z
    return out
def Fz(c, z): f, d, e = P.polyval(z, c), P.polyval(z, P.polyder(c)), P.polyval(z, P.polyder(c, 2)); return e / f - (d / f) ** 2
def fast(F): return 1j * np.exp(-.5j * np.angle(F))          # DX e = (1+|F|) e
def cross(c, z0, h, n, za, Xa):                             # offset omega where the trajectory crosses the normal line at za (nearest crossing)
    t = traj(c, z0, h, n); s = ((t - za) * np.conj(Xa)).real; i = np.where(s[1:] * s[:-1] <= 0)[0]
    if len(i) == 0: return np.nan
    i = i[np.argmin(abs(t[i] - za))]
    # refine inside the step by cubic Hermite in time
    v0, v1 = X(c, t[i])[0] * h, X(c, t[i + 1])[0] * h; H = lambda u: (1 + 2 * u) * (1 - u) ** 2 * t[i] + u * (1 - u) ** 2 * v0 + u * u * (3 - 2 * u) * t[i + 1] - u * u * (1 - u) * v1
    a, b = 0., 1.; fa = s[i]
    for _ in range(60):
        m = (a + b) / 2; fm = ((H(m) - za) * np.conj(Xa)).real
        if fa * fm <= 0: b = m
        else: a, fa = m, fm
    return ((H((a + b) / 2) - za) / (1j * Xa)).real
rng = np.random.default_rng(5); done = 0; h = 5e-4
for tr in range(20000):
    n = 14; c = ((rng.normal(size=n) + 1j * rng.normal(size=n)) / np.sqrt(2) / np.sqrt([float(factorial(k)) for k in range(n)])).astype(complex); s = .8 * (rng.normal() + 1j * rng.normal())
    for _ in range(40):
        F = Fz(c, s); v = X(c, s)[0]; s = s + (-v - np.conj(F) * np.conj(v)) / (1 - abs(F) ** 2)
    if not np.isfinite(s) or abs(s) > 1.2 or abs(X(c, s)[0]) > 1e-12: continue
    F = Fz(c, s)
    if not 1.2 < abs(F) < 5: continue
    lam = 1 + abs(F); e0 = fast(F) * rng.choice([-1, 1]); eps = 1e-6; r0 = -np.log(.05 / eps) / lam; ra, r2 = .7, 1.2; N = int(round((r2 - r0) / h)); r0 = r2 - N * h; eps = .05 * np.exp(lam * r0)
    G = traj(c, s + eps * e0, h, N); fa = np.array([X(c, z)[1] for z in G[::50]]) * np.exp(-abs(G[::50]) ** 2 / 2)
    if not np.isfinite(G).all() or fa.min() < .05 or abs(G).max() > 3: continue
    XX = np.array([X(c, z)[0] for z in G])
    if abs(XX).max() > 6 or abs(XX[-1]) < 1e-3: continue          # the curve must not run into a zero of f before r_2
    R = r0 + h * np.arange(N + 1); ia = int(round((ra - r0) / h)); za, Xa = G[ia], XX[ia]; rho = R[ia] - np.log(abs(Xa)); fG, fp = P.polyval(G, c), P.polyval(G, P.polyder(c))
    simp = np.ones(N + 1)
    def Vof(g):
        Vd = np.exp(-2 * R) * (P.polyval(G, P.polyder(g)) * fG - P.polyval(G, g) * fp) / fG ** 2 * XX; V = np.concatenate([[0], np.cumsum(Vd[1:] + Vd[:-1]) * h / 2]) - h * h / 12 * (np.gradient(Vd, h) - np.gradient(Vd, h)[0]); return V, Vd
    sq = P.polymul([-s, 1], [-s, 1]); g1, g2 = (P.polymul(sq, rng.normal(size=3) + 1j * rng.normal(size=3)) for _ in range(2)); g1 = g1 / np.linalg.norm(g1); g = P.polyadd(g1, -Vof(g1)[0][-1] / Vof(g2)[0][-1] * g2); g = g / np.linalg.norm(g); V, Vd = Vof(g)
    ad = np.array([Fz(c, z) for z in G]) * XX / np.conj(XX); ad = ad.imag; I = np.exp(2 * R) / abs(XX) ** 2 * (np.imag(np.conj(V) * Vd) + abs(V) ** 2 * ad); qf = -4 * np.trapezoid(I, dx=h)
    def phi(gg, th):
        ct = P.polyadd(c, th * gg).astype(complex); FT = Fz(ct, s); eT = fast(FT); eT = eT * np.sign((eT * np.conj(e0)).real)
        return np.exp(-2 * rho) * (cross(ct, s + eps * eT, h, N + 200, za, Xa) - cross(ct, G[-1], -h, N - ia + 400, za, Xa))
    d = 1e-3; f1 = (phi(g1, d) - phi(g1, -d)) / (2 * d); dd = 0; d1 = 0; d = 4e-3
    for gg in (g, 1j * g): p = [phi(gg, k * d) for k in (-2, -1, 0, 1, 2)]; dd += (-p[0] + 16 * p[1] - 30 * p[2] + 16 * p[3] - p[4]) / (12 * d * d); d1 = max(d1, abs(p[3] - p[1]) / (2 * d))
    if not np.isfinite(dd): continue
    done += 1; print("case %d |F(s)|=%.2f: phi'(0;g1)=%.6f vs Im V(r_2)=%.6f | side condition: V_g(r_2)=%.0e, |phi'(0;g)|<=%.0e | second variation %.6f vs formula %.6f" % (done, abs(F), f1, Vof(g1)[0][-1].imag, abs(V[-1]), d1, dd, qf), flush=True)
    if done == 8: break
