"""Paper audit 1 (rough-burgers): independent numerical checks of items 7 and 8 of STATUS.md.

Single-threaded, mpmath only. Run: python3 check_audit1.py
  (1) ||V||_2 = 1 by quadrature and sum_{n>=1} O_n^2/n^2 = pi^4/32 (Fourier form of ||V||_2 = 1).
  (2) Remark 4.2(ii): (1/r) int_0^r V >= (2/pi)(log(sqrt2/(pi r)) + 1) for several r in (0, 1/2].
  (3) Theorem 1.4 for a Moebius inner function I(z) = (z - a)/(1 - conj(a) z) with COMPLEX a (the repository
      script uses real a only, where int u = 0 by symmetry): int u = Im q(I(0)) and
      (1/2)u^2 + Ht u = Re q(I(0)) - 1/2 at several points, Ht computed as
      Ht f(x) = int_0^{1/2} (f(x-s) - f(x+s)) cot(pi s) ds.
  (4) Credit check, Section 1.4: the steady slope of Thual-Frisch-Henon, eq. (4.22),
      u(X) = -(1/pi^2) int_R cot((X - iy)/2) log coth(|y|/4) dy  (2 pi-periodic variable X),
      equals the Joulin-Denet closed form -(2/pi) log cot(X/4) on (0, pi), i.e. -V(X/(2 pi)).
"""
import mpmath as mp

mp.mp.dps = 30
pi = mp.pi


def V(y):
    y = y - mp.floor(y)
    return 2 / pi * mp.log(mp.cot(pi * y / 2))


def q(z):
    w = mp.sqrt(z)
    return 1 + 8 / pi**2 * mp.atanh(w) ** 2


def O(n):
    return mp.digamma(2 * n + 1) - mp.digamma(n + 1) / 2 + mp.euler / 2


def main():
    out = []
    # (1)
    nV2 = 2 * mp.quad(lambda y: V(y) ** 2, [0, mp.mpf(1) / 4, mp.mpf(1) / 2])
    out.append(("||V||_2^2 by quadrature", nV2, abs(nV2 - 1)))
    s = mp.nsum(lambda n: O(n) ** 2 / n**2, [1, mp.inf], method="e")
    out.append(("(32/pi^4) sum O_n^2/n^2", 32 / pi**4 * s, abs(32 / pi**4 * s - 1)))
    o5 = sum(mp.mpf(1) / (2 * m + 1) for m in range(5))
    out.append(("O_5 digamma vs direct", O(5), abs(O(5) - o5)))
    # (2)
    for r in [mp.mpf("0.5"), mp.mpf("0.1"), mp.mpf("1e-3"), mp.mpf("1e-6")]:
        lhs = mp.quad(V, [0, r]) / r
        rhs = 2 / pi * (mp.log(mp.sqrt(2) / (pi * r)) + 1)
        out.append(("BMO bound r=%s: lhs-rhs (must be >= 0)" % mp.nstr(r, 3), lhs - rhs, None))
    # (3)
    for a in [mp.mpc("0.3", "0.4"), mp.mpc("-0.55", "0.2"), mp.mpc("0", "0.8")]:
        def I(z):
            return (z - a) / (1 - mp.conj(a) * z)

        def yofx(x):
            th = mp.arg(I(mp.expjpi(2 * x)))
            return (th / (2 * pi)) % 1

        def u(x):
            return V(yofx(x))

        # singular point x0: I(e^{2 pi i x0}) = 1, i.e. e^{2 pi i x0} = I^{-1}(1) = (1 + a)/(1 + conj(a))
        x0 = (mp.arg((1 + a) / (1 + mp.conj(a))) / (2 * pi)) % 1
        integral = mp.quad(u, [x0, x0 + mp.mpf(1) / 2, x0 + 1])
        target = q(-a)
        out.append(("a=%s: int u - Im q(I(0))" % mp.nstr(a, 3), integral - target.imag, abs(integral - target.imag)))
        out.append(("a=%s: Im q(I(0)) (nonzero test)" % mp.nstr(a, 3), target.imag, None))
        C = target.real - mp.mpf(1) / 2
        for x in [x0 + mp.mpf("0.13"), x0 + mp.mpf("0.41"), x0 + mp.mpf("0.77")]:
            d = (x - x0) % 1
            pts = sorted(set([mp.mpf(0), min(d, 1 - d), mp.mpf(1) / 2]))
            Ht = mp.quad(lambda s: (u(x - s) - u(x + s)) * mp.cot(pi * s), pts)
            val = u(x) ** 2 / 2 + Ht
            out.append(("a=%s, x-x0=%s: (1/2)u^2+Ht u - C" % (mp.nstr(a, 3), mp.nstr(d, 3)), val - C, abs(val - C)))
    # (4) the imaginary part of the integrand is odd in y, so only Re cot = sin X/(cosh y - cos X) contributes
    for X in [mp.mpf("0.3"), mp.mpf(1), mp.mpf("2.5")]:
        f = lambda y: mp.sin(X) / (mp.cosh(y) - mp.cos(X)) * mp.log(mp.coth(y / 4))
        tfh = -2 / pi**2 * mp.quad(f, [0, mp.mpf("1e-8"), 1, 5, mp.inf])
        jd = -2 / pi * mp.log(mp.cot(X / 4))
        out.append(("TFH (4.22) - JD closed form, X=%s" % mp.nstr(X, 3), tfh - jd, abs(tfh - jd)))
        out.append(("JD closed form + V(X/(2 pi)), X=%s" % mp.nstr(X, 3), jd + V(X / (2 * pi)), abs(jd + V(X / (2 * pi)))))
    for name, v, err in out:
        print("%-55s %s%s" % (name, mp.nstr(v, 15), "" if err is None else "   |err|=%s" % mp.nstr(err, 3)))


if __name__ == "__main__":
    main()
