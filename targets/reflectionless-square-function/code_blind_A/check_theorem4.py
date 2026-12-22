# Curated by Paata Ivanisvili
# Theorem 4: (i) numerical check of the diagonalisation (b) for a Gaussian density in R^3,
# (ii) sign of beta_l(xi) on a parameter grid under the three alternatives of (c), and outside them.
# Floating point, evidence only.
import numpy as np
from scipy.special import loggamma, gamma, eval_legendre
from scipy.integrate import quad, simpson


def k_l(l, xi, d, s, kap):
    sig = s + kap / 2
    g = lambda z: loggamma(z)
    return np.exp(g((l + sig + 1j * xi) / 2) + g((l - 1 + kap / 2 - 1j * xi) / 2)
                  - g((l + d - sig - 1j * xi) / 2) - g((l + d + 1 - kap / 2 + 1j * xi) / 2))


def const(d, s, kap):
    sp = s + kap
    return np.pi ** (d / 2 - 1) * gamma((d + 1 - sp) / 2) / (2 * (sp - 1) * gamma((sp - 1) / 2))


def check_b(s, kap, P=1.3, w=0.45):
    d, sp, sig = 3, s + kap, s + kap / 2
    al = sp - 1  # w = -(1/al) int |y-z|^{-al} rho(z) dz, density rho = exp(-|z-p|^2/(2w^2)), p = (0,0,P)
    G = lambda r: np.exp(-r * r / (2 * w * w))
    rr = np.linspace(1e-6, 12 * w, 4001)

    def W(r):
        # radial potential around p
        q = np.concatenate([np.linspace(1e-9, max(r - 1e-9, 1e-8), 2001), np.linspace(r + 1e-9, r + 12 * w, 4001)]) if r > 0 else rr
        f = G(q) * q * ((r + q) ** (2 - al) - np.abs(r - q) ** (2 - al)) / (r * (2 - al)) if r > 1e-9 else 2 * G(q) * q ** (2 - al)
        return -2 * np.pi / al * simpson(f, x=q)
    R = np.concatenate([np.linspace(0, 6, 1201)])
    Wv = np.array([W(r) for r in R])
    dW = np.gradient(Wv, R, edge_order=2)
    w0 = np.interp(P, R, Wv)
    # direct Q_0: y = r(sin th, 0, cos th)
    rg = np.concatenate([np.linspace(0, 0.2, 201)[1:], np.linspace(0.2, 6, 1200)[1:]])
    ug = np.cos(np.linspace(0, np.pi, 401))[::-1]
    RR, UU = np.meshgrid(rg, ug, indexing='ij')
    dist = np.sqrt(np.maximum(RR ** 2 + P ** 2 - 2 * RR * P * UU, 1e-30))
    wy = np.interp(dist, R, Wv)
    dwy = np.interp(dist, R, dW)
    ygw = dwy * (RR ** 2 - RR * P * UU) / dist  # y . grad w
    br = ygw - (1 - kap / 2) * (wy - w0)
    integrand = br * RR ** (-s - 1) * G(dist) * RR ** 2 * 2 * np.pi
    Q_direct = simpson(simpson(integrand, x=ug, axis=1), x=rg)
    # Mellin side
    xi = np.concatenate([np.linspace(1e-6, 2, 200), np.linspace(2, 40, 700)[1:]])
    r = np.concatenate([np.geomspace(1e-6, 0.05, 700), np.linspace(0.05, 6, 1300)[1:]])
    u, wu = np.polynomial.legendre.leggauss(200)
    Q_mell, parts = 0, []
    for l in range(0, 40):
        pl = 2 * np.pi * np.sqrt((2 * l + 1) / (4 * np.pi)) * np.sum(wu * eval_legendre(l, u) * np.exp(-(r[:, None] ** 2 + P ** 2 - 2 * r[:, None] * P * u) / (2 * w * w)), axis=1)
        g = pl * r ** (3 - sig)  # r^{-sigma} r^{d-1} dr = r^{3-sigma} dr/r for d = 3
        lr = np.log(r)
        F = np.array([simpson(g * np.exp(-1j * x * lr), x=lr) for x in xi])
        # add the piece below r[0]: p_l ~ pl[0] (r/r0)^l
        F += pl[0] * r[0] ** (3 - sig) * np.exp(-1j * xi * lr[0]) / (l + 3 - sig - 1j * xi)
        beta = const(3, s, kap) * xi * np.imag(k_l(l, xi, 3, s, kap))
        val = 2 * simpson(beta * np.abs(F) ** 2, x=xi)
        Q_mell += val
        parts.append(val)
        if l > 3 and abs(val) < 1e-7 * abs(Q_mell):
            break
    print("s=%.3f kappa=%.3f: Q direct = %.6f, Mellin sum (l<=%d) = %.6f, ratio %.5f; first parts %s"
          % (s, kap, Q_direct, l, Q_mell, Q_mell / Q_direct, np.round(parts[:4], 5)), flush=True)


def scan():
    xi = np.concatenate([np.geomspace(1e-3, 1, 40), np.linspace(1, 60, 160)])
    worst = {}
    for d in list(range(2, 15)) + [20, 30]:
        for s in np.linspace(1.02, d - 0.02, 20):
            for kap in np.linspace(0.02, min(1.98, d - s - 0.01), 8):
                if kap <= 0:
                    continue
                sp = s + kap
                P1, P2, P3 = s <= 3, sp >= d - 3, d <= 11
                m = np.inf
                for l in range(0, 25):
                    v = xi * np.imag(k_l(l, xi, d, s, kap))
                    m = min(m, np.min(np.sign(v) * np.abs(v) / np.max(np.abs(v))))
                key = ("P" if (P1 or P2 or P3) else "notP")
                if m < worst.get(key, (np.inf,))[0]:
                    worst[key] = (m, d, s, kap)
    for k, v in worst.items():
        print("%5s: min over grid of normalised beta_l(xi) = %.3e at d=%d s=%.3f kappa=%.3f" % ((k,) + v))


if __name__ == "__main__":
    import sys
    for s, kap in ((1.2, 1.6), (1.3, 1.0), (1.1, 0.4), (1.25, 1.45)):
        check_b(s, kap)
    if "scan" in sys.argv:
        scan()
