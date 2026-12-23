"""Independent checks for the audit (evidence only).
(1) Lemma 5.3 (b): the pieces Gamma_i for Gamma = N_e: sum, vanishing integrals, supports.
(2) Proposition 6.1: D(1) = N(q,r), D(-1) = N(q,-r), the vanishing integrals of N, N_e, the constant in (6.3), and
    the splitting eta(p)rho(q) = D - rho'(q)H(p)cos(theta) for triangles in R^3 (angle at z against angle at x).
(3) Proposition 6.2: the antisymmetrized form of W_jk for an atomic measure in R^3, all odd n <= 5; e and o; the constant of
    the flattening error for m = 4..8.
(4) Section 7: Gamma_m has C^2 norm <= C eps^2 (1+|m|)^2; phi = 0 on (0,32 delta], 1 on [128 delta, oo)."""
import numpy as np
from scipy.integrate import quad
from scipy.special import eval_legendre
rng = np.random.default_rng(11)


def bump(a, b):
    c, w = (a + b) / 2, (b - a) / 2
    def f(v):
        u = (np.asarray(v, float) - c) / w
        o = np.zeros_like(u); m = np.abs(u) < 1 - 1e-12
        o[m] = np.exp(-1 / (1 - u[m] ** 2)); return o
    def df(v):
        u = (np.asarray(v, float) - c) / w
        o = np.zeros_like(u); m = np.abs(u) < 1 - 1e-12
        o[m] = np.exp(-1 / (1 - u[m] ** 2)) * (-2 * u[m] / (1 - u[m] ** 2) ** 2) / w; return o
    return f, df


gl, gw = np.polynomial.legendre.leggauss(400)
def integ(f, a, b, k=8):
    e = np.linspace(a, b, k + 1); s = 0.0
    for i in range(k):
        x = (e[i] + e[i + 1]) / 2 + (e[i + 1] - e[i]) / 2 * gl
        s += np.sum(gw * f(x)) * (e[i + 1] - e[i]) / 2
    return s


r0, dr0 = bump(0.5, 2); I = integ(r0, 0.5, 2)
rho = lambda v: r0(np.abs(v)) / I
drho = lambda v: np.sign(v) * dr0(np.abs(v)) / I
f1, _ = bump(0.2, 3.0); f2, _ = bump(1.0, 7.5)
c = integ(f1, 0.2, 3) / integ(f2, 1, 7.5)
eta = lambda v: f1(np.abs(v)) - c * f2(np.abs(v))
# H on a fine grid
gr = np.linspace(0, 8, 160001); et = eta(gr); Hc = np.concatenate([[0], np.cumsum((et[1:] + et[:-1]) / 2) * (gr[1] - gr[0])])
H = lambda v: np.sign(v) * np.interp(np.abs(v), gr, Hc, right=0.0)
print('(2) int_0^oo eta =', f'{integ(eta, 0, 8, 40):.1e}', ' H(8) =', f'{Hc[-1]:.1e}', ' max|H| =', f'{np.abs(Hc).max():.3f}')
N = lambda u, v: eta(u - v) * rho(u) + drho(u) * H(u - v)
print('    int N dv (u = 0.8, 1.3):', *[f'{integ(lambda v: N(u, v), -9, 11, 80):.1e}' for u in (0.8, 1.3)], '  int N du (v = -3, 0.4, 5):', *[f'{integ(lambda u: N(u, v), -2, 2, 80):.1e}' for v in (-3, 0.4, 5)])
Ne = lambda q, r: (N(q, r) + N(q, -r)) / 2
No = lambda q, r: (N(q, r) - N(q, -r)) / 2
print('    int_0^oo N_e dr:', *[f'{integ(lambda v: Ne(u, v), 0, 11, 60):.1e}' for u in (0.7, 1.6)], '  int_0^oo N_e dq:', *[f'{integ(lambda u: Ne(u, v), 0, 2, 60):.1e}' for v in (0.1, 2.0, 6.0)])
n = 400000
q = rng.uniform(0.5, 2, n); r = rng.uniform(0, 10, n); g = np.cos(np.pi * rng.uniform(0, 1, n) ** 2) * rng.choice([-1, 1], n)
p = np.sqrt(np.maximum(q * q + r * r - 2 * q * r * g, 1e-300))
D = eta(p) * rho(q) + drho(q) * H(p) * (q - r * g) / p
ok = 1 - g * g > 1e-9
print('    sup |D - N_e - N_o gamma|/(1-gamma^2) =', f'{np.max(np.abs(D - Ne(q, r) - No(q, r) * g)[ok] / (1 - g * g)[ok]):.3f}')
x, y, z = rng.normal(size=(3, 20000, 3)); P = np.linalg.norm(x - y, axis=1); Q = np.linalg.norm(x - z, axis=1); R = np.linalg.norm(y - z, axis=1)
gz = np.sum((x - z) * (y - z), 1) / (Q * R); ct = np.sum((y - x) * (z - x), 1) / (P * Q)
print('    cos(theta) - (q - r gamma)/p :', f'{np.max(np.abs(ct - (Q - R * gz) / P)):.1e}')

# (1)
c0f, _ = bump(0.5, 2)
den = lambda v: sum(c0f(2.0 ** i * v) for i in range(-4, 9))
def chi0(v):
    v = np.asarray(v, float); o = np.zeros_like(v); m = (v > 0.5) & (v < 2)
    s = sum(c0f(2.0 ** i * v[m]) for i in range(-3, 4)); o[m] = c0f(v[m]) / s; return o
G = Ne
def al(i, u):
    return 2.0 ** i * integ(lambda v: chi0(2.0 ** i * v) * G(u, v), 0.5 * 2.0 ** -i, 2 * 2.0 ** -i, 12)
u = 1.17
als = {i: al(i, u) for i in range(-4, 40)}
alp = {i: sum(2.0 ** (i - l) * als[l] for l in range(i, 40)) for i in range(-4, 40)}
print('(1) alpha^+_{-4} =', f'{alp[-4]:.1e}', '  max |alpha_i|, |alpha_i^+|:', f'{max(map(abs, als.values())):.3f} {max(map(abs, alp.values())):.3f}')
Gi = lambda i, v: chi0(v) * G(u, 2.0 ** -i * v) - als[i] * rho(v) + alp[i] * (rho(v) - 0.5 * rho(v / 2))
vs = np.array([0.03, 0.2, 0.9, 1.7, 4.4, 8.8])
print('    sum_i Gamma_i(u, 2^i v) - Gamma(u, v):', f'{np.max(np.abs(sum(Gi(i, 2.0 ** i * vs) for i in range(-4, 30)) - G(u, vs))):.1e}', '  int Gamma_i dv:', f'{max(abs(integ(lambda v: Gi(i, v), 0.4, 4.1, 20)) for i in range(-4, 8)):.1e}')
print('    int alpha_i du:', f'{max(abs(integ(lambda uu: np.array([al(i, a) for a in uu]) , 0.5, 2, 1)) for i in (-2, 1)):.1e}')

# (3)
npt = 60; pts = rng.normal(size=(npt, 3)) * rng.uniform(0.02, 1.6, size=(npt, 1)); m = rng.uniform(0.1, 1, npt)
dist = np.linalg.norm(pts[:, None] - pts[None], axis=2); np.fill_diagonal(dist, 1.0)
om = (pts[None] - pts[:, None]) / dist[:, :, None]       # om[x,y] = (y-x)/|y-x|
off = 1 - np.eye(npt)
chi, _ = bump(0.5, 2); chip = lambda v: chi(v) * (1 + 0.3 * np.asarray(v))
for nn in (1, 3, 5):
    for mm in (4, 5):
        tj, tk = 1.0, 2.0 ** -mm
        a = chi(dist / tj) * off / tj; b = chip(dist / tk) * off / tk
        C = np.clip(np.einsum('xyk,xzk->xyz', om, om), -1, 1)
        W = np.einsum('x,y,z,xy,xz,xyz->', m, m, m, a, b, eval_legendre(nn, C))
        pp, qq, rr = dist[:, :, None], dist[:, None, :], dist.T[None].transpose(0, 2, 1)
        arg = (pp * C - qq) / np.broadcast_to(dist[None], C.shape)
        Psi = (chi(np.broadcast_to(pp, C.shape) / tj) * eval_legendre(nn, C) - chi(np.broadcast_to(dist[None], C.shape) / tj) * eval_legendre(nn, np.clip(arg, -1, 1))) / (2 * tj)
        mask = off[:, :, None] * off[:, None, :] * off[None]
        W2 = np.einsum('x,y,z,xyz,xz->', m, m, m, Psi * mask, b)
        W = np.einsum('x,y,z,xy,xz,xyz,xyz->', m, m, m, a, b, eval_legendre(nn, C), mask)
        print(f'(3) n={nn} m={mm}: W = {W:.12e}  antisymmetrized = {W2:.12e}')
for nn in (1, 3, 5, 9):
    out = []
    for mm in range(4, 9):
        tk = 2.0 ** -mm
        p = rng.uniform(0.25, 4, 200000); q = rng.uniform(0.5, 2, 200000) * tk; g = rng.uniform(-1, 1, 200000)
        r = np.sqrt(p * p + q * q - 2 * p * q * g)
        Psi = 0.5 * (chi(p) * eval_legendre(nn, g) - chi(r) * eval_legendre(nn, np.clip((p * g - q) / r, -1, 1)))
        e = 0.25 * (chi(p + q) - chi(p - q)); o = 0.25 * (2 * chi(p) - chi(p - q) - chi(p + q))
        out.append(np.max(np.abs(Psi - e - o * g) / (1 - g * g)) * 2.0 ** mm)
    print(f'(3) n={nn}: sup |Psi - e - o gamma| 2^m / sin^2, m = 4..8:', ' '.join(f'{v:.3f}' for v in out))

# (4)
g0 = lambda t: np.exp(-1 / (1 - t * t)); tt, ww = np.polynomial.legendre.leggauss(120); gwt = g0(tt) * ww; gwt /= gwt.sum()
h = lambda a: np.tensordot(gwt, np.cos(np.multiply.outer(tt, a)), 1)
uu = np.linspace(0.51, 1.99, 161); U, V = np.meshgrid(uu, uu, indexing='ij'); du = uu[1] - uu[0]
rows = []
for eps in (0.2, 0.05):
    for mm in (0, 3, 12):
        Gm = chi0(U.ravel()).reshape(U.shape) * chi0(V.ravel()).reshape(U.shape) / (U * V) * (1 - h(eps * (mm * np.log(2) + np.log(U / V))))
        d1 = np.gradient(Gm, du, axis=0); d2 = np.gradient(d1, du, axis=0)
        rows.append(max(np.abs(Gm).max(), np.abs(d1).max(), np.abs(d2).max()) / (eps ** 2 * (1 + mm) ** 2))
print('(4) C^2 norm of Gamma_m / (eps^2 (1+m)^2) for eps = .2, .05 and m = 0, 3, 12:', ' '.join(f'{v:.2f}' for v in rows))
delta = 1 / 64.0; js = [j for j in range(-12, 13) if 2.0 ** -j >= 64 * delta]
phi = lambda v: sum(chi0(np.array([v / 2.0 ** -j]))[0] for j in js)
print('    phi at 32 delta, 33 delta, 127 delta, 128 delta, 500 delta:', *[f'{phi(k * delta):.4f}' for k in (32, 33, 127, 128, 500)])
