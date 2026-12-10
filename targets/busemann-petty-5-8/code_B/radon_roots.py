"""Root condition RC_k for the linearization of the Radon-type (BP5) equation at the equator, n = 2k+2 (constructor_B.md, Sec. 5).
  Q_k(nu) = prod_{j=0}^{k-1} (nu + 2j + 1) - (2k+1)!!      (nu = 2 is the ellipse mode; modes s^nu, s -> 0)
  RC_k:  nu = 2 is the only root with Re(nu) >= 0.
(1) exact count of roots with Re > 0 by the Routh-Hurwitz array (rational arithmetic), plus exact test for roots on the
    imaginary axis (gcd of the even and odd parts of Q_k(iy));
(2) cross-check with high-precision numerical roots (mpmath.polyroots) for small k;
(3) for the first k violating RC_k: the offending roots.
Also (4): Radon fixed-point check  u = T[u],  T[u](s) = (beta R^{n-2})^{-1} int_0^1 u(sx)^{n-1} (1-x^2)^{(n-4)/2} dx,
for u_b = (R^-2 + b s^2)^(-1/2), including b <= -R^-2 (analytic continuation used in Lemma 5.2), n = 3..10.
Run: nice -n 10 python3 radon_roots.py [Kmax] > radon_roots.txt
"""
from fractions import Fraction as F
import sys
import mpmath as mp

KMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 60


def poly_mul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def Qk(k):
    """coefficients, highest degree first"""
    p = [1]
    for j in range(k):
        p = poly_mul(p, [1, 2 * j + 1])
    dfact = 1
    for i in range(1, 2 * k + 2, 2):
        dfact *= i
    p[-1] -= dfact
    return p


def routh_rhp(p):
    """number of roots with Re > 0 (None if a zero appears in the first column)"""
    d = len(p) - 1
    r0 = [F(x) for x in p[0::2]]
    r1 = [F(x) for x in p[1::2]]
    first = [r0[0]]
    rows = [r0, r1]
    for _ in range(d):
        a, b = rows[-2], rows[-1]
        if len(b) == 0 or b[0] == 0:
            return None
        first.append(b[0])
        n = max(len(a) - 1, len(b) - 1)
        c = []
        for i in range(n):
            ai1 = a[i + 1] if i + 1 < len(a) else F(0)
            bi1 = b[i + 1] if i + 1 < len(b) else F(0)
            c.append((b[0] * ai1 - a[0] * bi1) / b[0])
        while c and c[-1] == 0 and len(c) > 1:
            c.pop()
        rows.append(c)
        if len(first) == d + 1:
            break
    s = 0
    for x, y in zip(first, first[1:]):
        if (x > 0) != (y > 0):
            s += 1
    return s


def imag_axis_roots(p):
    """True iff Q(iy) = 0 for some real y: gcd of the real and imaginary parts of Q(iy), as integer polys in y"""
    import sympy as sp
    y = sp.symbols('y')
    d = len(p) - 1
    re = sp.Integer(0)
    im = sp.Integer(0)
    for i, c in enumerate(p):
        e = d - i
        if e % 2 == 0:
            re += sp.Integer(c) * (-1) ** (e // 2) * y ** e
        else:
            im += sp.Integer(c) * (-1) ** ((e - 1) // 2) * y ** e
    g = sp.gcd(sp.Poly(re, y), sp.Poly(im, y))
    return g.degree() > 0


def main():
    out = sys.stdout
    print("(1)-(3) Root condition RC_k for Q_k(nu) = prod_{j<k}(nu+2j+1) - (2k+1)!!", file=out)
    first_fail = None
    for k in range(2, KMAX + 1):
        p = Qk(k)
        assert sum(c * 2 ** (len(p) - 1 - i) for i, c in enumerate(p)) == 0  # nu = 2 is a root
        rhp = routh_rhp(p)
        line = f"k = {k:3d} (n = {2*k+2:3d}): roots with Re>0: {rhp}"
        if k <= 40:
            mp.mp.dps = 30 + 3 * k
            rts = mp.polyroots(p, maxsteps=400, extraprec=20 * k)
            nontriv = [r for r in rts if abs(r - 2) > mp.mpf(10) ** -10]
            mx = max(mp.re(r) for r in nontriv) if nontriv else None
            line += f"; numeric max Re over roots != 2: {mp.nstr(mx, 8)}"
        if k <= 30:
            line += f"; imaginary-axis root: {imag_axis_roots(p)}"
        ok = (rhp == 1)
        line += f"; RC_k: {ok}"
        print(line, file=out, flush=True)
        if not ok and first_fail is None:
            first_fail = k
            mp.mp.dps = 30 + 3 * k
            rts = mp.polyroots(p, maxsteps=600, extraprec=20 * k)
            bad = [r for r in rts if mp.re(r) >= 0 and abs(r - 2) > mp.mpf(10) ** -10]
            print(f"    first failure k = {k}: offending roots {[mp.nstr(r, 10) for r in bad]}", file=out, flush=True)
    print(f"first k <= {KMAX} with RC_k false: {first_fail}", file=out, flush=True)

    print("\n(4) Radon fixed point check u_b = T[u_b] (mpmath, 30 digits)", file=out)
    mp.mp.dps = 30
    for n in range(3, 11):
        w = lambda x: (1 - x ** 2) ** (mp.mpf(n - 4) / 2)
        beta = mp.quad(w, [0, 1])
        for (R, b, s) in [(1, mp.mpf(3), mp.mpf('0.7')), (2, mp.mpf('-0.1'), mp.mpf('0.9')),
                          (1, mp.mpf('-1.5'), mp.mpf('0.7')), (mp.mpf('0.8'), mp.mpf('-2.5'), mp.mpf('0.5'))]:
            ub = lambda z: (R ** -2 + b * z ** 2) ** mp.mpf(-0.5)
            T = mp.quad(lambda x: ub(s * x) ** (n - 1) * w(x), [0, 1]) / (beta * R ** (n - 2))
            print(f"  n={n:2d} R={mp.nstr(R,3)} b={mp.nstr(b,3)} (b<=-R^-2: {b <= -R**-2}) s={mp.nstr(s,3)}:"
                  f" T[u_b](s)-u_b(s) = {mp.nstr(T - ub(s), 3)}", file=out, flush=True)


if __name__ == "__main__":
    main()
