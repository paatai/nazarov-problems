"""Experiment 5: 3-fold symmetric g(z) = z exp(H(z^3)), H real polynomial with H(0)=0.

Along the ray arg z = 0:  x U'(x) = R(x) := 1 - x^2 + 3 x^3 H'(x^3).
Design R with prescribed positive roots x_m < x_s < x2 (inner max, saddle, outer max):
H'(w) = a + b w + c w^2  ->  R = 1 - x^2 + A x^3 + B x^6 + C x^9 (A,B,C = 3a,3b,3c).
The saddle x_s has q > 1 (vertical descending separatrices, mirror images).  The upper one stays
in the sector 0 < arg < pi/3 which contains no zero except 0; LOOP SADDLE iff it ends at 0.
"""
import numpy as np
from flow import Landscape


def design(xm, xs, x2):
    M = np.array([[x ** 3, x ** 6, x ** 9] for x in (xm, xs, x2)])
    rhs = np.array([-(1 - x ** 2) for x in (xm, xs, x2)])
    A, B, C = np.linalg.solve(M, rhs)
    return A, B, C


def make(A, B, C):
    a, b, c = A / 3, B / 3, C / 3
    # H(w) = a w + b w^2/2 + c w^3/3 ; h(z) = H(z^3); h'(z) = 3 z^2 H'(z^3)
    L = lambda z: 1 / z + 3 * z ** 2 * (a + b * z ** 3 + c * z ** 6)
    dL = lambda z: -1 / z ** 2 + 6 * z * (a + b * z ** 3 + c * z ** 6) + 3 * z ** 2 * (3 * b * z ** 2 + 6 * c * z ** 5)
    logabs = lambda z: np.log(abs(z)) + (a * z ** 3 + b * z ** 6 / 2 + c * z ** 9 / 3).real
    return Landscape(L, dL, zeros=[0j], logabs=logabs)


def test(xm, xs, x2, verbose=False):
    A, B, C = design(xm, xs, x2)
    ls = make(A, B, C)
    s = ls.newton(xs + 0j)
    m = ls.newton(xm + 0j)
    m2 = ls.newton(x2 + 0j)
    cs = ls.classify(s)
    if cs['kind'] != 'saddle' or abs(cs['q'].imag) > 1e-9 or cs['q'].real < 1:
        return None
    km, km2 = ls.classify(m)['kind'], ls.classify(m2)['kind']
    hd = cs['h_desc'] if cs['h_desc'].imag > 0 else -cs['h_desc']
    path, st, info = ls.trace(s + 1e-8 * hd, direction=-1, rmax=12, crit=[m, m2],
                              zero_tol=1e-4, max_step=0.005, tmax=80)
    if verbose:
        print(f"xm={xm} xs={xs} x2={x2}: A={A:.4f} B={B:.4f} C={C:.4f}; m:{km} m2:{km2} q(s)={cs['q'].real:.4f}"
              f" -> upper desc. separatrix: {st} {info}")
    return dict(A=A, B=B, C=C, km=km, km2=km2, st=st, path=path, s=s, m=m, m2=m2, ls=ls)


if __name__ == '__main__':
    hits = []
    for xm in [0.3, 0.4, 0.5, 0.6, 0.7]:
        for xs in np.arange(xm + 0.05, 1.3, 0.05):
            for x2 in np.arange(xs + 0.05, 1.8, 0.05):
                r = test(xm, xs, x2)
                if r is None:
                    continue
                if r['st'] == 'zero' and r['km'] == 'max' and r['km2'] == 'max':
                    hits.append((xm, xs, x2))
                    print('LOOP:', xm, round(xs, 3), round(x2, 3), 'A,B,C=', r['A'], r['B'], r['C'], flush=True)
    print('hits', len(hits))
