# Curated by Paata Ivanisvili
"""Kernel of the linearised operator.  Basis with the local form predicted by the functional equation
   k_+ U(T_+) - k_- U(T_-) + smoothing = 0,  k_pm = |d_sigma Gam|^{nu-1} (T_pm')^nu m w^{3-d},  U(s)=s int_{t0}^s psi tau^-2,  psi = s U'-U.
   Near t0: phi=T_+ o T_-^{-1} = t+kap (t-t0)^2+..., U ~ exp(-log q/(kap tau)) tau^gam.   Unknown U = E(t) * polynomial."""
import numpy as np
from numpy.polynomial import polynomial as Po, chebyshev as Ch, legendre as Le
from t3_linearisation import setup, linear_matrix


def symbol(K, z, h=1e-4):
    """T_+, T_-, k_+, k_- at z (derivatives in z by a 5 point rule)"""
    zz = np.concatenate([z + j * h for j in (-2, -1, 0, 1, 2)]); J, p = K.maxJ(zz); tp, tm = K.ends(zz, p); n = len(z)
    T = {1: tp.reshape(5, n), -1: -tm.reshape(5, n)}; p = p.reshape(5, n)[2]; out = {}
    for sg in (1, -1):
        dT = (T[sg][0] - 8 * T[sg][1] + 8 * T[sg][3] - T[sg][4]) / (12 * h); t = sg * T[sg][2]; w, dw, x, m = K.fun(t.copy())
        dG = z * (-2 * t * w * w + 2 * (1 - t * t) * w * dw) - 2 * (1 - z) * (x - p) * m
        out[sg] = (T[sg][2], np.abs(dG) ** (K.nu - 1) * dT ** K.nu * m * w ** (3 - K.d), dT)
    return out


def kernel(d, z0, P, Q, amp, N=12, M=40):
    K1, a, zs, t0, Ct = setup(d, z0, P, Q, amp)
    e = np.array([.004, .008, .012, .016, .02, .024]) * (1 - zs) / .3; S = symbol(K1, zs + e); tau = S[-1][0] - t0
    logq = np.log(S[-1][1] / S[1][1]); kap = (S[1][0] - S[-1][0]) / tau ** 2
    rate = np.polyfit(tau, logq / kap, 3)[::-1]                 # U'/U ~ rate(tau)/tau^2 to leading order
    C, g1 = rate[0], rate[1]
    print("d=%d amp=%g z0=%.6f t0=%.6f: log q(t0)=%.4e, kappa=%.4e, C=log q/kappa=%.5f (first order formula %.5f), exponent gam=%.3f" % (d, amp, zs, t0, np.polyfit(tau, logq, 3)[-1], np.polyfit(tau, kap, 3)[-1], C, Ct, g1))
    L = 1 - t0
    def ev(t):                                                  # psi=t U'-U and psi' for U=E T_j
        ta = t - t0; s = 2 * ta / L - 1; E = np.exp(-C * (1 / ta - 1 / L)) * (ta / L) ** g1
        r = C / ta ** 2 + g1 / ta; dr = -2 * C / ta ** 3 - g1 / ta ** 2
        I = np.eye(N); T0 = np.stack([Ch.chebval(s, I[j]) for j in range(N)], -1)
        T1 = np.stack([Ch.chebval(s, Ch.chebder(I[j])) * 2 / L for j in range(N)], -1); T2 = np.stack([Ch.chebval(s, Ch.chebder(I[j], 2)) * 4 / L ** 2 for j in range(N)], -1)
        E, r, dr, tt = E[..., None], r[..., None], dr[..., None], t[..., None]
        U1 = E * (r * T0 + T1); U2 = E * ((r * r + dr) * T0 + 2 * r * T1 + T2); return tt * U1 - E * T0, tt * U2
    zz = zs + (1 - zs) * (1 + np.cos(np.pi * (np.arange(M) + .5) / M)) / 2; J1, p1 = K1.maxJ(zz, nq=120)
    A = linear_matrix(K1, zz, p1, ev, N, nq=120, Nc=200) / (1 - zz)[:, None]; An = np.max(np.abs(A)); sv = np.linalg.svd(A / An)
    ker = sv[2][-1]; ker = ker / ker.sum()
    print("   singular values of the linearised operator:", " ".join("%.1e" % q for q in sv[1]))
    print("   kernel, coefficients of U/E in Chebyshev polynomials:", " ".join("%.1e" % q for q in ker))


if __name__ == "__main__":
    for args in ((3, .7, 1, -1.05, 1.0), (3, .7, 1, -1.05, .3), (5, .85, -1.0, .82, 1.0), (5, .85, -1.0, .82, .3), (7, .85, -1.0, 0., .5)):
        kernel(*args)
