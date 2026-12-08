"""Independent numerical spot checks for the paper (paper auditor 2). Evidence only.

Single-threaded. Usage: python3 checks.py <name>, with name in
  lemma33 lemma35 lemma38 riemann p3 propB ineq rem61 consts all
"""
import os, sys, random
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import mpmath as mp

mp.mp.dps = 60
J01 = mp.besseljzero(0, 1)


def Pn(n, x):
    return mp.legendre(n, x)


def Pn_deriv(n, j, x):
    # P_n^{(j)}(x) = (2j-1)!! C_{n-j}^{(j+1/2)}(x)  (Gegenbauer route, independent of 2F1)
    if j > n:
        return mp.mpf(0)
    if j == 0:
        return Pn(n, x)
    return mp.fac2(2 * j - 1) * mp.gegenbauer(n - j, j + mp.mpf(1) / 2, x)


def Fnj(n, j, xi):
    # the alternating sum loses up to ~n*log10(4) digits near xi = 1; add guard digits
    with mp.workdps(mp.mp.dps + n + 20):
        xi = +xi
        s = mp.mpf(0)
        term = mp.mpf(1)
        for k in range(0, n + 1):
            s += term
            term = term * (-n + k) * (n + 1 + k) / ((k + 1) * (1 + j + k)) * xi
    return +s


def lemma33():
    random.seed(1)
    worst = mp.mpf(0)
    for n in [1, 2, 5, 13, 30, 60]:
        for j in sorted(set([0, 1, n // 2, n])):
            for _ in range(6):
                th = mp.mpf(random.uniform(0.01, 3.0))
                ph = mp.mpf(random.uniform(0, 6.28))
                with mp.workdps(mp.mp.dps + 3 * n + 20):
                    x1, x2, x3 = mp.sin(th) * mp.cos(ph), mp.sin(th) * mp.sin(ph), mp.cos(th)
                    z = (x1 + 1j * x2) / (1 + x3)
                    xi = abs(z) ** 2 / (1 + abs(z) ** 2)
                    lhs = z ** j * Fnj(n, j, xi)
                    rhs = mp.factorial(j) * mp.factorial(n - j) / mp.factorial(n + j) * Pn_deriv(n, j, x3) * (x1 + 1j * x2) ** j
                err = abs(lhs - rhs) / max(abs(rhs), mp.mpf(10) ** -30)
                worst = max(worst, err)
    print("Lemma 3.3 (Gegenbauer route): worst relative discrepancy %s" % mp.nstr(worst, 3))
    # (2.5): P_n^{(m)}(1) = (n+m)!/(2^m m! (n-m)!) <= lambda_n^m/(2^m m!)
    bad = 0
    for n in range(1, 41):
        lam = n * (n + 1)
        for m in range(0, n + 1):
            v = Pn_deriv(n, m, mp.mpf(1))
            exact = mp.factorial(n + m) / (2 ** m * mp.factorial(m) * mp.factorial(n - m))
            if abs(v - exact) > mp.mpf(10) ** -40 * exact or exact > mp.mpf(lam) ** m / (2 ** m * mp.factorial(m)) * (1 + mp.mpf(10) ** -50):
                bad += 1
    print("(2.5) exact value and bound, n<=40, all m: failures =", bad)


def T_n(n, coeffs, z):
    xi = abs(z) ** 2 / (1 + abs(z) ** 2)
    val = coeffs[0] * Fnj(n, 0, xi)
    for j in range(1, len(coeffs)):
        val += 2 * mp.re(coeffs[j] * z ** j * Fnj(n, j, xi))
    return val


def lemma35():
    random.seed(2)
    worst = mp.mpf(0)
    for n in [1, 3, 10, 25]:
        for m in [1, n, n + 4]:
            for _ in range(3):
                coeffs = [mp.mpf(random.uniform(-3, 3))] + [mp.mpc(random.uniform(-3, 3), random.uniform(-3, 3)) for _ in range(m)]
                z = mp.mpc(random.uniform(-0.8, 0.8), random.uniform(-0.8, 0.8))
                p = lambda t: mp.polyval(coeffs[::-1], t)
                zb = mp.conj(z)
                q = 1 + abs(z) ** 2
                Rp = lambda t: 2 * zb / q * Pn_deriv(n, 1, 1 + 2 * zb * (t - z) / q)
                # polygonal path 0 -> w1 -> w2 -> z with random detours
                w1 = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
                w2 = mp.mpc(random.uniform(-1, 1), random.uniform(-1, 1))
                pts = [mp.mpc(0), w1, w2, z]
                integral = mp.mpc(0)
                for a, b in zip(pts[:-1], pts[1:]):
                    integral += mp.quad(lambda s: Rp(a + s * (b - a)) * p(a + s * (b - a)) * (b - a), [0, 1])
                th = 2 * mp.atan(abs(z))
                rhs = 2 * mp.re(p(z)) - coeffs[0] * Pn(n, mp.cos(th)) - 2 * mp.re(integral)
                lhs = T_n(n, coeffs, z)
                scale = sum(abs(c) for c in coeffs) * (1 + abs(z)) ** max(m, n)
                worst = max(worst, abs(lhs - rhs) / scale)
    print("Lemma 3.5 (deformed polygonal paths, deg p up to n+4): worst scaled discrepancy %s" % mp.nstr(worst, 3))


def lemma38():
    import sympy as sp
    X = sp.symbols("X")
    worst = mp.mpf(0)
    arg_worst = None
    for n in [1, 2, 3, 5, 10, 40, 150]:
        lam = n * (n + 1)
        dcoef = [mp.mpf(int(cf.p)) / int(cf.q) for cf in sp.Poly(sp.diff(sp.legendre_poly(n, X), X), X).all_coeffs()]
        for k in range(-12, 4):
            r = mp.mpf(10) ** (mp.mpf(k) / 2)
            for a in range(0, 24):
                w = r * mp.expjpi(mp.mpf(a) / 12)
                with mp.workdps(mp.mp.dps + 2 * n):
                    lhs = abs(mp.polyval(dcoef, 1 + w))
                rhs = lam / mp.mpf(2) * mp.besseli(0, 2 * mp.sqrt(lam * abs(w) / 2))
                q = lhs / rhs
                if q > worst:
                    worst, arg_worst = q, (n, mp.nstr(w, 4))
    print("Lemma 3.8: max |P_n'(1+w)| / ((lam/2) I0(2 sqrt(lam|w|/2))) = %s at %s" % (mp.nstr(worst, 8), arg_worst))


def riemann():
    import sympy as sp
    z, w, z0, w0 = sp.symbols("z w z0 w0")
    x = sp.symbols("x")
    for n in range(1, 6):
        arg = 1 - 2 * (z - z0) * (w - w0) / ((1 + z * w) * (1 + z0 * w0))
        R = sp.legendre(n, x).subs(x, arg)
        expr = sp.simplify(sp.together((1 + z * w) ** 2 * sp.diff(R, z, w) + n * (n + 1) * R))
        on_char = (sp.simplify(R.subs(z, z0)), sp.simplify(R.subs(w, w0)))
        Rz = sp.simplify(R.subs({z: sp.Symbol("t"), w: 0, z0: sp.Symbol("Z"), w0: sp.Symbol("Zb")}))
        target = sp.legendre(n, x).subs(x, (1 - sp.Symbol("Z") * sp.Symbol("Zb") + 2 * sp.Symbol("t") * sp.Symbol("Zb")) / (1 + sp.Symbol("Z") * sp.Symbol("Zb")))
        print("Remark 3.9, n=%d: PDE residual = %s; R on characteristics = %s; R(t,0;Z,Zb)-R_Z(t) = %s" % (
            n, expr, on_char, sp.simplify(Rz - target)))


def b_R(zeta, R):
    if zeta.real + R < 0 or abs(zeta.imag) > mp.pi / 2:
        return mp.mpf(0)
    return mp.exp(mp.e ** R * (mp.e ** zeta.real * mp.cos(zeta.imag) - 1))


def path_integral_bR(z1, R):
    if z1.real <= 0:
        segs = [(mp.mpc(0), z1)]
    else:
        sig = 1 if z1.imag > 0 else -1
        segs = [(mp.mpc(0), mp.mpc(0, sig * mp.pi / 2)), (mp.mpc(0, sig * mp.pi / 2), z1)]
    tot = mp.mpf(0)
    for a, b in segs:
        L = abs(b - a)
        if L == 0:
            continue
        f = lambda s: b_R(a + s * (b - a), R) * L
        # split finely near s=0 where the mass concentrates
        brk = [0] + [mp.mpf(2) ** (-k) for k in range(30, 0, -1)] + [1]
        tot += mp.quad(f, brk)
    return tot


def p3():
    mp.mp.dps = 30
    random.seed(3)
    worst = mp.mpf(0)
    wk = None
    for R in [1, 2, 4, 8, 12]:
        for rho in [1.01, 2, 10, 50]:
            cands = []
            for _ in range(60):
                rr = random.uniform(0, rho)
                ang = random.uniform(-mp.pi, mp.pi)
                cands.append(mp.mpc(rr * mp.cos(ang), rr * mp.sin(ang)))
            # adversarial endpoints: near the imaginary axis, left of it, and along the negative real axis
            for y in [0.3, 0.8, 1.2, 1.5, 1.57, 1.6, 3.0]:
                for x in [-1e-9, -0.01, -0.3, 0.0]:
                    cands.append(mp.mpc(x, y))
            cands += [mp.mpc(-rho, 0), mp.mpc(-rho / 2, 0.1), mp.mpc(0.5, 1.6), mp.mpc(rho * 0.6, rho * 0.79)]
            for z1 in cands:
                if abs(z1) > rho:
                    continue
                if z1.real > 0 and abs(z1.imag) <= mp.pi / 2:
                    continue  # in H, not covered
                val = path_integral_bR(z1, R)
                bound = 5 * mp.e ** (-mp.mpf(R) / 2) + rho * mp.exp(-mp.e ** R / 2)
                q = val / bound
                if q > worst:
                    worst, wk = q, (R, rho, mp.nstr(z1, 4), mp.nstr(val, 4))
    print("(P3): max of int_Gamma b_R |dzeta| / (5e^{-R/2}+rho e^{-e^R/2}) = %s at (R,rho,zeta1,int)=%s" % (mp.nstr(worst, 4), wk))
    print("  constants: pi^{3/2} 2^{-3/2} = %s (<1.97), pi^{3/2}/4 = %s (<1.4), 2*sqrt(2) = %s" % (
        mp.nstr(mp.pi ** 1.5 * 2 ** -1.5, 8), mp.nstr(mp.pi ** 1.5 / 4, 8), mp.nstr(2 * mp.sqrt(2), 6)))


def largest_zero_theta(n):
    # smallest positive zero of theta -> P_n(cos theta), by bracketing near the Bessel guess
    g = J01 / (n + mp.mpf(1) / 2)
    f = lambda t: Pn(n, mp.cos(t))
    lo = g * mp.mpf("0.8")
    hi = min(g * mp.mpf("1.0000001"), mp.pi / 2 + mp.mpf("1e-30"))
    # make sure there is no zero below lo
    assert f(lo) > 0
    return mp.findroot(f, (lo, hi), solver="anderson")


def propB():
    mp.mp.dps = 40
    worst = mp.mpf(0)
    rows = []
    for n in list(range(1, 61)) + [100, 200, 500, 1000, 3000]:
        t = largest_zero_theta(n)
        # check that it is the first zero: sign of P_n(cos theta) on a fine grid of [0, t)
        ok = all(Pn(n, mp.cos(t * k / 200)) > 0 for k in range(0, 200))
        q = t * (n + mp.mpf(1) / 2) / J01
        worst = max(worst, q)
        if n in (1, 2, 3, 10, 100, 1000, 3000):
            rows.append((n, mp.nstr(t, 12), mp.nstr(q, 12), ok))
    for r in rows:
        print("n=%d theta_{n,1}=%s (n+1/2)theta/j01=%s first-zero-check=%s" % r)
    print("Prop B(ii): max over tested n of (n+1/2) theta_{n,1}/j01 = %s (< 1 required)" % mp.nstr(worst, 12))


def ineq():
    import numpy as np
    y = np.linspace(1e-9, np.pi / 2, 200001)
    print("1-cos y >= 4y^2/pi^2 on (0,pi/2]: min diff =", float(np.min(1 - np.cos(y) - 4 * y ** 2 / np.pi ** 2)))
    x = np.linspace(0, 50, 500001)
    print("1-e^{-x} >= min(x/2,1/2): min diff =", float(np.min(1 - np.exp(-x) - np.minimum(x / 2, 0.5))))
    x = np.linspace(0, 20, 200001)
    print("e^{-x} <= 1-x+x^2/2 (x>=0): max diff =", float(np.max(np.exp(-x) - (1 - x + x ** 2 / 2))))
    s = np.linspace(1e-6, np.pi / 2, 100001)
    print("Lemma C: sin^2 s/sin^2(s/2) - 4cos^2(s/2) max abs =", float(np.max(np.abs(np.sin(s) ** 2 / np.sin(s / 2) ** 2 - 4 * np.cos(s / 2) ** 2))))
    s = np.linspace(np.pi / 2 + 1e-9, np.pi, 100001)
    print("Lemma C, 2s>pi: max 1/sin^2(s/2) =", float(np.max(1 / np.sin(s / 2) ** 2)), "(<2 required)")
    yy = np.linspace(1e-6, 1.5, 100001)
    print("y<=tan y<=y/cos^2 y: violations =", int(np.sum(np.tan(yy) < yy) + np.sum(np.tan(yy) > yy / np.cos(yy) ** 2)))


def rem61():
    """ratio(-P_n, B(N,s)) and ratio(-P_n, B(y,2s)) for zeros y; midpoint rule (evidence only)."""
    import numpy as np
    from scipy.special import eval_legendre
    for n in [20, 50]:
        t1 = float(largest_zero_theta(n))
        # all nodal latitudes in (0, pi)
        th = np.linspace(1e-7, np.pi - 1e-7, 400001)
        v = eval_legendre(n, np.cos(th))
        idx = np.where(np.sign(v[:-1]) != np.sign(v[1:]))[0]
        zeros = [th[i] for i in idx]
        for dlt in [0.01, 0.05]:
            s = (1 + dlt) * t1
            r1 = (np.cos(t1) - np.cos(s)) / (1 - np.cos(s))
            worst = 1.0
            NR, NA = 1200, 1440
            rr = (np.arange(NR) + 0.5) / NR * 2 * s
            aa = (np.arange(NA) + 0.5) / NA * 2 * np.pi
            Rg, Ag = np.meshgrid(rr, aa, indexing="ij")
            wgt = np.sin(Rg)
            for zk in zeros[: (len(zeros) + 1) // 2]:
                ct = np.cos(zk) * np.cos(Rg) + np.sin(zk) * np.sin(Rg) * np.cos(Ag)
                pos = (-eval_legendre(n, np.clip(ct, -1, 1)) > 0)
                worst = min(worst, float(np.sum(pos * wgt) / np.sum(wgt)))
            print("n=%d delta=%.2f: ratio(f,B(N,s))=%.4f (exact formula), min over zeros of ratio(f,B(y,2s))=%.4f" % (n, dlt, r1, worst))


def consts():
    print("16.16 check: 1.01*2*8 =", 1.01 * 2 * 8, "; 1.01*1.25*2 =", 1.01 * 1.25 * 2)
    print("tail constant (3/2)(27/32)/(5/32) =", 1.5 * (27 / 32) / (1 - 27 / 32))
    print("(9/8)(3/2) =", 9 / 8 * 3 / 2, "= 27/16 =", 27 / 16)
    print("e^{1/log j} <= 9/8 iff j >=", float(mp.e ** (1 / mp.log(mp.mpf(9) / 8))))
    for c in [0.5, 1.0, 2.0, 2.3, 2.4]:
        mu = mp.besselj(0, c); A = mp.besseli(0, 2 * c)
        # smallest R with 5e^{-R/2} * c^2 A/2 <= mu/8 (necessary for (R3))
        Rmin = 2 * mp.log(5 * c ** 2 * A / 2 / (mu / 8))
        print("c=%.2f mu=J0(c)=%s A=I0(2c)=%s: (R3) needs R > %s" % (c, mp.nstr(mu, 4), mp.nstr(A, 5), mp.nstr(Rmin, 4)))
    # surrogate sizes quoted in Remark 4.13 / Appendix
    for rho in [2.5, 3.0]:
        print("surrogate max on |zeta|<=%.1f: exp(e^1.5 (e^rho - 1)) = %s" % (rho, mp.nstr(mp.exp(mp.e ** 1.5 * (mp.e ** rho - 1)), 4)))
    # area fraction of H in the disc (a=3, R=1.5), to compare with Table 1 last column
    for rho in [2.5, 3.0]:
        x0 = 3 * mp.e ** -1.5
        b = mp.pi / 2
        area = 2 * mp.quad(lambda y: mp.sqrt(rho ** 2 - y ** 2), [0, b]) + 2 * b * x0
        print("fraction of H in D(0,%.1f) (a=3,R=1.5): %s" % (rho, mp.nstr(area / (mp.pi * rho ** 2), 6)))


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    fns = dict(lemma33=lemma33, lemma35=lemma35, lemma38=lemma38, riemann=riemann, p3=p3, propB=propB,
               ineq=ineq, rem61=rem61, consts=consts)
    if which == "all":
        for k in ["consts", "ineq", "lemma33", "lemma35", "lemma38", "riemann", "propB", "p3"]:
            fns[k]()
    else:
        fns[which]()
