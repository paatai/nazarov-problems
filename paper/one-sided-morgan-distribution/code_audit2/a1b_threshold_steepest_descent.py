"""Audit 2, check A1b: the functions of Theorem 1.3 on x<0 along a steepest-descent contour.

With z = -rho v, rho^{q-1} = 2 pi |x|/(mu q) and M = mu rho^q, for x<0
    f(x)   = rho * int e^{M psi(v)} dv,              psi(v) = i (e^{i pi/q} v^q + q v),
    f_1(x) = rho * int e^{M psi(v)} / (-rho v - i) dv,
over the real v-axis (v^q with arg v in [0, pi]). The saddle is v_s = e^{i pi/q}, psi(v_s) = i (q-1) e^{i pi/q}, and the
steepest-descent direction at v_s is beta = pi/(2q) - pi/4. The contour used here is the real axis from -infinity to the
point v_c where the line v_s + t e^{i beta} meets it, followed by that line up to infinity (the closing arc lies in a
valley of e^{M psi} and does not contribute). On this contour |integrand| has its maximum at the saddle, so there is no
cancellation and 30 digits suffice. Validated against the direct real-axis quadrature of
a1_threshold_direct_quadrature.py. r2_extremal.py integrates along the horizontal line through the saddle; for q < 2 and
large |x| its two subintervals next to the saddle are about ten saddle widths long and mp.quad (maxdegree 10) does not
converge there (the program does not check the error estimate); the last part of the output shows this.
"""
import mpmath as mp

mp.mp.dps = 30


def contour_integral(x, q, mu, with_pole):
    q = mp.mpf(q)
    mu = mp.mpf(mu)
    rho = (2 * mp.pi * abs(mp.mpf(x)) / (mu * q)) ** (1 / (q - 1))
    M = mu * rho ** q
    vs = mp.exp(1j * mp.pi / q)
    beta = mp.pi / (2 * q) - mp.pi / 4
    e = mp.exp(1j * beta)
    psis = 1j * (q - 1) * vs

    def g(v):
        val = mp.exp(M * (1j * (mp.exp(1j * mp.pi / q) * mp.power(v, q) + q * v) - psis))
        if with_pole:
            val /= (-rho * v - 1j)
        return val

    if beta == 0:
        line = mp.quad(lambda t: g(vs + t), [-mp.inf, -1, -0.1, 0, 0.1, 1, mp.inf])
        total = line
        maxratio = mp.mpf(1)
    else:
        tc = -mp.im(vs) / mp.sin(beta)
        vc = mp.re(vs + tc * e)
        sc = 1 / mp.sqrt(M)
        tpts = [tc] + [k * sc for k in range(-60, 61) if k * sc > tc] + [mp.inf]
        line = mp.quad(lambda t: g(vs + t * e) * e, tpts)
        real = mp.quad(lambda s: g(mp.mpf(s) + 0j), [-mp.inf, vc])
        total = line + real
        grid = [tc + (mp.mpf(k) / 400) * (10 - tc) for k in range(401)] + [mp.mpf(0)]
        g0 = abs(g(vs))
        maxratio = max(abs(g(vs + t * e)) for t in grid) / g0
        maxratio = max(maxratio, max(abs(g(vc - mp.mpf(k) / 10 + 0j)) for k in range(0, 200)) / g0)
    logabs = mp.log(rho) + mp.log(abs(total)) + M * mp.re(psis)
    return logabs, maxratio, M


def main():
    print("A1b. Theorem 1.3 functions on x<0 along the steepest-descent contour (mu = 1)")
    print("  validation against the direct real-axis quadrature (a1): log|f_1(x)|")
    for q, x, direct in [(1.5, -1.0, -32.96927), (1.5, -2.0, -256.73807), (1.25, -0.75, -113.71740)]:
        lg, mr, M = contour_integral(x, q, 1, True)
        print(f"    q={q}, x={x}: steepest descent {float(lg):.5f}, direct {direct:.5f}, "
              f"max |integrand|/|integrand at saddle| on the contour = {float(mr):.6f}")
    print("  quantities quoted in Section 8, item 6 (r2_extremal.py values in brackets)")
    r2_c = {1.25: -114575.6426, 1.5: -856.9305, 2.0: -88.2541}
    r2_d = {1.25: [-0.8296, -2.6342, -4.4369, -5.0643], 1.5: [-0.2856, -1.1444, -2.1334, -2.7272],
            2.0: [-0.4368, -0.8760, -1.4224, -1.7764]}
    for q in [1.25, 1.5, 2.0]:
        qq = mp.mpf(q)
        p = qq / (qq - 1)
        Hs = mp.sin(mp.pi / qq) ** (1 - qq)
        Bs = (2 * mp.pi) ** p / (p * (qq * Hs) ** (p / qq))
        lgf, _, _ = contour_integral(-3.0, q, 1, False)
        print(f"    q={q}: B_*={float(Bs):.4f}; x=-3: -log|f|/|x|^p = {float(-lgf / 3 ** p):.5f} "
              f"[r2: {-r2_c[q] / float(3 ** p):.5f}]")
        vals = []
        for x in [-0.5, -1.0, -2.0, -3.0]:
            lg, _, _ = contour_integral(x, q, 1, True)
            vals.append(float(lg + Bs * abs(mp.mpf(x)) ** p))
        print("      log|f_1(x)| + B_*|x|^p at x=-0.5,-1,-2,-3: " + ", ".join(f"{v:+.4f}" for v in vals)
              + "   [r2: " + ", ".join(f"{v:+.4f}" for v in r2_d[q]) + "]")
    print("  r2's horizontal line through the saddle (same integrand and subdivision as r2_extremal.py, dps 40):")
    for q, x in [(1.5, -2.0), (1.25, -1.0)]:
        r2_style_diagnostic(q, x)


def r2_style_diagnostic(q, x):
    mp.mp.dps = 40
    q = mp.mpf(q)
    mu = mp.mpf(1)
    x = mp.mpf(x)
    kappa = -1j * mu * mp.e ** (1j * mp.pi / q)
    rho = (2 * mp.pi * abs(x) / (mu * q)) ** (1 / (q - 1))
    zs = -rho * mp.e ** (1j * mp.pi / q)
    eta = -zs.imag

    def integrand(xi):
        z = xi - 1j * eta
        w = -z
        val = -kappa * (abs(w) ** q) * mp.e ** (1j * q * mp.arg(w)) + 2j * mp.pi * x * z
        return mp.e ** val / (z - 1j)

    c = zs.real
    width = max(mp.mpf(1), rho)
    pts = [c - 60 * width, c - 8 * width, c - 2 * width, c - width / 2, c, c + width / 2, c + 2 * width,
           c + 8 * width, c + 60 * width]
    allp = [-mp.inf] + pts + [mp.inf]
    tot, worst = mp.mpf(0), mp.mpf(0)
    for a, b in zip(allp[:-1], allp[1:]):
        v, e = mp.quad(integrand, [a, b], maxdegree=10, error=True)
        tot += v
        worst = max(worst, e)
    s = 1 / mp.sqrt(mu * rho ** q * q * (q - 1) / rho ** 2)
    fine = [c + k * s for k in range(-60, 61)]
    tot2 = mp.quad(integrand, [-mp.inf] + pts[:3] + fine + pts[-3:] + [mp.inf], maxdegree=12)
    print(f"    q={float(q)}, x={float(x)}: r2 subdivision log|f_1| = {float(mp.log(abs(tot))):.6f} with largest "
          f"interval error estimate {float(worst / abs(tot)):.1e} of the value; subdivision on the saddle scale "
          f"{float(s):.2f}: log|f_1| = {float(mp.log(abs(tot2))):.6f}")
    mp.mp.dps = 30


if __name__ == "__main__":
    main()
