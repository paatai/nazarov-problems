"""Certified constants for Theorem 2 and Proposition 3 (Arb ball arithmetic via python-flint, 256 bits).

Bounds (C any upper bound for C00, c = cos eps):
  sharp form         L(eps) = (1 - (2C-1)c) / (2C(1-c))                  for eps <= 90 deg,
                     L(eps) = max(1/(2C), |c|/(1+|c|))                     for eps >= 90 deg;
  Ortel-Smith form   L_OS(eps) = (1 - 2C cot eps) / (2C)                  for eps <= 90 deg;
  two sectors        L_2(eps) = (1/C - c) / (1 - c).
Thresholds: arccos(1/(2C-1)) (sharp form), 90 - arctan(1/(2C)) (Ortel-Smith form), arccos(1/C) (two sectors).
A printed table entry is accepted only if it is <= the lower end of the ball of the bound.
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


if __name__ == "__main__":
    main()
