"""Constructor E, section 2 (Lemma E.2(b)-(c)): numerical evidence only.
For test bodies with d_3 = 0.01 and both endpoints tau_eps, compare the computed |T|, |tau''|, |B'|, |B''|
with the bounds of Lemma E.2 (lambda_0 = 2/5 constants). Every ratio must be <= 1.
"""
import sys
import os
import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body  # noqa: E402
from identity_check_E import endpoint_data  # noqa: E402

lam0, eta0 = 0.4, 0.01
rm = 1 - eta0
Cp = lam0 * (1 + eta0) + eta0
Sm = np.sqrt(1 - Cp ** 2)
db = (1 + lam0) * eta0 / (rm * Sm)
ctau = 1.14441


def norms(B, NF=1 << 15):
    t = np.arange(NF) * np.pi / NF
    return [np.max(np.abs(B.h(t, d) - (1.0 if d == 0 else 0.0))) for d in range(4)]


if __name__ == '__main__':
    rng = np.random.default_rng(5)
    lines = ["family            lam      T/bound  tau''/(c_tau d3)  B'/bound  B''/bound"]
    worst = np.zeros(4)
    for lam in [0.4, 0.2, 0.05, 0.0125]:
        n = int(round(1 / lam))
        n += n % 2
        fams = {
            'low': {k: tuple(rng.normal(size=2) / k ** 3) for k in range(4, 22, 2)},
            'low+high': {6: (1 / 216, 0.0), n + 2: (0.3 / (n + 2) ** 3, 0.1 / (n + 2) ** 3)},
            'high pair': {n + 2: (1.0, 0.0), n + 8: (0.0, 1.0)},
            'broadband': {k: tuple(rng.normal(size=2) / k ** 2.5) for k in range(4, 3 * n + 4, 2)},
            'with mode 2': {2: (0.3, 0.1), 8: (0.02, 0.0), n + 2: (1.0 / (n + 2) ** 3, 0.0)},
        }
        for name, coef in fams.items():
            a = norms(Body(coef))
            s = 0.01 / sum(a)
            B = Body({k: (s * x, s * y) for k, (x, y) in coef.items()})
            a0, a1, a2, a3 = norms(B)
            d3 = a0 + a1 + a2 + a3
            NG = max(4096, 32 * max(coef))
            th = np.arange(NG) * np.pi / NG
            r = np.zeros(4)
            for eps in (+1, -1):
                e = endpoint_data(B, th, lam, eps)
                T = e['taup'] - 1
                r[0] = max(r[0], np.max(np.abs(T)) / ((a2 + (Cp + lam0) * a1) / (rm * Sm)))
                r[1] = max(r[1], np.max(np.abs(e['taupp'])) / (ctau * d3))
                r[2] = max(r[2], np.max(np.abs(e['Bp'])) / ((1 + lam0 * Cp) * a1 / Sm))
                bB2 = ((1 + db + lam0 * Cp) * a2 + lam0 * db * a1) / Sm + (1 + lam0 * Cp) * Cp * db * a1 / Sm ** 2
                r[3] = max(r[3], np.max(np.abs(e['Bpp'])) / bB2)
            worst = np.maximum(worst, r)
            lines.append("%-16s  %-7.4f  %.4f   %.4f            %.4f    %.4f" % (name, lam, *r))
            print(lines[-1], flush=True)
    lines.append("max ratios: T %.4f, tau'' %.4f, B' %.4f, B'' %.4f (all must be <= 1)" % tuple(worst))
    print(lines[-1])
    open(__file__.replace('.py', '_output.txt'), 'w').write("\n".join(lines) + "\n")
