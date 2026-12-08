"""Sanity check (not part of the proof): point values of the Taylor coefficients r_n(xi), at sample points xi of a ball X,
must lie inside the ball enclosure r_n(X) produced by blcert.r_series.
Usage: python3 sanity_enclosure.py COEFF_FILE OUT"""
import sys
from flint import arb, ctx
from blcert import load_coeffs, Body

path, out = sys.argv[1:3]
ctx.prec = 400
B = Body(load_coeffs(path))
h = arb(2) ** -12
N = 31
bad = 0
tested = 0
with open(out, "w") as f:
    f.write("# sanity_enclosure.py file=%s h=2^-12 N=%d\n" % (path, N))
    for th in ["0.000244140625", "0.38037109375", "0.770263671875", "1.9", "-0.7"]:
        c = arb(th)
        cb, xm = B.r_series(arb(c, h), N)
        worst = 0.0
        for s in range(-8, 9):
            xi = c + h * s / 8
            cp, _ = B.r_series(xi, N)
            for n in range(N):
                tested += 1
                if not cb[n].contains(cp[n]):
                    bad += 1
        f.write("theta=%s: ball r_30 = %s, point r_30(center) = %s\n" % (th, cb[30].str(5, radius=True), B.r_series(c, N)[0][30].str(8)))
    f.write("tested %d (point, coefficient) pairs, %d outside the ball enclosure\n" % (tested, bad))
print(open(out).read())
