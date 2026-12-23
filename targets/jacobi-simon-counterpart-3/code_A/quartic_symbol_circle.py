"""Circle: the quartic part of Z_W(alpha) = int W log|a_alpha|^2 dtheta/2pi (two-sided, finitely supported alpha).
Left: exact values by transfer matrices, Taylor coefficients in t of Z_W(t alpha).  Right: the closed formula for the symbol
K = 1/2 { sum W(phi_i) + cot((phi1-phi3)/2) cot((phi1-phi4)/2) [W(phi1)+W(phi2)-W(phi3)-W(phi4)] }, phi1+phi2 = phi3+phi4."""
import numpy as np
rng = np.random.default_rng(1)
# W trig polynomial >= 0
crit = [(0.7, 2), (2.1, 1), (-1.3, 2)]
def W(th):
    r = np.ones_like(th)
    for t, m in crit:
        r = r * (2 - 2 * np.cos(th - t)) ** m
    return r
def Z(al, W=W, M=4096):
    th = 2 * np.pi * np.arange(M) / M
    z = np.exp(1j * th)
    # vector (u, w), M_n = 1/rho [[1, -conj(al) z^{-n-1}],[-al z^{n+1}, 1]] ; a = lower right entry of the product
    u = np.zeros(M, complex); w = np.ones(M, complex)
    lr = 0.0
    for n, a in enumerate(al):
        u, w = u - np.conj(a) * z ** (-(n + 1)) * w, w - a * z ** (n + 1) * u
        lr += -np.log(1 - abs(a) ** 2)
    L = 2 * np.log(np.abs(w)) + lr
    return np.mean(W(th) * L)
n = 7
al = (rng.normal(size=n) + 1j * rng.normal(size=n)) * 0.3
ts = np.array([0.05, 0.1, 0.15, 0.2, 0.25, 0.3])
vals = np.array([Z(t * al) for t in ts])
A = np.array([[t ** (2 * k) for k in range(1, 7)] for t in ts])
co = np.linalg.solve(A, vals)
print('Q2,Q4,Q6 by fit:', co[:3])
th = 2 * np.pi * np.arange(4096) / 4096
ah = lambda ph: sum(al[k] * np.exp(1j * k * ph) for k in range(n))
print('Q2 formula', np.mean(W(th) * abs(ah(th)) ** 2))
M = 64
g = 2 * np.pi * np.arange(M) / M
p1 = (g + 0.0123)[:, None, None]; p3 = (g + 0.0311)[None, :, None]; p4 = (g + 0.0457)[None, None, :]
p2 = p3 + p4 - p1
cot = lambda x: 1 / np.tan(x)
K = 0.5 * (W(p1) + W(p2) + W(p3) + W(p4) + cot((p1 - p3) / 2) * cot((p1 - p4) / 2) * (W(p1) + W(p2) - W(p3) - W(p4)))
Q4 = 0.25 * np.mean(K * ah(p1) * ah(p2) * np.conj(ah(p3)) * np.conj(ah(p4)))
print('Q4 formula', Q4)
