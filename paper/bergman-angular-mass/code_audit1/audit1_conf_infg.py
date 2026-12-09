"""Paper audit 1, confirmation round (revision 1): independent check of the Section 7 threshold, C = inf g.

The argument differs from table_thm2.py, which certifies the sign of h = (log g)' piece by piece.  Here:
  (1) h'(a) = -1/(a+1)^2 + psi'(a) - psi'(1+a/2)/2 > 0 on [0.45, 2.45] (ball evaluation on adaptive pieces,
      psi'(x) = Hurwitz zeta(2, x)), so log g is strictly convex there and h has at most one zero;
  (2) h(1.1407800605907) < 0 < h(1.1407800605908) at the two rational points, so the minimiser alpha* of g on
      [0.45, 2.45] is unique and lies between them;
  (3) the reductions from (0, inf) to [0.45, 2.45] (g >= 5.707 on (0, 0.45], g(a+2) >= g(a) for a >= 0.45) are
      re-checked, so inf g = g(alpha*);
  (4) alpha* is enclosed by bisection on the sign of h, and g(alpha*) by ball evaluation on the final interval;
  (5) eps_C = arccos(1/(2C-1)) is evaluated for C = inf g and for C = g(1.140780061) (= g(alpha_*) of the paper).
Arb (python-flint) at 200 bits.  Run: python3 audit1_conf_infg.py > audit1_conf_infg.txt
"""
from flint import arb, fmpq, ctx

ctx.prec = 200
DEG = arb.pi() / 180
TWO = arb(2)


def g(a):
    a = arb(a)
    return 2 * (a + 1) * a.gamma() / ((1 + a / 2).gamma() ** 2)


def h(a):
    a = arb(a)
    return 1 / (a + 1) + a.digamma() - (1 + a / 2).digamma()


def hprime(a):
    a = arb(a)
    return -1 / (a + 1) ** 2 + TWO.zeta(a) - TWO.zeta(1 + a / 2) / 2


def ball(a, b):
    return arb((arb(a) + arb(b)) / 2, (arb(b) - arb(a)) / 2)


def positive_on(f, a, b, depth=0):
    v = f(ball(a, b))
    if v > 0:
        return True, 1, v.lower()
    if depth > 50:
        return False, 1, None
    m = (a + b) / 2
    ok1, n1, m1 = positive_on(f, a, m, depth + 1)
    if not ok1:
        return False, n1, None
    ok2, n2, m2 = positive_on(f, m, b, depth + 1)
    if not ok2:
        return False, n1 + n2, None
    return True, n1 + n2, min(m1, m2)


def eps_deg(C):
    return (1 / (2 * C - 1)).acos() / DEG


def main():
    A, B = fmpq(45, 100), fmpq(245, 100)
    ok, n, mn = positive_on(hprime, A, B)
    print(f"(1) h' > 0 on [0.45, 2.45]: {ok} ({n} pieces; min lower end {arb(mn).str(6)})")

    a_lo, a_hi = fmpq(11407800605907, 10 ** 13), fmpq(11407800605908, 10 ** 13)
    hl, hh = h(a_lo), h(a_hi)
    print(f"(2) h(1.1407800605907) = {hl.str(6)} < 0: {hl < 0};  h(1.1407800605908) = {hh.str(6)} > 0: {hh > 0}")

    G145 = arb(fmpq(145, 100)).gamma()
    red1 = 2 * (1 + 1 / arb(fmpq(45, 100))) * G145
    print(f"(3) Gamma(1.45) = {G145.str(8)}; 2(1+1/0.45)Gamma(1.45) = {red1.str(8)} > 5.0543: {red1 > arb(fmpq(50543, 10000))}"
          f"  [Gamma decreasing on [1, 1.46], Gamma(1+a/2) <= 1];  3a^2+8a-4 at a = 0.45: {3 * fmpq(45, 100) ** 2 + 8 * fmpq(45, 100) - 4} >= 0")

    lo, hi = a_lo, a_hi
    for _ in range(130):
        m = (lo + hi) / 2
        hm = h(m)
        if hm < 0:
            lo = m
        elif hm > 0:
            hi = m
        else:
            break
    J = ball(lo, hi)
    gstar = g(J)
    print(f"(4) alpha* in {J.str(30)}  (width {float(hi - lo):.1e})")
    print(f"    inf g = g(alpha*) in {gstar.str(30)}")
    Cs = g(fmpq(1140780061, 10 ** 9))
    print(f"    g(1.140780061) = {Cs.str(30)};  g(1.140780061) - inf g in {(Cs - gstar).str(5)}")
    print(f"    table_thm2.py lower bound 5.0542263317320342792 <= inf g: {arb('5.0542263317320342792') <= gstar}")

    e_inf, e_s = eps_deg(gstar), eps_deg(Cs)
    print(f"(5) eps_C, C = inf g:          {e_inf.str(25)} deg")
    print(f"    eps_C, C = g(1.140780061): {e_s.str(25)} deg")
    print(f"    difference in {(e_s - e_inf).str(5)} deg (< 1e-18: {(e_s - e_inf) < arb('1e-18')})")
    print(f"    eps_C(inf g) in (83.6968975, 83.6968976): {e_inf > arb(fmpq(836968975, 10 ** 7)) and e_inf < arb(fmpq(836968976, 10 ** 7))}")
    print(f"    83.69 < eps_C(inf g) (abstract): {e_inf > arb(fmpq(8369, 100))};  eps_C(5.0543) = {eps_deg(arb(fmpq(50543, 10000))).str(15)} deg")


if __name__ == "__main__":
    main()
