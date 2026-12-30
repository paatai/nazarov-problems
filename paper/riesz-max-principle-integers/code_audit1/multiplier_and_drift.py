# Curated by Paata Ivanisvili
# Paper audit 1 of riesz-max-principle-integers (N047): two independent numerical tests.
# (1) Lemma 3.3: the factor C_k(beta) of the potential G_a, by direct quadrature (Funk-Hecke), and the
#     value of the whole form Q_a for a radial lambda, computed from the kernel T_a and from the multiplier.
# (2) Lemma 6.4: the identity J' = 2 int chi U^3 (n - tr C_z) and the lower bound with -(8/3) int U^3 tr((I-Pi)C_z)
#     for point masses, arbitrary projections Pi_y and chi = 1 (no edge terms).
import numpy as np
from scipy.special import gamma, eval_gegenbauer, loggamma
from scipy.integrate import quad

print("(1) Lemma 3.3")
for (d, s, a) in [(5, 2.0, 0.30), (6, 3.0, 0.15), (7, 4.03, -0.02), (4, 2.0, 0.6)]:
    lam = d / 2 - 1
    A = d + 1 - s - 2 * a
    x, wx = np.polynomial.legendre.leggauss(400)
    phi = (x + 1) * np.pi / 2
    wphi = wx * np.pi / 2

    def Psi(k, r):  # int_{S} |r e - w|^{1-s-2a} (zonal harmonic of degree k, value 1 at e)(w) dw, up to |S^{d-2}|
        c = np.cos(phi)
        z = eval_gegenbauer(k, lam, c) / eval_gegenbauer(k, lam, 1.0)
        return np.sum(wphi * (1 + r * r - 2 * r * c) ** ((1 - s - 2 * a) / 2) * z * np.sin(phi) ** (d - 2))

    def Ck(k, b):
        return gamma((k + d + b - A) / 2) * gamma((k - b) / 2) / gamma((k + A - b) / 2) / gamma((k + d + b) / 2)

    ratios = []
    for k in (0, 1, 2, 3):
        lo, hi = 1 - s - 2 * a - k, k
        for f in (0.35, 0.6):
            b = lo + f * (hi - lo)
            val = 0.0
            for (u, v) in [(-40, -3), (-3, -.3), (-.3, 0), (0, .3), (.3, 3), (3, 40)]:
                y, wy = np.polynomial.legendre.leggauss(60)
                t = u + (y + 1) * (v - u) / 2
                val += np.sum(wy * (v - u) / 2 * np.array([np.exp(-b * q) * Psi(k, np.exp(q)) for q in t]))
            ratios.append(val / Ck(k, b))
    ratios = np.array(ratios)
    print(" d=%d s=%.2f a=%.2f: quotient quadrature/C_k(beta) for k=0..3, two beta each: %.6f, relative spread %.1e"
          % (d, s, a, ratios.mean(), np.ptp(ratios) / ratios.mean()))
    # the printed multiplier on the line Re beta = 1-a
    k = np.arange(0, 6)[:, None]
    tau = np.linspace(.1, 9, 50)[None, :]
    st = d - s
    L = lambda z: loggamma(z)
    C1 = np.exp(L((k + s + a + 1j * tau) / 2) - L((k + d + 1 - a + 1j * tau) / 2) - L((k + st - a - 1j * tau) / 2))
    C1 = C1 * gamma((k - 1 + a - 1j * tau) / 2)
    b = 1 - a + 1j * tau
    C2 = gamma((k + d + b - A) / 2) * gamma((k - b) / 2) / gamma((k + A - b) / 2) / gamma((k + d + b) / 2)
    print("   printed C_k(tau) = C_k(beta) at beta=1-a+i tau: max rel. difference %.1e; min Im C_k = %.2e > 0"
          % (np.max(np.abs(C1 / C2 - 1)), C2.imag.min()))

# whole form for a radial lambda: lambda = sum of c_i (uniform probability measure on the sphere of radius r_i), smoothed in log r
d, s, a = 5, 2.0, 0.3
S = lambda m: 2 * np.pi ** (m / 2) / gamma(m / 2)
x, wx = np.polynomial.legendre.leggauss(300)
phi = (x + 1) * np.pi / 2
W = wx * np.pi / 2 * np.sin(phi) ** (d - 2)
W = W / W.sum()
g0 = 1 / (s - 1 + 2 * a)
h = 0.02
t = np.arange(-6, 6, h) + h / 2
prof = np.exp(-(t - 0.7) ** 2 / .5) - 1.4 * np.exp(-(t + 0.8) ** 2 / .3) + .5 * np.exp(-(t + 2.2) ** 2 / .4)
r = np.exp(-t)
R, Q = np.meshgrid(r, r, indexing="ij")
# T_a averaged over the sphere |u|=Q, for |v|=R, by radial symmetry
D2 = R[..., None] ** 2 + Q[..., None] ** 2 - 2 * R[..., None] * Q[..., None] * np.cos(phi)
D2 = np.maximum(D2, 1e-14)
vvu = R[..., None] ** 2 - R[..., None] * Q[..., None] * np.cos(phi)  # v.(v-u)
Ta = -D2 ** (-a) * vvu * R[..., None] ** (-s - 1) * D2 ** (-(s + 1) / 2)
Ta = Ta - (1 - a) * R[..., None] ** (-s - 1) * g0 * (D2 ** ((1 - s - 2 * a) / 2) - Q[..., None] ** (1 - s - 2 * a))
Ta = Ta @ W
# for a radial lambda the terms with P vanish; M_00 = profile * r^{-s-a} |S|^{-1/2}
lhs = -h * h * prof @ Ta @ prof
M = prof * r ** (-s - a) / np.sqrt(S(d))
taus = np.arange(-60, 60, .02) + .01
Mh = (np.exp(1j * np.outer(taus, t)) @ M) * h
A = d + 1 - s - 2 * a
be = 1 - a + 1j * taus
C0 = gamma((d + be - A) / 2) * gamma((-be) / 2) / gamma((A - be) / 2) / gamma((d + be) / 2)
# constant g: G_a * |v|^{beta-A} = C_0(beta)|v|^beta; test at real beta=-0.5 by the Fourier transforms of the powers
gconst = g0 * np.pi ** (d / 2) * gamma((A - 0) / 2 + 0) / gamma((s - 1 + 2 * a) / 2)
rhs = np.sum(taus * C0.imag * np.abs(Mh) ** 2) * .02 / (2 * np.pi) * gconst
print(" radial test of Q_a, d=5, s=2, a=0.3: kernel %.6f, multiplier %.6f" % (lhs, rhs))

print("(2) Lemma 6.4")
rng = np.random.default_rng(7)


def test(d, n, pts, mass, proj, r, H, L):
    ax = np.arange(-L, L, H)
    Z = np.stack(np.meshgrid(*([ax] * d), indexing="ij"), -1).reshape(-1, d)

    def fields(r):
        q = np.exp(-((Z[:, None, :] - pts[None]) ** 2).sum(-1) / (2 * r * r)) * mass[None]
        return q, q.sum(1) * r ** (-n)

    def J(r):
        return r ** (n - d) * (fields(r)[1] ** 3).sum() * H ** d
    e = 1e-3
    dJ = (J(r * np.exp(-e)) - J(r * np.exp(e))) / (2 * e)
    q, U = fields(r)
    p = q / np.maximum(q.sum(1, keepdims=True), 1e-300)
    ys = p @ pts
    M2 = np.einsum("zi,ia,ib->zab", p, pts, pts)
    C = (M2 - np.einsum("za,zb->zab", ys, ys)) / r ** 2
    Pi = np.einsum("zi,iab->zab", p, proj)
    trC = np.einsum("zaa->z", C)
    f = r ** (n - d) * U ** 3 * H ** d
    rhs = 2 * (f * (n - trC)).sum()
    low = -8 / 3 * (f * np.einsum("zab,zba->z", np.eye(d)[None] - Pi, C)).sum()
    return dJ, rhs, low


for (d, n) in [(2, 1), (3, 1), (3, 2)]:
    for r in (0.25, 0.6):
        N = 7
        pts = rng.uniform(-1, 1, (N, d))
        pts[:, n:] *= .3
        mass = rng.uniform(.3, 1, N)
        proj = []
        for i in range(N):
            q, _ = np.linalg.qr(np.eye(d)[:, :n] + .25 * rng.normal(size=(d, n)))
            proj.append(q @ q.T)
        dJ, rhs, low = test(d, n, pts, mass, np.array(proj), r, r / 5, 1 + 5 * r)
        print(" d=%d n=%d r=%.2f: J' = %.6f, 2int U^3(n-trC) = %.6f, lower bound %.6f, holds: %s"
              % (d, n, r, dJ, rhs, low, dJ >= low))
