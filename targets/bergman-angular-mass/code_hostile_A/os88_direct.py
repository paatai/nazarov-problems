"""Hostile audit A, novelty: the explicit bound implicit in OS88 Sect. 2 (p. 501, second alternative), applied to f(0)=0 only:
    ||Re f|| <= 2 C cot(eps) ||Re f|| + 2 int_{f in Sigma_eps} |Re f|   ==>   delta(eps) >= (1 - 2C cot eps)/(2C),
positive iff eps > pi/2 - arctan(1/(2C)).  Compared with A1: (1-(2C-1)c)/(2C(1-c)), positive iff eps > pi/2 - arcsin(1/(2C-1))."""
from flint import arb, ctx

ctx.prec = 200
deg = arb.pi() / 180
for C, name in [(arb("5.0543"), "C00 <= 5.0543 (A2)"), (arb(7), "C < 7 (Axler)")]:
    os88 = 90 - (1 / (2 * C)).atan() / deg
    a1 = 90 - (1 / (2 * C - 1)).asin() / deg
    print(f"{name}: OS88-direct threshold {os88.str(10)} deg; A1 threshold {a1.str(10)} deg")
C = arb("5.0543")
for d in [85, 86, 88, 90]:
    e = d * deg
    c = e.cos()
    os88 = (1 - 2 * C * c / e.sin()) / (2 * C)
    a1 = (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
    print(f"eps={d}: OS88-direct bound {os88.str(6)}   A1 bound {a1.str(6)}")
