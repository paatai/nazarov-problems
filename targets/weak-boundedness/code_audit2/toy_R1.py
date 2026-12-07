"""Hostile audit 2, evidence only: toy test of Lemma R1 (constructor_A.md section 6.2) at small parameters.

M = 8, n = 2 scales, grid of 2^22 points on I = [-1/2,1/2). Toy martingale theta(s1,s2) (any table in [0,1]), amplitudes
lambda_1 (constant) and lambda_2(s1); Lambda_2 = lambda_2 * rho_{w_2}, w_2 = 2^{3-2M}. Compares the 1D form
B(f,f') = sum_i [ int Lambda_i c_i f' (theta_i * f) + int Lambda_i c_i f (theta_i * f') ] with the predicted main terms
B(1_J, theta 1_J) ~ (4/pi)|J| E_J[sum_{i>l} lambda_i d_i],  B(theta 1_J, theta 1_J) ~ (8/pi)|J| E_J[sum_{i>l} lambda_i theta_{i-1} d_i]
for J = I (l = 0) and for level-1 nodes J (length 2^{-(M+2)}). The rigorous error bound n 2^{12-M}|J| is useless at M = 8;
the point is only to detect a wrong constant or sign in the main term.
"""
import numpy as np
from scipy.signal import fftconvolve

P = 22
N = 2 ** P
h = 1.0 / N
M = 8
t = -0.5 + (np.arange(N) + 0.5) * h
frac = np.mod(t, 1.0)


def sign_at(level):
    pos = M * level
    q = np.floor(np.mod(frac * 2.0 ** pos, 1.0) * 4).astype(int)
    return np.where((q == 0) | (q == 3), 1, -1)


def bump(x):
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(-1.0 / (1 - x[m] ** 2))
    return out


def make_g(step):
    s = np.arange(0, 2.0 + step, step)
    wg = np.arange(-0.125, 0.125 + step / 2, step)
    w = bump(wg / 0.125)
    w /= w.sum() * step
    ind = ((s >= 0.75) & (s < 1.75)).astype(float)
    g = np.convolve(ind, w, mode="same") * step
    return s, g


S_FINE, G_FINE = make_g(1e-4)


def theta_kernel(i):
    j = M * i
    K = int(np.ceil(2.0 ** (1 - j) / h)) + 1
    offs = np.arange(-K, K + 1) * h
    return 2.0 ** j * np.interp(np.abs(offs) * 2.0 ** j, S_FINE, G_FINE, right=0.0)


def conv(f, ker):
    return fftconvolve(f, ker, mode="same") * h


s1 = sign_at(1)
s2 = sign_at(2)
# toy martingale
tab = {(1, 1): 0.95, (1, -1): 0.45, (-1, 1): 0.05, (-1, -1): 0.35}
theta = np.vectorize(lambda a, b: tab[(a, b)])(s1, s2)
th0 = np.mean(list(tab.values()))
th1 = {a: 0.5 * (tab[(a, 1)] + tab[(a, -1)]) for a in (1, -1)}
d1 = 0.5 * (th1[1] - th1[-1])
d2 = {a: 0.5 * (tab[(a, 1)] - tab[(a, -1)]) for a in (1, -1)}
lam1 = 0.8
lam2 = {1: 0.9, -1: -0.9}
lam2_t = np.where(s1 == 1, lam2[1], lam2[-1]).astype(float)
# Lambda_2 = lambda_2 * rho_w, w = 2^{3-2M}
w2 = 2.0 ** (3 - 2 * M)
Kw = int(np.ceil(w2 / h))
offs = np.arange(-Kw, Kw + 1) * h
rho = bump(offs / w2)
rho /= rho.sum() * h
Lam2 = conv(np.concatenate([lam2_t[-Kw:], lam2_t, lam2_t[:Kw]]), rho)[Kw:-Kw]  # periodic extension
Lam = {1: np.full(N, lam1), 2: Lam2}
c = {i: np.cos(2 * np.pi * 2.0 ** (M * i) * t) for i in (1, 2)}
ker = {i: theta_kernel(i) for i in (1, 2)}


def Bform(f, fp, scales=(1, 2), mask=None):
    tot = 0.0
    for i in scales:
        tot += np.sum(Lam[i] * c[i] * fp * conv(f, ker[i])) * h
        tot += np.sum(Lam[i] * c[i] * f * conv(fp, ker[i])) * h
    return tot


one = np.ones(N)
pred1 = (4 / np.pi) * (lam1 * d1 + 0.5 * (lam2[1] * d2[1] + lam2[-1] * d2[-1]))
pred2 = (8 / np.pi) * (lam1 * th0 * d1 + 0.5 * (lam2[1] * th1[1] * d2[1] + lam2[-1] * th1[-1] * d2[-1]))
b1 = Bform(one, theta)
b2 = Bform(theta, theta)
print(f"J = I: B(1,theta) = {b1:.5f}  predicted {pred1:.5f};   B(theta,theta) = {b2:.5f}  predicted {pred2:.5f}")
# level-1 nodes
L1 = 2.0 ** (-(M + 2))
rng = np.random.default_rng(3)
for trial in range(6):
    k0 = rng.integers(0, 2 ** (M + 2))
    a = -0.5 + k0 * L1
    J = ((t >= a) & (t < a + L1)).astype(float)
    sg = s1[np.argmax(J > 0)]
    lenJ = J.sum() * h
    q1 = Bform(J, theta * J, scales=(2,))
    q2 = Bform(theta * J, theta * J, scales=(2,))
    p1 = (4 / np.pi) * lenJ * lam2[sg] * d2[sg]
    p2 = (8 / np.pi) * lenJ * lam2[sg] * th1[sg] * d2[sg]
    full1 = Bform(J, theta * J)
    print(f"node {k0:4d} (s1={sg:+d}): B(1_J,th1_J)/|J| = {q1/lenJ:.4f} (pred {p1/lenJ:.4f}; scale-1 adds {(full1-q1)/lenJ:.1e}),"
          f"  B(th1_J,th1_J)/|J| = {q2/lenJ:.4f} (pred {p2/lenJ:.4f})")
