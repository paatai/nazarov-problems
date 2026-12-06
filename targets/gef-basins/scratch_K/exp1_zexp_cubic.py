"""Experiment 1: g_c(z) = z exp(c z^3/3).

U = log|z| + (c/3) Re z^3 - |z|^2/2 ; 3-fold rotational symmetry + conjugation symmetry.
Critical points lie on rays arg z = k pi/3.  On the ray arg z = 0: 1 - r^2 + c r^3 = 0,
two roots r1 < r2 (max at r1, saddle at r2) for c < c* = 2/sqrt(27), fold at r = sqrt(3).
Question: where does the upper descending separatrix of the saddle r2 go (0 or infinity)?
If to 0, by conjugation symmetry the lower one also goes to 0: LOOP SADDLE.
"""
import numpy as np
from flow import Landscape

cstar = 2 / np.sqrt(27)


def make(c):
    L = lambda z: 1 / z + c * z ** 2
    dL = lambda z: -1 / z ** 2 + 2 * c * z
    logabs = lambda z: np.log(abs(z)) + (c / 3) * (z ** 3).real
    return Landscape(L, dL, zeros=[0j], logabs=logabs)


def real_roots(c):
    r = np.roots([c, -1, 0, 1])  # c r^3 - r^2 + 1 = 0
    r = np.sort(r[np.abs(r.imag) < 1e-12].real)
    return r[r > 0]


def ring_saddle(c):
    # ray arg = pi/3: 1 - r^2 - c r^3 = 0
    r = np.roots([-c, -1, 0, 1])
    r = r[np.abs(r.imag) < 1e-12].real
    r = r[r > 0][0]
    return r * np.exp(1j * np.pi / 3)


def run(c, eps=1e-6, verbose=True):
    ls = make(c)
    rr = real_roots(c)
    if len(rr) < 2:
        return None
    r1, r2 = rr
    m = ls.newton(r1 + 0j)
    s = ls.newton(r2 + 0j)
    sp = ls.newton(ring_saddle(c))
    cm, cs, csp = ls.classify(m), ls.classify(s), ls.classify(sp)
    # upper descending separatrix of s
    hd = cs['h_desc']
    if hd.imag < 0:
        hd = -hd
    path, st, info = ls.trace(s + eps * hd, direction=-1, rmax=60, crit=[sp, m],
                              tmax=400)
    # ascending separatrix of the ring saddle sp into the sector 0<arg<pi/3
    ha = csp['h_asc']
    # choose the one pointing clockwise (towards decreasing arg)
    cand = [ha, -ha]
    ha = min(cand, key=lambda h: np.angle(sp + 1e-3 * h))
    path2, st2, info2 = ls.trace(sp + eps * ha, direction=+1, rmax=60, crit=[m, s],
                                 tmax=400)
    if verbose:
        print(f"c={c:.6f}  max m={m.real:.6f} ({cm['kind']}, |q|={abs(cm['q']):.4f})  "
              f"saddle s={s.real:.6f} ({cs['kind']}, |q|={abs(cs['q']):.4f})  ring saddle |s'|={abs(sp):.4f} ({csp['kind']})")
        print(f"   upper desc. separatrix of s -> {st} {info}   (end point {path[-1]:.4f}, length steps {len(path)})")
        print(f"   asc. separatrix of s' into sector -> {st2} {info2}  (end {path2[-1]:.4f})")
    return dict(c=c, m=m, s=s, sp=sp, sep=(path, st, info), asc=(path2, st2, info2))


if __name__ == '__main__':
    print('c* =', cstar)
    for c in [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.33, 0.36, 0.37, 0.38, 0.384, cstar - 1e-4]:
        run(c)
