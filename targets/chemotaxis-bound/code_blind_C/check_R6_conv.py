"""R6: excess E(u) = D_u(a,a) - D^tr_u(a) computed by the first-passage convolution
   E(u) = int_0^u f_{a->a'}(s) D_{u-s}(a', a) ds   (f from the solver killed at a', D from the full solver),
which avoids cancellation.  Report max_u a^2 E(u) and the ratios to e^{-c(H(0)-H(a))}(1+u^{-1/2}) and e^{-c(H(a')-H(a))}(1+u^{-1/2})."""
import numpy as np
from radial import Radial, make_grid, H, R1


def run(g, a, nu=50, ns=1200):
    ap = (R1 + a) / 2
    r = make_grid(0.03, 3 * a, [(R1, 0.05 / g ** 0.5), (1.0, 0.005), (ap, 0.002 * a), (a, 0.002 * a)], n_per=300)
    F = Radial(g, r)
    K = Radial(g, r, kill_below=ap)
    iF = F.idx(a)
    iK = K.idx(F.r[iF])
    iap = F.idx(ap)
    a_ = F.r[iF]
    H0 = g / 8 * (1 - np.log(2))
    Ha = H(np.array([a_]), g)[0]
    Hap = H(np.array([ap]), g)[0]
    # hitting density s-grid (log-spaced plus linear)
    w = K.v.T @ np.exp(0.5 * K.logM)
    coefK = K.lam * K.v[iK, :] * w / np.exp(0.5 * K.logM[iK])
    coefF = F.v[iap, :] * F.v[iF, :] / np.exp(0.5 * (F.logM[iap] + F.logM[iF])) * np.exp(F.H[iF])
    us = a * a * np.exp(np.linspace(np.log(3e-3), np.log(0.3), nu))
    E = []
    for u in us:
        s = np.linspace(0, u, ns + 1)[1:-1]
        fs = np.exp(-np.outer(s, K.lam)) @ coefK
        Dv = np.exp(-np.outer(u - s, F.lam)) @ coefF
        E.append(np.trapezoid(np.clip(fs, 0, None) * np.clip(Dv, 0, None), s))
    E = np.array(E)
    j = int(np.argmax(E))
    out = dict(g=g, a=a, maxE=E[j], u_over_a2=us[j] / a / a, a2E=a * a * E[j], H0mHa=H0 - Ha, HapmHa=Hap - Ha)
    for c in [0.04, 0.08, 0.16, 0.5]:
        out[f"r0_{c}"] = np.max(E / ((1 + us ** -0.5) * np.exp(-c * (H0 - Ha))))
    for c in [0.16, 0.5, 1.0]:
        out[f"rp_{c}"] = np.max(E / ((1 + us ** -0.5) * np.exp(-c * (Hap - Ha))))
    return out


if __name__ == "__main__":
    for g in [100.0, 200.0, 400.0]:
        for a in [1.5, 2.0, 4.0, 8.0, 16.0, 32.0]:
            o = run(g, a)
            print(f"gamma={g:g} a={a:5.1f}: maxE={o['maxE']:.3e} (u/a^2={o['u_over_a2']:.3g}) a^2 maxE={o['a2E']:.3e}  H0-Ha={o['H0mHa']:.1f} H(a')-Ha={o['HapmHa']:.1f}")
            print("    vs e^{-c(H0-Ha)}(1+u^-1/2): " + ", ".join(f"c={c}:{o[f'r0_{c}']:.2e}" for c in [0.04, 0.08, 0.16, 0.5])
                  + " | vs e^{-c(H(a')-Ha)}(1+u^-1/2): " + ", ".join(f"c={c}:{o[f'rp_{c}']:.2e}" for c in [0.16, 0.5, 1.0]), flush=True)
