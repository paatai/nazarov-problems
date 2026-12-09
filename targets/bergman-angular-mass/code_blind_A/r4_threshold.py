"""R4: threshold angle and explicit lower bounds for delta(eps), from R1 + R2 (Arb ball arithmetic).

R1 (eps <= pi/2):  delta(eps) >= L(eps, C) := (1 - (2C-1) cos eps) / (2C (1 - cos eps)),  C any upper bound for C00;
                   L is decreasing in C, positive iff cos eps < 1/(2C-1).
R1 (eps >= pi/2):  delta(eps) >= max(1/(2C), |cos eps|/(1+|cos eps|)).
Threshold of the method: eps*(C) = arccos(1/(2C-1)); opening 2 eps* = pi - 2 arcsin(1/(2C-1)).
Run:  nice -n 10 python3 r4_threshold.py > r4_threshold.out
"""
from flint import arb, fmpq, ctx

ctx.prec = 128
PI = arb.pi()


def g(al):
    return 2 * (al + 1) * al.gamma() / ((1 + al / 2).gamma()) ** 2


def eps_star_deg(C):
    return (1 / (2 * C - 1)).acos() * 180 / PI


def L(eps, C):
    c = eps.cos()
    return (1 - (2 * C - 1) * c) / (2 * C * (1 - c))


def main():
    C_claim = arb(fmpq(50543, 10000))
    C_114 = arb(g(arb(fmpq(114, 100))).upper())
    C_opt = arb(g(arb(fmpq(1140780061, 10 ** 9))).upper())
    C_inf_lo = arb(fmpq(505422624993, 10 ** 11))   # certified lower bound of inf_alpha g (r2_c00_kernel.out)
    print("== R4 threshold angle eps* = arccos(1/(2C-1)) ==")
    for name, C in [("C = 5.0543", C_claim), ("C = g(1.14) (upper end)", C_114),
                    ("C = g(1.140780061) (upper end)", C_opt), ("C = certified lower bound of inf g", C_inf_lo)]:
        e = eps_star_deg(C)
        print("  %-38s eps* = %s deg   (< 83.70: %s)   half-opening complement arcsin(1/(2C-1)) = %s deg"
              % (name, e.str(10), bool(e < arb(fmpq(8370, 100))), ((1 / (2 * C - 1)).asin() * 180 / PI).str(8)))
    print("  => threshold of the R1+R2 method (C = inf_alpha g): eps* in [%s, %s] degrees" %
          (arb(eps_star_deg(C_inf_lo).lower()).str(10, radius=False), arb(eps_star_deg(C_opt).upper()).str(10, radius=False)))

    print("\n== explicit lower bounds (C = g(1.140780061) upper end = %s) ==" % C_opt.str(12))
    print("  delta(pi/2) >= 1/(2C) =", (1 / (2 * C_opt)).str(10), " ; with C=5.0543:", (1 / (2 * C_claim)).str(10))
    for d in [83.70, 83.75, 84, 85, 86, 87, 88, 89, 90]:
        eps = arb(fmpq(int(round(d * 100)), 100)) * PI / 180
        print("  eps = %6.2f deg : delta >= %s" % (d, L(eps, C_opt).str(8)))
    for d in [90, 100, 110, 120, 135, 150, 170, 179]:
        eps = arb(d) * PI / 180
        c = abs(eps.cos())
        b1 = 1 / (2 * C_opt)
        b2 = c / (1 + c)
        print("  eps = %6.2f deg : delta >= max(1/(2C), |c|/(1+|c|)) = max(%s, %s)" % (d, b1.str(6), b2.str(6)))


if __name__ == "__main__":
    main()
