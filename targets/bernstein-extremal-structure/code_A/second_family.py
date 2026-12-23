# Curated by Paata Ivanisvili
"""Illustration of Theorem 3(iii), Lemma 4.3 and Corollary 5 (EVIDENCE ONLY).
For alpha = p/2, n = 2m and a prescribed scaled error Estar > mu(p) compute R of degree m with |R(t) - t^alpha| <= e = Estar/n^p
on [0,1], m+1 alternation points and leading coefficient of sign sigma(-1)^m, and print
  - the scaled alternation points y_j = n sqrt(t_j) (Corollary 5 predicts, in the limit m -> infinity, y_j in ((j-1)pi, j pi)),
  - the boundary curve u+iv from cosh(u+iv) = sigma (F_m(ix) - (-ix)^p)/Estar (Theorem 3 predicts v -> 0; in the limit for x << n).
Usage: python3 second_family.py p Estar m
"""
import sys
from mpmath import mp, mpf, sqrt, acosh, pi, sin, floor
from remez_check import remez, cheb

mp.dps = 40


def zolotarev(p, Estar, m, digits=12):
    al = p / 2
    sigma = (-1) ** int(floor(al))
    e = Estar / mpf(2 * m) ** p
    sg = sigma * (-1) ** m
    d = lambda c: remez(al, m - 1, lead=sg * c)[0] - e
    lo, flo = mpf(0), d(mpf(0))
    assert flo < 0, "Estar must exceed the scaled error of degree 2m-2"
    hi = mpf(4) ** m * e
    fhi = d(hi)
    while fhi < 0:
        lo, flo = hi, fhi
        hi *= 2
        fhi = d(hi)
    for _ in range(60):                     # Illinois variant of regula falsi (d is convex in c)
        c = hi - fhi * (hi - lo) / (fhi - flo)
        fc = d(c)
        if abs(fc) < mpf(10) ** (-digits) * e:
            break
        if fc > 0:
            hi, fhi = c, fc
            flo /= 2
        else:
            lo, flo = c, fc
            fhi /= 2
    E, ref, co, err = remez(al, m - 1, lead=sg * c)
    R = lambda t: sum(co[k] * cheb(k, t) for k in range(m)) + sg * c * t ** m
    return sigma, E, ref, R, co, sg * c


def main(p, Estar, m):
    al = p / 2
    n = 2 * m
    sigma, E, ref, R, co, c = zolotarev(p, Estar, m)
    print(f"p={mp.nstr(p,4)}, Estar={mp.nstr(Estar,6)}, m={m}: scaled error {mp.nstr(E*mpf(n)**p,12)}, alternation points: {len(ref)}")
    print("  y_j/pi:", [mp.nstr(n * sqrt(t) / pi, 6) for t in ref[:8]])
    print("  signs of R - t^alpha at t_j:", [int(mp.sign(R(t) - (t ** al if t > 0 else 0))) for t in ref[:6]], " sigma =", sigma)
    L = Estar / abs(sin(pi * p / 2))
    for x in [0.1, 0.5, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20]:
        x = mpf(x)
        F = mpf(n) ** p * R(-(x / n) ** 2)
        w = acosh(sigma * (F - mp.exp(-1j * pi * p / 2) * x ** p) / Estar)
        if w.real < 0:
            w = -w
        print(f"  x={mp.nstr(x,3)}: u={mp.nstr(w.real,8)}, v={mp.nstr(w.imag,8)},  L sin v sinh u - x^p = {mp.nstr(L*sin(w.imag)*mp.sinh(w.real)-x**p,3)}")


if __name__ == "__main__":
    main(mpf(sys.argv[1]), mpf(sys.argv[2]), int(sys.argv[3]))
