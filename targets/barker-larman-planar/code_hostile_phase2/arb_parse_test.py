"""Does python-flint's arb(str) enclose the exact decimal value (as rigorous_defect.py assumes)?"""
from fractions import Fraction
from flint import arb, ctx
for prec in (128, 512):
    ctx.prec = prec
    print(f"prec={prec}: (arb('0.1')*10).contains(1) = {(arb('0.1') * 10).contains(1)};  (arb(0.1)*10).contains(1) = {(arb(0.1) * 10).contains(1)}")
    s = [ln.split()[1] for ln in open('../code_A/hp_gn_coeffs_d0.08_M256.txt') if not ln.startswith('#')][0]
    x = arb(s)
    q = Fraction(s)
    # check that the exact rational q lies in the ball [mid - rad, mid + rad]
    mid = Fraction(*x.mid().man_exp()) if False else None
    m, e = x.mid().man_exp(); r_m, r_e = x.rad().man_exp()
    midq = Fraction(int(m)) * (Fraction(2) ** int(e)); radq = Fraction(int(r_m)) * (Fraction(2) ** int(r_e))
    print(f"   c_0 string ({len(s)} chars): exact rational inside ball: {abs(q - midq) <= radq};  radius = {float(radq):.2e}")
