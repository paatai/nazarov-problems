# Curated by Paata Ivanisvili
"""Independent numerical check of explicit_example.md: Theorem E, the bounds (5) and (7),
and the operator equation of Section 4.

Everything is coded from the definitions in that file. The function u is only evaluated:
all its derivatives are central differences, so formulas (2)-(4) are not used for u.
"""
import time

from mpmath import conj, cos, exp, factorial, floor, mp, mpc, mpf, pi, sign, sin, sqrt, taylor

START = time.time()
J = mpc(0, 1)


def show(x, digits=3):
    return mp.nstr(x, digits)


def sigma(s):
    """Smooth step (Gevrey order 2): 0 for s <= 0 and 1 for s >= 1."""
    if s <= 0:
        return mpf(0)
    if s >= 1:
        return mpf(1)
    return 1 / (1 + exp(1 / s - 1 / (1 - s)))


def zeta(x):
    return 1 - sigma((abs(x) - 2 * pi / 3) * 6 / pi)


def zeta_jet(x):
    """zeta, zeta', zeta'' at x, with |x| <= pi."""
    s = (abs(x) - 2 * pi / 3) * 6 / pi
    if s <= 0:
        return mpf(1), mpf(0), mpf(0)
    if s >= 1:
        return mpf(0), mpf(0), mpf(0)
    p1 = -1 / s**2 - 1 / (1 - s) ** 2
    p2 = 2 / s**3 - 2 / (1 - s) ** 3
    v = sigma(s)
    v1 = -v * (1 - v) * p1
    v2 = -v1 * (1 - 2 * v) * p1 - v * (1 - v) * p2
    return 1 - v, -v1 * (6 / pi) * sign(x), -v2 * (6 / pi) ** 2


def wrap(x):
    """Representative of x in [-pi, pi)."""
    return x - 2 * pi * floor((x + pi) / (2 * pi))


def in_S(x):
    return 2 * pi / 3 <= abs(x) <= 5 * pi / 6


def diff1(f, h):
    return (45 * (f(h) - f(-h)) - 9 * (f(2 * h) - f(-2 * h)) + f(3 * h) - f(-3 * h)) / (60 * h)


def diff2(f, h):
    return (270 * (f(h) + f(-h)) - 27 * (f(2 * h) + f(-2 * h)) + 2 * (f(3 * h) + f(-3 * h))
            - 490 * f(0)) / (180 * h * h)


class Example:
    def __init__(self, kappa, tstar):
        self.kappa, self.tstar = mpf(kappa), mpf(tstar)
        self.a = pi**2 / self.kappa

    def b(self, x):
        return 1 / (1 + J * self.kappa * sin(x))

    def y(self, x):
        return x + J * self.kappa * (1 - cos(x))

    def W(self, tau, y):
        return exp((y + J * self.a) ** 2 / (4 * tau)) / sqrt(tau)

    def U(self, t, x):
        x = wrap(x)
        z = zeta(x)
        return z * self.W(self.tstar - t, self.y(x)) if z else mpc(0)

    def u(self, t, x):
        return self.U(t, x) + conj(self.U(t, x - pi))

    def g(self, x):
        x0 = x - pi * sign(x)
        return (self.y(x) + J * self.a) ** 2 - conj((self.y(x0) + J * self.a) ** 2)

    def c_on_S(self, tau, x):
        """Right side of (6); tau may be complex."""
        z, z1, z2 = zeta_jet(x)
        b = self.b(x)
        b1 = -J * self.kappa * cos(x) * b**2
        beta0 = b**2 * z2 + b * b1 * z1
        beta1 = b * z1 * (self.y(x) + J * self.a)
        E = exp(self.g(x) / (4 * tau))
        return -(beta0 + beta1 / tau) * E / (1 + z * E)

    def c(self, t, x):
        """The coefficient for 0 <= t < t_*."""
        x = wrap(x)
        if in_S(x):
            return self.c_on_S(self.tstar - t, x)
        x = wrap(x - pi)
        if in_S(x):
            return conj(self.c_on_S(self.tstar - t, x))
        return mpc(0)


def part_A():
    mp.dps = 120
    h = mpf(10) ** -18
    print("A. EQUATION (1): u_t, u_x, u_xx, b' by 6th order central differences, 120 digits, t_*=1/2")
    print("   rel  = |u_t-(b d)^2 u-c u| / (|u_t|+|(b d)^2 u|),  no_c = the same with c omitted,")
    print("   r/cu = |u_t-(b d)^2 u-c u| / |c u|;  tau = 0.05, 0.1, 0.2, 0.4, 0.5;"
          "  'ends' = end points of S and S+pi")
    regions = {
        "S": [mpf(p) for p in ("2.11", "2.2", "2.35", "2.5", "2.6", "-2.13", "-2.3", "-2.45", "-2.59")],
        "S+pi": [mpf(p) for p in ("0.54", "0.7", "0.85", "1.03", "-0.56", "-0.75", "-0.9", "-1.02")],
        "elsewhere": [mpf(p) for p in ("0", "0.3", "-0.25", "1.3", "1.5707", "-1.7", "2.0", "2.7",
                                       "3.1", "-3.0")],
        "ends": [s * pi * mpf(q) / 6 for q in (1, 2, 4, 5) for s in (1, -1)],
    }
    for kappa in ("0.2", "0.5", "0.9"):
        ex = Example(kappa, "0.5")
        t0 = ex.u(mpf(0), mpf(0)) / (exp(-ex.a**2 / (4 * ex.tstar)) / sqrt(ex.tstar)) - 1
        print("   kappa=%s: |u(0,0)|=%s, relative deviation from the closed formula %s"
              % (kappa, show(abs(ex.u(mpf(0), mpf(0)))), show(abs(t0))))
        for name, points in regions.items():
            rel, no_c_min, no_c_max, r_cu = mpf(0), mpf("inf"), mpf(0), mpf(0)
            for tau in ("0.05", "0.1", "0.2", "0.4", "0.5"):
                t = ex.tstar - mpf(tau)
                for x in points:
                    ut = diff1(lambda s: ex.u(t + s, x), h)
                    ux = diff1(lambda s: ex.u(t, x + s), h)
                    uxx = diff2(lambda s: ex.u(t, x + s), h)
                    b, bp = ex.b(x), diff1(lambda s: ex.b(x + s), h)
                    Lu = b**2 * uxx + b * bp * ux
                    cu = ex.c(t, x) * ex.u(t, x)
                    size = abs(ut) + abs(Lu)
                    residual = abs(ut - Lu - cu)
                    rel = max(rel, residual / size)
                    if name in ("S", "S+pi"):
                        no_c = abs(ut - Lu) / size
                        no_c_min, no_c_max = min(no_c_min, no_c), max(no_c_max, no_c)
                        r_cu = max(r_cu, residual / abs(cu))
            line = "     %-9s max rel %s" % (name, show(rel))
            if name in ("S", "S+pi"):
                line += ",  no_c from %s to %s,  max r/cu %s" % (
                    show(no_c_min), show(no_c_max), show(r_cu))
            print(line)
        low = mpf("inf")
        for tau in ("0.05", "0.2", "0.5"):
            for j in range(600):
                x = 2 * pi * j / 600
                first, second = ex.U(ex.tstar - mpf(tau), x), conj(ex.U(ex.tstar - mpf(tau), x - pi))
                low = min(low, abs(first + second) / (abs(first) + abs(second)))
        print("     zeros of u: min of |u|/(|U|+|U^sharp|) over 600 points of the circle, 3 values of tau: %s"
              % show(low))


def part_B():
    mp.dps = 30
    print("B. BOUND (5), THE DISC ESTIMATE BEFORE (7), AND THE BOUNDS FOR b (30 digits)")
    print("   -4 pi^2/3 = %s, omega = 2 pi^2/27 = %s" % (show(-4 * pi**2 / 3, 8), show(2 * pi**2 / 27, 6)))
    n = 600
    grid = [2 * pi / 3 + pi / 6 * j / n for j in range(n + 1)]
    grid += [-x for x in grid]
    G = 4 * pi**2 / 3
    for kappa in ("0.01", "0.2", "0.5", "0.9", "0.999"):
        ex = Example(kappa, "0.5")
        values = [ex.g(x) for x in grid]
        formula = max(abs(v.real - (pi * (2 * abs(x) - pi) + 4 * ex.kappa * (ex.a + ex.kappa) * cos(x)))
                      for v, x in zip(values, grid))
        top = max(v.real for v in values)
        K = max(abs(v.imag) for v in values)
        rho = min(mpf(1) / 2, G / (2 * (G + K)))
        circle = [1 / (1 + rho * exp(2 * J * pi * j / 48)) for j in range(48)]
        disc = max((v * q).real for v in values[::12] for q in circle) / 4
        xs = [2 * pi * j / 400 for j in range(400)]
        bs = [ex.b(x) for x in xs]
        bbp = [abs(b * (-J * ex.kappa * cos(x) * b**2)) for b, x in zip(bs, xs)]
        print("   kappa=%-6s max Re g on S = %s (margin %s), formula error %s, K=%s, rho=%s"
              % (kappa, show(top, 8), show(-G - top), show(formula, 2), show(K, 5), show(rho)))
        print("                max of tau*Re(g/(4 tau')) on the discs = %s <= -omega;"
              "  min Re b^2=%s, max|1-b^2|/(2 kappa)=%s, max|b b'|/kappa=%s"
              % (show(disc, 6), show(min((b * b).real for b in bs)),
                 show(max(abs(1 - b * b) for b in bs) / (2 * ex.kappa), 6),
                 show(max(bbp) / ex.kappa, 6)))


def part_C():
    mp.dps = 30
    print("C. BOUND (7) FOR n=0 AND GEVREY ORDER 2: t-derivatives of c by finite differences on the real axis")
    ex = Example("0.5", "0.25")
    G = 4 * pi**2 / 3
    xs = [s * (2 * pi / 3 + pi / 6 * mpf(q)) for q in ("0.15", "0.4", "0.6", "0.85") for s in (1, -1)]
    K = max(abs(ex.g(2 * pi / 3 + pi / 6 * mpf(j) / 200).imag) for j in range(201))
    rho = G / (2 * (G + K))
    order = 14
    worst, sup = mpf(0), [mpf(0)] * (order + 1)
    for i in range(11):
        tau = 2 * ex.tstar * (mpf(1) / 40) ** (mpf(i) / 10)
        for x in xs:
            top = max(abs(ex.c_on_S(tau * (1 + rho * exp(2 * J * pi * j / 48)), x)) for j in range(48))
            coeffs = taylor(lambda s: ex.c_on_S(s, x), tau, order)
            for m in range(order + 1):
                size = abs(coeffs[m]) * factorial(m)
                sup[m] = max(sup[m], size)
                worst = max(worst, size / (factorial(m) * (rho * tau) ** -m * top))
    print("   kappa=0.5, 0.0125<=tau<=0.5, 8 points of S, m<=%d:" % order)
    print("   max of |d_t^m c| / (m! (rho tau)^-m max_disc |c|) = %s (Cauchy: <= 1)" % show(worst))
    print("   (sup|d_t^m c|/(m!)^2)^(1/m), m=1..%d: %s" % (
        order, " ".join(show((sup[m] / factorial(m) ** 2) ** (mpf(1) / m)) for m in range(1, order + 1))))


def part_D():
    mp.dps = 50
    print("D. SMALLNESS OF c IN C^2, cut-off for t<0 included (kappa=0.5, grid on S, |t|<t_*)")
    h = mpf(10) ** -14
    for tstar in ("0.1", "0.05", "0.025"):
        ex = Example("0.5", tstar)
        ts = ex.tstar

        def f(t, x):
            return sigma(1 + t / ts) * ex.c_on_S(ts - t, x)

        best = [mpf(0)] * 3
        for i in range(1, 20):
            t = ts * (mpf(i) / 10 - 1)
            for j in range(1, 16):
                x = 2 * pi / 3 + pi / 6 * mpf(j) / 16
                v = {(p, q): f(t + p * h, x + q * h) for p in (-1, 0, 1) for q in (-1, 0, 1)}
                jets = [
                    [v[0, 0]],
                    [(v[1, 0] - v[-1, 0]) / (2 * h), (v[0, 1] - v[0, -1]) / (2 * h)],
                    [(v[1, 0] - 2 * v[0, 0] + v[-1, 0]) / h**2, (v[0, 1] - 2 * v[0, 0] + v[0, -1]) / h**2,
                     (v[1, 1] - v[1, -1] - v[-1, 1] + v[-1, -1]) / (4 * h**2)],
                ]
                best = [max(old, *(abs(d) for d in new)) for old, new in zip(best, jets)]
        print("   t_*=%-6s max over the grid, derivatives of order 0, 1, 2: %s, %s, %s"
              % (tstar, show(best[0]), show(best[1]), show(best[2])))


def part_E():
    mp.dps = 50
    M = 1400
    h = mpf(10) ** -10
    print("E. SECTION 4: <(Ae)',phi> = -<e,phi> + <P(t)e,phi> in H^1, trapezoidal rule with %d nodes, t_*=1/2" % M)
    print("   Pairings are taken without the real part: Re is the identity for phi, Im the one for i phi.")
    print("   left = |<(Ae)',phi>| / max_x|e(t,x)|,  rel = |left side-right side| / (sum of |.| of the three terms),")
    print("   no_c = the same with c omitted")
    nodes = [-pi + 2 * pi * mpf(j) / M for j in range(M)]
    tests = [
        ("1", {0: mpc(1)}),
        ("e^{ix}", {1: mpc(1)}),
        ("(2-i)e^{3ix}+i e^{-5ix}+1/2", {3: 2 - J, -5: J, 0: mpc("0.5")}),
        ("e^{20ix}+(1+i)e^{-19ix}", {20: mpc(1), -19: 1 + J}),
    ]
    modes = sorted({k for _, p in tests for k in p})
    waves = {k: [exp(J * k * x) for x in nodes] for k in modes}
    for kappa, tau in (("0.5", "0.5"), ("0.5", "0.2"), ("0.9", "0.35")):
        ex = Example(kappa, "0.5")
        t = ex.tstar - mpf(tau)

        def e(s, x):
            return exp(-s) * ex.u(s, x)

        def modes_of_Ae(s):
            values = [e(s, x) for x in nodes]
            return {k: mp.fsum(v * conj(w) for v, w in zip(values, waves[k])) / M / (1 + k * k) for k in modes}

        shifted = {q: modes_of_Ae(t + q * h) for q in (-3, -2, -1, 1, 2, 3)}
        dAe = {k: (45 * (shifted[1][k] - shifted[-1][k]) - 9 * (shifted[2][k] - shifted[-2][k])
                   + shifted[3][k] - shifted[-3][k]) / (60 * h) for k in modes}
        ev = [e(t, x) for x in nodes]
        e_x = [diff1(lambda s: e(t, x + s), h) for x in nodes]
        top = max(abs(v) for v in ev)
        bv = [ex.b(x) for x in nodes]
        bbp = [b * (-J * ex.kappa * cos(x) * b**2) for b, x in zip(bv, nodes)]
        cv = [ex.c(t, x) for x in nodes]
        for name, coeff in tests:
            phi = [mp.fsum(a * waves[k][j] for k, a in coeff.items()) for j in range(M)]
            phix = [mp.fsum(J * k * a * waves[k][j] for k, a in coeff.items()) for j in range(M)]
            weight = 2 * pi / M
            left = 2 * pi * mp.fsum((1 + k * k) * dAe[k] * conj(a) for k, a in coeff.items())
            inner = weight * mp.fsum(e_x[j] * conj(phix[j]) + ev[j] * conj(phi[j]) for j in range(M))
            Pfree = weight * mp.fsum((1 - bv[j] ** 2) * e_x[j] * conj(phix[j])
                                     - bbp[j] * e_x[j] * conj(phi[j]) for j in range(M))
            Pc = weight * mp.fsum(cv[j] * ev[j] * conj(phi[j]) for j in range(M))
            size = abs(left) + abs(inner) + abs(Pfree + Pc)
            print("   kappa=%s tau=%-5s phi=%-28s left %-9s rel %-9s no_c %s" % (
                kappa, tau, name, show(abs(left) / top), show(abs(left + inner - Pfree - Pc) / size),
                show(abs(left + inner - Pfree) / size)))


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    for part in (part_A, part_B, part_C, part_D, part_E):
        begin = time.process_time()
        part()
        print("   [CPU %.1f s]" % (time.process_time() - begin), flush=True)
    print("total: CPU %.1f s, elapsed %.1f s" % (time.process_time(), time.time() - START))
