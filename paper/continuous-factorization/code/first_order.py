"""Checks at first order in beta^2 (evidence only, not proof).

Numbering refers to the paper: Theorem 1.1 (tilted factorization), Theorem 1.2 (untilted
formula), Proposition 1.3 (ballistic rays); Q is the beta^2-coefficient of the second moment.

d = 3, phi = 1_{B(0,1/2)}, R = phi * phi (lens volume), Rhat = phihat^2 (radial).
For a first-chaos kernel F(r,w) = int K(r,z) phi(z-w) dz:
    ||F||^2 = int dr (2 pi)^{-3} int Rhat(k) |Khat(r,k)|^2 dk.
First-order (beta^1) kernel of delta^{y,t}_{0,0}  :  f_1^{0,0;y,t} - g_1 - h_1           (untilted limits)
first-order kernel of tilde-delta^{y,t}_{0,0}      :  f_1^{0,0;y,t} - g_1^{(v)} - h_1^{(v)} (tilted, v=y/t)
so Q(t,y) := ||kernel||^2 is the beta^2-coefficient of <delta^2>.
Checks:
 (1) tilted Q is independent of y (shear; Theorem 1.1) and decays like t^{1-d/2} = t^{-1/2};
 (2) untilted Q along a ray y = v t tends to 4 D_1(v), D_1(v) = J_1(0) - J_1(v)  (Prop. 1.3 at first order);
 (3) untilted Q at |y| = t^sigma tends to 0, approx 4 D_1(t^{sigma-1}) + tilted part (Theorem 1.2 at first order);
 (4) J_1(v) = E_0 int_0^infty R(X_r + r v) dr via Fourier vs a real-space formula for D_1.
"""
import numpy as np
from scipy import integrate

PI = np.pi


def phihat(k):
    k = np.asarray(k, dtype=float)
    out = np.empty_like(k)
    small = k < 1e-3
    ks = k[~small]
    out[~small] = 4 * PI * (np.sin(ks / 2) - (ks / 2) * np.cos(ks / 2)) / ks**3
    out[small] = PI / 6 * (1 - k[small] ** 2 / 40)
    return out


def Rhat(k):
    return phihat(k) ** 2


def R_rad(s):
    s = np.asarray(s, dtype=float)
    return np.where(s < 1, PI / 12 * (2 + s) * (1 - s) ** 2, 0.0)


def sinc(x):
    return np.sinc(x / PI)


kap = np.exp(np.linspace(np.log(1e-7), np.log(2e3), 2500))
wk = np.gradient(np.log(kap)) * kap
RH = Rhat(kap)


def Q(t, Y, tilted, nr=500):
    """beta^2 coefficient of <delta^2> (untilted) or <tilde delta^2> (tilted) for displacement |y| = Y."""
    u = np.exp(np.linspace(np.log(1e-7), np.log(t / 2), nr))
    wu = np.gradient(np.log(u)) * u
    total = 0.0
    for r_arr in (u, t - u):
        r = r_arr[:, None]
        k = kap[None, :]
        a1 = np.exp(-r * (t - r) / (2 * t) * k**2)
        a2 = np.exp(-r * k**2 / 2)
        a3 = np.exp(-(t - r) * k**2 / 2)
        if tilted:
            M = (a1 - a2 - a3) ** 2
        else:
            s12 = sinc(k * r * Y / t)
            s13 = sinc(k * (t - r) * Y / t)
            s23 = sinc(k * Y)
            M = a1**2 + a2**2 + a3**2 - 2 * a1 * a2 * s12 - 2 * a1 * a3 * s13 + 2 * a2 * a3 * s23
        inner = (M * (k**2 * RH[None, :]) * wk[None, :]).sum(axis=1)
        total += (inner * wu).sum()
    outer = 2 * (RH * np.exp(-t * kap**2) * wk).sum()
    return (2 * PI) ** -3 * 4 * PI * (total + outer)


def J1_fourier(v):
    if v == 0:
        return (2 * PI) ** -3 * 4 * PI * (RH * wk).sum()
    return (2 * PI) ** -3 * 4 * PI * (kap**2 * RH * np.arctan(v / kap) / (kap * v) * wk).sum()


def D1_real(a):
    f = lambda s: s * R_rad(s) * (1 - (1 - np.exp(-s * a)) / (s * a))
    return integrate.quad(f, 0, 1, limit=200)[0]


if __name__ == "__main__":
    print("(4) J_1(0) Fourier =", J1_fourier(0.0), " real-space K = int_0^1 s R(s) ds = pi/60 =", PI / 60)
    for v in [0.05, 0.2, 1.0, 3.0]:
        df = J1_fourier(0.0) - J1_fourier(v)
        print(f"    v={v}: D1 Fourier={df:.6e}  D1 real-space={D1_real(v):.6e}")
    print("(1) tilted Q(t,y): y-independence and decay (expect ~ t^{-1/2})")
    for t in [1e2, 1e3, 1e4, 1e5]:
        q0 = Q(t, 0.0, tilted=True)
        print(f"    t={t:8.0f}  Q_tilt={q0:.5e}  Q_tilt*sqrt(t)={q0 * np.sqrt(t):.5f}"
              f"  untilted(y=0)={Q(t, 0.0, tilted=False):.5e}")
    print("(2) untilted along rays y = v t: expect -> 4 D_1(v)")
    for v in [0.2, 1.0]:
        for t in [1e2, 1e3, 1e4]:
            print(f"    v={v} t={t:7.0f}  Q={Q(t, v * t, tilted=False):.5e}   4D_1(v)={4 * D1_real(v):.5e}")
    print("(3) untilted at |y| = t^sigma: expect -> 0, approx 4 D_1(t^(sigma-1)) + Q_tilt")
    for sig in [0.75, 0.9]:
        for t in [1e2, 1e3, 1e4, 1e5]:
            Y = t**sig
            pred = 4 * D1_real(Y / t) + Q(t, 0.0, tilted=True)
            print(f"    sigma={sig} t={t:8.0f}  Q={Q(t, Y, tilted=False):.5e}  approx={pred:.5e}")
