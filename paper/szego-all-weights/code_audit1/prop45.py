# Curated by Paata Ivanisvili
# Paper audit 1 of szego-all-weights: attempt to refute (4.9) for A=(x-2)^2 (k=1): c(|u-Psi(s)|^2+g(s')) <= D(s,u) <= C|u-Psi(s)|^2+g(s).
# States are parametrized by (lambda,tau); u = s' because k = 1. D = T+V(s')-V(s), T = -int log(p1^2|m|^2) dnu for the matrix (s,u,free).
import numpy as np
from scipy.optimize import minimize, brentq
from scipy.integrate import quad
rng = np.random.default_rng(1)
cat = [1, 0, 1, 0, 2, 0, 5, 0, 14, 0]
M = 256; th = 2 * np.pi * (np.arange(M) + .5) / M
w = (2 / np.pi) * np.sin(th) ** 2 * (2 * np.cos(th) - 2) ** 2 * (np.pi / M)      # sums over the full circle = integrals over (0,pi)
W = [np.sum(w * np.cos(n * th)) for n in range(5)]; nu0 = W[0]
def zeta(z): return z / 2 - np.sqrt(z / 2 - 1 + 0j) * np.sqrt(z / 2 + 1 + 0j)
def zetap(z): return .5 - (z / 4) / (np.sqrt(z / 2 - 1) * np.sqrt(z / 2 + 1))
def quot(P, l):
    n = len(P) - 1; S = [0] * n; acc = P[n]
    for i in range(n - 1, -1, -1): S[i] = acc; acc = P[i] + l * acc
    return S, acc
def N(l):
    z = zeta(l); return 2 * (-W[0] * np.log(abs(z)) - sum(2 / n * (z ** n).real * W[n] for n in range(1, 5)))
N2 = N(2.0)
def F(y): return quad(lambda x: (x - 2) ** 2 * np.sqrt(x * x - 4), 2, y, epsabs=1e-18, epsrel=1e-11)[0] if y > 2 else 0.
def state(l1, l2, tau):
    """returns (q0,p1),(q1,p2)=Psi, V, g"""
    o = []
    for j in range(5):
        P = [0] * j + [4., -4., 1.]
        if l2 > 0:
            S, v = quot(P, complex(l1, l2)); o.append((sum(s * cat[i] for i, s in enumerate(S)) - v * zeta(complex(l1, l2))).imag / l2)
        else:
            S, v = quot(P, l1); T, ww = quot(S, l1)
            o.append(sum(t * cat[i] for i, t in enumerate(T)) - ww * zeta(l1).real - v * zetap(l1))
    r = o[0] / (1 - tau); c = [x / r + tau * l1 ** j for j, x in enumerate(o)]
    q, p2 = c[1], c[2] - c[1] ** 2
    q1 = (c[3] - q ** 3 - 2 * q * p2) / p2
    pp = (c[4] - (q * q + p2) ** 2 - p2 * (q + q1) ** 2) / p2
    V = nu0 * np.log(r) + N(complex(l1, l2)) - N2; g = 0.
    if tau > 0 and l1 > 2:
        q0 = -4 + 1 - (-2 * r * l1 * c[0] + r * c[1]); qq = 1 - r                 # Q = [A zeta - rho*sum c_j z^{-j-1}]_+ ; [A zeta]_0 = -4*1 , A zeta = z-4+...
        q0 = -4 - (-2 * r * l1 * c[0] + r * c[1])
        f = lambda x: (q0 + qq * x - (x - 2) ** 2 * zeta(x).real) / (l1 - x)
        lo, hi = 2 + 1e-13, l1 - 1e-7 * (l1 - 2)
        a = brentq(f, lo, hi, xtol=1e-15) if f(lo) * f(hi) < 0 else 2.
        g = F(l1) - F(a)
    return np.array([q, np.sqrt(p2)]), np.array([q1, np.sqrt(pp)]), V, g
def T(s, u):
    z = 2 * np.cos(th); m = -np.exp(1j * th)
    m = -1 / (z - u[0] + u[1] ** 2 * m); m = -1 / (z - s[0] + s[1] ** 2 * m)
    return -np.sum(w * np.log(s[1] ** 2 * abs(m) ** 2))
def par(v):                                       # v=(log10 e, phi or -tau code)
    e = 10 ** v[0]
    if v[1] > 0: return 2 + e * np.cos(v[1]), e * np.sin(min(v[1], np.pi - 1e-4)), 0.
    return 2 + e, 0., 10 ** (1.0 * v[1])
def ratios(v):
    try:
        s, psi, Vs, gs = state(*par(v[:2])); u, _, Vu, gu = state(*par(v[2:]))
    except Exception: return None
    if max(np.hypot(s[0], s[1] - 1), np.hypot(u[0], u[1] - 1)) > DEL: return None
    d2 = np.sum((u - psi) ** 2); D = T(s, u) + Vu - Vs
    return D / (d2 + gu), (D - gs) / d2, D, d2, gs, gu
if __name__ == "__main__":
    print("Curated by Paata Ivanisvili; A=(x-2)^2")
    for DEL in (0.1, 0.03):
        lo, up, neg = [], [], 0
        for _ in range(12000):
            a = [rng.uniform(-4, -0.7), rng.uniform(0.001, np.pi) if rng.random() < .5 else rng.uniform(-6, -0.4)]
            b = [a[0] + rng.normal() * .3, rng.uniform(0.001, np.pi) if rng.random() < .5 else rng.uniform(-6, -0.4)]
            R = ratios(a + b)
            if R is None or R[3] < 1e-9: continue
            lo.append((R[0], a + b)); up.append((R[1], a + b)); neg += R[2] < -1e-13
        lo.sort(key=lambda t: t[0]); up.sort(key=lambda t: -t[0])
        def opt(sign, st):
            fun = lambda v: (lambda R: 1e3 if R is None or R[3] < 1e-9 else (R[0] if sign > 0 else -R[1]))(ratios(v))
            return min((minimize(fun, x[1], method="Nelder-Mead", options=dict(maxiter=300)) for x in st), key=lambda r: r.fun)
        o1, o2 = opt(1, lo[:3]), opt(-1, up[:3])
        print("|s|,|s'| <= %.2f: %d pairs, D<0: %d | min D/(d^2+g(s')) = %.4f (optimized %.4f) | max (D-g(s))/d^2 = %.4f (optimized %.4f)" % (DEL, len(lo), neg, lo[0][0], o1.fun, up[0][0], -o2.fun), flush=True)
