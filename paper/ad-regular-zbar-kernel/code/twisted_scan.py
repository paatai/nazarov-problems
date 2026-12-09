"""Energy-per-scale ratio J_K/J_C for twisted self-similar families (all SSC, similarity dimension 1).

Families (common map rotation alpha unless stated):
  H6   six maps, ratio 1/6, fixed points at hexagon vertices;
  H7   seven maps, ratio 1/7, hexagon vertices + centre;
  T3   three maps, ratio 1/3, triangle vertices;
  H6alt  hexagon, maps rotate alternately by +alpha / -alpha (period-2 pattern);
  H6refl hexagon, each map = reflection in the line through 0 at angle alpha/2 (z -> e^{i alpha} conj(z)), ratio 1/6.
alpha = pi/3, pi, 5pi/3 (and the reflections with alpha/2 = pi/6 + k pi/3) are the twisted finite-group cases
(Theorem B: J_0^K > 0); generic alpha is the infinite-group (open) case.
Usage: python3 twisted_scan.py FAMILY Lmax   -> writes twisted_scan_FAMILY.txt
"""
import sys
import numpy as np
from ssc_tools import J_ratio, richardson


def family(name, alpha):
    hexa = np.exp(2j * np.pi * np.arange(6) / 6)
    tri = np.exp(2j * np.pi * np.arange(3) / 3 + 1j * np.pi / 2)
    if name == 'H6':
        a = np.exp(1j * alpha) / 6
        return [(a, v * (1 - a), False) for v in hexa]
    if name == 'H7':
        a = np.exp(1j * alpha) / 7
        return [(a, v * (1 - a), False) for v in np.concatenate([hexa, [0]])]
    if name == 'T3':
        a = np.exp(1j * alpha) / 3
        return [(a, v * (1 - a), False) for v in tri]
    if name == 'H6alt':
        out = []
        for k, v in enumerate(hexa):
            a = np.exp(1j * alpha * (1 if k % 2 == 0 else -1)) / 6
            out.append((a, v * (1 - a), False))
        return out
    if name == 'H6refl':
        a = np.exp(1j * alpha) / 6
        return [(a, v - a * np.conj(v), True) for v in hexa]   # fixes v
    if name == 'Sq4':
        a = np.exp(1j * alpha) / 4
        return [(a, v * (1 - a), False) for v in (1 + 1j, -1 + 1j, -1 - 1j, 1 - 1j)]
    raise ValueError(name)


def family2(alpha, beta):
    """H7 with outer maps rotated by alpha and the centre map rotated by beta."""
    hexa = np.exp(2j * np.pi * np.arange(6) / 6)
    a, b = np.exp(1j * alpha) / 7, np.exp(1j * beta) / 7
    return [(a, v * (1 - a), False) for v in hexa] + [(b, 0j, False)]


if __name__ == "__main__":
    name = sys.argv[1]
    Lmax = int(sys.argv[2])
    m = len(family(name, 0.0))
    rho = 1.0 / m
    alphas = [k * np.pi / 12 for k in range(25)] + [1.0, np.sqrt(2), (3 - np.sqrt(5)) * np.pi]
    lines = ["family %s, m=%d, ratio 1/%d, levels up to L=%d; J^(L)=3(Q_L-Q_{L-1}), Richardson factor rho=%.4f" % (name, m, m, Lmax, rho),
             "alpha/pi    J_K(L-1)   J_K(L)    J_C(L)    ratio(L)   ratio(extrap)"]
    for al in alphas:
        res = J_ratio(family(name, al), Lmax)
        jk = [r[2][0] for r in res]
        jc = [r[2][1] for r in res]
        JK, JC = richardson(jk, rho), richardson(jc, rho)
        lines.append("%8.5f  %9.6f %9.6f %9.6f   %8.5f   %8.5f" % (al / np.pi, jk[-2], jk[-1], jc[-1], jk[-1] / jc[-1], JK / JC))
        print(lines[-1], flush=True)
    open('twisted_scan_%s.txt' % name, 'w').write('\n'.join(lines) + '\n')
