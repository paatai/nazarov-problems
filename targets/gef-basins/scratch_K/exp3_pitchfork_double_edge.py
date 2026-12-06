"""Experiment 3: double edge (lens zero-saddle-zero-saddle around a degree-2 maximum)
via a symmetric pitchfork.

g(z) = (z^2+1) exp(h2 z^2 + h4 z^4), h2 = -1/2 - delta, h4 = 1.
Along the real axis U(x) = log(1+x^2) + h2 x^2 + h4 x^4 - x^2/2 = -delta x^2 + x^4/2 + O(x^6).
=> max at 0, saddles at +-sqrt(delta) (minima along the real axis, vertical descending directions).
Symmetries: z -> conj z, z -> -conj z.  The descending separatrices of the saddle s_+ go up and
down; if they end at +i and -i, then (by z -> -conj z) so do those of s_-: two saddles joining the
same two zeros  = DOUBLE EDGE, and the max at 0 has degree 2.
Also checks the flux identity: area of the lens (ascending basin of the max) = (theta_i + theta_-i)/2.
"""
import numpy as np
from flow import Landscape


def make(delta, h4=1.0):
    h2 = -0.5 - delta
    L = lambda z: 2 * z / (z ** 2 + 1) + 2 * h2 * z + 4 * h4 * z ** 3
    dL = lambda z: (2 * (z ** 2 + 1) - 4 * z ** 2) / (z ** 2 + 1) ** 2 + 2 * h2 + 12 * h4 * z ** 2
    logabs = lambda z: np.log(abs(z ** 2 + 1)) + (h2 * z ** 2 + h4 * z ** 4).real
    return Landscape(L, dL, zeros=[1j, -1j], logabs=logabs)


def polygon_area(path):
    x, y = path.real, path.imag
    return 0.5 * np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y)


def run(delta, h4=1.0):
    ls = make(delta, h4)
    m = ls.newton(0.01 + 0.0j)
    sp = ls.newton(np.sqrt(delta) + 0j)
    sm = ls.newton(-np.sqrt(delta) + 0j)
    print(f"delta={delta}: max candidate {m:.3e} -> {ls.classify(m)['kind']} |q|={abs(ls.classify(m)['q']):.4f};"
          f" s+={sp:.6f} {ls.classify(sp)['kind']} |q|={abs(ls.classify(sp)['q']):.4f};"
          f" s-={sm:.6f} {ls.classify(sm)['kind']}")
    seps = {}
    for name, s in (('s+', sp), ('s-', sm)):
        c = ls.classify(s)
        for sgn in (+1, -1):
            hd = sgn * c['h_desc']
            path, st, info = ls.trace(s + 1e-7 * hd, direction=-1, rmax=20, crit=[m],
                                      zero_tol=1e-4, max_step=0.005, tmax=50)
            seps[(name, 'up' if hd.imag > 0 else 'down')] = (path, st, info)
            print(f"   {name} descending separatrix ({'up' if hd.imag > 0 else 'down'}) -> {st} {info}")
        # ascending separatrices
        for sgn in (+1, -1):
            ha = sgn * c['h_asc']
            path, st, info = ls.trace(s + 1e-7 * ha, direction=+1, rmax=6, crit=[m, sp, sm],
                                      crit_tol=1e-5, max_step=0.005, tmax=50)
            print(f"   {name} ascending separatrix (dir {ha:.2f}) -> {st} {info} end={path[-1]:.4f}")
    # lens area: polygon s+ -> up -> i -> (s- up reversed) -> s- -> down -> -i -> s+ down reversed
    up_p = seps[('s+', 'up')][0]
    up_m = seps[('s-', 'up')][0]
    dn_p = seps[('s+', 'down')][0]
    dn_m = seps[('s-', 'down')][0]
    loop = np.concatenate([dn_p[::-1], up_p, up_m[::-1], dn_m])  # -i -> s+ -> i -> s- -> -i
    A = abs(polygon_area(loop))
    # corner angle at +i between arrival directions of the two separatrices
    def arrival_dir(path, a):
        # direction from zero a to the path point at distance ~1e-2
        d = np.abs(path - a)
        k = np.argmin(np.abs(d - 2e-3))
        return np.angle(path[k] - a)
    th_up = abs(np.angle(np.exp(1j * (arrival_dir(up_p, 1j) - arrival_dir(up_m, 1j)))))
    th_dn = abs(np.angle(np.exp(1j * (arrival_dir(dn_p, -1j) - arrival_dir(dn_m, -1j)))))
    print(f"   lens area = {A:.6f};  corner angles at i, -i: {th_up:.6f}, {th_dn:.6f};"
          f"  (theta_i+theta_-i)/2 = {(th_up + th_dn) / 2:.6f}")
    return ls, seps


if __name__ == '__main__':
    for d in [0.02, 0.05, 0.1, 0.2]:
        run(d)
