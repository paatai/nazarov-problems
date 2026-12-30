# Curated by Paata Ivanisvili
# Numerical test of Theorem 1.10 of paper/reflectionless-symmetry for d = 3 (n = 2).
# Layers (1+sigma(kx))dx on y = j+(-1)^j h(kx), h = alpha(c + higher modes).
# Field on the layer 0 from the heat representation of K; Newton's method for (h, sigma, k).
import sys
import numpy as np
from math import gamma, pi
from scipy.special import roots_jacobi, roots_hermite, kv
from scipy.optimize import brentq

n = 2
beta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
alpha = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
DEG = int(sys.argv[3]) if len(sys.argv) > 3 else 5
s = n + beta
A = 1.0 / gamma((s + 1) / 2)
cp = pi ** (n / 2) / (2 * gamma((s + 1) / 2))          # the constant c' of Lemma 9.1

# ---------- linear theory: E(r) of the proof of Theorem 1.10 ----------
c1 = cp * 2 ** (1 - beta) * gamma((1 - beta) / 2) / (1 + beta)


def d2q(r, t):
    # second t-derivative of q(r,t); integral over L in closed form by Bessel functions
    # int L^{a-1} exp(-L t^2 - r^2/(4L)) dL = 2 (r/(2t))^a K_a(r t)
    def I(a):
        return 2 * (r / (2 * t)) ** a * kv(a, r * t)
    return 2 * cp * (I((beta + 1) / 2) - 2 * t * t * I((beta + 3) / 2))


def phi1(t):
    # phi'(t)
    c0 = 2 * cp * gamma((1 + beta) / 2)
    return -beta * c0 * t ** (-1 - beta)


from scipy.special import zeta


def Elin(r):
    total = c1 * r ** (1 + beta) + 2 * phi1(1.0) * zeta(1 + beta)
    for i in range(1, 60):
        total -= 2 * (-1) ** i * d2q(r, float(i))
    return total


kstar = brentq(Elin, 0.5, 20)

# ---------- quadrature in L ----------
Lmin, L0 = 0.03, 45.0
x, w = np.polynomial.legendre.leggauss(64)
v = 0.5 * (np.log(L0) - np.log(Lmin)) * x + 0.5 * (np.log(L0) + np.log(Lmin))
Ls = np.exp(v)
wL = w * 0.5 * (np.log(L0) - np.log(Lmin)) * Ls
# L > L0: w = 1/L, weight w^{-(1+beta)/2}
xj, wj = roots_jacobi(10, 0.0, -(1 + beta) / 2)
ws = (xj + 1) / 2 / L0
ww = wj * (0.5 / L0) ** (1 - (1 + beta) / 2)
uh, wh = roots_hermite(26)
U1, U2 = np.meshgrid(uh, uh, indexing="ij")
WH = np.outer(wh, wh)

G = 32
th = 2 * pi * np.arange(G) / G
TH1, TH2 = np.meshgrid(th, th, indexing="ij")
fr = np.fft.fftfreq(G, 1.0 / G)
M1, M2 = np.meshgrid(fr, fr, indexing="ij")
MM = M1 ** 2 + M2 ** 2

odd = [(a, b) for a in range(DEG + 1) for b in range(a + 1) if (a + b) % 2 == 1 and a + b <= DEG]
even = [(a, b) for a in range(DEG + 1) for b in range(a + 1) if (a + b) % 2 == 0 and 0 < a + b <= DEG - 1]


def basis(m, t1, t2):
    a, b = m
    return np.cos(a * t1) * np.cos(b * t2) + np.cos(b * t1) * np.cos(a * t2)


def dbasis(m, t1, t2):
    a, b = m
    return (-a * np.sin(a * t1) * np.cos(b * t2) - b * np.sin(b * t1) * np.cos(a * t2),
            -b * np.cos(a * t1) * np.sin(b * t2) - a * np.cos(b * t1) * np.sin(a * t2))


# (1,0) gives cos t1 + cos t2 = c
def make(coef, modes):
    def f(t1, t2):
        r = 0.0 * t1
        for cc, m in zip(coef, modes):
            r = r + cc * basis(m, t1, t2)
        return r
    return f


def field(k, hc, sc, pts):
    h = make(hc, odd)
    sg = make(sc, even)
    H = h(TH1, TH2)
    S = 1 + sg(TH1, TH2)
    out = np.zeros((len(pts), 3))
    for ip, (p1, p2) in enumerate(pts):
        g = float(h(np.array(p1), np.array(p2)))
        ph = np.exp(1j * (M1 * p1 + M2 * p2))
        for L, wl in zip(Ls, wL):
            I = int(np.ceil(np.sqrt(40.0 / L))) + 1
            i = np.arange(-I, I + 1)
            sgn = np.where(i % 2 == 0, 1.0, -1.0)
            # sum over the layers i of e^{-L D^2} and D e^{-L D^2}
            D = (-i + g)[:, None, None] - sgn[:, None, None] * H[None]
            e = np.exp(-L * D * D)
            F0 = np.fft.fft2(e.sum(0) * S) / G ** 2
            F1 = np.fft.fft2((D * e).sum(0) * S) / G ** 2
            gau = (pi / L) * np.exp(-k * k * MM / (4 * L))
            fac = wl * A * L ** ((s - 1) / 2)
            out[ip, 2] += fac * np.real((F1 * gau * ph).sum())
            out[ip, 0] += fac * np.real((F0 * (-1j) * k * M1 / (2 * L) * gau * ph).sum())
            out[ip, 1] += fac * np.real((F0 * (-1j) * k * M2 / (2 * L) * gau * ph).sum())
        for wv, wl in zip(ws, ww):
            r = np.sqrt(wv)
            D = g - h(p1 - k * r * U1, p2 - k * r * U2)
            e = np.exp(-D * D / wv) * (1 + sg(p1 - k * r * U1, p2 - k * r * U2)) * WH
            # measure: L^{(s-1)/2} L^{-n/2} dL = w^{-(beta-1)/2-2} dw = w^{-(1+beta)/2} (1/w) dw
            fac = wl * A / wv
            out[ip, 2] += fac * (D * e).sum()
            out[ip, 0] += fac * (r * U1 * e).sum()
            out[ip, 1] += fac * (r * U2 * e).sum()
    return out


m = 12
g1 = 2 * pi * (np.arange(m) + 0.25) / m
pts = [(a, b) for a in g1[:m // 2] for b in g1[:m // 2] if b <= a + 1e-12]
P1 = np.array([p[0] for p in pts])
P2 = np.array([p[1] for p in pts])
BN = np.stack([basis(mm, P1, P2) for mm in odd], 1)
DB = [dbasis(mm, P1, P2) for mm in even]
BT = np.concatenate([np.stack([d[0] for d in DB], 1), np.stack([d[1] for d in DB], 1)], 0)


def residual(vec, full=False):
    k = vec[0]
    hc = np.concatenate([[alpha], vec[1:len(odd)]])
    sc = vec[len(odd):]
    f = field(k, hc, sc, pts)
    a = np.linalg.lstsq(BN, f[:, 2], rcond=None)[0]
    b = np.linalg.lstsq(BT, np.concatenate([f[:, 0], f[:, 1]]), rcond=None)[0]
    if full:
        return f
    return np.concatenate([a, b])


if __name__ == "__main__":
    print("beta", beta, "alpha", alpha, "s", s, " zero k_* of E:", kstar)
    # test of the linear part: h = eps c, sigma = 0
    eps = 1e-3
    for k in (0.7 * kstar, 1.5 * kstar):
        f = field(k, [eps] + [0] * (len(odd) - 1), [0.0] * len(even), pts[:3])
        cc = np.cos(P1[:3]) + np.cos(P2[:3])
        print("k", round(k, 4), " N_0/(eps c):", f[:, 2] / eps / cc, " E(k):", Elin(k))
    vec = np.zeros(len(odd) + len(even))
    vec[0] = kstar
    for it in range(6):
        r0 = residual(vec)
        print("Newton", it, "k", vec[0], "|coefficients of the residual|", np.abs(r0).max(), flush=True)
        if np.abs(r0).max() < 1e-12:
            break
        J = np.zeros((len(r0), len(vec)))
        for q in range(len(vec)):
            d = np.zeros_like(vec)
            d[q] = 1e-6
            J[:, q] = (residual(vec + d) - r0) / 1e-6
        vec = vec - np.linalg.solve(J, r0)
    f = residual(vec, True)
    f0 = field(kstar, [alpha] + [0] * (len(odd) - 1), [0.0] * len(even), pts)
    print("k(alpha) =", vec[0], " (k-k_*)/alpha^2 =", (vec[0] - kstar) / alpha ** 2)
    print("h modes", [(mm, float("%.3e" % c)) for mm, c in zip(odd, np.concatenate([[alpha], vec[1:len(odd)]]))])
    print("sigma modes", [(mm, float("%.3e" % c)) for mm, c in zip(even, vec[len(odd):])])
    print("max |field| on all test points: solution %.3e, first approximation (k_*, alpha c, 0) %.3e" % (np.abs(f).max(), np.abs(f0).max()))
