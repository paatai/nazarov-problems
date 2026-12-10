"""Constructor E, section 5 (Proposition E.5, Steps 3-4): numerical evidence only.
For test bodies h = 1 + f (f a trigonometric polynomial, d_3 = 0.01) compute
    X3 = || (Phi_lam - Phi_0)'' ||   (spectral derivative of quadrature values),
    X4 = osc(E_lam - Psi_2)          (E_lam by direct quadrature, Psi_2 = h^3 Xi(theta,0)/6),
and compare with the two-scale bounds (E3-2s), (E4-2s) for the de la Vallee Poussin split at
N_0 = ceil(kappa/lam), for several kappa (the proposition holds for every split):
    RHS3 = e30 lam^2 d3 + e3< lam^2 ||rho_<''|| + e3> lam ||rho_>'|| + e3q lam d1 d2,
    RHS4 = e40 lam^2 d3 + e4< lam^2 ||rho_<''|| + e4> lam ||rho_>'||.
Ratios X/RHS must be <= 1.
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body  # noqa: E402

E30, E3LT, E3GT, E3Q = 1.40295, 0.23747, 0.63565, 2.70518
E40, E4LT, E4GT = 2.43295, 0.02918, 0.13017


def spectral_deriv(vals, order):
    NG = len(vals)
    k = 2 * np.fft.fftfreq(NG, d=1.0 / NG)
    return np.fft.ifft(np.fft.fft(vals) * (1j * k) ** order).real


def supnorm_trig(ks, a, b, d, NF=1 << 15):
    t = np.arange(NF) * np.pi / NF
    kt = np.multiply.outer(t, ks)
    C, S = np.cos(kt), np.sin(kt)
    ph = [C * a + S * b, -S * a + C * b, -(C * a + S * b), S * a - C * b][d % 4]
    return np.max(np.abs((ph * ks ** d).sum(axis=1)))


def family(name, lam, rng):
    n = int(round(1 / lam))
    n += n % 2
    if name == 'low':
        ks = np.arange(4, 22, 2)
        amp = rng.normal(size=(len(ks), 2)) / ks[:, None] ** 3
    elif name == 'low+high':
        ks = np.array([6, n])
        amp = np.array([[1.0, 0.3], [0.4, 0.2]]) / np.array([[6.0 ** 3], [float(n) ** 3]])
    elif name == 'high pair':
        ks = np.array([n, n + 6 if n > 10 else n + 2])
        amp = np.array([[1.0, 0.0], [1.0, 0.0]])
    elif name == '3/lam':
        m = 3 * n
        ks = np.array([m, m - 6])
        amp = np.array([[1.0, 0.0], [0.5, 0.5]])
    else:  # broadband up to 3/lam
        ks = np.arange(4, 3 * n + 2, 2)
        amp = rng.normal(size=(len(ks), 2)) / ks[:, None] ** 2
    a, b = amp[:, 0].copy(), amp[:, 1].copy()
    ks = ks.astype(float)
    d3 = sum(supnorm_trig(ks, a, b, d) for d in range(4))
    s = 0.01 / d3
    return ks, a * s, b * s


def check(name, lam, rng, kappas, NG):
    ks, a, b = family(name, lam, rng)
    B = Body({int(k): (a[i], b[i]) for i, k in enumerate(ks)})
    aa = [supnorm_trig(ks, a, b, d) for d in range(4)]
    d1, d2, d3 = sum(aa[:2]), sum(aa[:3]), sum(aa)
    tt = np.arange(NG) * np.pi / NG
    chunks = [slice(i, i + 256) for i in range(0, NG, 256)]
    D = np.concatenate([B.Phi(lam, tt[c]) - B.Phi0(tt[c]) for c in chunks])
    X3 = np.max(np.abs(spectral_deriv(D, 2)))
    E = np.concatenate([B.E(lam, tt[c]) for c in chunks])
    Psi2 = B.h(tt) ** 3 * B.Xi(tt, 0 * tt) / 6
    X4 = np.ptp(E - Psi2)
    res = []
    for kap in kappas:
        N0 = int(np.ceil(kap / lam))
        v = np.clip((2 * N0 - ks) / N0, 0, 1)
        al, bl, ag, bg = a * v, b * v, a * (1 - v), b * (1 - v)
        # rho_<'' = f_<'' + f_<'''',  rho_>' = f_>' + f_>'''  (exact trig sums)
        t = np.arange(1 << 15) * np.pi / (1 << 15)
        kt = np.multiply.outer(t, ks)
        C, S = np.cos(kt), np.sin(kt)
        rho_lt_2 = ((-(C * al + S * bl)) * ks ** 2 + (C * al + S * bl) * ks ** 4).sum(axis=1)
        rho_gt_1 = ((-S * ag + C * bg) * ks + (S * ag - C * bg) * ks ** 3).sum(axis=1)
        nl, ng = np.max(np.abs(rho_lt_2)), np.max(np.abs(rho_gt_1))
        R3 = E30 * lam ** 2 * d3 + E3LT * lam ** 2 * nl + E3GT * lam * ng + E3Q * lam * d1 * d2
        R4 = E40 * lam ** 2 * d3 + E4LT * lam ** 2 * nl + E4GT * lam * ng
        res.append((kap, X3 / R3, X4 / R4))
    return d2, d3, X3, X4, res


if __name__ == '__main__':
    rng = np.random.default_rng(11)
    kappas = [0.091, 0.5, 2.0, 1e9]
    lines = ["family        lam      d2        X3/(lam d3)  X4/(lam d3)   ratios X3/RHS3, X4/RHS4 for kappa = "
             + ", ".join(str(k) for k in kappas[:-1]) + ", inf (f_> = 0)"]
    worst3 = worst4 = 0.0
    for lam in [0.2, 0.1, 0.05, 0.025, 0.0125]:
        NG = 1024 if lam >= 0.05 else 2048
        for name in ['low', 'low+high', 'high pair', '3/lam', 'broadband']:
            d2, d3, X3, X4, res = check(name, lam, rng, kappas, NG)
            worst3 = max(worst3, max(r[1] for r in res))
            worst4 = max(worst4, max(r[2] for r in res))
            lines.append("%-12s  %-7.4f  %.2e  %.4f       %.4f        " % (name, lam, d2, X3 / (lam * d3), X4 / (lam * d3))
                         + "  ".join("(%.3f, %.3f)" % (r[1], r[2]) for r in res))
            print(lines[-1], flush=True)
    lines.append("max ratio X3/RHS3 = %.4f, max ratio X4/RHS4 = %.4f (both must be <= 1)" % (worst3, worst4))
    print(lines[-1])
    open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(lines) + "\n")
