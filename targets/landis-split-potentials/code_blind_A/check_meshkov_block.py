"""Numerical check of the annulus construction of Section 6.2 (Meshkov's method): sup |Lap u| / |u| over [rho, rho + 6 rho^{1/3}]
must stay bounded as rho grows, and log|u| must drop by about 6 rho^{2/3}. Laplacians are computed from exact derivatives of the pieces.
Evidence only; the proof is in the report.
"""
import math

import numpy as np

# 1-periodic f: f = -4 on [-1/5, 1/5], f >= -4, mean zero; antiderivative F0 with F0(0) = 0.
XG = np.linspace(0.0, 1.0, 40001)


def smooth(t):
    t = np.clip(t, 0.0, 1.0)
    return t**3 * (10 - 15 * t + 6 * t * t)


def dsmooth(t):
    return np.where((t > 0) & (t < 1), 30 * t**2 * (1 - t) ** 2, 0.0)


def d2smooth(t):
    return np.where((t > 0) & (t < 1), 60 * t * (1 - t) * (1 - 2 * t), 0.0)


def bump(x):  # 0 on [0,1/5] and [4/5,1], 1 on [2/5, 3/5]
    return smooth((x - 0.2) / 0.2) * smooth((0.8 - x) / 0.2)


mean_b = np.trapezoid(bump(XG), XG)
AMP = 4.0 / mean_b
fG = -4 + AMP * bump(XG)
F0G = np.concatenate([[0.0], np.cumsum(0.5 * (fG[1:] + fG[:-1]) * np.diff(XG))])
dfG = np.gradient(fG, XG)


def per(arr, x):
    return np.interp(np.mod(x, 1.0), XG, arr)


def sup_ratio(rho, nr=1500, nth=1200):
    L = rho ** (1 / 3)
    N = math.ceil(rho ** (4 / 3))
    k = math.ceil((rho + 6 * L) ** (4 / 3)) - N
    T = math.pi / (N + k)
    th = np.linspace(-T, T, nth)
    f, Phi0, df = per(fG, th / T), per(F0G, th / T), per(dfG, th / T)
    Phi, dPhi, d2Phi = k * T * Phi0, k * f, k * df / T
    r1, r2 = rho + L, rho + 5 * L
    out = {}

    def glue(rs, rc, ua, dua, lapa, ub, dub, lapb):
        """chi1*ua + chi2*ub with chi1 = 1 for r <= rc+L/3, 0 for r >= rc+2L/3; chi2 = 0 for r <= rc-2L/3, 1 for r >= rc-L/3."""
        t1 = (rs - (rc + L / 3)) / (L / 3)
        c1, d1, dd1 = 1 - smooth(t1), -dsmooth(t1) / (L / 3), -d2smooth(t1) / (L / 3) ** 2
        t2 = (rs - (rc - 2 * L / 3)) / (L / 3)
        c2, d2, dd2 = smooth(t2), dsmooth(t2) / (L / 3), d2smooth(t2) / (L / 3) ** 2
        u = c1 * ua + c2 * ub
        lap = c1 * lapa + c2 * lapb + dd1 * ua + d1 * (2 * dua + ua / rs) + dd2 * ub + d2 * (2 * dub + ub / rs)
        return u, lap

    # everything is divided by rho^{-N} and by the common radial factor (r/rho)^{-N}
    # step 1
    rs = np.linspace(rho, rho + 2 * L, nr)[:, None]
    u1 = np.exp(-1j * N * th)[None, :] * np.ones_like(rs)
    F = (N + 2 * k) * th + Phi
    dF, d2F = N + 2 * k + dPhi, d2Phi
    R = np.exp(2 * k * np.log(rs / r1))
    u2 = -R * np.exp(1j * F)[None, :]
    lap2 = u2 * ((N - 2 * k) ** 2 - dF**2 + 1j * d2F)[None, :] / rs**2
    near = np.abs(th / T - np.round(th / T)) <= 0.2 - 1e-6
    lap2[:, near] = 0.0
    u, lap = glue(rs, r1, u1, -N / rs * u1, 0 * u1, u2, -(N - 2 * k) / rs * u2, lap2)
    au, al = np.abs(u), np.abs(lap)
    out["1"] = np.max(np.where(al > 0, al / np.maximum(au, 1e-300), 0.0))
    # step 2
    rs = np.linspace(rho + 2 * L, rho + 3 * L, nr // 2)[:, None]
    t = (rs - rho - 2 * L) / L
    c, dc, ddc = 1 - smooth(t), -dsmooth(t) / L, -d2smooth(t) / L**2
    hp = -(N - 2 * k) / rs
    q = hp**2 - (N + 2 * k + c * dPhi) ** 2 / rs**2 - (dc * Phi) ** 2 + 1j * (ddc * Phi + 2 * hp * dc * Phi + dc * Phi / rs + c * d2Phi / rs**2)
    out["2"] = np.max(np.abs(q))
    # step 3
    rs = np.linspace(rho + 3 * L, rho + 4 * L, nr // 2)
    t = (rs - rho - 3 * L) / L
    a, da = -2 * k + 4 * k * smooth(t), 4 * k * dsmooth(t) / L
    out["3"] = np.max(np.abs(-da / rs + ((N + a) ** 2 - (N + 2 * k) ** 2) / rs**2))
    # step 4
    rs = np.linspace(rho + 4 * L, rho + 6 * L, nr)[:, None]
    u4 = -np.exp(1j * (N + 2 * k) * th)[None, :] * np.ones_like(rs)
    u5 = np.exp(k * np.log(rs / r2)) * np.exp(-1j * (N + k) * th)[None, :]
    u, lap = glue(rs, r2, u4, -(N + 2 * k) / rs * u4, 0 * u4, u5, -(N + k) / rs * u5, 0 * u5)
    au, al = np.abs(u), np.abs(lap)
    out["4"] = np.max(np.where(al > 0, al / np.maximum(au, 1e-300), 0.0))
    # total drop of log|u|: log-slopes -(N)/r, -(N-2k)/r, -(N+a)/r, -(N+2k)/r, -(N+k)/r
    drop = N * math.log(r1 / rho) + (N - 2 * k) * math.log((rho + 3 * L) / r1)
    drop += np.trapezoid((N + a) / np.linspace(rho + 3 * L, rho + 4 * L, nr // 2), np.linspace(rho + 3 * L, rho + 4 * L, nr // 2))
    drop += (N + 2 * k) * math.log(r2 / (rho + 4 * L)) + (N + k) * math.log((rho + 6 * L) / r2)
    return out, drop / rho ** (2 / 3), k / rho ** (2 / 3)


if __name__ == "__main__":
    print("max of f:", -4 + AMP)
    for rho in (1e3, 1e4, 1e5, 1e6, 1e7):
        o, dr, kk = sup_ratio(rho)
        print(f"rho={rho:.0e}: sup|Lap u|/|u| steps 1-4 = " + ", ".join(f"{o[s]:.1f}" for s in "1234") + f"; drop/rho^(2/3) = {dr:.3f}; k/rho^(2/3) = {kk:.3f}")
