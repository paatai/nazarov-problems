"""Certified constants for Theorem 2 and Proposition 3 (Arb ball arithmetic via python-flint, 256 bits).

Bounds (C any upper bound for C00, c = cos eps):
  sharp form         L(eps) = (1 - (2C-1)c) / (2C(1-c))                  for eps <= 90 deg,
                     L(eps) = max(1/(2C), |c|/(1+|c|))                     for eps >= 90 deg;
  Ortel-Smith form   L_OS(eps) = (1 - 2C cot eps) / (2C)                  for eps <= 90 deg;
  two sectors        L_2(eps) = (1/C - c) / (1 - c).
Thresholds: arccos(1/(2C-1)) (sharp form), 90 - arctan(1/(2C)) (Ortel-Smith form), arccos(1/C) (two sectors).
A printed table entry is accepted only if it is <= the lower end of the ball of the bound.
For eps >= 90 deg the term |c|/(1+|c|) is increasing in eps and equals 1/(2C) at 180 - arccos(1/(2C-1)) deg.
The threshold for C = inf g: on [0.45, 2.45] the sign of h = (log g)' = 1/(a+1) + psi(a) - psi(1+a/2) is certified
by bisection away from a small interval J around its zero, so inf over [0.45, 2.45] of g is >= the lower end of g(J);
the reductions from (0, inf) to [0.45, 2.45] are certified in r2_c00_kernel.py.
Run:  nice -n 10 python3 table_thm2.py > table_thm2.txt
"""
from flint import arb, fmpq, ctx

ctx.prec = 256
DEG = arb.pi() / 180


def g(a):
    a = arb(a)
    return 2 * (a + 1) * a.gamma() / ((1 + a / 2).gamma() ** 2)


def sharp(C, e):
    c = (e * DEG).cos()
    if e <= 90:
        return (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
    a = abs(c)
    return max(1 / (2 * C), a / (1 + a))


def os88(C, e):
    t = (e * DEG).cos() / (e * DEG).sin()
    return (1 - 2 * C * t) / (2 * C)


def two(C, e):
    c = (e * DEG).cos()
    return (1 / C - c) / (1 - c)


def lo(x):
    return arb(x.lower())


def h(a):
    return 1 / (a + 1) + a.digamma() - (1 + a / 2).digamma()


def ball(a, b):
    a, b = arb(a), arb(b)
    return arb((a + b) / 2, (b - a) / 2)


def sign_certified(a, b, sign, depth=0):
    """True if sign * h > 0 on [a, b] (rationals), by bisection; returns (ok, number of pieces)."""
    v = h(ball(a, b)) * sign
    if v > 0:
        return True, 1
    if depth > 60:
        return False, 1
    m = (a + b) / 2
    ok1, n1 = sign_certified(a, m, sign, depth + 1)
    if not ok1:
        return False, n1
    ok2, n2 = sign_certified(m, b, sign, depth + 1)
    return ok2, n1 + n2


def main():
    C1 = arb(fmpq(50543, 10000))
    Cs = arb(g(fmpq(1140780061, 10 ** 9)).upper())
    print("C1 = 5.0543;  Cs = upper end of g(1.140780061) =", Cs.str(15))
    print("g(1.14) < 5.0543:", bool(g(fmpq(114, 100)) < C1), " g(1.14) =", g(fmpq(114, 100)).str(15))
    print("\n== thresholds (degrees) ==")
    for name, C in [("5.0543", C1), ("g(1.140780061)", Cs), ("7 (Axler)", arb(7))]:
        th = (1 / (2 * C - 1)).acos() / DEG
        thos = 90 - (1 / (2 * C)).atan() / DEG
        th2 = (1 / C).acos() / DEG
        print(f"  C = {name:16s} sharp form {th.str(12)}   Ortel-Smith form {thos.str(12)}   two sectors {th2.str(12)}")
    print("\n  delta(90 deg) >= 1/(2C):  C = 5.0543:", (1 / (2 * C1)).str(12), "  C = g(1.140780061):", (1 / (2 * Cs)).str(12))
    print("  1/(2 g(1.140780061)) >= 0.098927:", bool(1 / (2 * Cs) >= arb(fmpq(98927, 10 ** 6))))
    printed = {84: "0.005290", 85: "0.02233", 86: "0.03877", 87: "0.05462", 88: "0.06991", 89: "0.08467",
               90: "0.09892", 100: "0.1479", 120: "0.3333", 150: "0.4641", 179: "0.49996"}
    printed_os = {85: "0.01143", 86: "0.02899", 87: "0.04651", 88: "0.06400", 89: "0.08147", 90: "0.09892"}
    print("\n== table of Theorem 2 with C = 5.0543 (entries rounded down) ==")
    allok = True
    for e, p in printed.items():
        v = sharp(C1, e)
        ok = bool(arb(p) <= lo(v))
        allok &= ok
        line = f"  eps = {e:3d}: sharp form {v.str(12):34s} printed {p:8s} ok {ok}"
        if e in printed_os:
            w = os88(C1, e)
            ok2 = bool(arb(printed_os[e]) <= lo(w))
            allok &= ok2
            line += f"   | Ortel-Smith form {w.str(10):30s} printed {printed_os[e]:8s} ok {ok2}"
        print(line)
    print("  Ortel-Smith form at 84 deg:", os88(C1, 84).str(10), "(negative)")
    print("  all printed entries certified:", allok)
    print("\n  same entries with C = g(1.140780061) (for comparison):")
    for e in [84, 86, 90]:
        print(f"    eps = {e}: {sharp(Cs, e).str(12)}")
    print("\n== Proposition 3 (two sectors), C = 5.0543 ==")
    for e in [80, 85, 90]:
        print(f"  eps = {e}: bound {two(C1, e).str(10)}")

    print("\n== Theorem 2(ii): crossover of 1/(2C) and |c|/(1+|c|) ==")
    for name, C in [("5.0543", C1), ("g(1.140780061)", Cs)]:
        x = 180 - (1 / (2 * C - 1)).acos() / DEG
        print(f"  C = {name:16s} crossover 180 - eps_C = {x.str(12)} deg;  in (96.30, 96.31): {bool(x > arb(fmpq(9630, 100)) and x < arb(fmpq(9631, 100)))}")
        for e in [fmpq(9630, 100), fmpq(9631, 100)]:
            c = abs((arb(e) * DEG).cos())
            t, s = c / (1 + c), 1 / (2 * C)
            print(f"    eps = {float(e):.2f}: |c|/(1+|c|) = {t.str(10)}  1/(2C) = {s.str(10)}  |c|/(1+|c|) > 1/(2C): {bool(t > s)}")

    print("\n== threshold of Theorem 2 with C = inf g ==")
    a_lo, a_hi = fmpq(11407800605907, 10 ** 13), fmpq(11407800605908, 10 ** 13)
    ok_left, n_left = sign_certified(fmpq(45, 100), a_lo, -1)
    ok_right, n_right = sign_certified(a_hi, fmpq(245, 100), 1)
    print(f"  h < 0 on [0.45, 1.1407800605907]: {ok_left} ({n_left} pieces);  "
          f"h > 0 on [1.1407800605908, 2.45]: {ok_right} ({n_right} pieces)")
    L = lo(g(ball(a_lo, a_hi)))
    print("  inf g >= lower end of g([a_lo, a_hi]) =", L.str(20, radius=False), ";  g(1.140780061) - that <", (Cs - L).str(3))
    th_lo = (1 / (2 * L - 1)).acos() / DEG
    th_hi = (1 / (2 * Cs - 1)).acos() / DEG
    inside = bool(th_lo > arb(fmpq(836968975, 10 ** 7)) and th_hi < arb(fmpq(836968976, 10 ** 7)))
    print(f"  eps_C for C = inf g lies in [{th_lo.str(15)}, {th_hi.str(15)}] deg;  in (83.6968975, 83.6968976): {inside and ok_left and ok_right}")


if __name__ == "__main__":
    main()
