"""Point values of D(theta) with the arb series code (blcert.py), for comparison with crosscheck_iv.py.
Usage: python3 points_arb.py COEFF_FILE OUT theta1 theta2 ..."""
import sys
from flint import arb, ctx
from blcert import load_coeffs, Body

path, out = sys.argv[1:3]
ctx.prec = 400
B = Body(load_coeffs(path))
with open(out, "w") as f:
    f.write("# points_arb.py file=%s prec=400\n" % path)
    for th in sys.argv[3:]:
        D, parts, _ = B.D_series(arb(th), 1)
        l = parts[0][0] + parts[1][0]
        f.write("%s  l_K = %s   D = %s  (radius %s)\n" % (th, l.str(25), D[0].mid().str(12), D[0].rad().str(3)))
