"""Numerical check of Lemma J (evidence only).

S = G - v,  G = chi(Im w) Phi(w) + (1-chi(Im w)) sgn(Im w),  Phi(w) = erf(-i K sinh(w/2)),
v = Cauchy transform of g = dbar G = (i/2) chi'(Im w) (Phi - sgn Im w).
v(w) = (1/pi) int_0^{2pi} int_0^inf g(w - r e^{i th}) e^{-i th} dr dth   (no singularity).
chi: C^1 cubic smoothstep on 3pi/4 <= |y| <= 5pi/4, |chi'| <= 1.5/(pi/2) < 1.
Checks: (J1) (1+|w|)|S - sgn Im w| / beta_K <= 32 for |Im w| >= pi/2;  |v| <= beta_K;  (1+|w|)|v| <= 12 beta_K;
holomorphy: |dbar S| small compared with |dS| at points inside the gluing bands.
"""
import sys
import numpy as np
from scipy.special import erf

K = float(sys.argv[1]) if len(sys.argv) > 1 else 2.0
beta = np.exp(-K**2 / 2) / (np.sqrt(2 * np.pi) * K)
Y0, Y1 = 3 * np.pi / 4, 5 * np.pi / 4


def Phi(w):
    return erf(-1j * K * np.sinh(w / 2))


def chi(y):
    s = np.clip((np.abs(y) - Y0) / (Y1 - Y0), 0, 1)
    return 1 - (3 * s**2 - 2 * s**3)


def dchi(y):
    s = np.clip((np.abs(y) - Y0) / (Y1 - Y0), 0, 1)
    return -np.sign(y) * (6 * s - 6 * s**2) / (Y1 - Y0)


def g(om):
    y = om.imag
    out = np.zeros(om.shape, dtype=complex)
    m = (np.abs(y) > Y0) & (np.abs(y) < Y1) & (np.abs(om.real) < 6.0)
    o = om[m]
    out[m] = 0.5j * dchi(o.imag) * (Phi(o) - np.sign(o.imag))
    return out


NTH = 720
th = (np.arange(NTH) + 0.5) * 2 * np.pi / NTH
DR = 0.0025


def v(w):
    rmax = abs(w) + 9.0
    r = (np.arange(int(rmax / DR)) + 0.5) * DR
    tot = 0j
    for chunk in np.array_split(np.arange(NTH), 8):
        T = th[chunk][:, None]
        om = w - r[None, :] * np.exp(1j * T)
        tot += np.sum(g(om) * np.exp(-1j * T)) * DR * (2 * np.pi / NTH)
    return tot / np.pi


def G(w):
    y = w.imag
    c = chi(y)
    val = (1 - c) * (np.sign(y) if y != 0 else 0.0)
    if c > 0:
        val = val + c * Phi(w)
    return val


def S(w):
    return G(w) - v(w)


print(f"K={K}  beta_K={beta:.4e}  32*beta={32*beta:.4e}")
rng = np.random.default_rng(7)
# (J1) and v bounds at points with |Im w| >= pi/2
pts = []
for _ in range(60):
    x = rng.uniform(-14, 14)
    y = rng.choice([-1, 1]) * rng.uniform(np.pi / 2, 7)
    pts.append(x + 1j * y)
pts += [0 + 1j * np.pi / 2, 3 + 1j * np.pi / 2, 10 + 1j * np.pi / 2, -6 - 1j * np.pi / 2, 1 + 1j * Y0, 2 + 1j * np.pi, 8 + 3.5j]
maxJ1, maxv0, maxv1 = 0, 0, 0
for w in pts:
    vv = v(w)
    Sv = G(w) - vv
    e = abs(Sv - np.sign(w.imag))
    assert np.isfinite(e) and np.isfinite(vv), w
    maxJ1 = max(maxJ1, (1 + abs(w)) * e / beta)
    maxv0 = max(maxv0, abs(vv) / beta)
    maxv1 = max(maxv1, (1 + abs(w)) * abs(vv) / beta)
print(f"max (1+|w|)|S-sgn|/beta over {len(pts)} pts = {maxJ1:.3f}   (claimed <= 32)")
print(f"max |v|/beta = {maxv0:.4f} (claimed <= 1);  max (1+|w|)|v|/beta = {maxv1:.3f} (claimed <= 12)")

# holomorphy inside/near the gluing bands
h = 1e-3
worst = 0
for w in [0.3 + 1j * 2.6, -1.1 + 1j * 3.3, 2.0 - 1j * 2.9, 0.0 + 1j * 3.9, 4.0 + 1j * 2.4, -0.7 + 1.0j]:
    Sx = (S(w + h) - S(w - h)) / (2 * h)
    Sy = (S(w + 1j * h) - S(w - 1j * h)) / (2 * h)
    dbar = 0.5 * (Sx + 1j * Sy)
    d = 0.5 * (Sx - 1j * Sy)
    print(f"w={w:.2f}: |dbar S|={abs(dbar):.2e}  |dS|={abs(d):.2e}   |dbar G|=|g|={abs(g(np.array([w]))[0]):.2e}")
    worst = max(worst, abs(dbar))
print("max |dbar S| =", worst)
