"""Numerical test of the main theorems (one process; evidence, not proof).

I_2(nu, r) = P(|Z - Z'| <= r) and I_q(nu, r) are computed for discrete
approximations of nu whose atoms are the images f_u(0) + g_v(0) of all stopping
words with contraction much smaller than r.  No use is made of the coincidences
found in the paper: all atoms are sorted and the balls are counted.

 A. Theorem 1(b), eps = 1/100, q = 2 and q = 3, and Theorem 1(a), q = 2.
 B. Theorem 2(b)(i) and (ii), q = 2.
 C. Theorem 8, lambda = 1/4, gamma = 1, b = (1,0), q = 2, at e_0, at R_gamma e_0
    and at a direction far from the first ones.
"""
import numpy as np
from math import log, sqrt, pi, cos, sin


def words(maps, p, rmin):
    """Positions f_u(0) and masses p_u of all u with ratio <= rmin < ratio(u^-)."""
    x, r, w = np.zeros(1), np.ones(1), np.ones(1)
    X, W = [], []
    while len(x):
        nx, nr, nw = [], [], []
        for (a, b), pi_ in zip(maps, p):
            nx.append(x + r * b); nr.append(r * a); nw.append(w * pi_)
        x, r, w = map(np.concatenate, (nx, nr, nw))
        done = r <= rmin * (1 + 1e-9)
        X.append(x[done]); W.append(w[done])
        x, r, w = x[~done], r[~done], w[~done]
    return np.concatenate(X), np.concatenate(W)


def Iq(z, w, rs, q=2):
    """int nu(B(x,r))^(q-1) dnu for the atomic measure with atoms z, masses w."""
    o = np.argsort(z, kind='stable'); z, w = z[o], w[o]
    c = np.concatenate([[0.0], np.cumsum(w)])
    out = []
    for r in rs:
        hi = np.searchsorted(z, z + r * (1 + 1e-9), side='right')
        lo = np.searchsorted(z, z - r * (1 + 1e-9), side='left')
        out.append(float(np.sum(w * (c[hi] - c[lo])**(q - 1))))
    return np.array(out)


def table(name, rs, I, q, bound, naive):
    L = np.log(rs)
    sl = np.diff(np.log(I)) / np.diff(L) / (q - 1)
    print(f'{name}\n   upper bound of the paper for D_q^+: {bound:.5f};  value predicted by the identity: {naive:.5f}')
    print('   local slopes of log I_q/((q-1) log r):', ' '.join(f'{s:.4f}' for s in sl))
    k = len(sl) // 2
    ls = np.polyfit(L[k:], np.log(I[k:]), 1)[0] / (q - 1)
    print(f'   least squares over the smaller half of the scales: {ls:.4f}')
    return sl


def conv(x, w, y, v):
    return (x[:, None] + y[None, :]).ravel(), (w[:, None] * v[None, :]).ravel()


def bis(f, lo, hi):
    for _ in range(100):
        m = (lo + hi) / 2
        if f(m) < 0: lo = m
        else: hi = m
    return lo


print('A. Theorem 1')
g = [(1 / 3, 0.0), (1 / 3, 2 / 3)]
M1 = g + [(1 / 4, 3 / 8)]
l3 = log(3)


def triadic(eps, N, q):
    """Theorem 1 by convolution on a grid of mesh 3^-N (exact masses of cylinders of length <= 3^-N)."""
    p = (1 - eps) / 2
    x, w = words(M1, [p, p, eps], 3.0**-N)
    y, v = words(g, [.5, .5], 3.0**-N)
    n = 3**N
    a = np.bincount(np.minimum((x * n + 1e-6).astype(np.int64), n - 1), w, n)
    b = np.bincount(np.minimum((y * n + 1e-6).astype(np.int64), n - 1), v, n)
    m = 1 << int(np.ceil(np.log2(2 * n)))
    c = np.maximum(np.fft.irfft(np.fft.rfft(a, m) * np.fft.rfft(b, m), m)[:2 * n], 0)
    C = np.concatenate([[0.0], np.cumsum(c)])
    idx = np.arange(2 * n)
    out, rs = [], []
    for k in range(2, N - 1):
        R = 3**(N - k)
        out.append(float(np.sum(c * (C[np.minimum(idx + R + 1, 2 * n)] - C[np.maximum(idx - R, 0)])**(q - 1))))
        rs.append(3.0**-k)
    return np.array(rs), np.array(out)


beta = lambda p, q: (q * log(2 / p) - log(2 + 2**q)) / ((q - 1) * l3)
for eps, q in ((.01, 2), (.01, 3), (.05, 2)):
    rs, I = triadic(eps, 14, q)
    table(f' eps={eps}, q={q}', rs, I, q, beta((1 - eps) / 2, q), 1.0)

print('B. Theorem 2(b)')
M2 = [(1 / 16, 0.0), (1 / 16, .5), (1 / 36, .25), (1 / 36, .75)]
G2 = [(1 / 24, 0.0), (1 / 24, .5)]
l24 = log(24)
sg = bis(lambda x: 1 - 16**-x - 36**-x, .1, .5)
s = bis(lambda x: .5 - 16**-x - 36**-x, .1, .9)
al = 2 * 16**-s
for nm, p, ph, D, bd in (
        ('(i)', .5 * 16**-sg, .5 * 36**-sg, 2 * sg, 2 * sg + log(2) / l24 - log(9 / 8) / (2 * l24)),
        ('(ii)', 16**-s, 36**-s, s, s + log(2) / l24 - log(4.5 * al * (1 - al)) / (2 * l24))):
    N = 7
    x, w = words(M2, [p, p, ph, ph], 24.0**-N / 2)
    y, v = words(G2, [.5, .5], 24.0**-N / 2)
    z, u = conv(x, w, y, v)
    rs = 2 * 24.0**-np.arange(1, N)
    I = Iq(z, u, rs)
    naive = D + log(2) / l24
    table(f' {nm}: {len(z)} atoms', rs, I, 2, bd, naive)
    print('   I_2(nu,r) r^(-D(mu)-D(mu\')):', ' '.join(f'{a * r**-naive:.4f}' for a, r in zip(I, rs)))

q = 3
tau = bis(lambda x: 1 - 2 * 4**(-1 / q) * (16**(-x / q) + 36**(-x / q)), .01, 5)
p, ph = 4**(-1 / q) * 16**(-tau / q), 4**(-1 / q) * 36**(-tau / q)
th = (2 + 2**q) / 4
N = 6
x, w = words(M2, [p, p, ph, ph], 24.0**-N / 2)
y, v = words(G2, [.5, .5], 24.0**-N / 2)
z, u = conv(x, w, y, v)
rs = 2 * 24.0**-np.arange(1, N)
naive = tau / (q - 1) + log(2) / l24
table(f' Theorem 2(c), q = 3, p = {p:.4f}: {len(z)} atoms', rs, Iq(z, u, rs, q), q,
      naive - log(th * th / (2 * th - 1)) / (2 * (q - 1) * l24), naive)

print('C. Theorem 8, lambda = 1/4')
lam, gam, b = .25, 1.0, 1.0 + 0j
rot = np.exp(1j * gam)
z = np.zeros(1, complex); lin = np.ones(1, complex)
N = 21
for _ in range(N):
    z = np.concatenate([z, z + lin * b]); lin = np.concatenate([lin * lam * rot, lin * lam / rot])
w = np.full(len(z), 1.0 / len(z))
d = (lam * rot - 1) * b
e0 = 1j * d / abs(d)
bd = .5 - .5 * log((1 + sqrt(2)) / 2) / log(4)
rs = 4.0**-np.arange(2, N - 5)
for nm, e in (('e_0', e0), ('R_gamma e_0', e0 * rot), ('R_{-2 gamma} e_0', e0 * rot**-2), ('e_0 rotated by pi/2 + 0.123', e0 * np.exp(1j * (pi / 2 + .123)))):
    I = Iq((z * np.conj(e)).real, w, rs)
    table(f' e = {nm}', rs, I, 2, bd, .5)
q = 4
zq = bis(lambda t: (2**q - 2) * t * t / 4 - sqrt(1 - t * t), 0, 1)
table(' e = e_0, q = 4', rs, Iq((z * np.conj(e0)).real, w, rs, q), q, .5 - log(1 / zq) / ((q - 1) * log(4)), .5)
