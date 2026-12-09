"""Hostile audit A, items 2-4: rigorous ball-arithmetic (Arb via python-flint) checks of every constant in A2, A2', A3, A4, C2
and of the A1 table in constructor_A.md section 1.3.

All decimal inputs are converted with arb("...") (exact decimal -> tiny ball), all outputs are balls; a claimed inequality
x < y is certified only if the upper end of the ball for x is below the lower end of the ball for y.
The 2F1 values are computed twice: Arb's hypgeom_2f1 and an independent series with an explicit geometric tail bound.
"""
from flint import arb, ctx

ctx.prec = 256
PI = arb.pi()
DEG = PI / 180


def g(a):
    a = arb(a)
    return 2 * (a + 1) * a.gamma() / ((1 + a / 2).gamma() ** 2)


def F21_series(a, x, nterms=4000):
    """sum_n ((a)_n)^2/((2)_n n!) x^n for 0 < a < 1, 0 <= x < 1.  Term ratio (a+n)^2 x/((n+1)(n+2)) <= x, so the tail after
    the last term t_N is at most t_N * x/(1-x)."""
    a, x = arb(a), arb(x)
    s, t = arb(0), arb(1)
    for n in range(nterms):
        s += t
        t = t * (a + n) ** 2 * x / ((n + 1) * (n + 2))
    tail = t * x / (1 - x)
    return s + arb(0, tail.upper())  # [s, s + tail] enclosed in a ball centred at s with radius tail


def Phi(a, r):
    a, r = arb(a), arb(r)
    return 2 * (a + 1) * (r * r).hypgeom_2f1(1 - a / 2, 1 - a / 2, arb(2))


def certify_lt(name, x, y):
    ok = x < y  # Arb comparison: True only if certified
    print(f"  {name}: {x.str(12)} < {y.str(12)}  certified={ok}")
    return ok


def main():
    print("== A2: C00 <= g(alpha) ==")
    g114 = g("1.14")
    certify_lt("g(1.14) < 5.0543", g114, arb("5.0543"))
    g1 = g(1)
    print("  g(1) =", g1.str(20), "  16/pi =", (16 / PI).str(20), "  overlap:", g1.overlaps(16 / PI))
    print("  g(2) =", g(2).str(20))
    # alpha*: root of h(a) = 1/(a+1) + psi(a) - psi(1+a/2) (derivative of log g); enclose by sign change
    h = lambda a: 1 / (a + 1) + a.digamma() - (1 + a / 2).digamma()
    lo, hi = arb("1.1"), arb("1.2")
    assert h(lo) < 0 and h(hi) > 0
    for _ in range(60):
        mid = (lo + hi) / 2
        mid = arb(mid.mid())
        if h(mid) < 0:
            lo = mid
        elif h(mid) > 0:
            hi = mid
        else:
            break
    print("  alpha* in [", lo.str(15), ",", hi.str(15), "]")
    # g on the enclosure: g is smooth; use the ball containing [lo, hi]
    ball = arb((lo.mid() + hi.mid()) / 2, (hi.mid() - lo.mid()) / 2 + 1e-40)
    print("  g(alpha*) =", g(ball).str(15))
    # g is convex near alpha*?  check that g(1.14) - g(alpha*) is tiny and positive
    print("  g(1.14) - g(alpha*) =", (g114 - g(ball)).str(6))

    print("== Lemma 1.3 sanity: Phi_a(0) = 2(a+1) and Phi_a(r) -> g(a) ==")
    for a in ["0.5", "1.14", "2"]:
        print(f"  a={a}: Phi(0)={Phi(a, 0).str(10)}  Phi(0.999999)={Phi(a, '0.999999').str(10)}  g={g(a).str(10)}")

    print("== A4: C0 <= max(g(0.69), Phi_0.69(0.84) + 0.84^-2) < 5.6114 ==")
    a, s = arb("0.69"), arb("0.84")
    t1 = g(a)
    F_arb = (s * s).hypgeom_2f1(1 - a / 2, 1 - a / 2, arb(2))
    F_ser = F21_series(1 - a / 2, s * s)
    print("  2F1(0.655,0.655;2;0.7056): arb", F_arb.str(20), " series", F_ser.str(20), " overlap", F_arb.overlaps(F_ser))
    t2 = 2 * (a + 1) * F_ser + 1 / (s * s)
    certify_lt("g(0.69) < 5.6114", t1, arb("5.6114"))
    certify_lt("Phi_0.69(0.84) + 0.84^-2 < 5.6114", t2, arb("5.6114"))
    print("  t1 =", t1.str(15), " t2 =", t2.str(15))
    # how good is the optimisation?  scan a, s on a grid (non-rigorous scan, rigorous values)
    best = None
    for ai in range(50, 100):
        aa = arb(ai) / 100
        ga = g(aa)
        for si in range(70, 99):
            ss = arb(si) / 100
            v = Phi(aa, ss) + 1 / (ss * ss)
            m = ga if ga > v else v
            if best is None or m.mid() < best[0].mid():
                best = (m, ai, si)
    print("  grid best: alpha=%.2f s=%.2f bound=%s" % (best[1] / 100, best[2] / 100, best[0].str(10)))
    # the trivial alternative: C0 <= g(alpha) + 1 (mean value over the whole disk, pi|u(0)| <= ||u||_1)
    print("  trivial alternative g(alpha*) + 1 =", (g(ball) + 1).str(10), "; 16/pi + 1 =", (16 / PI + 1).str(10))

    print("== Thresholds (degrees) ==")
    def thr_acos(C):
        return (1 / (2 * arb(C) - 1)).acos() / DEG

    def thr_asin(C):
        return 90 - (1 / (2 * arb(C) - 1)).asin() / DEG

    def thr_atan(C):
        return 90 - (1 / (2 * arb(C))).atan() / DEG

    print("  A2' eps_A = arccos(1/(2*5.0543-1))       =", thr_acos("5.0543").str(12))
    print("  A2' with C = g(alpha*)                     =", thr_acos(g(ball)).str(12) if False else
          ((1 / (2 * g(ball) - 1)).acos() / DEG).str(12))
    print("  A3  Hu93 + C0<=5.6114: 90-asin(1/(2C-1))   =", thr_asin("5.6114").str(12))
    print("  A3  Hu93 + C0<7                            =", thr_asin("7").str(12))
    print("  A3  OS88 + C0<=5.6114: 90-atan(1/(2C))     =", thr_atan("5.6114").str(12))
    print("  A3  OS88 + C0<7                            =", thr_atan("7").str(12))
    print("  A3  Hu93 + C0<=16/pi+1 (trivial bound)     =", thr_asin(16 / PI + 1).str(12))
    print("  C2  arccos(1/5.0543)                       =", ((1 / arb("5.0543")).acos() / DEG).str(12))
    print("  C2  arccos(1/(pi/2)) (if C00 = pi/2)       =", ((2 / PI).acos() / DEG).str(12))
    print("  identity check: arccos(x) = 90 - arcsin(x) at x = 1/(2*5.0543-1):",
          (thr_acos("5.0543") - thr_asin("5.0543")).str(5))

    print("== A1 table (C = 5.0543), certified lower ends vs printed entries ==")
    C = arb("5.0543")
    printed = {84: "0.0053", 85: "0.0223", 86: "0.0388", 88: "0.0699", 90: "0.0989", 100: "0.1479", 120: "0.3333",
               150: "0.4641", 179: "0.49996"}
    for d, p in printed.items():
        e = arb(d) * DEG
        c = e.cos()
        if d >= 90:
            v1 = 1 / (2 * C)
            v2 = abs(c) / (1 + abs(c))
            v = v1 if v1 > v2 else v2
        else:
            v = (1 - (2 * C - 1) * c) / (2 * C * (1 - c))
        ok = arb(p) <= v
        print(f"  eps={d:3d}: bound={v.str(10):>32s}  printed {p:>8s}  printed<=bound certified: {ok}")
    # same with the optimal constant g(alpha*)
    print("  with C = g(alpha*) instead:")
    Cs = g(ball)
    for d in [84, 86]:
        e = arb(d) * DEG
        c = e.cos()
        v = (1 - (2 * Cs - 1) * c) / (2 * Cs * (1 - c))
        print(f"   eps={d}: bound={v.str(10)}  (printed {printed[d]})")


if __name__ == "__main__":
    main()
