# Curated by Paata Ivanisvili
# (1) The function eta() of code_A2/entropy_curve.py converts interval endpoints (80 bits) with mpf(...), and the
#     default precision of mpf is 53 bits, rounding to nearest. Is the result still an enclosure?
# (2) The same program is run again with a working precision of 200 bits for mpf, so that these conversions are exact.
# (3) Checks of code_audit_A2/entropy_check.py: derivative formula against difference quotients, balls contain their cells.
import io, os, re, contextlib, random
import mpmath
from mpmath import iv, mp, mpf
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, '..', 'code_A2', 'entropy_curve.py'), encoding='utf8').read()
defs = src[:src.index('print("Curated')]           # definitions only

# (1)
ns = {}; exec(defs, ns)
random.seed(1); bad = 0; worst = 0; n = 20000
for _ in range(n):
    x = iv.mpf(random.getrandbits(80)) / iv.mpf(2) ** 80 / 4          # a point with 80 bits in (0, 1/4)
    e = ns['eta'](x)
    mp.prec = 300
    t = mpf(x.a); true = -t * mpmath.log(t)
    lo, hi = mpf(e.a), mpf(e.b)
    if not (lo <= true <= hi):
        bad += 1; worst = max(worst, float(max(lo - true, true - hi)))
    mp.prec = 53
print(f"(1) eta() with 53-bit conversions: {bad} of {n} random points are not enclosed; largest defect {worst:.2e}")

# (2)
mp.prec = 200; ns = {}; bad = 0
exec(defs, ns)
for _ in range(2000):
    x = iv.mpf(random.getrandbits(80)) / iv.mpf(2) ** 80 / 4
    e = ns['eta'](x); mp.prec = 300; t = mpf(x.a); true = -t * mpmath.log(t)
    bad += not (mpf(e.a) <= true <= mpf(e.b)); mp.prec = 200
print(f"(2) eta() with exact conversions: {bad} of 2000 not enclosed")
out = io.StringIO()
with contextlib.redirect_stdout(out): exec(src, {})
old = open(os.path.join(HERE, '..', 'code_A2', 'entropy_curve.out'), encoding='utf8').read()
print("    whole program with mp.prec=200:", out.getvalue().strip().splitlines()[-1], "| same output as entropy_curve.out:", out.getvalue().strip() == old.strip())
mp.prec = 53

# (3)
ns = {}; code = open(os.path.join(HERE, 'entropy_check.py'), encoding='utf8').read()
exec(code[:code.index("if __name__")], ns); ctx.prec = 200
worst = 0
for d, k in [(5, 3), (9, 4), (13, 5)]:
    for m in (2, 3):
        ns['MM'] = m; T, size, dist, N = ns['types'](m, k)
        for th in (-9.3, -4.1, -2.0, -0.7, -0.05):
            h = arb(2) ** -40; t = arb(th)
            f = lambda z: ns['F_and_derivative'](z, d, size, dist, N)[0]
            dq = (f(t + h) - f(t - h)) / (2 * h); dF = ns['F_and_derivative'](t, d, size, dist, N)[1]
            worst = max(worst, abs(float((dq - dF).mid())))
print(f"(3) derivative formula against symmetric difference quotients: largest difference {worst:.1e}")
b = arb(arb(-7) / 3, arb(1) / 9 * (1 + arb(2) ** -60))
print("    ball contains both end points:", b.contains(arb(-7) / 3 - arb(1) / 9 * (1 - arb(2) ** -100)), b.contains(arb(-7) / 3 + arb(1) / 9 * (1 - arb(2) ** -100)))
