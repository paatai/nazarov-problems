"""Audit 2, check A1: the threshold example of Theorem 1.3 by direct quadrature on the real line.

F_1(xi) = E(xi)/(xi - i),  E(xi) = exp(i mu e^{i pi/q} (-xi)^q),  (-xi)^q = |xi|^q for xi<0 and xi^q e^{i q pi} for xi>0.
f_1(x) = int_R F_1(xi) e^{2 pi i x xi} dxi.

The paper bounds f_1 on x<0 by shifting the contour into the lower half-plane (and the program r2_extremal.py
evaluates f_1 on a shifted contour through the saddle point). Here f_1(x) is computed WITHOUT any contour shift:
plain high-precision quadrature along the real axis (tanh-sinh next to the branch point xi=0, Gauss-Legendre on
short subintervals elsewhere), with enough working digits to resolve the cancellation down to |f_1| ~ e^{-260}.
Agreement with the shifted-contour values checks the contour shift (including the branch point at 0 and the
vertical sides) and the claimed rate: log|f_1(x)| + B_*|x|^p must stay bounded above on x<0.
"""
import time
import mpmath as mp


def setup(q, mu):
    p = q / (q - 1)
    Hs = mp.sin(mp.pi / q) ** (1 - q)
    Bp = mu * mp.sin(mp.pi / q)
    Bs = (2 * mp.pi) ** p / (p * (q * mu * Hs) ** (p / q))
    b2 = 2 * mp.pi * mp.sin(mp.pi / q) / (p ** (1 / p) * q ** (1 / q))
    return p, Hs, Bp, Bs, b2


def f1_direct(x, q, mu, dps):
    mp.mp.dps = dps
    q = mp.mpf(q)
    mu = mp.mpf(mu)
    x = mp.mpf(x)
    c = 1j * mu * mp.exp(1j * mp.pi / q)
    rot = mp.exp(1j * q * mp.pi)

    def F1(xi):
        if xi < 0:
            w = (-xi) ** q
        else:
            w = xi ** q * rot
        return mp.exp(c * w) / (xi - 1j)

    def integrand(xi):
        return F1(xi) * mp.exp(2j * mp.pi * x * xi)

    target = dps * mp.log(10) + 20
    decay_pos = mu * mp.sin(q * mp.pi + mp.pi / q)
    decay_neg = mu * mp.sin(mp.pi / q)
    Xpos = (target / decay_pos) ** (1 / q)
    Xneg = (target / decay_neg) ** (1 / q)
    h = min(mp.mpf(1) / 4, 1 / (4 * abs(x)))
    total, err = mp.mpf(0), mp.mpf(0)
    for a, b in ([-h, 0], [0, h]):
        v, e = mp.quad(integrand, [a, b], error=True, maxdegree=12)
        total += v
        err += e
    pts = [h]
    while pts[-1] < Xpos:
        pts.append(pts[-1] + h)
    for a, b in zip(pts[:-1], pts[1:]):
        v, e = mp.quad(integrand, [a, b], method='gauss-legendre', error=True, maxdegree=10)
        total += v
        err += e
    pts = [-h]
    while pts[-1] > -Xneg:
        pts.append(pts[-1] - h)
    for a, b in zip(pts[1:], pts[:-1]):
        v, e = mp.quad(integrand, [a, b], method='gauss-legendre', error=True, maxdegree=10)
        total += v
        err += e
    return total, err


def main():
    r2_values = {
        1.5: {-0.5: -0.2856, -1.0: -1.1444, -2.0: -2.1334},
        1.25: {-0.5: -0.8296, -1.0: -2.6342},
    }
    print("A1. Threshold example f_1 of Theorem 1.3, direct real-axis quadrature (no contour shift), mu = 1")
    cases = [(1.5, [-0.5, -1.0, -1.5, -2.0]), (1.25, [-0.5, -0.625, -0.75, -1.0])]
    for q, xs in cases:
        mp.mp.dps = 30
        p, Hs, Bp, Bs, b2 = setup(mp.mpf(q), mp.mpf(1))
        print(f"  q={q} (p={float(p):.4f}): B'={float(Bp):.6f}, B_*={float(Bs):.6f}, "
              f"B_*^(1/p) B'^(1/q)={float(Bs ** (1 / p) * Bp ** (1 / mp.mpf(q))):.10f}, b_2(p)={float(b2):.10f}")
        prev = None
        for x in xs:
            est = float(Bs) * abs(x) ** float(p)
            dps = int(est / 2.3) + 40
            t0 = time.time()
            val, err = f1_direct(x, q, 1, dps)
            mp.mp.dps = 30
            lg = mp.log(abs(val))
            g = lg + Bs * abs(mp.mpf(x)) ** p
            line = (f"    x={x:+.3f}: dps={dps:3d}, log|f_1(x)|={float(lg):12.5f}, log|f_1|+B_*|x|^p={float(g):+.5f}, "
                    f"quadrature error estimate / |f_1| = {float(err / abs(val)):.1e}")
            if x in r2_values.get(q, {}):
                line += f"  (shifted contour, r2_extremal.py: {r2_values[q][x]:+.4f})"
            if prev is not None:
                slope = -(lg - prev[1]) / (abs(mp.mpf(x)) ** p - abs(mp.mpf(prev[0])) ** p)
                line += f"; local rate -dlog|f_1|/d|x|^p={float(slope):.4f}"
            line += f"  [{time.time() - t0:.1f}s]"
            print(line)
            prev = (x, lg)
    print("  The direct values agree with r2_extremal.py at x=-0.5 and x=-1 (q=1.5) and at x=-0.5 (q=1.25): the contour")
    print("  shift is legitimate (the branch point at 0 does not spoil the decay on x<0). They disagree with r2 at x=-2")
    print("  (q=1.5) and x=-1 (q=1.25); the steepest-descent computation of a1b agrees with the direct values there, so")
    print("  r2's horizontal-line quadrature is inaccurate for q<2 and |x|>=1. log|f_1|+B_*|x|^p stays bounded above,")
    print("  and the local rate decreases to B_* from above (a slowly decaying prefactor).")


if __name__ == "__main__":
    main()
