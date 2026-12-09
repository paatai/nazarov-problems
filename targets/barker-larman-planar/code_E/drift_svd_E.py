"""Constructor E, evidence only (float64): singular values of the drift operator of Prop E4.

D H(t) = sum_n [H(t+n) - H(t+n+a(t+n))],  t in [0,1)   (orbit circle of chi in its Koenigs-Fatou coordinate),
for H supported in a Fatou-time window W = [Ta, Tb] (sine basis), a(t) = drift of tau = sigma^2 (dynamics_E.py).
Norms: L^2(W, dt) -> L^2([0,1), dt), orbit modes 1 <= |j| <= J (the mode j = 0 is absorbed by the mean m).
Reports sigma_min on bands of orbit frequencies, and the leading-order prediction
sigma_j^LO = (int_W 4 sin^2(pi j a(t)) dt)^{1/2} of the slowly-modulated construction.
Usage: OMP_NUM_THREADS=2 python drift_svd_E.py coeffs.txt frac J1,J2,... band_lo band_hi
  frac: window = {a > frac * a_max};  J's: total band 1..J;  [band_lo, band_hi]: high band.
"""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from dynamics_E import load, Body, deriv, koenigs

fn = sys.argv[1]
frac = float(sys.argv[2])
Js = [int(x) for x in sys.argv[3].split(",")]
blo, bhi = int(sys.argv[4]), int(sys.argv[5])

B = Body(load(fn))
delta = B.c[2]
lam = deriv(B.chi, np.array([0.0]))[0]
xs = np.linspace(0, np.pi / 2, 6001)[1:-1]
xs = xs[(xs > 2e-3) & (xs < np.pi / 2 - 2e-3)]
t = koenigs(B, 0.0, lam, xs)
a = koenigs(B, 0.0, lam, B.tau(xs)) - t
o = np.argsort(t)
t, a = t[o], a[o]
asp = CubicSpline(t, a)
amax = a.max()
inW = t[a > frac * amax]
Ta, Tb = inW.min(), inW.max()
L = Tb - Ta
print(f"# {fn}: delta={delta}, a_max={amax:.5f}, window a>{frac}a_max: [{Ta:.3f},{Tb:.3f}] L={L:.3f}")

Jmax = max(Js + [bhi])
K = int(2.5 * Jmax * L) + 20
Mt = 4 * Jmax + 16
ti = np.arange(Mt) / Mt
ns = np.arange(int(np.floor(Ta)) - 2, int(np.ceil(Tb)) + 3)
S = (ti[:, None] + ns[None, :]).ravel()
inside = (S >= t.min()) & (S <= t.max())
Sa = S.copy()
Sa[inside] = S[inside] + asp(S[inside])
ks = np.arange(1, K + 1)


def basis(s, kk):
    v = np.sin(np.pi * np.outer(s - Ta, kk) / L)
    v[(s < Ta) | (s > Tb), :] = 0.0
    return v


jall = np.fft.fftfreq(Mt, 1.0 / Mt).astype(int)
keep = np.abs(jall) <= Jmax
jall = jall[keep]
cols = []
for c0 in range(0, K, 200):
    kk = ks[c0:c0 + 200]
    Dv = (basis(S, kk) - basis(Sa, kk)).reshape(Mt, len(ns), len(kk)).sum(axis=1)
    cols.append((np.fft.fft(Dv, axis=0) / Mt)[keep])
Fh = np.hstack(cols) * np.sqrt(2.0 / L)


def smin(lo, hi):
    rows = np.where((np.abs(jall) >= lo) & (np.abs(jall) <= hi))[0]
    s = np.linalg.svd(Fh[rows, :], compute_uv=False)
    return s.min(), rows.size


tw = np.linspace(Ta, Tb, 20001)
aw = asp(tw)


def slo(j):
    return np.sqrt(np.trapezoid(4 * np.sin(np.pi * j * aw) ** 2, tw))


jstar = 0.18 / delta ** 2
print(f"  K={K} sine modes, Mt={Mt}; j_* = 0.18/delta^2 = {jstar:.1f}")
for J in Js:
    s, nr = smin(1, J)
    lo = min(slo(j) for j in range(1, J + 1))
    print(f"  band 1..{J:4d}: sigma_min = {s:.5f}   (LO min_j sigma_j = {lo:.5f};  sigma_min/sqrt(delta) = {s/np.sqrt(delta):.4f})")
s, nr = smin(blo, bhi)
lo = min(slo(j) for j in range(blo, bhi + 1))
print(f"  high band {blo}..{bhi} ({blo/jstar:.1f}..{bhi/jstar:.1f} j_*): sigma_min = {s:.5f}   (LO min = {lo:.5f};  sqrt(2L) = {np.sqrt(2*L):.4f})")
