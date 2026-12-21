"""Axisymmetric caps at N: |R^s mu| along a meridian, to compare sup over S with Lambda = sup over supp mu exactly
(the maximum over supp mu is taken over theta in [0, theta_b], theta_b = edge of the cap, endpoint included).
Also the normal/tangential split.  Evidence only (relevant to Proposition 11 and to the open question whether
sqrt3 can be replaced by 1)."""
import sys
import numpy as np
from scipy.optimize import minimize_scalar
from audit_lib import sphere_field_on, make_bump, NPOLE

KW = dict(nphi=256, npan=6, ngl=20)


def meridian_point(th):
    return np.array([np.sin(th), 0.0, np.cos(th)])


def run(r0, power, s):
    f = make_bump(NPOLE, r0, power=power)
    thb = 2 * np.arcsin(r0 / 2)
    absR = lambda th: np.linalg.norm(sphere_field_on(meridian_point(th), f, s, **KW)[0])
    th = np.linspace(0, np.pi, 361)
    th = np.sort(np.concatenate([th, np.linspace(0.8 * thb, 1.6 * thb, 121), [thb]]))
    v = np.array([absR(t) for t in th])
    insupp = th <= thb
    i_in = np.argmax(np.where(insupp, v, -np.inf))
    i_all = np.argmax(v)
    # refine both maxima
    def refine(i, lo, hi):
        a, b = max(lo, th[max(i - 1, 0)]), min(hi, th[min(i + 1, len(th) - 1)])
        if b <= a:
            return v[i], th[i]
        r = minimize_scalar(lambda t: -absR(t), bounds=(a, b), method="bounded", options=dict(xatol=1e-9))
        return max(-r.fun, v[i]), (r.x if -r.fun >= v[i] else th[i])
    Lam, thL = refine(i_in, 0.0, thb)
    Lam = max(Lam, absR(thb))
    supS, thS = refine(i_all, 0.0, np.pi)
    R, U = sphere_field_on(meridian_point(thS), f, s, **KW)
    x = meridian_point(thS)
    T = R - (x @ R) * x
    print(f"cap at N, chordal radius {r0}, power {power}, s = {s}: theta_edge = {thb:.5f}; Lambda = {Lam:.8f} "
          f"(at theta = {thL:.5f}); sup_S = {supS:.8f} at theta = {thS:.5f}; ratio sup_S/Lambda = {supS / Lam:.6f}; "
          f"at the maximizer: U/2 = {U / 2:.5f}, |T| = {np.linalg.norm(T):.5f}")
    sys.stdout.flush()
    return supS / Lam


if __name__ == "__main__":
    for s in (1.05, 1.2, 1.5, 1.85):
        for r0, power in ((0.6, 4), (0.6, 1), (1.2, 4), (0.2, 4)):
            run(r0, power, s)
